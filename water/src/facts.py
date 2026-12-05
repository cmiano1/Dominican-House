#!/usr/bin/env python3
# Keeps the shared numbers (FACTS in site_data.py) the same on all four pages, in English and in Spanish.
#   python3 water/src/facts.py           check the sources, and rewrite them for any fact whose value changed
#   python3 water/src/facts.py --where   list every place each fact appears
# build_all.py runs it first.
#
# facts.lock.json holds the values the sources hold now. For each fact whose value in FACTS differs from the
# lock, every recorded form (FACTS[...]['en'] and ['es'], e.g. '{0} to {1} psi', '{0} a {1} libras') is
# rewritten with the new value in the English and Spanish sources below, then the lock is updated. The Spanish
# tables (es_strings.py, drink_es.py) and the base dumps they were written against (en_base.json,
# drink_en_base.json) change in the same pass, so the plan and drinking builds still find Spanish for every
# string once their dumps pick up the new English.
#
# Safety, checked before any file is written:
# - every match of a fact's probes (looser patterns, such as '{0} psi') must sit inside one of its recorded
#   forms, so no copy of the number is left behind in a wording FACTS does not know;
# - a new value must not already appear in the sources as other text, or a later change could not tell the
#   two apart (and changing it back would not give the same pages).
import json, os, re, sys
H = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, H)
LOCK = os.path.join(H, 'facts.lock.json')
SOURCES = ['index.src.html', 'es_strings.py', 'en_base.json',          # plan page
           'work_content.py', 'work_build.py',                         # work guide
           'drinking.src.html', 'drink_es.py', 'drink_en_base.json',   # drinking water
           'casa_content.py', 'casa_build.py',                         # at the house
           'site_data.py']                                             # status texts; its FACTS block is left alone


class FactError(Exception):
    pass


def rx(s):
    """A literal that does not start or end in the middle of a word or a number (6 psi is not 16 psi or 0.6 psi)."""
    a = z = ''
    if s[:1].isalnum():
        a = r'(?<!\w)' + (r'(?<!\d[.,])' if s[:1].isdigit() else '')
    if s[-1:].isalnum():
        z = r'(?!\w)' + (r'(?![.,]\d)' if s[-1:].isdigit() else '')
    return a + re.escape(s) + z


def load_facts():
    from data_render import load_site_data
    facts = load_site_data().FACTS
    for name, f in facts.items():
        v = f.get('value')
        if not (isinstance(v, tuple) and v and all(isinstance(x, str) and x.strip() for x in v)):
            raise FactError("FACTS['%s']['value'] must be a tuple of texts, such as ('50', '64') or ('6',)" % name)
        for key in ('en', 'es', 'probes'):
            if not f.get(key):
                raise FactError("FACTS['%s'] needs a list '%s'" % (name, key))
            for form in f[key]:
                try:
                    form.format(*v)
                except (IndexError, KeyError, ValueError):
                    raise FactError("FACTS['%s']['%s']: %r does not fit a value of %d number(s)" % (name, key, form, len(v)))
    return facts


def read_sources():
    """{file: (text, editable spans)}; in site_data.py the FACTS block is not editable."""
    out = {}
    for f in SOURCES:
        t = open(os.path.join(H, f), encoding='utf-8').read()
        spans = [(0, len(t))]
        if f == 'site_data.py':
            a = t.index('\nFACTS = {')
            b = t.index('\n}\n', a) + 3
            spans = [(0, a), (b, len(t))]
        out[f] = (t, spans)
    return out


def hits(text, spans, pattern):
    return [m.span() for a, b in spans for m in re.compile(pattern).finditer(text, a, b) if m.end() <= b]


def forms(f):
    """The fact's recorded forms, English then Spanish, each once."""
    return list(dict.fromkeys(f['en'] + f['es']))


def coverage(src, name, f, values):
    """(form counts, probe matches outside every form) for one fact at the given values."""
    counts, stray = {}, []
    for file, (t, spans) in src.items():
        inside = []
        for form in forms(f):
            hs = hits(t, spans, rx(form.format(*values)))
            counts[form] = counts.get(form, 0) + len(hs)
            inside += hs
        for p in f['probes']:
            for s, e in hits(t, spans, rx(p.format(*values))):
                if not any(a <= s and e <= b for a, b in inside):
                    line = t.count('\n', 0, s) + 1
                    stray.append('%s:%d: ...%s...' % (file, line, t[max(0, s - 40):e + 40].replace('\n', ' ')))
    return counts, stray


def rewrite(src, name, f, old, new):
    """Replace every recorded form of one fact, old values -> new values. Returns {file: count}."""
    pairs = {}
    for form in forms(f):
        o, n = form.format(*old), form.format(*new)
        if o == n:
            continue
        if pairs.get(o, n) != n:
            raise FactError("FACTS['%s']: two forms read %r now but would read differently" % (name, o))
        pairs[o] = n
    if not pairs:
        return {}
    pat = re.compile('|'.join('(?:%s)' % rx(o) for o in sorted(pairs, key=len, reverse=True)))
    done = {}
    for file, (t, spans) in list(src.items()):
        out, last, n, ns, shift = [], 0, 0, [], 0
        for a, b in spans:
            seg, k = pat.subn(lambda m: pairs[m.group(0)], t[a:b])
            out += [t[last:a], seg]
            n += k
            ns.append((a + shift, a + shift + len(seg)))   # the editable spans move with the new text
            shift += len(seg) - (b - a)
            last = b
        out.append(t[last:])
        if n:
            src[file] = (''.join(out), ns)
            done[file] = n
    return done


