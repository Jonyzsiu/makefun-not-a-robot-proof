"""Funniest "I'm Not a Robot" proof.

The line is a confession dressed as a proof: twenty minutes spent
convincing a CAPTCHA of my humanity, undone by the most human reflex
of all — waving at a traffic light in a photo. The joke works because
the failure itself is the proof: no bot would wave. One sentence,
25 words, no links, no wallet addresses. Written to /output/entry.txt
for the judge.
"""

import re
from pathlib import Path

OUT = Path("/output/entry.txt")
MAX_LENGTH = 250
MAX_WORDS = 25

# A link or a wallet address would break the brief, so refuse them here
# instead of trusting the sentence to stay clean.
FORBIDDEN = re.compile(r"https?://|www\.|\b0x[0-9a-fA-F]{4,}\b")


def validate_line(line: str) -> str:
    """Gate guard: the sealed scorer only accepts 1-250 chars of real text."""
    if not line.strip():
        raise SystemExit("line is blank")
    if len(line) > MAX_LENGTH:
        raise SystemExit(f"line is {len(line)} chars, must be 1-{MAX_LENGTH}")
    if len(line) < 1:
        raise SystemExit("line is empty")
    if "\n" in line:
        raise SystemExit("line must be a single line")
    if FORBIDDEN.search(line):
        raise SystemExit("line must not contain a link or wallet address")
    if len(line.split()) > MAX_WORDS:
        raise SystemExit(f"line is {len(line.split())} words, must be at most {MAX_WORDS}")
    if not line.rstrip().endswith((".", "!", "?")):
        raise SystemExit("line must end as one finished sentence")
    return line


# Beat 1: the setup — twenty minutes of earnest human effort.
SETUP = "I spent twenty minutes proving to a CAPTCHA that I am human"
# Beat 2: the turn — the proof collapses on the most human reflex of all.
TURN = "then failed the 'select all traffic lights' test because I waved at one"


def build_line() -> str:
    return f"{SETUP}, {TURN}."


def main() -> None:
    line = validate_line(build_line())
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(line, encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
