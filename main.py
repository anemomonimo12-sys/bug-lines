import os

ENTRY = "URGENT: Bank froze my card after I reported it stolen from my other pocket"

# Gate: 1-200 characters, not whitespace-only (checked before writing).
assert 1 <= len(ENTRY) <= 200 and ENTRY.strip()


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
