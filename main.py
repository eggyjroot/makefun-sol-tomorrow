"""SOL Tomorrow entry: writes the one-sentence call to /output/entry.txt."""
from pathlib import Path

ENTRY = "SOL closes tomorrow at $59.15: a 74%-long crowd trapped over $62.94 unwinds at today's 13:30 UTC CPI, ETFs idle since Dec 8's $12.2M exit; shelf bids catch it."

def main() -> None:
    # Competition gate: the entry sentence must fit 1-160 characters.
    assert 1 <= len(ENTRY) <= 160, f"entry is {len(ENTRY)} chars, gate is 160"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")

if __name__ == "__main__":
    main()
