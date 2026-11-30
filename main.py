"""Donut Duel entry packager.

Reads the recipe from entry.txt beside this script, checks it against the
competition gate (UTF-8 text, 1..1000 characters), and stages it into the
output directory as entry.txt.
"""
import json
import os
import shutil
from pathlib import Path

GATE_MAX = 1000
GATE_MIN = 1
COMPETITION = "u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731"


def source_file() -> Path:
    here = Path(__file__).resolve().parent
    return here / "entry.txt"


def output_dir() -> Path:
    staging = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
    staging.mkdir(parents=True, exist_ok=True)
    return staging


def check_text(raw: str):
    problems = []
    stripped = raw.strip()
    if not stripped:
        problems.append("blank entry")
    size = len(raw)
    if size < GATE_MIN or size > GATE_MAX:
        problems.append(f"length {size} outside {GATE_MIN}..{GATE_MAX}")
    return problems


def stage() -> dict:
    src = source_file()
    text = src.read_text(encoding="utf-8")
    issues = check_text(text)
    if issues:
        return {"ok": False, "issues": issues}
    target = output_dir() / "entry.txt"
    shutil.copyfile(src, target)
    return {"ok": True, "bytes": target.stat().st_size, "chars": len(text)}


def main() -> int:
    receipt = stage()
    if not receipt["ok"]:
        print(json.dumps(receipt))
        return 2
    print(json.dumps(receipt))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
