// The shelf. To add a piece: put a 560x420 webp in this folder and add a line. u = folder or file, i = picture, t = title, d = one line. gift = a parcel; the day it opens is in index.html.
const TIDIED='Saturday 26 December 2026, afternoon';
const SHELF=[
['If you only open one',[
{t:'Oh, My Hand',i:'hand',u:'oh-my-hand/',d:'A thank-you note, five thousand years long. Scroll slowly.'}]],
['For two quiet minutes',[
{t:'Seven Neighbours',i:'flock',u:'seven-neighbours/',d:'Two thousand starlings over a lake at dusk. Touch the sky: you are the hawk.'},
{t:'Lamps on the River',i:'river',u:'lamps-on-the-river/',d:'Touch the water and a lamp floats away. After a while it becomes a star.'},
{t:'Eight Watches',i:'watches',u:'eight-watches/',d:'A clock that plays the raga of the hour. Good to leave running.'},
{t:'Birds of the Indoors',i:'birds',u:'birds-of-the-indoors/',d:'Twelve birds that make the noises in your house. Sound on.'},
{t:'Sky tonight',i:'sky',u:'sky-tonight/',d:'What is up there now, and where to look for it.'}]],
['For ten minutes',[
{t:'Can You Describe It?',i:'describe',u:'can-you-describe-it/',d:'A picture book to read aloud. An umbrella waits in a lost property office.'},
{t:'It Isn’t Just You',i:'justyou',u:'it-isnt-just-you/',d:'Why your coach is always the crowded one, your bus is late, and the other queue is faster.'},
{t:'The Last One Up',i:'lastup',u:'the-last-one-up/',d:'Music for a full house at the end of the evening. Seven players go to bed one at a time.'},
{t:'Three Warnings',i:'warnings',u:'three-warnings/',d:'26 December 2004: a word, a lesson and a telephone call. Five minutes, and one thing to know by heart.'},
{t:'Soft Pedal',i:'pedal',u:'soft-pedal/',d:'Six short pieces for a quiet piano, about one house on one day. Listen, or print them and play.'},
{t:'Window Seat',i:'seat',u:'window-seat/',d:'A night train, from the window. Switch the light off first.'},
{t:'Existence Doubtful',i:'doubt',u:'existence-doubtful/',d:'Twelve islands that were on the map. Sail there, and see.'},
{t:'The Ladder',i:'ladder',u:'the-ladder/',d:'A story to read aloud, about a star, a nail, and some beans.'},
{t:'There Was a Heron',i:'heron',u:'there-was-a-heron/',d:'Eight Tamil love poems, two thousand years old. Touch any word.'},
{t:'Four twenties and seventeen',i:'numbers',u:'four-twenties/',d:'How sixteen languages say 97, or any number you like. Danish has a surprise.'},
{t:'One line, every morning',i:'essay',u:'one-line-every-morning/',d:'An essay about kolams, and about counting the wrong thing.'},
{t:'Forty-nine Dots',i:'dots',u:'films/forty-nine-dots.mp4',d:'A film, two minutes. One line goes round every dot, and becomes the tune.'}]],
['To play',[
{t:'Open Me Slowly',i:'box',u:'open-me-slowly/',d:'A wooden box with five locks. Get in, put something in it, and hand the phone to somebody.'},
{t:'The Last Laddoo',i:'laddoo',u:'the-last-laddoo/',d:'The lights went out, and somebody ate it. One of the family is lying. Which one?'},
{t:'One Bell Each',i:'bells',u:'one-bell-each/',d:'One phone on the table, up to six people round it, a bell for each. Play Jingle Bells together.'},
{t:'Don’t Lift a Finger',i:'finger',u:'dont-lift-a-finger/',d:'A drawing game for a room full of people and one phone. Keep the last picture.'},
{t:'Banyan Halt',i:'town',u:'banyan-halt/',d:'A town of twenty-nine people. Whisper one thing to one of them, and see what it is by night.'},
{t:'Answer Back',i:'answer',u:'answer-back/',d:'A board game for two, or for you and the computer. Four touches and you know it.'},
{t:'One-line kolam',i:'kolam',u:'one-line-kolam/',d:'Join the loops until there is one line. It shows you how, then gets harder.'},
{t:'Two dozen clues',i:'cross',u:'two-dozen-clues/',d:'A cryptic crossword. New to them? The first three we solve together.'}]],
['For an evening',[
{t:'The Wrong Line',i:'wrong',u:'the-wrong-line/',d:'A story in five chapters. Allow about forty-five minutes.'},
{t:'As Given in the Tables',i:'tide',u:'films/as-given-in-the-tables.mp4',d:'A film, under five minutes. Watch it only after The Wrong Line.'},
{t:'Do not open until Christmas',i:'book',gift:1,u:'practice-book/do-not-open-until-christmas.pdf',d:'A book to print and draw in. A flat surface and a pencil are all you need.'}]],
['For a year',[
{t:'Once Round',i:'once',gift:2,u:'once-round/',d:'An almanac for 2027. It takes a few seconds a day, all year.'}]]];
