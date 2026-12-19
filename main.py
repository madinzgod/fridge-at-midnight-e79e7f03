import os

LINE = (
    "Opening the fridge at midnight is visiting relatives: the good "
    "stuff hides, the mystery casserole demands a hug, and I leave "
    "carrying something I never asked for."
)


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
