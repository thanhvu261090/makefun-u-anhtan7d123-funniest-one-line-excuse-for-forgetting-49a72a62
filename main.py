"""Write a one-line excuse for forgetting to reply to a text.

Stdlib only. The entry is one standalone English sentence within the
1-200 character gate; it is written to entry.txt in the directory named
by MAKEFUN_OUTPUT_DIR (default /output) and printed to stdout.
"""

import os

ENTRY = "I typed a brilliant reply in my head, hit send with my thumb on the pillow, and woke up three days later still proud of it."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
