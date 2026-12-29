# compare.py: writer and deriver expectations against the kernel result, per program and per sentence
# usage: python3 compare.py RESULTS_DIR   (RESULTS_DIR holds A.tsv, B.tsv, ... written by the run script)
import csv, pathlib, re, sys
ROOT = pathlib.Path(__file__).resolve().parent
LIST = pathlib.Path('/Users/mtk0xf/nyahska_planet/git/LMX/dev/k3-work/mac-finder/SEMANTICS-BEHAVIOUR-12-14.md')
RESULTS = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else None
PREFIX = sys.argv[2] if len(sys.argv) > 2 else ''
NONE = 'книга не говорит'
# expectations are full values; the exit status is the value modulo 256; ADJUST lists the programs re-encoded with + 1
ADJUST = {'s71_a': 1, 's71_a_letter': 1}
def exit_expect(v, name):
    if re.fullmatch(r'\d+', v or ''):
        return str((int(v) + ADJUST.get(name, 0)) % 256)
    return v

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

NOT_WRITTEN_WORDS = ('not written yet',)
FORM_WORDS = ('no C header form', 'splits the head', 'declares no variables of its own TYPE', 'rules of the operations refuse', 'names its element')
WORDS = {}
def load_words():
    path = RESULTS / 'words.tsv' if RESULTS else None
    if path and path.exists():
        with open(path, encoding='utf-8') as f:
            for r in csv.reader(f, delimiter='\t'):
                if len(r) >= 6 and r[0] != 'batch': WORDS[(r[0], r[1])] = (r[4], r[5])
def verdict(w, d, k, batch=None, name=None, road=None):
    if k is None: return 'нет ответа (нет прогона)'
    kres, words = k
    if kres == 'no answer': return 'нет ответа'
    fw = WORDS.get((batch, name), ('', ''))
    if kres == '0' and road == 'letter' and 'Thread stops' in fw[1]:
        return 'отказ словами (буквенная: exit 0, Thread stops)'
    if kres == '126' and fw[0] and 'translated, exit 126' in fw[0]:
        msg = fw[0].split('exit 126', 1)[1].strip()
        if msg: return 'отказ словами (буквенная: exit 126, ' + msg[:120] + ')'
    if kres == '126': return 'нет ответа (126: программа не выдала результат; слов отказа не получено)'
    if kres == '134': return 'abort (134)'
    if kres == '139': return 'сбой (139)'
    if kres == 'refused':
        if any(x in words for x in NOT_WRITTEN_WORDS):
            return 'отказ словами: форма не записана в 232 (ограничение переводчика, не ответ по смыслу) — ожидалось ' + w
        if any(x in words for x in FORM_WORDS):
            return 'отказ по форме программы (не по смыслу; переписать) — ожидалось ' + w
        if w == 'refused': return 'отказ словами (верно)'
        if w == NONE: return 'отказ словами (книга не говорит)'
        return 'отказ словами (ожидалось ' + w + ')'
    if w == NONE: return 'книга не говорит; ядро ' + kres
    if w == 'refused': return 'МОЛЧА НЕВЕРНО (ожидался отказ, ядро дало ' + kres + ')'
    if w == kres: return 'верно'
    return 'МОЛЧА НЕВЕРНО (ожидалось ' + w + ', ядро ' + kres + ')'

def main():
    global FIX
    load_words()
    FIX = results(RESULTS / (PREFIX + 'fix.tsv')) if RESULTS and (RESULTS / (PREFIX + 'fix.tsv')).exists() else {}
    sent = sentences()
    out_rows = []
    for batch in ('A', 'B', 'C', 'D1', 'D2'):
        bdir = ROOT / batch
        W = {r[0]: r for r in read_tsv(bdir / 'expect-writer.tsv')}
        D = {r[0]: r for r in read_tsv(bdir / 'expect-deriver.tsv')}
        K = results(RESULTS / (PREFIX + batch + '.tsv')) if RESULTS else {}
        for key, val in K.items(): WORDS.setdefault((batch, key), (val[1], ''))
        for r in read_tsv(RESULTS / (PREFIX + batch + '.tsv')) if RESULTS else []:
            if len(r) >= 5: WORDS[(batch, r[0] if r[1] != 'letter' or r[0].endswith('_letter') else r[0] + '_letter')] = (r[3], r[4])
        names = sorted(set(W) | set(D), key=lambda s: (int(re.match(r's(\d+)', s).group(1)), s))
        for n in names:
            w = norm(W[n][3]) if n in W else 'нет строки'
            d = norm(D[n][3]) if n in D else 'нет строки'
            road = 'letter' if n.endswith('_letter') else 'translator'
            num = re.match(r's(\d+)', n).group(1)
            k = K.get(n)
            if n in FIX: k = FIX[n]
            div = '' if w == d else 'РАСХОЖДЕНИЕ выводов: ' + w + ' / ' + d
            wx, dx = exit_expect(w, n), exit_expect(d, n)
            if re.fullmatch(r'\d+', wx) and wx in ('0', '126', '134', '139'):
                div = (div + '; ' if div else '') + 'ожидание ' + wx + ' совпадает с sentinel/abort: переписать программу'
            out_rows.append([batch, num, sent.get(num, ('', '', ''))[2], road, n, w, d, (k[0] if k else 'нет'), verdict(wx, dx, k, batch, n, road) if k else 'нет прогона', div])
    header = ['batch', 'sentence', 'sentence text', 'road', 'program', 'writer', 'deriver', 'kernel', 'verdict', 'divergence']
    out_name = 'VERDICTS-' + PREFIX.strip('-') + '.tsv' if PREFIX else 'VERDICTS.tsv'
    with open(ROOT / out_name, 'w', encoding='utf-8') as f:
        f.write('\t'.join(header) + '\n')
        for r in out_rows: f.write('\t'.join(str(x) for x in r) + '\n')
    print('rows:', len(out_rows), '; divergences:', sum(1 for r in out_rows if r[-1]), '; with verdict:', sum(1 for r in out_rows if r[-2] != 'нет прогона'))

if __name__ == '__main__':
    main()
