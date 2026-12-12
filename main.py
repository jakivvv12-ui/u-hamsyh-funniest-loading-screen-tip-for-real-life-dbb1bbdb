import os

TIP = (
    "Tip: Your laundry chair is not a wardrobe, it's a save point for "
    "clothes too clean to wash and too dirty to hang."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TIP + "\n")


if __name__ == "__main__":
    main()
