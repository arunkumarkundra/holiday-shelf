# Seven Neighbours

- `flock.js`: the birds, in three dimensions, no drawing. Each one feels its k nearest (default 7): keep apart, fly the same way, close up (only birds at the edge feel this strongly). Besides that there is the roost they circle, a height they like, and the hawk.
- The dark band: a frightened bird rolls to one side and back within half a second, and neighbours copy it a little later and a little less. Birds are drawn as flat shapes in space, so a bird that rolls shows more wing. Nothing is coloured darker.
- `main.js`: camera, evening, lake (the scene is drawn once on a sheet and mirrored in strips), hawk, words, sound of wings (filtered noise). If frames take longer than 30 ms for a while, a quarter of the birds go.
- `node sim.js`: how agreed and how spread the flock is, for several k. `node attack.js`: a hawk flies through nine times; counts the pieces (groups more than 5 m apart). With 1000 birds, two seconds after: 3.9 pieces for k=1, 2.4 for 3, 1.1 for 7, 1.0 for 14. The numbers on the last page come from there; run it again if the forces change.
- `test.py` (60 checks), `look.py` (pictures).

Sources, all on the last page: Ballerini et al. 2008 (six to seven neighbours), Hemelrijk et al. 2015 (the bands are orientation, not density), RoundGlass Sustain (rosy starlings in India).

Not checked: speed on a real phone; by anybody who studies birds.
