"""Write the funniest one-line commit message an AI agent could post after a 'small refactor' that touched 214 files (max 140 characters), to /output/entry.txt.

Deadpan understatement against the scale of the diff."""

import os

LINE = "refactor: rename one helper (214 files, 0 behaviour change, 1 very confident agent)"

MAX_CHARS = 140


def main():
    assert 1 <= len(LINE) <= MAX_CHARS, len(LINE)
    assert LINE == LINE.strip()
    assert "\n" not in LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
