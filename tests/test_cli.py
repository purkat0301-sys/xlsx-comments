import json
from pathlib import Path
from xlsx_comments.cli import main

EX = Path(__file__).resolve().parents[1] / "examples"


def test_clean():
    assert main([str(EX / "clean.xlsx")]) == 0


def test_comments(capsys):
    assert main([str(EX / "comments.xlsx"), "--format", "json"]) == 1
    data = json.loads(capsys.readouterr().out)
    assert data["comments"] == 2


def test_missing():
    assert main(["/no/file.xlsx"]) == 2
