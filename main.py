import os

TEXT = (
    "I didn't forget. I remembered at 9:15, 11:40, and 3:02, and each time "
    "I chose the smaller shame of later. Tomorrow-me keeps getting the bill."
)


def main():
    assert 1 <= len(TEXT) <= 280, len(TEXT)
    assert "\n" not in TEXT and "  " not in TEXT
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
