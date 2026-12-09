"""Madam Moiselle perfume: write a short DIY 'inspired by' recipe.

The recipe is a fixed, deterministic string: it recreates the public
scent profile of Madam Moiselle (top: orange, mandarin, bergamot,
orange blossom; heart: Turkish rose, jasmine, ylang ylang, mimosa;
base: patchouli, white musk, vanilla, vetiver, tonka, opoponax) as a
followable home recipe with proportions, maceration steps and safety
notes. The program writes it to /output/entry.txt, or to the directory
named by MAKEFUN_OUTPUT_DIR when that variable is set.
"""

import os

ENTRY = (
    "Madam Moiselle DIY, 30ml alcohol: orange 4,mandarin 3,bergamot 3,"
    "orange blossom 4;Turkish rose 3,jasmine 3,ylang ylang 2,mimosa 2;"
    "patchouli 2,white musk 3,vanilla 2,vetiver 2,tonka 1,opoponax 1. "
    "Macerate 4 wks, shake daily, filter. "
    "Patch-test; never neat; keep from eyes, flame."
)


MAX_CHARS = 280


def main() -> None:
    if len(ENTRY) > MAX_CHARS:
        raise SystemExit(f"entry is {len(ENTRY)} chars, over the {MAX_CHARS} limit")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    print(f"Wrote {len(ENTRY)} characters to {path}")


if __name__ == "__main__":
    main()
