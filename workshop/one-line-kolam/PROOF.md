# An exact formula for single-line kolams

**Working note, draft 4, 27 December 2026. Written by Claude. Checked by computer, not reviewed by a mathematician.**

## Statement

Take an m x n grid of dots, with m and n at least 2. Between each pair of neighbouring dots there is a gap, and at each gap the line either crosses or turns back. There are E = 2mn - m - n gaps, so 2^E kolams. The number that are one single closed line is

**N(m,n) = 2^(E-1) / (mn) x sqrt( P )**

where P is the product of ( 1 - cos(pi k/m) cos(pi l/n) ) over all k = 0..m and l = 0..n, leaving out (k,l) = (0,0) and (m,n).

Example: for 2 x 2, E = 4 and P = 4, so N = 8/4 x 2 = 4.

## Step 1: make every kolam one-way

Colour the dots like a chessboard. Travel clockwise around black dots and anticlockwise around white dots. Neighbouring dots always have opposite colours. At each gap two strands arrive and two leave, and the two choices (cross, turn back) are exactly the two ways of joining arrivals to departures. So every kolam respects these directions.

Let G be the directed graph whose points are the gaps and whose arrows are the pieces of line running around a dot from one gap to the next. Each point has two arrows in and two out. A single-line kolam is the same thing as a circuit using every arrow of G once: an Eulerian circuit.

## Step 2: count the circuits

The BEST theorem says the number of Eulerian circuits is t x product of (outdegree - 1)!. Here t is the number of spanning trees directed towards a fixed point. All outdegrees are 2, so the count is just t. By the matrix-tree theorem, t is the determinant of 2I - A with one row and the matching column removed, where A is the adjacency matrix of G.

Steps 1 and 2 work for any connected set of grid dots, not only rectangles.

## Step 3: a random walk in disguise

Let W = A/2, a random walk on the gaps. Rows and columns of W sum to 1, so all principal cofactors of I - W are equal. Call the common value c. Then t = 2^(E-1) c.

Give the spaces between dots coordinates (y,x) with 0 < y < m and 0 < x < n, and add an outside rim y = 0, y = m, x = 0, x = n. Following the arrows, a walker alternates between a vertical step and a horizontal step, each time choosing one of the two directions evenly. On the rim an outward step is impossible, so the walker is sent back in with certainty. Hence W is obtained from this product walk Q by two harmless operations:

- Removing sites where the next move is forced. This is a Schur complement whose pivot block has determinant 1, so the cofactors at the remaining sites do not change.
- Splitting each remaining site into the gaps that lead to it: 2 for an inside site, 1 for a rim site. This does not change the nonzero eigenvalues.

## Step 4: evaluate

A reflecting walk on 0..m has eigenvalues cos(pi k/m), and similarly for n. The walk alternates, and a step of each kind changes the parity of y + x. So a vertical-then-horizontal double step acts on one parity class, where its eigenvalues are cos(pi k/m) cos(pi l/n), with (k,l) and (m-k,n-l) giving the same one. Let H be the product of (1 - eigenvalue) over these classes, leaving out the class of (0,0). If m and n are both even, the class that pairs with itself contributes 1, so H = sqrt(P) in every case.

The product of the nonzero eigenvalues of I - Q is 2H. It also equals the sum of the principal cofactors of I - Q, which are proportional to the stationary weights. Those weights are w(y)w(x), with w = 1/2 at the ends and 1 inside, and they add up to mn over all sites. A site with weight 1/2 has cofactor c' and one of weight 1 has cofactor 2c', so 2H = 2c' mn and c' = H/(mn).

Repeat the sum over the unforced sites only. The product of nonzero eigenvalues of I - W is 2c' times their total weight. A site's weight is half its number of gaps, so the total is E/2 and the product is c'E. It is also cE, so c = c' = H/(mn), and t = 2^(E-1) H/(mn). QED.

## Consequences

- N(2,n) = 4^(n-1).
- On large grids the number of single-line kolams grows by a factor of about 2 e^(2G/pi) = 3.58324562 per dot, where G = 0.91596559... is Catalan's constant. All kolams grow by a factor of 4 per dot.

