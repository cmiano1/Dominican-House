# Build ../work.html (the step-by-step work guide) from work_content.py, with the job states, the status and
# the day-by-day log from site_data.py.
#   python3 work_build.py
# One self-contained page: both languages are in the HTML and CSS shows one of them.
import os, sys, html, struct
H = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, H)
from work_content import *
import data_render as DR
SD = DR.SD

JOURNAL_URL = 'https://cmiano1.github.io/Dominican-House/water/journal.html'

def T(p):
    """Bilingual inline text."""
    if isinstance(p, str): return p
    return '<span class="l-en">%s</span><span class="l-es" lang="es">%s</span>' % p
def A(p):
    """Attribute pair for JS-swapped attributes."""
    return 'data-en="%s" data-es="%s"' % (html.escape(p[0], True), html.escape(p[1], True))
def AL(p):
    """aria-label in English, with both languages kept for the script to swap."""
    return 'aria-label="%s" data-al-en="%s" data-al-es="%s"' % (html.escape(p[0], True), html.escape(p[0], True), html.escape(p[1], True))

_SIZES = {}
def imgsize(rel):
    """Pixel size (width, height) of a JPEG or PNG under water/, read from the file header."""
    if rel in _SIZES: return _SIZES[rel]
    d = open(os.path.join(H, '..', rel), 'rb').read()
    wh = None
    if d[:8] == b'\x89PNG\r\n\x1a\n':
        wh = struct.unpack('>II', d[16:24])
    elif d[:2] == b'\xff\xd8':
        i = 2
        while i + 9 < len(d):
            if d[i] != 0xFF: i += 1; continue
            m = d[i + 1]
            if m == 0xFF or m == 0x01 or 0xD0 <= m <= 0xD8: i += 1 if m == 0xFF else 2; continue
            if m in (0xC0, 0xC1, 0xC2, 0xC3, 0xC5, 0xC6, 0xC7, 0xC9, 0xCA, 0xCB, 0xCD, 0xCE, 0xCF):
                h, w = struct.unpack('>HH', d[i + 5:i + 9]); wh = (w, h); break
            i += 2 + struct.unpack('>H', d[i + 2:i + 4])[0]
    assert wh, 'no size found for ' + rel
    _SIZES[rel] = wh
    return wh
def img(src, alt, lazy=True):
    """An <img> with its real size, loaded on demand unless it is on the first screen of a view.
    alt is a pair (English, Spanish): the page script swaps it with the language, like the visible text."""
    w, h = imgsize(src)
    en, es = (html.escape(a, True) for a in alt)
    return '<img src="%s" width="%d" height="%d" alt="%s" data-alt-en="%s" data-alt-es="%s"%s>' % (
        src, w, h, en, en, es, ' loading="lazy" decoding="async"' if lazy else '')
def zoomattrs(full):
    w, h = imgsize(full)
    return 'data-full="%s" data-fw="%d" data-fh="%d"' % (full, w, h)
def table(head, rows, cls=''):
    """head: list of cell texts; rows: list of lists of cell html."""
    return '<table%s><thead><tr>%s</tr></thead><tbody>%s</tbody></table>' % (
        ' class="%s"' % cls if cls else '', ''.join('<th>%s</th>' % T(h) for h in head),
        ''.join('<tr>%s</tr>' % ''.join('<td>%s</td>' % c for c in r) for r in rows))
def tx(x, y, p, anchor=None, cls='lb', style=None):
    a = ' text-anchor="%s"' % anchor if anchor else ''
    st = ' style="%s"' % style if style else ''
    if isinstance(p, str):
        return '<text class="%s" x="%s" y="%s"%s%s>%s</text>' % (cls, x, y, a, st, p)
    return ''.join('<text class="%s l-%s" x="%s" y="%s"%s%s>%s</text>' % (cls, l, x, y, a, st, t) for l, t in zip(('en', 'es'), p))
def pins(items):
    return '<g class="pn">' + ''.join('<circle cx="%s" cy="%s" r="11"/><text x="%s" y="%s">%s</text>' % (x, y, x, y + 5, c) for x, y, c in items) + '</g>'
def keys(items):
    return '<ul class="keys">' + ''.join('<li><span class="pin">%s</span><span>%s</span></li>' % (c, T(t)) for c, t in items) + '</ul>'
def fig(svg, cap=None, key=None):
    return '<figure class="fig">%s%s%s</figure>' % (svg, keys(key) if key else '', '<figcaption>%s</figcaption>' % T(cap) if cap else '')
def aria(p):
    return 'role="img" ' + (AL(p) if p[1] else 'aria-label="%s"' % html.escape(p[0], True))

# ---------------------------------------------------------------- figures
TERRAIN = '''<path class="so" d="M0 58L28 60L40 76L70 76L78 60L110 84L150 128L200 150L250 166L290 184L318 214L380 222V270H0Z"/>
<path d="M78 60L110 84L150 128L200 150L250 166L290 184L318 214L380 222" fill="none" stroke="#5e8c4a" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M0 58L28 60" fill="none" stroke="#5e8c4a" stroke-width="5" stroke-linecap="round"/>
<path class="wa" d="M31 64L40 76H70L76 64Z"/>
<rect class="ro" x="72" y="54" width="9" height="24" rx="2"/>
<path class="fl" style="stroke-width:5" d="M60 73L84 68L110 81L150 125L200 147L250 163L290 181L318 211L336 214"/>
<rect class="tk" x="268" y="146" width="30" height="34" rx="5"/><rect class="tk" x="277" y="141" width="12" height="6" rx="2"/>
<path class="ag" d="M322 180L350 160L378 180Z"/><rect class="ye" x="328" y="180" width="46" height="42"/>
<g fill="#1e6fd9" stroke="#10242b" stroke-width="1.5"><rect x="334" y="198" width="6" height="14" rx="2"/><rect x="343" y="198" width="6" height="14" rx="2"/><rect x="352" y="198" width="6" height="14" rx="2"/></g>'''

F = {}
F['map'] = fig('<svg viewBox="0 0 380 270" %s>%s<path class="kt" d="M306 199V226"/>%s%s%s%s</svg>' % (
    aria(("Side view of the hillside with the five jobs marked where they happen", "Vista de lado de la loma, con los cinco trabajos marcados donde se hacen")), TERRAIN,
    pins([(52, 38, 2), (168, 100, 1), (283, 120, 3), (306, 238, 4), (351, 140, 5)]),
    tx(76, 34, ("stream", "arroyo")), tx(194, 96, ("repair, Dec 4", "arreglo, 4 de dic.")), tx(351, 250, ("house", "casa"), 'middle')),
    cap=("Where each job happens. The numbers are the order of the work, not the order along the pipe.", "Dónde se hace cada trabajo. Los números son el orden del trabajo, no el orden a lo largo del tubo."))

F['joint'] = fig('''<svg viewBox="0 0 360 150" %s>
<path class="po" d="M10 44H128"/><path class="pi" d="M10 44H128"/><rect x="98" y="36" width="30" height="16" fill="#1e6fd9" opacity=".45"/>
<rect class="pv" x="150" y="31" width="60" height="26" rx="3"/><path class="kt" d="M180 31V57"/>
<path class="k" style="stroke:#d9480f;stroke-width:3" d="M98 30V58"/>
<path class="po" d="M228 44H350"/><path class="pi" d="M228 44H350"/><rect class="pv" x="254" y="31" width="60" height="26" rx="3"/><path class="k" style="stroke:#d9480f;stroke-width:3" d="M254 26V62"/>
<path class="kt" style="stroke-width:2" d="M330 22a14 14 0 0 1 12 22M342 44l-7-2M342 44l2-7"/>
%s%s%s%s
<g transform="translate(0,84)"><circle class="pv" cx="46" cy="32" r="22"/><circle class="kt" cx="46" cy="32" r="13"/>
<path class="k" style="stroke:#1e6fd9;stroke-width:3" d="M46 2a30 30 0 0 1 30 30M76 32l-8-7M76 32l6-9"/>
<rect class="pv" x="96" y="16" width="26" height="32"/><rect class="pv" x="122" y="20" width="70" height="24"/><path class="kt" d="M130 20l-6 24M140 20l-6 24M150 20l-6 24M160 20l-6 24M170 20l-6 24M180 20l-6 24M190 20l-6 24"/>
<path d="M126 20h52v24h-52z" fill="#fff" opacity=".7" stroke="#10242b" stroke-width="1.5" stroke-dasharray="4 3"/></g>
%s%s
<g class="pn"><circle cx="16" cy="16" r="10"/><text x="16" y="21">a</text><circle cx="16" cy="92" r="10"/><text x="16" y="97">b</text></g>
</svg>''' % (aria(("Glued joint with a depth mark and a quarter turn, and thread tape wound clockwise", "Unión pegada con su marca y un cuarto de vuelta, y teflón enrollado como el reloj")),
    tx(98, 20, ("mark", "marca"), 'middle'), tx(113, 76, ("cement", "pegamento"), 'middle'), tx(318, 20, ("mark at the edge", "marca en el borde"), 'end'), tx(354, 76, ("1/4 turn", "1/4 de vuelta"), 'end'),
    tx(210, 100, ("6 to 8 turns,", "6 a 8 vueltas,")), tx(210, 120, ("clockwise, seen", "como el reloj,")) + tx(210, 140, ("from the end", "visto de punta"))),
    key=[('a', ("Glued joint. Cement up to the mark, pushed in with a quarter turn until the mark meets the edge, held for 30 seconds.", "Unión pegada. Pegamento hasta la marca, se empuja con un cuarto de vuelta hasta que la marca llegue al borde, y se aguanta 30 segundos.")),
         ('b', ("Threaded joint. Tape wound the same way the piece screws in, so tightening does not unwind it.", "Unión de rosca. El teflón se enrolla para el mismo lado que enrosca la pieza, para que al apretar no se desenrolle."))])

F['leak3'] = fig('''<svg viewBox="0 0 360 96" %s>
<g><path class="po" d="M6 40H110"/><path class="pi" d="M6 40H110"/><circle class="or" cx="58" cy="35" r="5"/><path class="k" style="stroke:#d9480f" d="M40 22V58M76 22V58" stroke-dasharray="5 4"/></g>
<g><path class="po" d="M128 40H150M210 40H232"/><path class="pi" d="M128 40H150M210 40H232"/><path class="po" d="M166 40H194"/><path class="pi" d="M166 40H194"/><rect class="pv" x="146" y="29" width="22" height="22" rx="3"/><rect class="pv" x="192" y="29" width="22" height="22" rx="3"/></g>
<g><path class="po" d="M250 40H354"/><path class="pi" d="M250 40H354"/><rect class="pv" x="276" y="29" width="22" height="22" rx="3"/><rect class="pv" x="308" y="29" width="22" height="22" rx="3"/></g>
%s</svg>''' % (aria(("The repair in three pictures: damage cut out, two couplings and a new piece, finished", "El arreglo en tres dibujos: se corta el daño, dos coplings y un pedazo nuevo, terminado")), pins([(58, 80, 'a'), (180, 80, 'b'), (303, 80, 'c')])),
    key=[('a', ("The damaged piece comes out between two square cuts.", "El pedazo dañado sale entre dos cortes derechos.")),
         ('b', ("A coupling on each old end, and a new piece between them.", "Un copling en cada punta vieja y un pedazo nuevo entre los dos.")),
         ('c', ("Four glued joints, left to rest before the water returns.", "Cuatro uniones pegadas, que descansan antes de que vuelva el agua."))])

