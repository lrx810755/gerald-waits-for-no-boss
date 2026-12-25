"""Write the late-to-work excuse this entry is built around.

The excuse is 137 characters, inside the 140-character limit.
"""

import os
from pathlib import Path

LINE = (
    "At 8:47 on Mill Street my bus stopped for 11 ducklings; the driver "
    "counted twice, then said, 'Gerald waits for no boss — sorry I'm late.'"
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
