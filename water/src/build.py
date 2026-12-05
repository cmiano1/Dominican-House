# Build ../index.html from index.src.html + es_strings.py.
# Run dump.py first if the English text changed:  python3 dump.py <abs path to index.src.html> <abs path to en.json>
# en_base.json is the English dump that the ordered ES list was written against; en.json is the current dump.
# A string that is new or reworded since then takes its Spanish from ES_NEW (keyed by the English text).
import json, os, sys
H=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0,H)
from es_strings import ES, SRC_REPL, LES, ES_NEW
base=json.load(open(H+'/en_base.json')); en=json.load(open(H+'/en.json'))
assert len(base)==len(ES),(len(base),len(ES))
old={e:s for (k,e),s in zip(base,ES)}
d={}; missing=[]
for k,e in en:
    if e in ES_NEW: s=ES_NEW[e]
    elif e in old: s=old[e]
    else:
        s=None
        if not any(a in e for a,b in SRC_REPL): missing.append(e); continue
    if s is None:
        s=e
        for a,b in SRC_REPL:
            if a in s: s=s.replace(a,b)
    if s!=e: d[k]=s
assert not missing, 'No Spanish for:\n'+'\n'.join(missing)
src=open(H+'/index.src.html',encoding='utf-8').read()
j=lambda o: json.dumps(o,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')
assert '/*ES*/{}/*ES*/' in src and '/*LES*/{g:[],i:{}}/*LES*/' in src
out=src.replace('/*ES*/{}/*ES*/',j(d)).replace('/*LES*/{g:[],i:{}}/*LES*/',j(LES))
import sitebar
out=sitebar.inject(out,'plan')
open(H+'/../index.html','w',encoding='utf-8').write(out)
print('built',len(out),'bytes;',len(d),'translated strings')
