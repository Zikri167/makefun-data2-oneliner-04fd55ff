import os

LINE = "All variables are data2 because autocomplete is now correct 100% of the time, which is the first metric in this codebase to reach 100%."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
