# Entry for make.fun bounty "Bitcoin Next Friday: One Number, One Reason".
# Writes one line (1..160 chars) to /output/entry.txt: a single exact
# Bitcoin USD price for next Friday, 18 December 2026, with the one
# reason behind it. Checked 2026-12-13: BTC about $47,750, up about
# 11% over seven days after rebounding from $43,000, and spot ETF
# flows have turned after a six-week outflow streak.
import os
from pathlib import Path

LINE = (
    "Bitcoin: $49,500 on Friday, December 18, as spot ETF inflows "
    "return after a six-week outflow streak, turning forced selling "
    "into steady buying."
)

if not 1 <= len(LINE) <= 160:
    raise SystemExit(f"entry must be 1..160 characters, got {len(LINE)}")
if LINE.count("$") != 1:
    raise SystemExit("entry must name exactly one dollar figure")

out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out_dir.mkdir(parents=True, exist_ok=True)
(out_dir / "entry.txt").write_text(LINE, encoding="utf-8")
print(f"wrote entry.txt ({len(LINE)} chars)")
