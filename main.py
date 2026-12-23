"""Resolution entry: publish the one-liner to the output folder.

The joke lands because the narrator broke the rule four minutes into
the year and then researched the habit in high definition, in bed.
This script keeps that exact wording intact and only worries about
where the finished text file should be placed.
"""

import os
from pathlib import Path

# Kept verbatim on purpose: punctuation and timing carry the punchline.
BEDTIME_CONFESSION = (
    "My resolution was 'no phone in bed,' and by 12:04 a.m. I was in "
    "bed watching 'how to quit your phone' in 4K, with snacks."
)


def choose_destination() -> Path:
    """Pick the first usable output directory, in priority order."""
    candidates = []
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if configured:
        candidates.append(Path(configured))
    candidates.append(Path("/output"))
    candidates.append(Path("./output"))

    for folder in candidates:
        try:
            folder.mkdir(parents=True, exist_ok=True)
        except OSError:
            continue
        if folder.is_dir() and os.access(folder, os.W_OK):
            return folder / "entry.txt"
    raise RuntimeError("no writable output directory found")


def sanity_check(text: str) -> None:
    """Guard the one-liner against accidental edits before publishing."""
    words = text.split()
    if not 15 <= len(words) <= 35:
        raise ValueError(f"unexpected word count: {len(words)}")
    for anchor in ("12:04 a.m.", "4K", "snacks."):
        if anchor not in text:
            raise ValueError(f"punchline anchor missing: {anchor}")
    if text != text.strip() or "\n" in text:
        raise ValueError("entry must be a single trimmed line")


def publish_line() -> Path:
    sanity_check(BEDTIME_CONFESSION)
    target = choose_destination()
    payload = BEDTIME_CONFESSION + "\n"
    # Write beside the target first, then rename, so a reader never
    # observes a half-written entry if the process dies mid-write.
    staging = target.with_name(target.name + ".tmp")
    staging.write_text(payload, encoding="utf-8")
    os.replace(staging, target)
    # Read back and confirm the bytes on disk match what we intended.
    if target.read_text(encoding="utf-8") != payload:
        raise RuntimeError("read-back mismatch after writing entry")
    return target


if __name__ == "__main__":
    written_to = publish_line()
    print(f"wrote {written_to} ({len(BEDTIME_CONFESSION)} chars)")
