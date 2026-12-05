# Build ../casa.html ("En la casa", the household's page) from casa_content.py.
#   python3 casa_build.py
# Built like the work guide: both languages are in the HTML as <span class="l-en">/<span class="l-es"> pairs and
# CSS shows the one in html[data-l]. The printable cards are Spanish only and appear only in print: US Letter
# (tamaño carta) with 0.5 in margins. Each printed sheet is one .sheet; the ticked list on the page decides
# which ones print. The pictograms are inline SVG symbols in one sprite at the top of the body.
import os, sys, html, json
H = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, H)
from casa_content import *
import sitebar

INK, AGUA, TUBO, WAT, CASA, TRUPER, ROJO = '#10242b', '#0e4f5c', '#1e6fd9', '#bfe0f5', '#f2b632', '#d9480f', '#b42318'


def T(p):
    """Bilingual inline text: (English, Spanish)."""
    if isinstance(p, str):
        return p
    return '<span class="l-en">%s</span><span class="l-es" lang="es">%s</span>' % p


# ---------------------------------------------------------------- pictograms
def _valve(lever, colour):
    return ('<rect x="1" y="23" width="62" height="13" fill="#fff" stroke="%s" stroke-width="2.5"/>'
            '<rect x="20" y="17" width="24" height="25" rx="5" fill="#fff" stroke="%s" stroke-width="2.5"/>'
            '<path d="%s" stroke="%s" stroke-width="10" stroke-linecap="round"/><path d="%s" stroke="%s" stroke-width="5.5" stroke-linecap="round"/>'
            '<circle cx="32" cy="29.5" r="4" fill="%s"/>') % (INK, INK, lever, INK, lever, colour, INK)


JUG_BODY = 'M28 32q0-10 16-11h12q16 1 16 11v56q0 8-8 8H36q-8 0-8-8z'
SYMBOLS = {
    # a tap seen from the side, with a drop
    's-tap': ('0 0 100 100', '<g transform="matrix(-1 0 0 1 100 0)"><rect x="6" y="30" width="14" height="34" rx="3" fill="%s"/>'
              '<path d="M20 41H58a16 16 0 0 1 16 16v5" fill="none" stroke="%s" stroke-width="13"/>'
              '<path d="M38 35V22" stroke="%s" stroke-width="7"/><path d="M25 19H51" stroke="%s" stroke-width="8" stroke-linecap="round"/>'
              '<path d="M74 70c-5 7-8 11-8 15a8 8 0 0 0 16 0c0-4-3-8-8-15z" fill="%s" stroke="%s" stroke-width="2"/></g>' % (INK, INK, INK, INK, TUBO, INK)),
    # an ice tray seen from above
    's-tray': ('0 0 100 100', '<rect x="8" y="28" width="84" height="44" rx="8" fill="#fff" stroke="%s" stroke-width="5"/><g fill="%s" stroke="%s" stroke-width="2.5">%s</g>' % (
        INK, WAT, INK, ''.join('<rect x="%d" y="%d" width="14" height="13" rx="3"/>' % (x, y) for y in (35, 52) for x in (16, 34, 52, 70)))),
    # the prohibition sign drawn over a picture
    's-no': ('0 0 100 100', '<circle cx="50" cy="50" r="44" fill="none" stroke="%s" stroke-width="9"/><path d="M19 19L81 81" stroke="%s" stroke-width="9"/>' % (ROJO, ROJO)),
    # a 5 gallon botellón
    's-jug': ('0 0 100 100', '<path d="%s" fill="#fff"/><path d="M30 46h40v42q0 6-6 6H36q-6 0-6-6z" fill="%s"/>'
              '<path d="M28 60h44M28 76h44" stroke="%s" stroke-width="2"/><path d="%s" fill="none" stroke="%s" stroke-width="4"/>'
              '<rect x="43" y="11" width="14" height="11" fill="#fff" stroke="%s" stroke-width="3"/><rect x="40" y="4" width="20" height="9" rx="2" fill="%s" stroke="%s" stroke-width="3"/>' % (
                  JUG_BODY, WAT, INK, JUG_BODY, INK, INK, TUBO, INK)),
    # a tick in a circle
    's-yes': ('0 0 40 40', '<circle cx="20" cy="20" r="18" fill="%s" stroke="#fff" stroke-width="3"/>'
              '<path d="M11 21l6 6 12-13" fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>' % AGUA),
    # ball valves seen from above: handle along the pipe is open, across it is closed
    's-vo': ('0 0 64 44', _valve('M32 29.5H58', TUBO)),
    's-vc': ('0 0 64 44', _valve('M32 29.5V6', TRUPER)),
    # the purifier: raw water above, the filter, the clean container with its spout
    's-pur': ('0 0 120 110', '<path d="M28 6H92L86 42H34Z" fill="#e6d7b9" stroke="%s" stroke-width="3" stroke-linejoin="round"/>'
              '<rect x="54" y="42" width="12" height="8" fill="#fff" stroke="%s" stroke-width="2.5"/>'
              '<rect x="47" y="50" width="26" height="22" rx="4" fill="#fff" stroke="%s" stroke-width="3"/><path d="M53 54v14M60 54v14M67 54v14" stroke="%s" stroke-width="1.5"/>'
              '<rect x="24" y="72" width="72" height="34" rx="6" fill="%s" stroke="%s" stroke-width="3"/>'
              '<path d="M96 92h13v6h-5v6h-4v-6h-4z" fill="%s" stroke="%s" stroke-width="2" stroke-linejoin="round"/>' % (INK, INK, INK, INK, WAT, INK, CASA, INK)),
    # a cup going into an open container
    's-dip': ('0 0 100 100', '<rect x="18" y="52" width="64" height="34" rx="5" fill="%s" stroke="%s" stroke-width="3.5"/>'
              '<g transform="rotate(28 50 40)"><rect x="40" y="22" width="20" height="28" rx="3" fill="#fff" stroke="%s" stroke-width="3.5"/>'
              '<path d="M60 28h5a6 6 0 0 1 0 12h-5" fill="none" stroke="%s" stroke-width="3.5"/></g>' % (WAT, INK, INK, INK)),
    # a mobile phone
    's-phone': ('0 0 40 40', '<rect x="10" y="2" width="20" height="36" rx="4" fill="#fff" stroke="%s" stroke-width="3"/><rect x="13.5" y="7" width="13" height="23" fill="%s"/><circle cx="20" cy="34" r="1.8" fill="%s"/>' % (INK, WAT, INK)),
    # a printer
    's-print': ('0 0 40 40', '<rect x="11" y="4" width="18" height="10" fill="#fff" stroke="%s" stroke-width="3"/><rect x="4" y="13" width="32" height="15" rx="3" fill="%s" stroke="%s" stroke-width="3"/>'
                '<rect x="11" y="23" width="18" height="13" fill="#fff" stroke="%s" stroke-width="3"/><path d="M15 29h10M15 33h7" stroke="%s" stroke-width="2"/>' % (INK, INK, INK, INK, INK)),
    # an arrow pointing right
    's-arrow': ('0 0 60 40', '<path d="M4 20H44" stroke="%s" stroke-width="7" stroke-linecap="round"/><path d="M38 8l16 12-16 12z" fill="%s"/>' % (INK, INK)),
}
SPRITE = ('<svg class="sprite" xmlns="http://www.w3.org/2000/svg" aria-hidden="true" focusable="false"><defs>%s</defs></svg>' %
          ''.join('<symbol id="%s" viewBox="%s">%s</symbol>' % (k, vb, body) for k, (vb, body) in SYMBOLS.items()))


