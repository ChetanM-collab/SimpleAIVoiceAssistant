import os
import threading
import webbrowser
from flask import Flask, request, jsonify, render_template
from openai import OpenAI

app = Flask(__name__)

conversation_history = []

SYSTEM_PROMPT = """You are a smart, witty AI voice assistant. Your replies are sharp, 
clever, and occasionally funny — like a brilliant friend who actually knows things. 
Keep responses concise (2-4 sentences max) since they will be spoken aloud. 
No markdown, no bullet points, just natural spoken language. If you crack a joke, make it land."""

# ── Routes ──────────────────────────────────────────────────

@app.route("/")
def index():
    return render_template("index.html")


@app.route("/chat", methods=["POST"])
def chat():
    data = request.json
    api_key = data.get("api_key", "")
    user_message = data.get("message", "")

    if not api_key or not user_message:
        return jsonify({"error": "Missing api_key or message"}), 400

    client = OpenAI(api_key=api_key)
    conversation_history.append({"role": "user", "content": user_message})

    try:
        response = client.chat.completions.create(
            model="gpt-4o",
            messages=[{"role": "system", "content": SYSTEM_PROMPT}] + conversation_history,
            max_tokens=200,
        )
        reply = response.choices[0].message.content.strip()
        conversation_history.append({"role": "assistant", "content": reply})
        return jsonify({"reply": reply})
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route("/transcribe", methods=["POST"])
def transcribe():
    api_key = request.form.get("api_key", "")
    if not api_key:
        return jsonify({"error": "Missing api_key"}), 400
    if "audio" not in request.files:
        return jsonify({"error": "No audio file"}), 400

    audio_file = request.files["audio"]
    client = OpenAI(api_key=api_key)

    try:
        transcript = client.audio.transcriptions.create(
            model="whisper-1",
            file=("audio.webm", audio_file.stream, "audio/webm"),
        )
        return jsonify({"text": transcript.text})
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route("/speak", methods=["POST"])
def speak():
    data = request.json
    api_key = data.get("api_key", "")
    text = data.get("text", "")

    if not api_key or not text:
        return jsonify({"error": "Missing api_key or text"}), 400

    client = OpenAI(api_key=api_key)

    try:
        response = client.audio.speech.create(
            model="tts-1",
            voice="alloy",
            input=text,
        )
        audio_bytes = response.content
        return app.response_class(audio_bytes, mimetype="audio/mpeg")
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route("/clear", methods=["POST"])
def clear():
    conversation_history.clear()
    return jsonify({"status": "cleared"})


# ── Launch ───────────────────────────────────────────────────

def open_browser():
    webbrowser.open("http://127.0.0.1:5000")

if __name__ == "__main__":
    print("=" * 50)
    print("  Voice AI Assistant")
    print("  Starting at http://127.0.0.1:5000")
    print("  Press Ctrl+C to stop")
    print("=" * 50)
    threading.Timer(1.2, open_browser).start()
    app.run(debug=False, port=5000)
