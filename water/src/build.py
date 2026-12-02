# Build ../index.html from index.src.html + es_strings.py. Run dump.py first if the English text changed.
import json, sys
sys.path.insert(0,'/home/claude/guide/src')
from es_strings import ES, SRC_REPL, LES
en=json.load(open('/home/claude/guide/src/en.json'))
assert len(en)==len(ES),(len(en),len(ES))
d={}
for (k,e),s in zip(en,ES):
    if s is None:
        s=e
        for a,b in SRC_REPL:
            assert a in s,a; s=s.replace(a,b)
    if s!=e: d[k]=s
src=open('/home/claude/guide/src/index.src.html',encoding='utf-8').read()
j=lambda o: json.dumps(o,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')
assert '/*ES*/{}/*ES*/' in src and '/*LES*/{g:[],i:{}}/*LES*/' in src
out=src.replace('/*ES*/{}/*ES*/',j(d)).replace('/*LES*/{g:[],i:{}}/*LES*/',j(LES))
open('/home/claude/guide/index.html','w',encoding='utf-8').write(out)
print('built',len(out),'bytes;',len(d),'translated strings')
if '--pairs' in sys.argv:
    for (k,e),s in zip(en,ES): print('EN:',e,'\nES:',s,'\n')
