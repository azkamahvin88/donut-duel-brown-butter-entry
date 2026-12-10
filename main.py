#!/usr/bin/env python3
"""Brown-Butter Vanilla Glazed Donuts — make.fun Donut Duel entry.

Writes the recipe to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
Gate: UTF-8 text, 1-1000 characters, not only whitespace.
"""

import argparse
import os
import sys

ENTRY = """Brown-Butter Vanilla Glazed Donuts - makes 12 rings.

Dough: 500 g bread flour, 7 g instant yeast, 60 g sugar, 8 g salt, 240 ml warm milk (37°C), 1 egg + 1 yolk, 50 g soft butter.
Glaze: 60 g butter, 150 g icing sugar, 2 tbsp milk, 1 tsp vanilla extract.

1. Mix flour, yeast, sugar and salt. Add milk, egg and yolk; knead 8 minutes until smooth, then knead in the butter, 2 minutes more.
2. Cover and rise 60-90 minutes until doubled in size.
3. Roll 1.5 cm thick. Cut 12 rings with an 8 cm cutter and a 3 cm hole. Rest 30 minutes until puffy.
4. Heat oil to 175°C. Test with a scrap of dough: it should sizzle and rise at once. Fry 3-4 at a time, 60-90 seconds a side, until deep golden. Drain on paper.
5. Melt the butter and cook 3-4 minutes until nutty and amber. Whisk in icing sugar, milk and vanilla. Dip the warm donuts, set 10 minutes, and eat the same day."""


def main() -> int:
    parser = argparse.ArgumentParser(description="Write the donut recipe entry.")
    parser.add_argument(
        "--validate",
        action="store_true",
        help="Write the entry and verify it by reading it back.",
    )
    args = parser.parse_args()

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    # MAKEFUN_OUTPUT_DIR names a directory; a trailing .txt value is
    # accepted as a full file path for convenience.
    if out_dir.endswith(".txt"):
        out_path = out_dir
    else:
        out_path = os.path.join(out_dir, "entry.txt")

    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)

    if args.validate:
        with open(out_path, "r", encoding="utf-8") as f:
            back = f.read()
        if back != ENTRY:
            print("VALIDATE FAILED: read-back does not match ENTRY", file=sys.stderr)
            return 1
        n = len(ENTRY)
        if not (1 <= n <= 1000) or not ENTRY.strip():
            print(f"VALIDATE FAILED: {n} characters outside gate 1-1000", file=sys.stderr)
            return 1
        print(f"VALIDATE OK: {n} characters, {len(ENTRY.encode('utf-8'))} bytes -> {out_path}")
        return 0

    print(f"Wrote {len(ENTRY)} characters -> {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
