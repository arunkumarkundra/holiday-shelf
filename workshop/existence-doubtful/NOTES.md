# Existence Doubtful: notes (these give everything away)

On sea charts E.D. means existence doubtful. The page is a chart with twelve such islands on it, and later a thirteenth. You sail to one, it goes, you draw a line through its name, and then you read who put it there and who took it off.

## What it is for
It is about two mistakes. The first is to see an island that is not there, because you expected one. The second is to cross out an island that is there, because by then you expect nothing. **Bouvet Island is real.** You arrive in fog, after five islands that weren’t there, and the same two buttons are waiting. Most people should cross it out. Captain Cook did much the same. Nothing cheats: the depth falls from thousands of metres to sixty on the way in, the island’s outline is just visible in the fog, and the other button is Look a little longer. Then you can put it back (stet). Thompson Island, next to it, has the same fog and nothing in it, and the depth says so.

The last page is about language models, which make both mistakes.

## The 380
The depths come from ETOPO1 (2009) at half a degree. At 19°15′S 159°45′E it says 380 metres, among thousands. That is Sandy Island. The ship that went there in 2012 never found less than 1,300. The global grids had used a coastline file that still had the island in it. It was found by accident, while looking up something else, and it is left on the chart: once the island has been crossed out, the number can be seen where it was.

## Ways of going
Each island goes in a way that belongs to its story. Sandy breaks up like a raft of pumice. Morrell’s falls over backwards, like scenery. Sarah Ann goes during an eclipse. Podesta was reported by a Captain Pinocchio, and grows. The Auroras slide east, to where the real rocks are. Dougherty turns white and drifts off. Crocker Land is a mirage. Buss sinks. Bermeja fades. New Moore was real, and is washed away. When Morrell’s goes, the date line on the chart goes straight, as it did in 1910.

## Files
- `sea-data.js`: coasts and depths, packed by `prep.py` from public data (it says which).
- `isles.js`: the islands, their stories and their sources.
- `view.js`: the view from the deck. Everything is horizontal lines, thicker where it is darker. `hills()` makes the islands.
- `chart.js`: the chart. The numbers on it are real.
- `way.js`: finds a way by sea between any two places.
- `sound.js`, `main.js`: the sea, and the voyage.
- `play.py` sails the route and takes pictures; `test.py` checks the rules; `shelf_picture.py` makes the picture for the shelf.

## Not checked
The positions of all the islands, and the dates, were checked against at least one published source each on 24 December 2026; Buss Island never had an agreed longitude. No historian has read it. Nobody has tried it on a slow phone: it draws with fewer dots if it finds itself late.
