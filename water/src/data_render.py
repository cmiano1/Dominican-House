# Turns site_data.py into page text: dates, job chips, the rows of "Where the work stands", the log dates,
# and the plan page's data spans. Used by build.py (plan page), work_build.py (work guide) and build_all.py.
# Edit site_data.py, not this file, to change what the pages say.
import html, os, re, sys, types
H = os.path.dirname(os.path.abspath(__file__))


def load_site_data():
    """site_data.py, read from its source every time. (An import can reuse compiled bytecode that Python thinks is
    current when the file was edited twice within one second without changing its size.)"""
    path = os.path.join(H, 'site_data.py')
    ns = {'__name__': 'site_data', '__file__': path}
    exec(compile(open(path, encoding='utf-8').read(), path, 'exec'), ns)
    return types.SimpleNamespace(**{k: v for k, v in ns.items() if k.isupper()})


SD = load_site_data()

EN_MON = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
ES_MON = ['ene.', 'feb.', 'mar.', 'abr.', 'mayo', 'jun.', 'jul.', 'ago.', 'sept.', 'oct.', 'nov.', 'dic.']
JOB_IDS = ['leak', 'intake', 'tinaco', 'valves', 'test']

# state: the word in "Where the work stands", the chip class on the work guide, the chip class on the plan page
STATES = {
    'done': (("done", "hecho"), 'dn', 'p1'),
    'started': (("started", "empezado"), 'prg', 'prg'),
    'next': (("next", "lo próximo"), 'bad', 'bad'),
    'to do': (("not started", "sin empezar"), 'p3', 'p3'),
}


class DataError(Exception):
    pass


# ---------------------------------------------------------------- dates
def _ymd(iso):
    m = re.fullmatch(r'(\d{4})-(\d{2})-(\d{2})', iso or '')
    if not m or not 1 <= int(m.group(2)) <= 12 or not 1 <= int(m.group(3)) <= 31:
        raise DataError('site_data.py: %r is not a date written YYYY-MM-DD' % (iso,))
    return tuple(int(x) for x in m.groups())


def day(iso, year=False):
    """'2026-12-04' -> ('Dec 4', '4 de dic.'), or with the year ('Dec 4, 2026', '4 de dic. de 2026')."""
    y, m, d = _ymd(iso)
    en, es = '%s %d' % (EN_MON[m - 1], d), '%d de %s' % (d, ES_MON[m - 1])
    return (en + ', %d' % y, es + ' de %d' % y) if year else (en, es)


def join(items, word, oxford=False):
    """['a', 'b', 'c'] -> 'a, b and c' (or 'a, b, and c' with oxford)."""
    items = list(items)
    if len(items) < 2:
        return ''.join(items)
    return ', '.join(items[:-1]) + (',' if oxford and len(items) > 2 else '') + ' %s ' % word + items[-1]


def days(v):
    """A log date with its year: one day 'YYYY-MM-DD', or a tuple of days that go together."""
    if isinstance(v, str):
        return day(v, True)
    ds = [_ymd(x) for x in v]
    if len({(y, m) for y, m, d in ds}) == 1:
        y, m = ds[0][0], ds[0][1]
        n = [str(d) for _, _, d in ds]
        return ('%s %s, %d' % (EN_MON[m - 1], join(n, 'and'), y), '%s de %s de %d' % (join(n, 'y'), ES_MON[m - 1], y))
    en = [day(x) for x in v]
    return ('%s, %d' % (join([e for e, s in en], 'and'), ds[-1][0]), '%s de %d' % (join([s for e, s in en], 'y'), ds[-1][0]))


# ---------------------------------------------------------------- jobs
def job(jid):
    return SD.JOBS[jid]


def job_tag(jid):
    """The job's chip text: ('done Dec 4', 'hecho el 4 de dic.'), ('not started', 'sin empezar')..."""
    j = job(jid)
    word = STATES[j['state']][0]
    if j['state'] in ('done', 'started', 'next') and j.get('date'):
        d = day(j['date'])
        if j['state'] == 'next':
            return ('%s, %s' % (word[0], d[0]), '%s, %s' % (word[1], d[1]))
        return ('%s %s' % (word[0], d[0]), '%s el %s' % (word[1], d[1]))
    return word


def job_class(jid, page='work'):
    return STATES[job(jid)['state']][1 if page == 'work' else 2]


def steps_done(jid):
    """Step numbers that show ticked on every phone; None means all of them (a job marked done)."""
    if jid not in SD.JOBS:
        return []
    j = job(jid)
    return None if j['state'] == 'done' else list(j.get('steps', []))


def stand_rows(names):
    """Rows for "Where the work stands": (chip class, chip text pair, text pair).
    names: job id -> (number, short name pair), e.g. 'leak': (1, ("the leak", "el bote de agua")).
    A job with a note gets its own row; jobs in a row without a note that share a state go on one line.
    The next step (STATUS['next']) comes before the first job not yet started."""
    rows, run = [], []

    def flush():
        if not run:
            return
        st = job(run[0])['state']
        nums = [str(names[j][0]) for j in run]
        en = [names[j][1][0] for j in run]
        es = [names[j][1][1] for j in run]
        if len(run) == 1:
            txt = ('Job %s: %s.' % (nums[0], en[0]), 'Trabajo %s: %s.' % (nums[0], es[0]))
        else:
            txt = ('Jobs %s: %s.' % (join(nums, 'and'), join(en, 'and', True)), 'Trabajos %s: %s.' % (join(nums, 'y'), join(es, 'y')))
        rows.append((STATES[st][1], STATES[st][0], txt))
        del run[:]

    nxt, placed = SD.STATUS.get('next'), False
    for jid in JOB_IDS:
        j = job(jid)
        if nxt and not placed and j['state'] == 'to do':
            flush()
            rows.append(('bad', nxt['when'], nxt['what']))
            placed = True
        if j.get('note'):
            flush()
            n, nm = names[jid]
            rows.append((STATES[j['state']][1], STATES[j['state']][0],
                         ('Job %d, %s. %s' % (n, nm[0], j['note'][0]), 'Trabajo %d, %s. %s' % (n, nm[1], j['note'][1]))))
        else:
            if run and job(run[-1])['state'] != j['state']:
                flush()
            run.append(jid)
    flush()
    if nxt and not placed:
        rows.append(('bad', nxt['when'], nxt['what']))
    return rows


