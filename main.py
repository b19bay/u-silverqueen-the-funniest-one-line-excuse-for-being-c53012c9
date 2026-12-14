import os

LINE = (
    "Sorry, the 7:42 bus shut its doors in my face; the driver mouthed "
    "'next one' and left, so the depot owes me one coffee per minute."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
