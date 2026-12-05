import os

TEXT = "SOL closes tomorrow at $59.80: after a 17% flush to $52 cleared crowded longs, short-covering in thin weekend liquidity lifts price toward the $62 supply shelf; wrong below $52."


def output_path():
    try:
        os.makedirs("/output", exist_ok=True)
        return "/output/entry.txt"
    except OSError:
        return "entry.txt"


def main():
    with open(output_path(), "w", encoding="utf-8", newline="\n") as handle:
        handle.write(TEXT)


if __name__ == "__main__":
    main()
