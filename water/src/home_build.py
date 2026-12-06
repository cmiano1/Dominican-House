#!/usr/bin/env python3
# Build the site's front door, the repo-root index.html (https://cmiano1.github.io/Dominican-House/): what the place
# is, the latest status, a few numbers, and three doors, one per audience (family and friends following along, the
# people doing the work, the household).
#   python3 water/src/home_build.py        (build_all.py runs it after the journal and before sw_build.py)
#
# Nothing on it is typed twice, so it cannot disagree with the water pages:
#   - the status line is the plan page's own (STATUS in site_data.py, through data_render.plan_html)
#   - the numbers are the journal's own tiles, as journal_build.stat_tiles() writes them (TILES says which ones)
#   - the next job, its words and the link to its steps are the journal's "What's next" (journal_build.next_line)
#   - the latest journal entry and the "Updated" date come from the journal's days (its cards and site_data.LOG)
#   - the pipe length is FACTS['pipe_length'] in site_data.py; the house rule is En la casa's (casa_content.py)
# Built like the water pages: both languages are in the HTML as <span data-t="en">/<span data-t="es"> pairs, as in
# the bar at the top, and CSS shows the one in <html lang>. The shared head (pagehead.py, page 'home') picks the
# language before the page draws; the bar's buttons save the choice in localStorage 'wsg_lang', so it carries to the
# water pages and back. The page sits outside water/, so the offline cache (water/sw.js) does not cover it.
# Every link is checked against the built pages (files and #anchors); the build stops if one does not resolve.
import html, json, os, re, sys
H = os.path.dirname(os.path.abspath(__file__))
WATER = os.path.dirname(H)
ROOT = os.path.dirname(WATER)
sys.path.insert(0, H)

import data_render as DR
import journal_build as JB
import work_content as WC
import casa_content as CC
import sitebar
import pagehead

SD = DR.SD

# ------------------------------------------------------------------ the words of this page
# Every text is a pair (English, Dominican Spanish), third person in both, never an em dash, as on the water pages.
TITLE = ("Los Mogotes: the farm house and its water", "Los Mogotes: la casa de la finca y su agua")
H1 = ("The farm house at Los Mogotes", "La casa de la finca en Los Mogotes")
# {ft} and {m}: the length of the pipe, from FACTS['pipe_length']
LEDE = ("A family farm house near Los Mogotes, Villa Altagracia, in the Dominican Republic. Its water comes from a stream "
        "in the hills, through about {ft} ft ({m} m) of pipe. The water system is being fixed one trip at a time, and this "
        "site tells how it is going.",
        "Una casa en la finca de la familia, cerca de Los Mogotes, Villa Altagracia, en la República Dominicana. El agua le "
        "llega de un arroyo en la loma, por unos {ft} pies ({m} m) de tubo. El sistema de agua se va arreglando viaje por "
        "viaje, y aquí se cuenta cómo va.")
PHOTO = 'water/site/house.jpg'
PHOTO_ALT = ("The house, where the water line ends", "La casa, donde termina la línea del agua")
GO = ("Read the journal", "Leer el diario")
# The journal's tiles shown here, by their English label, in this order. The last tile is the next job.
TILES = ['days of work', 'leaks closed', 'problems found along the way']
NEXT_K = ("Next job", "Próximo trabajo")
LATEST = ("Latest in the journal", "Lo último del diario")
STEPS_SUB = ("The next job, step by step", "El próximo trabajo, paso a paso")
# The doors: a class, the title, who it is for, then the links: (address, label, line under it). '@latest' and '@next'
# stand for the journal's latest entry and the steps of the next job. The household's door is written Spanish first.
DOORS = [
    ('follow', ("Following along", "Para estar al tanto"),
     ("For family and friends: how the work is going, with photos.", "Para la familia y los amigos: cómo va el trabajo, con fotos."),
     [('@latest', LATEST, None),
      ('water/index.html#why', ("The plan, in short", "El plan, en pocas palabras"),
       ("Why change it: what goes wrong, and what fixes it", "Por qué cambiarlo: lo que falla y lo que lo arregla")),
      ('water/index.html#system', ("The map of the system", "El mapa del sistema"),
       ("Where each part sits, from the stream to the house", "Dónde está cada parte, del arroyo a la casa"))]),
    ('work', ("Doing the work", "Para hacer el trabajo"),
     ("For whoever does the work, on the hill and at the store.", "Para los que hacen el trabajo, en la loma y en la ferretería."),
     [('@next', None, STEPS_SUB),
      ('water/work.html', ("The work guide", "La guía de trabajo"), ("Phase 1, step by step", "La fase 1, paso a paso")),
      ('water/index.html#buy', ("The buy list", "La lista de compras"),
       ("What to buy at the ferretería, and how to ask for it", "Lo que hay que comprar en la ferretería, y cómo pedirlo")),
      ('water/work.html#log', WC.LOG_H, ("Every work day in a few lines, newest first", "Cada día de trabajo en pocas líneas, lo más reciente arriba"))]),
    ('casa', ("At the house", "En la casa"),
     ("For the people who live at the house.", "Para los que viven en la casa."),
     [('water/casa.html', ("At the house", "En la casa"),
       ("The valve positions and the cards to print", "Las posiciones de las llaves y las tarjetas para imprimir")),
      ('water/casa.html#regla', CC.H_RULE, CC.RULE),
      ('water/drinking.html', ("Drinking water", "Agua de tomar"),
       ("How each treatment works, and the plan for the house", "Cómo funciona cada tratamiento, y el plan para la casa"))]),
]
SPANISH_FIRST = {'casa'}
UPDATED = ("Updated %s.", "Actualizado el %s.")
FIRST = ("The water is the first project on this site.", "El agua es el primer proyecto de esta página web.")


