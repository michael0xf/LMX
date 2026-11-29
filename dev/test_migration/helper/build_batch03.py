import io, os, re, hashlib, json
NL = chr(10)
ROOT = r'C:\Nyasha_Planet\LMX'
OUT = os.path.join(ROOT, 'dev', 'test_migration', 'helper', 'batches', '04', 'selfbuild', 'tests', 'graph')
FILES = [
 'admission_structure_index', 'admission_structure_snapshot', 'admission_structure_type_refused',
 'admission_structure_values', 'ambig_place_structure', 'atom_path_write', 'atom_unknown_refused',
 'bind_place_chain_fallback', 'bind_place_chain_reference_pass', 'bind_place_chain_reference_read',
 'bind_place_code_autofill_kind', 'bind_place_code_autofill_nested', 'bind_place_code_autofill_own',
 'bind_place_code_autofill_private', 'bind_place_code_autofill_read', 'bind_place_code_autofill_repeat',
 'bind_place_code_autofill_source_private', 'bind_place_computed_context', 'bind_place_computed_default',
 'bind_place_computed_once',
]
GDIR = os.path.join(ROOT, 'selfbuild', 'tests', 'graph')
os.makedirs(OUT, exist_ok=True)

def area_name(fn_name):
    parts = fn_name.split('_')
    return ''.join(p[:1].upper() + p[1:] for p in parts) + 'Area'

def migrate(name):
    src = io.open(os.path.join(GDIR, name + '.lm3'), encoding='utf-8', newline='').read()
    lines = src.split(NL)
    out = []
    i = 0
    n = len(lines)
    main_body = None
    while i < n:
        l = lines[i]
        m = re.match(r'fn: ([A-Za-z_][A-Za-z0-9_]*) \((.*)\)\s*([A-Za-z_@.\[\][0-9]*)\s*$', l.strip())
        if m:
            fnname, formals, ret = m.group(1), m.group(2).strip(), m.group(3).strip()
            area = area_name(fnname)
            j = i + 1
            body = []
            while j < n and (lines[j].startswith(' ') or lines[j].strip() == '') and lines[j].strip() != 'end: ' + fnname:
                body.append(lines[j])
                j += 1
            while body and body[0].strip() == '':
                body.pop(0)
            while body and body[-1].strip() == '':
                body.pop()
            out.append('@: ' + area + ' (')
            if formals:
                out.append('    ' + formals)
            if ret:
                out.append('    return: ' + ret)
            out.append('    ' + fnname + '(')
            out.extend('    ' + b if b.strip() else b for b in body)
            out.append('    )')
            out.append(')')
            if j < n and lines[j][:1] not in (' ', '') and not lines[j].strip().startswith('end:'):
                i = j
            else:
                i = j + 1
            continue
        m2 = re.match(r'sub: ([A-Za-z_][A-Za-z0-9_]*) \(([^)]*)\)\s*(\((.*)\))?\s*$', l.strip())
        if m2 and m2.group(1) == 'main':
            j = i + 1
            body = []
            while j < n and (lines[j].startswith(' ') or lines[j].strip() == '') and lines[j].strip() != 'end: main':
                body.append(lines[j])
                j += 1
            while body and body[0].strip() == '':
                body.pop(0)
            while body and body[-1].strip() == '':
                body.pop()
            main_body = body
            if j < n and lines[j][:1] not in (' ', '') and not lines[j].strip().startswith('end: main'):
                i = j
            else:
                i = j + 1
            continue
        if l.strip() == 'main()':
            i += 1
            continue
        out.append(l)
        i += 1
    t = NL.join(out)
    if main_body is not None:
        t += NL + '@: MainArea (' + NL + '    main(' + NL + NL.join('    ' + b if b.strip() else b for b in main_body) + NL + '    )' + NL + ')' + NL + 'MainArea' + chr(92) + 'main()'
    t = NL.join([l for l in t.split(NL) if l.strip() != '@: shared node[0]'])
    t = t.replace('shared' + chr(92) + 'Observed' + chr(92), 'Observed' + chr(92))
    t = t.replace('shared' + chr(92), 'Observed' + chr(92))
    # sibling bare calls -> Area-qualified calls (rule 6); restore the emitted header lines afterwards
    for fname in sorted(set(re.findall(r'fn: ([A-Za-z_][A-Za-z0-9_]*)', src))):
        a = area_name(fname)
        t = re.sub(r'(?<![A-Za-z0-9_' + chr(92)*2 + r'])' + fname + r'(?=\()', lambda mm: a + chr(92) + fname, t)
        t = t.replace('    ' + a + chr(92) + fname + '(', '    ' + fname + '(')
    # root call: single qualified MainArea\main() as the last line
    tl = t.rstrip(NL).split(NL)
    if 'main()' in tl[-1]:
        tl = tl[:-1]
    tl.append('MainArea' + chr(92) + 'main()')
    t = NL.join(tl) + NL

    # rule 22.2/27: the root collector group ( Observed: fields ) -> real DATA record
    def collector(m):
        fields = '; '.join(l.strip() for l in m.group(1).split(NL) if l.strip() and l.strip() != 'Observed:')
        return '@: Observed (' + fields + ')'
    t = re.sub(r'\(' + NL + r'[ \t]*(Observed:' + NL + r'(?:[ \t]+[^\n]*' + NL + r'|\n)*)\)', collector, t)
    return t

hashes = {}
for name in FILES:
    t = migrate(name)
    dst = os.path.join(OUT, name + '.lm3')
    io.open(dst, 'wb').write(t.encode('utf-8'))
    hashes[name] = hashlib.sha256(t.encode('utf-8')).hexdigest()
    print('migrated', name)
json_out = {n: hashes[n] for n in FILES}
io.open(os.path.join(ROOT, 'dev', 'test_migration', 'helper', 'batch03_hashes.json'), 'w',
        encoding='utf-8').write(json.dumps(json_out, indent=1))
print('hashes written')
