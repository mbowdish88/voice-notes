"""Record audio from the microphone."""

import logging
from datetime import datetime
from pathlib import Path

import numpy as np
import sounddevice as sd
import soundfile as sf

import config

logger = logging.getLogger(__name__)


def record(duration: int = None, name: str = None) -> Path:
    """Record audio from the default microphone.

    Args:
        duration: Recording length in seconds. Defaults to config value.
                  Press Ctrl+C to stop early.
        name: Optional label for the filename.

    Returns:
        Path to the saved WAV file.
    """
    duration = duration or config.DEFAULT_RECORDING_DURATION
    timestamp = datetime.now().strftime("%Y%m%d-%H%M%S")
    label = f"-{name}" if name else ""
    filename = f"{timestamp}{label}.wav"
    filepath = config.RECORDINGS_DIR / filename

    logger.info(f"Recording for up to {duration}s at {config.SAMPLE_RATE}Hz")
    print(f"Recording... (press Ctrl+C to stop early)")

    try:
        audio = sd.rec(
            int(duration * config.SAMPLE_RATE),
            samplerate=config.SAMPLE_RATE,
            channels=1,
            dtype=np.int16,
        )
        sd.wait()
    except KeyboardInterrupt:
        sd.stop()
        # Trim silence from the end
        samples_recorded = len(audio[audio != 0])
        if samples_recorded == 0:
            print("No audio captured.")
            raise
        print("\nStopped early.")

    sf.write(str(filepath), audio, config.SAMPLE_RATE)
    duration_actual = len(audio) / config.SAMPLE_RATE
    logger.info(f"Saved {duration_actual:.1f}s recording to {filepath}")
    print(f"Saved: {filepath} ({duration_actual:.1f}s)")

    return filepath