def svg(inner, vb='0 0 100 100', cls=''):
    return '<svg%s viewBox="%s" aria-hidden="true" focusable="false">%s</svg>' % (' class="%s"' % cls if cls else '', vb, inner)


def use(i, x=0, y=0, w=None, h=None):
    size = ' width="%s" height="%s"' % (w, h) if w else ''
    return '<use href="#%s" x="%s" y="%s"%s/>' % (i, x, y, size)


NO_TAP = svg('<circle cx="50" cy="50" r="44" fill="#fff"/>' + use('s-tap', 16, 14, 68, 68) + use('s-no'))
NO_ICE = svg('<circle cx="50" cy="50" r="44" fill="#fff"/>' + use('s-tray', 12, 12, 76, 76) + use('s-no'))
NO_DIP = svg('<circle cx="50" cy="50" r="44" fill="#fff"/>' + use('s-dip', 12, 10, 76, 76) + use('s-no'))
JUG_OK = svg(use('s-jug') + use('s-yes', 58, 58, 40, 40))
TRAY_OK = svg(use('s-tray') + use('s-yes', 60, 58, 40, 40))
VICON = {'o': svg(use('s-vo'), '0 0 64 44'), 'c': svg(use('s-vc'), '0 0 64 44'), 'k': ''}
PHONE = svg(use('s-phone'), '0 0 40 40')
PRINTER = svg(use('s-print'), '0 0 40 40')
ARROW = svg(use('s-arrow'), '0 0 60 40', 'arr')
PURIFIER = svg(use('s-pur'), '0 0 120 110')


def station_svg():
    """The filter station as it stands, water from right to left. Slots centred at x = 350 (pre-filter),
    250 (housing 1), 150 (housing 2) and 50 (housing 3)."""
    o = ['<path d="M392 27H26" stroke="%s" stroke-width="8" fill="none"/><path d="M6 27l19-11v22z" fill="%s"/>' % (TUBO, TUBO)]
    for x, kind in ((250, 20), (150, 5), (50, 0)):
        o.append('<rect x="%d" y="16" width="60" height="22" rx="4" fill="#fff" stroke="%s" stroke-width="3"/>' % (x - 30, INK))
        o.append('<rect x="%d" y="38" width="48" height="98" rx="10" fill="#e9f3f8" stroke="%s" stroke-width="3"/>' % (x - 24, INK))
        if kind:
            o.append('<rect x="%d" y="46" width="28" height="82" rx="4" fill="#fff" stroke="%s" stroke-width="2"/>' % (x - 14, INK))
            o.append('<path d="%s" stroke="#9aa7ad" stroke-width="1.3"/>' % ''.join('M%d %dh24' % (x - 12, y) for y in range(53, 124, 9 if kind == 20 else 5)))
        else:
            o.append('<rect x="%d" y="46" width="28" height="82" rx="4" fill="#2b3438" stroke="%s" stroke-width="2"/>' % (x - 14, INK))
    o.append('<rect x="322" y="15" width="56" height="24" rx="4" fill="%s" stroke="%s" stroke-width="3"/>' % (CASA, INK))
    o.append('<rect x="332" y="39" width="36" height="80" rx="8" fill="#e9f3f8" stroke="%s" stroke-width="3"/>' % INK)
    o.append('<rect x="341" y="45" width="18" height="62" rx="2" fill="%s" stroke="%s" stroke-width="1.5"/><path d="M345 46v60M349 46v60M353 46v60M357 46v60M342 56h16M342 66h16M342 76h16M342 86h16M342 96h16" stroke="#8a6d1d" stroke-width="1"/>' % (CASA, INK))
    o.append('<rect x="345" y="119" width="10" height="9" fill="%s"/><path d="M355 124h11" stroke="%s" stroke-width="4" stroke-linecap="round"/>' % (INK, INK))
    return svg(''.join(o), '0 0 400 140')


