"""Write the one-line oversleeping excuse to entry.txt."""

import os

LINE = "Sorry, Bu Ratna, my 5:40 alarm rang inside the rice cooker, where my toddler hid it and declared today a holiday."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