F['fit'] = fig('''<svg viewBox="0 -2 360 156" %s>
<path class="po" d="M6 44H110M250 44H354"/><path class="pi" d="M6 44H110M250 44H354"/>
<path class="kt" style="stroke-width:2" d="M110 20V30M250 20V30M112 25H248M112 25l8-5M112 25l8 5M248 25l-8-5M248 25l-8 5"/>
%s
<path class="po" d="M6 108H110M250 108H354"/><path class="pi" d="M6 108H110M250 108H354"/>
<path class="po" d="M116 108H244"/><path class="pi" d="M116 108H244"/>
<rect class="pv" x="96" y="96" width="34" height="24" rx="3"/><rect class="pv" x="230" y="96" width="34" height="24" rx="3"/>
<path class="kt" d="M113 96V120M247 96V120"/>
<path class="k" style="stroke:#d9480f;stroke-width:3" d="M96 92V126M130 92V126M230 92V126M264 92V126"/>
%s%s</svg>''' % (aria(("Measuring the gap and the dry fit with four marks", "Se mide el hueco y se prueba en seco con cuatro marcas")),
    tx(180, 16, ("gap", "hueco"), 'middle'),
    tx(180, 78, ("new piece = gap minus 1/4 in (6 mm)", "pedazo nuevo = hueco menos 1/4 (6 mm)"), 'middle'),
    tx(180, 146, ("a mark at each coupling edge", "una marca en cada borde de copling"), 'middle')),
    cap=("Top: the gap between the cut ends. Bottom: the dry fit, with a marker line at each coupling edge. During gluing, a joint is home when its mark is back at the edge.", "Arriba: el hueco entre las puntas cortadas. Abajo: la prueba en seco, con una raya de marcador en el borde de cada copling. Al pegar, una unión llegó al fondo cuando su marca vuelve al borde."))

F['intake'] = fig('''<svg viewBox="0 0 360 210" %s>
<path class="so" d="M0 118H250V150H268V210H0Z"/><path class="so" d="M268 150H360V210H268Z"/>
<path class="wa" d="M0 104H250V118H0Z"/>
<g fill="#8a6f47"><circle cx="20" cy="132" r="3"/><circle cx="44" cy="150" r="3"/><circle cx="70" cy="130" r="3"/><circle cx="92" cy="160" r="3"/><circle cx="30" cy="176" r="3"/><circle cx="76" cy="188" r="3"/><circle cx="226" cy="136" r="3"/><circle cx="232" cy="176" r="3"/><circle cx="300" cy="180" r="3"/><circle cx="330" cy="166" r="3"/></g>
<rect class="ro" x="250" y="78" width="18" height="76" rx="3"/>
<path class="fl" d="M196 152H360"/>
<path class="pv" d="M112 96L124 190H200L212 96Z"/><rect class="tk" x="104" y="86" width="116" height="12" rx="3"/>
<g fill="#10242b"><circle cx="120" cy="116" r="2.2"/><circle cx="123" cy="140" r="2.2"/><circle cx="126" cy="166" r="2.2"/><circle cx="204" cy="116" r="2.2"/><circle cx="201" cy="140" r="2.2"/><circle cx="198" cy="172" r="2.2"/></g>
<g class="kt"><circle cx="140" cy="112" r="6"/><circle cx="158" cy="120" r="7"/><circle cx="178" cy="110" r="6"/><circle cx="194" cy="124" r="5"/><circle cx="142" cy="130" r="5"/><circle cx="144" cy="176" r="6"/><circle cx="162" cy="180" r="5"/><circle cx="180" cy="176" r="6"/></g>
<rect class="pv" x="136" y="141" width="62" height="22" rx="3" stroke-dasharray="5 3"/><rect class="tk" x="128" y="138" width="9" height="28" rx="2"/>
<g class="kt" style="stroke:#1e6fd9;stroke-width:2.5"><path d="M56 140H100M94 135l7 5-7 5"/><path d="M60 168H104M98 163l7 5-7 5"/></g>
%s</svg>''' % (aria(("Cross-section of the stream: a gravel-filled bucket buried in the pool behind the dam", "Corte del arroyo: una cubeta llena de gravilla enterrada en el charco detrás de la represita")), pins([(162, 70, 'a'), (96, 112, 'b'), (166, 198, 'c'), (259, 62, 'd'), (320, 134, 'e')])),
    key=[('a', ("Lid, with a rock on it.", "Tapa, con una piedra encima.")),
         ('b', ("Bucket with 1/4 in holes, three quarters buried. The arrows are water moving through the stream bed.", "Cubeta con hoyos de 1/4, enterrada tres cuartas partes. Las flechas son el agua que corre por dentro del fondo del arroyo.")),
         ('c', ("The drilled 3 in pipe, capped and wrapped in mesh, packed in washed gravel.", "El tubo de 3 pulgadas con hoyos, tapado y forrado con malla, rodeado de gravilla lavada.")),
         ('d', ("The dam, patched so the pool fills.", "La represita, remendada para que el charco se llene.")),
         ('e', ("Pipe to the line, downhill all the way.", "Tubo hacia la línea, bajando todo el camino."))])

F['tank'] = fig('''<svg viewBox="0 0 360 270" %s>
<rect class="tk" x="106" y="46" width="158" height="196" rx="16"/><rect class="tk" x="160" y="34" width="50" height="14" rx="4"/>
<rect x="116" y="58" width="138" height="174" rx="8" fill="#eaf4fa"/><rect class="wa" x="116" y="94" width="138" height="122"/><path class="so" d="M116 216h138v8a8 8 0 0 1-8 8H124a8 8 0 0 1-8-8z"/>
<path class="fl" d="M18 82H116"/><path class="k" d="M116 82L148 96"/><circle class="ye" cx="158" cy="99" r="10"/>
<path class="dr" d="M254 76H332V108"/>
<rect class="pv" x="248" y="182" width="10" height="24" rx="2"/><path class="fl" d="M258 194H296"/><path class="vo" d="M296 180h26l-26 28h26z"/><path class="fl" d="M322 194H352"/>
<path class="dr" d="M116 224H74"/><rect class="or" x="60" y="213" width="14" height="22" rx="3" stroke="#10242b" stroke-width="2"/>
<g class="kt" style="stroke-width:2"><path d="M232 194V232M226 194h12M226 232h12"/></g>
%s</svg>''' % (aria(("Cutaway of the tinaco: float valve inlet, overflow, new outlet above the floor, drain at the old hole", "Corte del tinaco: entrada por la boya, rebose, salida nueva por encima del fondo y desagüe en el hoyo viejo")), pins([(60, 58, 'a'), (300, 54, 'b'), (309, 160, 'c'), (212, 204, 'd'), (40, 224, 'e')])),
    key=[('a', ("Inlet at the top, through the float valve.", "Entrada por arriba, por la boya.")),
         ('b', ("Overflow, level with the float valve, pointing away from the base.", "Rebose, a la altura de la boya, apuntando lejos de la base.")),
         ('c', ("New outlet with the tank valve and a union, resting on a block.", "Salida nueva con la llave del tinaco y una unión universal, apoyada en un block.")),
         ('d', ("4 in (10 cm) from the floor to the outlet. The mud stays below it.", "4 pulgadas (10 cm) del fondo a la salida. El lodo se queda por debajo.")),
         ('e', ("The old hole, now the drain, closed with a threaded plug.", "El hoyo viejo, ahora el desagüe, cerrado con un tapón de rosca."))])

F['fitting'] = fig('''<svg viewBox="0 0 360 100" %s>
<rect class="pv" x="40" y="22" width="14" height="50" rx="3"/><rect class="pv" x="54" y="32" width="70" height="30"/><path class="kt" d="M64 32V62M72 32V62M80 32V62M88 32V62M96 32V62M104 32V62M112 32V62"/>
<rect x="150" y="22" width="9" height="50" rx="4" fill="#10242b"/>
<rect class="tk" x="196" y="6" width="12" height="84"/><rect x="196" y="34" width="12" height="26" fill="#eaf4fa"/>
<path class="pv" d="M250 22h34l10 25-10 25h-34l-10-25z"/><circle class="kt" cx="267" cy="47" r="12"/>
%s</svg>''' % (aria(("Tank fitting parts in order: body with flange, gasket, tank wall, nut", "Piezas del adaptador de tanque en orden: cuerpo con pestaña, goma, pared del tinaco y tuerca")), pins([(47, 88, 'a'), (154, 88, 'b'), (230, 88, 'c'), (300, 88, 'd')])),
    cap=("How a tank fitting seals, from inside to outside: body with its flange (a), rubber gasket (b), tank wall (c), nut (d). The gasket does the sealing. Hand tight plus a quarter turn, with no glue and no silicone.",
         "Cómo sella un adaptador de tanque, de adentro hacia afuera: cuerpo con su pestaña (a), junta de goma (b), pared del tinaco (c) y tuerca (d). La que sella es la goma. A mano y un cuarto de vuelta más, sin pegamento y sin silicón."))

