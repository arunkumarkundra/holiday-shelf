# The teaspoons

**This gives a small secret away.**

There is a teaspoon in twelve of the pages. Touch it and it turns over, and there's a letter on the back. In Once Round, which begins on 1 January 2027, a set of twelve teaspoons goes missing at the rate of one a month, and each time the line for that day says where to look. In the order of the months the letters say GO ROUND AGAIN. The almanac has a drawer to write them down in (the three dots, then "The teaspoons").

| Month | Page | Where | Letter |
|---|---|---|---|
| January | Lamps on the River | on the water, at the left | G |
| February | Banyan Halt | on the ground by the tree | O |
| March | Eight Watches | beside the Listen button, only in the watch from six to nine | R |
| April | One-line kolam | in the rice flour at the bottom of the page | O |
| May | Sky tonight | beside the Plough, whenever that is up and the sky is dark | U |
| June | There Was a Heron | in the water by its feet | N |
| July | Four twenties and seventeen | only at the number twelve | D |
| August | The Ladder | hanging on the ninth rung | A |
| September | Birds of the Indoors | beside the glass of the Tumbler Tinker | G |
| October | Existence Doubtful | on the page for Null Island | A |
| November | Answer Back | under the board, with the handle showing | I |
| December | Two dozen clues | at the bottom of the page | N |

- `teaspoon.js` draws one and turns it over. `place.py` puts a copy of it in each folder and one line at the end of each page. Run it again after any change; each page always gets exactly one. A page that is built from a source loses its teaspoon when it is built: the crossword's `build.py` runs `place.py` at the end for that reason.
- The lines are in `workshop/once-round/lines.txt`. Its build checks that there is one for each month, and one more in December.
- `test.py phone|small|wide` finds all twelve, turns each one over and takes pictures.

They were put there on Christmas Day 2026, which is why the line for January says so.
