"""Emit one machine-voiced warning label as a deterministic entry."""

from pathlib import Path

LABEL = "WARNING: 7:42 AM subject texted 'on my way'; location unchanged 17 minutes, shoes still unworn, sofa dent deepening: travel status: imaginary."

PRIMARY_OUTPUT = Path("/output/entry.txt")
FALLBACK_OUTPUT = Path("entry.txt")


def validate(text: str) -> str:
    if not text:
        raise ValueError("label must not be empty")
    if "\n" in text or "\r" in text:
        raise ValueError("label must be a single line")
    if not 1 <= len(text) <= 200:
        raise ValueError("label must be 1-200 characters long")
    return text


def save(text: str) -> None:
    try:
        PRIMARY_OUTPUT.parent.mkdir(parents=True, exist_ok=True)
        PRIMARY_OUTPUT.write_text(text, encoding="utf-8")
    except OSError:
        FALLBACK_OUTPUT.write_text(text, encoding="utf-8")


def main() -> None:
    text = validate(LABEL)
    save(text)
    print(text)


if __name__ == "__main__":
    main()
