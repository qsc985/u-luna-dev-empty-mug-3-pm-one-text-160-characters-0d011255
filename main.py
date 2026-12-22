"""Empty Mug, 3 PM: one text, 160 characters.

Writes a single text message to /output/entry.txt, as if an empty
coffee mug left on a desk were texting its owner at 3 PM, begging
for an afternoon refill.
"""

import os

TEXT = (
    "hey. your mug. empty since 11, stuck on this desk watching "
    "you cheat on me with that water bottle. it's 3pm. refill me "
    "before i retire as a pen holder."
)


def main() -> None:
    assert 1 <= len(TEXT) <= 160, f"text is {len(TEXT)} characters"
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
