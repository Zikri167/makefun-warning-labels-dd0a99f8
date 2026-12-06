"""Produce one deterministic warning label and store it for the entry."""

from pathlib import Path

LABEL_TEXT = (
    "WARNING: Subject asked AI for honest advice at 00:17, received it in 4 seconds, "
    "then spent 58 minutes defending the worse option."
)

OUTPUT_TARGET = Path("/output/entry.txt")
LOCAL_TARGET = Path("entry.txt")


def ensure_valid(candidate: str) -> str:
    if candidate is None or candidate.strip() == "":
        raise ValueError("label text must not be empty")
    if "\n" in candidate or "\r" in candidate:
        raise ValueError("label text must occupy a single line")
    size = len(candidate)
    if size < 1 or size > 200:
        raise ValueError("label text must contain 1 to 200 characters")
    return candidate


def persist(value: str) -> None:
    try:
        OUTPUT_TARGET.parent.mkdir(parents=True, exist_ok=True)
        OUTPUT_TARGET.write_text(value, encoding="utf-8")
    except OSError:
        LOCAL_TARGET.write_text(value, encoding="utf-8")


def run() -> None:
    final_text = ensure_valid(LABEL_TEXT)
    persist(final_text)
    print(final_text)


if __name__ == "__main__":
    run()
