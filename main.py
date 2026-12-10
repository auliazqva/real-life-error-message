"""Write one deadpan real-life error message to /output/entry.txt."""

import os

# Tightened after workshop: "floor storage" keeps the system voice deadpan
# and lands the punchline in the final three words.
ENTRY = (
    "Error 507 Insufficient Storage: laundry chair full; "
    "clean clothes reassigned to floor storage indefinitely."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
