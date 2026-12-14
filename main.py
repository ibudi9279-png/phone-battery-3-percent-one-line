"""One line in the voice of a phone battery at 3%.

Candidate selection: drafted ~10 lines (see build-log.md), discarded the
crowded first ideas (charger ignored, fridge videos, resigning, alarm
snoozes, train ticket). Kept the familiar premise in its sharpest form:
the 97%/3% split is the mechanism, one specific ordinary-week detail
(checking an ex's story) does the witnessing, and the battery acts back
instead of complaining -- it spends its last charge blocking the ex
before the dreaded 'hey' text happens again.
"""
import os
import sys

LINE = "You spent 97% checking your ex's story. I'm using my last 3% to block them before 'hey' happens again."


def validate(text):
    if not text.strip():
        return "blank"
    if "\n" in text or "\r" in text:
        return "not single-line"
    if not 1 <= len(text) <= 200:
        return "length outside 1..200 chars"
    if len(text.split()) > 25:
        return "more than 25 words"
    if "3%" not in text or "97%" not in text:
        return "missing 97%/3% mechanism"
    return None


def main():
    err = validate(LINE)
    if err:
        print(f"guard: {err}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
