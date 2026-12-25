# The practice book

A present: 22 pages of A4 with fifteen single-line kolams to draw, in steps.

- `node pick.js` chooses the kolams (each one is checked to be a single line) and writes `book.json`.
- `python3 book.py` draws `practice-book/do-not-open-until-christmas.pdf`. It needs reportlab.
- `codes.py` types the code printed on each page into the One-line kolam page and checks that the same drawing opens. It expects that page on port 8124.

`b700` is Baloo Thambi 2, `k400` and `k600` are Mukta. Both are under the SIL Open Font License.
