# The shared <head> snippet for every water page: a short description, noindex, the theme color, the
# WhatsApp / Open Graph preview (Spanish first), the icons and the web app manifest, the early language
# pick (so Spanish readers never see English first) and the service worker that keeps the site offline.
#
# A page build calls, once its HTML is assembled:
#     import pagehead
#     html = pagehead.inject(html, 'plan')      # or 'work', 'drink', 'casa', 'journal', or 'home'
# The page source holds the marker <!--head--><!--/head--> right after </title>, before the font link,
# so the early script runs before anything else in the page.
# 'home' is the site's front door, the repo-root index.html (home_build.py). It sits outside water/, so it gets
# the same description, preview and early language pick, with its own address, the icons from water/icons/, and
# no web app manifest or service worker: the offline cache covers water/ only.
import hashlib, html as _html, os, re

URL = 'https://cmiano1.github.io/Dominican-House/water/'
HOME = 'https://cmiano1.github.io/Dominican-House/'
WATER = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PREVIEW = 'preview.jpg'   # 1200 x 630, shared by every page
SITE = 'Agua en Los Mogotes'
HOME_SITE = 'Los Mogotes'   # og:site_name of the home page, the name in the bar at the top

# page: (file, English description, Spanish og:title, Spanish og:description)
PAGES = {
    'home': ('',
             'A family farm house near Los Mogotes, Villa Altagracia. Its water comes from a stream in the hills through a long pipe, and the system is being fixed one trip at a time. The journal, the plan and the work guide.',
             'Los Mogotes: la casa de la finca y su agua',
             'Una casa en la finca de la familia, cerca de Villa Altagracia. El agua le llega de un arroyo en la loma por un tubo largo, y el sistema se va arreglando viaje por viaje. El diario con fotos, el plan y la guía de trabajo.'),
    'plan': ('',
             'The plan for the farm house water at Los Mogotes: the intake, the line, the tinaco, the filters and the parts to buy.',
             'Agua para la casa en Los Mogotes',
             'El plan del agua de la casa: la toma, la línea, el tinaco, los filtros y las piezas que faltan por comprar.'),
    'work': ('work.html',
             'Step-by-step jobs for the water system at Los Mogotes, with the valve positions, the routines and the day-by-day log.',
             'Guía de trabajo del agua, Los Mogotes',
             'Los trabajos paso a paso, las posiciones de las llaves, las rutinas y el registro del día a día.'),
    'drink': ('drinking.html',
              'Drinking water at Los Mogotes: how each treatment works, what it stops, what it costs, and the plan for the house.',
              'Agua de tomar en Los Mogotes',
              'Cómo funciona cada tratamiento de agua, qué detiene, cómo falla y cuánto cuesta, y el plan de agua de tomar para la casa.'),
    'casa': ('casa.html',
             'For everyone at the Los Mogotes house: the water rule, the valve positions, the printable cards and when to call Chris.',
             'En la casa: el agua en Los Mogotes',
             'Nada de la pluma va a la boca ni a la bandeja de hielo. Las posiciones de las llaves, las tarjetas para imprimir y cuándo llamar a Chris.'),
    'journal': ('journal.html',
                'The water work at Los Mogotes, day by day: what was needed, what got done, what turned up along the way and what comes next, with the photos and the numbers.',
                'Diario del agua, Los Mogotes',
                'Cómo va el arreglo del agua de la casa, día por día: lo que hacía falta, lo que se hizo, lo que se fue encontrando y lo que viene, con las fotos y los números.'),
}

# Runs before the body is parsed. Same order as the pages' own scripts: ?lang=, then localStorage
# 'wsg_lang', then the browser language. A ?lang=es or ?lang=en link is remembered for the next page.
# Once that choice is saved, ?lang= comes off the address (history.replaceState keeps the path, the other
# parameters and the hash), so the pages' own scripts read the saved choice, and a later switch on the page
# wins on reload, Back and Forward. If the phone cannot save (storage blocked), ?lang= stays: then the
# address is the only memory. A ?lang= that is not 'es' or 'en' is dropped and ignored.
# For Spanish it hides the hero and main (class i18n-wait) until the page's setLang() has translated
# them; setLang() removes the class. As a safety net in case the page script fails, the class also
# goes 1.5 s after the document is parsed (counting from parse end, so a page still streaming in over
# weak signal never shows English halfway), and at the latest after 10 s.
# The service worker registers only on https (the live site) and on http://localhost (testing), so the
# QA harness, which serves on 127.0.0.1, runs without it.
_EARLY_LANG = (
    "(function(){var d=document.documentElement,l=null,p=null,s=null;"
    "try{p=new URLSearchParams(location.search).get('lang')}catch(e){}"
    "if(p==='es'||p==='en'){l=p;try{localStorage.setItem('wsg_lang',p);s=localStorage.getItem('wsg_lang')}catch(e){}}"
    "else{try{l=localStorage.getItem('wsg_lang')}catch(e){}"
    "if(!l)l=(navigator.language||'').toLowerCase().indexOf('es')===0?'es':'en'}"
    "if(p!==null&&(s===p||l!==p))try{var q=location.search.slice(1).split('&').filter(function(x){"
    "var k=x.split('=')[0];try{k=decodeURIComponent(k.replace(/\\+/g,' '))}catch(e){}return k!=='lang'}).join('&');"
    "history.replaceState(history.state,'',location.pathname+(q?'?'+q:'')+location.hash)}catch(e){}"
    "l=l==='es'?'es':'en';d.lang=l==='es'?'es-DO':'en';d.setAttribute('data-l',l);"
    "if(l==='es'){d.classList.add('i18n-wait');var u=function(){d.classList.remove('i18n-wait')},c=setTimeout(u,10000);"
    "document.addEventListener('DOMContentLoaded',function(){clearTimeout(c);setTimeout(u,1500)})}")
