# coder: check every relative link of the Markdown files under given directories (and files) against the working
# tree: the target file must exist; an anchor is not checked. Fenced code blocks are skipped.
#   python -I docs_links_check.py REPO DIR_OR_FILE ...
import io
import os
import re
import sys

repo = sys.argv[1]
targets = []
for item in sys.argv[2:]:
    full = os.path.join(repo, item)
    if os.path.isdir(full):
        for base, dirs, names in os.walk(full):
            dirs[:] = sorted(d for d in dirs if d != '.git')
            targets += [os.path.join(base, name) for name in sorted(names) if name.endswith('.md')]
    else:
        targets.append(full)
total = broken = 0
for path in targets:
    text = io.open(path, encoding='utf-8').read()
    text = re.sub(r'(?ms)^(`{3,}).*?^\1[ \t]*$', '', text)
    rel = os.path.relpath(path, repo).replace('\\', '/')
    for match in re.finditer(r'\]\(([^)\s]+)\)', text):
        target = match.group(1)
        if '://' in target or target.startswith('mailto:'):
            continue
        total += 1
        file = target.split('#', 1)[0]
        if not file:
            continue
        dest = os.path.normpath(os.path.join(os.path.dirname(path), file))
        if not os.path.exists(dest):
            broken += 1
            line = text.count('\n', 0, match.start()) + 1
            print('   broken: %s:%d -> %s' % (rel, line, target))
print('markdown files %d | relative links %d | broken %d' % (len(targets), total, broken))
sys.exit(1 if broken else 0)
