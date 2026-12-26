import subprocess, re, os, sys, collections, json

ROOT = 'C:/Nyasha_Planet/LMX'
OUT_TSV = os.path.join(ROOT, 'dev/k3-work/finder/LINKS-COUNT-20261226.tsv')
SUMMARY = 'C:/Users/mtkra/AppData/Local/Temp/claude/s/427285794013/scratchpad/links_summary.json'

PROSE = {'.md', '.txt', '.html', '.htm', '.rst'}
# extensions where ';' at line start is a comment (not LMX separator syntax)
SEMI_COMMENT = {'.ini', '.asm', '.s', '.lisp', '.el', '.cfg', '.toml'}
LMX_EXT = {'.lm2', '.lm3', '.lm1'}

TOKEN = re.compile(r"LMX_blog/[^\s`'\"<>()\[\]{}|,]*")
MD_LINK = re.compile(r"\]\(([^)\s]*)\)")
REF_DEF = re.compile(r"^\s*\[[^\]]+\]:\s")

def ext_of(path):
    b = os.path.basename(path)
    i = b.rfind('.')
    return b[i:].lower() if i > 0 else ''

def is_binary(data):
    return b'\0' in data[:8000]

def target_of(tok):
    t = tok.split('#', 1)[0]
    t = re.sub(r'[:][0-9][0-9\u2013\-,]*$', '', t)
    t = t.rstrip('.,:;!?')
    t = t[len('LMX_blog/'):] if t.startswith('LMX_blog/') else t
    return t

def group_of(path):
    if path.startswith('lmx-dev/old/'):
        return 'old'
    if path.startswith('LMX_blog/'):
        return 'blog'
    if re.search(r'(^|/)(provenance|pins)(/|\.|$)', path) or re.search(r'(^|/)witnesses/.*records', path):
        return 'pins'
    if path.startswith('lmx-dev/kernel-3/') or path.startswith('src/'):
        return 'kernel'
    return 'main'

def classify(path, line, p, in_text_fence, near_dословно, prev_dословно):
    ext = ext_of(path)
    before = line[:p]
    after_tok = before
    # (5) URL to GitLab/GitHub
    if re.search(r'https?://\S*$', before):
        return 5, 'url'
    # (1)/(2) relative markdown link: match inside ](...)
    for m in MD_LINK.finditer(line):
        if m.start(1) <= p < m.end(1):
            tgt = m.group(1)
            if tgt.startswith('http'):
                return 5, 'url'
            return (2 if '#' in tgt else 1), 'mdlink'
    # (4) comment
    if '<!--' in before and (ext in PROSE or ext == '' or True):
        return 4, 'html-comment'
    if ext not in PROSE:
        st = line.lstrip()
        if st.startswith('#') or st.startswith('//'):
            return 4, 'code-comment'
        if st.startswith(';') and (ext in SEMI_COMMENT or (ext not in LMX_EXT and ext not in PROSE and ext != '')):
            return 4, 'code-comment'
    # (6) reference-style definition
    if REF_DEF.match(line):
        return 6, 'ref-def'
    # (6) string literal in code
    if ext not in PROSE and p > 0 and line[p - 1] in '"\'':
        return 6, 'code-string'
    if ext not in PROSE:
        return 6, 'code-other'
    # (3) bare path in prose
    return 3, 'prose'

FORM_NAMES = {
    1: 'markdown link (relative)',
    2: 'markdown link with anchor',
    3: 'bare path in prose',
    4: 'comment (code or HTML)',
    5: 'GitLab/GitHub URL',
    6: 'other (ref-def, code string, code other)',
}