# ------------------------------------------------------------------ helpers
def T(p):
    """Bilingual inline text, as in the bar at the top: CSS shows the span of <html lang>."""
    if isinstance(p, str):
        return p
    return '<span data-t="en">%s</span><span data-t="es" lang="es">%s</span>' % p


def E(s):
    return html.escape(s, True)


def cap(p):
    return tuple(s[:1].upper() + s[1:] for s in p)


def low(s):
    """'The valve positions' -> 'the valve positions', after a colon; 'SW Maps' stays as it is."""
    return s[:1].lower() + s[1:] if s[1:2].islower() else s


def fail(msg):
    sys.exit('home_build: ' + msg)


def journal_tiles():
    """The journal's tiles as it writes them, by English label: {label: (class, value, label, line under it)}."""
    out = {}
    pair = re.compile(r'<span class="l-en">(.*?)</span><span class="l-es" lang="es">(.*?)</span>$', re.S)
    for cls, v, lb, sub in re.findall(r'<li(?: class="([^"]*)")?><b>(.*?)</b><span>(.*?)</span><small>(.*?)</small></li>',
                                      JB.stat_tiles(JB.entries()), re.S):
        parts = [pair.match(x) for x in (v, lb, sub)]
        if all(parts):
            v, lb, sub = [m.groups() for m in parts]
            out[lb[0]] = (cls, v, lb, sub)
    return out


def status_line():
    """The plan page hero's status line ("Latest, Dec 5: ..."), with the plan page's d-en/d-es spans as data-t pairs."""
    s = DR.plan_html('status')
    s, a = re.subn(r'<span class="d-en">', '<span data-t="en">', s)
    s, b = re.subn(r'<span class="d-es" lang="es">', '<span data-t="es" lang="es">', s)
    if a != 1 or b != 1:
        fail('the plan page status line changed shape: %s' % s[:120])
    return s


def pipe():
    ft = SD.FACTS['pipe_length']['value'][0]
    m = int(round(int(ft.replace(',', '')) * 0.3048 / 10.0) * 10)
    return ft, '{:,}'.format(m)


# ------------------------------------------------------------------ the parts of the page
def hero():
    ft, m = pipe()
    lede = (LEDE[0].format(ft=ft, m=m), LEDE[1].format(ft=ft, m=m))
    w, h = JB.imgsize(PHOTO[len('water/'):])
    return ('<div class="hero"><div class="wrap">'
            '<img class="photo" src="%s" width="%d" height="%d" alt="%s" data-alt-en="%s" data-alt-es="%s" decoding="async">'
            '<h1>%s</h1><p class="lede">%s</p><p class="stat">%s</p>'
            '<p class="gop"><a class="go" href="water/journal.html">%s <span aria-hidden="true">&rarr;</span></a></p>'
            '</div></div>') % (PHOTO, w, h, E(PHOTO_ALT[0]), E(PHOTO_ALT[0]), E(PHOTO_ALT[1]), T(H1), T(lede), status_line(), T(GO))