# ---------------------------------------------------------------- plan page
# The plan page's English source holds empty placeholders, <span class="dx" data-d="KEY"></span>, inside its
# translated strings. build.py fills each one with both languages; the page's translator keys every string
# with its placeholders emptied and leaves their contents alone, so a data change never needs new Spanish.
PLACEHOLDER = re.compile(r'<span class="dx" data-d="([^"]*)"></span>')


def both(p):
    """Both languages in the HTML; the plan page CSS shows the one in <html lang>."""
    return '<span class="d-en">%s</span><span class="d-es" lang="es">%s</span>' % (html.escape(p[0], False), html.escape(p[1], False))


def plan_html(key):
    """Contents of one plan page placeholder:
       status            "Latest, Dec 4: ..." / "Lo último, 4 de dic.: ..."
       station:N         the chip of station N
       job:ID            the chip of job ID ("done Dec 4")
       job-lead:ID       the same words to start a sentence, with a capital and a colon ("Done Dec 4:")"""
    kind, _, arg = key.partition(':')
    if kind == 'status':
        d = day(SD.STATUS['date'])
        t = SD.STATUS['latest']
        return both(('Latest, %s: %s' % (d[0], t[0]), 'Lo último, %s: %s' % (d[1], t[1])))
    if kind == 'station' and arg.isdigit() and int(arg) in SD.STATIONS:
        cls, t = SD.STATIONS[int(arg)]
        return '<span class="chip %s">%s</span>' % (cls, both(t))
    if kind in ('job', 'job-lead') and arg in SD.JOBS:
        t = job_tag(arg)
        if kind == 'job-lead':
            return both((t[0][:1].upper() + t[0][1:] + ':', t[1][:1].upper() + t[1][1:] + ':'))
        return '<span class="chip %s">%s</span>' % (job_class(arg, 'plan'), both(t))
    raise DataError('plan page: no data for the placeholder data-d="%s"' % key)


def fill_plan(page):
    """Fill every placeholder of the plan page. Every station must show up."""
    seen = set()

    def rep(m):
        seen.add(m.group(1))
        return '<span class="dx" data-d="%s">%s</span>' % (m.group(1), plan_html(m.group(1)))
    out = PLACEHOLDER.sub(rep, page)
    need = {'status'} | {'station:%d' % n for n in SD.STATIONS}
    if need - seen:
        raise DataError('plan page: index.src.html has no placeholder for ' + ', '.join(sorted(need - seen)))
    return out


# ---------------------------------------------------------------- checks
def _pair(p, where):
    if not (isinstance(p, tuple) and len(p) == 2 and all(isinstance(x, str) and x.strip() for x in p)):
        raise DataError('site_data.py %s: needs a pair of texts ("English", "Spanish"), got %r' % (where, p))
    for x in p:
        if '\u2014' in x:
            raise DataError('site_data.py %s: no em dash, please: %r' % (where, x))


def validate():
    """Check site_data.py before any page is built; raise DataError with a plain message."""
    _ymd(SD.STATUS.get('date'))
    _pair(SD.STATUS.get('latest'), "STATUS['latest']")
    nxt = SD.STATUS.get('next')
    if nxt:
        _pair(nxt.get('when'), "STATUS['next']['when']")
        _pair(nxt.get('what'), "STATUS['next']['what']")
        if nxt.get('link'):
            _pair(nxt['link'][1], "STATUS['next']['link']")
    if sorted(SD.JOBS) != sorted(JOB_IDS):
        raise DataError('site_data.py JOBS: needs exactly the jobs %s' % ', '.join(JOB_IDS))
    for jid, j in SD.JOBS.items():
        if j.get('state') not in STATES:
            raise DataError("site_data.py JOBS['%s']: state must be one of %s, got %r" % (jid, ', '.join(repr(s) for s in STATES), j.get('state')))
        if j['state'] in ('done', 'started') and not j.get('date'):
            raise DataError("site_data.py JOBS['%s']: a job that is %s needs a date" % (jid, j['state']))
        if j.get('date'):
            _ymd(j['date'])
        for k in ('note', 'left'):
            if j.get(k) is not None:
                _pair(j[k], "JOBS['%s']['%s']" % (jid, k))
        for i, p in enumerate(j.get('did', [])):
            _pair(p, "JOBS['%s']['did'][%d]" % (jid, i))
        if not all(isinstance(s, int) for s in j.get('steps', [])):
            raise DataError("site_data.py JOBS['%s']['steps']: step numbers only" % jid)
    for n, (cls, t) in SD.STATIONS.items():
        if cls not in ('ok', 'p1', 'bad', 'off', 'p2', 'p3', 'prg'):
            raise DataError('site_data.py STATIONS[%d]: unknown chip colour %r' % (n, cls))
        _pair(t, 'STATIONS[%d]' % n)
    for i, (d, items) in enumerate(SD.LOG):
        days(d)
        for p in items:
            _pair(p, 'LOG[%d]' % i)


if __name__ == '__main__':
    try:
        validate()
    except DataError as e:
        sys.exit(str(e))
    print('site_data.py: ok')
