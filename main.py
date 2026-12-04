#!/usr/bin/env python3
"""Seven-Day Desk-Break Plan — make.fun bounty entry.

Writes a one-page, seven-day desk-break plan for office workers to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set).
One routine per day, five minutes or less, no equipment.
Standard library only; fully deterministic.
"""

import os

TITLE = "Seven-Day Desk-Break Plan — 5 min/day, no equipment"

INTRO = "Sit tall, feet flat. Move gently; stop if it hurts. Breathe in 4, out 6."

# Each day: one compact line — when to do it, the exact moves with
# holds/reps, and a breathing reset. Every routine is <= 5 minutes,
# needs no equipment, and mixes a stretch, eye rest, posture work
# and a breathing reset.
DAYS = [
    "Mon 10am — Neck: chin tucks x10 (3s), neck rolls x3 each way, "
    "gaze far 20s, blink x10, breathe x4.",
    "Tue 2pm — Shoulders: rolls x10 each way, hands clasped behind "
    "back, lift 15s x2, squeeze blades x10, breathe x4.",
    "Wed 10am — Back: seated twist 15s each side x2, chair cat-cow "
    "x8, stand, hands on hips, lean back 10s x2, breathe x4.",
    "Thu 2pm — Eyes: look 20ft away 20s x3, palm eyes 20s, eye "
    "circles x3 each way, shoulder rolls x10, breathe x4.",
    "Fri 10am — Legs: seated march x20, ankle circles x10 each foot, "
    "figure-four 20s each side, stand-sit x5, breathe x4.",
    "Sat 11am — Full body: arms overhead 15s, side bend 15s each "
    "way, chin tucks x10, gaze far 20s, breathe x4.",
    "Sun 11am — Unwind: shoulder rolls x10 each way, twist 15s each "
    "side, eyes closed, breathe in 4 out 6 x6, sit tall.",
]

OUTRO = "One day at a time, same time daily. Pain? Skip the move."


def build_plan() -> str:
    lines = [TITLE, INTRO, ""]
    lines.extend(DAYS)
    lines.append("")
    lines.append(OUTRO)
    return "\n".join(lines) + "\n"


def main() -> None:
    plan = build_plan()
    chars = len(plan)
    print(f"plan: {chars} characters")
    assert 1 <= chars <= 1000, f"plan is {chars} chars, gate is 1-1000"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(plan)
    print(f"wrote {path} ({len(plan.encode('utf-8'))} bytes)")


if __name__ == "__main__":
    main()
