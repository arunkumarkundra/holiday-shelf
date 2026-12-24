import json; from best import *
t={}
for m in range(2,13):
    for n in range(m,13): t[f'{m}x{n}']=str(count(rect(m,n)))
for r in range(2,8): t[f'd{r}']=str(count(diamond(r-1)))
gaps={f'd{r}':digraph(diamond(r-1))[0] for r in range(2,8)}; print(gaps)
json.dump(t,open('counts.json','w'),separators=(',',':')); print(len(json.dumps(t)))
