# How xlsx-comments was checked

The example workbooks are built by `scripts/make_examples.py` from a small zip/XML writer in `tests/xlsx_builder.py`. They are not files saved by Excel. All comment text in the examples is fictional.

- `examples/clean.xlsx` has no comments part. CI requires a report of zero comments and exit 0.
- `examples/comments.xlsx` has two classic comments on `Orders`: `A1` by Alex Rivera and `B4` by Jordan Lee (the second uses a rich-text run). The unit tests require both authors and both texts, and CI diffs the full output.
- Encrypted packages are refused.

This is a structural read of the OOXML `comments` part, reached through the worksheet relationships. Threaded comments are not read in 0.1.0.
