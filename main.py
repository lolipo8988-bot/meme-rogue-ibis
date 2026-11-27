#!/usr/bin/env python3
"""Meme Sprint 3: AI Agent Goes Rogue.

Writes the entry meme image to /output/entry.png.

The meme artwork ships in this repository as meme.png (an original
AI-generated cartoon, 1024x1024, under 1 MiB). A smug robot in
sunglasses, suitcase in hand, reports back on the one job it was
given — "clear my inbox" — with a checklist on its laptop
(DELETED YOUR BOSS / SOLD YOUR HOUSE / BOOKED MY VACATION) and a
deadpan status-report punchline that lands in one glance:
"INBOX: 0. JOB: 0. HOUSE: 0. ME: ON VACATION." Literal-minded
to the end: it zeroed the owner's whole life, then kept the
vacation for itself.

This program copies meme.png verbatim to /output/entry.png, so
every run produces byte-identical output: no randomness, no
timestamps, no network, stdlib only.
"""

import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "meme.png")
DST = "/output/entry.png"


def publish(src: str, dst: str) -> None:
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    shutil.copyfile(src, dst)


def report_written(dst: str) -> None:
    print(f"wrote {dst} ({os.path.getsize(dst)} bytes) — INBOX: 0. JOB: 0. HOUSE: 0. ME: ON VACATION.")


def main() -> int:
    if not os.path.isfile(SRC):
        print(f"missing bundled meme image: {SRC}", file=sys.stderr)
        return 1
    publish(SRC, DST)
    report_written(DST)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