def main():
    files = subprocess.run(['git', '-C', ROOT, 'ls-files'], capture_output=True, text=True).stdout.splitlines()
    existing = set()
    blog_dir = os.path.join(ROOT, 'LMX_blog')
    for dp, dn, fn in os.walk(blog_dir):
        for f in fn:
            rel = os.path.relpath(os.path.join(dp, f), blog_dir).replace('\\', '/')
            existing.add(rel)

    rows = []           # (path, line_no, form, kind, target, quote, group)
    files_with_refs = collections.defaultdict(set)
    file_hits = collections.Counter()

    for path in files:
        full = os.path.join(ROOT, path)
        try:
            with open(full, 'rb') as fh:
                data = fh.read()
        except OSError:
            continue
        if is_binary(data):
            continue
        if b'LMX_blog/' not in data:
            continue
        text = data.decode('utf-8', errors='replace')
        lines = text.splitlines()
        in_fence = False
        fence_text = False
        dословно_recent = -10
        for i, line in enumerate(lines):
            st = line.strip()
            if st.startswith('```'):
                if not in_fence:
                    in_fence = True
                    fence_text = (st[3:].strip().lower() == 'text')
                else:
                    in_fence = False
                    fence_text = False
                continue
            if 'дословно' in line:
                dословно_recent = i
            if not any(True for _ in [0]):
                pass
            if 'LMX_blog/' not in line:
                continue
            quote_block = in_fence and fence_text
            quote_gt = line.lstrip().startswith('>') and (i - dословно_recent) <= 3
            quote = 1 if (quote_block or quote_gt) else 0
            for m in TOKEN.finditer(line):
                p = m.start()
                form, kind = classify(path, line, p, in_fence, False, False)
                tgt = target_of(m.group(0))
                rows.append((path, i + 1, form, kind, tgt, quote, group_of(path)))
                files_with_refs[(group_of(path), form)].add(path)

    # write full list
    os.makedirs(os.path.dirname(OUT_TSV), exist_ok=True)
    with open(OUT_TSV, 'w', encoding='utf-8', newline='') as out:
        out.write('файл\tстрока\tформа\tцель\tquote\n')
        for path, ln, form, kind, tgt, quote, grp in rows:
            out.write(f'{path}\t{ln}\t{form}\t{tgt}\t{quote}\n')

    # aggregates
    main_rows = [r for r in rows if r[6] == 'main']
    by_form = collections.defaultdict(lambda: [0, set()])
    for path, ln, form, kind, tgt, quote, grp in main_rows:
        by_form[form][0] += 1
        by_form[form][1].add(path)
    total_occ = len(main_rows)
    total_files = len({r[0] for r in main_rows})

    top = collections.defaultdict(lambda: [0, set()])
    for path, ln, form, kind, tgt, quote, grp in main_rows:
        seg = path.split('/', 1)[0] if '/' in path else '(root)'
        top[seg][0] += 1
        top[seg][1].add(path)

    examples = collections.defaultdict(list)
    kinds = collections.Counter()
    for path, ln, form, kind, tgt, quote, grp in rows:
        kinds[(grp, form, kind)] += 1
        if len(examples[(grp, form)]) < 2:
            examples[(grp, form)].append(f'{path}:{ln} -> {tgt}')

    missing = collections.Counter()
    missing_all = collections.Counter()
    for path, ln, form, kind, tgt, quote, grp in rows:
        if tgt == '' or tgt.endswith('/'):
            name = tgt or '(empty)'
        else:
            name = tgt
        if name in ('(empty)',) or name.endswith('/'):
            missing_all['(not a file name): ' + name] += 1
            continue
        if name not in existing:
            missing_all[name] += 1
            if grp == 'main':
                missing[name] += 1

    sep = {}
    for g in ['old', 'blog', 'pins', 'kernel']:
        sep[g] = {'occ': sum(1 for r in rows if r[6] == g),
                  'files': sorted({r[0] for r in rows if r[6] == g})}

    ext6 = collections.Counter(ext_of(r[0]) or '(none)' for r in main_rows if r[2] == 6)
    quotes = sum(1 for r in rows if r[5] == 1)
    grp_files = {g: len({r[0] for r in rows if r[6] == g}) for g in ['main','old','blog','pins','kernel']}
    all_files = len({r[0] for r in rows})
    with open(os.path.join(ROOT,'dev/k3-work/finder/LINKS-COUNT-SEPARATED-20261226.tsv'),'w',encoding='utf-8',newline='') as sepout:
        sepout.write('группа\tфайл\tвхождения\n')
        cnt = collections.Counter((r[6], r[0]) for r in rows if r[6] != 'main')
        for (g, f), n in sorted(cnt.items()):
            sepout.write(f'{g}\t{f}\t{n}\n')
    with open(os.path.join(ROOT,'dev/k3-work/finder/LINKS-MISSING-20261226.tsv'),'w',encoding='utf-8',newline='') as mout:
        mout.write('имя\tвхождения_всего\tвхождения_основные\n')
        allc = collections.Counter(r[4] for r in rows)
        for name, n in sorted(missing_all.items(), key=lambda x: -x[1]):
            mout.write(f'{name}\t{n}\t{missing.get(name,0)}\n')
    summary_extra = {'ext_form6_main': dict(ext6.most_common()), 'quote_occ_all': quotes, 'files_by_group': grp_files, 'files_all_groups': all_files, 'missing_names_n': len(missing_all)}
    summary = {
        'total_occ_main': total_occ,
        'total_files_main': total_files,
        'by_form': {str(k): {'occ': v[0], 'files': len(v[1])} for k, v in sorted(by_form.items())},
        'top': {k: {'occ': v[0], 'files': len(v[1])} for k, v in sorted(top.items(), key=lambda x: -x[1][0])},
        'examples': {f'{g}|{f}': ex for (g, f), ex in examples.items()},
        'kinds': {f'{g}|{f}|{k}': n for (g, f, k), n in kinds.items()},
        'missing_main': dict(missing.most_common()),
        'missing_all_n': len(missing_all),
        'sep': sep,
        'all_occ': len(rows),
    }
    summary.update(summary_extra)
    with open(SUMMARY, 'w', encoding='utf-8') as fh:
        json.dump(summary, fh, ensure_ascii=False, indent=1)
    print(json.dumps({k: v for k, v in summary.items() if k not in ('examples', 'kinds', 'sep')}, ensure_ascii=False, indent=1)[:6000])
    print('separated:', {g: (v['occ'], len(v['files'])) for g, v in sep.items()})

if __name__ == '__main__':
    main()
