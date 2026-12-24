s=open('tpl.html').read().replace('/*DATA*/',open('puzzle.json').read().replace('</','<\\/')); open('../../two-dozen-clues/index.html','w').write(s); print(len(s))
