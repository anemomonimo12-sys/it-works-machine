import os

LINE = (
    "It works on my machine — mine still thinks localhost:3000 IS production, "
    "runs seven hours ahead of the server, and at 02:47 nobody had yet "
    "double-clicked Pay in front of the CEO."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
