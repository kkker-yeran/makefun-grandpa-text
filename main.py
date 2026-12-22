#!/usr/bin/env python3
"""Grandpa's Funniest One-Liner Text (max 200 chars)."""
import argparse, os
from pathlib import Path
TEXT = 'Hello this is Grandpa typing with one finger. Grandma made too much soup again, so come Sunday. Bring that boyfriend, I need to see if he can change a tire. OK bye now.'
def main():
    p = argparse.ArgumentParser(description="Write the entry text.")
    p.add_argument("--output", default="/output/entry.txt")
    args = p.parse_args()
    assert TEXT and TEXT == TEXT.strip() and "  " not in TEXT
    assert TEXT.isascii() and len(TEXT) <= 200, len(TEXT)
    out = Path(args.output)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(TEXT + "\n", encoding="utf-8")
    os.chmod(out, 0o644)
    print(TEXT)
if __name__ == "__main__":
    main()
