"""Summarize transcripts using Claude API."""

from __future__ import annotations

import logging
from pathlib import Path

from anthropic import Anthropic

import config

logger = logging.getLogger(__name__)

SYSTEM_PROMPT = """\
You are a note-taking assistant. Your job is to take raw voice note \
transcriptions and organize them into clear, structured markdown. \
Extract key points, action items, and decisions. Be concise but thorough."""

SUMMARIZE_PROMPT = """\
Organize and summarize the following voice note transcript into clean, \
structured markdown notes.

Include these sections as relevant (omit any that don't apply):
- **Summary** — 2-3 sentence overview
- **Key Points** — bullet list of main ideas
- **Action Items** — any tasks or follow-ups mentioned
- **Decisions** — any decisions made
- **Raw Notes** — any other important details

## Transcript
{transcript}

Produce the structured notes now."""


def summarize(transcript: str | Path) -> tuple[str, Path]:
    """Summarize a transcript using Claude.

    Args:
        transcript: The transcript text, or a path to a transcript file.

    Returns:
        Tuple of (summary markdown, path to saved summary file).
    """
    if isinstance(transcript, Path) or (isinstance(transcript, str) and Path(transcript).exists()):
        transcript_path = Path(transcript)
        transcript_text = transcript_path.read_text(encoding="utf-8")
        stem = transcript_path.stem
    else:
        transcript_text = transcript
        transcript_path = None
        stem = "summary"

    client = Anthropic(api_key=config.ANTHROPIC_API_KEY)

    prompt = SUMMARIZE_PROMPT.format(transcript=transcript_text)

    logger.info(f"Summarizing transcript ({len(transcript_text)} chars) with {config.CLAUDE_MODEL}")

    message = client.messages.create(
        model=config.CLAUDE_MODEL,
        max_tokens=4096,
        system=SYSTEM_PROMPT,
        messages=[{"role": "user", "content": prompt}],
    )

    summary = message.content[0].text
    logger.info(
        f"Summary generated: {len(summary)} chars, "
        f"tokens: {message.usage.input_tokens} in / {message.usage.output_tokens} out"
    )

    # Save summary alongside transcript
    if transcript_path:
        summary_path = transcript_path.with_suffix(".md")
    else:
        summary_path = config.TRANSCRIPTS_DIR / f"{stem}.md"

    summary_path.write_text(summary, encoding="utf-8")
    logger.info(f"Summary saved to {summary_path}")

    return summary, summary_path
