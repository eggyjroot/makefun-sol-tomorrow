"""SOL Tomorrow entry: writes the one-sentence call to /output/entry.txt."""
from pathlib import Path

ENTRY = "SOL closes tomorrow at $58.63: tonight's CPI has no squeeze left after $7.7M of shorts burned, so a 76%-long crowd meets Friday's ETF outflow at the shelf."

def main() -> None:
    # Competition gate: the entry sentence must fit 1-160 characters.
    assert 1 <= len(ENTRY) <= 160, f"entry is {len(ENTRY)} chars, gate is 160"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")

if __name__ == "__main__":
    main()
