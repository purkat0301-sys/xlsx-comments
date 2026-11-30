> **Need to see which cell comments, and which authors, are still in a workbook before you share it? Start here.**
> xlsx-comments lists classic OOXML comments (`xl/comments*.xml`) with the sheet, cell, author and text. It does not change the file. Exit 1 if any comment is found.

<div align="center">

# xlsx-comments

**Which cell comments are still in this workbook, and who wrote them?**

[![CI](https://github.com/purkat0301-sys/xlsx-comments/actions/workflows/ci.yml/badge.svg)](https://github.com/purkat0301-sys/xlsx-comments/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-3776AB.svg)](pyproject.toml)
[![Dependencies: 0](https://img.shields.io/badge/dependencies-0-brightgreen.svg)](pyproject.toml)

<img src="docs/comments.svg" alt="xlsx-comments listing two fictional cell comments and their authors" width="900">

<sub>Real output on the made-up workbook in <a href="examples">examples/</a>. Made with <a href="https://github.com/purkat0301-sys/readme-shots">readme-shots</a>.</sub>

</div>

---

## Why

A comment left in a cell can still name a person, or a note you did not mean to send, after the sheet looks clean. xlsx-comments prints the inventory so you can see what is still in the file.

## Quick start

```bash
pip install git+https://github.com/purkat0301-sys/xlsx-comments

xlsx-comments workbook.xlsx
xlsx-comments workbook.xlsx --format json
```

Exit 0 if there are no comments, 1 if any comment is found, 2 if the file cannot be read. This is a privacy-style listing, in the same spirit as [xlsx-hidden](https://github.com/purkat0301-sys/xlsx-hidden): presence is the finding. The tool does not strip comments; [xlsx-scrub](https://github.com/purkat0301-sys/xlsx-scrub) is the complementary cleaner for authors in other parts of the package.

## What it reports

Each line is `sheet`, `cell`, `author` and the comment text, collapsed to a single line.

## Use it in CI

```yaml
- run: pip install git+https://github.com/purkat0301-sys/xlsx-comments
- run: xlsx-comments templates/*.xlsx
```

## Limitations

- Reads `.xlsx` / `.xlsm`. Not `.xls`, `.xlsb` or `.ods`. Encrypted files are refused.
- Only classic comments (`xl/comments*.xml`, reached through the worksheet relationships) are listed in 0.1.0. Threaded comments / `commentsExtended` are not read.
- The VML drawing that places the comment box is ignored; only the comment part is reported.
- Tested on made-up workbooks, not on a live shared-drive corpus.

## Compared with other options

Spreadsheet libraries can expose comments as part of a general API. A GitHub search on 2026-12-01 found no dedicated CLI whose job is to list comment authors and text as a share-time check. Related: [xlsx-hidden](https://github.com/purkat0301-sys/xlsx-hidden), [xlsx-scrub](https://github.com/purkat0301-sys/xlsx-scrub), [xlsx-lists](https://github.com/purkat0301-sys/xlsx-lists).

## Develop

```bash
python -m pip install -r requirements-dev.txt -e .
python -m pytest
```

Dependencies are pinned in `requirements-dev.txt`, and the workflow actions are pinned to commit SHAs. Plan: [ROADMAP.md](ROADMAP.md). Changes: [CHANGELOG.md](CHANGELOG.md). How it was checked: [docs/EVAL.md](docs/EVAL.md).

## License

MIT, see [LICENSE](LICENSE).
