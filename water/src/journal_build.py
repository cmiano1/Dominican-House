#!/usr/bin/env python3
# Build ../journal.html ("Journal" / "Diario"), the story of the water work for the people the project lead shares
# progress with, from journal_content.py, with the job states, the next step and the day-by-day log of site_data.py.
#   python3 journal_build.py                                   build the page (build_all.py runs it before sw_build.py)
#   python3 journal_build.py --add-photo PHOTO.jpg NAME [--crop LEFT,TOP,RIGHT,BOTTOM]
#        put a photo for a day card in water/journal/NAME.jpg: upright, 800 px on its longest side, under about
#        150 KB, with no EXIF (so no GPS). The crop is in pixels of the original, before the resize.
#
# Built like the work guide and En la casa: both languages are in the HTML as <span class="l-en">/<span class="l-es">
# pairs and CSS shows the one in html[data-l]. The shared head (pagehead.py) picks the language before the page draws.
#
# What comes from where, so the pages agree:
#   - job names and step counts: work_content.py; job states and dates, the "next" line: site_data.py (JOBS, STATUS)
#   - the cards of the timeline: DAYS in journal_content.py, keyed by date. A day that is in site_data.py's LOG but
#     has no card here still shows, as a plain card with the log's lines, so the journal never misses a day.
#   - the next trip: NEXT in journal_content.py, while STATUS is not newer than NEXT['as_of']; after that, STATUS['next'].
#   - the climb in the stat tiles: FACTS['height'] in site_data.py.
# Photos under water/journal/ (and the route maps there) are not saved for offline use on the first visit: sw.js
# keeps them once they have been viewed (sw_build.py). Pictures already elsewhere under water/ can be reused freely.
import datetime, html, json, os, re, struct, sys
H = os.path.dirname(os.path.abspath(__file__))
WATER = os.path.dirname(H)
sys.path.insert(0, H)


