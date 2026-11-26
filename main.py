# SPDX-License-Identifier: MIT
"""The Dog Reviews the Mailman — one-line entry.

Writes the dog's one-star review of the mailman to the grader's
output file. The output directory comes from the MAKEFUN_OUTPUT_DIR
environment variable (the grader mounts it at /output); it falls back
to /output so the entry also works locally. The repository itself is
mounted read-only during grading, so this program never writes inside
the repo.
"""

import os

# One concrete grievance (the mailman slips paper through the slot
# every morning) with the twist in the final words: tomorrow the dog
# eats the mailman, not the letter. Line length: 138 characters,
# well under the 200-character gate.
LINE = "One star. The mailman slips paper through my slot every morning like he owns the house. I ate his last letter. Tomorrow I eat the mailman."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
