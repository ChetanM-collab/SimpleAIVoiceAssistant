=======================================
  VOICE AI ASSISTANT — SETUP GUIDE
=======================================

FOLDER STRUCTURE
----------------
AIVoiceAssistant/
  app.py              ← Flask backend (Python)
  requirements.txt    ← Python dependencies
  start.bat           ← Double-click to launch (Windows)
  README.txt          ← This file
  templates/
    index.html        ← Web UI


QUICK START (Windows)
---------------------
1. Make sure Python 3.9+ is installed
   Download: https://www.python.org/downloads/

2. Double-click start.bat
   - It installs dependencies automatically
   - Opens the app in your browser at http://127.0.0.1:5000

3. Paste your OpenAI API key in the app and click Save key

4. Hold the mic button to speak, or type below


MANUAL START
------------
Open Command Prompt in this folder and run:

  pip install -r requirements.txt
  python app.py


HOW IT WORKS
------------
  You speak  →  Whisper (OpenAI) transcribes your voice
  Text sent  →  GPT-4o generates a smart, witty reply
  Reply      →  Alloy TTS voice speaks it back to you


API KEY
-------
  Get your key at: https://platform.openai.com/api-keys
  The key is NEVER stored on disk — only in browser memory.
  Each time you restart the app, paste it again.


TROUBLESHOOTING
---------------
  - "Mic access denied"  → Allow microphone in your browser
  - "Transcription failed" → Check your API key is valid
  - Port already in use  → Change port in app.py (port=5000)
  - Browser doesn't open → Go to http://127.0.0.1:5000 manually


=======================================
