import os  # standard library only

FRIDGE_TEXT_PARTS = [
    "3:04am. You opened me, sighed, and closed me like I disappointed you.",
    "Sir, YOU bought the kale.",
    "The cheese is hiding behind it.",
]

def main() -> int:
    os.makedirs("/output", exist_ok=True)
    fridge_text = " ".join(FRIDGE_TEXT_PARTS)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(fridge_text + "\n")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