# ---------------------------------------------------------------- photos for the cards
def add_photo(src, name, crop=None):
    """Copy a photo into water/journal/NAME.jpg for the site: upright, at most 800 px, about 150 KB, no EXIF."""
    from PIL import Image, ImageOps
    if not re.fullmatch(r'[a-z0-9_]+', name):
        sys.exit('journal_build: the name is lower case letters, digits and _ only, without .jpg: %r' % name)
    im = ImageOps.exif_transpose(Image.open(src))
    if crop:
        im = im.crop(crop)
    big = im.convert('RGB')
    os.makedirs(os.path.join(WATER, 'journal'), exist_ok=True)
    out = os.path.join(WATER, 'journal', name + '.jpg')
    # 800 px at quality 80 first; a busy picture (grass, leaves) steps the quality down, then the size
    for side, q in [(800, q) for q in (80, 76, 72, 68)] + [(720, 72), (640, 72), (640, 64)]:
        im = big.copy()
        im.thumbnail((side, side), Image.LANCZOS)
        im.save(out, 'JPEG', quality=q, optimize=True, progressive=True)   # no exif= : the EXIF block is not written
        if os.path.getsize(out) <= 150000:
            break
    data = open(out, 'rb').read()
    assert b'Exif' not in data, 'EXIF left in ' + out
    print('journal/%s.jpg: %d x %d, %d KB, quality %d, no EXIF' % (name, im.width, im.height, len(data) // 1024, q))


if __name__ == '__main__' and '--add-photo' in sys.argv:
    a = sys.argv[sys.argv.index('--add-photo') + 1:]
    if len(a) < 2:
        sys.exit('usage: python3 journal_build.py --add-photo PHOTO.jpg NAME [--crop LEFT,TOP,RIGHT,BOTTOM]')
    box = None
    if '--crop' in a:
        box = tuple(int(x) for x in a[a.index('--crop') + 1].split(','))
    add_photo(a[0], a[1], box)
    sys.exit(0)

import data_render as DR
import work_content as WC
from journal_content import *
SD = DR.SD
WJ = {j['id']: j for j in WC.JOBS}

EN_DAY = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
ES_DAY = ['lunes', 'martes', 'miércoles', 'jueves', 'viernes', 'sábado', 'domingo']
WORK = 'work.html'


def T(p):
    """Bilingual inline text: (English, Spanish)."""
    if isinstance(p, str):
        return p
    return '<span class="l-en">%s</span><span class="l-es" lang="es">%s</span>' % p


def E(s):
    return html.escape(s, True)


def AL(p):
    """aria-label in English, with both languages kept for the script to swap."""
    return 'aria-label="%s" data-al-en="%s" data-al-es="%s"' % (E(p[0]), E(p[0]), E(p[1]))


def exists(rel):
    return os.path.isfile(os.path.join(WATER, rel))


_SIZES = {}


def imgsize(rel):
    """Pixel size (width, height) of a JPEG or PNG under water/, read from the file header."""
    if rel in _SIZES:
        return _SIZES[rel]
    d = open(os.path.join(WATER, rel), 'rb').read()
    wh = None
    if d[:8] == b'\x89PNG\r\n\x1a\n':
        wh = struct.unpack('>II', d[16:24])
    elif d[:2] == b'\xff\xd8':
        i = 2
        while i + 9 < len(d):
            if d[i] != 0xFF:
                i += 1
                continue
            m = d[i + 1]
            if m == 0xFF or m == 0x01 or 0xD0 <= m <= 0xD8:
                i += 1 if m == 0xFF else 2
                continue
            if m in (0xC0, 0xC1, 0xC2, 0xC3, 0xC5, 0xC6, 0xC7, 0xC9, 0xCA, 0xCB, 0xCD, 0xCE, 0xCF):
                h, w = struct.unpack('>HH', d[i + 5:i + 9])
                wh = (w, h)
                break
            i += 2 + struct.unpack('>H', d[i + 2:i + 4])[0]
    assert wh, 'no size found for ' + rel
    _SIZES[rel] = wh
    return wh


# ---------------------------------------------------------------- dates
def dates(v):
    """A day 'YYYY-MM-DD' or a tuple of days -> a tuple of days, in order."""
    return tuple(sorted(v)) if isinstance(v, (tuple, list)) else (v,)


def ymd(iso):
    return datetime.date(*(int(x) for x in iso.split('-')))


def short_days(ds):
    """('2026-12-02', '2026-12-03') -> ('Dec 2 and 3', '2 y 3 de dic.'), without the year."""
    ds = dates(ds)
    if len({d[:7] for d in ds}) == 1:
        m = int(ds[0][5:7])
        n = [str(int(d[8:])) for d in ds]
        return ('%s %s' % (DR.EN_MON[m - 1], DR.join(n, 'and')), '%s de %s' % (DR.join(n, 'y'), DR.ES_MON[m - 1]))
    p = [DR.day(d) for d in ds]
    return (DR.join([a for a, b in p], 'and'), DR.join([b for a, b in p], 'y'))


def axis_day(iso):
    d = ymd(iso)
    return ('%s %d' % (DR.EN_MON[d.month - 1], d.day), '%d %s' % (d.day, DR.ES_MON[d.month - 1]))


def minutes(m, about=False):
    t = '%d h %d min' % divmod(m, 60) if m >= 60 else '%d min' % m
    return ('about ' + t, 'como ' + t) if about else (t, t)


def plural(n, one, many):
    return one if n == 1 else many


def stop(s):
    """End a sentence with a period, unless it already ends with one ("4 de dic.")."""
    return s if s.endswith('.') else s + '.'


# ---------------------------------------------------------------- the entries of the timeline
def entries():
    """The cards, newest first: every day of DAYS, then every day of site_data.LOG that no card covers."""
    out, covered = [], set()
    for d in DAYS:
        ds = dates(d['date'])
        covered |= set(ds)
        out.append(dict(d, dates=ds, rich=True))
    for when, items in SD.LOG:
        ds = dates(when)
        if covered & set(ds):
            continue
        out.append(dict(date=when, dates=ds, items=items, rich=False))
    out.sort(key=lambda e: e['dates'][-1], reverse=True)
    for e in out:
        for k in ('found', 'done', 'chips', 'photos', 'story'):
            e.setdefault(k, [])
    return out


def all_dates(ents):
    return sorted({d for e in ents for d in e['dates']})


def anchor(e):
    return 'd-' + e['dates'][0]


# ---------------------------------------------------------------- links to the work guide
_WORKHTML = []


def work_link(*cands):
    """'work.html#a' for the first anchor that the built work guide has; the job page or the guide's top otherwise."""
    if not _WORKHTML:
        p = os.path.join(WATER, WORK)
        _WORKHTML.append(open(p, encoding='utf-8').read() if os.path.exists(p) else '')
    for a in cands:
        if a and ('id="%s"' % a) in _WORKHTML[0]:
            return WORK + '#' + a
    print('journal: work.html has none of the anchors %s; the link goes to the top of the work guide' % ', '.join(c for c in cands if c))
    return WORK


def job_name(jid):
    """('The leak', 'El bote de agua'), from the work guide's title."""
    t = WJ[jid]['title']
    return (t[0].split(': ', 1)[1], t[1].split(': ', 1)[1])


def job_line(jid):
    """('Job 1, the leak', 'Trabajo 1, el bote de agua')"""
    n, s = WJ[jid]['n'], WJ[jid]['short']
    return ('Job %d, %s' % (n, s[0]), 'Trabajo %d, %s' % (n, s[1]))


def chip(cls, p):
    return '<span class="chip %s">%s</span>' % (cls, T(p))


def jobchip(jid):
    return chip(DR.job_class(jid), DR.job_tag(jid))


def next_line(status_wins_tie=True):
    """(when, what, link, own) of the next step. STATUS['next'] when STATUS is newer than NEXT['as_of'] (or as new, for
    the to-do card, so it says what the work guide says); else NEXT, the journal's own plan for the next trip (own=True)."""
    nxt = SD.STATUS.get('next')
    newer = SD.STATUS['date'] >= NEXT['as_of'] if status_wins_tie else SD.STATUS['date'] > NEXT['as_of']
    if nxt and newer:
        lk = nxt.get('link')
        return nxt['when'], nxt['what'], (work_link(lk[0]), lk[1]) if lk else None, False
    lk = NEXT.get('link')
    return NEXT['when'], NEXT['lead'], (work_link(lk[0], lk[1]), lk[2]) if lk else None, True


# ---------------------------------------------------------------- hero: what this page is, and the numbers
def stat_tiles(ents):
    alld = all_dates(ents)
    walks = sorted(WALKS.items())
    mins = sum(w['minutes'] for _, w in walks)
    photos = sum(w['photos'] for _, w in walks)
    fixed = [p for p in PROBLEMS if p['status'] == 'fixed']
    leaks = [p for p in fixed if p.get('leak')]
    first, last = DR.day(alld[0]), DR.day(alld[-1])
    hrs = mins / 60.0
    hv = '%d h' % round(hrs) if abs(hrs - round(hrs)) < 0.26 else ('%.1f h' % (round(hrs * 2) / 2))
    ft = SD.FACTS['height']['value']
    m = [int(round(int(x.replace(',', '')) * 0.3048 / 5.0) * 5) for x in ft]
    tiles = [
        ((str(len(alld)),) * 2, ("days of work", "días de trabajo"), ("%s to %s" % (first[0], last[0]), "del %s al %s" % (first[1], last[1])), ''),
        ((str(len(leaks)),) * 2, ("leaks closed", "botes cerrados"),
         (DR.join(['%s on %s' % (p['short'][0], DR.day(p['on'])[0]) for p in leaks], 'and'),
          DR.join(['%s el %s' % (p['short'][1], DR.day(p['on'])[1]) for p in leaks], 'y')), 'good'),
        ((hv, hv), ("tracked with GPS", "grabadas con GPS"),
         (DR.join(['%s on %s' % (minutes(w['minutes'])[0], DR.day(d)[0]) for d, w in walks], 'and'),
          DR.join(['%s el %s' % (minutes(w['minutes'])[1], DR.day(d)[1]) for d, w in walks], 'y')), ''),
        ((str(photos),) * 2, ("photos logged in SW Maps", "fotos guardadas en SW Maps"),
         (DR.join(['%d on %s' % (w['photos'], DR.day(d)[0]) for d, w in walks], 'and') +
          ''.join(', plus %d with the camera on %s' % (w['camera'], DR.day(d)[0]) for d, w in walks if w.get('camera')),
          DR.join(['%d el %s' % (w['photos'], DR.day(d)[1]) for d, w in walks], 'y') +
          ''.join(', y %d más con la cámara el %s' % (w['camera'], DR.day(d)[1]) for d, w in walks if w.get('camera'))), ''),
        ((str(len(STORE_TRIPS)),) * 2, ("trips to the ferretería", "viajes a la ferretería"), short_days(STORE_TRIPS), ''),
        ((str(len(PROBLEMS)),) * 2, ("problems found along the way", "problemas encontrados en el camino"),
         ("%d fixed so far" % len(fixed), "%d %s" % (len(fixed), plural(len(fixed), "ya resuelto", "ya resueltos"))), 'found'),
        (("%s to %s ft" % ft, "%s a %s pies" % ft), ("climb from the house to the intake", "de subida, de la casa a la toma"),
         ("%d to %d m" % tuple(m), "%d a %d m" % tuple(m)), ''),
        (ROUND_TRIP[0], ("round trip on foot", "ida y vuelta a pie"), ROUND_TRIP[1], ''),
    ]
    li = []
    for v, label, sub, cls in tiles:
        c = ' '.join(x for x in (cls, 'long' if len(v[0]) > 6 or len(v[1]) > 6 else '') if x)
        li.append('<li%s><b>%s</b><span>%s</span><small>%s</small></li>' % (' class="%s"' % c if c else '', T(v), T(label), T(sub)))
    return '<ul class="stats" %s>%s</ul>' % (AL(GLANCE), ''.join(li))


def hero(ents):
    e = ents[0]
    title = (': ' + e['title'][0], ': ' + e['title'][1]) if e.get('title') else ('', '')
    when = DR.days(e['date'])
    return ('<div class="hero"><div class="wrap"><h1>%s</h1><p class="lede">%s</p>'
            '<p class="latest"><span class="k">%s</span> <a href="#%s"><time datetime="%s">%s</time>%s</a></p>%s</div></div>') % (
        T(H1), T(LEDE), T(LATEST), anchor(e), e['dates'][-1], T(when), T(title), stat_tiles(ents))


# ---------------------------------------------------------------- needed, done, still to do
def tank(f, done):
    """A small tank, filled to f (0 to 1). Decorative: the words next to it say the same."""
    top, hgt = 12.0, 44.0
    o = ['<svg class="tank" viewBox="0 0 48 60" aria-hidden="true" focusable="false">',
         '<rect class="tk-lid" x="15" y="3" width="18" height="7" rx="2"/>',
         '<rect class="tk-body%s" x="4" y="9" width="40" height="49" rx="7"/>' % (' empty' if f <= 0 else '')]
    if f > 0:
        y = top + hgt * (1 - f)
        o.append('<rect class="tk-water" x="7" y="%.1f" width="34" height="%.1f" rx="4"/>' % (y, top + hgt - y))
        o.append('<path class="tk-line" d="M7 %.1fH41"/>' % y)
    if done:
        o.append('<path class="tk-tick" d="M15 35l7 7 12-14"/>')
    o.append('</svg>')
    return ''.join(o)


def progress():
    """Phase 1 as five small tanks: a done job full, a started job filled to the share of its steps done."""
    lis, n = [], {'done': 0, 'started': 0, 'next': 0, 'to do': 0}
    for jid in DR.JOB_IDS:
        j, w = SD.JOBS[jid], WJ[jid]
        st = j['state']
        n[st] += 1
        extra = ''
        if st == 'done':
            f = 1.0
        elif st == 'started':
            k, tot = len(j.get('steps', [])), len(w.get('steps', []))
            f = min(max(k / float(tot), 0.12), 0.88) if tot else 0.5
            if tot:
                extra = '<small>%s</small>' % T(('%d of %d steps' % (k, tot), '%d de %d pasos' % (k, tot)))
        else:
            f = 0.0
        lis.append('<li class="st-%s"><a href="%s"><span class="tw">%s<span class="pin">%d</span></span><span class="jn">%s</span></a>%s%s</li>' % (
            st.replace(' ', ''), work_link(jid), tank(f, st == 'done'), w['n'], T(w['tab']), jobchip(jid), extra))
    parts_en, parts_es = ['%d of 5 jobs done' % n['done']], ['%d %s de 5' % (n['done'], plural(n['done'], 'trabajo hecho', 'trabajos hechos'))]
    if n['started']:
        parts_en.append('%d started' % n['started'])
        parts_es.append('%d %s' % (n['started'], plural(n['started'], 'empezado', 'empezados')))
    if n['next']:
        parts_en.append('%d next' % n['next'])
        parts_es.append('%d para lo próximo' % n['next'])
    if n['to do']:
        parts_en.append('%d not started' % n['to do'])
        parts_es.append('%d sin empezar' % n['to do'])
    cap = ('Phase 1: %s.' % DR.join(parts_en, 'and'), 'Fase 1: %s.' % DR.join(parts_es, 'y'))
    return ('<figure class="prog"><h3>%s</h3><ol class="tanks">%s</ol><figcaption>%s %s</figcaption></figure>') % (
        T(PROG_H), ''.join(lis), T(cap), T(PROG_NOTE))


def item(title, chips='', note=None, href=None):
    t = '<a href="%s">%s</a>' % (href, T(title)) if href else T(title)
    return '<li><p class="it"><b>%s</b>%s</p>%s</li>' % (t, chips, '<p class="nt">%s</p>' % T(note) if note else '')


def needed_card():
    rows = ''.join('<li><span class="pin">%d</span><span><b>%s</b> %s</span></li>' % (
        WJ[jid]['n'], T(job_name(jid)), T(NEEDED_WHY[jid])) for jid in DR.JOB_IDS)
    added = [p for p in PROBLEMS if p.get('added')]
    o = ['<div class="card need"><h3>%s</h3><p class="cl">%s</p><ol class="jl">%s</ol>' % (T(H_NEEDED), T(NEEDED_LEDE), rows)]
    o.append('<p class="rule"><a href="casa.html#regla">%s</a></p>' % T(NEEDED_RULE))
    if added:
        o.append('<p class="cl"><b>%s</b></p><ul class="il">%s</ul>' % (T(NEEDED_ADDED), ''.join(
            item(p['added'], chip('fnd', ('found %s' % DR.day(p['found'])[0], 'apareció el %s' % DR.day(p['found'])[1]))) for p in added)))
    o.append('</div>')
    return ''.join(o)


def done_card():
    rows = []
    for jid in DR.JOB_IDS:
        j = SD.JOBS[jid]
        if j['state'] in ('done', 'started'):
            rows.append(item(job_line(jid), jobchip(jid), j.get('note'), work_link(jid)))
    for d, t in DONE_MORE:
        rows.append(item(t, chip('dt', DR.day(d))))
    return '<div class="card done"><h3>%s</h3><ul class="il">%s</ul></div>' % (T(H_DONE), ''.join(rows))


def todo_card():
    when, what, link, _ = next_line()
    rows = [item(what, chip('bad', when), None, link[0] if link else None)]
    for jid in DR.JOB_IDS:
        if SD.JOBS[jid]['state'] != 'done':
            rows.append(item(job_line(jid), jobchip(jid), None, work_link(jid)))
    for t, href in TODO_MORE:
        rows.append(item(t, '', None, work_link(*href) if isinstance(href, tuple) else href))
    return '<div class="card todo"><h3>%s</h3><ul class="il">%s</ul></div>' % (T(H_TODO), ''.join(rows))


def where_section():
    return '<section id="where"><h2>%s</h2>%s<div class="ndt">%s%s%s</div></section>' % (
        T(H_WHERE), progress(), needed_card(), done_card(), todo_card())


# ---------------------------------------------------------------- found along the way
DOTS, AXIS = set(), set()
STATUS_CHIP = {'fixed': 'dn', 'next': 'bad', 'watch': 'p3'}


def found_section(ents):
    alld = all_dates(ents)
    a = ymd(min(p['found'] for p in PROBLEMS))
    z = ymd(max([alld[-1]] + [p['on'] for p in PROBLEMS if p.get('on')]))
    AXIS.add(((z - a).days + 1))
    days = [(a + datetime.timedelta(i)).isoformat() for i in range((z - a).days + 1)]
    n = len(days)
    x = lambda iso: (days.index(iso) + 0.5) * 100.0 / n
    events = {p['found'] for p in PROBLEMS} | {p['on'] for p in PROBLEMS if p.get('on')}
    labels = ''.join('<span>%s</span>' % (T(axis_day(d)) if n <= 7 or d in events else '') for d in days)
    rows = []
    for p in PROBLEMS:
        st = p['status']
        x0 = x(p['found'])
        g = ['<svg class="trk" viewBox="0 0 100 20" preserveAspectRatio="none" aria-hidden="true" focusable="false">']
        g += ['<path class="tk-day" d="M%.2f 4V16"/>' % x(d) for d in days]
        if st == 'fixed':
            x1 = x(p['on'])
            g.append('<path class="seg fixed" d="M%.2f 10H%.2f"/>' % (x0, x1))
        else:
            g.append('<path class="seg open" d="M%.2f 10H99"/>' % x0)
        g.append('</svg>')
        DOTS.add(int(round(x0)))
        dots = '<span class="dot f" data-x="%d"></span>' % round(x0)
        if st == 'fixed':
            DOTS.add(int(round(x(p['on']))))
            dots += '<span class="dot x" data-x="%d"></span>' % round(x(p['on']))
        when = (stop('Found %s' % DR.day(p['found'])[0]), stop('Apareció el %s' % DR.day(p['found'])[1]))
        if st == 'fixed':
            k = (ymd(p['on']) - ymd(p['found'])).days
            when = ('%s Fixed %s, %d %s later.' % (when[0], DR.day(p['on'])[0], k, plural(k, 'day', 'days')),
                    '%s Resuelto el %s, %d %s después.' % (when[1], DR.day(p['on'])[1], k, plural(k, 'día', 'días')))
        tag = STATUS_WORD[st] if st != 'fixed' else ('fixed %s' % DR.day(p['on'])[0], 'resuelto el %s' % DR.day(p['on'])[1])
        rows.append('<li class="lc-%s"><p class="it"><b>%s</b>%s</p><div class="lane">%s%s</div><p class="nt">%s %s</p></li>' % (
            st, T(p['what']), chip(STATUS_CHIP[st], tag), ''.join(g), dots, T(when), T(p['how'])))
    fixed = sum(1 for p in PROBLEMS if p['status'] == 'fixed')
    summ = ('%d found, %d fixed so far.' % (len(PROBLEMS), fixed), '%d encontrados, %d ya %s.' % (len(PROBLEMS), fixed, plural(fixed, 'resuelto', 'resueltos')))
    key = ('<p class="lc-key" aria-hidden="true"><span><i class="dot f"></i>%s</span><span><i class="dot x"></i>%s</span><span><i class="bar open"></i>%s</span></p>' % (
        T(KEY_FOUND), T(KEY_FIXED), T(KEY_OPEN)))
    return ('<section id="found"><h2>%s</h2><p>%s <b>%s</b></p><div class="lc lc-n%d">%s<div class="axis" aria-hidden="true">%s</div><ol class="lcl">%s</ol></div></section>') % (
        T(H_FOUND), T(FOUND_LEDE), T(summ), n, key, labels, ''.join(rows))


# ---------------------------------------------------------------- the cards of the timeline
def walk_chips(d):
    w = WALKS.get(d)
    if not w:
        return []
    out = [(minutes(w['minutes']), L_TRACKED), ((str(w['photos']),) * 2, L_PHOTOS)]
    if w.get('camera'):
        out.append(((str(w['camera']),) * 2, L_CAMERA))
    if w.get('videos') == 1 and w.get('video_s'):
        of = w.get('video_of', ('', ''))
        out.append((('%d s' % w['video_s'],) * 2, (('video ' + of[0]).strip(), ('de video ' + of[1]).strip())))
    elif w.get('videos'):
        out.append(((str(w['videos']),) * 2, (plural(w['videos'], "short video", "short videos"), plural(w['videos'], "videíto", "videítos"))))
    return out


def effort(d):
    """Where a tracked walk's time went: the stops where the work was done, and the rest of the walk."""
    w = WALKS.get(d)
    if not w:
        return ''
    tot, x, segs, keys = w['minutes'], 0.0, [], []
    for i, s in enumerate(w['stops']):
        m, what = s[0], s[1]
        segs.append('<rect class="s%d" x="%.2f" y="0" width="%.2f" height="10"/>' % (i, x, 100.0 * m / tot))
        x += 100.0 * m / tot
        t = minutes(m, len(s) > 2 and s[2])
        keys.append(('s%d' % i, ('%s %s' % (t[0], what[0]), '%s %s' % (t[1], what[1]))))
    keys.append(('rest', L_REST))
    tm = minutes(tot)
    return ('<div class="eff"><p class="lbl">%s</p><svg class="effbar" viewBox="0 0 100 10" preserveAspectRatio="none" aria-hidden="true" focusable="false">'
            '<rect class="rest" x="0" y="0" width="100" height="10"/>%s</svg><ul class="effkey">%s</ul></div>') % (
        T((L_TIME[0] % tm[0], L_TIME[1] % tm[1])), ''.join(segs),
        ''.join('<li><i class="%s"></i>%s</li>' % (c, T(t)) for c, t in keys))


PLACEHOLDER = 'data:image/svg+xml,%3Csvg xmlns=%22http://www.w3.org/2000/svg%22/%3E'
PICK_JS = '<script>(function(i){i.src=i.getAttribute("data-"+(/^es/i.test(document.documentElement.lang)?"es":"en"))})(document.currentScript.previousElementSibling)</script>'


def picture(src, alt, cls='', lazy=True, src_es=None):
    """An <img> with its real size. With a Spanish version, a tiny script picks the file of the language at load (as
    on the plan page), and the page script swaps it with the language; the other file is never downloaded."""
    w, h = imgsize(src)
    c = ' class="%s"' % cls if cls else ''
    a = 'alt="%s" data-alt-en="%s" data-alt-es="%s"' % (E(alt[0]), E(alt[0]), E(alt[1]))
    ld = ' loading="lazy" decoding="async"' if lazy else ''
    if src_es:
        return '<img src="%s" data-en="%s" data-es="%s"%s width="%d" height="%d" %s%s>%s' % (PLACEHOLDER, src, src_es, c, w, h, a, ld, PICK_JS)
    return '<img src="%s"%s width="%d" height="%d" %s%s>' % (src, c, w, h, a, ld)


def zoom(src, cap, sub, inner, src_es=None):
    w, h = imgsize(src)
    full = 'data-full="%s"' % src + (' data-full-es="%s"' % src_es if src_es else '')
    return ('<button type="button" class="zoom" %s data-fw="%d" data-fh="%d" data-cap-en="%s" data-cap-es="%s" data-sub-en="%s" data-sub-es="%s">%s</button>') % (
        full, w, h, E(cap[0]), E(cap[1]), E(sub[0]), E(sub[1]), inner)


POS = {}


def photos(e):
    tiles = []
    for src, cap, sub, opt in e['photos']:
        if not exists(src):
            print('journal: %s is not there; left out of the card of %s' % (src, e['dates'][0]))
            continue
        cls = ''
        if opt.get('pos'):
            cls = 'op-' + re.sub(r'[^0-9]+', '-', opt['pos']).strip('-')
            POS[cls] = opt['pos']
        tiles.append('<figure class="ph%s">%s<figcaption><b>%s</b> %s</figcaption></figure>' % (
            ' wide' if opt.get('wide') else '', zoom(src, cap, sub, picture(src, cap, cls)), T(cap), T(sub)))
    if not tiles:
        return ''
    return '<div class="phs n%d">%s</div>' % (len(tiles), ''.join(tiles))


def map_figure(e):
    m = e.get('map')
    if not m:
        return ''
    en, es = m if isinstance(m, tuple) else (m + '.jpg', m + '_es.jpg')
    if not exists(en):
        print('journal: no %s yet; the card of %s shows no map' % (en, e['dates'][0]))
        return ''
    es = es if es and es != en and exists(es) else None
    d = short_days(e['dates'])
    cap, sub = e.get('map_cap') or (("The route walked on %s" % d[0], "El recorrido del %s" % d[1]),
                                    ("Drawn from the GPS track of the walk.", "Dibujado con el recorrido de GPS de la subida."))
    return '<figure class="fig map">%s<figcaption><b>%s</b> %s</figcaption></figure>' % (zoom(en, cap, sub, picture(en, cap, src_es=es), es), T(cap), T(sub))


def day_card(e, number):
    ds, aid = e['dates'], anchor(e)
    wd = [ymd(d).weekday() for d in ds]
    nums = [str(number[d]) for d in ds]
    meta = ('%s, %s %s' % (DR.join([EN_DAY[i] for i in wd], 'and'), plural(len(ds), 'work day', 'work days'), DR.join(nums, 'and')),
            '%s, %s %s' % (DR.join([ES_DAY[i] for i in wd], 'y'), plural(len(ds), 'día de trabajo', 'días de trabajo'), DR.join(nums, 'y')))
    o = ['<li class="day%s" id="%s"><article aria-labelledby="%s-t">' % ('' if e['rich'] else ' plain', aid, aid)]
    o.append('<p class="when"><time datetime="%s">%s</time> <span class="wd">%s</span></p>' % (ds[0], T(DR.days(e['date'])), T(meta)))
    o.append('<h3 id="%s-t">%s</h3>' % (aid, T(e['title'] if e['rich'] else L_FROM_LOG)))
    chips = []
    for d in ds:
        chips += walk_chips(d)
    chips += e['chips']
    if chips:
        o.append('<ul class="dat">%s</ul>' % ''.join('<li><b>%s</b> %s</li>' % (T(v), T(l)) for v, l in chips))
    if e['rich']:
        o.append(''.join('<p>%s</p>' % T(s) for s in e['story']))
    else:
        o.append('<ul class="logl">%s</ul>' % ''.join('<li>%s</li>' % T(x) for x in e['items']))
    if e['found']:
        o.append('<div class="fnd"><p class="lbl">%s</p><ul>%s</ul></div>' % (T(L_FOUND), ''.join('<li>%s</li>' % T(x) for x in e['found'])))
    if e['done']:
        o.append('<div class="dne"><p class="lbl">%s</p><ul>%s</ul></div>' % (T(L_DONE), ''.join('<li>%s</li>' % T(x) for x in e['done'])))
    for d in ds:
        o.append(effort(d))
    o.append(map_figure(e))
    o.append(photos(e))
    o.append('</article></li>')
    return ''.join(o)


def diary_section(ents):
    number = {d: i + 1 for i, d in enumerate(all_dates(ents))}
    return '<section id="diary"><h2>%s</h2><p class="cap">%s</p><ol class="days">%s</ol></section>' % (
        T(H_DIARY), T(DIARY_LEDE), ''.join(day_card(e, number) for e in ents))


# ---------------------------------------------------------------- what's next
def next_section():
    when, what, link, own = next_line(status_wins_tie=False)
    o = ['<section id="next"><h2>%s</h2><div class="box nxt"><p class="it"><b>%s</b>%s</p>' % (T(H_NEXT), T(what), chip('bad', when))]
    if own:
        o.append('<ol class="steps">%s</ol>' % ''.join('<li>%s</li>' % T(s) for s in NEXT['steps']))
        o.append('<p class="cap">%s</p>' % T((stop('As planned on %s' % DR.day(NEXT['as_of'])[0]), stop('Según lo planeado el %s' % DR.day(NEXT['as_of'])[1]))))
    if link:
        o.append('<p><a class="go" href="%s">%s &rarr;</a></p>' % (link[0], T(link[1])))
    o.append('</div>')
    rest = [jid for jid in DR.JOB_IDS if SD.JOBS[jid]['state'] != 'done']
    if rest:
        o.append('<p>%s</p><ol class="rest">%s</ol>' % (T(AFTER), ''.join(
            '<li><a href="%s"><span class="pin">%d</span><span><b>%s</b> %s</span></a></li>' % (
                work_link(jid), WJ[jid]['n'], T(job_name(jid)), jobchip(jid)) for jid in rest)))
    o.append('</section>')
    return ''.join(o)


def tabs():
    links = ''.join('<a class="tab" href="#%s">%s</a>' % (sid, T(label)) for sid, label in TABS)
    return ('<nav class="tabs" %s>%s<button type="button" class="tab lg" aria-label="EN ES: English / Español">'
            '<span data-l="en">EN</span> <span data-l="es">ES</span></button></nav>') % (AL(TABS_NAV), links)


# ---------------------------------------------------------------- style
COND = '"Barlow Condensed","Arial Narrow","Liberation Sans Narrow","Roboto Condensed","sans-serif-condensed","Avenir Next Condensed",sans-serif'
BODY = '"Atkinson Hyperlegible",system-ui,sans-serif'
CSS = r''':root{--cal:#f4f7f3;--paper:#fff;--ink:#10242b;--agua:#0e4f5c;--tubo:#1e6fd9;--tubo-d:#1b66cc;--wat:#bfe0f5;--casa:#f2b632;--truper:#d9480f;--truper-d:#c2410c;--rule:#c9d3d1;--mut:#44565d;--dn:#e3f0ee;--fd:#fef1ea;color-scheme:light}
/* the site's field-guide look: heavy ink lines, one yellow, orange for trouble, teal for done; a column for one hand */
*{box-sizing:border-box}
body{margin:0;background:var(--cal);color:var(--ink);font:17px/1.55 BODY;padding-bottom:88px}
html[data-l=en] .l-es,html[data-l=es] .l-en{display:none!important}
.wrap{max-width:720px;margin:0 auto;padding:0 16px}
h1,h2,h3,.pin,.chip,.tab,.go,.lbl,.stats b,.dat b,.when,.axis,.tanks .jn{font-family:COND}
h1{font-size:2.3rem;line-height:.98;margin:0;color:var(--agua);font-weight:700;text-wrap:balance}
h2{font-size:2.1rem;line-height:1;margin:34px 0 10px;color:var(--agua);font-weight:700;text-wrap:balance}
h3{font-size:1.45rem;line-height:1.1;margin:0 0 6px;font-weight:700;text-wrap:balance}
p{margin:8px 0}a{color:var(--tubo-d)}
img{max-width:100%;height:auto;display:block}
svg{display:block}
section{scroll-margin-top:10px}
:focus-visible{outline:3px solid var(--tubo);outline-offset:2px}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
.hero{background:var(--paper);border-bottom:3px solid var(--agua);padding:16px 0 18px}
.lede{color:var(--mut);margin:8px 0 0}
.cap{font-size:.95rem;color:var(--mut)}
.latest{margin:10px 0 0;font-weight:700}.latest .k{color:var(--mut)}.latest time{white-space:nowrap}
.pin{display:inline-grid;place-items:center;flex:none;width:28px;height:28px;border-radius:50%;background:var(--casa);border:2px solid var(--ink);font-weight:700;font-size:1.05rem;line-height:1;color:var(--ink)}
.chip{display:inline-block;font-size:.95rem;font-weight:600;line-height:1.25;padding:1px 8px;border-radius:4px;border:2px solid var(--ink);background:#fff;color:var(--ink);white-space:nowrap}
.chip.bad,.chip.fnd{background:var(--truper-d);border-color:var(--truper-d);color:#fff}
.chip.p3{border-style:dashed}.chip.dn{background:var(--agua);border-color:var(--agua);color:#fff}.chip.prg{background:var(--casa)}
.chip.dt{border-color:var(--rule);color:var(--mut)}
/* at a glance */
.stats{list-style:none;padding:0;margin:14px 0 0;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:8px}
.stats li{margin:0;background:var(--cal);border:2px solid var(--ink);border-radius:6px;padding:8px 10px 9px;display:flex;flex-direction:column;min-width:0}
.stats b{font-size:2.3rem;line-height:1;font-weight:700;color:var(--agua)}
.stats li.long b{font-size:1.65rem;line-height:1.05}
.stats span{font-weight:700;line-height:1.2;margin-top:3px}
.stats small{font-size:.95rem;line-height:1.3;color:var(--mut);margin-top:3px}
.stats li.good{border-color:var(--agua);box-shadow:inset 0 5px 0 var(--agua)}.stats li.found{border-color:var(--truper-d);box-shadow:inset 0 5px 0 var(--truper-d)}.stats li.found b{color:var(--truper-d)}
@media (min-width:600px){.stats{grid-template-columns:repeat(4,minmax(0,1fr))}}
/* phase 1 in five tanks */
.prog{margin:12px 0;background:var(--paper);border:2px solid var(--ink);border-radius:6px;padding:12px 12px 10px}
.prog h3{margin:0 0 8px}
.tanks{list-style:none;padding:0;margin:0;display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:6px}
.tanks li{margin:0;display:flex;flex-direction:column;align-items:center;text-align:center;gap:4px;min-width:0}
.tanks a{display:flex;flex-direction:column;align-items:center;gap:4px;color:var(--ink);text-decoration:none}
.tank{width:44px;height:55px}
.tk-lid{fill:var(--ink)}.tk-body{fill:#fff;stroke:var(--ink);stroke-width:2.5}.tk-body.empty{stroke-dasharray:4 3}
.tk-water{fill:var(--tubo)}.tk-line{stroke:#fff;stroke-width:1.5;opacity:.7}
.tk-tick{fill:none;stroke:#fff;stroke-width:5;stroke-linecap:round;stroke-linejoin:round}
.tw{position:relative;display:block;padding:0 8px 0 0}.tw .pin{position:absolute;right:-6px;top:-4px;width:24px;height:24px;font-size:.95rem}
.tanks .jn{font-weight:700;font-size:1.1rem;line-height:1.05;overflow-wrap:anywhere}
.tanks .chip{white-space:normal;font-size:.875rem;padding:0 4px;line-height:1.2}
.tanks small{font-size:.875rem;line-height:1.2;color:var(--mut)}
.prog figcaption{font-size:.95rem;color:var(--mut);margin-top:10px;border-top:1px solid var(--rule);padding-top:8px}
.prog figcaption .l-en:first-child,.prog figcaption .l-es:nth-child(2){font-weight:700;color:var(--ink)}
/* needed, done, still to do */
.ndt{display:grid;gap:12px;margin:12px 0}
@media (min-width:700px){.ndt{grid-template-columns:repeat(3,minmax(0,1fr))}}
.card{background:var(--paper);border:2px solid var(--ink);border-top-width:8px;border-radius:6px;padding:10px 12px 12px;min-width:0}
.card.need{border-top-color:var(--casa)}.card.done{border-top-color:var(--agua)}.card.todo{border-top-color:var(--truper-d)}
.card h3{font-size:1.6rem;margin:0 0 4px}.card.done h3{color:var(--agua)}.card.todo h3{color:var(--truper-d)}
.cl{margin:6px 0}
.jl{list-style:none;padding:0;margin:8px 0}.jl li{display:grid;grid-template-columns:28px 1fr;gap:8px;align-items:start;margin:0;padding:6px 0;border-top:1px solid var(--rule)}.jl li:first-child{border-top:0}
.card .rule{font-weight:700;margin:8px 0}
.il{list-style:none;padding:0;margin:6px 0 0}.il>li{margin:0;padding:7px 0;border-top:1px solid var(--rule)}.il>li:first-child{border-top:0}
.it{margin:0;display:flex;flex-wrap:wrap;gap:4px 8px;align-items:baseline}.it b{flex:1 1 12em;min-width:0}
.nt{margin:3px 0 0;font-size:.95rem;line-height:1.4;color:var(--mut)}
/* found along the way */
.lc{background:var(--paper);border:2px solid var(--ink);border-radius:6px;padding:10px 12px 6px;margin:12px 0}
.lc-key{display:flex;flex-wrap:wrap;gap:4px 16px;margin:0 0 8px;font-size:.95rem;color:var(--mut)}
.lc-key span{display:inline-flex;align-items:center;gap:6px}
.axis{display:grid;font-size:.95rem;font-weight:700;color:var(--mut);text-align:center;border-bottom:2px solid var(--ink);padding-bottom:3px;line-height:1.1}
.axis span{min-width:0}
.lcl{list-style:none;padding:0;margin:0}
.lcl>li{margin:0;padding:9px 0 8px;border-bottom:1px solid var(--rule)}.lcl>li:last-child{border-bottom:0}
.lane{position:relative;height:22px;margin:6px 0 2px}
.trk{position:absolute;inset:0;width:100%;height:100%}
.tk-day{stroke:var(--rule);stroke-width:1;vector-effect:non-scaling-stroke}
.seg{fill:none;stroke-width:6;vector-effect:non-scaling-stroke;stroke-linecap:butt}.seg.fixed{stroke:var(--agua)}.seg.open{stroke:var(--truper-d);stroke-dasharray:6 4}
.dot{position:absolute;top:50%;width:16px;height:16px;margin:-8px 0 0 -8px;border-radius:50%;border:2px solid var(--ink)}
.dot.f{background:var(--truper-d)}.dot.x{background:var(--agua)}
.lc-key .dot{position:static;margin:0;width:14px;height:14px;display:inline-block}
.lc-key .bar{display:inline-block;width:22px;height:0;border-top:5px dashed var(--truper-d)}
DOTPOS
/* the days */
.days{list-style:none;padding:0 0 0 18px;margin:12px 0;border-left:4px solid var(--agua)}
.day{position:relative;margin:0 0 18px;background:var(--paper);border:2px solid var(--ink);border-radius:6px;padding:10px 12px 12px;scroll-margin-top:10px}
.day::before{content:"";position:absolute;left:-34px;top:12px;width:18px;height:18px;border-radius:50%;background:var(--casa);border:3px solid var(--agua)}
.day.plain{border-style:dashed}
.when{margin:0;font-weight:700;font-size:1.2rem;line-height:1.15;color:var(--agua)}.when .wd{display:block;font-size:1.05rem;color:var(--mut);font-weight:600}
.day h3{font-size:1.6rem;margin:4px 0 8px}
.dat{list-style:none;padding:0;margin:8px 0;display:flex;flex-wrap:wrap;gap:6px}
.dat li{margin:0;padding:3px 9px 4px;border:2px solid var(--ink);border-radius:6px;background:var(--cal);font-size:.95rem;line-height:1.25}
.dat b{font-size:1.15rem;color:var(--agua)}
.lbl{display:block;font-weight:700;font-size:1.15rem;line-height:1.1;margin:0 0 4px}
.fnd,.dne{margin:10px 0;padding:8px 12px 6px;border-radius:5px}
.fnd{background:var(--fd);border-left:8px solid var(--truper-d)}.fnd .lbl{color:#9a3412}
.dne{background:var(--dn);border-left:8px solid var(--agua)}.dne .lbl{color:var(--agua)}
.fnd ul,.dne ul{list-style:none;padding:0;margin:0}.fnd li,.dne li{position:relative;margin:4px 0;padding-left:24px}
.fnd li::before{content:"";position:absolute;left:2px;top:.45em;width:12px;height:12px;border-radius:50%;background:var(--truper-d)}
.dne li::before{content:"";position:absolute;left:4px;top:.2em;width:7px;height:13px;border:solid var(--agua);border-width:0 3.5px 3.5px 0;transform:rotate(45deg)}
.logl{padding-left:20px}
.eff{margin:12px 0}.eff .lbl{color:var(--ink)}
.effbar{width:100%;height:18px;border:2px solid var(--ink);border-radius:4px;overflow:hidden}
.effbar .rest{fill:var(--wat)}.effbar .s0{fill:var(--casa)}.effbar .s1{fill:var(--truper)}.effbar .s2{fill:var(--agua)}
.effkey{list-style:none;padding:0;margin:6px 0 0;font-size:.95rem;line-height:1.35;color:var(--mut)}.effkey li{margin:3px 0;padding-left:22px;position:relative}
.effkey i{position:absolute;left:0;top:.2em;width:14px;height:14px;border:2px solid var(--ink);border-radius:2px}
.effkey .s0{background:var(--casa)}.effkey .s1{background:var(--truper)}.effkey .s2{background:var(--agua)}.effkey .rest{background:var(--wat)}
/* photos and maps */
.fig{background:var(--paper);border:1px solid var(--rule);border-radius:6px;padding:8px;margin:12px 0}
figcaption{font-size:.95rem;line-height:1.35;color:var(--mut);margin-top:5px}figcaption b{color:var(--ink)}
.zoom{all:unset;display:block;width:100%;cursor:zoom-in;position:relative;border-radius:4px;line-height:0;box-sizing:border-box}
.zoom img{width:100%;border:1px solid var(--rule);border-radius:3px}
.zoom:focus-visible{outline:3px solid var(--tubo);outline-offset:2px}
.zoom::after{content:"";position:absolute;right:5px;bottom:5px;width:26px;height:26px;border-radius:50%;background:var(--ink) url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='white' stroke-width='2.6' stroke-linecap='round'%3E%3Ccircle cx='10.5' cy='10.5' r='5.5'/%3E%3Cpath d='M15 15l5 5M8 10.5h5M10.5 8v5'/%3E%3C/svg%3E") center/16px no-repeat}
.phs{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px;margin:12px 0 0}
.ph{margin:0;min-width:0}.ph .zoom img{aspect-ratio:1;object-fit:cover;height:auto}
.ph.wide{grid-column:1/-1}.ph.wide .zoom img{aspect-ratio:auto}
.phs.n1 .ph{grid-column:1/-1}
@media (min-width:600px){.phs{grid-template-columns:repeat(4,minmax(0,1fr))}.phs.n2 .ph,.ph.wide{grid-column:span 2}.phs.n3 .ph:not(.wide){grid-column:span 1}
.phs.n5,.phs.n6{grid-template-columns:repeat(3,minmax(0,1fr))}}
POSCSS
/* what's next */
.box{background:var(--paper);border:2px solid var(--ink);border-radius:6px;padding:12px 14px;margin:12px 0}
.box.nxt{border-left:10px solid var(--truper-d)}
.box.nxt .it b{font-size:1.15rem}
.steps{margin:10px 0 6px;padding-left:24px}.steps li{margin:6px 0}
.go{display:inline-block;margin:6px 0 2px;padding:9px 14px 10px;background:var(--casa);color:var(--ink);border:2px solid var(--ink);border-radius:5px;font-weight:700;font-size:1.2rem;line-height:1.1;text-decoration:none}
.rest{list-style:none;padding:0;margin:8px 0}.rest li{margin:0 0 8px}
.rest a{display:grid;grid-template-columns:28px 1fr;gap:10px;align-items:start;background:var(--paper);border:2px solid var(--ink);border-radius:6px;padding:9px 12px;color:var(--ink);text-decoration:none}
.rest b{font-size:1.1rem;margin-right:6px}
.kept{margin:30px 0 8px;padding-top:10px;border-top:3px solid var(--agua);font-size:.95rem;color:var(--mut)}
/* the bottom bar, as on the other pages: this page's sections, then the EN ES button */
.tabs{position:fixed;left:0;right:0;bottom:0;z-index:9;background:var(--agua);display:grid;grid-template-columns:repeat(4,minmax(0,1fr)) 46px}
.tab{color:#fff;text-decoration:none;text-align:center;font-weight:600;font-size:1rem;line-height:1.1;padding:8px 2px 9px;min-height:50px;border-left:1px solid rgba(255,255,255,.25);display:grid;place-items:center;overflow-wrap:anywhere;hyphens:manual}
.tab:first-child{border-left:0}
.tab.lg{border:0;border-left:1px solid rgba(255,255,255,.25);background:var(--ink);cursor:pointer;padding:6px 0 8px;font-size:.95rem;gap:2px;align-content:center}
.tab.lg span{padding:2px 7px;border-radius:3px;color:rgba(255,255,255,.65)}
html[data-l=en] .tab.lg span[data-l=en],html[data-l=es] .tab.lg span[data-l=es]{background:var(--casa);color:var(--ink)}
/* the photo viewer */
dialog{border:0;padding:0;background:#fff;border-radius:8px;max-width:min(94vw,860px);width:94vw;max-height:94vh;overflow:auto}
dialog::backdrop{background:rgba(16,36,43,.86)}
dialog img{width:100%;height:auto;max-height:72vh;object-fit:contain;background:#fff}
dialog .cap2{padding:10px 14px 14px}dialog .cap2 b{display:block;font:700 1.6rem/1.05 COND}
dialog .x{position:sticky;top:0;float:right;margin:8px;z-index:2;font:700 1.1rem COND;padding:8px 14px;border:2px solid var(--ink);border-radius:5px;background:var(--casa);color:var(--ink);cursor:pointer}
@media (max-width:380px){.tab{font-size:.875rem}.tanks{gap:3px}.tank{width:38px;height:48px}.tanks .jn{font-size:1rem}.days{padding-left:14px}.day::before{left:-30px}.day{padding:9px 10px 11px}}
@media (max-width:359px){.stats b{font-size:2rem}.stats li.long b{font-size:1.4rem}.tw{padding-right:4px}.tw .pin{right:-8px}}
'''.replace('COND', COND).replace('BODY', BODY)


def css():
    """The style sheet, with the position of every dot on the found-along-the-way lanes and each photo crop."""
    dots = ''.join('.dot[data-x="%d"]{left:%d%%}' % (v, v) for v in sorted(DOTS))
    dots += ''.join('.lc-n%d .axis{grid-template-columns:repeat(%d,minmax(0,1fr))}' % (n, n) for n in sorted(AXIS))
    pos = ''.join('.%s{object-position:%s}' % (k, v) for k, v in sorted(POS.items()))
    return CSS.replace('DOTPOS', dots).replace('POSCSS', pos)


# ---------------------------------------------------------------- script
# Language: the shared head script (pagehead.py) picked it before the page drew, in the site's order (a ?lang= link,
# then the saved choice, then the phone), saved a ?lang= choice and took ?lang= off the address, and set <html data-l>.
JS = r'''(function(){
const TITLE=__TITLE__,root=document.documentElement,$$=s=>[...document.querySelectorAll(s)],ok=l=>l==='es'||l==='en';
function stored(){try{const s=localStorage.getItem('wsg_lang');return ok(s)?s:null}catch(e){return null}}
/* the address keeps a ?lang= only on a phone that cannot save the choice: there it follows a switch, so a reload keeps it */
function follow(l){try{if(/[?&]lang=/.test(location.search))history.replaceState(history.state,'',location.pathname+location.search.replace(/([?&])lang=[^&#]*/,'$1lang='+l)+location.hash)}catch(e){}}
let lang=root.dataset.l==='es'?'es':'en',zcur=null,dimg=null;
const dlg=document.getElementById('lb'),dcap=dlg.querySelector('.cap2 b'),dsub=dlg.querySelector('.cap2 .s');
/* the viewer's picture, caption and alt follow the language; a map with a Spanish version shows that one in Spanish */
function zfill(z){const c=z.getAttribute('data-cap-'+lang)||'',s=z.getAttribute('data-sub-'+lang)||'',u=(lang==='es'&&z.getAttribute('data-full-es'))||z.getAttribute('data-full');
 dimg.alt=c;dcap.textContent=c;dsub.textContent=s;if(dimg.getAttribute('src')!==u)dimg.src=u}
function setLang(l,save){lang=l==='es'?'es':'en';root.dataset.l=lang;root.lang=lang==='es'?'es-DO':'en';document.title=TITLE[lang];
 if(save){try{localStorage.setItem('wsg_lang',lang)}catch(e){}follow(lang)}
 $$('.lang button').forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.l===lang)));
 $$('[data-al-en]').forEach(e=>e.setAttribute('aria-label',e.getAttribute('data-al-'+lang)));
 $$('img[data-alt-en]').forEach(i=>{i.alt=i.getAttribute('data-alt-'+lang)});
 /* pictures with a Spanish version are replaced, not given a new src, so one not loaded yet is never fetched in the old language */
 $$('img[data-es]').forEach(i=>{const s=i.getAttribute('data-'+lang);if(i.getAttribute('src')===s)return;
  const n=document.createElement('img');for(const a of i.attributes)if(a.name!=='src')n.setAttribute(a.name,a.value);n.src=s;i.replaceWith(n)});
 if(zcur&&dlg.open)zfill(zcur);
 root.classList.remove('i18n-wait')}
$$('.lang button').forEach(b=>b.addEventListener('click',()=>setLang(b.dataset.l,true)));
document.querySelector('.tab.lg').addEventListener('click',()=>setLang(lang==='es'?'en':'es',true));
/* back to this page from the cache, or a switch in another open tab: follow the saved choice */
addEventListener('pageshow',e=>{const s=stored();if(e.persisted&&s&&s!==lang)setLang(s,false)});
addEventListener('storage',e=>{if(e.key==='wsg_lang'&&ok(e.newValue)&&e.newValue!==lang)setLang(e.newValue,false)});
/* photo viewer: its picture is made on first use, so the page never carries an empty image */
document.addEventListener('click',e=>{const z=e.target.closest('.zoom');if(!z)return;
 if(!dimg){dimg=document.createElement('img');dimg.decoding='async';dlg.insertBefore(dimg,dlg.querySelector('.cap2'))}
 zcur=z;dimg.removeAttribute('src');if(z.dataset.fw){dimg.width=+z.dataset.fw;dimg.height=+z.dataset.fh}zfill(z);
 if(dlg.showModal)dlg.showModal();else dlg.setAttribute('open','')});
dlg.addEventListener('click',e=>{if(e.target===dlg||e.target.closest('.x'))dlg.close()});
setLang(lang,false);
})();'''


def build():
    DR.validate()
    ents = entries()
    body = where_section() + found_section(ents) + diary_section(ents) + next_section()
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
<div class="wrap">
%s
<p class="kept">%s</p>
</div>
</main>
<dialog id="lb" %s><button type="button" class="x">%s</button><div class="cap2"><b></b><span class="s"></span></div></dialog>
%s
<script>%s</script>
</body>
</html>
''' % (TITLE[0], css(), hero(ents), body, T(KEPT), AL(("Enlarged photo", "Foto agrandada")), T(("Close", "Cerrar")), tabs(),
       JS.replace('__TITLE__', json.dumps({'en': TITLE[0], 'es': TITLE[1]}, ensure_ascii=False)))
    import sitebar
    page = sitebar.inject(page, 'journal')
    import pagehead
    page = pagehead.inject(page, 'journal')
    assert '\u2014' not in page, 'em dash in journal.html'
    out = os.path.join(WATER, 'journal.html')
    open(out, 'w', encoding='utf-8').write(page)
    lazy = sorted(f for f in os.listdir(os.path.join(WATER, 'journal')) if f.endswith('.jpg')) if os.path.isdir(os.path.join(WATER, 'journal')) else []
    print('built journal.html', len(page), 'bytes;', len(ents), 'days, latest', ents[0]['dates'][-1], ';', len(lazy), 'pictures in water/journal/')


if __name__ == '__main__':
    build()
