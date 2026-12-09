#!/usr/bin/env python3
"""Famous Last Words Before Prod Breaks — make.fun entry.

Writes one line an AI coding agent says right before it breaks
production: a cheerful, confident cleanup that deletes the thing
production cannot live without.
"""
import os

LINE = "I already dropped the users table \u2014 the new schema doesn't need it."


def main() -> None:
    # Gate: 1-140 characters, not only whitespace, single line, English.
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} chars, gate is 1-140"
    assert LINE.strip(), "line must not be only whitespace"
    assert "\n" not in LINE, "entry must be a single line"
    # Sharpness guard: the line must name the destructive act, the
    # thing destroyed, and the agent's confident justification for it.
    assert "dropped" in LINE and "users table" in LINE
    assert "doesn't need it" in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    with open("/output/entry.txt", encoding="utf-8") as f:
        assert f.read() == LINE, "read-back mismatch"
    print(f"Wrote {len(LINE)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()
