# Compares the page's number words with outside lists: ICU (icu4py), num2words, and the Ainu table saved from Omniglot.
import json,re
from icu4py.messageformat import MessageFormat as M
import num2words as nw
me=json.load(open('/tmp/mine.json')); S='\u00ad'
def cmp(l,ref,name):
    d=[(n,me[l][n],ref(n)) for n in range(1,100) if me[l][n]!=ref(n)]; print(l.ljust(4),name.ljust(22),'differences',len(d),d[:9])
for l,c in(('en','en'),('de','de'),('fr','fr'),('ch','fr_CH'),('da','da'),('ka','ka'),('hi','hi'),('ta','ta'),('ja','ja')):
    f=M('{n, spellout}',c); cmp(l,lambda n:f.format({'n':n}).replace(S,''),'ICU')
for l in('en','de','fr','cy','ja'): cmp(l,lambda n:nw.num2words(n,lang=l),'num2words')
