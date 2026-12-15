# Read-only: count the 529 positions in the normative appendix, check the lmx-dev catalogue anchors, and collect power examples with their values (haiku, stage V).
import json
import re

ROOT = 'C:/Nyasha_Planet/LMX'
DOCS = ROOT + '/docs'
SPEC = DOCS + '/spec/TENSOR_EXPRESSIONS.md'


def read(p):
    return open(p, 'rb').read().decode('utf-8', 'replace').split('\n')


spec = read(SPEC)
start = None
for i, ln in enumerate(spec):
    if 'id="operator-inventory"' in ln or re.match(r'^#+ .*(Приложение A|Appendix A)', ln):
        start = i
        break
print('appendix anchor/heading at line', (start + 1) if start is not None else 'NOT FOUND')
if start is not None:
    body = spec[start:]
    rows = [ln for ln in body if ln.startswith('|')]
    numbered = [ln for ln in body if re.match(r'^\s*\|?\s*\d{1,3}\s*\|', ln)]
    ids = re.findall(r'`([A-Za-z][A-Za-z0-9_.\-]*)`', '\n'.join(body))
    print('table rows after anchor:', len(rows), '| rows starting with a number:', len(numbered))
    nums = []
    for ln in numbered:
        m = re.match(r'^\s*\|?\s*(\d{1,3})\s*\|', ln)
        if m:
            nums.append(int(m.group(1)))
    print('numbered rows: first', nums[:3], 'last', nums[-3:] if nums else None,
          'count', len(nums), 'unique', len(set(nums)),
          'contiguous 1..N', (sorted(set(nums)) == list(range(1, len(set(nums)) + 1))) if nums else None)
    print('sample rows:')
    for ln in numbered[:3]:
        print('   ', ln[:150])

print('== lmx-dev catalogue entries: check the anchors in the target files')
cat = json.load(open(ROOT + '/tools/lmx_dev/catalogue.json', encoding='utf-8'))
entries = []


def walk(o):
    if isinstance(o, dict):
        if 'source' in o and 'id' in o:
            entries.append(o)
        for v in o.values():
            walk(v)
    elif isinstance(o, list):
        for v in o:
            walk(v)


walk(cat)
for e in entries:
    src = e['source']
    path, _, frag = src.partition('#')
    full = ROOT + '/' + path
    text = '\n'.join(read(full)) if __import__('os').path.isfile(full) else None
    if text is None:
        print('  MISSING FILE', e['id'], src)
        continue
    has = (('id="%s"' % frag) in text) or (('{#%s}' % frag) in text)
    if not has and frag:
        # heading slug match
        slugs = []
        for ln in text.split('\n'):
            m = re.match(r'^#{1,6} (.+)$', ln)
            if m:
                s = re.sub(r'[^\w\- ]+', '', m.group(1).strip().lower(), flags=re.UNICODE).replace(' ', '-')
                slugs.append(s)
        has = frag in slugs
    print('  %-16s %-60s anchor=%s' % (e['id'], src[:60], 'OK' if has or not frag else 'MISSING'))

print('== power examples and their stated values (WT docs, lines containing the example)')
pat = re.compile(r'2 \*\* 3 \*\* 2|-2 \*\* 2|2 \*\* -2|2 \* 3 \*\* 2|2 \*\* 3 \* 4')
hits = []
for dp, _, fns in __import__('os').walk(DOCS):
    for fn in fns:
        if not fn.endswith(('.md', '.json', '.tsv')):
            continue
        full = dp + '/' + fn
        if '/tasks/' in full.replace('\\', '/'):
            continue
        for n, ln in enumerate(read(full), 1):
            if pat.search(ln):
                hits.append((full.replace('\\', '/').replace(ROOT + '/', ''), n, ln.strip()[:170]))
print('  hits outside docs/tasks archives:', len(hits))
for h in hits[:60]:
    print('   ', h[0], h[1], '|', h[2])
