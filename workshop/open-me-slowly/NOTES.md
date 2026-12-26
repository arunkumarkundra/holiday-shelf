# Open Me Slowly

A box of inlaid rosewood with five locks and no instructions. Inside is a note that says a box is for putting something in; you write or draw, shut the lid, and hand the phone on. The locks change every time.

- `main.js`: the box (three.js, built from plain blocks), the locks, the paper. `art.js`: the woods and all the pictures, drawn on canvas. `bash build.sh` bundles both with three.js into `open-me-slowly/main.js`. Never edit that one.
- `sounds.sh`: knock, click and slide from VSCO 2 CE (CC0). Harp and bell as in Lamps on the River.
- One seed decides everything about a box (`deal`): how many birds (back), fish (left) and stars (underneath), the knock, the maze.
- The locks: 0 a panel that gives itself away, 1 three wheels, 2 a knock to answer, 3 a maze (drag to lean the lid), 4 a tortoise that only walks when nobody touches the screen.
- "Three, for small hands" sets the wheels already and leaves the maze out.
- Hint: one or two hints, then it offers to do the lock. The tortoise can't be skipped, only waited for.
- After three wrong knocks only the number of knocks counts.
- The note stays in this browser (localStorage). Where the page is not inside a frame, "Copy a link instead" puts the whole box into the address after the #, so nothing is sent to a server.
- `test.py [phone|small|wide|more]`: opens boxes with a real pointer, two each on three screens, and four more as far as the tortoise. Slow without a graphics card.

WebKit, the engine iPhones use, draws the box (looked at with `workshop/webkit_look.py`).

Not checked: a real phone (speed, sound by ear, the feel of the maze).
