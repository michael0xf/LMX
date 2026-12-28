# mac-haiku, 28 December 2026: the one place that mac-opus asked to change in the COPY of install.lm2 made by the Commander build (not the repository file).
import pathlib, sys
p = pathlib.Path(sys.argv[1])
t = p.read_text(encoding='utf-8')
a = r'session\doWork(req)'
b = r'loader\session\doWork(req)'
n = t.count(a)
if n != 1:
    sys.exit(f'expected one place of {a!r} in the copy, found {n}')
p.write_text(t.replace(a, b, 1), encoding='utf-8')
print('replaced one place in the copy:', p)
