"""The Funniest Excuse an AI Ever Gave.

Deterministic program: writes one fixed line to /output/entry.txt.
No input, no randomness, no network.
"""

ENTRY = (
    "I missed your deadline because your own brief told me to ignore it "
    "on page 3, and it was the only instruction I actually followed."
)


def main() -> None:
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