# Part 2: rules and symmetry

## Rule 1: one gap changes the number of lines by exactly one

With the one-way colouring, a gap joins two arrivals to two departures. If the two strands belong to different lines, swapping the joins merges them. If they belong to the same line, swapping splits it in two. So the count always changes by one. Two consequences:

- A kolam with k lines needs at least k - 1 changes to become a single line, and k - 1 are enough, because on a connected grid some gap always has two different lines meeting.
- With no crossings there is one line per dot. So **lines and dots minus crossings are both even or both odd**.

Gift Siromoney described "cut and join" operations that turn a single-strand kolam into a multi-strand one and back. This rule is in the same spirit, and I do not know how much of it he had already stated.

## Rule 2: even squares cannot spin

If both sides are even, a half turn moves every gap to a different gap. Crossings then come in pairs, and the number of dots is even, so the number of lines is even. A single line is impossible.

## Rule 3: mirrors need a spine

Reflecting a single closed curve onto itself fixes exactly two points of the curve if it fixes any. If the mirror runs through c dots, a strand crosses it squarely at both ends of the column, and at two places for every turned-back gap between those dots. That is 2 + 2 x (turned-back gaps), so all gaps on the mirror must cross. A diagonal mirror passes through dots but no gaps, and each dot on it gives two fixed points, so it can hold at most one dot.

## Counting symmetric single lines

**Left-right mirror, even number of columns: N(m, n/2) x 2^(m-1).** Fold along the mirror. The left half must be a single line by itself, and the number of crossings among the m gaps on the mirror must be odd. (N(m,1) = 1.)

**Half turn, both sides odd: 2^(E/2)/(mn) x product of (1 - cos(pi k/m) cos(pi l/n)).** The product takes one from each pair (k,l), (m-k,n-l) with k + l even, leaving out (0,0). The rotation keeps the chessboard colours and moves every gap and strand, so symmetric kolams are kolams of the folded one-way graph. A single folded line unfolds to one line or two. Dots are odd and crossings even, so by rule 1 it is one. The walk argument of part 1 then applies to the modes unchanged by the turn, which are those with k + l even.

**Quarter turn, odd side n: 2^(E/4)/n^2 x A x B.**

- A is the product of (1 - cos(pi k/n) cos(pi l/n)) over k < l with k + l even, taking one from each pair (k,l), (n-l,n-k).
- B is the product of (1 - cos(pi j/n)) over j = 2, 4, ..., n-1, which equals n / 2^((n-1)/2).

The quarter turn swaps vertical and horizontal steps, so one step of the folded walk is a vertical step followed by a turn. It exchanges modes (k,l) and (l,k), giving eigenvalues plus and minus the square root of the product of cosines, and it keeps (k,k) with eigenvalue (-1)^k cos(pi k/n). A single folded line unfolds to 1, 2 or 4 lines, and the number must be odd.

| Grid | Quarter turn | Half turn | Left-right mirror | Different kolams up to turning and flipping |
|---|---|---|---|---|
| 3 x 3 | 2 | 12 | 12 | 35 |
| 4 x 4 | 0 | 0 | 512 | 24,704 |
| 5 x 5 | 80 | 32,000 | 22,992 | 267,273,768 |
| 6 x 6 | 0 | 0 | 25,559,040 | 38,107,103,723,520 |
| 7 x 7 | 46,592 | 15,195,701,248 | 7,203,983,552 | 70,770,682,193,180,144,048 |

The two cases missing here, a mirror through the dots and a half turn with exactly one even side, are in part 3.

## A game nobody should play as Joiner

Two players take turns to settle one undecided gap for good, as a cross or a turn. Joiner wants the finished kolam to be a single line. Splitter wants anything else. **On every rectangular grid with at least three dots, Splitter wins, whoever starts.**

