# Oh, My Hand: how it is made

Build: `python3 drawings.py && python3 build.py` (from this folder). It writes `../../oh-my-hand/index.html`.

- `voices.py`: all the words: the voices, the letter, the questions. Each voice has its note and its "How we know". Add a voice here.
- `drawings.py`, `hand_letters.py`: the one-line drawings and the joined-up writing, as points. `python3 sheet.py name name` shows them in `/tmp/sheet.png`.
- `skins.py`, `stencil.py`: the surfaces and the hand, made from noise. `python3 skins.py clay` makes one again. `earth` and `newsprint` are ready and not used yet.
- `fonts.py`: cuts the small script fonts down to the letters in `voices.py`. Run it again when a voice adds a new script.
- `page.css`, `page.js`, `smooth.js`: put into the page by `build.py`.
- `test.py`: plays with the page and checks it, at ten sizes. Needs the site served on port 8150. `shots.py phone|desk` and `strips.py` make pictures of the whole page.

## Rules for the line
- It never breaks. Each band's line starts where the last one ended.
- `lane` is the side it leaves on. A drawing is entered from the side of the band before. If the lead-in looks wrong, change the first points of the drawing, or flip it.
- It only moves when the reader scrolls. The ending depends on that being true.
- It must not cross any words. `test.py` checks this.

## Rules for the words
- Real people, my own English, short and plain. Notes of about 60 words at most.
- Say what is doubtful. Say whose work it leans on. Nothing goes in that hasn't been checked against a source.
- The last voice is made up, and says so.

## Not checked yet
- Which manuscript *uit mo chrob* is in. The page only says "an Irish scribe, copying out a Latin grammar".
- No scholar of any of these languages has seen it.
- Real phones: only a simulated one.
