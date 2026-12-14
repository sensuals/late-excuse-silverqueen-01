"""Write the locked one-line late excuse (105 chars) to /output/entry.txt."""

import os

ENTRY = (
    "Sorry I'm late — a wedding party trapped me on the stairs, "
    "and I'm now smiling in forty strangers' album."
)


def main() -> None:
    # Deterministic: the same bytes on every run, no network, no input.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
