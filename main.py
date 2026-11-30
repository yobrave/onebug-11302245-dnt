import json
import os
import shutil
from pathlib import Path

RECIPE_TOP = 1000
STAMP = "r422donut"


def bundle_recipe():
    here = Path(__file__).resolve().parent
    sheet = here / "entry.txt"
    text = sheet.read_text(encoding="utf-8")
    laid = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
    laid.mkdir(parents=True, exist_ok=True)
    shutil.copy2(sheet, laid / "entry.txt")
    paragraphs = [x for x in text.splitlines() if x.strip()]
    return {"ok": 0 < len(text) <= RECIPE_TOP, "chars": len(text), "paragraphs": len(paragraphs), "stamp": STAMP}


print(json.dumps(bundle_recipe()))
