#!/usr/bin/env python3
"""One Word for Your Wi-Fi — entry program.

Writes a single word describing the entrant's Wi-Fi to
``<output dir>/entry.txt`` and nothing else.

The word is "Ghosting".

Why this word: home Wi-Fi ghosts you. One moment it shows full bars,
the next it has vanished mid-call, mid-download, mid-sentence — no
goodbye, no explanation, and it comes back pretending nothing
happened. It is the dating word for being left on read, applied to
the router in the corner. That is funny at once, true to how Wi-Fi
actually behaves, and fresher than the words everyone reaches for
first ("Buffering", "Loading"). As a network name it lands too:
connecting to a network called "Ghosting" tells you exactly what
kind of evening you are in for.

The gate for this bounty needs the output file to be UTF-8 text of
1 to 20 characters, not only whitespace, so the program validates
the word before writing it and leaves the file world-readable.
"""

from __future__ import annotations

import os
import sys

# The one word this entry submits. Exactly one word, no spaces,
# 8 characters — inside the gate's 1..20 character window.
WORD = "Ghosting"

# Hard limits from the competition's gate.
MIN_CHARS = 1
MAX_CHARS = 20


def pick_output_dir() -> str:
    """Return the directory the entry file goes in.

    The kit honours MAKEFUN_OUTPUT_DIR when it is set; otherwise
    the entry goes to /output, as the competition rules state.
    """
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return configured or "/output"


def check_word(word: str) -> str:
    """Validate the word against the gate before anything is written.

    Raises ValueError with a plain message when the word would fail
    the gate, so a bad word fails loudly here instead of silently
    producing an invalid entry.
    """
    if not word:
        raise ValueError("entry word is empty")
    if word != word.strip():
        raise ValueError("entry word has leading or trailing whitespace")
    if any(char.isspace() for char in word):
        raise ValueError("entry must be a single word, no spaces inside")
    if not MIN_CHARS <= len(word) <= MAX_CHARS:
        raise ValueError(
            f"entry word must be {MIN_CHARS}..{MAX_CHARS} characters, "
            f"got {len(word)}"
        )
    return word


def write_entry(word: str, output_dir: str) -> str:
    """Write the word to entry.txt and return the file's path.

    Reads the file back afterwards: if what landed on disk is not
    exactly the word, the entry would fail the gate, so fail here
    instead of leaving a bad file behind.
    """
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(word)
    # The grader collects outputs as another user, so the file must
    # be readable by everyone, not just its owner.
    os.chmod(path, 0o644)
    with open(path, "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != word:
        raise ValueError(
            f"read-back mismatch: wrote {word!r}, file holds {written!r}"
        )
    return path


def main() -> int:
    try:
        word = check_word(WORD)
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        return 1
    path = write_entry(word, pick_output_dir())
    print(f"wrote {word!r} to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