F['schem'] = '''<figure class="fig" id="schem" data-mode="direct">
<div class="mode"><button type="button" data-m="direct" aria-pressed="true">%s</button><button type="button" data-m="tank" aria-pressed="false">%s</button></div>
<svg viewBox="0 0 360 420" %s>
<path class="seg" d="M180 14V62"/>
<path class="seg" d="M180 62H78V92M78 124V150"/>
<path class="seg byp" d="M180 62H292V176M292 208V306H180"/>
<path class="seg tout" d="M78 262V276M78 308V306H180"/>
<path class="seg" d="M180 306V332M180 372V396"/>
<rect class="tk" x="34" y="150" width="88" height="112" rx="10"/><rect x="42" y="176" width="72" height="78" rx="4" class="wa"/>%s
<path id="v1" class="vo" d="M64 94h28l-28 28h28z"/><path id="v2" class="vo" d="M278 178h28l-28 28h28z"/><path id="v3" class="vo" d="M64 278h28l-28 28h28z"/>
<text class="lb" x="100" y="113">V1</text><text class="lb" x="252" y="197">V2</text><text class="lb" x="100" y="297">V3</text>
<circle class="ag" cx="180" cy="62" r="11"/><circle class="ag" cx="180" cy="306" r="11"/>
<text class="lb" x="180" y="67" text-anchor="middle" style="fill:#fff">A</text><text class="lb" x="180" y="311" text-anchor="middle" style="fill:#fff">B</text>
<rect class="pv" x="64" y="332" width="232" height="40" rx="5"/>%s%s%s
</svg>
<p class="modetxt"><span class="m-direct">%s</span><span class="m-tank">%s</span></p>
</figure>''' % (T(("Direct from the hill", "Directo de la loma")), T(("From the tinaco", "Desde el tinaco")),
    aria(("Piping diagram: tee A, valve V2 and tee B in line, with the tinaco on a side loop through V1 and V3", "Diagrama de la tubería: la tee A, la llave V2 y la tee B en línea, con el tinaco a un lado por la V1 y la V3")),
    tx(78, 170, "Tinaco", 'middle', style='fill:#fff'),
    tx(180, 358, ("Pre-filter and filters", "Prefiltro y filtros"), 'middle'),
    tx(192, 26, ("from the hill", "de la loma")), tx(192, 408, ("to the house", "a la casa")),
    T(("V2 open, V3 closed, V1 open. The house gets the full pressure of the hill. The tinaco still fills through V1 and stands ready.", "V2 abierta, V3 cerrada, V1 abierta. La casa recibe toda la presión de la loma. El tinaco se sigue llenando por la V1 y queda listo.")),
    T(("V2 closed, V1 and V3 open. The house runs on stored water when the stream is low. Pressure is only about 6 psi.", "V2 cerrada, V1 y V3 abiertas. La casa usa el agua guardada cuando el arroyo está bajito. La presión es de solo unas 6 libras.")))

# The filter station as decided (D1): brass pre-filter, 20 micron, 5 micron, carbon. Drawn 320 wide so its labels stay 14 px or more on a phone.
_D20 = ''.join('<circle cx="%d" cy="%d" r="2.2"/>' % (x, y) for x in range(202, 224, 8) for y in range(52, 92, 8))
_D5 = ''.join('<circle cx="%d" cy="%d" r="1.1"/>' % (x, y) for x in range(136, 162, 5) for y in range(50, 93, 5))
F['filters'] = fig('''<svg viewBox="0 0 320 134" %s>
<path class="fl" d="M312 44H12"/>
<path class="k" style="stroke:#1e6fd9;stroke-width:3" d="M42 18H12M12 18l9-6M12 18l9 6"/>
<rect class="ye" x="262" y="31" width="30" height="27" rx="3"/>
<g stroke="#10242b" stroke-width="2.5"><rect x="195" y="34" width="34" height="62" rx="6" fill="#fff"/><rect x="131" y="34" width="34" height="62" rx="6" fill="#fff"/><rect x="67" y="34" width="34" height="62" rx="6" fill="#2b3438"/></g>
<g fill="#9aa7ad">%s%s</g>
<g class="pn pl"><circle cx="277" cy="78" r="12"/><text x="277" y="84">P</text><circle cx="212" cy="70" r="12"/><text x="212" y="76">1</text><circle cx="148" cy="70" r="12"/><text x="148" y="76">2</text><circle cx="84" cy="70" r="12"/><text x="84" y="76">3</text></g>
%s%s%s%s%s%s</svg>''' % (aria(("Filter station, right to left: brass pre-filter, 20 micron sediment, 5 micron sediment, carbon block", "Los filtros, de derecha a izquierda: prefiltro de bronce, sedimento de 20 micras, sedimento de 5 micras y bloque de carbón")),
    _D20, _D5,
    tx(48, 23, ("to the house", "a la casa")), tx(312, 23, ("in", "entra"), 'end'),
    tx(277, 122, "500 µm", 'middle'), tx(212, 122, "20 µm", 'middle'), tx(148, 122, "5 µm", 'middle'), tx(84, 122, ("carbon", "carbón"), 'middle')),
    key=STATION_KEY, cap=STATION_CAP)

GAUGE_SVG = '''<path class="po" d="M10 150H350"/><path class="pi" d="M10 150H350"/>
<rect class="pv" x="146" y="137" width="68" height="26" rx="3"/><rect class="pv" x="166" y="118" width="28" height="22"/>
<rect class="pv" x="160" y="92" width="40" height="28" rx="2"/><path class="kt" d="M160 100H200M160 106H200M160 112H200"/>
<rect class="ro" x="166" y="74" width="28" height="18"/>
<rect class="ye" x="175" y="60" width="10" height="14"/>
<circle cx="180" cy="34" r="27" fill="#fff" stroke="#10242b" stroke-width="3"/><path class="kt" d="M180 34L196 22"/><circle cx="180" cy="34" r="3" fill="#10242b"/>
<path class="k" style="stroke:#1e6fd9;stroke-width:3" d="M300 180H340M340 180l-9-6M340 180l-9 6"/>'''
F['gauge'] = fig('<svg viewBox="0 0 360 190" %s>%s%s%s%s</svg>' % (aria(("Gauge mounted in the line: tee, female adapter, bushing, gauge", "Manómetro montado en la línea: tee, adaptador hembra, bushing y manómetro")), GAUGE_SVG,
    pins([(122, 150, 'a'), (232, 106, 'b'), (232, 80, 'c'), (232, 34, 'd')]),
    '<path class="kt" d="M200 106H221M194 82H221M207 34H221"/>', tx(292, 185, ("to the filters", "a los filtros"), 'end')),
    key=[('a', ("One more 1 in tee, glued into the line just before the pre-filter.", "Una tee más de 1 pulgada, pegada en la línea justo antes del prefiltro.")),
         ('b', ("Female threaded adapter, 1 in, glued onto the side opening of the tee.", "Adaptador hembra con rosca, de 1 pulgada, pegado en la boca del lado de la tee.")),
         ('c', ("Reducing bushing, 1 in down to 1/4 in, often in two pieces. Teflón.", "Bushing reductor, de 1 pulgada a 1/4, muchas veces en dos piezas. Con teflón.")),
         ('d', ("The gauge, 1/4 in thread. Teflón.", "El manómetro, con rosca de 1/4. Con teflón."))])

# ---------------------------------------------------------------- page pieces
LBL = dict(why=("Why", "Por qué"), ok=("Right when", "Está bien si"), warn=("Careful", "Ojo"), done=("Done", "Hecho"))

def chips(cs):
    return '<p class="chips">' + ''.join('<span class="chip %s">%s</span>' % (c or 'ok', T(t)) for t, c in cs) + '</p>'

def photo(src, cap, sub, cls='ph1', lazy=True):
    return '<figure class="fig %s"><button type="button" class="zoom" %s %s %s>%s</button><figcaption><b>%s</b> %s</figcaption></figure>' % (
        cls, zoomattrs(src), A(cap).replace('data-en', 'data-cap-en').replace('data-es', 'data-cap-es'), A(sub).replace('data-en', 'data-sub-en').replace('data-es', 'data-sub-es'), img(src, cap, lazy), T(cap), T(sub))

def partcard(code, qty, flag):
    # Enlarged, a part shows the line to say at the store (data-say), ready to show the clerk: in Spanish as its caption,
    # in English under the English name, marked as Spanish.
    en, es, say = PARTS[code]
    pic = PART_IMG.get(code, code)
    q = T(qty) if not isinstance(qty, str) else qty
    fl = '<span class="chip %s">%s</span>' % ('bad' if flag in (MISSING, NEXTTRIP) else 'p3', T(flag)) if flag else ''
    return ('<li class="pt"><button type="button" class="zoom" %s data-cap-en="%s" data-cap-es="%s" data-sub-es="%s" data-say="%s">%s</button>'
            '<span class="nm">%s</span><span class="qt">%s</span>%s</li>') % (
        zoomattrs('parts_lg/%s.jpg' % pic), html.escape(en, True), html.escape(say, True), html.escape(es, True), html.escape(say, True), img('parts/%s.jpg' % pic, (en, es)), T((en, es)), q, fl)

def gate(job):
    rows = ''.join('<li><label><input type="checkbox" data-k="%s-g%d"><span>%s</span></label></li>' % (job['id'], i + 1, T(g)) for i, g in enumerate(job['gate']))
    return '<div class="box gate"><h3>%s</h3><ul class="chk">%s</ul></div>' % (T(("Before starting", "Antes de empezar")), rows)

def card_table():
    return '<p class="cap">%s</p>%s<p class="never">%s</p>' % (T(CARD_WORDS),
        table([("When", "Cuándo"), ("Valves", "Llaves")], [[T(a), '<b>%s</b><br>%s' % (T(b), T(c))] for a, b, c in CARD], 'cardt'), T(CARD_NEVER))

def routines_table():
    # two columns fit a phone; who does it is a tag under the task
    return table([("When", "Cuándo"), ("What, and who", "Qué se hace, y quién")],
                 [[T(a), '%s<br><span class="chip %s">%s</span>' % (T(b), 'dn' if c == CH else 'who', T(c))] for a, b, c in ROUTINES], 'rout')

def golink(anchor, label):
    return '<p><a class="go" href="#%s">%s &rarr;</a></p>' % (anchor, T(label))

def step(job, i, s):
    k = '%s-s%d' % (job['id'], i)
    done = DR.steps_done(job['id'])
    df = ' data-def' if done is None or i in done else ''
    o = ['<li class="stp" id="%s"><div class="sh"><span class="pin">%d</span><h4>%s</h4><label class="tick"><input type="checkbox" data-k="%s" data-step="%s"%s><span>%s</span></label></div>' % (k, i, T(s['t']), k, job['id'], df, T(LBL['done']))]
    o.append('<p class="how">%s</p>' % T(s['how']))
    if s.get('fig'): o.append(F[s['fig']])
    if s.get('card'): o.append(card_table())
    rows = []
    for key in ('why', 'ok', 'warn'):
        if s.get(key): rows.append('<dt class="%s">%s</dt><dd>%s</dd>' % (key, T(LBL[key]), T(s[key])))
    if rows: o.append('<dl class="wy">%s</dl>' % ''.join(rows))
    if s.get('link'): o.append(golink(*s['link']))
    o.append('</li>')
    return ''.join(o)

ORDER = ['start'] + [j['id'] for j in JOBS]
NAMES = {'start': ("Start", "Inicio")}
NAMES.update({j['id']: j['tab'] for j in JOBS})

def pager(pid):
    # a plain block, not a landmark: the bottom tabs are the page's navigation
    i = ORDER.index(pid); o = ['<div class="pager">']
    if i > 0: o.append('<a class="pv2" href="#%s">&larr; %s</a>' % (ORDER[i - 1], T(NAMES[ORDER[i - 1]])))
    else: o.append('<span></span>')
    if i < len(ORDER) - 1: o.append('<a class="nx" href="#%s">%s &rarr;</a>' % (ORDER[i + 1], T(NAMES[ORDER[i + 1]])))
    else: o.append('<a class="nx" href="%s">%s &rarr;</a>' % (MAIN + '#plan', T(("The plan: phase 2", "El plan: fase 2"))))
    o.append('</div>'); return ''.join(o)

