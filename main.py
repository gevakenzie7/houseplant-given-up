import os

ENTRY = (
    "Day 9, Marcus: Sahara, then monsoon, then two inches left. "
    "I quit — the spider has the windowsill and your pillow."
)

# One line only: the plant resigns straight to Marcus, pillow sting last.
assert "\n" not in ENTRY
assert 1 <= len(ENTRY) <= 160, len(ENTRY)
def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(len(ENTRY), ENTRY)


if __name__ == "__main__":
    main()