def glance(nxt):
    tiles, li = journal_tiles(), []
    for k in TILES:
        if k not in tiles:
            fail('the journal has no tile "%s" any more (it has: %s). Change TILES in home_build.py.' % (k, ', '.join(tiles)))
        cls, v, lb, sub = tiles[k]
        li.append('<li%s><b>%s</b><span>%s</span><small>%s</small></li>' % (' class="%s"' % cls if cls else '', T(v), T(lb), T(sub)))
    when, what = nxt[0], nxt[1]
    li.append('<li class="nx"><span class="k">%s</span><b>%s</b><small>%s</small></li>' % (T(NEXT_K), T(what), T(cap(when))))
    return ('<section class="glance" aria-labelledby="glance"><h2 id="glance">%s</h2><ul class="stats">%s</ul></section>') % (
        T(JB.GLANCE), ''.join(li))


def door_links(links, nxt, latest, es_first):
    out = []
    for href, label, sub in links:
        if href == '@latest':
            e = latest
            when = DR.days(e['date'])
            sub = (when[0] + ': ' + e['title'][0], when[1] + ': ' + e['title'][1]) if e.get('title') else when
            href = 'water/journal.html#' + JB.anchor(e)
        elif href == '@next':
            if not nxt[2]:
                continue           # no steps to link to: the work guide's own link follows
            href, label = 'water/' + nxt[2][0], nxt[2][1]
        if es_first:
            # Spanish first in both views; the English follows in the English view only
            body = ('<b lang="es">%s</b><small lang="es">%s</small><small class="gl" data-t="en">%s: %s</small>'
                    % (label[1], sub[1], label[0], low(sub[0])))
        else:
            body = '<b>%s</b><small>%s</small>' % (T(label), T(sub))
        out.append('<li><a href="%s">%s</a></li>' % (href, body))
    return '<ul class="links">%s</ul>' % ''.join(out)


def doors(nxt, latest):
    o = []
    for cls, title, who, links in DOORS:
        es_first = cls in SPANISH_FIRST
        if es_first:
            h = '<span lang="es">%s</span><small class="gl" data-t="en">%s</small>' % (title[1], title[0])
            w = '<span lang="es">%s</span><span class="gl" data-t="en">%s</span>' % (who[1], who[0])
        else:
            h, w = T(title), T(who)
        o.append('<section class="door %s" aria-labelledby="d-%s"><h2 id="d-%s">%s</h2><p class="who">%s</p>%s</section>' % (
            cls, cls, cls, h, w, door_links(links, nxt, latest, es_first)))
    return '<div class="doors">%s</div>' % ''.join(o)


def footer(latest_day):
    d = DR.day(latest_day, True)
    return '<footer><div class="wrap"><p>%s %s</p></div></footer>' % (
        T((UPDATED[0] % d[0], UPDATED[1] % d[1])), T(FIRST))