def statchip(jid):
    return '<span class="chip %s">%s</span>' % (DR.job_class(jid), T(DR.job_tag(jid)))

def statbox(jid):
    j = SD.JOBS[jid]
    cls, log, left = DR.job_class(jid), j.get('did'), j.get('left')
    if not log: return ''
    o = ['<div class="box stat %s"><h3>%s %s</h3><ul>%s</ul>' % (cls, statchip(jid), T(("What was done", "Lo que se hizo")), ''.join('<li>%s</li>' % T(l) for l in log))]
    if left: o.append('<p class="left">%s</p>' % T(left))
    sj = SIDE.get(jid)
    if sj and sj.get('go'): o.append('<p><a class="go" href="#%s">%s</a></p>' % (sj['id'], T(sj['go'])))
    o.append('</div>'); return ''.join(o)

def side_section(sj):
    """A side job inside a job's page (work_content.SIDE): one still to do has its checks, parts, steps and finish line;
    one that is done has a "What was done" box instead."""
    o = ['<div class="side" id="%s">' % sj['id']]
    o.append('<h3>%s</h3>' % T(sj['title']))
    o.append(chips(sj['chips']))
    if sj.get('did'):
        o.append('<div class="box stat dn"><h3>%s</h3><ul>%s</ul>%s</div>' % (T(("What was done", "Lo que se hizo")), ''.join('<li>%s</li>' % T(l) for l in sj['did']),
            '<p class="left">%s</p>' % T(sj['left']) if sj.get('left') else ''))
    for lbl, key in ((("Why.", "Por qué."), 'why'), (("Where.", "Dónde."), 'where')):
        if sj.get(key): o.append('<p class="whyj"><b>%s</b> %s</p>' % (T(lbl), T(sj[key])))
    o.append('<div class="phs n%d">%s</div>' % (len(sj['photos']), ''.join(photo(*p) for p in sj['photos'])))
    if sj.get('decision'): o.append('<p class="whyj"><b>%s</b> %s</p>' % (T(("The decision.", "La decisión.")), T(sj['decision'])))
    if sj.get('gate'): o.append(gate(sj))
    if sj.get('parts'): o.append('<ul class="parts">%s</ul><p class="cap">%s</p>' % (''.join(partcard(*p) for p in sj['parts']), T(sj['tools'])))
    if sj.get('steps'): o.append('<ol class="steps">%s</ol>' % ''.join(step(sj, i + 1, s) for i, s in enumerate(sj['steps'])))
    if sj.get('done'): o.append('<div class="box donebox"><h3>%s</h3><p>%s</p></div>' % (T(("This is done when", "Esto está terminado cuando")), T(sj['done'])))
    o.append('</div>'); return ''.join(o)

def job_section(job):
    o = ['<section class="pg" id="%s">' % job['id']]
    o.append('<h2><span class="pin big">%d</span>%s</h2>' % (job['n'], T((job['title'][0].split(': ', 1)[1], job['title'][1].split(': ', 1)[1]))))
    o.append(chips(job['chips']).replace('<p class="chips">', '<p class="chips">' + statchip(job['id']), 1))
    o.append(statbox(job['id']))
    o.append('<p class="whyj"><b>%s</b> %s</p>' % (T(("Why this job.", "Por qué este trabajo.")), T(job['why'])))
    if job['photos']:
        # a job without a status box shows its photos on the first screen, so those load right away
        lazy = bool(SD.JOBS[job['id']].get('did'))
        o.append('<div class="phs n%d">%s</div>' % (len(job['photos']), ''.join(photo(*p, lazy=lazy) for p in job['photos'])))
    o.append(gate(job))
    o.append('<h3>%s</h3><ul class="parts">%s</ul><p class="cap">%s %s</p>' % (T(("Parts for this job", "Piezas para este trabajo")), ''.join(partcard(*p) for p in job['parts']), T(job['tools']), T(("Any photo enlarges with a tap.", "Cualquier foto se agranda al tocarla."))))
    if job.get('rule'): o.append('<div class="box alert"><p><b>%s</b></p></div>' % T(job['rule']))
    for f in job['figs']: o.append(F[f])
    o.append('<h3>%s</h3><ol class="steps">%s</ol>' % (T(("The steps", "Los pasos")), ''.join(step(job, i + 1, s) for i, s in enumerate(job['steps']))))
    if job.get('note'): o.append('<div class="box"><h3>%s</h3><p>%s</p></div>' % (T(job['note'][0]), T(job['note'][1])))
    o.append('<div class="box donebox"><h3>%s</h3><p>%s</p></div>' % (T(("The job is done when", "El trabajo está terminado cuando")), T(job['done'])))
    if job['wrong']:
        o.append('<h3>%s</h3>%s' % (T(("If something goes wrong", "Si algo sale mal")),
            table([("What shows up", "Lo que aparece"), ("What gets done", "Qué se hace")], [[T(a), T(b)] for a, b in job['wrong']])))
    if job['id'] in SIDE: o.append(side_section(SIDE[job['id']]))
    if job['id'] == 'test':
        o.append(rulebox())
    o.append(pager(job['id'])); o.append('</section>')
    return ''.join(o)

def rulebox(anchor=None):
    """The rule, effective now. The start page copy carries the anchor."""
    return '<div class="box alert"%s><p><b>%s</b> %s</p></div>' % (' id="%s"' % anchor if anchor else '', T(RULE[0]), T(RULE[1]))

def record_section():
    """The three measurements (D2) with their boxes on this phone, and the note that the wall log is the shared record (D5)."""
    o = ['<div class="sub" id="record"><h2>%s</h2><p>%s</p>' % (T(REC_H), T(REC_LEDE))]
    for m in MEASURES:
        f = []
        for k, l, kind, gal in m['fields']:
            if kind == 'sec':
                f.append('<label for="rec-%s">%s</label><div class="rin"><input id="rec-%s" type="number" inputmode="decimal" min="0" step="any" autocomplete="off"><output for="rec-%s" data-gal="%d"></output></div>' % (k, T(l), k, k, gal))
            else:
                f.append('<label for="rec-%s">%s</label><div class="rin"><input id="rec-%s" type="number" inputmode="decimal" min="0" step="any" autocomplete="off"></div>' % (k, T(l), k))
        o.append('<div class="box meas"><h3>%s</h3><p>%s</p><p><b>%s</b> %s</p><div class="rec">%s</div></div>' % (
            T(m['name']), T(m['how']), T(REC_WHEN), T(m['when']), ''.join(f)))
    o.append('<div class="box rec">%s</div>' % ''.join('<label for="rec-%s">%s</label><div class="rin"><input id="rec-%s" type="%s" autocomplete="off"></div>' % (k, T(l), k, t) for k, l, t in REC_MORE))
    o.append('<p class="note">%s</p></div>' % T(REC_NOTE))
    return ''.join(o)

JOBDESC = {
 'leak': (("Stops the water lost on the hill. Part 2, the broken valve found on Dec 5, is next.", "Para el agua que se pierde en la loma. La segunda parte, la llave rota que apareció el 5 de dic., es lo próximo."), (("water off", "sin agua"), 'bad')),
 'intake': (("Keeps leaves and sand out of the line, and keeps collecting when the stream is low.", "No deja entrar hojas ni arena a la línea, y sigue recogiendo agua cuando el arroyo está bajito."), (("same outage", "mismo corte"), 'bad')),
 'tinaco': (("Puts stored water back. The tank is offline today, so nobody loses water while it is repaired.", "Devuelve el agua guardada. El tinaco hoy está fuera de servicio, así que nadie se queda sin agua mientras se arregla."), (("no outage", "sin corte"), 'ok')),
 'valves': (("Connects the tank beside the line, with three valves that choose where the house draws from.", "Conecta el tinaco al lado de la línea, con tres llaves que deciden de dónde coge agua la casa."), (("water off", "sin agua"), 'bad')),
 'test': (("Proves it works, writes the numbers down, and shows everyone the valve card: three positions for everyday life (normal, stream low, stream muddy) and one for repairs.", "Comprueba que funciona, apunta los números y les enseña a todos la tarjeta de las llaves: tres posiciones para el día a día (normal, arroyo bajito, arroyo sucio) y una para arreglos."), (("water on", "con agua"), 'ok')),
}

