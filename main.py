#!/usr/bin/env python3
"""When the Wi-Fi dies: one sentence, one plan, no links.

Step one is the ancient router ritual, performed with the patience
of a debt collector. Step two is the fridge. Step three, entirely
by accident, is remembering that other people live in the house.
"""

import sys
from pathlib import Path

LIMIT = 240
BACKUP_PLAN = (
    "My Wi-Fi plan: unplug the router, count to thirty like it owes "
    "me money, plug it back in, then wander to the fridge and "
    "accidentally have a conversation with my family."
)


class PlanError(ValueError):
    """The plan broke a rule of the bounty."""


def inspect(sentence):
    checks = {
        "empty plan": bool(sentence.strip()),
        "over the 240 cap": len(sentence) <= LIMIT,
        "padded edges": sentence == sentence.strip(),
        "more than one line": "\n" not in sentence and "\r" not in sentence,
        "not one sentence": sentence.endswith(".")
        and sentence.count(".") == 1,
        "carries a link": "http" not in sentence and "www." not in sentence,
    }
    broken = [name for name, ok in checks.items() if not ok]
    if broken:
        raise PlanError("plan failed: " + ", ".join(broken))
    return sentence


def output_path():
    sandbox = Path("/output")
    try:
        sandbox.mkdir(parents=True, exist_ok=True)
        marker = sandbox / ".writable"
        marker.write_bytes(b"1")
        marker.unlink()
        return sandbox / "entry.txt"
    except OSError:
        local = Path("output")
        local.mkdir(exist_ok=True)
        return local / "entry.txt"


def main():
    sentence = inspect(BACKUP_PLAN)
    target = output_path()
    target.write_text(sentence, encoding="utf-8")
    print(
        f"router ritual complete, family located: "
        f"{len(sentence)}/{LIMIT} chars at {target}"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
