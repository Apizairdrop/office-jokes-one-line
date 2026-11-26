"""Office Jokes one-liner — make.fun entry.

Writes exactly one joke line (103 characters) to /output/entry.txt.
Nothing else is written to the entry file.
"""

import os

# The single joke line written to the entry file — kept verbatim (103 chars).
JOKE = "My calendar finally showed a free hour, so I booked a meeting with myself — and I still turned up late."

OUTPUT_PATH = "/output/entry.txt"

# The gate: /output/entry.txt must be UTF-8 text of 1 to 199 characters,
# not only white space, and a single line — nothing else in the entry.
assert JOKE == JOKE.strip(), "joke must have no leading/trailing whitespace"
assert "\n" not in JOKE, "joke must be a single line"
assert 1 <= len(JOKE) <= 199, "joke must be 1-199 characters"


def main():
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
