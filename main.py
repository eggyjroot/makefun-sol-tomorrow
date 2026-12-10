"""SOL Tomorrow entry: writes the one-sentence call to /output/entry.txt."""
from pathlib import Path

ENTRY = "SOL Fri $58.85: 76% trapped $63.27, whales 21% long, $26.3M longs/$7.7M; core<.3% fades $60.48-$61.24, unwind;.3%+ breaks $59.44;$58.85 $17M holds, else $58.12."

def main() -> None:
    # Competition gate: the entry sentence must fit 1-160 characters.
    assert 1 <= len(ENTRY) <= 160, f"entry is {len(ENTRY)} chars, gate is 160"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")

if __name__ == "__main__":
    main()
