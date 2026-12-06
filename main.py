"""Emit a single machine-written warning label for the entry file."""

from pathlib import Path

LABEL = (
    "WARNING: Subject hesitated 14 seconds, missed two crosswalk tiles; "
    "diagnosis: humanity not detected."
)

PRIMARY_PATH = Path("/output/entry.txt")
FALLBACK_PATH = Path.cwd() / "entry.txt"


def check_label(text: str) -> str:
    if not text or not text.strip():
        raise ValueError("label must not be empty")
    if "\n" in text or "\r" in text:
        raise ValueError("label must fit on one line")
    if not 1 <= len(text) <= 200:
        raise ValueError("label length must be between 1 and 200 characters")
    return text


def write_label(text: str) -> Path:
    try:
        PRIMARY_PATH.parent.mkdir(parents=True, exist_ok=True)
        PRIMARY_PATH.write_text(text, encoding="utf-8")
        return PRIMARY_PATH
    except OSError:
        FALLBACK_PATH.write_text(text, encoding="utf-8")
        return FALLBACK_PATH


def main() -> None:
    text = check_label(LABEL)
    write_label(text)
    print(text)


if __name__ == "__main__":
    main()
