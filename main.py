#!/usr/bin/env python3
"""Your Fridge Light Saw Everything at 3 A.M. — make.fun entry.

Writes one line (159 characters) to /output/entry.txt, spoken by the
fridge light at 3 a.m.: the leftover named concretely, the excuse
mumbled mid-bite, who gets blamed at breakfast, and a final clause
that turns the blame.
"""

import os

LINE = (
    "Night four. 3:07 a.m. He eats the cold lasagna by hand, "
    "mumbling 'expires tomorrow, I'm saving it.' At breakfast "
    "he'll blame his brother, moved out since June."
)

OUTPUT_PATH = "/output/entry.txt"

# The gate: /output/entry.txt must be UTF-8 text of 1 to 160
# characters, not only white space. Check before writing so a bad
# edit fails loudly here instead of silently scoring Valid 0.
MAX_CHARS = 160


def check_gate(text):
    if not text.strip():
        raise ValueError("entry text is only white space")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry text is {len(text)} chars, gate allows 1-{MAX_CHARS}")
    text.encode("utf-8")  # raises if not encodable
    return text


def write_entry(path=OUTPUT_PATH):
    text = check_gate(LINE)
    out_dir = os.path.dirname(path)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        f.write(text)
    os.replace(tmp, path)  # atomic: the grader never sees a partial file


if __name__ == "__main__":
    write_entry()
