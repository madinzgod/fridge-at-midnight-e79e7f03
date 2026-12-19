import os

LINE = (
    "At midnight the fridge light comes on like an interrogation lamp, "
    "and I confess to a slice of cheese I had not even decided to eat "
    "yet."
)


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
