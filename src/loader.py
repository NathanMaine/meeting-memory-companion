"""Meeting text loader -- reads raw meeting text from a file."""

from pathlib import Path


def load_meeting_text(path: str) -> str:
    """Load meeting text from a file path.

    Args:
        path: Path to a plain-text meeting file.

    Returns:
        The full text content of the file.

    Raises:
        FileNotFoundError: If the file does not exist.
        ValueError: If the file is empty.
    """
    file_path = Path(path)
    if not file_path.exists():
        raise FileNotFoundError(f"Meeting text file not found: {path}")

    text = file_path.read_text(encoding="utf-8")
    if not text.strip():
        raise ValueError(f"Meeting text file is empty: {path}")

    return text