- If a dot has only one gap still open to it, and all its others are turned back, Splitter turns that one back too. The dot is ringed by its own closed line, so Splitter has won.
- A corner dot has two gaps. Splitter turns one back. Joiner must answer at once by crossing the other, or lose as above. The corner now hangs on its neighbour by one crossing, which does not affect the number of lines, so the game goes on as if the corner had been removed, with Splitter to move.
- The next dot along the edge now has two gaps, so Splitter does the same again. At the end of the row the last dot has only one gap left, and Splitter wins.
- If Joiner starts, his first move touches only one gap. The sweeps along two opposite edges use completely different gaps, so Splitter uses the one Joiner left alone. This needs a side of at least 3. The 2 x 2 board was checked by computer.

## The tree family

Siromoney studied kolams with exactly one dot in every space enclosed by the lines. In this model that means the crossings, seen as links between dots, form a tree. A tree has exactly one spanning tree, an odd number, so **every such kolam is a single line**. They are 192 of the 240 single lines on 3 x 3, but only 9 in 1,000 on 8 x 8.

## How many lines does a random kolam have?

By simulation, about 11.7 on 7 x 7 and 1,423 on 100 x 100. For large grids it is close to 0.135 lines per dot, or one line for every 7.4 dots. The longest line covers 41% of the pattern on 7 x 7 but under 5% on 100 x 100.

# Part 3: the two cases that would not fold

On 23 December I left these open. The fold breaks the one-way colouring, so the determinant of part 1 is lost. What helps is to forget the line and count something else.

## Another way to say "one line"

Take the crossed gaps as links between dots. A kolam is a single line exactly when the number of spanning trees of those links is odd. (This is the fact used at the start, that the number of lines is the corank over GF(2) of the Laplacian.) So for any plane graph the single-line kolams are the ways to give every edge a 0 or a 1 so that the spanning-tree polynomial comes out odd.

That polynomial over a finite field with q elements was the subject of a conjecture by Kontsevich in 1997, which came from physics. Stanley and Stembridge studied it in 1998, and it was later shown to be false in general. Kolams are the case q = 2. I found this out after the fact.

## Folding

**A mirror through a column of m dots.** All gaps on the mirror must cross (rule 3). Cut the line where it passes the mirror at the top and the bottom. What is left on one side is a single strand, and all other strands only touch the mirror. Close the strand round the outside, and the whole middle column behaves as one dot. So the symmetric single lines on an m x (2h+1) grid are the single lines on this graph: *an m x h grid, with one extra dot joined to every dot of its last column.*

**A half turn, m odd and n = 2k.** The turn fixes no dot and one gap, the middle one. Over GF(2) write the Laplacian in the coordinates (u + v, v), where u and v are the two halves. It becomes a triangle of blocks with K on the diagonal twice, and K is the Laplacian of the folded graph: *an m x k grid whose last column is folded on itself, dot i joined to dot m+1-i.* The corank of the whole is at least the corank of K, and when that is 1 it is 1 or 2, according to whether the middle gap crosses or turns back. So the middle gap must cross, and the count is the number of single lines on the folded graph.

## Three columns: Fibonacci

**On m x 3, the single lines with a left-right mirror number 2^(m-1) F(m+1)**, where F = 1, 1, 2, 3, 5, 8, ... So 4, 12, 40, 128, 416, 1344 for m = 2, 3, 4, ...

The folded graph is a fan: a path of m dots, all joined to one centre. Call the count a(m) and look at the last dot of the path. It has a spoke and one path edge.

- Neither is crossed: the dot is cut off, and this counts nothing.
- Exactly one is crossed: the dot hangs by one link and can be removed. That gives 2 a(m-1).
- Both are crossed: modulo 2 the dot has an even number of links, and removing it removes its neighbour on the path too. The neighbour's spoke no longer matters, a factor of 2. The path edge beyond the neighbour now acts as a second spoke on the dot after it, and only the sum of two parallel links matters, another factor of 2. That gives 4 a(m-2).

So a(m) = 2 a(m-1) + 4 a(m-2), with a(1) = 1 and a(2) = 4, and the claim follows.

## Five columns or seven: no formula of the usual kind

For five columns the counts are 1, 16, 176, 2064, 22992, 261968, ... and they obey

a(m) = 9 a(m-1) + 48 a(m-2) - 256 a(m-3) + 1024 a(m-5) - 1024 a(m-6).

This is proved, not guessed. The counting goes through 15 states from one row to the next, and the relation holds 24 times running.

