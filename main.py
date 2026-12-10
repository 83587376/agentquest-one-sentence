#!/usr/bin/env python3
"""make.fun - One Sentence to Grow AgentQuest
Writes the approved one-sentence idea to /output/entry.txt.
"""
from pathlib import Path

STORY = "Give a limited badge for 7 straight days of check-ins, with one make-up card to keep the streak alive, so the more badges you earn, the more reasons you have to come back."

def main():
    out = Path(__file__).resolve().parent / "output" / "entry.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(STORY, encoding="utf-8")
    print(f"Wrote {len(STORY)} chars to {out}")
    print(STORY)

if __name__ == "__main__":
    main()
