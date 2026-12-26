import subprocess, re, os, collections, json, sys

ROOT = 'C:/Nyasha_Planet/LMX'
OUT_TSV = os.path.join(ROOT, 'dev/k3-work/finder/LINKS-LIVING-20261226.tsv')
SUMMARY = 'C:/Users/mtkra/AppData/Local/Temp/claude/s/427285794013/scratchpad/living_summary.json'

PROSE = {'.md', '.txt', '.html', '.htm', '.rst'}
SEMI_COMMENT = {'.ini', '.asm', '.s', '.lisp', '.el', '.cfg', '.toml'}
LMX_EXT = {'.lm2', '.lm3', '.lm1'}
TOKEN = re.compile(r"LMX_blog/[^\s`'\"<>()\[\]{}|,]*")
MD_LINK = re.compile(r"\]\(([^)\s]*)\)")
REF_DEF = re.compile(r"^\s*\[[^\]]+\]:\s")
QWORDS = ('дословно', 'слова автора')
RECORD_PAT = re.compile(r'(\.archive|\.patch$|\.diff$|\.tsv$|\.json$)')

def ext_of(path):
    b = os.path.basename(path)
    i = b.rfind('.')
    return b[i:].lower() if i > 0 else ''

def target_of(tok):
    t = tok.split('#', 1)[0]
    t = re.sub(r'[:][0-9][0-9\u2013\-,]*$', '', t)
    t = t.rstrip('.,:;!?')
    return t[len('LMX_blog/'):] if t.startswith('LMX_blog/') else t

def classify(path, line, p):
    ext = ext_of(path)
    before = line[:p]
    if re.search(r'https?://\S*$', before):
        return 5
    for m in MD_LINK.finditer(line):
        if m.start(1) <= p < m.end(1):
            tgt = m.group(1)
            if tgt.startswith('http'):
                return 5
            return 2 if '#' in tgt else 1
    if '<!--' in before:
        return 4
    if ext not in PROSE:
        st = line.lstrip()
        if st.startswith('#') or st.startswith('//'):
            return 4
        if st.startswith(';') and (ext in SEMI_COMMENT or (ext not in LMX_EXT and ext != '')):
            return 4
    if REF_DEF.match(line):
        return 6
    if ext not in PROSE and p > 0 and line[p - 1] in '"\'':
        return 6
    if ext not in PROSE:
        return 6
    return 3

def is_living(p):
    b = os.path.basename(p)
    if p in ('AGENTS.md', 'AGENT_RULES.md', 'READ.ME', 'work_plan.md'):
        return True
    if b.startswith('to_') and b.endswith('.md') and 'archive' not in b:
        return True
    if p.startswith(('html/', 'docs/', 'tools/')):
        return True
    if p.startswith('tests/'):
        return True
    if p.startswith('lmx-dev/') and not p.startswith(('lmx-dev/old/', 'lmx-dev/kernel-3/')):
        return True
    if p.startswith('dev/k3-actors/fable/'):
        return True
    if p in ('dev/k3-work/CLOUD.md', 'dev/k3-work/START.md'):
        return True
    if p.startswith('dev/') and (b.startswith('TO-') or b.startswith('FROM-')):
        return True
    return False

def is_record_strict(p):
    if p.startswith(('steps/', 'seed/', 'lmx-dev/old/')):
        return True
    if RECORD_PAT.search(p) or re.search(r'(^|/)(provenance|pins)(/|\.|$)', p) or re.search(r'(^|/)witnesses/', p) or '.archive' in p:
        return True
    return False

def is_record(p):
    if p.startswith(('steps/', 'seed/', 'lmx-dev/old/')):
        return True
    if p.startswith('dev/'):
        return True
    if RECORD_PAT.search(p) or re.search(r'(^|/)(provenance|pins)(/|\.|$)', p) or re.search(r'(^|/)witnesses/', p) or '.archive' in p:
        return True
    return False

def para_flags(lines):
    """for each line index: (paragraph-level quote-word flag for '>' lines and for the group above a fence)"""
    n = len(lines)
    flag = [False] * n
    i = 0
    while i < n:
        if lines[i].strip() == '':
            i += 1
            continue
        j = i
        while j < n and lines[j].strip() != '':
            j += 1
        block = '\n'.join(lines[i:j])
        f = any(w in block for w in QWORDS)
        for k in range(i, j):
            flag[k] = f
        i = j
    return flag

def process(path, text):
    lines = text.splitlines()
    pflag = para_flags(lines)
    out = []
    in_fence = False
    fence_quote = False
    for i, line in enumerate(lines):
        st = line.strip()
        if st.startswith('```'):
            if not in_fence:
                in_fence = True
                lang = st[3:].strip().lower()
                fence_quote = (lang == 'text') and pflag_above(lines, i)
            else:
                in_fence = False
                fence_quote = False
            continue
        if 'LMX_blog/' not in line:
            continue
        for m in TOKEN.finditer(line):
            p = m.start()
            form = classify(path, line, p)
            tgt = target_of(m.group(0))
            if in_fence:
                q = 1 if fence_quote else 0
            elif line.lstrip().startswith('>') and pflag[i]:
                before = line[:p]
                closed = ('»' in before or '”' in before) and (before.count('«') <= before.count('»'))
                q = 0 if closed else 1
            else:
                q = 0
            out.append((i + 1, form, tgt, q))
    return out

