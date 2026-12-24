# instrument.py (haiku, 24 December 2026): the probes for coder's eight places (names read as bytes without a check). In a COPY of the kernel
# (never in the worktree), after each line that makes the name of a place, two lines are inserted at the same depth:
#     if: X != 0 && Printer\arena_name\composite(arena X) != 0
#         Platform\text\line("haiku place <label>")
# so a run of the tool that translates the kernel and the programs prints the label of each place that meets a composite name. Nothing else changes.
# Usage: python -I -B instrument.py <kernel-3 folder of the copy> <specs.tsv> <report.tsv>
#   specs.tsv (tab-separated, with a header): file, the line's text exactly (stripped), label, X (the name variable), allowed count (1 unless the text repeats)
import io, os, sys

folder, specs_path, report_path = sys.argv[1], sys.argv[2], sys.argv[3]
specs = []
with io.open(specs_path, encoding='utf-8') as f:
    header = f.readline()
    for line in f:
        line = line.rstrip('\r\n')
        if not line.strip() or line.startswith('#'):
            continue
        parts = line.split('\t')
        specs.append(parts)

report = []
by_file = {}
for spec in specs:
    fname, text, label, x = spec[0], spec[1], spec[2], spec[3]
    allowed = int(spec[4]) if len(spec) > 4 and spec[4].strip() else 1
    by_file.setdefault(fname, []).append((text, label, x, allowed))

for fname, items in by_file.items():
    path = os.path.join(folder, 'kernel', fname)
    raw = io.open(path, 'rb').read()
    eol = '\r\n' if b'\r\n' in raw else '\n'
    lines = raw.decode('utf-8').split(eol)
    for text, label, x, allowed in items:
        hits = [i for i, l in enumerate(lines) if l.strip() == text]
        if allowed >= 0 and len(hits) != allowed:
            raise SystemExit('%s: %d lines match %r, expected %d' % (fname, len(hits), text, allowed))
        if not hits:
            raise SystemExit('%s: no line matches %r' % (fname, text))
        for i in reversed(hits):
            ind = lines[i][:len(lines[i]) - len(lines[i].lstrip())]
            where = '%s %s:%d' % (label, fname, i + 1)
            ins = [ind + 'if: %s != 0 && Printer\\arena_name\\composite(arena %s) != 0' % (x, x),
                   ind + '    Platform\\text\\line("haiku place %s")' % where]
            lines[i + 1:i + 1] = ins
            report.append('%s\t%d\t%s\t%s\t%s' % (fname, i + 1, label, x, text))
    io.open(path, 'wb').write(eol.join(lines).encode('utf-8'))

with io.open(report_path, 'w', encoding='utf-8', newline='\n') as f:
    f.write('file\tline (before the insert)\tlabel\tX\ttext\n')
    for r in sorted(report):
        f.write(r + '\n')
print('inserted %d checks in %d files' % (len(report), len(by_file)))
