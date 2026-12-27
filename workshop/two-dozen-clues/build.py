s=open('tpl.html').read().replace('/*DATA*/',open('puzzle.json').read().replace('</','<\\/')); open('../../two-dozen-clues/index.html','w').write(s); print(len(s))
import subprocess,sys,os; subprocess.run([sys.executable,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../teaspoons/place.py')],check=True) # see workshop/teaspoons/NOTES.md
import subprocess,sys,os; subprocess.run([sys.executable,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../links/heads.py'),'two-dozen-clues'],check=True) # the icon and the link preview
