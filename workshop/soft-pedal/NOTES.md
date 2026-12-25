# Soft Pedal

Six short piano pieces about one house on one day, with a page that plays them, shows the score and helps you learn them.

- `pieces.py`: the music itself, typed out bar by bar, with loudness and tempo points.
- `score.py`: checks it (bar lengths, stretches, clashes, parallel fifths and octaves) and writes MEI. Run it alone for the report.
- `build.py`: makes `soft-pedal/music.js` (when and how loud each note is played: phrase shapes, slowing down, pedal) and the engraving in `scores/`, narrow and wide. Needs verovio.
- `samples.py`: cuts the piano recordings. Salamander Grand Piano V3 by Alexander Holm, CC BY 3.0, soft layer, every third key; shortened, and each key moved two thirds of the way to an even level.
- `record.py`: plays everything with the page's own piano into `soft-pedal.mp3`.
- `sheet.py`: the A4 sheet music. Run it again after any change to the pieces or the house.
- `test.py`: 204 checks on four sizes. `look.py`: pictures.

## The pieces
1. First One Up, F major. The bass walks down by step in the middle.
2. Kettle, only G A B D F sharp. The tune climbs until the whistle.
3. Two Cats, One Chair: canon at the octave, one bar apart, strict up to bar 17. On every beat the two voices are a third, fifth, sixth or octave apart. Then both hands want middle D.
4. Tin Roof: rain on a repeated E, tune in the left hand.
5. You Wash, I'll Dry: the tune changes hands.
6. Last Light Off: the end of the first piece's tune, three times with more left out. It stops on A, where the first piece begins.

## Measured
All six: centre of the sound (A-weighted) 600 to 700 Hz, under 2% between 2 and 5 kHz, peak -1.4 dB. All 16 recordings in tune, with a piano's usual stretch at the ends (-11 to +8 cents).

## Not checked
Nobody has heard them or played them. Fingers and pedal are from the book, not from hands.
