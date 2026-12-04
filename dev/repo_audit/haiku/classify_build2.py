import re
import collections

CAND = 'C:/Nyasha_Planet/LMX/dev/repo_audit/haiku/build2-folder-examples.tsv'
OUT = 'C:/Nyasha_Planet/LMX/dev/repo_audit/haiku/build2-folder-classes.tsv'

# Rules are applied in order; the first match decides the category. They are name-based guesses,
# verified only by the sample file names in build2-folder-examples.tsv.
RULES = [
    ('environment', r'^lmx_dev$|venv'),
    ('copy-or-run-tree', r'ports|dry|replay|-build|^build|preflight|published|-wt|worktree|fix250|docs-unified|doc-review|docreview|opus-followup|reg-slices|oracle|coverage|check-lmx|static-check|scope-kernel|sandbox|stage-|candidate|generationchain|-pw$|-pf-lines'),
    ('agent-work', r'(^|-)(sol|sonnet|opus|haiku|helper|astra|coder|fable|codex)(-|$)'),
]

TOPIC = [
    ('pointer_forms', r'pointer|pf|link|array|structure|address|formal'),
    ('structural_call', r'call|actual|argument|compiled|scope|admission|declaration|arg'),
    ('expressions', r'expression|comma|group|operator|typed|dense|literal|assign|ternary|update|sign|operand|c-op'),
    ('test_migration', r'migration'),
    ('acceptance', r'accept'),
]

def classify(name):
    for cat, pat in RULES:
        if re.search(pat, name):
            return cat
    return 'unclear'

def suggest(name, cat):
    if cat != 'agent-work':
        return '-'
    agent = None
    for a in ('haiku', 'sonnet', 'helper', 'opus', 'sol', 'astra', 'coder', 'fable', 'codex'):
        if re.search(r'(^|-)' + a + r'(-|$)', name):
            agent = a
            break
    topic = 'misc'
    for t, pat in TOPIC:
        if re.search(pat, name):
            topic = t
            break
    return f'dev/{topic}/{agent or "?"} (guess)'

rows = []
for line in open(CAND, encoding='utf-8'):
    parts = line.rstrip('\n').split('\t')
    if len(parts) < 2:
        continue
    count, name = int(parts[0]), parts[1]
    example = parts[2].strip() if len(parts) > 2 else ''
    cat = classify(name)
    rows.append((count, name, cat, suggest(name, cat), example))

agg = collections.OrderedDict()
for count, name, cat, sug, ex in rows:
    agg.setdefault(cat, [0, 0])
    agg[cat][0] += 1
    agg[cat][1] += count

with open(OUT, 'w', encoding='utf-8', newline='\n') as f:
    f.write('count\tfolder\tcategory\tsuggested_dev_folder\texamples\n')
    for count, name, cat, sug, ex in rows:
        f.write(f'{count}\t{name}\t{cat}\t{sug}\t{ex}\n')

print('folders:', len(rows), 'candidate files:', sum(r[0] for r in rows))
for cat, (n, c) in agg.items():
    print(f'{cat}: folders={n} files={c}')
print('--- unclear folders (count, name):')
for count, name, cat, sug, ex in rows:
    if cat == 'unclear':
        print(count, name)