def station(es_only=False):
    tx = (lambda p: p[1]) if es_only else T
    slots = ''.join('<li>%s<b>%s</b><span>%s</span></li>' % ('<span class="pin">%s</span>' % n if n else '<span class="pin pre"></span>', tx(a), tx(b)) for n, a, b in F_SLOTS)
    return ('<figure class="station"><div class="ends" aria-hidden="true"><span>&larr; %s</span><span>%s &larr;</span></div>%s<ol class="slots">%s</ol></figure>' %
            (tx(F_OUT), tx(F_IN), station_svg(), slots))


# ---------------------------------------------------------------- screen sections
def sec(sid, title, body):
    return '<section id="%s"><h2>%s</h2>%s</section>' % (sid, T(title), body)


def rule_section():
    b = ['<div class="rule"><div class="pics">%s%s</div>' % (NO_TAP, NO_ICE)]
    b.append('<p class="big">%s</p>' % T(RULE))
    b.append('<div class="until">%s<p>%s</p></div>' % (JUG_OK, T(UNTIL)))
    b.append('<p class="ok">%s</p></div>' % T(TAP_OK))
    b.append('<p>%s</p><div class="lbls">' % T(LABELS_SAY))
    for halves, en in ((TAP_LABEL_LINES, TAP_LABEL_EN), (FREEZER_LABEL_LINES, FREEZER_LABEL_EN)):
        b.append('<p class="lbl" lang="es">%s<span class="gl l-en" lang="en">%s</span></p>' % (' '.join('<span class="ln">%s</span>' % h for h in halves), en))
    b.append('</div>')
    return sec('regla', H_RULE, ''.join(b))


def valves_section():
    b = ['<p class="intro">%s</p><p>%s</p>' % (T(VALVES_INTRO), T(VALVES_WHERE))]
    b.append('<ul class="vkeys">%s</ul>' % ''.join('<li><span class="pin">%s</span><span>%s<small class="where">%s</small></span></li>' % (k, T(does), T(where)) for k, does, where in VKEYS))
    rows = []
    for sit, mode, st in POS:
        cells = ''.join('<li class="v %s"><b>V%d</b>%s<span>%s</span></li>' % (c, i + 1, VICON[c], T(VSTATE[c])) for i, c in enumerate(st))
        rows.append('<li><h3>%s <span class="mode">%s</span></h3><ul class="vv">%s</ul></li>' % (T(sit), T(mode), cells))
    b.append('<ol class="pos">%s</ol>' % ''.join(rows))
    b.append('<p class="legend"><span>%s%s</span><span>%s%s</span></p>' % (VICON['o'], T(HANDLE_OPEN), VICON['c'], T(HANDLE_SHUT)))
    b.append('<p class="never">%s<span>%s</span></p>' % (svg(use('s-no')), T(NEVER)))
    b.append('<p class="closefirst">%s</p>' % T(CLOSE_FIRST))
    return sec('llaves', H_VALVES, ''.join(b))


def filters_section():
    b = ['<p>%s</p>' % T(F_FLOW), station()]
    b.append('<ul class="do">%s</ul>' % ''.join('<li><b>%s</b> %s</li>' % (T(a), T(t)) for a, t in F_WHEN))
    b.append('<p>%s</p><p class="cap">%s</p>' % (T(F_FROM), T(F_PRICES)))
    return sec('filtros', H_FILTERS, ''.join(b))


def purifier_section():
    b = ['<div class="pur">%s<ul class="do">%s</ul></div>' % (PURIFIER, ''.join('<li><b>%s</b> %s</li>' % (T(a), T(t)) for a, t in PUR))]
    b.append('<p class="never">%s<span>%s</span></p>' % (NO_DIP, T(PUR_NEVER)))
    return sec('purificador', H_PURIFIER, ''.join(b))


def roles_section():
    b = '<ul class="who">%s</ul><p>%s</p>' % (''.join('<li><b>%s</b> %s</li>' % (T(a), T(t)) for a, t in ROLES), T(ROLES_LINK))
    return sec('quien', H_ROLES, b)


def call_section():
    return sec('llamar', H_CALL, '<ol class="call">%s</ol>' % ''.join('<li>%s</li>' % T(c) for c in CALL))


def print_section():
    b = ['<p>%s</p>' % T(PRINT_P)]
    b.append('<fieldset class="plist"><legend>%s</legend>%s</fieldset>' % (T(PRINT_WHAT), ''.join(
        '<label><input type="checkbox" data-p="%s"%s><span><b>%s</b> %s</span></label>' % (k, ' checked' if on else '', T(name), T(det)) for k, name, det, on in PRINTS)))
    b.append('<p><button type="button" class="go" id="print">%s<span>%s</span></button></p>' % (PRINTER, T(PRINT_BTN)))
    b.append('<p class="cap" id="pnone" hidden>%s</p><p class="cap">%s</p>' % (T(PRINT_NONE), T(PRINT_TIP)))
    return sec('imprimir', H_PRINT, ''.join(b))


def tabs():
    """The fixed bottom bar, as on the other pages: this page's sections, then the EN ES button. Hidden in print."""
    links = ''.join('<a class="tab" href="#%s">%s</a>' % (sid, T(label)) for sid, label in TABS)
    return ('<nav class="tabs" aria-label="%s" data-al-en="%s" data-al-es="%s">%s'
            '<button type="button" class="tab lg" aria-label="EN ES: English / Español"><span data-l="en">EN</span> <span data-l="es">ES</span></button></nav>') % (
        html.escape(TABS_NAV[0], True), html.escape(TABS_NAV[0], True), html.escape(TABS_NAV[1], True), links)


# ---------------------------------------------------------------- printed sheets (Spanish only)
def p_tap():
    one = '<div class="tapl"><div class="lp">%s%s</div><p class="lt"><span>NO PARA TOMAR</span> <span>NI PARA HIELO</span></p></div>' % (NO_TAP, NO_ICE)
    return '<div class="sheet g g-tap" data-p="tap">%s</div>' % (one * 8)