def outside(src, f, values, patterns, skip_same=None):
    """Matches of the patterns (at these values) that sit outside every form of the fact at skip_same values."""
    found = []
    for file, (t, spans) in src.items():
        inside = [h for form in forms(f) for h in hits(t, spans, rx(form.format(*(skip_same or values))))]
        for p in patterns:
            for s, e in hits(t, spans, rx(p.format(*values))):
                if not any(a <= s and e <= b for a, b in inside):
                    found.append((p.format(*values), file, t.count('\n', 0, s) + 1))
    return found


def main(argv):
    facts = load_facts()
    lock = json.load(open(LOCK, encoding='utf-8')) if os.path.exists(LOCK) else {}
    src = read_sources()
    orig = {k: v[0] for k, v in src.items()}

    if '--where' in argv:
        for name, f in facts.items():
            v = tuple(lock.get(name, f['value']))
            print('%s = %s   (%s)' % (name, ', '.join(v), f.get('about', '')))
            for file, (t, spans) in src.items():
                for form in forms(f):
                    for s, e in hits(t, spans, rx(form.format(*v))):
                        print('    %-20s line %-4d %s' % (file, t.count('\n', 0, s) + 1, t[s:e]))
        return 0

    problems, warnings, changes = [], [], []
    for name, f in facts.items():
        new = tuple(f['value'])
        old = tuple(lock.get(name, new))
        if len(old) != len(new):
            problems.append("FACTS['%s']: the lock holds %d value(s), FACTS %d. Change the forms and the sources by hand, "
                            "then delete the fact from facts.lock.json." % (name, len(old), len(new)))
            continue
        counts, stray = coverage(src, name, f, old)
        for s in stray:
            problems.append("FACTS['%s'] = %s appears in a wording it does not record, so a change would miss it. "
                            "Add the wording to its 'en' or 'es' forms:\n      %s" % (name, ', '.join(old), s))
        for form, c in counts.items():
            if not c:
                warnings.append("FACTS['%s']: the form %r (%r) is not in any source any more" % (name, form, form.format(*old)))
        if old != new:
            # the new value must be new to the sources, outside the places this fact holds now
            pats = [p for p in sorted(set(forms(f) + f['probes'])) if p.format(*old) != p.format(*new)]
            found = {}
            for text, file, line in outside(src, f, new, pats, skip_same=old):
                found.setdefault((text, file), []).append(str(line))
            for (text, file), lines in sorted(found.items()):
                problems.append("FACTS['%s']: the new text %r is already in %s (line %s) as other text. Make the forms "
                                "more specific or reword that text first." % (name, text, file, ', '.join(lines)))
            changes.append((name, f, old, new))

    # prices are converted at the exchange rate
    try:
        rate = float(facts['rate']['value'][0])
        for name in ('sediment_price', 'carbon_price'):
            rd, usd = (float(x.replace(',', '')) for x in facts[name]['value'])
            if abs(round(rd / rate, 2) - usd) > 0.0051:
                warnings.append("FACTS['%s']: RD$%s at RD$%s per US$1 is US$%.2f, not US$%s" % (name, facts[name]['value'][0], facts['rate']['value'][0], rd / rate, facts[name]['value'][1]))
    except (KeyError, ValueError):
        pass

    for w in warnings:
        print('facts.py: note: ' + w)
    if problems:
        print('facts.py: STOPPED, nothing was changed:\n  - ' + '\n  - '.join(problems), file=sys.stderr)
        return 1

    for name, f, old, new in changes:
        done = rewrite(src, name, f, old, new)
        n = sum(done.values())
        print('facts.py: %s %s -> %s: %d replacement(s) in %s' % (name, ', '.join(old), ', '.join(new), n,
              ', '.join('%s (%d)' % kv for kv in sorted(done.items())) or 'no file'))
    # nothing of an old value may remain, except inside the new forms (a value that did not change)
    left = []
    for name, f, old, new in changes:
        pats = [p for p in sorted(set(forms(f) + f['probes'])) if p.format(*old) != p.format(*new)]
        left += ['%s: %r in %s line %d' % (name, text, file, line) for text, file, line in outside(src, f, old, pats, skip_same=new)]
    if left:
        print('facts.py: STOPPED, old values would remain, nothing was changed:\n  - ' + '\n  - '.join(left), file=sys.stderr)
        return 1

    for file, (t, spans) in src.items():
        if t != orig[file]:
            open(os.path.join(H, file), 'w', encoding='utf-8').write(t)
    newlock = {name: list(f['value']) for name, f in facts.items()}
    if newlock != lock:
        with open(LOCK, 'w', encoding='utf-8') as fh:
            json.dump(newlock, fh, ensure_ascii=False, indent=1)
            fh.write('\n')
    if changes:
        print('facts.py: sources updated and facts.lock.json saved. Rebuild with build_all.py, which refreshes the dumps.')
    else:
        print('facts.py: %d facts, sources match facts.lock.json' % len(facts))
    return 0


if __name__ == '__main__':
    try:
        sys.exit(main(sys.argv[1:]))
    except FactError as e:
        print('facts.py: STOPPED: %s' % e, file=sys.stderr)
        sys.exit(1)
