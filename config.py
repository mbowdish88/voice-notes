import os
from pathlib import Path

from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
RECORDINGS_DIR = DATA_DIR / "recordings"
TRANSCRIPTS_DIR = DATA_DIR / "transcripts"

for d in [DATA_DIR, RECORDINGS_DIR, TRANSCRIPTS_DIR]:
    d.mkdir(exist_ok=True)

load_dotenv(BASE_DIR / ".env", override=True)

# --- API Keys ---
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")
ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY", "")

# --- Models ---
CLAUDE_MODEL = os.getenv("CLAUDE_MODEL", "claude-sonnet-4-20250514")
WHISPER_MODEL = os.getenv("WHISPER_MODEL", "whisper-1")

# --- Recording ---
DEFAULT_RECORDING_DURATION = int(os.getenv("DEFAULT_RECORDING_DURATION", "120"))
SAMPLE_RATE = int(os.getenv("SAMPLE_RATE", "16000"))

# --- Logging ---
LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")
LOG_FILE_PATH = DATA_DIR / "voice_notes.log"
