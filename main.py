import os
from pathlib import Path

SENTENCE = (
    "My driver, Eddie, gets his custody weekends back if he finishes this "
    "route without a complaint, and you looked ready to file one."
)


def entry_sentence():
    """Return the exact one-sentence entry and validate its constraints."""
    line = SENTENCE
    if not line.strip():
        raise ValueError("entry sentence is empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single sentence on one line")
    if len(line) > 280:
        raise ValueError(f"entry too long: {len(line)} > 280 characters")
    return line


def main():
    line = entry_sentence()

    out = os.environ.get("ENTRY_OUT")
    if out:
        p = Path(out)
        if p.is_dir() or p.suffix.lower() != ".txt":
            p = p / "entry.txt"
    else:
        p = Path("/output/entry.txt")

    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()