def start_section():
    o = ['<section class="pg" id="start">']
    # where the work stands: rows from the job states and the next step in site_data.py
    now = DR.stand_rows({j['id']: (j['n'], j['short']) for j in JOBS})
    nl = (SD.STATUS.get('next') or {}).get('link')
    gos = ('<a class="go" href="#%s">%s</a>' % (nl[0], T(nl[1])) if nl else '') + '<a class="go" href="#log">%s</a>' % T(("The day-by-day log", "Lo que se hizo, día por día")) + '<a class="go" href="%s">%s</a>' % (JOURNAL_URL, T(("The journal, with photos", "El diario, con fotos")))
    o.append('<div class="box stat"><h2>%s <small>%s</small></h2><ul class="now">%s</ul><p class="gos">%s</p></div>' % (
        T(("Where the work stands", "Cómo va el trabajo")), T(DR.day(SD.STATUS['date'], True)),
        ''.join('<li><span class="chip %s">%s</span><span>%s</span></li>' % (c, T(a), T(b)) for c, a, b in now), gos))
    o.append('<div class="jump"><p>%s</p><ul>%s</ul></div>' % (T(JUMP_LABEL), ''.join('<li><a href="#%s">%s</a></li>' % (a, T(l)) for a, l in JUMP)))
    o.append('<h2>%s</h2><p>%s</p>' % (T(("Five jobs, in this order", "Cinco trabajos, en este orden")), T(("Each job ends with a check. The next job starts only when that check passes, because each one stands on the one before it.", "Cada trabajo termina con una revisión. El siguiente empieza solo cuando esa revisión pasa, porque cada uno se apoya en el anterior."))))
    o.append(F['map'])
    cards = []
    for j in JOBS:
        d, (ct, cc) = JOBDESC[j['id']]
        cards.append('<li><a class="jc" href="#%s"><span class="pin big">%d</span><span class="jt"><b>%s</b>%s <span class="chip %s">%s</span><span class="jd">%s</span><span class="prog" data-prog="%s"></span></span></a></li>' % (
            j['id'], j['n'], T((j['title'][0].split(': ', 1)[1], j['title'][1].split(': ', 1)[1])), statchip(j['id']), cc, T(ct), T(d), j['id']))
    o.append('<ol class="jobs">%s</ol>' % ''.join(cards))
    o.append('<h3>%s</h3><ul class="found">%s</ul><p class="cap">%s <a href="%s#line">%s</a></p>' % (T(FOUND_H),
        ''.join('<li><b>%s</b> %s</li>' % (T(a), T(b)) for a, b in FOUND),
        T(("The whole line, part by part, is on the plan page:", "La línea completa, parte por parte, está en la página del plan:")), MAIN, T(("the line from the stream down", "la línea desde el arroyo para abajo"))))

    o.append('<h3>%s</h3><p>%s</p>' % (T(("When the water goes off", "Cuándo se va el agua")), T(("The house has no stored water yet, so every hour with the line shut is an hour without water. The work is grouped to keep those hours few. The water is shut off at the blue-lever valve by the intake.", "La casa todavía no tiene agua guardada, así que cada hora con la línea cerrada es una hora sin agua. El trabajo está agrupado para que esas horas sean pocas. El agua se corta en la llave de palanca azul junto a la toma."))))
    lt = DR.job_tag('leak')
    tl = [
     ('ok', ("First outage: %s" % lt[0], "Primer corte: %s" % lt[1]), ("Job 1. The valve was closed for about an hour while the damaged piece was cut out and the new one glued in.", "Trabajo 1. La llave estuvo cerrada como una hora mientras se cortaba el pedazo dañado y se pegaba el nuevo.")),
     ('ok', ("Second outage: done Dec 5", "Segundo corte: hecho el 5 de dic."), ("A short one at the intake, while the side stub got its valve.", "Uno corto en la toma, mientras se le ponía la llavecita al tubito.")),
     ('bad', ("Next outage: about an hour, then the glue rests", "Próximo corte: como una hora, y después descansa el pegamento"), ("Job 1, part 2: the broken valve on the slope is cut out and the new one glued in. The glue rests 2 hours, overnight if the house can wait. Step 6 of Job 2, when the bucket goes in, can share it once the bucket is in hand.", "Trabajo 1, segunda parte: se corta la llave rota de la ladera y se pega la nueva. El pegamento descansa 2 horas, o toda la noche si la casa puede esperar. El paso 6 del Trabajo 2, cuando entra la cubeta, puede ir en el mismo corte si ya hay cubeta.")),
     ('ok', ("No outage", "Sin corte"), ("Job 3. The tinaco is not connected, so it gets repaired at any pace.", "Trabajo 3. El tinaco no está conectado, así que se arregla sin apuro.")),
     ('bad', ("Last outage, half a day or overnight", "Último corte, medio día o una noche"), ("Job 4. Everything that can be glued ahead is glued ahead with the water on. The water goes off only to join the new pipework to the line.", "Trabajo 4. Todo lo que se pueda pegar antes se pega antes, con agua en la casa. El agua se corta solo para empatar la tubería nueva con la línea.")),
     ('ok', ("After that", "Después de eso"), ("Job 5, with the water on. And from then on, closing two valves at the tinaco shuts off the house, with no climb to the stream.", "Trabajo 5, con agua. Y de ahí en adelante, cerrando dos llaves en el tinaco se le corta el agua a la casa, sin subir al arroyo.")),
    ]
    o.append('<ol class="tl">%s</ol>' % ''.join('<li class="%s"><b>%s</b><span>%s</span></li>' % (c, T(a), T(b)) for c, a, b in tl))

    pre = [
     ("Everyone at the house knows when the water goes off and about when it returns.", "Todos en la casa saben cuándo se va el agua y más o menos cuándo vuelve."),
     ("Buckets and containers are full for flushing and washing. Drinking water stays bottled, as now.", "Las cubetas y los envases están llenos para los baños y para lavar. El agua de tomar sigue siendo de botellón, como ahora."),
     ("The sprinklers and the yard hose are shut.", "Los aspersores y la manguera del patio están cerrados."),
     ("The parts for the job are laid out and counted against the job's list.", "Las piezas del trabajo están puestas a la vista y contadas contra la lista del trabajo."),
     ("The weather looks dry.", "El tiempo se ve seco."),
    ]
    o.append('<div class="box gate"><h3>%s</h3><ul class="chk">%s</ul></div>' % (T(("The day before each outage", "El día antes de cada corte de agua")),
        ''.join('<li><label><input type="checkbox" data-k="start-g%d"><span>%s</span></label></li>' % (i + 1, T(g)) for i, g in enumerate(pre))))

    rules = [
     (("Dry fit first.", "Primero en seco."), ("Every piece is put together without glue before the can is opened. Glue cannot be undone.", "Todo se arma sin pegamento antes de abrir la lata. Lo pegado no se despega.")),
     (("Glued joints.", "Uniones pegadas."), ("Clean and dry. Cement on the pipe and inside the fitting. Pushed all the way in with a quarter turn, held for 30 seconds, then left alone for 2 hours before any water. Overnight is better.", "Limpias y secas. Pegamento en el tubo y dentro de la pieza. Se empuja hasta el fondo con un cuarto de vuelta, se aguanta 30 segundos y se deja quieta 2 horas antes de darle agua. De un día para otro es mejor.")),
     (("Threaded joints.", "Uniones de rosca."), ("6 to 8 turns of teflón, wound the same way the piece screws in. Hand tight, then one more turn at most. Plastic threads crack when forced.", "De 6 a 8 vueltas de teflón, para el mismo lado que enrosca la pieza. A mano, y una vuelta más como mucho. Las roscas plásticas se rajan si se fuerzan.")),
     (("Tank fittings.", "Adaptadores de tanque."), ("The rubber gasket does the sealing. Hand tight plus a quarter turn. No glue and no silicone.", "La que sella es la goma. A mano y un cuarto de vuelta más. Ni pegamento ni silicón.")),
     (("Water back on slowly.", "El agua vuelve despacio."), ("One tap at the house stays open so the air can leave. Then every tap is closed, and each new joint gets a look and a dry finger.", "Una pluma de la casa se deja abierta para que salga el aire. Después se cierran todas, y cada unión nueva se mira y se toca con el dedo seco.")),
     (("A photo before and after.", "Una foto antes y otra después."), ("It is the record of what was built and where.", "Es el registro de lo que se hizo y dónde.")),
    ]
    o.append('<h3>%s</h3><ol class="rules">%s</ol>' % (T(("Six rules for every job", "Seis reglas para todos los trabajos")), ''.join('<li><b>%s</b> %s</li>' % (T(a), T(b)) for a, b in rules)))
    o.append(F['joint'])

    miss = [
     (("PVC ball valve, glue-on, the size of the pipe at the broken valve, with union ends if the store has them", "Llave de bola de PVC, de pegar, de la medida del tubo de la llave rota, con unión universal si la tienen"), NEXTTRIP, ("Job 1, part 2: the broken valve on the slope. The pipe is measured first; the photos suggest 3/4 in.", "Trabajo 1, segunda parte: la llave rota de la ladera. Primero se mide el tubo; las fotos apuntan a 3/4.")),
     (("PVC pressure couplings, the same size, x2", "Coplings de PVC de presión, de la misma medida, x2"), NEXTTRIP, ("Job 1, part 2, one on each side of the new valve. If the pipe is 1 in, the spare from Dec 4 covers one.", "Trabajo 1, segunda parte, uno a cada lado de la llave nueva. Si el tubo es de 1 pulgada, el de repuesto del 4 de dic. cubre uno.")),
     (("About a foot of the same pipe", "Como un pie del mismo tubo"), NEXTTRIP, ("Job 1, part 2: the two short pieces on the new valve. If the pipe is 1 in, the leftover from Dec 4 covers it.", "Trabajo 1, segunda parte: los dos pedacitos de la llave nueva. Si el tubo es de 1 pulgada, el que sobró el 4 de dic. sirve.")),
     (("Sediment cartridges, 10 in, 20 micron, x2", "Cartuchos de sedimento, 10 pulgadas, 20 micras, x2"), NEXTTRIP, ("Job 5, step 1: the 20 micron goes in housing 1, next to the brass pre-filter. RD$78.59 (US$1.27) each at Ferretería Ochoa. The micron rating is checked at the counter.", "Trabajo 5, paso 1: el de 20 micras va en el vaso 1, al lado del prefiltro de bronce. RD$78.59 (US$1.27) cada uno en Ferretería Ochoa. Las micras se revisan en el mostrador.")),
     (("Sediment cartridges, 10 in, 5 micron, x2", "Cartuchos de sedimento, 10 pulgadas, 5 micras, x2"), NEXTTRIP, ("Job 5, step 1: the 5 micron goes in housing 2. Same price, and the same check at the counter.", "Trabajo 5, paso 1: el de 5 micras va en el vaso 2. Mismo precio, y se revisa igual en el mostrador.")),
     (("5 gallon bucket with lid", "Cubeta de 5 galones con tapa"), MISSING, ("Job 2, steps 1, 4, 6 and 7. The rest of Job 2 goes ahead without it.", "Trabajo 2, pasos 1, 4, 6 y 7. Lo demás del Trabajo 2 se hace sin ella.")),
     (("Pressure gauge and its three mounting pieces", "Manómetro y sus tres piezas de montaje"), NEXTTRIP, ("Only the pressure readings in Job 5. Nothing else waits for it.", "Solo las lecturas de presión del Trabajo 5. Nada más depende de eso.")),
     (("Polyurethane sealant", "Sellador de poliuretano"), ("replaced: clear silicone bought", "cambiado: se compró silicón transparente"), ("Nothing. It is needed only if the tinaco gets a bolted patch.", "Nada. Solo hace falta si el tinaco lleva parche con tornillos.")),
    ]
    o.append('<h3>%s</h3><p>%s</p>%s' % (T(("Parts: what is still missing", "Piezas: lo que todavía falta")),
        T(("The parts from the buy list are in hand, except the ones below. Each job lists its own parts, to be counted before the job starts.", "Las piezas de la lista de compras ya están, menos las de abajo. Cada trabajo trae su propia lista, para contarlas antes de empezar.")),
        table([("Item", "Pieza"), ("What it holds up", "Qué detiene")], [['%s<br><span class="chip %s">%s</span>' % (T(a), 'bad' if b in (MISSING, NEXTTRIP) else 'p3', T(b)), T(c)] for a, b, c in miss], 'miss')))

    hurt = [
     ("PVC cement gives off fumes and catches fire. It is used in the open air, away from any flame, with the lid back on between joints.", "El pegamento de PVC suelta gases y coge fuego. Se usa al aire libre, lejos de cualquier candela, y la lata se tapa entre una unión y otra."),
     ("Wet cement burns skin. Gloves on, hands washed after.", "El cemento mojado quema la piel. Se trabaja con guantes y se lavan las manos al terminar."),
     ("Stream rocks are slick. Two people go to the intake.", "Las piedras del arroyo resbalan. A la toma van dos personas."),
     ("Bleach is mixed with water only.", "El cloro se liga solo con agua."),
     ("Nobody climbs inside the tinaco. It is laid on its side and the low fittings are reached through the opening.", "Nadie se mete dentro del tinaco. Se acuesta de lado y las piezas de abajo se alcanzan por la boca."),
    ]
    o.append('<div class="box alert"><h3>%s</h3><ul>%s</ul></div>' % (T(("What can hurt someone", "Lo que puede hacer daño")), ''.join('<li>%s</li>' % T(h) for h in hurt)))

    # the household part: one home for each of these (other pages link here)
    o.append(rulebox('rule'))
    o.append(roles_section())
    o.append(call_section())
    o.append(routines_section())
    o.append(station_section())
    o.append(record_section())
    o.append(log_section())
    o.append('<p class="cap">%s</p>' % T(OFFLINE))
    o.append(pager('start')); o.append('</section>')
    return ''.join(o)

