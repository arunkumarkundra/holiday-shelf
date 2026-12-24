# Don’t Lift a Finger: notes

A party game, made because there were guests in a house and one phone between them.

**The rules.** Hold a button to see your word, and let go to hide it. Draw it in one line. If you lift your finger you have finished. The others shout. Pass the phone on. There is no clock, no score and no teams: a drawing game does not need them, and each would have needed a screen to explain it.

**The end** is the reason for the rest. Every drawing is one line, so all of them can be joined into one line, in the order they were drawn. It is a wire with a switch at the end of it.

## How the joining works (`compose` in `game.js`)
- The drawings sit in rows, and every second row runs backwards, so the wire never has to travel far.
- A drawing can be run through from either end. The better end for each is found with a small table (two choices for each drawing), counting the length of wire and adding a charge for wire that crosses a drawing.
- The lamps sit at even distances along the whole wire, on alternate sides. Wire between the drawings has warm white lamps; each drawing has its own colour.
- The switch goes left or right, wherever the wire comes out.

## Small things
- A finger that slips off for up to 260 ms is forgiven. A dot does not count.
- The thread is 13 times the shorter side of the paper. The ball of wool in the corner is what is left. It was a bar at first, but looked like a slider.
- The first three words come from the easy list. After that every fifth one is from the impossible list.
- Everything is kept in the browser (`localStorage`, key `dont-lift-a-finger`), so a call in the middle of the game loses nothing. After 24 drawings the oldest falls off.
- The chord when the lights come on keeps to the rule about sound: slow starts, nothing above 2.5 kHz.

## Checks
- `play.py [phone|small|wide|land] [n]` plays n rounds with a simulated finger and takes pictures.
- `test.py` checks the rules and the awkward cases (dots, slips, two fingers, turning the phone, closing the page, running out of thread, long words, less motion).
- `shelf_picture.py` makes the picture on the shelf.

Not checked: a real room, with real people in it.