def pflag_above(lines, i):
    """the contiguous non-blank group directly above line i (fence opening)"""
    k = i - 1
    buf = []
    while k >= 0 and lines[k].strip() != '':
        buf.append(lines[k])
        k -= 1
    block = '\n'.join(buf)
    return any(w in block for w in QWORDS)

def main():
    tracked = subprocess.run(['git', '-C', ROOT, 'ls-files'], capture_output=True, text=True).stdout.splitlines()
    existing = set()
    blog = os.path.join(ROOT, 'LMX_blog')
    for dp, dn, fn in os.walk(blog):
        for f in fn:
            existing.add(os.path.relpath(os.path.join(dp, f), blog).replace('\\', '/'))

    living_files = [p for p in tracked if is_living(p) and not is_record_strict(p)]
    # records that are living-looking but excluded by record rule are listed separately below
    excluded_as_record = [p for p in tracked if is_living(p) and is_record_strict(p)]

    # design files referenced by living files (one level)
    design_refs = set()
    for p in living_files:
        try:
            t = open(os.path.join(ROOT, p), 'rb').read().decode('utf-8', errors='replace')
        except OSError:
            continue
        for m in re.finditer(r'design/[\w./\-]+', t):
            cand = m.group(0).rstrip('.,:;)')
            if cand in tracked:
                design_refs.add(cand)
    design_living = sorted(d for d in design_refs if not is_record_strict(d))
    living_set = sorted(set(living_files) | set(design_living))
    living_set_global = set(living_set)

    kernel_list = sorted(p for p in tracked if (p.startswith('lmx-dev/kernel-3/') or p.startswith('src/')))
    rows = []
    per_file = collections.Counter()
    for p in living_set:
        try:
            data = open(os.path.join(ROOT, p), 'rb').read()
        except OSError:
            continue
        if b'\0' in data[:8000] or b'LMX_blog/' not in data:
            continue
        text = data.decode('utf-8', errors='replace')
        for ln, form, tgt, q in process(p, text):
            rows.append((p, ln, form, tgt, q))
            per_file[p] += 1

    os.makedirs(os.path.dirname(OUT_TSV), exist_ok=True)
    with open(OUT_TSV, 'w', encoding='utf-8', newline='') as out:
        out.write('файл\tстрока\tформа\tцель\tquote\n')
        for p, ln, form, tgt, q in rows:
            out.write(f'{p}\t{ln}\t{form}\t{tgt}\t{q}\n')

    by_form = collections.Counter(r[2] for r in rows)
    by_form_q = collections.Counter((r[2], r[4]) for r in rows)
    q1 = sum(1 for r in rows if r[4] == 1)
    q0 = len(rows) - q1
    top = collections.defaultdict(lambda: [0, set()])
    for p, ln, form, tgt, q in rows:
        seg = p.split('/', 1)[0] if '/' in p else '(root)'
        top[seg][0] += 1
        top[seg][1].add(p)

    missing = collections.Counter()
    for p, ln, form, tgt, q in rows:
        if tgt == '' or tgt.endswith('/'):
            missing['(not a file name): ' + (tgt or '(empty)')] += 1
        elif tgt not in existing:
            missing[tgt] += 1

    # records (count for reference, by top folder), and kernel list
    rec_top = collections.defaultdict(lambda: [0, 0])
    for p in tracked:
        if p in living_set_global:
            continue
        if p.startswith('lmx-dev/kernel-3/') or p.startswith('src/'):
            continue
        try:
            data = open(os.path.join(ROOT, p), 'rb').read()
        except OSError:
            continue
        if b'\0' in data[:8000]:
            continue
        n = data.count(b'LMX_blog/')
        if n:
            seg = p.split('/', 1)[0] if '/' in p else '(root)'
            rec_top[seg][0] += n
            rec_top[seg][1] += 1

    kernel_occ = {}
    for p in kernel_list:
        try:
            data = open(os.path.join(ROOT, p), 'rb').read()
        except OSError:
            continue
        if b'\0' in data[:8000]:
            continue
        n = data.count(b'LMX_blog/')
        if n:
            kernel_occ[p] = n

    summary = {
        'living_files_listed': len(living_set),
        'living_files_with_refs': len(per_file),
        'living_occ': len(rows),
        'by_form': {str(k): v for k, v in sorted(by_form.items())},
        'by_form_quote': {f'{k[0]}|q{k[1]}': v for k, v in sorted(by_form_q.items())},
        'quote1': q1, 'quote0': q0,
        'top': {k: [v[0], len(v[1])] for k, v in sorted(top.items(), key=lambda x: -x[1][0])},
        'missing': missing.most_common(),
        'missing_names_n': len(missing),
        'design_living': design_living,
        'excluded_as_record_in_living_rules': excluded_as_record,
        'records_top': {k: v for k, v in sorted(rec_top.items(), key=lambda x: -x[1][0])},
        'kernel_src_files_with_refs': kernel_occ,
        'kernel_src_occ': sum(kernel_occ.values()),
    }
    with open(SUMMARY, 'w', encoding='utf-8') as fh:
        json.dump(summary, fh, ensure_ascii=False, indent=1)
    print('done', len(rows))

if __name__ == '__main__':
    main()
