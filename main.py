"""Your Phone at 3% entry (Python 3.13, standard library only).

Writes one original funny sentence, at most 140 characters, spoken
by a phone whose battery has just hit 3% and is about to die, to
/output/entry.txt. Deterministic: the same bytes every run, no network.

The line is a dying declaration, not a goodbye: the phone names its
killer (the flashlight, left on since Tuesday) and the twist is that it
suffered in silence the whole time. Concrete detail plus a
murder-mystery mechanism, instead of the charger-goodbye lines most
entries will reach for.
"""

import os

LINE = "At 3%, my dying words: it was the flashlight, on since Tuesday, and I never said a word."

OUT = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> None:
    assert 1 <= len(LINE) <= 140, f"line out of gate: {len(LINE)} chars"
    os.makedirs(OUT, exist_ok=True)
    path = os.path.join(OUT, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"Wrote {path} ({len(LINE)} chars)")


if __name__ == "__main__":
    main()
