"""List classic OOXML cell comments in an xlsx."""
from __future__ import annotations

import os
import zipfile
from dataclasses import dataclass
from pathlib import Path
from xml.etree import ElementTree as ET


def _local(tag: str) -> str:
    return tag.rsplit("}", 1)[-1]


@dataclass(frozen=True)
class Finding:
    sheet: str
    cell: str
    author: str
    text: str

    def line(self) -> str:
        body = self.text if self.text else "(empty)"
        who = self.author if self.author else "(no author)"
        return f"{self.sheet} {self.cell}: {who}: {body}"


def _text(el: ET.Element | None) -> str:
    if el is None:
        return ""
    parts: list[str] = []
    if el.text:
        parts.append(el.text)
    for c in el:
        parts.append(_text(c))
        if c.tail:
            parts.append(c.tail)
    return "".join(parts)


def _collapse(s: str) -> str:
    return " ".join(s.split())


def _rels(zf: zipfile.ZipFile, rels_path: str, base: str) -> dict[str, tuple[str, str]]:
    try:
        data = zf.read(rels_path)
    except KeyError:
        return {}
    out: dict[str, tuple[str, str]] = {}
    root = ET.fromstring(data)
    for rel in root:
        if _local(rel.tag) != "Relationship":
            continue
        rid = rel.attrib.get("Id") or rel.attrib.get("id") or ""
        target = rel.attrib.get("Target") or ""
        typ = rel.attrib.get("Type") or ""
        if target.startswith("/"):
            path = target.lstrip("/")
        else:
            path = os.path.normpath(str(Path(base) / target))
        out[rid] = (path, typ)
    return out


def _sheet_targets(zf: zipfile.ZipFile) -> dict[str, str]:
    rels = _rels(zf, "xl/_rels/workbook.xml.rels", "xl")
    out: dict[str, str] = {}
    for rid, (path, typ) in rels.items():
        if "worksheet" in typ or path.startswith("xl/worksheets/"):
            out[rid] = path
    return out


def _comments_target(zf: zipfile.ZipFile, sheet_path: str) -> str | None:
    rels_path = str(Path(sheet_path).parent / "_rels" / (Path(sheet_path).name + ".rels"))
    rels = _rels(zf, rels_path, str(Path(sheet_path).parent))
    for path, typ in rels.values():
        if "comments" in typ or Path(path).name.startswith("comments"):
            return path
    return None


def _parse_comments(data: bytes) -> list[tuple[str, str, str]]:
    root = ET.fromstring(data)
    authors: list[str] = []
    for el in root.iter():
        if _local(el.tag) == "authors":
            for child in el:
                if _local(child.tag) == "author":
                    authors.append(_collapse(_text(child)))
            break
    rows: list[tuple[str, str, str]] = []
    for el in root.iter():
        if _local(el.tag) != "comment":
            continue
        cell = el.attrib.get("ref") or ""
        raw_id = el.attrib.get("authorId") or "0"
        try:
            idx = int(raw_id)
        except ValueError:
            idx = -1
        author = authors[idx] if 0 <= idx < len(authors) else ""
        text = ""
        for child in el:
            if _local(child.tag) == "text":
                text = _collapse(_text(child))
                break
        rows.append((cell, author, text))
    return rows


def scan(path: Path) -> list[Finding]:
    path = Path(path)
    if not zipfile.is_zipfile(path):
        raise ValueError(f"{path}: not a zip/xlsx file")
    with zipfile.ZipFile(path) as zf:
        names = set(zf.namelist())
        if "EncryptedPackage" in names:
            raise ValueError(f"{path}: encrypted workbooks are refused")
        if "xl/workbook.xml" not in names:
            raise ValueError(f"{path}: no xl/workbook.xml")
        rels = _sheet_targets(zf)
        wb = ET.fromstring(zf.read("xl/workbook.xml"))
        sheets: list[tuple[str, str]] = []
        for el in wb.iter():
            if _local(el.tag) == "sheet":
                name = el.attrib.get("name") or ""
                rid = (
                    el.attrib.get("{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id")
                    or el.attrib.get("id")
                    or ""
                )
                sheets.append((name, rels.get(rid, "")))
        findings: list[Finding] = []
        for name, target in sheets:
            comments_path = _comments_target(zf, target) if target else None
            if not comments_path or comments_path not in names:
                continue
            for cell, author, text in _parse_comments(zf.read(comments_path)):
                findings.append(Finding(name, cell, author, text))
        return findings
