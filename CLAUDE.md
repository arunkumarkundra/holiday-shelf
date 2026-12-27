# For the Claude that works on this next

This repo is the master copy of the holiday project from 24 December 2026 on. The site is the root: one folder for each piece, each a plain page. `shelf/items.js` lists them for `index.html`. Each line there also says how long a piece takes and for whom it is; the buttons on the shelf use that. The README has the same order. `workshop/shelf_test.py` tests the shelf. `workshop/<piece>/` has sources, tests and notes.

Private things (what the person has said, the schedule, promises, links to the private pages) are NOT here. They are in the claude.ai project "Holidays", doc `claude/START-HERE.md`. Read that first.

## Rules
- Keep personal details out of this repo and out of commit messages: no names, addresses, quotes from the person, private links. It may be made public, history included.
- Push only finished, tested work to `main`, in small commits that say what changed.
- Two pieces are generated. Change the source, then build: the crossword (`workshop/two-dozen-clues/tpl.html`, `python3 build.py`) and The Wrong Line (`workshop/the-wrong-line/build.py`).
- Most pieces also exist as private claude.ai pages. After changing one here, update that page too (versions are in START-HERE).
- The finished crossword, and some notes in the workshop, hold surprises. Don't tell the person what they are.
- Once Round (`once-round/`) is wrapped until 1 January 2027. Don't tell the person what is in it before then. Change its words in `workshop/once-round/lines.txt`, then run `build.py`; change the sheet for the wall in `wall.py`.
- Something small is hidden in twelve of the pages. Read `workshop/teaspoons/NOTES.md` before you change one of them, and don't tell the person what or where it is.
- Never claim the kolam formula or the board game is new.

- Every page has an icon and a picture for link previews, in one marked block in its head. `workshop/links/heads.py` writes it, `icons.py` draws the icons, `cards.py` makes the pictures (`shelf/cards/`). Run them after adding a piece or changing its line on the shelf. The public address is in `heads.py`, in `workshop/oh-my-hand/build.py` and in `404.html`.
- `.nojekyll` keeps GitHub from processing the files. Leave it there.

## Taste, learned from the person
- Sound: soft attacks (20 ms or more), low register, little above 2.5 kHz, silence between phrases. `workshop/ears.py` measures it roughly.
- Games: teach by touching the real board, one idea for each touch, always skippable. Start easy. Hide what a beginner doesn't need.
- Words: short and plain. They read on a phone.

## Testing
Serve the repo root (`python3 -m http.server 8140`) and use Playwright (`PLAYWRIGHT_BROWSERS_PATH=/opt/pw-browsers`). Older test scripts have paths from before the move, such as `/town/page/` for `/banyan-halt/`; correct them when you use them. Fonts are kept beside each page (`workshop/selfhost_fonts.py` fetches them), so screenshots show the real letters. Look at every screenshot.
`workshop/webkit_look.py` opens pages in WebKit, the engine iPhones use, and takes pictures (how to install it is in its first lines). All pages passed on 24 December.
