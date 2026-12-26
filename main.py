"""One-line excuse blurted out after dozing off in a work meeting."""

import os

# 132 characters, within the 160-character single-line gate.
ENTRY = (
    "I wasn't asleep, I was just giving that budget slide one very slow, "
    "respectful nod—the snort at the bottom was me getting emotional."
)

OUTPUT_FILE = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_FILE), exist_ok=True)
    with open(OUTPUT_FILE, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
