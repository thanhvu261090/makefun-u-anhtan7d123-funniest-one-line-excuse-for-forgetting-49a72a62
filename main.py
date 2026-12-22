"""Write the one-line forgetting-to-reply excuse to entry.txt and print it.

Stdlib only (os). Output directory comes from MAKEFUN_OUTPUT_DIR,
defaulting to /output. The entry is one English sentence, under the
200-character gate.
"""

import os

ENTRY = (
    "Sorry, I read your text, composed a perfect reply in my head, and my "
    "brain filed it under 'sent' — apparently my imagination has read "
    "receipts but no send button."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
