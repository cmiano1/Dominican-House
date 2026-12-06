#!/usr/bin/env python3
# The full build of the water site, every step in order. It stops at the first step that fails and says which.
#   python3 water/src/build_all.py           build everything, then run the QA harness if it is installed
#   python3 water/src/build_all.py --no-qa   build only
# The steps: check site_data.py, bring the shared numbers up to date in every source (facts.py), the plan page
# (English dump, then build), the work guide, the drinking page (English dump, then build), En la casa, the
# journal (after the work guide, whose anchors it checks), the home page, the repo-root index.html (after the
# journal, whose numbers it shows, and after every page it links to, whose anchors it checks), and last the
# offline cache list in sw.js (sw_build.py), which must see the finished pages.
# The QA harness is looked for at $WATER_QA, else /home/claude/orchestra/qa_check.py.
import os, re, shutil, subprocess, sys, time

H = os.path.dirname(os.path.abspath(__file__))
WATER = os.path.dirname(H)
PY = sys.executable or 'python3'
QA = os.environ.get('WATER_QA', '/home/claude/orchestra/qa_check.py')

STEPS = [
    ('check site_data.py', [PY, 'data_render.py']),
    ('shared numbers (facts.py)', [PY, 'facts.py']),
    ('plan page: English dump', [PY, 'dump.py', os.path.join(H, 'index.src.html'), os.path.join(H, 'en.json')]),
    ('plan page: build', [PY, 'build.py']),
    ('work guide: build', [PY, 'work_build.py']),
    ('drinking page: English dump', [PY, 'dump.py', os.path.join(H, 'drinking.src.html'), os.path.join(H, 'drink_en.json')]),
    ('drinking page: build', [PY, 'drinking_build.py']),
    ('En la casa: build', [PY, 'casa_build.py']),
    ('journal: build', [PY, 'journal_build.py']),
    ('home page: build', [PY, 'home_build.py']),
    ('offline cache list (sw_build.py)', [PY, 'sw_build.py']),
]


# no compiled bytecode: facts.py rewrites Python sources that the next steps import
ENV = dict(os.environ, PYTHONDONTWRITEBYTECODE='1')


def run(name, cmd):
    t = time.time()
    p = subprocess.run(cmd, cwd=H, env=ENV, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    out = p.stdout.strip()
    ok = p.returncode == 0
    # dump.py reports script errors on the page but still exits 0
    if ok and cmd[1] == 'dump.py' and not out.endswith('errors: []'):
        ok = False
        out += '\n(the page had script errors while its English was dumped)'
    print('%s %-34s %5.1fs' % ('ok  ' if ok else 'FAIL', name, time.time() - t))
    if out:
        print('\n'.join('      ' + l for l in out.splitlines()))
    return ok


def main(argv):
    shutil.rmtree(os.path.join(H, '__pycache__'), ignore_errors=True)
    for i, (name, cmd) in enumerate(STEPS, 1):
        if not run(name, cmd):
            rest = ', '.join(n for n, c in STEPS[i:])
            print('\nbuild_all: STOPPED at step %d, %s. The message above says why.%s' % (
                i, name, ('\nNot run: ' + rest + '.') if rest else ''), file=sys.stderr)
            return 1
    print('build_all: all %d steps done.' % len(STEPS))
    if '--no-qa' in argv:
        return 0
    if not os.path.exists(QA):
        print('build_all: no QA harness at %s (set WATER_QA to its path, or use --no-qa).' % QA)
        return 0
    print('build_all: QA harness, %s' % QA)
    p = subprocess.run([PY, QA, WATER], stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    print(p.stdout.rstrip())
    m = re.search(r': (\d+) problems', p.stdout)
    if p.returncode or not m:
        print('build_all: the QA harness did not finish.', file=sys.stderr)
        return 1
    if int(m.group(1)):
        print('build_all: QA found %s problem(s).' % m.group(1), file=sys.stderr)
        return 1
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
