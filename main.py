"""Entry for make.fun competition u-zbgdsb-your-keys-locked-themselves-inside-one-53e88b01.

Title: "Your Keys Locked Themselves Inside - One-Sentence Excuse".

Writes the one-sentence excuse to entry.txt inside $MAKEFUN_OUTPUT_DIR
(or /output when the variable is unset). The text is fixed, so the output
is byte-identical on every run.
"""

import os

ENTRY = (
    "I'm 52 minutes late because my keys formed a tiny brass cult, "
    "locked themselves inside to await the prophecy, and the prophecy "
    "was me standing in the hallway in one sock."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
