#!/usr/bin/env python3
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tests"))
from xlsx_builder import build
EX = Path(__file__).resolve().parents[1] / "examples"
build(EX / "clean.xlsx", with_comments=False)
build(EX / "comments.xlsx", with_comments=True)
print("wrote", EX / "clean.xlsx", "and", EX / "comments.xlsx")
