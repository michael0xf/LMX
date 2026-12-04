import re
import os
import glob
import datetime

OPUS = 'C:/Nyasha_Planet/LMX/build2/opus-lw'
OUT_DIR = 'C:/Nyasha_Planet/LMX/dev/current_step/haiku'
# a4e base ends with its build log (18:55); the next chain (chain-a4e-parts) starts 18:59 per the Opus reply
SINCE = datetime.datetime(2026, 12, 2, 18, 59, 0)

LABEL_TS = re.compile(r'-(\d{8})-(\d{6})$')
MARK = re.compile(r'(LW-(?:QUICK-BUILT|BUILT|STOPPED|REFUSED)\b[^\r\n]*)')
SUITE = re.compile(r'SUITE (\d+) rows, (\d+) failures')
ROWS = re.compile(r'rows: (\d+); equal to ([^:]+?) byte for byte: (\d+)')


def label_of_out(name):
    base = name[:-4]
    if base.startswith('chain-'):
        base = base[len('chain-'):]
    base = re.sub(r'-(build|selftests|overlay|parts|part\d+)$', '', base)
    return base


def mtime(p):
    return datetime.datetime.fromtimestamp(os.path.getmtime(p))


groups = {}
for path in glob.glob(OPUS + '/*.out'):
    groups.setdefault(label_of_out(os.path.basename(path)), []).append(path)

for d in glob.glob(OPUS + '/*/'):
    name = os.path.basename(os.path.normpath(d))
    if name.startswith('stage-'):
        continue
    for pat in ('build-*.log', 'stage.log', 'verify-stage.log', 'quick-plan.log',
                'selftests-run/selftests.log'):
        for p in glob.glob(d + pat):
            groups.setdefault(name, []).append(p)

rows = []
for lab, paths in groups.items():
    if not paths:
        continue
    mt = [mtime(p) for p in paths]
    m = LABEL_TS.search(lab)
    if m:
        # label suffixes come from `date -u`; convert to local -03:00
        utc = datetime.datetime.strptime(m.group(1) + m.group(2), '%Y%m%d%H%M%S')
        start = utc - datetime.timedelta(hours=3)
    else:
        start = min(mt)
    if start < SINCE:
        continue
    marks, suite, rowsl = [], '-', []
    for p in sorted(paths, key=mtime):
        try:
            txt = open(p, encoding='utf-8', errors='replace').read()
        except OSError:
            continue
        for mm in MARK.finditer(txt):
            marks.append(mm.group(1).strip()[:70])
        for sm in SUITE.finditer(txt):
            suite = f'{sm.group(1)} rows, {sm.group(2)} failures'
        for rm in ROWS.finditer(txt):
            rowsl.append(f'{rm.group(1)} rows / {rm.group(3)} equal to {rm.group(2)}')
    final = marks[-1] if marks else '-'
    graph_bin = 'yes' if glob.glob(OPUS + f'/stage-{lab}/opus-{lab}-graph02/graph_trans-prod.exe') else 'no'
    rows.append({
        'graph_bin': graph_bin,
        'label': lab,
        'start': start.strftime('%Y-%m-%d %H:%M:%S'),
        'last': max(mt).strftime('%Y-%m-%d %H:%M:%S'),
        'final': final,
        'nmarks': len(marks),
        'suite': suite,
        'rows': '; '.join(sorted(set(rowsl))) if rowsl else '-',
        'nfiles': len(paths),
    })

rows.sort(key=lambda r: r['start'])

tsv = os.path.join(OUT_DIR, 'builds-since-a4e.tsv')
with open(tsv, 'w', encoding='utf-8', newline='\n') as f:
    f.write('label\tstart_local\tlast_write\tfinal_marker\tmarker_count\tsuite\tgraph02_binary\trows_equal\tfiles\n')
    for r in rows:
        f.write('\t'.join(str(r[k]) for k in ('label', 'start', 'last', 'final', 'nmarks', 'suite', 'graph_bin', 'rows', 'nfiles')) + '\n')

md = os.path.join(OUT_DIR, 'builds-since-a4e.md')
with open(md, 'w', encoding='utf-8', newline='\n') as f:
    f.write('| label | start (local) | last write | final LW marker | suite | graph02 binary | rows equal |\n')
    f.write('| --- | --- | --- | --- | --- | --- | --- |\n')
    for r in rows:
        f.write(f"| {r['label']} | {r['start']} | {r['last']} | {r['final']} | {r['suite']} | {r['graph_bin']} | {r['rows']} |\n")

counts = {}
for r in rows:
    key = r['final'].split(' ')[0] if r['final'] != '-' else 'NO-MARKER'
    counts[key] = counts.get(key, 0) + 1
print('labels since a4e base:', len(rows))
print('final marker counts:', counts)
print('written:', tsv, md)
