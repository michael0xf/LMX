# comparisons.py ROOT: the second commit after contract.py (mac-opus, 29 December): H02 and the guide of examples call through a signature by position, and the
# comparison pages are built again. The builders also bring what their sources changed since the pages were last built: mac-haiku held every piece against git
# (mac-haiku/builder-drift/DRIFT.tsv): 14 of 15 are a page not rebuilt, one is a slip on a page that the rebuild corrects; nothing has to move into a source.
import os
import subprocess
import sys

R = sys.argv[1]


def load(f):
    p = os.path.join(R, f)
    s = open(p, encoding='utf-8', newline='').read()
    return p, ('\r\n' if '\r\n' in s else '\n'), s.replace('\r\n', '\n')


def ed(f, L):
    p, nl, s = load(f)
    for a, b in L:
        if s.count(a) != 1:
            sys.exit('%s: %d places of %r' % (f, s.count(a), a[:110]))
        s = s.replace(a, b)
    open(p, 'w', encoding='utf-8', newline='').write(s.replace('\n', nl))


def builder(path, *args):
    subprocess.run([sys.executable, '-B', os.path.join(R, path)] + list(args), cwd=R, check=True, stdout=subprocess.DEVNULL)


H = 'docs/spec/comparision/haskell_comparision/source/lmx/'
for f in ('H02.lm3', 'procedural/H02.lm3'):
    ed(H + f, [('selected(a := 2, b := 7)', 'selected(2 7)')])
ed('docs/spec/comparision/GUIDE_SUPPLEMENTARY.md', [('Её публичное имя `a` обозначает первый вход, хотя у выбранного метода он называется `b`. Первый вызов пользуется именами сигнатуры, второй — собственными именами метода.',
                                                     'Имена `a` и `b` в ней поясняют позиции и в вызове не участвуют: первый вход у выбранного метода называется `b`. Первый вызов передаёт по позиции, второй — по собственным именам метода.')])
builder('docs/spec/comparision/haskell_comparision/tools/rebuild.py')
builder('docs/spec/comparision/tools/select_variants.py', '--guide-only')
builder('docs/spec/comparision/perl_comparison/tools/rebuild.py')
print('the comparisons call by position and are built again')