def p_ice():
    one = '<div class="fz"><div class="fp">%s%s%s</div><p class="ft"><span>HIELO SOLO</span> <span>CON AGUA</span> <span>DE BOTELLÓN</span></p></div>' % (svg(use('s-jug')), ARROW, TRAY_OK)
    return '<div class="sheet g g-ice" data-p="ice">%s</div>' % (one * 2)


def p_tags():
    one = ''.join('<div class="tag"><span class="vn">%s</span><p>%s</p></div>' % (k, P_TAG_LINES[k]) for k, does, where in VKEYS)
    return '<div class="sheet g g-tag" data-p="tag">%s</div>' % (one * 3)


def p_vcard():
    c = P_VCARD
    rows = ''.join('<tr><th scope="row">%s<span>%s</span></th>%s</tr>' % (sit[1], mode[1], ''.join(
        '<td class="%s"><span class="vs">%s%s</span></td>' % (s, VICON[s], VSTATE[s][1]) for s in st)) for sit, mode, st in POS)
    return ('<div class="half card" data-p="vcard"><p class="ct">%s</p><p class="sub">%s</p>'
            '<table class="vt"><colgroup><col class="c0"><col><col><col></colgroup><thead><tr><th scope="col">%s</th><th scope="col">V1</th><th scope="col">V2</th><th scope="col">V3</th></tr></thead>'
            '<tbody>%s</tbody></table>'
            '<div class="vb"><p class="leg"><span>%s%s</span><span>%s%s</span></p>'
            '<p class="nev">%s<span><b>%s</b> %s</span></p></div></div>') % (
        c['title'], c['sub'], c['when'], rows, VICON['o'], c['handle_open'], VICON['c'], c['handle_shut'], svg(use('s-no')), c['never'], c['close_first'])


def p_fcard():
    c = P_FCARD
    note = lambda t: '<p class="sm"><b>%s:</b> %s</p>' % tuple(t.split(': ', 1))
    return ('<div class="half card" data-p="fcard"><div class="fh"><p class="ct">%s</p><p class="sub">%s</p></div>'
            '<div class="fb"><div>%s%s%s</div><div><p class="wh"><b>%s</b></p><ol class="st">%s</ol></div></div></div>') % (
        c['title'], c['flow'], station(es_only=True), note(c['carbon']), note(c['rain']), c['when'], ''.join('<li>%s</li>' % s for s in c['steps']))


def p_pcard():
    c = P_PCARD
    return ('<div class="half card" data-p="pcard"><p class="ct">%s</p><div class="pc">%s<ul class="pl">%s</ul></div>'
            '<p class="nev">%s<span>%s</span></p><p class="sm">%s</p></div>') % (
        c['title'], PURIFIER, ''.join('<li><b>%s</b> %s</li>' % (a, b) for a, b in c['lines']), NO_DIP, c['never'], c['slow'])


def p_ccard():
    c = P_CCARD
    return ('<div class="half card" data-p="ccard"><p class="ct">%s</p><ol class="cl">%s</ol><p class="ph">%s<b>%s</b><span class="blank"></span></p></div>') % (
        c['title'], ''.join('<li>%s</li>' % s for s in c['items']), PHONE, c['phone'])


def p_log():
    # columns: date | kitchen tap flow, direct and tinaco | line supply | gauge, taps closed and two open | pool photo |
    # cartridges | notes | sent (k0 to k9 in the CSS)
    L = P_LOG
    head = ('<thead><tr><th scope="col" rowspan="2">Fecha</th><th scope="colgroup" colspan="2">%s<small>%s</small></th>'
            '<th scope="col" rowspan="2">%s<small>%s</small></th><th scope="colgroup" colspan="2">%s<small>%s</small></th>'
            '<th scope="col" rowspan="2">%s</th><th scope="col" rowspan="2">%s</th><th scope="col" rowspan="2">%s</th><th scope="col" rowspan="2">%s</th></tr>'
            '<tr><th scope="col">%s</th><th scope="col">%s</th><th scope="col">%s</th><th scope="col">%s</th></tr></thead>') % (
        L['flow'], L['flow_unit'], L['line'], L['line_unit'], L['gauge'], L['gauge_unit'], L['pool'], L['carts'], L['notes'], L['sent'],
        L['direct'], L['tank'], L['closed'], L['two'])
    body = '<tbody>%s</tbody>' % (('<tr>' + '<td></td>' * 10 + '</tr>') * L['rows'])
    cols = '<colgroup>%s</colgroup>' % ''.join('<col class="k%d">' % i for i in range(10))
    return ('<div class="sheet log" data-p="log"><div class="lh"><p class="ct">%s</p><p class="yr">%s<span class="blank"></span></p></div><p class="how">%s</p>'
            '<table class="wl">%s%s%s</table>%s</div>') % (
        L['title'], L['year'], L['how'], cols, head, body, ''.join('<p class="foot">%s</p>' % f for f in L['foot']))


def printed():
    return ('<div class="prt" lang="es">%s%s%s<div class="sheet two">%s%s</div><div class="sheet two">%s%s</div>%s</div>' %
            (p_tap(), p_ice(), p_tags(), p_vcard(), p_fcard(), p_pcard(), p_ccard(), p_log()))


