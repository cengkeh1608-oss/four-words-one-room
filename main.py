import os

CONTEXT = "We were searching the kitchen for the missing rent money."
QUOTE = "\"I moved it. For safekeeping. It's in my— okay. I spent forty. Sorry.\""
TEXT = CONTEXT + " " + QUOTE


def main():
    assert 1 <= len(TEXT) <= 140, len(TEXT)
    assert TEXT.strip()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
