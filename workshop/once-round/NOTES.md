# Once Round

**This page gives everything away.** If you mean to use the almanac, stop here.

An almanac for 2027. Every day has a moon, with the phase that it will have that evening. Once a day you go round it with a finger. The loops join into one line, which takes all year, and each day then has a few words for you. The shelf keeps it wrapped until 1 January 2027.

## How it is made
- `once-round/index.html`, `round.js` (everything that moves), `lines.js` (the words and the moon, made by `build.py`), `moons-of-2027.pdf` (made by `wall.py`), `fonts/` (Brygada 1918).
- **The words** are in `lines.txt`: 73 small seasons of five days (5 × 73 = 365). Each has a name, four days, and on the fifth day a piece of the letter. `build.py` checks the count, the weekdays (a line that depends on one carries it in brackets), the length and the punctuation. The page holds the words scrambled, only so that nobody reads July by accident.
- **What runs through them:** the jar (opened on 18 December: apricots), the tap, the plant, the people upstairs who move the furniture, the book at page 31, the teaspoons. And the letter: posted on 5 January with the stamp on crooked, it goes the wrong way round the world and is delivered by hand on 31 December.
- **The moon** is in `sky2027.json`: how far the moon stands from the sun, in degrees, at 15:00 UT on each day (`sky2027.py`, Astronomy Engine). The same script printed the facts that the words use: the nearest and farthest sun, the equinoxes, the eclipse of 2 August, Mars on 25 February, Venus with Saturn on 7 May.
- **The line.** A day is a square one unit wide. The line runs to the right in one row and to the left in the next. A loop is kept as 43 points in hundredths of a unit. `close1` keeps the shape that the finger drew, joins its ends, cuts it at the bottom and turns it so that the thread runs through. A star stays a star.
- **The ground** goes once round the colour wheel in the year, at one lightness (OKLCH), and is a little greyer near blue-green, where a screen has less to give.
- **Fifteen or thirty in a row.** In the picture of the whole year a row is half a month of the moon, or a whole one, so the phases stand in columns and drift. That was luck, found when the sheet for the wall came out of the printer script. The strip has five in a row because a season has five days.

## Rules it keeps
- A day opens at midnight where you are. Tomorrow can't be opened. Any day that has gone can still be gone round, at any time, also after 2027.
- Before 2027 there is only the practice loop, and that is where the line begins.
- Missed days are never counted for you or mentioned as a failure. The line goes past.
- In the southern half of the world the moons are the other way up (by time zone). The sheet for the wall says to hang it upside down.
- The line is kept in the browser. Inside Claude it is also kept with the page, for each reader apart. The three dots give a copy, and take one back. A browser can throw its store away, so the page says so once, after ten loops.

## Testing
`test.py` lives through the year: refusals, both directions, stars and hearts, midnight in six time zones, the letter, copies, the store, every text on five sizes of screen. `play.py phone|small|wide|land` takes pictures. `__o.set(n)` in the console pretends that it is day n of 2027.
