# compare.py: writer and deriver expectations against the kernel result, per program and per sentence
# usage: python3 compare.py RESULTS_DIR   (RESULTS_DIR holds A.tsv, B.tsv, ... written by the run script)
import csv, pathlib, re, sys
ROOT = pathlib.Path(__file__).resolve().parent
LIST = pathlib.Path('/Users/mtk0xf/nyahska_planet/git/LMX/dev/k3-work/mac-finder/SEMANTICS-BEHAVIOUR-12-14.md')
RESULTS = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else None
NONE = 'книга не говорит'

def norm(v):
    v = (v or '').strip()
    if v.lower() in ('none', '—', '-', ''): return NONE
    if v.lower() == 'refused': return 'refused'
    if re.fullmatch(r'\d+', v): return str(int(v))
    return v

def sentences():
    out = {}
    for line in LIST.read_text(encoding='utf-8').split('\n'):
        if not re.match(r'^\| \d+ \|', line): continue
        cols = [c.strip() for c in line.strip().strip('|').split('|')]
        out[cols[0]] = (cols[1], cols[2], cols[3][:140])
    return out

def read_tsv(path):
    if not path.exists(): return []
    with open(path, encoding='utf-8') as f:
        rows = list(csv.reader(f, delimiter='\t'))
    return [r for r in rows[1:] if r and r[0]]

def results(path):
    res = {}
    for r in read_tsv(path):
        name, road, result = r[0], r[1], r[2]
        key = name if (road != 'letter' or name.endswith('_letter')) else name + '_letter'
        res[key] = (result, r[3] if len(r) > 3 else '')
    return res

def verdict(w, d, k):
    if k is None: return 'нет ответа (нет прогона)'
    kres, words = k
    if kres == 'no answer': return 'нет ответа'
    if kres == 'refused':
        if w == 'refused': return 'отказ словами (верно)'
        if w == NONE: return 'отказ словами (книга не говорит)'
        return 'отказ словами (ожидалось ' + w + ')'
    if w == NONE: return 'книга не говорит; ядро ' + kres
    if w == 'refused': return 'МОЛЧА НЕВЕРНО (ожидался отказ, ядро дало ' + kres + ')'
    if w == kres: return 'верно'
    return 'МОЛЧА НЕВЕРНО (ожидалось ' + w + ', ядро ' + kres + ')'

def main():
    sent = sentences()
    out_rows = []
    for batch in ('A', 'B', 'C', 'D1', 'D2'):
        bdir = ROOT / batch
        W = {r[0]: r for r in read_tsv(bdir / 'expect-writer.tsv')}
        D = {r[0]: r for r in read_tsv(bdir / 'expect-deriver.tsv')}
        K = results(RESULTS / (batch + '.tsv')) if RESULTS else {}
        names = sorted(set(W) | set(D), key=lambda s: (int(re.match(r's(\d+)', s).group(1)), s))
        for n in names:
            w = norm(W[n][3]) if n in W else 'нет строки'
            d = norm(D[n][3]) if n in D else 'нет строки'
            road = 'letter' if n.endswith('_letter') else 'translator'
            num = re.match(r's(\d+)', n).group(1)
            k = K.get(n)
            div = '' if w == d else 'РАСХОЖДЕНИЕ выводов: ' + w + ' / ' + d
            out_rows.append([batch, num, sent.get(num, ('', '', ''))[2], road, n, w, d, (k[0] if k else 'нет'), verdict(w, d, k) if k else 'нет прогона', div])
    header = ['batch', 'sentence', 'sentence text', 'road', 'program', 'writer', 'deriver', 'kernel', 'verdict', 'divergence']
    with open(ROOT / 'VERDICTS.tsv', 'w', encoding='utf-8') as f:
        f.write('\t'.join(header) + '\n')
        for r in out_rows: f.write('\t'.join(str(x) for x in r) + '\n')
    print('rows:', len(out_rows), '; divergences:', sum(1 for r in out_rows if r[-1]), '; with verdict:', sum(1 for r in out_rows if r[-2] != 'нет прогона'))

if __name__ == '__main__':
    main()
