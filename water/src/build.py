# Build ../index.html from index.src.html + es_strings.py, with the status, station chips and job states from site_data.py.
# Run dump.py first if the English text changed:  python3 dump.py <abs path to index.src.html> <abs path to en.json>
# en_base.json is the English dump that the ordered ES list was written against; en.json is the current dump.
# A string that is new or reworded since then takes its Spanish from ES_NEW (keyed by the English text).
# Text from site_data.py goes in empty placeholders, <span class="dx" data-d="..."></span>, which this build fills
# with both languages (data_render.py). The Spanish of a string keeps the same placeholders as its English.
import json, os, sys
H=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0,H)
import data_render
data_render.validate()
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
for k,s in d.items():
    e=next(x for kk,x in en if kk==k)
    assert sorted(data_render.PLACEHOLDER.findall(e))==sorted(data_render.PLACEHOLDER.findall(s)), 'The Spanish must keep the placeholders of the English:\n'+e+'\n'+s
src=open(H+'/index.src.html',encoding='utf-8').read()
j=lambda o: json.dumps(o,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')
assert '/*ES*/{}/*ES*/' in src and '/*LES*/{g:[],i:{}}/*LES*/' in src
out=src.replace('/*ES*/{}/*ES*/',j(d)).replace('/*LES*/{g:[],i:{}}/*LES*/',j(LES))
# Every <img> carries width and height (its real pixel size) so the page does not jump while photos load.
# Check them against the files, so a replaced photo cannot leave stale sizes behind.
import re, struct
def size(path):
    b=open(path,'rb').read()
    if b[:8]==b'\x89PNG\r\n\x1a\n': return struct.unpack('>II',b[16:24])
    i=2
    while i<len(b):
        m=b[i+1]; n=struct.unpack('>H',b[i+2:i+4])[0]
        if m in (0xC0,0xC1,0xC2): h,w=struct.unpack('>HH',b[i+5:i+9]); return w,h
        i+=2+n
    raise ValueError(path)
for tag in re.findall(r'<img [^>]*>',re.sub(r'<script>.*?</script>','',src,flags=re.S)):
    a=dict(re.findall(r'([\w-]+)="([^"]*)"',tag))
    for f in [a[k] for k in ('src','data-en','data-es') if k in a and not a[k].startswith('data:')]:
        assert (int(a['width']),int(a['height']))==size(H+'/../'+f),(f,a['width'],a['height'],size(H+'/../'+f))
out=data_render.fill_plan(out)
import sitebar
out=sitebar.inject(out,'plan')
import pagehead
out=pagehead.inject(out,'plan')
open(H+'/../index.html','w',encoding='utf-8').write(out)
print('built',len(out),'bytes;',len(d),'translated strings')
