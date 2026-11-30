"""Command line for xlsx-comments."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from . import __version__
from .scan import scan


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(
        prog="xlsx-comments",
        description="List classic cell comments in an .xlsx, with sheet, cell and author.",
    )
    p.add_argument("--version", action="version", version=f"xlsx-comments {__version__}")
    p.add_argument("file")
    p.add_argument("--format", choices=("text", "json"), default="text")
    a = p.parse_args(argv)
    try:
        findings = scan(Path(a.file))
    except (OSError, ValueError) as e:
        print(f"error: {e}", file=sys.stderr)
        return 2
    if a.format == "json":
        json.dump({"comments": len(findings), "findings": [f.__dict__ for f in findings]}, sys.stdout, indent=2)
        sys.stdout.write("\n")
    else:
        print(f"{len(findings)} comment(s)")
        for f in findings:
            print(f"  {f.line()}")
    return 1 if findings else 0
