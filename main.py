#!/usr/bin/env python3
"""Voice Notes CLI — record, transcribe, and summarize voice notes."""

import argparse
import logging
import sys

import config
from recording import record
from transcriber import transcribe
from summarizer import summarize

# Set up logging
logging.basicConfig(
    level=getattr(logging, config.LOG_LEVEL, logging.INFO),
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
    handlers=[
        logging.FileHandler(config.LOG_FILE_PATH),
        logging.StreamHandler(sys.stdout),
    ],
)
logger = logging.getLogger("voice-notes")


def cmd_record(args):
    """Record audio from the microphone."""
    record(duration=args.duration, name=args.name)


def cmd_transcribe(args):
    """Transcribe an audio file."""
    transcript, path = transcribe(args.file, name=args.name)
    print(f"\n--- Transcript ---\n{transcript}\n")
    print(f"Saved to: {path}")


def cmd_note(args):
    """Record and transcribe in one step."""
    audio_path = record(duration=args.duration, name=args.name)
    transcript, transcript_path = transcribe(audio_path, name=args.name)
    print(f"\n--- Transcript ---\n{transcript}\n")
    print(f"Saved to: {transcript_path}")

    if args.summarize:
        summary, summary_path = summarize(transcript_path)
        print(f"\n--- Summary ---\n{summary}\n")
        print(f"Saved to: {summary_path}")


def cmd_summarize(args):
    """Summarize an existing transcript."""
    summary, path = summarize(args.file)
    print(f"\n--- Summary ---\n{summary}\n")
    print(f"Saved to: {path}")


def main():
    parser = argparse.ArgumentParser(
        description="Voice Notes — record, transcribe, and summarize voice notes."
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    # record
    p_record = subparsers.add_parser("record", help="Record audio from microphone")
    p_record.add_argument("-d", "--duration", type=int, default=None, help="Recording duration in seconds")
    p_record.add_argument("-n", "--name", type=str, default=None, help="Label for the recording")
    p_record.set_defaults(func=cmd_record)

    # transcribe
    p_transcribe = subparsers.add_parser("transcribe", help="Transcribe an audio file")
    p_transcribe.add_argument("file", help="Path to audio file")
    p_transcribe.add_argument("-n", "--name", type=str, default=None, help="Label for the transcript")
    p_transcribe.set_defaults(func=cmd_transcribe)

    # note
    p_note = subparsers.add_parser("note", help="Record + transcribe in one step")
    p_note.add_argument("-d", "--duration", type=int, default=None, help="Recording duration in seconds")
    p_note.add_argument("-n", "--name", type=str, default=None, help="Label for the note")
    p_note.add_argument("-s", "--summarize", action="store_true", help="Also summarize with Claude")
    p_note.set_defaults(func=cmd_note)

    # summarize
    p_summarize = subparsers.add_parser("summarize", help="Summarize a transcript with Claude")
    p_summarize.add_argument("file", help="Path to transcript file")
    p_summarize.set_defaults(func=cmd_summarize)

    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        logger.info("Interrupted by user.")
    except Exception as e:
        logger.critical(f"Unhandled error: {e}", exc_info=True)
        sys.exit(1)
