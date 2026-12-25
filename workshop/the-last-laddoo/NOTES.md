# The Last Laddoo

One to a room, one liar. Put everybody back where they were; when all are placed and exactly one statement is false, the lights come back.

- `rules.js`: what each kind of statement means, and `count`, which finds every arrangement with exactly k false statements.
- `make.js`: invents cases. It keeps one only if there is exactly one arrangement with one lie and none with no lies at all. Then the ladder is ordered by the number of near misses (arrangements with two lies). `node make.js`, about two minutes; writes `cases.js` (40 for the ladder, 370 for the days, counted from 26 December 2026 and starting over after that).
- `art.js`: the eight faces, the eight rooms, the laddoo. `main.js`: the page.
- The first case is a lesson in three touches (`TEACH`). If the first case ever changes, change that too: it knows who goes where.
- The dog only ever clears people who told the truth, and stops at two suspects plus one.
- `test.py`: solves all forty by touch and by dragging, checks all 410 cases for one answer, four screen sizes.

Not checked: how hard the cases feel to people. The order is a guess from near misses.