def bullets(items):
    return '<ul>%s</ul>' % ''.join('<li>%s</li>' % T(x) for x in items)

def roles_section():
    o = ['<div class="sub" id="roles"><h2>%s</h2>' % T(ROLES_H)]
    for who, items in ROLES:
        o.append('<div class="box role"><h3>%s</h3>%s</div>' % (T(who), bullets(items)))
    o.append('<div class="box role away"><h3>%s</h3>%s</div>' % (T(AWAY[0]), bullets(AWAY[1])))
    o.append('</div>'); return ''.join(o)

def call_section():
    return '<div class="sub" id="call"><h2>%s</h2><div class="box alert call"><ol>%s</ol></div></div>' % (T(CALL_H), ''.join('<li>%s</li>' % T(x) for x in CALL))

def routines_section():
    return '<div class="sub" id="routines"><h2>%s</h2><p>%s</p>%s</div>' % (T(ROUTINES_H), T(ROUTINES_LEDE), routines_table())

def station_section():
    test = next(j for j in JOBS if j['id'] == 'test')
    o = ['<div class="sub" id="station"><h2>%s</h2><p>%s</p>' % (T(STATION_H), T(STATION_LEDE))]
    o.append(F['filters'])
    o.append('<div class="phs n1">%s</div>' % photo(*test['photos'][0]))
    o.append('<div class="box"><h3>%s</h3>%s<p><a href="#test-s1">%s &rarr;</a></p></div>' % (T(STATION_WHEN_H), bullets(STATION_WHEN), T(STATION_HOW)))
    o.append('<p>%s</p></div>' % T(STATION_BUY))
    return ''.join(o)

def log_section():
    """The day-by-day log, from site_data.py."""
    return '<div class="sub" id="log"><h2>%s</h2><p class="cap">%s <a href="%s">%s</a></p><ol class="log">%s</ol></div>' % (T(LOG_H), T(LOG_LEDE), JOURNAL_URL, T(("Each day with photos and maps: the journal", "Cada día con fotos y mapas: el diario")),
        ''.join('<li><b>%s</b>%s</li>' % (T(DR.days(d)), bullets(items)) for d, items in SD.LOG))

