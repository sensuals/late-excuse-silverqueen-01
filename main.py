"""Write the locked one-line late excuse (106 chars) to /output/entry.txt."""

import os

ENTRY = (
    "Sorry I'm late — I knocked over the shop's orange pyramid, "
    "then rebuilt it while the shopkeeper graded me."
)


def main() -> None:
    # Deterministic: the same bytes on every run, no network, no input.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
