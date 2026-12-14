import os

LINE = (
    "At 2:13 it was 90% done; I rebuilt the last slide 11 times, "
    "so the client gets version one and my perfectionism gets the overtime."
)


def main():
    assert 1 <= len(LINE) <= 280, len(LINE)
    assert "\n" not in LINE and "  " not in LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
