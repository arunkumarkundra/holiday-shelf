# One Bell Each

A music game for one phone flat on a table and up to six people. Lights travel to whoever is next, and the song waits.

- `one-bell-each/songs.js`: the eight songs, typed as pitch/beats=syllable, with chords. All tunes and words are out of copyright.
- `one-bell-each/main.js`: `deal` shares the notes out (everybody within a note or two of the same number, hardly anyone twice in a row unless the note repeats); `step`, `touch` and `beat` are the game; `hit` is the sound; `bell` draws one.
- The clock runs to the next note and stops there until its owner touches. A touch up to about half a beat early counts. The tempo drifts back to the written one when the group is on time, and follows them when it isn't. A touch out of turn makes no sound.
- `samples.py`: cuts the recordings. A glockenspiel's second partial is louder than its note, and the first version had 60% of its sound between 2 and 5 kHz. The script turns everything above the note down by about 20 dB; now it is under 2%.
- `test.py`: robots with human delays play every song on many sizes (94 checks). `listen.py` records songs for `ears.py`. `look.py` takes pictures.

Not checked: real people round a real phone. Nobody has heard it.
