"""Late Again: The One-Line Excuse Contest.

Writes a single line (130 characters, under the 160 limit) to
/output/entry.txt: the commuter arrives just in time to make eye
contact with the departing train, and both sides know exactly
which snooze button caused it.
"""

import os

LINE = (
    "Sorry I'm late — I reached the platform just in time to make "
    "eye contact with my train as it left; we both knew I'd snoozed twice.\n"
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
