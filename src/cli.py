"""CLI for Meeting Memory Companion.

Commands:
    process  -- Extract and store a structured meeting record from text.
    query    -- Ask a question about a stored meeting.
"""

from __future__ import annotations

import sys

import click

from src.evidence import log_processing, log_query
from src.extractor import extract_meeting_record
from src.loader import load_meeting_text
from src.query import answer_query
from src.storage import load_meeting, save_meeting


@click.group()
def cli() -> None:
    """Meeting Memory Companion -- extract, store, and query meeting records."""


@cli.command()
@click.option(
    "--meeting-id",
    required=True,
    help="Unique identifier for this meeting (e.g. 2025-01-08-arch-sync).",
)
@click.option(
    "--text",
    required=True,
    type=click.Path(exists=True),
    help="Path to the meeting text file.",
)
@click.option(
    "--out",
    default=None,
    help="Base directory for stored meeting JSON files (default: data/meetings).",
)
@click.option(
    "--log",
    "log_path",
    default=None,
    help="Path to the evidence log file (default: data/evidence.jsonl).",
)
def process(meeting_id: str, text: str, out: str | None, log_path: str | None) -> None:
    """Process a meeting text file into a structured record."""
    try:
        raw_text = load_meeting_text(text)
    except (FileNotFoundError, ValueError) as exc:
        click.echo(f"Error: {exc}", err=True)
        sys.exit(1)

    record = extract_meeting_record(meeting_id, raw_text)
    path = save_meeting(record, base=out)
    log_processing(meeting_id, log_path=log_path)

    click.echo(f"Meeting record saved to {path}")
    click.echo(record.to_json())


@cli.command()
@click.option(
    "--meeting-id",
    required=True,
    help="Identifier of the meeting to query.",
)
@click.option(
    "--question",
    required=True,
    help="Question to ask about the meeting.",
)
@click.option(
    "--data-dir",
    default=None,
    help="Base directory for stored meeting JSON files (default: data/meetings).",
)
@click.option(
    "--log",
    "log_path",
    default=None,
    help="Path to the evidence log file (default: data/evidence.jsonl).",
)
def query(meeting_id: str, question: str, data_dir: str | None, log_path: str | None) -> None:
    """Query a stored meeting record."""
    try:
        record = load_meeting(meeting_id, base=data_dir)
    except FileNotFoundError as exc:
        click.echo(f"Error: {exc}", err=True)
        sys.exit(1)

    response = answer_query(record, question)
    outcome = "no_answer_found" if response.evidence is None else "answered"
    log_query(meeting_id, question, outcome, log_path=log_path)

    click.echo(response.to_json())


if __name__ == "__main__":
    cli()