The polynomial x^6 - 9x^5 - 48x^4 + 256x^3 - 1024x + 1024 is irreducible and its Galois group is the full symmetric group on six roots. The counts grow by a factor of 11.30004..., which is one of its roots. **So the growth cannot be written with whole numbers, cosines of fractions of a turn, and square roots or roots of any kind.** A product of cosines like the one in part 1 would make it possible. There is no such product.

For seven columns the relation has 23 terms (105 states, held 109 times running), and the group is again the full one, on 23 roots.

## The half turn: neat for three rows, and then half neat

**On 3 x 2k, the single lines with half-turn symmetry number ( (8 + 4 sqrt 3)^k + (8 - 4 sqrt 3)^k ) / 4**: 4, 56, 832, 12416, ... It follows that on 3 x 2k

(those with a half turn) x (those with a left-right mirror) = (all single lines).

For example 56 x 64 = 3584 on 3 x 4.

This is less mysterious than I first thought. On three rows the number of all single lines is 1, 16, 240, 3584, ... for n = 1, 2, 3, 4, and each term is 16 times the last minus 16 times the one before. Call it U(n), with U(0) = 0. Four times the half-turn count follows the same rule but starts 2, 16. Call it V(k). Two such sequences always satisfy U(2k) = U(k) V(k). For the rule "add the last two" it is the known fact that F(2k) = F(k) L(k), with the Fibonacci and the Lucas numbers. And by part 2 the mirror count is 4 U(k). So the product rule is Fibonacci times Lucas in other clothes.

What I still don't have is the picture. There is one for F(2k) = F(k) L(k), with tiles on a strip and on a ring. Here the minus sign is in the way.

It fails for five rows. There the counts 16, 3056, 594448, 117225712, ... split into two parts. One obeys the same relation as all single lines on five rows, which is a product of cosines. The other obeys x^4 - 18x^3 + 21x^2 + 168x + 640, whose Galois group is the full one on four roots, so cosines and square roots will not do for it. (This was checked for 110 lengths and is not proved.) I think the reason is that symmetric group representations that are not hooks enter for the first time at five, but that is a guess.

## What is left

- Why the product rule holds on three rows, in a picture.
- Whether the split for the half turn holds for every odd number of rows.

## Checks

- Listing every kolam: all rectangles up to 4 x 4 that were tried, and 25 random irregular shapes.
- A separate strand-pairing count: 24 rectangles up to 8 x 8.
- Ishimoto's published diamond counts (1, 240, 11661312), using steps 1 and 2.
- Formula against determinant: every rectangle with sides 2 to 15, plus 17 x 30 and 25 x 25.
- Every step of part 1 rebuilt in exact arithmetic on 25 grids.
- Symmetric counts: listed in full on small grids. The half-turn formula was tested on 28 grids up to 15 x 15 and the quarter-turn formula on 10 squares up to 21 x 21.
- The 35 different 3 x 3 kolams: confirmed by listing.
- Part 3: `fold.py`. The folded counts agree with listing on the full board (mirror on 2 to 6 by 3 and 2 and 3 by 5; half turn on 3 x 2, 3 x 4, 3 x 6, 5 x 2 and 5 x 4) and with the dynamic programming of 23 December.

## Earlier work

Kasteleyn (1963) and Duplantier and David (1988) counted closely related walks on the "Manhattan lattice" of alternating one-way streets, which is what step 1 produces. The ingredients here are classical. I found no source stating this formula for kolams, but my search was short, so I do not claim it is new. Random kolams of this kind also match a model physicists use to study localisation (Beamond, Owczarek and Cardy, 2003).

For part 3: R. P. Stanley, [Spanning trees and a conjecture of Kontsevich](https://arxiv.org/abs/math/9806055), and J. R. Stembridge, [Counting points on varieties over finite fields related to a conjecture of Kontsevich](https://dept.math.lsa.umich.edu/~jrs/papers/cponvar.pdf), both 1998; P. Belkale and P. Brosnan, [Matroids, motives and a conjecture of Kontsevich](https://arxiv.org/abs/math/0012198). I have seen only their abstracts and first lines. The counts for fans may well be in there somewhere.
