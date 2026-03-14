"""Transcribe audio files using OpenAI Whisper API."""

from __future__ import annotations

import logging
from datetime import datetime
from pathlib import Path

from openai import OpenAI

import config

logger = logging.getLogger(__name__)


def transcribe(audio_path: str | Path, name: str = None) -> tuple[str, Path]:
    """Transcribe an audio file using Whisper.

    Args:
        audio_path: Path to the audio file (WAV, MP3, M4A, etc.)
        name: Optional label for the transcript filename.

    Returns:
        Tuple of (transcript text, path to saved transcript file).
    """
    audio_path = Path(audio_path)
    if not audio_path.exists():
        raise FileNotFoundError(f"Audio file not found: {audio_path}")

    # Warn if file is over 25MB (Whisper API limit)
    size_mb = audio_path.stat().st_size / (1024 * 1024)
    if size_mb > 25:
        logger.warning(f"File is {size_mb:.1f}MB — Whisper limit is 25MB. May fail.")

    client = OpenAI(api_key=config.OPENAI_API_KEY)

    logger.info(f"Transcribing {audio_path.name} ({size_mb:.1f}MB) with {config.WHISPER_MODEL}")

    with open(audio_path, "rb") as f:
        response = client.audio.transcriptions.create(
            model=config.WHISPER_MODEL,
            file=f,
        )

    transcript = response.text
    logger.info(f"Transcription complete: {len(transcript)} chars")

    # Save transcript
    timestamp = datetime.now().strftime("%Y%m%d-%H%M%S")
    label = f"-{name}" if name else f"-{audio_path.stem}"
    transcript_path = config.TRANSCRIPTS_DIR / f"{timestamp}{label}.txt"
    transcript_path.write_text(transcript, encoding="utf-8")

    logger.info(f"Transcript saved to {transcript_path}")
    return transcript, transcript_path
