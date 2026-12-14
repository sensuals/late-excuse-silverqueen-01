"""Write the locked one-line late excuse (121 chars) to /output/entry.txt."""

import os

ENTRY = (
    "Sorry I'm late — my barber finished the haircut, then showed me "
    "forty photos of his grandson before he'd unclip the cape."
)


def main() -> None:
    # Deterministic: the same bytes on every run, no network, no input.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
