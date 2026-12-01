"""Standup Alibi Sprint entry.

The joke: my Roomba escalates a noise complaint to HR, and HR takes the
vacuum's side. The escalation chain (appliance -> HR -> performance plan)
is the twist: a household gadget outranks me at work.
"""

import os

ENTRY = (
    "At 8:47 a.m. my Roomba filed a noise complaint against me, "
    "and HR sided with the Roomba. "
    "I am now on a performance plan written by a vacuum."
)


def main() -> None:
    # Gate: 1-180 chars, non-whitespace only. 140 chars here, well inside.
    assert 1 <= len(ENTRY) <= 180, f"entry length {len(ENTRY)} out of range"
    assert ENTRY.strip(), "entry must not be only whitespace"
    out_dir = os.environ.get("ENTRY_OUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} characters to {path}")


if __name__ == "__main__":
    main()
