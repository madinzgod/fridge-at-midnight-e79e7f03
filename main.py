import os

LINE = (
    "I open the fridge at midnight for water and end up in a custody "
    "hearing over a yogurt that expired during a previous "
    "administration."
)


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
