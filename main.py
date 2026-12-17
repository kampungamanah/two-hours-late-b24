"""two-hours-late-b24: one perfect excuse, printed on demand.

Entry for the make.fun bounty "Two Hours Late, One Perfect Excuse",
which asks for the text a worker sends their boss after waking up
two hours late, in under 25 words and at most 180 characters.

The winning line was picked from six drafts because it accounts for
the whole morning instead of merely claiming it. The timeline inside
the excuse does the work:

  09:00  the narrator wakes, already late, to water coming from 4B
  09:xx  the leak turns into a favour: Mrs. Park's piano has to move
  10:20  the plumber arrives, and rescue becomes conscription

Oversleeping to 9:00 explains the first lost stretch; the flood and
the piano explain the second; the plumber's 10:20 arrival stamps the
end of it. The last clause is the joke the rest of the text earns:
the professional who was meant to free the narrator instead hands
over a flashlight, so the boss is being texted by a person who is
still, at the moment of typing, somebody else's lighting crew.
"""

import os
from pathlib import Path

# 136 characters, 24 words. Addressed to the boss, opens with the
# apology a panicked texter leads with, and spends its word budget
# on things a judge can picture: a flat number, a named neighbour,
# a piano, two clock times, and one flashlight.
EXCUSE = (
    "Boss, sorry: woke 9:00 to water pouring from 4B, helped Mrs. Park "
    "move her piano, plumber arrived 10:20 and made me hold his flashlight."
)

MAX_CHARS = 180  # the sealed gate rejects anything longer
MAX_WORDS = 25  # the brief says under 25 words; stay strictly below


def validate(text: str) -> None:
    """Fail loudly rather than write an entry the gate would reject."""
    if not text.strip():
        raise ValueError("excuse must not be blank")
    if len(text) > MAX_CHARS:
        raise ValueError(f"excuse is {len(text)} characters, limit is {MAX_CHARS}")
    if len(text.split()) >= MAX_WORDS:
        raise ValueError(f"excuse is {len(text.split())} words, limit is under {MAX_WORDS}")
    if "\n" in text:
        raise ValueError("excuse must be one line, like a real text message")


def main() -> None:
    validate(EXCUSE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(EXCUSE, encoding="utf-8")
    # The grader collects /output as a different user than the one
    # running this program. A file left at mode 0600 would be
    # unreadable to it, so pin the mode to 0644 before exiting.
    os.chmod(target, 0o644)
    print(f"wrote {len(EXCUSE)} characters to {target}")


if __name__ == "__main__":
    main()
