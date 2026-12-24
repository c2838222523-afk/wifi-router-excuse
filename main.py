"""Wi-Fi router excuse: one line, <=160 chars. Minimalism is the joke."""
import os

ENTRY = "Lag."


def main() -> None:
    # Competition contract: single line, at most 160 characters.
    assert ENTRY and "\n" not in ENTRY and "\r" not in ENTRY
    assert len(ENTRY) <= 160, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
