# AI Voice Assistant

A small local Flask app for talking with an OpenAI-powered voice assistant.

You can speak into the browser microphone or type a message. The app sends your
input to OpenAI, shows the assistant reply in the chat window, and speaks the
reply back through your browser.

## Features

- Browser-based chat interface
- Microphone recording
- Speech-to-text transcription with OpenAI Whisper
- Assistant replies with GPT-4o
- Text-to-speech audio replies with OpenAI TTS voice `alloy`
- API key stays in browser memory and is not saved to disk

## Requirements

- Windows, macOS, or Linux
- Python installed
- An OpenAI API key
- A modern browser such as Chrome, Edge, or Firefox

Get an API key here:

https://platform.openai.com/api-keys

## Quick Start On Windows

Double-click:

```bat
start.bat
```

The script installs dependencies and starts the app at:

```text
http://127.0.0.1:5000
```

When the page opens:

1. Paste your OpenAI API key.
2. Click **Save key**.
3. Hold the mic button to speak, or type a message and press Enter.

## Manual Start

From this project folder, run:

```bash
pip install -r requirements.txt
python app.py
```

Then open:

```text
http://127.0.0.1:5000
```

## How It Works

```text
Your voice -> OpenAI Whisper -> transcript
Transcript/text -> GPT-4o -> assistant reply
Assistant reply -> OpenAI TTS -> browser audio playback
```

## Troubleshooting

### I can see the assistant response, but I cannot hear it

Try these checks:

- Refresh the page and save your API key again.
- Click or press the mic/send button once before expecting audio playback.
- Make sure the browser tab is not muted.
- In Chrome or Edge, right-click the tab and choose **Unmute site** if it appears.
- Open the Windows volume mixer and make sure your browser volume is not muted.
- Check that your speakers/headphones are the selected Windows output device.
- Try typing a message first. If typed replies speak correctly, the audio output is fine.

### Microphone Access Denied

Allow microphone access in your browser when prompted. You can also check the
site permissions next to the address bar.

### Transcription Failed Or TTS Failed

Check that:

- Your OpenAI API key is valid.
- Your OpenAI account has billing/credits available.
- Your internet connection is working.

### Port Already In Use

The app runs on port `5000` by default. If another app is already using that
port, change this line in `app.py`:

```python
app.run(debug=False, port=5000)
```

For example:

```python
app.run(debug=False, port=5001)
```

Then open:

```text
http://127.0.0.1:5001
```

## Project Structure

```text
AIVoiceAssistant/
  app.py
  main.py
  requirements.txt
  start.bat
  README.md
  templates/
    index.html
```
