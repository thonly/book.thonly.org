# book.thonly.org

The library of books by Thon Ly, starting with *Two Singularities* (a new edition each 7 January from 2028).
Free to read; thanks welcomed; printed copies sold at cost; no advertising.

- **[`SPEC.md`](./SPEC.md)** — what is being built, and in what order. Read its header first: the doctrine it follows is
  kept elsewhere, and wins when the two disagree.
- **The record behind each edition** — the rules committed before each run, the transcripts and the ledger — is at
  [github.com/thonly/two-singularities](https://github.com/thonly/two-singularities).

Status: the library is live at the root (promoted 2026-10-15): five books received, beside the five given forward. The landing is in English and Khmer (`/km/`, our draft until a native reader approves it), written by [`scripts/build-site.py`](./scripts/build-site.py). The look (2026-12-25): a public library's reading room, drawn by [`scripts/reading_room.py`](./scripts/reading_room.py), which also holds the page's day and evening colors; the five given books' covers are [`scripts/covers.py`](./scripts/covers.py)'s, and `python3 scripts/build-og.py` redraws the link picture from them; Terms and Privacy take their pictures and style from the same build. *Two Singularities* is drawn and prototyped at [demo.thonly.org/book](https://demo.thonly.org/book/) (moved from `/demo` 2026-11-26; the old addresses redirect); its first edition is published here on 7 January 2028.

To rebuild: `python3 scripts/build-site.py`, then `node scripts/legal-pages.mjs --host book.thonly.org --pages . --css /legal.css` (⚠️ without `--css` Terms and
Privacy lose their look), then `node scripts/test-site.mjs`.
