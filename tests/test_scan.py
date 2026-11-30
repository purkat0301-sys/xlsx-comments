from pathlib import Path
from xlsx_comments.scan import scan

EX = Path(__file__).resolve().parents[1] / "examples"


def test_clean():
    assert scan(EX / "clean.xlsx") == []


def test_comments():
    findings = scan(EX / "comments.xlsx")
    assert len(findings) == 2
    by_cell = {f.cell: f for f in findings}
    assert by_cell["A1"].author == "Alex Rivera"
    assert by_cell["A1"].text == "Check the freight on this line."
    assert by_cell["A1"].sheet == "Orders"
    assert by_cell["B4"].author == "Jordan Lee"
    assert by_cell["B4"].text == "Follow up with Blue Harbor."
