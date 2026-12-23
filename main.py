#!/usr/bin/env python3
"""The Resolution I Already Broke: print and save exactly one line (at most 160 characters)."""
import os
from pathlib import Path

LINE = 'My resolution was 'no phone in bed,' and by 12:04 a.m. I was in bed watching 'how to quit your phone' in 4K, with snacks.'
LIMIT = 160


def output_dir() -> Path:
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return Path(env)
    default = Path("/output")
    try:
        default.mkdir(parents=True, exist_ok=True)
        if os.access(default, os.W_OK):
            return default
    except OSError:
        pass
    return Path("output")


def main() -> None:
    assert 1 <= len(LINE) <= LIMIT, f"line is {len(LINE)} chars, limit {LIMIT}"
    assert "\n" not in LINE and LINE == LINE.strip()
    out = output_dir()
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