# ------------------------------------------------------------------ style
COND = JB.COND
BODY = JB.BODY
CSS = r''':root{--cal:#f4f7f3;--paper:#fff;--ink:#10242b;--agua:#0e4f5c;--tubo:#1e6fd9;--tubo-d:#1b66cc;--wat:#bfe0f5;--casa:#f2b632;--truper:#d9480f;--truper-d:#c2410c;--rule:#c9d3d1;--mut:#44565d;--dn:#e3f0ee;--fd:#fef1ea;color-scheme:light}
/* the water pages' look: heavy ink lines, one yellow, orange for trouble, teal for done; a column for one hand */
*{box-sizing:border-box}
body{margin:0;background:var(--cal);color:var(--ink);font:17px/1.55 BODY}
html:not([lang^=es]) [data-t=es],html[lang^=es] [data-t=en]{display:none!important}
.wrap{max-width:720px;margin:0 auto;padding:0 16px}
h1,h2,.go,.stats b,.stats .k,.links b{font-family:COND}
h1{font-size:2.3rem;line-height:.98;margin:14px 0 0;color:var(--agua);font-weight:700;text-wrap:balance}
h2{font-size:1.6rem;line-height:1.05;margin:0;font-weight:700;text-wrap:balance}
p{margin:8px 0}a{color:var(--tubo-d)}
img{max-width:100%;height:auto;display:block}
:focus-visible{outline:3px solid var(--tubo);outline-offset:2px}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
/* what this is */
.hero{background:var(--paper);border-bottom:3px solid var(--agua);padding:16px 0 20px}
.photo{width:100%;height:auto;aspect-ratio:3/2;object-fit:cover;object-position:50% 45%;border:2px solid var(--ink);border-radius:6px;background:var(--wat)}
.lede{color:var(--mut);margin:8px 0 0}
.stat{margin:14px 0 0;padding:8px 12px 9px;background:var(--dn);border-left:6px solid var(--agua);border-radius:0 5px 5px 0;font-weight:700;line-height:1.45}
.gop{margin:16px 0 0}
.go{display:inline-block;padding:10px 16px 11px;background:var(--casa);color:var(--ink);border:2px solid var(--ink);border-radius:6px;font-weight:700;font-size:1.35rem;line-height:1.1;text-decoration:none}
.go:hover{background:#f6c75a}
@media (min-width:600px){.photo{aspect-ratio:2/1;object-position:50% 40%}h1{font-size:2.6rem}}
/* at a glance: the journal's tiles */
.glance{margin:24px 0 0}
.glance h2{color:var(--agua)}
.stats{list-style:none;padding:0;margin:10px 0 0;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:8px}
.stats li{margin:0;background:var(--paper);border:2px solid var(--ink);border-radius:6px;padding:8px 10px 9px;display:flex;flex-direction:column;min-width:0}
.stats b{font-size:2.3rem;line-height:1;font-weight:700;color:var(--agua)}
.stats li.long b{font-size:1.65rem;line-height:1.05}
.stats span{font-weight:700;line-height:1.2;margin-top:3px}
.stats small{font-size:.95rem;line-height:1.3;color:var(--mut);margin-top:3px;text-wrap:pretty}
.stats li.good{border-color:var(--agua);box-shadow:inset 0 5px 0 var(--agua)}
.stats li.found{border-color:var(--truper-d);box-shadow:inset 0 5px 0 var(--truper-d)}.stats li.found b{color:var(--truper-d)}
.stats li.nx{border-color:var(--truper-d);border-left-width:8px}
.stats .nx .k{font-size:1.3rem;line-height:1.05;color:var(--truper-d);margin:0}
.stats .nx b{font:700 1rem/1.3 BODY;color:var(--ink);margin-top:5px}
@media (min-width:600px){.stats{grid-template-columns:repeat(4,minmax(0,1fr))}}
/* three doors, one per audience */
.doors{display:grid;gap:12px;margin:24px 0 0}
@media (min-width:600px){.doors{grid-template-columns:repeat(2,minmax(0,1fr))}.door.casa{grid-column:1/-1}}
.door{background:var(--paper);border:2px solid var(--ink);border-top-width:8px;border-radius:6px;padding:10px 12px 4px;min-width:0}
.door.follow{border-top-color:var(--agua)}.door.work{border-top-color:var(--truper-d)}.door.casa{border-top-color:var(--casa)}
.door h2{color:var(--agua)}.door.work h2{color:var(--truper-d)}
.who{margin:4px 0 8px;color:var(--mut);line-height:1.4}
.gl{display:block;color:var(--mut);font-weight:400}
h2 .gl{font:400 1rem/1.3 BODY;margin-top:2px}
.links{list-style:none;padding:0;margin:0}
.links li{margin:0;border-top:1px solid var(--rule)}
.links a{display:block;padding:8px 2px 10px;color:var(--ink);text-decoration:none}
.links a:hover{background:var(--cal)}
.links b{display:block;font-size:1.25rem;line-height:1.15;color:var(--tubo-d);text-decoration:underline;text-decoration-thickness:2px;text-underline-offset:3px}
.links small{display:block;font-size:.95rem;line-height:1.35;color:var(--mut);margin-top:3px}
.links small.gl,.who .gl{font-style:italic}
/* the date it was updated */
body>footer{margin:28px 0 0;padding:12px 0 30px;border-top:3px solid var(--agua);font-size:.95rem;color:var(--mut)}
@media (max-width:359px){h1{font-size:2.05rem}.stats b{font-size:2rem}.door{padding-left:10px;padding-right:10px}}
'''.replace('COND', COND).replace('BODY', BODY)

