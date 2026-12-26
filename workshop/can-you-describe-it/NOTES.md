# Can You Describe It?

A picture book to read aloud: cover and 22 pages, about 480 words. A black umbrella in a lost property office is sure that nobody could describe it.

- `can-you-describe-it/art.js`: every picture, one function for each page (`S[0]` to `S[22]`), cut-paper shapes in SVG. **Red is used for one thing only**, the thread in the umbrella. Keep it that way.
- `can-you-describe-it/book.js`: the words (`T`), turning pages, and the three things to touch: the tiffin box (5), the shelf of 23 umbrellas (16), the umbrella that sticks (19).
- The umbrella on page 16 is the only one with red thread, tooth marks and a bent rib together. Others have one of them, or a mend in another colour.
- `pdf.py` makes the printable book (A5 landscape). Run it after any change to the words or pictures.
- `look.py <out.png> [w h]`: every page on one sheet. `test.py`: six sizes; also checks that the words fit on every page. `shelf_picture.py`.

Not checked: nobody has read it to a child.
