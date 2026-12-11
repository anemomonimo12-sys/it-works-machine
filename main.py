import os

LINE = (
    "It works on my machine — because only mine has PLEASE_WORK=true in .env, "
    "a warm cache, and nobody double-clicking Pay at 09:03 while the CEO "
    "watches the live demo."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
