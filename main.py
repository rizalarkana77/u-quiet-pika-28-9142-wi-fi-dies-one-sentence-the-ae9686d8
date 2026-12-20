#!/usr/bin/env python3
"""Wi-Fi Dies, One Sentence: The Funny Backup Plan.

Entry for the make.fun bounty u-quiet-pika-28-9142-wi-fi-dies-one-sentence-the-ae9686d8: one line, at most
240 characters, written to /output/entry.txt.
"""

import sys
from pathlib import Path

PLAN = (
    'My Wi-Fi plan: unplug the router, count to thirty like it owes '
    'me money, plug it back in, then wander to the fridge and '
    'accidentally have a conversation with my family.'
)
MAX_CHARS = 240


def check_entry(text):
    """Return text unchanged, or raise ValueError if it breaks a rule."""
    problems = []
    if not text.strip():
        problems.append("entry is empty")
    if len(text) > MAX_CHARS:
        problems.append(f"entry runs {len(text)} chars, cap is {MAX_CHARS}")
    if text != text.strip():
        problems.append("entry has padding at an edge")
    if "\n" in text or "\r" in text:
        problems.append("entry spills onto a second line")
    if problems:
        raise ValueError("; ".join(problems))
    text.encode("utf-8")
    return text


def pick_destination():
    """Prefer the sandbox output folder, else a local one."""
    sandbox = Path("/output")
    try:
        sandbox.mkdir(parents=True, exist_ok=True)
        probe = sandbox / ".write-probe"
        probe.write_text("ok", encoding="utf-8")
        probe.unlink()
        return sandbox / "entry.txt"
    except OSError:
        local = Path.cwd() / "output"
        local.mkdir(parents=True, exist_ok=True)
        return local / "entry.txt"


def run():
    text = check_entry(PLAN)
    destination = pick_destination()
    destination.write_text(text, encoding="utf-8")
    print(f"entry saved ({len(text)} chars) -> {destination}")
    return 0


if __name__ == "__main__":
    sys.exit(run())
