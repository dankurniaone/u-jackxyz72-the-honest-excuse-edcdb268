import os
from pathlib import Path

LINE = (
    "Sorry, I said 'two hours' in Monday's meeting just to end it, "
    "then spent three days defending that number instead of asking for help."
)


def main():
    assert LINE.strip() == LINE
    assert "\n" not in LINE and "  " not in LINE
    assert 1 <= len(LINE) <= 280
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
