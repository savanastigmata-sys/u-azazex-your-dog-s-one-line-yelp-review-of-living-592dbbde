import os

LINE = (
    "4 stars: Dave hides my pill in cheese like I can't count, then eats "
    "cheese himself at midnight in the fridge light; still, my name in his "
    "sleepy voice would get him adopted again."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