_EARLY_SW = (
    "if('serviceWorker' in navigator&&(location.protocol==='https:'||location.hostname==='localhost'))"
    "addEventListener('load',function(){navigator.serviceWorker.register('sw.js').catch(function(){})})")
EARLY_JS = _EARLY_LANG + _EARLY_SW + "})();"
# The home page is outside the service worker's scope (water/): the same language pick, without the worker.
EARLY_JS_HOME = _EARLY_LANG + "})();"
# The hero and main, plus the fixed bottom bar and the page footer, which also carry translated text.
EARLY_CSS = ('html.i18n-wait .hero,html.i18n-wait main,html.i18n-wait .tabs,'
             'html.i18n-wait body>footer{visibility:hidden}')

# Tags this snippet owns. Copies of them elsewhere in <head> are dropped so no page ends up with two.
OWNED = re.compile(
    r'[ \t]*<meta\b[^>]*\bname=["\']?(?:description|robots|theme-color|apple-mobile-web-app-title|twitter:[\w:]+)(?=["\'\s/>])[^>]*>[ \t]*\n?'
    r'|[ \t]*<meta\b[^>]*\bproperty=["\']?og:[^>]*>[ \t]*\n?'
    r'|[ \t]*<link\b[^>]*\brel=["\']?(?:icon|shortcut icon|apple-touch-icon|manifest)(?=["\'\s/>])[^>]*>[ \t]*\n?', re.I)
MARK = re.compile(r'<!--head-->.*?<!--/head-->', re.S)


def _a(s):
    return _html.escape(s, quote=True)


def _version(name):
    """Short content hash for an asset URL, so WhatsApp fetches a new preview when the image changes."""
    p = os.path.join(WATER, name)
    return '?v=' + hashlib.sha256(open(p, 'rb').read()).hexdigest()[:10] if os.path.exists(p) else ''


def snippet(page):
    if page not in PAGES:
        raise ValueError('unknown page %r, expected one of %s' % (page, ', '.join(PAGES)))
    file, desc, og_title, og_desc = PAGES[page]
    home = page == 'home'
    meta = [
        ('name', 'description', desc),
        ('name', 'robots', 'noindex'),
        ('name', 'theme-color', '#0e4f5c'),
        ('name', 'apple-mobile-web-app-title', HOME_SITE if home else 'Agua'),
        ('property', 'og:type', 'website'),
        ('property', 'og:site_name', HOME_SITE if home else SITE),
        ('property', 'og:title', og_title),
        ('property', 'og:description', og_desc),
        ('property', 'og:url', HOME if home else URL + file),
        ('property', 'og:image', URL + PREVIEW + _version(PREVIEW)),
        ('property', 'og:image:type', 'image/jpeg'),
        ('property', 'og:image:width', '1200'),
        ('property', 'og:image:height', '630'),
        ('property', 'og:image:alt', 'Agua en Los Mogotes, Villa Altagracia, República Dominicana'),
        ('property', 'og:locale', 'es_DO'),
        ('property', 'og:locale:alternate', 'en_US'),
        ('name', 'twitter:card', 'summary_large_image'),
    ]
    out = ['<meta %s="%s" content="%s">' % (k, n, _a(v)) for k, n, v in meta]
    ic = 'water/icons/' if home else 'icons/'
    out += [
        '<link rel="icon" href="%sfavicon.svg" type="image/svg+xml">' % ic,
        '<link rel="icon" href="%sicon-32.png" sizes="32x32" type="image/png">' % ic,
        '<link rel="apple-touch-icon" href="%sapple-touch-icon.png">' % ic,
    ]
    if not home:
        out.append('<link rel="manifest" href="manifest.webmanifest">')
    out += [
        '<style>%s</style>' % EARLY_CSS,
        '<script>%s</script>' % (EARLY_JS_HOME if home else EARLY_JS),
    ]
    return '<!--head-->\n' + '\n'.join(out) + '\n<!--/head-->'


def inject(html, page):
    """Fill the <!--head--><!--/head--> marker for page 'plan', 'work', 'drink', 'casa', 'journal' or 'home'.
    Raises ValueError if the marker is missing (or appears twice). Safe to run again on its own output."""
    marks = MARK.findall(html)
    if len(marks) != 1:
        raise ValueError('pagehead: expected one <!--head--><!--/head--> marker, found %d' % len(marks))
    block = snippet(page)
    m = MARK.search(html)
    head_end = html.find('</head>')
    if head_end != -1 and m.start() > head_end:
        raise ValueError('pagehead: the <!--head--> marker must sit inside <head>')
    before, after = html[:m.start()], html[m.end():]
    # drop copies of the owned tags elsewhere in <head>
    cut = after.find('</head>')
    before = OWNED.sub('', before)
    if cut != -1:
        after = OWNED.sub('', after[:cut]) + after[cut:]
    return before + block + after


if __name__ == '__main__':
    import sys
    if len(sys.argv) != 3:
        sys.exit('usage: python3 pagehead.py <page: %s> <html file to fill in place>' % '|'.join(PAGES))
    page, path = sys.argv[1], sys.argv[2]
    src = open(path, encoding='utf-8').read()
    open(path, 'w', encoding='utf-8').write(inject(src, page))
