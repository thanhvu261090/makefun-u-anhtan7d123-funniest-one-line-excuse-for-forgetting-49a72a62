"""Write a one-line excuse for forgetting to reply to a text.

Stdlib only. The entry is a single English sentence within the
200-character gate; it is written to entry.txt in the directory named
by MAKEFUN_OUTPUT_DIR (default /output) and printed to stdout.
"""

import os

ENTRY = "I saw your message, put my phone down to think of something clever, and my sofa swallowed both the phone and the thought."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
