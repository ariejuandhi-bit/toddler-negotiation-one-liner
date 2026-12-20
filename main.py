"""Entry for the make.fun bounty: Toddler's One-Line Negotiation.

Running this writes the one-liner to /output/entry.txt.
"""

import os

TEXT = "Five more minutes and the red cup, or I tell Grandma you called her soup 'a warm puddle' again."


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")
    print(TEXT)


if __name__ == "__main__":
    main()
