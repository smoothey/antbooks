# Book build tools

## build_book.py: Kindle and print files
Builds a book's Kindle file (EPUB, which KDP takes for Kindle) and its 6 x 9 inch paperback PDF from the chapter files, then checks them. Tracked as [SB-11](https://hub.smoothey.co.uk/dashboard#ref/SB-11).

```
python3 tools/build_book.py books/build-the-thing              # agreed chapters only
python3 tools/build_book.py books/build-the-thing --all        # drafts too, for reading
python3 tools/build_book.py books/build-the-thing --never FILE # words that must never print (keep FILE outside the repo)
```

- Order, parts and figure places come from the book's `build.json`; title, subtitle and author from `book.json`. Ant's name only: no imprint, series name or pen name.
- Every `<!-- comment -->` is dropped, so sources, paragraph markers and notes never reach print.
- Without `--all`, a chapter goes in only when every paragraph in it is agreed. The glossary and notes always go in.
- Output goes to `books/<book>/build/out/` (`book.epub`, `book-print.pdf`, `report.md`). Git ignores that folder: these files are never committed, and nothing is uploaded from here. KDP uploads are Ant's.
- Checks: epubcheck (`pip install epubcheck`), page size, KDP's 24 to 828 page range, inside margin for the page count, fonts embedded, placeholder text left in (like `[TOTAL TYPED]` or `TO EXPAND`), figures missing or not placed, and the never list.
- Needs pandoc, Python 3 with pypdf and Playwright (Chromium). `book.css` styles the Kindle file; `print.css` the paperback.

Why not the Ultra Transcenders tools: Ant agreed on 21 Nov to reuse them, but the Saturday build run of 5 Dec couldn't reach that repo, so this was written fresh to the same brief. Anything in those tools worth having can still be folded in.

## make-review-docx.js
Makes the Word review copy for readers (24 Nov 2026). Separate from the KDP files.
