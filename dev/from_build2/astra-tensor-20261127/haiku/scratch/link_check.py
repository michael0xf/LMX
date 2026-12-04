# Read-only link check of the tensor documents, at their delivered location (payload) and their working-tree location (haiku, stage B/V).
import os
import re

REPO_DOCS = 'C:/Nyasha_Planet/LMX/docs'
PAYLOAD_DOCS = 'C:/Nyasha_Planet/LMX/docs/tasks/27-Nov-2026/docs'
LINK = re.compile(r'\]\(([^)\s]+)\)')
ANCHOR_DEF = re.compile(r'<a id="([^"]+)"')


def slug(heading):
    s = heading.strip().lower()
    s = re.sub(r'[^\w\- ]+', '', s, flags=re.UNICODE)
    return s.replace(' ', '-')


def anchors_of(path):
    try:
        text = open(path, 'rb').read().decode('utf-8', 'replace')
    except OSError:
        return set()
    found = set(ANCHOR_DEF.findall(text))
    for line in text.split('\n'):
        m = re.match(r'^#{1,6} (.+)$', line)
        if m:
            found.add(slug(m.group(1)))
    return found


def check(label, root, rel):
    path = os.path.join(root, rel)
    if not os.path.isfile(path):
        print(f'== {label}: file missing: {rel} under {root}')
        return
    text = open(path, 'rb').read().decode('utf-8', 'replace')
    base = os.path.dirname(path)
    targets = LINK.findall(text)
    broken, ok, anchor_bad = [], 0, []
    for t in targets:
        if t.startswith(('http://', 'https://', 'mailto:')):
            continue
        if t.startswith('#'):
            target_file, frag = path, t[1:]
        else:
            if '#' in t:
                p, frag = t.split('#', 1)
            else:
                p, frag = t, None
            target_file = os.path.normpath(os.path.join(base, p))
        if not os.path.exists(target_file):
            broken.append(t)
            continue
        if frag and target_file.endswith('.md'):
            if frag in anchors_of(target_file):
                ok += 1
            else:
                anchor_bad.append(t)
        else:
            ok += 1
    print(f'== {label}: links={len(targets)} ok={ok} broken_file={len(broken)} missing_anchor={len(anchor_bad)}')
    for t in broken[:25]:
        print('   BROKEN FILE  ', t)
    for t in anchor_bad[:25]:
        print('   MISSING ANCHOR', t)


check('payload plan (delivered location)', PAYLOAD_DOCS, 'tasks/LMX_tensor_implementation_plan_2026-11-27.md')
check('WT map docs/TENSOR_IMPLEMENTATION_PLAN.md', REPO_DOCS, 'TENSOR_IMPLEMENTATION_PLAN.md')
check('payload TENSOR_UPDATE (delivered)', PAYLOAD_DOCS, 'TENSOR_UPDATE_2026-11-27.md')
check('WT TENSOR_UPDATE', REPO_DOCS, 'TENSOR_UPDATE_2026-11-27.md')
check('WT ARRAY_EXPRESSION_INTEGRATION', REPO_DOCS, 'ARRAY_EXPRESSION_INTEGRATION.md')
check('WT spec/README.md', REPO_DOCS, 'spec/README.md')
check('payload spec/README.md (delivered)', PAYLOAD_DOCS, 'spec/README.md')
