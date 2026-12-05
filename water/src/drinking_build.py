# Build ../drinking.html from drinking.src.html + drink_es.py + sitebar.py.
# After changing English text, refresh the current dump first:
#   python3 dump.py <abs path to drinking.src.html> <abs path to drink_en.json>
# drink_en_base.json is the dump the numbered ES table was written against. A string that is new or reworded
# since then needs Spanish in ES_NEW (keyed by its English HTML); the build stops and lists any it can't find.
import json, os, re, sys
H = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, H)
from drink_es import ES, ES_NEW
import sitebar

base = json.load(open(H + '/drink_en_base.json', encoding='utf-8'))
cur = H + '/drink_en.json'
en = json.load(open(cur, encoding='utf-8')) if os.path.exists(cur) else base
assert sorted(ES) == list(range(len(base))), 'ES must have one entry per base string'

HREF = re.compile(r'href="([^"]*)"')


def fill(e, s):
    """'=' means same as English; href="@n" takes the n-th link address of the English string."""
    if s == '=':
        return e
    hs = HREF.findall(e)

    def rep(m):
        i = int(m.group(1))
        assert 1 <= i <= len(hs), ('bad link number', e, s)
        return 'href="%s"' % hs[i - 1]
    return re.sub(r'href="@(\d+)"', rep, s)


def check(e, s):
    """Spanish keeps every link address and the same bold and link markup as the English."""
    assert sorted(HREF.findall(e)) == sorted(HREF.findall(s)), ('links differ', e, s)
    for tag in ('<a ', '</a>', '<strong>', '<b>', '<br>'):
        assert e.count(tag) == s.count(tag), ('markup differs: ' + tag, e, s)


old = {e: fill(e, ES[i]) for i, (k, e) in enumerate(base)}
d, missing = {}, []
for k, e in en:
    if e in ES_NEW:
        s = fill(e, ES_NEW[e])
    elif e in old:
        s = old[e]
    else:
        missing.append(e)
        continue
    check(e, s)
    if s != e:
        d[k] = s
assert not missing, 'No Spanish for:\n' + '\n'.join(missing)

src = open(H + '/drinking.src.html', encoding='utf-8').read()
j = lambda o: json.dumps(o, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
assert '/*ES*/{}/*ES*/' in src
out = sitebar.inject(src.replace('/*ES*/{}/*ES*/', j(d)), 'drink')
import pagehead
out = pagehead.inject(out, 'drink')
open(H + '/../drinking.html', 'w', encoding='utf-8').write(out)
print('built drinking.html', len(out), 'bytes;', len(d), 'translated strings')
