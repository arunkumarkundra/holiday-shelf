"""python3 build.py <out folder of render.py>: puts the times into the page's own file."""
import json,sys
t=json.load(open(sys.argv[1]+'/time.json'));K=dict(t['marks'])
open('../../the-last-one-up/time.js','w').write('const T='+json.dumps(dict(end=t['end'],marks=t['marks'],notes=t['notes']),separators=(',',':'))+';')
