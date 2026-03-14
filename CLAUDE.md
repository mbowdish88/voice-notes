# CLAUDE.md

## Project Overview

Voice Notes CLI — record audio, transcribe with Whisper, and summarize with Claude.

## Running the Project

```bash
cd ~/projects/voice-notes
source venv/bin/activate
python main.py <command>
```

### Commands
- `python main.py record [-d SECONDS] [-n NAME]` — Record from microphone
- `python main.py transcribe <file> [-n NAME]` — Transcribe an audio file
- `python main.py note [-d SECONDS] [-n NAME] [-s]` — Record + transcribe (add -s to summarize)
- `python main.py summarize <file>` — Summarize a transcript with Claude

### Prerequisites
- `brew install portaudio` (required for sounddevice)
- Copy `.env.example` to `.env` and add API keys

### Install dependencies
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Architecture

Simple CLI with 4 modules:
- `recording.py` — Mic recording via sounddevice/soundfile, saves WAV to `data/recordings/`
- `transcriber.py` — OpenAI Whisper API, saves transcripts to `data/transcripts/`
- `summarizer.py` — Claude API for structuring/summarizing notes
- `config.py` — Central config from `.env`
- `main.py` — CLI entrypoint with argparse

## Key Design Decisions
- Same Python/dotenv/Anthropic SDK patterns as tavr-digest and baseball-prospect-digest
- Whisper API (not local Whisper) for simplicity
- Audio + transcripts saved locally in `data/`
- 16kHz sample rate (optimal for Whisper)
- Whisper API limit is 25MB per file
