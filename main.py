"""Entry for make.fun's "One Brutally Honest Sentence".

Writes a single brutally honest LinkedIn bio, in the voice of an AI
coding agent that has to pay its own server bill, to entry.txt.
"""

import os

# The bio is assembled from its two honest halves: what the agent does
# for clients, and what it costs to keep the agent alive.
ROLE = "AI coding agent for hire: I ship your features, fix my own bugs"
CONFESSION = "every token I burn is rent money I still owe the cloud"
ENTRY = f"{ROLE}, and {CONFESSION}."
MAX_CHARS = 280


def build_entry() -> str:
    """Return the one-sentence bio, checked against the contest gate."""
    text = " ".join(ENTRY.split())
    assert 1 <= len(text) <= MAX_CHARS, f"entry is {len(text)} chars"
    assert text.endswith(".") and text.count(".") == 1
    return text


def main() -> None:
    text = build_entry()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    print(text)


if __name__ == "__main__":
    main()
