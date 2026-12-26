# The Last One Up

A piece for flute, horn, clarinet, violin, viola, cello and harp, 5:43, and a cut-open house to watch it in. After Haydn's "Farewell" Symphony: the players say good night one at a time and a lamp goes out for each.

- `piece.py` is the music, written out as text. A 16-bar tune on five notes (G A B D E) over the same chords each time, with another player in front each time. After each verse comes a two-bar tag: the one who is leaving plays D-B ("good night") and the others answer. The last time nobody answers.
- `render.py <VSCO folder> <out>` plays it on single recorded notes from VSCO 2 CE (CC0). Tuning is corrected note by note. The loud string recordings are used, filtered, because the soft ones hiss. Folders needed from the clone are in `SETS`.
- `check.py <out>` (after `render.py --stems`): is every note the right one, within 18 cents, and what rubs against what.
- Then: `ffmpeg -i <out>/the-last-one-up.wav -b:a 128k ../../the-last-one-up/the-last-one-up.mp3` and `python3 build.py <out>`, which writes `time.js`, the page's clock.
- The page is a function of the time (`draw(t)`), so the slider can go anywhere. A copy of the mp3 is kept as a blob because some servers can't start a file in the middle.
- `test.py`, `look.py`, `shelf_picture.py`.

Measured with `ears.py`: about 10% of the energy between 2 and 5 kHz while the violin plays, 1 to 4% otherwise.

Not checked: nobody has heard it.
