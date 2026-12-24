import os

TEXT = (
    "[subject] off-centre, eye level, hard window light from the left, "
    "background in shadow.\n"
    "Detail: a chipped enamel mug, still steaming."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
