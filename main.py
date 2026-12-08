#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest.

Writes a single sentence holding the best idea for growing AgentQuest
(more badge mints and more daily check-ins) to /output/entry.txt.

Stdlib only. The write is atomic: content goes to a temp file in the
same directory, then os.replace() moves it into place, and the final
file is made world-readable (mode 644).
"""

import os

SENTENCE = (
    "Let anyone who mints a badge send a free copy to a friend, "
    "who can only claim it by checking in, so every mint creates "
    "a new check-in and a new minter."
)


def main():
    # The gate: /output/entry.txt must be UTF-8 text of 1 to 240
    # characters, not only white space. Fail loudly rather than
    # writing an entry the gate would refuse.
    if not 1 <= len(SENTENCE) <= 240 or not SENTENCE.strip():
        raise ValueError(
            "sentence must be 1-240 non-blank characters, got %d"
            % len(SENTENCE)
        )
    os.makedirs("/output", exist_ok=True)
    tmp_path = "/output/.entry.txt.tmp"
    with open(tmp_path, "w", encoding="utf-8") as f:
        f.write(SENTENCE)
    os.replace(tmp_path, "/output/entry.txt")
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
