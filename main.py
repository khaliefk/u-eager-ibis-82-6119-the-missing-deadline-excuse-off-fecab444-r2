"""The Missing Deadline Excuse-Off: write the entry line to /output/entry.txt."""

import os

ENTRY = "Sorry, I delegated the deadline to three subagents, compaction lost the handoff, and all three confidently reported me as the blocker."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