CSS = r''':root{--cal:#f4f7f3;--paper:#ffffff;--ink:#10242b;--agua:#0e4f5c;--tubo:#1e6fd9;--wat:#bfe0f5;--casa:#f2b632;--truper:#d9480f;--truper-d:#c2410c;--tubo-d:#1b66cc;--tierra:#d6bf9b;--roca:#a9b3b0;--dry:#9aa7ad;--rule:#c9d3d1;--mut:#44565d;color-scheme:light}
/* same field-guide language as the plan page: heavy ink lines, one yellow, one orange for trouble; a column for one hand on a phone */
*{box-sizing:border-box}
body{margin:0;background:var(--cal);color:var(--ink);font:17px/1.55 "Atkinson Hyperlegible",system-ui,sans-serif;padding-bottom:88px}
html[data-l=en] .l-es,html[data-l=es] .l-en{display:none!important}
.wrap{max-width:720px;margin:0 auto;padding:0 16px}
h1,h2,h3,h4,.tab,.pin,.chip,.mode button,.pager a,dt,.tick{font-family:"Barlow Condensed","Arial Narrow",sans-serif}
h1{font-size:2.3rem;line-height:.98;margin:0;color:var(--agua);font-weight:700;text-wrap:balance}
h2{font-size:2.1rem;line-height:1;margin:22px 0 8px;color:var(--agua);font-weight:700;display:flex;gap:10px;align-items:center;text-wrap:balance}
h3{font-size:1.45rem;line-height:1.05;margin:28px 0 8px;font-weight:700}
h4{font-size:1.3rem;line-height:1.1;margin:0;font-weight:700}
p{margin:8px 0}a{color:var(--tubo-d)}
img{max-width:100%;height:auto;display:block;border-radius:3px}
svg{display:block;width:100%;height:auto}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
.hero{background:var(--paper);border-bottom:3px solid var(--agua);padding:16px 0 14px}
.lede{color:var(--mut);margin:8px 0 0}
:focus-visible{outline:3px solid var(--tubo);outline-offset:2px}
.pin{display:inline-grid;place-items:center;flex:none;width:28px;height:28px;border-radius:50%;background:var(--casa);border:2px solid var(--ink);font-weight:700;font-size:1.05rem;line-height:1;color:var(--ink)}
.pin.big{width:40px;height:40px;font-size:1.5rem}
.chip{display:inline-block;font-size:.95rem;font-weight:600;line-height:1.25;padding:1px 9px;border-radius:4px;border:2px solid var(--ink);background:#fff}
.chip.bad{background:var(--truper-d);border-color:var(--truper-d);color:#fff}
.chip.p3{border-style:dashed}
.chip.dn{background:var(--agua);border-color:var(--agua);color:#fff}.chip.prg{background:var(--casa)}
.box.stat{border-left-width:10px;border-left-color:var(--casa)}.box.stat.dn{border-color:var(--agua)}
.box.stat h3,.box.stat h2{display:flex;flex-wrap:wrap;gap:8px;align-items:center}.box.stat h3 small,.box.stat h2 small{font:400 .95rem "Atkinson Hyperlegible",sans-serif;color:var(--mut)}
.box.stat h2{font-size:1.45rem;line-height:1.05;margin:0 0 6px;color:var(--ink)}
.box.stat .left{font-weight:700}
.now{list-style:none;padding:0;margin:0}.now li{display:grid;grid-template-columns:auto 1fr;gap:10px;align-items:start;margin:0;padding:8px 0;border-top:1px solid var(--rule)}.now li:first-child{border-top:0}.now .chip{margin-top:2px;white-space:nowrap}
.go{display:inline-block;margin:6px 0 2px;padding:9px 14px 10px;background:var(--casa);color:var(--ink);border:2px solid var(--ink);border-radius:5px;font:700 1.2rem/1.1 "Barlow Condensed","Arial Narrow",sans-serif;text-decoration:none}
.found{padding-left:20px}.found li{margin:8px 0}.found b{color:var(--agua)}
.gos{display:flex;flex-wrap:wrap;gap:8px;align-items:flex-start}.gos .go{margin:4px 0 0}
.jump{margin:16px 0 4px}.jump p{margin:0 0 6px;font-weight:700;color:var(--mut)}.jump ul{list-style:none;padding:0;margin:0;display:flex;flex-wrap:wrap;gap:6px}.jump li{margin:0}
.jump a{display:inline-block;padding:7px 11px 8px;border:2px solid var(--ink);border-radius:5px;background:var(--paper);color:var(--ink);text-decoration:none;font:700 1.15rem/1.1 "Barlow Condensed","Arial Narrow",sans-serif}
/* the household part of the start page: one home for each of these */
.sub{margin-top:34px;border-top:3px solid var(--agua);scroll-margin-top:10px}.sub>h2{margin-top:12px}
.box.alert[id]{scroll-margin-top:10px}
.role h3{color:var(--agua)}.role ul{margin:4px 0 0}.box.away{border-left:10px solid var(--casa)}
.call ol{margin:0;padding-left:26px}.call li{margin:7px 0}.call li::marker{font-weight:700;color:var(--truper-d)}
.rout td:first-child{width:40%}.rout .chip{margin-top:4px}
.log{list-style:none;padding:0;margin:10px 0;border-left:6px solid var(--agua)}.log>li{margin:0;padding:8px 0 8px 14px;border-top:1px solid var(--rule)}.log>li:first-child{border-top:0}
.log b{display:block;font:700 1.25rem/1.1 "Barlow Condensed","Arial Narrow",sans-serif;color:var(--agua)}.log ul{margin:4px 0 0;padding-left:20px;list-style:disc}.log ul li{margin:4px 0}
.side{margin:34px 0 0;padding-top:6px;border-top:6px solid var(--casa);scroll-margin-top:8px}.side>h3{font-size:1.75rem;color:var(--agua);margin-top:14px}
.jt .chip{margin-right:4px}
.chips{display:flex;flex-wrap:wrap;gap:6px;margin:6px 0 10px}
.box{background:var(--paper);border:2px solid var(--ink);border-radius:6px;padding:12px 14px;margin:14px 0}
.box h3{margin:0 0 6px}.box>p:last-child,.box>ul:last-child{margin-bottom:0}
.box.alert{border-color:var(--truper);border-left-width:10px}
.box.alert b:first-child,.box.alert h3{color:var(--truper-d)}
.box.donebox{border-color:var(--agua);border-left-width:10px}.box.donebox h3{color:var(--agua)}
.fig{background:var(--paper);border:2px solid var(--ink);border-radius:6px;padding:10px;margin:12px 0}
.fig>svg{width:calc(100% + 12px);margin:0 -6px}
figcaption,.cap{font-size:.95rem;color:var(--mut);margin-top:6px}
.keys{list-style:none;padding:0;margin:8px 0 0}
.keys li{display:grid;grid-template-columns:34px 1fr;gap:8px;padding:6px 0;border-top:1px solid var(--rule);align-items:start;margin:0}
ol,ul{padding-left:22px;margin:8px 0}li{margin:5px 0}
table{border-collapse:collapse;width:100%;background:var(--paper);border:2px solid var(--ink)}
th,td{text-align:left;padding:8px 10px;border-top:1px solid var(--rule);vertical-align:top}
tr:first-child th{border-top:0;background:var(--agua);color:#fff;font-weight:700}
/* drawing language */
.k{stroke:var(--ink);stroke-width:2.5;fill:none;stroke-linejoin:round;stroke-linecap:round}
.kt{stroke:var(--ink);stroke-width:1.5;fill:none;stroke-linecap:round}
.pv{fill:#fff;stroke:var(--ink);stroke-width:2.5;stroke-linejoin:round}
.wa{fill:var(--wat)}.so{fill:var(--tierra)}.ro{fill:var(--roca);stroke:var(--ink);stroke-width:2}.ye{fill:var(--casa);stroke:var(--ink);stroke-width:2.5}.or{fill:var(--truper)}.tk{fill:#2b3438}.ag{fill:var(--agua)}
.fl{stroke:var(--tubo);stroke-width:7;fill:none;stroke-linecap:round;stroke-linejoin:round}
.dr{stroke:var(--dry);stroke-width:7;fill:none;stroke-linecap:round;stroke-linejoin:round}
.po{stroke:var(--ink);stroke-width:11;fill:none;stroke-linecap:butt}.pi{stroke:#fff;stroke-width:6;fill:none;stroke-linecap:butt}
/* drawing labels: sizes are in drawing units. The drawings are 320 to 380 units wide and shrink with the phone, so below
   about 390 px the size grows as the screen narrows (19.5 units at 320 px), which keeps every label at 14 px or more on screen */
.pn circle{fill:var(--casa);stroke:var(--ink);stroke-width:2}.pn text{font:700 16px NARROW;fill:var(--ink);text-anchor:middle}
.lb{font:700 16px NARROW;fill:var(--ink)}
.lb,.pn text{font-size:max(16px,calc(37.6px - 5.67vw))}.pn.pl text{font-size:max(17px,calc(38.6px - 5.67vw))}
.seg{stroke:var(--tubo);stroke-width:8;fill:none;stroke-linecap:round;stroke-linejoin:round;transition:stroke .25s}
[data-mode=direct] .tout,[data-mode=tank] .byp{stroke:var(--dry)}
.vo{fill:var(--tubo);stroke:var(--ink);stroke-width:2}
[data-mode=direct] #v3,[data-mode=tank] #v2{fill:var(--truper)}
[data-mode=direct] .m-tank,[data-mode=tank] .m-direct{display:none}
.mode{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin-bottom:8px}
.mode button{font-size:1.2rem;font-weight:700;padding:10px 6px;border:2px solid var(--ink);border-radius:5px;background:#fff;color:var(--ink);cursor:pointer}
.mode button[aria-pressed=true]{background:var(--agua);color:#fff}
.modetxt{margin:8px 2px 2px;min-height:4.6em}
/* photos */
.zoom{all:unset;display:block;width:100%;cursor:zoom-in;position:relative;border-radius:4px;line-height:0;box-sizing:border-box}
.zoom img{width:100%;border:1px solid var(--rule)}
.zoom::after{content:"";position:absolute;right:5px;bottom:5px;width:26px;height:26px;border-radius:50%;background:var(--ink) url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='white' stroke-width='2.6' stroke-linecap='round'%3E%3Ccircle cx='10.5' cy='10.5' r='5.5'/%3E%3Cpath d='M15 15l5 5M8 10.5h5M10.5 8v5'/%3E%3C/svg%3E") center/16px no-repeat}
.phs{display:grid;gap:10px;grid-template-columns:1fr}.phs.n2{grid-template-columns:1fr 1fr}.phs .fig{margin:0}
.ph1 .zoom img{width:100%;height:240px;object-fit:cover}
.whyj{font-size:1.05rem}
/* start page */
.jobs{list-style:none;padding:0;margin:12px 0}.jobs li{margin:0 0 8px}
.jc{display:grid;grid-template-columns:40px 1fr;gap:12px;align-items:start;background:var(--paper);border:2px solid var(--ink);border-radius:6px;padding:10px 12px;text-decoration:none;color:var(--ink)}
.jt b{font:700 1.4rem/1.05 "Barlow Condensed","Arial Narrow",sans-serif;margin-right:8px;color:var(--agua)}
.jd{display:block;margin-top:3px}.prog{display:block;font-size:.95rem;color:var(--mut);margin-top:2px}
.tl{list-style:none;padding:0;margin:10px 0;border-left:6px solid var(--agua)}
.tl li{margin:0;padding:8px 0 8px 14px;border-top:1px solid var(--rule)}.tl li:first-child{border-top:0}
.tl b{display:block;font:700 1.25rem/1.1 "Barlow Condensed","Arial Narrow",sans-serif}
.tl li.bad b{color:var(--truper-d)}.tl li.ok b{color:var(--agua)}
.rules{padding-left:26px}.rules li{margin:8px 0}.rules b{color:var(--agua)}
/* gate */
.chk{list-style:none;padding:0;margin:0}
.chk li{margin:0;border-top:1px solid var(--rule)}.chk li:first-child{border-top:0}
.chk label{display:grid;grid-template-columns:34px 1fr;gap:10px;align-items:start;padding:9px 0;cursor:pointer}
input[type=checkbox]{appearance:none;flex:none;width:30px;height:30px;border:2.5px solid var(--ink);border-radius:5px;background:#fff;margin:0;cursor:pointer;display:grid;place-items:center}
input[type=checkbox]:checked{background:var(--agua)}
input[type=checkbox]:checked::after{content:"";width:8px;height:16px;border:solid #fff;border-width:0 4px 4px 0;transform:rotate(45deg) translate(-1px,-2px)}
/* parts */
.parts{list-style:none;padding:0;margin:8px 0;display:grid;grid-template-columns:repeat(auto-fill,minmax(102px,1fr));gap:8px}
.pt{margin:0;background:var(--paper);border:2px solid var(--ink);border-radius:6px;padding:6px;display:flex;flex-direction:column;gap:4px;align-items:flex-start}
.pt .zoom{width:100%}.pt img{aspect-ratio:1;object-fit:contain;background:#fff}
.pt .nm{font-size:.95rem;line-height:1.2;font-weight:700}.pt .qt{font-size:.95rem;color:var(--mut);line-height:1.2}.pt .chip{font-size:.95rem;padding:0 6px}
/* steps */
.steps{list-style:none;padding:0;margin:10px 0}
.stp{background:var(--paper);border:2px solid var(--ink);border-radius:6px;margin:0 0 12px;padding:0 12px 4px;scroll-margin-top:10px}
.sh{display:grid;grid-template-columns:28px 1fr auto;gap:10px;align-items:center;margin:0 -12px;padding:9px 12px;border-bottom:2px solid var(--ink);background:#eef3f1;border-radius:4px 4px 0 0}
.tick{display:flex;align-items:center;gap:6px;font-weight:600;font-size:.95rem;color:var(--mut);cursor:pointer}
.stp.done .sh{background:var(--agua);color:#fff}.stp.done .tick{color:#fff}.stp.done input[type=checkbox]{border-color:#fff}
.how{margin:10px 0}
.stp .fig{border-width:1px;border-color:var(--rule);padding:8px;margin:12px -6px}
.wy{margin:8px 0;display:grid;grid-template-columns:84px 1fr}
.wy dt,.wy dd{margin:0;padding:8px 0;border-top:1px solid var(--rule)}
.wy dt{font-weight:700;font-size:1.05rem;line-height:1.3;color:var(--mut);padding-right:8px}
.wy dt.ok{color:var(--agua)}.wy dt.warn{color:var(--truper-d)}
.wy dt.ok+dd{font-weight:700}
.cardt td:first-child{width:38%}.never{font-weight:700;color:var(--truper-d)}
.rec label{display:block;font-weight:700;margin-top:10px}.rec label:first-child{margin-top:0}
.rec input{width:100%;font:inherit;padding:8px 10px;border:2px solid var(--ink);border-radius:5px;background:#fff;color:var(--ink);margin-top:3px}
.rec output{display:block;font-weight:700;color:var(--agua);margin-top:3px}.rec output:empty{display:none}
.meas h3{color:var(--agua)}.meas .rec{border-top:1px solid var(--rule);padding-top:10px;margin-top:10px}
.note{background:var(--paper);border-left:6px solid var(--casa);padding:8px 12px;font-weight:700}
.pager{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin:26px 0 8px}
.pager a{display:block;text-align:center;font-weight:700;font-size:1.25rem;padding:11px 8px;border:2px solid var(--ink);border-radius:5px;text-decoration:none;color:var(--ink);background:#fff}
.pager a.nx{background:var(--casa)}
/* bottom tabs */
/* labels stay 14 px or more; a label too wide for its tab wraps to a second line rather than being cut */
.tabs{position:fixed;left:0;right:0;bottom:0;z-index:9;background:var(--agua);display:grid;grid-template-columns:repeat(6,minmax(0,1fr)) 46px}
.tab{color:#fff;text-decoration:none;text-align:center;font-size:1rem;font-weight:600;line-height:1.1;padding:7px 1px 9px;border-left:1px solid rgba(255,255,255,.25);display:grid;gap:2px;justify-items:center;align-content:start;overflow-wrap:anywhere;hyphens:manual;overflow:hidden}
.tab{font-family:NARROW}
.tab:first-child{border-left:0}
.tab i{font-style:normal;display:grid;place-items:center;width:22px;height:22px;border-radius:50%;border:2px solid rgba(255,255,255,.7);font-size:.95rem;line-height:1}
.tab[aria-current=page]{background:var(--casa);color:var(--ink)}.tab[aria-current=page] i{border-color:var(--ink)}
.tab.lg{border:0;border-left:1px solid rgba(255,255,255,.25);background:var(--ink);cursor:pointer;padding:6px 0 8px;font-size:.95rem;align-content:center}
.tab.lg span{padding:2px 7px;border-radius:3px;color:rgba(255,255,255,.65)}
html[data-l=en] .tab.lg span[data-l=en],html[data-l=es] .tab.lg span[data-l=es]{background:var(--casa);color:var(--ink)}
dialog{border:0;padding:0;background:#fff;border-radius:8px;max-width:min(94vw,860px);width:94vw;max-height:94vh;overflow:auto}
dialog::backdrop{background:rgba(16,36,43,.86)}
dialog img{width:100%;max-height:72vh;object-fit:contain;border-radius:0;background:#fff}
dialog .cap2{padding:10px 14px 14px}dialog .cap2 b{display:block;font:700 1.7rem/1.05 "Barlow Condensed",sans-serif}dialog .s [lang]{font-weight:700}
dialog .x{position:sticky;top:0;float:right;margin:8px;z-index:2;font:700 1.1rem "Barlow Condensed",sans-serif;padding:8px 14px;border:2px solid var(--ink);border-radius:5px;background:var(--casa);cursor:pointer}
@media (max-width:380px){.phs.n2{grid-template-columns:1fr}.tab{font-size:.875rem}.wy{grid-template-columns:72px 1fr}}
'''
# Barlow Condensed, then local condensed faces, so the tab labels and the drawing labels keep their width when the web
# font is not there (offline before the first visit, or blocked): Linux, Android, iPhone.
NARROW = '"Barlow Condensed","Arial Narrow","Liberation Sans Narrow","Roboto Condensed","sans-serif-condensed","Avenir Next Condensed",sans-serif'
CSS = CSS.replace('NARROW', NARROW)

