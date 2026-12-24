#!/bin/bash
# resumable: 8 pieces, 2 at a time
N=8316; for k in 0 1 2 3 4 5 6 7; do a=$((k*1040)); b=$(( k==7 ? N : (k+1)*1040 )); [ -f seg_$k.mp4 ] || echo "$a $b seg_$k.mp4"; done | xargs -P2 -L1 python3 film.py full