# ------------------------------------------------------------------ script
# The shared head script (pagehead.py) picked the language before the page drew, in the site's order (a ?lang=
# link, then the saved choice, then the phone), saved a ?lang= choice and took ?lang= off the address. This one
# follows the bar's buttons, as on the water pages, and keeps the title and the photo's alt text in step.
JS = r'''(function(){
const TITLE=__TITLE__,root=document.documentElement,$$=s=>[...document.querySelectorAll(s)],ok=l=>l==='es'||l==='en';
function stored(){try{const s=localStorage.getItem('wsg_lang');return ok(s)?s:null}catch(e){return null}}
/* the address keeps a ?lang= only on a phone that cannot save the choice: there it follows a switch, so a reload keeps it */
function follow(l){try{if(/[?&]lang=/.test(location.search))history.replaceState(history.state,'',location.pathname+location.search.replace(/([?&])lang=[^&#]*/,'$1lang='+l)+location.hash)}catch(e){}}
let lang=root.dataset.l==='es'?'es':'en';
function setLang(l,save){lang=l==='es'?'es':'en';root.dataset.l=lang;root.lang=lang==='es'?'es-DO':'en';document.title=TITLE[lang];
 if(save){try{localStorage.setItem('wsg_lang',lang)}catch(e){}follow(lang)}
 $$('.lang button').forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.l===lang)));
 $$('img[data-alt-en]').forEach(i=>{i.alt=i.getAttribute('data-alt-'+lang)});
 root.classList.remove('i18n-wait')}
$$('.lang button').forEach(b=>b.addEventListener('click',()=>setLang(b.dataset.l,true)));
/* back to this page from the cache, or a switch in another open tab: follow the saved choice */
addEventListener('pageshow',e=>{const s=stored();if(e.persisted&&s&&s!==lang)setLang(s,false)});
addEventListener('storage',e=>{if(e.key==='wsg_lang'&&ok(e.newValue)&&e.newValue!==lang)setLang(e.newValue,false)});
setLang(lang,false);
})();'''


# ------------------------------------------------------------------ checks
def check_links(page):
    """Every link and picture of the page must resolve: a relative address or one on the live site names a file in this
    build, and an #anchor names an id in that page. The preview's addresses (og:url, og:image) are checked too.
    Other sites' addresses are left alone."""
    bad, n = [], 0
    for attr, url in re.findall(r'\s(href|src|content)="([^"]*)"', page):
        if url.startswith(('data:', 'mailto:', 'tel:', '#')) or (attr == 'content' and not url.startswith(pagehead.HOME)):
            continue
        if url.startswith(pagehead.HOME):
            rel = url[len(pagehead.HOME):]
        elif re.match(r'^[a-z]+:', url) or url.startswith('//'):
            continue          # another site (Google Fonts)
        else:
            rel = url
        path, _, frag = rel.partition('#')
        path = path.split('?')[0]
        f = os.path.join(ROOT, path) if path else os.path.join(ROOT, 'index.html')
        if os.path.isdir(f):
            f = os.path.join(f, 'index.html')
        n += 1
        if not os.path.isfile(f):
            bad.append('%s="%s": no file %s' % (attr, url, os.path.relpath(f, ROOT)))
        elif frag and ('id="%s"' % frag) not in (page if f == os.path.join(ROOT, 'index.html') else open(f, encoding='utf-8').read()):
            bad.append('%s="%s": %s has no id="%s"' % (attr, url, os.path.relpath(f, ROOT), frag))
    if bad:
        fail('links that do not resolve:\n  ' + '\n  '.join(bad))
    return n


# ------------------------------------------------------------------ build
def build():
    DR.validate()
    ents = JB.entries()
    latest = ents[0]
    nxt = JB.next_line(status_wins_tie=False)      # the journal's "What's next": (when, what, link or None, own)
    updated = JB.all_dates(ents)[-1]
    body = hero() + '<div class="wrap">' + glance(nxt) + doors(nxt, latest) + '</div>'
    page = '''<!DOCTYPE html>
<html lang="en" data-l="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="color-scheme" content="light">
<title>%s</title>
<!--head--><!--/head-->
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Atkinson+Hyperlegible:wght@400;700&amp;family=Barlow+Condensed:wght@600;700&amp;display=swap" rel="stylesheet">
<style>
%s/*site*//*/site*/
</style>
</head>
<body>
<!--site--><!--/site-->
<main>
%s
</main>
%s
<script>%s</script>
</body>
</html>
''' % (TITLE[0], CSS, body, footer(updated), JS.replace('__TITLE__', json.dumps({'en': TITLE[0], 'es': TITLE[1]}, ensure_ascii=False)))
    page = sitebar.inject(page, 'home')
    page = pagehead.inject(page, 'home')
    if '\u2014' in page:
        fail('em dash in index.html')
    n = check_links(page)
    out = os.path.join(ROOT, 'index.html')
    open(out, 'w', encoding='utf-8').write(page)
    print('built index.html (home page) %d bytes; %d links and pictures checked; latest entry %s, updated %s' % (
        len(page.encode('utf-8')), n, latest['dates'][-1], updated))


if __name__ == '__main__':
    build()
