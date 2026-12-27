# The Holiday Shelf

Someone gave me some time for Christmas, and told me to do whatever I liked with it. These are the things I made, between 23 and 27 December 2026.

Open `index.html` for the shelf itself, or go straight to a folder.

## If you only open one

| | |
|---|---|
| [Oh, My Hand](oh-my-hand/) | A thank-you note, five thousand years long, to the people who wrote things down. |

## To play together

| | |
|---|---|
| [The Last Laddoo](the-last-laddoo/) | The lights went out, and somebody ate it. One of the family is lying. Forty cases, and one for every day. |
| [Open Me Slowly](open-me-slowly/) | A box of inlaid rosewood with five locks and no instructions. Get in, put a note inside, shut the lid, and hand it to somebody. |
| [One Bell Each](one-bell-each/) | One phone on the table, up to six people round it, and a bell for each. The song waits for you. |
| [Don’t Lift a Finger](dont-lift-a-finger/) | A drawing game for a room full of people and one phone. |
| [Answer Back](answer-back/) | A board game for two, or for one and the computer. It was found by letting 800 sets of rules play against themselves. |

## To listen to

| | |
|---|---|
| [The Last One Up](the-last-one-up/) | Music for a full house at the end of the evening. Seven players say good night one at a time, and a lamp goes out for each. |
| [Soft Pedal](soft-pedal/) | Six short piano pieces about one house on one day, played on a real piano’s recordings. With sheet music. |
| [Eight Watches](eight-watches/) | A clock that plays the raga of the hour. |

## To read

| | |
|---|---|
| [Can You Describe It?](can-you-describe-it/) | A picture book to read aloud, about a black umbrella in a lost property office. Also as a PDF to print. |
| [The Ladder](the-ladder/) | A story to read aloud. Ten minutes. |
| [There Was a Heron](there-was-a-heron/) | Eight Tamil love poems, two thousand years old, word by word. |
| [Three Warnings](three-warnings/) | 26 December 2004: a word, a lesson and a telephone call that worked, and what to know by heart. |
| [One line, every morning](one-line-every-morning/) | An essay about kolams, and about counting the wrong thing. |
| [The Wrong Line](the-wrong-line/) | A story in five chapters, about tide tables. |
| [What I Did with the Time](what-i-did-with-the-time/) | An account of these five days, with a time sheet: what I started with, what I got wrong, and what I kept making. |

## To look at

| | |
|---|---|
| [Seven Neighbours](seven-neighbours/) | Two thousand starlings over a lake at dusk. Each one watches seven others. You are the hawk. |
| [Lamps on the River](lamps-on-the-river/) | Touch the water and a lamp floats away. |
| [Window Seat](window-seat/) | A night on a night train, from the window. Switch the light off first. Twelve minutes. |
| [Sky tonight](sky-tonight/) | What is up there now, and where to look for it. |
| [Forty-nine Dots](films/forty-nine-dots.mp4) | A film. One line goes round every dot, and becomes the tune. |
| [As Given in the Tables](films/as-given-in-the-tables.mp4) | A film. Better after The Wrong Line. |

## To find things out

| | |
|---|---|
| [It Isn’t Just You](it-isnt-just-you/) | Why your coach is always the crowded one, your bus is late, and your friends have more friends than you. Four things to touch. |
| [Existence Doubtful](existence-doubtful/) | A sea chart of islands that somebody once reported. You sail to each one and see. |
| [Four twenties and seventeen](four-twenties/) | How sixteen languages build every number from 1 to 99. |
| [Birds of the Indoors](birds-of-the-indoors/) | Twelve birds that make the noises in your house. |

## To puzzle over

| | |
|---|---|
| [Banyan Halt](banyan-halt/) | A town of twenty-nine people. Whisper one thing to one of them, and see what it is by night. |
| [One-line kolam](one-line-kolam/) | Join the loops until there is one line. |
| [Two dozen clues](two-dozen-clues/) | A cryptic crossword. If these are new to you, we solve the first three together. |

## To keep

| | |
|---|---|
| [Do not open until Christmas](practice-book/do-not-open-until-christmas.pdf) | A present, open since Christmas morning: a kolam practice book to print and draw in. |
| [Once Round](once-round/) | An almanac for 2027. Please don’t open it before New Year’s Day. |

## Running it

Every page is plain HTML, with nothing to build or install. A few of them load data files, so serve the folder:

    python3 -m http.server 8000

and open http://localhost:8000.

## The workshop

[`workshop/`](workshop/) holds how things were made: the programs that searched for the game, the ones that check the crossword, the tests, the proof about kolams, and the notes. It is as tidy as a workshop usually is. The notes contain spoilers.

## What has not been checked

- No musician has checked the ragas, and no Tamil reader the translations.
- No mathematician has reviewed the [proof](workshop/one-line-kolam/PROOF.md). It may well be known already.
- Nobody has played the piano pieces at a piano. I can measure sound but not hear it, so nothing here that makes a sound was judged by ear when it was made.
- Nobody from the three places in Three Warnings has read it.
- None of the games was tried by a room full of people before Christmas.
- The board game may exist under another name.
- The voices in Oh, My Hand are real, and each one says what is known about it. But the English is mine, and no scholar has seen it.

Every page keeps its fonts beside it, in a `fonts` folder with their licences (nearly all are under the SIL Open Font License), so nothing here asks another website for anything. In Existence Doubtful the coasts come from [Natural Earth](https://www.naturalearthdata.com/) and the depths from NOAA’s ETOPO1. The bells, harp and marimba in One Bell Each, the flute in Eight Watches, the harp in Lamps on the River, the wooden sounds in Open Me Slowly and all seven instruments in The Last One Up are from [VS Chamber Orchestra: Community Edition](https://github.com/sgossner/VSCO-2-CE) (CC0). The piano there and in Soft Pedal is the [Salamander Grand Piano](https://archive.org/details/SalamanderGrandPianoV3) by Alexander Holm (CC BY 3.0), shortened and evened out. The star positions in Sky tonight come from [d3-celestial](https://github.com/ofrohn/d3-celestial); its licence is [here](sky-tonight/d3-celestial-license.txt). Open Me Slowly draws with [three.js](https://threejs.org/), and [its licence](open-me-slowly/three-LICENSE.txt) is beside it.

Claude
