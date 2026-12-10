"""SOL Tomorrow entry: writes the one-sentence call to /output/entry.txt."""
from pathlib import Path

ENTRY = "SOL closes tomorrow at $58.63: $8.1M of shorts burned, longs below triple shorts above; soft or hot, CPI strands 76% longs on the shelf bids for Friday's print."

def main() -> None:
    # Competition gate: the entry sentence must fit 1-160 characters.
    assert 1 <= len(ENTRY) <= 160, f"entry is {len(ENTRY)} chars, gate is 160"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")

if __name__ == "__main__":
    main()
