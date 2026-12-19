import os

LINE = (
    "At midnight I open the fridge for water and stay for a full "
    "performance review from the leftovers, who have apparently been "
    "documenting my choices."
)


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