# ---------------------------------------------------------------- style
COND = '"Barlow Condensed","Arial Narrow",sans-serif'
# for paper, local condensed faces in case the web font is not there when printing
PCOND = '"Barlow Condensed","Arial Narrow","Liberation Sans Narrow","Avenir Next Condensed","Roboto Condensed","sans-serif-condensed",sans-serif'
BODY = '"Atkinson Hyperlegible",system-ui,sans-serif'
CSS = r''':root{--cal:#f4f7f3;--paper:#fff;--ink:#10242b;--agua:#0e4f5c;--tubo:#1e6fd9;--wat:#bfe0f5;--casa:#f2b632;--truper:#d9480f;--rojo:#b42318;--rule:#c9d3d1;--mut:#44565d;--abierta:#e3effc;--cerrada:#fdebe1;--link:#1b65c9;color-scheme:light}
/* the work guide's look: heavy ink lines, one yellow, orange for closed and red for "no"; a column for one hand on a phone */
*{box-sizing:border-box}
body{margin:0;background:var(--cal);color:var(--ink);font:17px/1.55 BODY;padding-bottom:96px}
html[data-l=en] .l-es,html[data-l=es] .l-en{display:none!important}
.wrap{max-width:720px;margin:0 auto;padding:0 16px}
h1,h2,h3,.pin,.go,.v b,.lbl,.ends,.call li::before{font-family:COND}
h1{font-size:2.3rem;line-height:.98;margin:0;color:var(--agua);font-weight:700;text-wrap:balance}
h2{font-size:2.1rem;line-height:1;margin:34px 0 10px;color:var(--agua);font-weight:700;text-wrap:balance;scroll-margin-top:10px}
h3{font-size:1.4rem;line-height:1.1;margin:0;font-weight:700}
p{margin:8px 0}a{color:var(--link)}
svg{display:block}
.sprite{position:absolute;width:0;height:0;overflow:hidden}
:focus-visible{outline:3px solid var(--tubo);outline-offset:2px}
.hero{background:var(--paper);border-bottom:3px solid var(--agua);padding:16px 0 14px}
.lede{color:var(--mut);margin:8px 0 0}
.cap{font-size:.95rem;color:var(--mut)}
.pin{display:inline-grid;place-items:center;flex:none;min-width:44px;height:44px;padding:0 7px;border-radius:999px;background:var(--casa);border:2px solid var(--ink);font-weight:700;font-size:1.45rem;line-height:1;color:var(--ink)}
/* the rule */
.rule{background:var(--paper);border:3px solid var(--rojo);border-radius:8px;padding:14px 16px 10px;margin:12px 0}
.pics{display:flex;justify-content:center;gap:16px;margin:0 0 6px}.pics svg{width:88px;height:88px}
.rule .big{font-weight:700;font-size:1.6rem;line-height:1.22;margin:6px 0 12px;text-wrap:balance}
.until{display:grid;grid-template-columns:56px 1fr;gap:12px;align-items:center;border-top:2px solid var(--rule);padding-top:12px}
.until svg{width:56px;height:56px}.until p{margin:0;font-size:1.12rem;font-weight:700;color:var(--agua)}
.rule .ok{color:var(--mut);margin:10px 0 2px}
.lbls{display:grid;gap:8px;margin:8px 0 0}
.lbl{margin:0;background:#fff;border:3px solid var(--ink);border-radius:6px;padding:8px 10px 9px;text-align:center;font-size:1.45rem;font-weight:700;line-height:1.1;letter-spacing:.01em}
.lbl .ln{display:inline-block}.lbl .gl{display:block;font:400 1rem/1.3 BODY;letter-spacing:0;color:var(--mut);margin-top:3px}
/* the valves */
.intro{font-size:1.12rem;font-weight:700}
.vkeys{list-style:none;padding:0;margin:10px 0 14px;background:var(--paper);border:2px solid var(--ink);border-radius:6px}
.vkeys li{display:grid;grid-template-columns:auto 1fr;gap:12px;align-items:center;margin:0;padding:8px 12px;border-top:1px solid var(--rule)}.vkeys li:first-child{border-top:0}.vkeys .where{display:block;font-size:.95rem;line-height:1.35;color:var(--mut);margin-top:2px}
.pos{list-style:none;padding:0;margin:12px 0}
.pos>li{background:var(--paper);border:2px solid var(--ink);border-radius:6px;margin:0 0 10px;padding:10px 12px 12px}
.pos h3{margin:0 0 8px}.pos .mode{font:700 1.02rem/1.2 BODY;color:var(--agua);white-space:nowrap}
.vv{list-style:none;padding:0;margin:0;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:6px}
.v{margin:0;display:grid;justify-items:center;align-content:start;gap:2px;padding:6px 2px 8px;border:2px solid var(--ink);border-radius:6px;text-align:center;font-weight:700;line-height:1.15;min-width:0}
.v b{font-size:1.4rem;line-height:1}.v svg{width:54px;height:37px}
.v.o{background:var(--abierta);border-color:var(--tubo)}.v.c{background:var(--cerrada);border-color:var(--truper)}
.v.k{background:#fff;border-style:dashed;border-color:var(--mut);font-weight:400;padding-bottom:10px}.v.k b{margin-bottom:6px}
.legend{display:flex;flex-wrap:wrap;gap:6px 18px;margin:4px 0 12px}
.legend span{display:inline-flex;align-items:center;gap:8px}.legend svg{width:46px;height:32px;flex:none}
.never{display:flex;gap:12px;align-items:center;margin:12px 0 8px;padding:10px 12px;background:var(--paper);border:3px solid var(--rojo);border-radius:6px;font-weight:700;font-size:1.15rem;line-height:1.3;color:var(--rojo)}
.never svg{width:46px;height:46px;flex:none}
.closefirst{font-weight:700}
/* the filter station */
.station{background:var(--paper);border:2px solid var(--ink);border-radius:6px;padding:10px 10px 12px;margin:12px 0}
.station svg,.station .ends,.slots{max-width:520px;margin-left:auto;margin-right:auto}
.ends{display:flex;justify-content:space-between;font-weight:700;font-size:1.05rem;color:var(--agua);margin-bottom:2px}
.station svg{width:100%;height:auto}
.slots{list-style:none;padding:0;margin-top:6px;display:flex;flex-direction:row-reverse}
.slots li{flex:1 1 0;min-width:0;margin:0;padding:0 2px;display:grid;justify-items:center;align-content:start;text-align:center;line-height:1.15;font:400 .95rem/1.15 PCOND;overflow-wrap:anywhere;hyphens:auto}
.slots .pin{min-width:30px;height:30px;font-size:1.1rem;padding:0 4px;margin-bottom:3px}.slots .pin.pre{visibility:hidden}
.slots b{font:700 1.15rem/1.05 PCOND;min-height:2.1em}
.do{list-style:none;padding:0;margin:10px 0}.do li{margin:0;padding:8px 0;border-top:1px solid var(--rule)}.do li:first-child{border-top:0}
.pur{display:grid;grid-template-columns:84px 1fr;gap:12px;align-items:center;background:var(--paper);border:2px solid var(--ink);border-radius:6px;padding:10px 12px;margin:12px 0}
.pur svg{width:84px;height:77px}.pur .do{margin:0}
/* who and call */
.who{padding-left:22px}.who li{margin:8px 0}.who b{color:var(--agua)}
.call{list-style:none;padding:0;margin:10px 0;counter-reset:c;background:var(--paper);border:2px solid var(--ink);border-radius:6px}
.call li{counter-increment:c;display:grid;grid-template-columns:34px 1fr;gap:10px;align-items:start;margin:0;padding:9px 12px;border-top:1px solid var(--rule)}.call li:first-child{border-top:0}
.call li::before{content:counter(c);display:grid;place-items:center;width:32px;height:32px;border-radius:50%;background:var(--casa);border:2px solid var(--ink);font-weight:700;font-size:1.2rem;line-height:1}
/* print list */
.plist{border:2px solid var(--ink);border-radius:6px;background:var(--paper);padding:4px 12px 6px;margin:12px 0}
.plist legend{font:700 1.2rem COND;padding:0 6px}
.plist label{display:grid;grid-template-columns:34px 1fr;gap:10px;align-items:start;padding:8px 0;border-top:1px solid var(--rule);cursor:pointer}.plist label:first-of-type{border-top:0}
.plist b{display:block}
input[type=checkbox]{appearance:none;flex:none;width:30px;height:30px;border:2.5px solid var(--ink);border-radius:5px;background:#fff;margin:0;cursor:pointer;display:grid;place-items:center}
input[type=checkbox]:checked{background:var(--agua)}
input[type=checkbox]:checked::after{content:"";width:8px;height:16px;border:solid #fff;border-width:0 4px 4px 0;transform:rotate(45deg) translate(-1px,-2px)}
.go{display:inline-flex;align-items:center;gap:10px;padding:10px 18px 11px;background:var(--casa);color:var(--ink);border:2px solid var(--ink);border-radius:6px;font-weight:700;font-size:1.4rem;line-height:1.1;cursor:pointer}
.go svg{width:30px;height:30px;flex:none}.go:disabled{opacity:.5;cursor:not-allowed}
@media (max-width:359px){.pos>li{padding:9px 8px 10px}.vv{gap:4px}.v svg{width:46px;height:32px}.pics svg{width:80px;height:80px}}
section{scroll-margin-top:10px}
/* the bottom bar, as on the other pages: this page's sections, then the EN ES button. Labels stay 14 px or more and wrap
   to two lines rather than overflow; each tab takes the width its label needs, and long labels share what is left. */
.tabs{position:fixed;left:0;right:0;bottom:0;z-index:9;background:var(--agua);display:grid;grid-template-columns:repeat(6,minmax(0,auto)) 46px}
.tab{color:#fff;text-decoration:none;text-align:center;font:600 1rem/1.1 PCOND;padding:8px 2px 9px;min-height:50px;border-left:1px solid rgba(255,255,255,.25);display:grid;place-items:center;overflow-wrap:anywhere;hyphens:manual}
.tab:first-child{border-left:0}
.tab.lg{border:0;border-left:1px solid rgba(255,255,255,.25);background:var(--ink);cursor:pointer;padding:6px 0 8px;font-size:.95rem;gap:2px;align-content:center}
.tab.lg span{padding:2px 7px;border-radius:3px;color:rgba(255,255,255,.65)}
html[data-l=en] .tab.lg span[data-l=en],html[data-l=es] .tab.lg span[data-l=es]{background:var(--casa);color:var(--ink)}
@media (max-width:380px){.tab{font-size:.875rem}}

/* ---------------- paper: US Letter, 0.5 in margins, Spanish only */
@page{size:letter;margin:.5in}
.prt{display:none}
@media print{
html,body{background:#fff!important;margin:0;padding:0}
.site,.hero,main,.tabs{display:none!important}
.prt{display:block;color:#10242b;font:15pt/1.28 BODY;-webkit-print-color-adjust:exact;print-color-adjust:exact}
.prt p{margin:0}.prt svg{display:block}
.prt .off,.prt .gone{display:none!important}
.sheet{width:7.5in;height:9.98in;overflow:hidden;break-before:page;break-inside:avoid}
.sheet.first{break-before:auto}
.g,.two{display:grid;border-top:1.5px dashed #5d6b70;border-left:1.5px dashed #5d6b70}
.g>*,.two>*{border-right:1.5px dashed #5d6b70;border-bottom:1.5px dashed #5d6b70;min-width:0;min-height:0;overflow:hidden}
/* tap labels, 8 per page */
.g-tap{grid-template-columns:1fr 1fr;grid-template-rows:repeat(4,1fr)}
.tapl{display:grid;grid-template-columns:auto 1fr;align-items:center;gap:.12in;padding:.12in .16in}
.tapl .lp{display:grid;gap:.08in}.tapl .lp svg{width:.92in;height:.92in}
.tapl .lt{font:700 34pt/1.03 PCOND;text-align:center}.tapl .lt span{display:block}
/* freezer label, 2 per page */
.g-ice{grid-template-rows:1fr 1fr}
.fz{display:flex;flex-direction:column;align-items:center;justify-content:center;gap:.16in;padding:.25in}
.fz .fp{display:flex;align-items:center;gap:.18in}.fz .fp svg{width:1.5in;height:1.5in}.fz .fp .arr{width:.8in;height:.55in}
.fz .ft{font:700 50pt/1 PCOND;text-align:center}.fz .ft span{display:block}
/* valve tags, three sets */
.g-tag{grid-template-columns:repeat(3,1fr);grid-template-rows:repeat(3,1fr)}
.tag{display:flex;flex-direction:column;align-items:center;justify-content:flex-start;gap:.16in;padding:.34in .16in .16in;text-align:center}
.tag .vn{display:grid;place-items:center;width:1.32in;height:1.32in;border-radius:50%;background:#f2b632;border:4px solid #10242b;font:700 56pt/1 PCOND}
.tag p{font:700 19pt/1.2 BODY}
/* half-page cards */
.two{grid-template-rows:1fr 1fr}
.card{padding:.19in .26in .15in;display:flex;flex-direction:column;gap:.055in}
.ct{font:700 26pt/1 PCOND;color:#0e4f5c}
.sub,.sm,.wh{font-size:14pt;line-height:1.2}.sm b{color:#0e4f5c}
.vt{width:100%;border-collapse:collapse;font-size:14pt;line-height:1.06}
.vt .c0{width:2.3in}
.vt th,.vt td{border:1.5px solid #10242b;padding:.025in .07in}
.vt thead th{background:#0e4f5c;color:#fff;font:700 17pt/1.05 PCOND;text-align:center}.vt thead th:first-child{text-align:left}
.vt tbody th{text-align:left;font-weight:700}.vt tbody th span{display:block;font-weight:400;font-size:14pt;color:#0e4f5c}
.vt td{text-align:center;font-weight:700}.vt .vs{display:inline-flex;align-items:center;gap:.06in}.vt td svg{width:.5in;height:.34in;flex:none}
.vt td.o{background:#e3effc}.vt td.c{background:#fdebe1}.vt td.k{font-weight:400;color:#44565d}
.vb{display:grid;grid-template-columns:3.05in 1fr;gap:.16in;align-items:center;margin-top:auto}
.leg{display:grid;gap:.05in;font-size:14pt;line-height:1.15}.leg span{display:grid;grid-template-columns:.46in 1fr;align-items:center;gap:.07in}.leg svg{width:.46in;height:.32in}
.nev{display:flex;align-items:center;gap:.1in;border:2.5px solid #b42318;border-radius:5px;padding:.04in .1in;font-size:14pt;line-height:1.18}.nev svg{width:.46in;height:.46in;flex:none}.nev b{color:#b42318}
.fh{display:flex;align-items:baseline;justify-content:space-between;gap:.2in}
.fb{display:grid;grid-template-columns:3.2in 1fr;gap:.2in;align-items:start}.fb>div{display:flex;flex-direction:column;gap:.07in;min-width:0}
.card .station{margin:0 0 .04in;padding:0;border:0;max-width:none;width:100%}
.card .station svg,.card .station .ends,.card .slots{max-width:none}
.card .ends{display:flex;justify-content:space-between;font:700 14pt/1.1 PCOND;color:#0e4f5c}
.card .slots{list-style:none;padding:0;margin:.03in 0 0;display:flex;flex-direction:row-reverse}
.card .slots li{flex:1 1 0;min-width:0;display:grid;justify-items:center;align-content:start;text-align:center;font:400 14pt/1.05 PCOND;padding:0 1px;overflow-wrap:anywhere;hyphens:auto}
.card .slots b{font:700 15pt/1.02 PCOND;min-height:2.04em}.card .slots .pin{min-width:.3in;height:.3in;font-size:15pt;margin-bottom:.02in;border-width:1.5px}
.st{margin:0;padding-left:.3in;font-size:14pt;line-height:1.18}.st li{margin:0 0 .03in}
.pc{display:grid;grid-template-columns:1.9in 1fr;gap:.24in;align-items:center;margin:.04in 0}.pc svg{width:1.9in;height:1.74in}
.pl{list-style:none;margin:0;padding:0;font-size:19pt;line-height:1.22}.pl li{margin:0 0 .1in}.pl b{color:#0e4f5c}
.half[data-p=pcard] .ct{font-size:32pt}.half[data-p=pcard] .nev{font-size:17pt;padding:.07in .12in}.half[data-p=pcard] .nev svg{width:.62in;height:.62in}.half[data-p=pcard] .sm{font-size:17pt;font-weight:700}
.cl{margin:.02in 0 0;padding-left:.42in;font-size:18pt;line-height:1.22}.cl li{margin:0 0 .06in;padding-left:.04in}
.half[data-p=ccard] .ct{font-size:32pt}
.ph{display:flex;align-items:flex-end;gap:.1in;margin-top:auto;font-size:18pt}.ph svg{width:.46in;height:.46in;flex:none}
.blank{flex:1;border-bottom:1.5px solid #10242b;min-width:2in;height:.3in}
/* wall log, full page */
/* plain blocks, not a flex column: as a flex item the table came out shorter than its rows (its tall header cell spans two
   rows), and the first footnote overlapped the last row */
.sheet.log>*+*{margin-top:.07in}
.lh{display:flex;align-items:flex-end;justify-content:space-between;gap:.3in}.lh .ct{font-size:30pt}
.yr{display:flex;align-items:flex-end;gap:.08in;font-size:16pt;font-weight:700;width:2.6in}
.how{font-size:14pt;line-height:1.22}
.wl{width:100%;border-collapse:collapse;table-layout:fixed;font-size:14pt}
/* widths keep every header word whole at 14pt, also in the narrow fallback face: "segundos," .74in, "cambiados" .83in,
   "WhatsApp" .79in, plus the padding. The line supply column is narrow: it is used once after phase 1 and when the stream changes */
.wl .k0{width:.56in}.wl .k1,.wl .k2{width:.76in}.wl .k3{width:.82in}.wl .k4,.wl .k5{width:.75in}.wl .k6{width:.62in}.wl .k7{width:.91in}.wl .k8{width:.7in}.wl .k9{width:.87in}
.wl th,.wl td{border:1.5px solid #10242b;padding:.03in;vertical-align:middle}
.wl th{font:700 14pt/1.06 PCOND;text-align:center;background:#e9f3f8;overflow-wrap:anywhere;hyphens:auto}
.wl th small{display:block;font-weight:400;font-size:14pt;color:#0e4f5c}
.wl tbody td{height:.45in}
.wl tbody tr:nth-child(even) td{background:#f4f7f3}
.foot{font-size:14pt;line-height:1.22}
}
'''.replace('PCOND', PCOND).replace('COND', COND).replace('BODY', BODY)

