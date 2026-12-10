"""SOL Tomorrow entry: writes the one-sentence call to /output/entry.txt."""
from pathlib import Path

ENTRY = "SOL tomorrow $58.85: $7.5M shorts burned, longs below 5x shorts above. Soft hits $60.63 asks ($22.9M), hot dumps longs; 76% longs wait, neutral ETF adds no bid."

def main() -> None:
    # Competition gate: the entry sentence must fit 1-160 characters.
    assert 1 <= len(ENTRY) <= 160, f"entry is {len(ENTRY)} chars, gate is 160"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")

if __name__ == "__main__":
    main()
