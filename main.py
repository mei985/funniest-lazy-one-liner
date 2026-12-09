"""The Funniest Lazy One-Liner — make.fun entry.

Writes one original lazy one-liner to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt) and prints it. Deterministic by design:
the line is a fixed constant, so every run produces byte-identical
output. No network, no input, no extra dependencies.
"""

import os

ENTRY = "My to-do list has exactly one item — 'do nothing' — and I've been putting it off for weeks."


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