JS = r'''
const PAGES=%s,TITLE=%s,SAY_EN=%s;
const $$=s=>[...document.querySelectorAll(s)],root=document.documentElement;
/* language: the shared head script (pagehead.py) picked it before the page drew, in the site's order (a ?lang= link, then the
   saved choice, then the phone), saved a ?lang= choice for the next pages and, once saved, took ?lang= off the address, and set
   <html data-l> */
function stored(){try{const s=localStorage.getItem('wsg_lang');return s==='es'||s==='en'?s:null}catch(e){return null}}
function store(l){try{localStorage.setItem('wsg_lang',l)}catch(e){}}
/* the address keeps a ?lang= only on a phone that cannot save the choice: there it follows a switch, so a reload keeps it */
function follow(l){try{if(/[?&]lang=/.test(location.search))history.replaceState(history.state,'',location.pathname+location.search.replace(/([?&])lang=[^&#]*/,'$1lang='+l)+location.hash)}catch(e){}}
let lang=root.dataset.l==='es'?'es':'en';
let zcur=null;
function setLang(l,save){lang=l==='es'?'es':'en';root.dataset.l=lang;root.lang=lang==='es'?'es-DO':'en';document.title=TITLE[lang];
 if(save){store(lang);follow(lang)}
 $$('.lang button').forEach(b=>b.setAttribute('aria-pressed',b.dataset.l===lang));
 $$('[data-al-en]').forEach(e=>e.setAttribute('aria-label',e.getAttribute('data-al-'+lang)));
 $$('img[data-alt-en]').forEach(i=>{i.alt=i.getAttribute('data-alt-'+lang)});
 prog();rates();if(zcur&&dlg.open)zfill(zcur);
 root.classList.remove('i18n-wait')}
$$('.lang button').forEach(b=>b.addEventListener('click',()=>setLang(b.dataset.l,true)));
document.querySelector('.lg').addEventListener('click',()=>setLang(lang==='es'?'en':'es',true));
/* back to this page from the cache, or a switch in another open tab: follow the saved choice */
addEventListener('pageshow',e=>{if(e.persisted){const s=stored();if(s)setLang(s,false)}});
addEventListener('storage',e=>{if(e.key==='wsg_lang'&&(e.newValue==='es'||e.newValue==='en'))setLang(e.newValue,false)});
/* one job on screen at a time; the address keeps the place. A section's anchor (#roles, #record...) opens its view and scrolls to it */
function show(scroll){const h=(location.hash||'').slice(1);let pg=PAGES.indexOf(h)>=0?h:'';
 if(!pg){const el=h&&document.getElementById(h),sec=el&&el.closest('.pg');pg=sec?sec.id:'start'}
 PAGES.forEach(p=>{document.getElementById(p).hidden=p!==pg});
 $$('a.tab').forEach(a=>{if(a.getAttribute('href')==='#'+pg)a.setAttribute('aria-current','page');else a.removeAttribute('aria-current')});
 if(scroll&&(h===pg||!h))window.scrollTo(0,0);
 else if(h&&h!==pg){const t=document.getElementById(h);if(t)t.scrollIntoView()}}
window.addEventListener('hashchange',()=>show(true));
/* fonts and photos arriving can move a section after the first scroll: land on it again, unless the reader has moved */
let moved=false;['wheel','touchstart','keydown','mousedown'].forEach(t=>addEventListener(t,()=>{moved=true},{passive:true,once:true}));
function settle(){const h=(location.hash||'').slice(1);if(moved||!h||PAGES.indexOf(h)>=0)return;const t=document.getElementById(h);if(t)t.scrollIntoView()}
/* ticks stay on this phone */
let st={};try{st=JSON.parse(localStorage.getItem('wsgw')||'{}')}catch(e){}
function prog(){$$('[data-prog]').forEach(e=>{const b=$$('input[data-step="'+e.dataset.prog+'"]'),n=b.filter(x=>x.checked).length;
 e.textContent=n?(lang==='es'?n+' de '+b.length+' pasos hechos':n+' of '+b.length+' steps done'):(lang==='es'?b.length+' pasos':b.length+' steps')})}
$$('input[data-k]').forEach(c=>{c.checked=(c.dataset.k in st)?!!st[c.dataset.k]:c.hasAttribute('data-def');const li=c.closest('.stp');if(li)li.classList.toggle('done',c.checked);
 c.addEventListener('change',()=>{st[c.dataset.k]=c.checked;if(li)li.classList.toggle('done',c.checked);try{localStorage.setItem('wsgw',JSON.stringify(st))}catch(e){}prog()})});
/* the record boxes stay on this phone; seconds turn into gallons per minute */
let rec={};try{rec=JSON.parse(localStorage.getItem('wsgw_rec')||'{}')}catch(e){}
function rates(){$$('.rec output[data-gal]').forEach(o=>{const i=document.getElementById(o.getAttribute('for')),s=parseFloat(i?i.value:'');
 if(!(s>0)){o.textContent='';return}const gal=+o.dataset.gal,g=gal*60/s,t=Math.round(s);
 o.textContent='= '+g.toFixed(g<10?1:0)+(lang==='es'?' galones por minuto':' gallons per minute')+(gal>1?' ('+Math.floor(t/60)+' min '+(t%%60)+' s)':'')})}
$$('.rec input').forEach(i=>{if(rec[i.id])i.value=rec[i.id];i.addEventListener('input',()=>{rec[i.id]=i.value;try{localStorage.setItem('wsgw_rec',JSON.stringify(rec))}catch(e){}rates()})});
const sch=document.getElementById('schem');
sch.querySelectorAll('.mode button').forEach(b=>b.addEventListener('click',()=>{sch.dataset.mode=b.dataset.m;sch.querySelectorAll('.mode button').forEach(x=>x.setAttribute('aria-pressed',x===b))}));
/* photo viewer: its picture is made on first use, so the page never carries an empty image */
const dlg=document.getElementById('lb'),dcap=dlg.querySelector('b'),dsub=dlg.querySelector('.s');let dimg=null;
/* the picture's alt and the caption follow the language; a part in English also shows its Spanish line for the store */
function zfill(z){const c=z.getAttribute('data-cap-'+lang)||'',s=z.getAttribute('data-sub-'+lang)||'',say=z.getAttribute('data-say');
 dimg.alt=c;dcap.textContent=c;dsub.textContent=s;
 if(say&&lang==='en'){const e=document.createElement('span');e.lang='es';e.textContent=say;dsub.append(SAY_EN+' ',e)}}
document.addEventListener('click',e=>{const z=e.target.closest('.zoom');if(!z)return;
 if(!dimg){dimg=document.createElement('img');dlg.insertBefore(dimg,dlg.querySelector('.cap2'))}
 zcur=z;dimg.removeAttribute('src');if(z.dataset.fw){dimg.width=+z.dataset.fw;dimg.height=+z.dataset.fh}dimg.src=z.dataset.full;zfill(z);
 if(dlg.showModal)dlg.showModal();else dlg.setAttribute('open','')});
dlg.addEventListener('click',e=>{if(e.target===dlg||e.target.closest('.x'))dlg.close()});
setLang(lang,false);show(false);
if(document.fonts&&document.fonts.ready)document.fonts.ready.then(settle);addEventListener('load',settle);
'''

def build():
    import json
    DR.validate()
    tabs = ''.join('<a class="tab" href="#%s"><i>%s</i><span>%s</span></a>' % (p, '&#9776;' if p == 'start' else ORDER.index(p), T(NAMES[p])) for p in ORDER)
    body = start_section() + ''.join(job_section(j) for j in JOBS)
    page = '''<!DOCTYPE html>
<html lang="en" data-l="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="color-scheme" content="light">
<title>%s</title>
<!--head--><!--/head-->
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Atkinson+Hyperlegible:wght@400;700&family=Barlow+Condensed:wght@600;700&display=swap" rel="stylesheet">
<style>
%s/*site*//*/site*/
</style>
</head>
<body>
<!--site--><!--/site-->
<main>
<div class="hero"><div class="wrap">
<h1>%s</h1>
<p class="lede">%s</p>
</div></div>
<div class="wrap">
%s
</div>
</main>
<dialog id="lb" %s><button type="button" class="x">%s</button><div class="cap2"><b></b><span class="s"></span></div></dialog>
<nav class="tabs" %s>%s<button type="button" class="tab lg" aria-label="EN ES: English / Español"><span data-l="en">EN</span> <span data-l="es">ES</span></button></nav>
<script>%s</script>
</body>
</html>
''' % (TITLE[0], CSS, T(H1), T(LEDE), body, AL(("Enlarged photo", "Foto agrandada")), T(("Close", "Cerrar")), AL(("Jobs", "Trabajos")), tabs,
       JS % (json.dumps(ORDER), json.dumps({'en': TITLE[0], 'es': TITLE[1]}, ensure_ascii=False), json.dumps(SAY_EN)))
    out = os.path.join(H, '..', 'work.html')
    import sitebar
    page = sitebar.inject(page, 'work')
    import pagehead
    page = pagehead.inject(page, 'work')
    open(out, 'w', encoding='utf-8').write(page)
    print('built work.html', len(page), 'bytes')

    # the gauge-mount drawing as a picture for the buy list (Spanish labels, to show at the counter)
    svg = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 360 200" width="900" height="500"><style>%s text{font:700 15px Arial,sans-serif;fill:#10242b}</style><rect width="360" height="200" fill="#fff"/><g transform="translate(-40,6)">%s'
           '<path class="kt" d="M200 106H232M194 82H232M207 34H232M146 150V176"/><text x="236" y="39">manómetro, rosca 1/4</text><text x="236" y="87">bushing de 1 a 1/4</text><text x="236" y="111">adaptador hembra 1"</text><text x="110" y="191">tee de 1"</text></g></svg>') % (
        ':root{--ink:#10242b;--casa:#f2b632;--roca:#a9b3b0;--tubo:#1e6fd9}.k{stroke:#10242b;stroke-width:2.5;fill:none;stroke-linecap:round;stroke-linejoin:round}.kt{stroke:#10242b;stroke-width:1.5;fill:none;stroke-linecap:round}.pv{fill:#fff;stroke:#10242b;stroke-width:2.5}.ro{fill:#a9b3b0;stroke:#10242b;stroke-width:2}.ye{fill:#f2b632;stroke:#10242b;stroke-width:2.5}.po{stroke:#10242b;stroke-width:11;fill:none}.pi{stroke:#fff;stroke-width:6;fill:none}', GAUGE_SVG.replace('<path class="k" style="stroke:#1e6fd9;stroke-width:3" d="M300 180H340M340 180l-9-6M340 180l-9 6"/>', ''))
    open('/tmp/gmt.svg', 'w', encoding='utf-8').write(svg)

if __name__ == '__main__':
    build()
