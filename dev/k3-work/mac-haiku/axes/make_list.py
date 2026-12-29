#!/usr/bin/env python3
# texts-list (mac-haiku, 29 December 2026; mac-numbers' request): the programs of the folders of the counting list, one a line `path TAB entry`
# for texts.sh (paths from the root of the checkout). Only .lm2 and .lmx files (the .lm3 parts are not in it). The entry is `Group\run` for the
# first top-level group that has a method run: at four spaces; empty where there is none (texts.sh then takes the file's root code, or says it
# is not prepared). Run from the root: python3 -B dev/k3-work/mac-haiku/axes/make_list.py > dev/k3-work/mac-haiku/axes/texts-list.tsv
import re, subprocess, sys
FOLDERS = ['lmx-dev/libraries/', 'docs/com.mtk.map/', 'docs/core_catalog/', 'docs/spec/patterns/', 'tests/doc_examples/site/']
HEAD = re.compile(r'^([A-Za-z_][A-Za-z0-9_]*):\s*$')
RUN = re.compile(r'^    run:\s*$')
NOT_GROUPS = {'end', 'include', 'import', 'immutable', 'independent', 'return', 'os', 'c', 'sys', 'py'}

def entry_of(text):
    lines = text.split('\n')
    for i, ln in enumerate(lines):
        m = HEAD.match(ln)
        if not m or m.group(1) in NOT_GROUPS:
            continue
        for nxt in lines[i + 1:]:
            if nxt and not nxt.startswith((' ', '\t', '#')):
                break
            if RUN.match(nxt):
                return m.group(1) + '\\run'
    return ''

tracked = subprocess.run(['git', 'ls-files'], capture_output=True, text=True, check=True).stdout.split('\n')
files = sorted({f for f in tracked if f.endswith(('.lm2', '.lmx')) and any(f.startswith(p) for p in FOLDERS)})
out, with_entry = [], 0
for f in files:
    with open(f, encoding='utf-8', errors='replace') as fh:
        e = entry_of(fh.read())
    with_entry += bool(e)
    out.append(f + '\t' + e)
sys.stdout.write('\n'.join(out) + '\n')
sys.stderr.write('files %d, with an entry %d, empty entry %d\n' % (len(files), with_entry, len(files) - with_entry))
for folder in FOLDERS:
    sys.stderr.write('  %s %d\n' % (folder, sum(1 for f in files if f.startswith(folder))))