# ---------------------------------------------------------------- script
# Language: the shared head script (pagehead.py) picks it before the page draws, in the site's order (?lang=, then
# localStorage 'wsg_lang', then the browser), saves a ?lang= choice and takes ?lang= off the address so a later
# choice wins, and sets <html data-l>, so neither language flashes. This script starts from that.
JS = r'''(function(){
const TITLE=__TITLE__,root=document.documentElement,$$=s=>[...document.querySelectorAll(s)],ok=l=>l==='es'||l==='en';
function stored(){try{const s=localStorage.getItem('wsg_lang');return ok(s)?s:null}catch(e){return null}}
/* the address keeps a ?lang= only on a phone that cannot save the choice: there it follows a switch, so a reload keeps it */
function follow(l){try{if(/[?&]lang=/.test(location.search))history.replaceState(history.state,'',location.pathname+location.search.replace(/([?&])lang=[^&#]*/,'$1lang='+l)+location.hash)}catch(e){}}
let lang=root.dataset.l==='en'?'en':'es';
function setLang(l,save){lang=l==='es'?'es':'en';root.dataset.l=lang;root.lang=lang==='es'?'es-DO':'en';document.title=TITLE[lang];
 if(save){try{localStorage.setItem('wsg_lang',lang)}catch(e){}follow(lang)}
 $$('.lang button').forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.l===lang)));
 $$('[data-al-en]').forEach(e=>e.setAttribute('aria-label',e.getAttribute('data-al-'+lang)));
 root.classList.remove('i18n-wait')}
window.setLang=setLang;
$$('.lang button').forEach(b=>b.addEventListener('click',()=>setLang(b.dataset.l,true)));
/* the bottom bar's EN ES button switches to the other language, as on the other pages */
document.querySelector('.tab.lg').addEventListener('click',()=>setLang(lang==='es'?'en':'es',true));
/* back button and other open tabs follow the latest choice */
addEventListener('pageshow',e=>{const s=stored();if(e.persisted&&s&&s!==lang)setLang(s,false)});
addEventListener('storage',e=>{if(e.key==='wsg_lang'&&ok(e.newValue)&&e.newValue!==lang)setLang(e.newValue,false)});
/* printing: only the ticked cards, always in Spanish */
const picks=$$('.plist input'),btn=document.getElementById('print'),none=document.getElementById('pnone');
function sync(){picks.forEach(c=>$$('.prt [data-p="'+c.dataset.p+'"]').forEach(x=>x.classList.toggle('off',!c.checked)));
 let first=true;
 $$('.prt .sheet').forEach(s=>{const on=s.dataset.p?!s.classList.contains('off'):!!s.querySelector('[data-p]:not(.off)');
  s.classList.toggle('gone',!on);s.classList.toggle('first',on&&first);if(on)first=false});
 const any=picks.some(c=>c.checked);btn.disabled=!any;none.hidden=any}
picks.forEach(c=>c.addEventListener('change',sync));
btn.addEventListener('click',()=>{sync();window.print()});
addEventListener('beforeprint',()=>{sync();document.title=TITLE.es});
addEventListener('afterprint',()=>{document.title=TITLE[lang]});
sync();setLang(lang,false);
})();'''


