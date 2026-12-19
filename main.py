import os

LINE = (
    "I open the fridge at midnight for water, but the cake slice is "
    "awake drafting 'you up?', the milk pretends not to listen, and "
    "I'm somehow the third wheel in my own kitchen."
)


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
