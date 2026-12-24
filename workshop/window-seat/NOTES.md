# Window Seat

A night on an Indian night train, seen from the window. It takes about twelve minutes and there is nothing to win. **These notes say what comes, so take the ride first.**

## The idea
At night, with the light on, a train window is a mirror. Switch the light off and you can see out. That is the first thing the page asks for, and the only thing you need to know.

The train starts at the platform of Banyan Halt, at 20:50, with the same people on it as in that game (in the game the night train stops for two minutes and leaves at 20:52). The last station is called HOME.

## How it is made
- `line.js` is the railway line: how fast the train goes, what the clock says, what kind of country is outside, and where everything stands in the sky. Change a time there and everything that hangs on it moves too.
- `view.js` draws one moment: the sky, the hills, eight distances of trees and houses, fields, water, wires, grass. Distances are real perspective, in metres, so near things rush and far things wait.
- `things.js` paints trees and buildings, by night and by day. `people.js` is the painter of people from Banyan Halt.
- `scenes.js` holds the twenty things that happen on the way. Each has a place on the line, a distance from the window, and draws itself.
- `sound.js` makes the sounds from numbers: the rails, the river, rain, frogs, a band a long way off, and one tune that comes back until it is finished at the last station. `listen.py` writes it to files and measures it: the centre is between 250 and 660 Hz, and almost nothing is above 2 kHz.
- `main.js` is this side of the glass: the light, the reflection, rain, mist, tea, words, and falling asleep.

## The sky is the real one
It is the sky over 13° N, 77° E on the night of 27 December 2026, looking a little south of east. The places of the moon, Jupiter, Mars, Venus and the sun were worked out with Astronomy Engine, and the page turns them, and 561 stars, with the hours. The moon (82 per cent lit) and Jupiter rise side by side at about 21:43, Mars at about 22:33 and Venus at about 03:20. The clock runs faster than yours, so you can see them climb.

One liberty: the train never turns, so the window always faces the same way.

## Testing
`test.py` takes the ride: the switch, every line of words at its time, the wave, the tea, the mist, sleeping, coming back, getting off, a drawing for every second, and room for the words on five screens. `__w.set(t)` in the console goes to a second of the night. WebKit draws a frame in about 2 ms on this machine.

## Not checked
No railwayman has seen it. The Kannada and Hindi on the boards are short and were not read by a second person. Nobody has listened to it but a program.
