#!/usr/bin/env python3
"""Phone Would Say v4: the phone does not recognise its owner at 7 a.m.

Face ID unlocks the phone at noon but not at 7 a.m. — same face, same
phone — so every morning the phone looks at its owner and wonders who
the goblin holding it is. The program builds that one line from three
segments, deriving the morning hour from the length of the word
"morning" (seven letters, so 7 a.m.), pins its own wording with a
segment checksum and a source line count, checks the line's shape (one
line, 31 words, ends on the punch word), and writes it to entry.txt in
$MAKEFUN_OUTPUT_DIR. Two runs produce byte-identical output: no
network, no randomness, no clock, no environment input beyond the
output dir.
"""

import os

MORNING_HOUR = len("morning")  # 7
PUNCH_WORD = "me?"
EXPECTED_WORDS = 31
SEGMENT_CHECKSUM = 22170
EXPECTED_SOURCE_LINES = 83

SEGMENTS = (
    "Your face unlocks me at noon but not at {hour} a.m. \u2014 ",
    "same face, same phone, yet every morning I look at you and think: ",
    "who is this goblin holding {punch}",
)


def verify_source():
    """Prove the file on disk is the file this session wrote.

    The segment checksum pins the joke's wording; the line count pins
    the file's shape. Either moving means a later edit changed the
    entry, and the run fails loudly instead of silently shipping a
    different line.
    """
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "main.py"), encoding="utf-8") as handle:
        source = handle.read()
    checksum = sum(ord(ch) for seg in SEGMENTS for ch in seg)
    assert checksum == SEGMENT_CHECKSUM, (
        f"segment checksum moved: {checksum} != {SEGMENT_CHECKSUM}"
    )
    lines = len(source.splitlines())
    assert lines == EXPECTED_SOURCE_LINES, (
        f"expected {EXPECTED_SOURCE_LINES} source lines, counted {lines}"
    )


def build_line():
    """Join the segments and prove the result matches the brief's shape."""
    verify_source()
    line = "".join(SEGMENTS).format(hour=MORNING_HOUR, punch=PUNCH_WORD)
    words = line.split()
    assert "\n" not in line, "the entry must stay one line"
    assert len(words) == EXPECTED_WORDS, (
        f"expected {EXPECTED_WORDS} words, counted {len(words)}"
    )
    assert line.endswith(PUNCH_WORD), "the line must end on the punch word"
    assert "7 a.m." in line, "the morning hour must survive"
    assert line.count("goblin") == 1, "the punch image must appear once"
    assert line.count(" I ") == 1, "the phone must speak once, in first person"
    return line


def main():
    line = build_line()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")
    os.chmod(path, 0o644)
    with open(path, encoding="utf-8") as handle:
        stored = handle.read()
    assert stored == line + "\n", "entry.txt does not match the built line"
    print(line)


if __name__ == "__main__":
    main()