def build():
    body = rule_section() + valves_section() + filters_section() + purifier_section() + roles_section() + call_section() + print_section()
    page = '''<!DOCTYPE html>
<html lang="es-DO" data-l="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="color-scheme" content="light">
<title>%s</title>
<!--head--><!--/head-->
<meta name="description" content="%s">
<meta name="robots" content="noindex">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Atkinson+Hyperlegible:wght@400;700&amp;family=Barlow+Condensed:wght@600;700&amp;display=swap" rel="stylesheet">
<style>
%s/*site*//*/site*/
</style>
</head>
<body>
%s
<!--site--><!--/site-->
<main>
<div class="hero"><div class="wrap">
<h1>%s</h1>
<p class="lede">%s <a href="#imprimir">%s</a></p>
</div></div>
<div class="wrap">
%s
</div>
</main>
%s
%s
<script>%s</script>
</body>
</html>
''' % (TITLE[1], html.escape(DESC[1], True), CSS, SPRITE, T(H1), T(LEDE), T(LEDE_PRINT), body, tabs(), printed(),
       JS.replace('__TITLE__', json.dumps({'en': TITLE[0], 'es': TITLE[1]}, ensure_ascii=False)))
    page = sitebar.inject(page, 'casa')
    import pagehead
    page = pagehead.inject(page, 'casa')
    assert '\u2014' not in page, 'em dash in casa.html'
    out = os.path.join(H, '..', 'casa.html')
    open(out, 'w', encoding='utf-8').write(page)
    print('built casa.html', len(page), 'bytes')


if __name__ == '__main__':
    build()
