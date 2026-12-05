# The bar at the top of every water page, and the page's header landmark (<header class="site">): the brand,
# the language switch, and the five pages as tabs, the current one joined to the page below.
# Each page's own script handles the buttons (they query '.lang button') and stores the choice in
# localStorage 'wsg_lang', so the language follows the reader from page to page.
# Five tabs fit from 320 px up in both languages, in two lines at most. Below 600 px a label of two or more
# words breaks at its most even split ("Agua de / tomar"), and each tab is as wide as its longer half plus an
# even share of what is left, so the short labels ("Plan", "Diario") give room to the long ones. Checked with
# the wide fallback fonts the QA harness uses: Barlow Condensed is narrower still.
import re

URL = 'https://cmiano1.github.io/Dominican-House/water/'
PAGES = [
    ('plan', URL, 'Plan', 'Plan'),
    ('work', URL + 'work.html', 'Work guide', 'Guía de trabajo'),
    ('drink', URL + 'drinking.html', 'Drinking water', 'Agua de tomar'),
    ('casa', URL + 'casa.html', 'At the house', 'En la casa'),
    ('journal', URL + 'journal.html', 'Journal', 'Diario'),
]

CSS = ('.site{background:var(--agua);color:#fff}'
       '.site .in{max-width:720px;margin:0 auto;padding:10px 16px 0;display:grid;grid-template-columns:1fr auto;gap:10px 12px;align-items:center}'
       '.site .brand{display:inline-flex;align-items:center;gap:7px;color:#fff;text-decoration:none;font:700 1.25rem/1 "Barlow Condensed","Arial Narrow",sans-serif;white-space:nowrap}'
       '.site .brand svg{width:14px;height:18px;flex:none;fill:var(--wat)}'
       '.site .lang{display:inline-grid;grid-template-columns:1fr 1fr;margin:0;padding:2px;border:2px solid rgba(255,255,255,.6);border-radius:999px;background:transparent}'
       '.site .lang button{font:700 1.05rem/1 "Barlow Condensed","Arial Narrow",sans-serif;padding:6px 12px 7px;border:0;border-radius:999px;background:transparent;color:#fff;cursor:pointer}'
       '.site .lang button[aria-pressed=true]{background:var(--casa);color:var(--ink)}'
       '.site nav{grid-column:1/-1;display:grid;grid-template-columns:repeat(' + str(len(PAGES)) + ',auto);gap:4px}'
       '@media (min-width:600px){.site .pg br{display:none}}'
       '.site .pg{display:flex;align-items:center;justify-content:center;text-align:center;min-height:44px;padding:7px 4px 8px;border-radius:7px 7px 0 0;background:rgba(255,255,255,.14);color:#fff;text-decoration:none;font:700 1.12rem/1.02 "Barlow Condensed","Arial Narrow",sans-serif;text-wrap:balance}'
       '.site .pg:hover{background:rgba(255,255,255,.24)}'
       '.site .pg[aria-current=page]{background:var(--paper);color:var(--agua);box-shadow:inset 0 4px 0 var(--casa)}'
       '.site a:focus-visible,.site button:focus-visible{outline:3px solid var(--casa);outline-offset:2px}'
       '.site [data-t=es],html[lang^=es] .site [data-t=en]{display:none}'
       'html[lang^=es] .site [data-t=es]{display:inline}'
       '@media (max-width:380px){.site .lang button{padding:6px 9px 7px}.site .pg{padding-left:2px;padding-right:2px}}'
       '@media (max-width:359px){.site .in{padding:8px 12px 0;gap:8px}.site nav{gap:3px}.site .pg{font-size:1rem;padding:7px 2px 8px}.site .brand{font-size:1.05rem}.site .lang button{padding:5px 7px 6px;font-size:.98rem}}')


def t(en, es):
    return '<span data-t="en">%s</span><span data-t="es" lang="es">%s</span>' % (en, es)


def two_lines(label):
    """'Agua de tomar' -> 'Agua de <br>tomar': a break at the most even split of the words (the <br> shows below 600 px)."""
    w = label.split(' ')
    if len(w) < 2:
        return label
    i = min(range(1, len(w)), key=lambda i: (max(len(' '.join(w[:i])), len(' '.join(w[i:]))), i))
    return ' '.join(w[:i]) + ' <br>' + ' '.join(w[i:])


def bar(cur):
    assert cur in [p[0] for p in PAGES], cur
    tabs = ''.join('<a class="pg" href="%s"%s>%s</a>' % (u, ' aria-current="page"' if k == cur else '', t(two_lines(en), two_lines(es)))
                   for k, u, en, es in PAGES)
    return ('<header class="site"><div class="in">'
            '<a class="brand" href="%s"><svg viewBox="0 0 14 19" aria-hidden="true"><path d="M7 0C4.4 4.6 0 8.6 0 12a7 7 0 0 0 14 0C14 8.6 9.6 4.6 7 0Z"/></svg>%s</a>'
            '<div class="lang" role="group" aria-label="Language / Idioma"><button type="button" data-l="en" aria-pressed="true">English</button>'
            '<button type="button" data-l="es" aria-pressed="false" lang="es">Español</button></div>'
            '<nav aria-label="Pages / Páginas">%s</nav></div></header>') % (URL, 'Los Mogotes', tabs)


def inject(html, cur):
    """Fill the <!--site--><!--/site--> and /*site*//*/site*/ markers. Safe to run again on its own output."""
    html, a = re.subn(r'<!--site-->.*?<!--/site-->', lambda m: '<!--site-->' + bar(cur) + '<!--/site-->', html, count=1, flags=re.S)
    html, b = re.subn(r'/\*site\*/.*?/\*/site\*/', lambda m: '/*site*/' + CSS + '/*/site*/', html, count=1, flags=re.S)
    assert a == 1 and b == 1, 'site bar markers missing'
    return html
