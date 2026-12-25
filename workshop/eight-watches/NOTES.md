# Eight Watches

- `eight-watches/raga.js`: phrases, timing, the pitch curve and the voices. `real()` is the flute since 25 December; `flute()` is the old computed voice and stands in until the recordings arrive.
- `flute.py`: takes six soft, plain flute notes (VSCO-2-CE, CC0), measures the pitch cycle by cycle and removes it, evens the loudness, and cuts whole waves only, all starting at the same point. So the page can lay any slide or swing on top, and mix two neighbours without them cancelling.
- Checked on 40 phrases from all eight ragas: held notes are within 2 cents of where the raga wants them (95% within 1), the level stays within 1 dB from low Dha to high Sa, and it does not dip in slides. About 10 ms of work for a phrase.
- The drone is a harp string with the computed shimmer around it.
- `python3 bounce.py <seconds> <raga ids> <folder> [old]` records a stretch, with `old` in the computed voice.
- Not checked: by a musician.
