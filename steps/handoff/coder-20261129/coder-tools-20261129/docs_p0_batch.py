# coder: parse a set of LMX texts with the accepted P0 through the lmx-dev CLI (the same lock, permit and adapter as the
# MCP tool), one file per call, and write a table: path, execution, result, achieved phase, first diagnostic (line,
# column, message), run id. The service window must be open; a call that did not run is reported as such, never as a
# pass.   python -I docs_p0_batch.py REPO SELFBUILD_DIR ROOT_DIR OUT_TSV [SUFFIX ...]   (default suffixes .lm3 .lmx)
import io
import json
import os
import subprocess
import sys
import time

repo, selfbuild, root, out = sys.argv[1:5]
suffixes = tuple(sys.argv[5:]) or ('.lm3', '.lmx')
python = repo + '/build2/lmx_dev/venv/Scripts/python.exe'
entry = repo + '/tools/lmx_dev/entry.py'
files = []
for base, dirs, names in os.walk(root):
    dirs[:] = sorted(d for d in dirs if d != '.git')
    for name in sorted(names):
        if name.endswith(suffixes):
            files.append(os.path.join(base, name).replace('\\', '/'))
files.sort()
rows = []
kinds = {}
closure = None
for number, path in enumerate(files, 1):
    rel = os.path.relpath(path, repo).replace('\\', '/') if path.startswith(repo.replace('\\', '/')) else path
    done = subprocess.run([python, '-I', entry, 'check', rel, '--phase', 'syntax'], cwd=repo, capture_output=True)
    text = done.stdout.decode('utf-8', 'replace')
    try:
        answer = json.loads(text[text.index('{'):])
    except ValueError:
        answer = {'execution': 'noAnswer', 'result': 'unknown', 'message': text[:200] + done.stderr.decode('utf-8', 'replace')[-200:]}
    if closure is None and isinstance(answer.get('closure'), dict):
        closure = answer['closure']
    diag = (answer.get('diagnostics') or [{}])[0]
    row = (rel, str(answer.get('execution')), str(answer.get('result')), str(answer.get('achievedPhase')),
           str(diag.get('line', '')), str(diag.get('column', '')), str(diag.get('message', answer.get('message', '')))[:160].replace('\t', ' '),
           str(answer.get('runId', '')), str(answer.get('diagnosticCount', '')))
    rows.append(row)
    key = (row[1], row[2], row[4])
    kinds[key] = kinds.get(key, 0) + 1
    if number % 25 == 0:
        print('  %d of %d' % (number, len(files)), flush=True)
    time.sleep(0.05)
with io.open(out, 'w', encoding='utf-8', newline='\n') as handle:
    handle.write('path\texecution\tresult\tphase\tline\tcolumn\tmessage\trun\tdiagnostics\n')
    for row in rows:
        handle.write('\t'.join(row) + '\n')
print('files', len(rows))
if closure:
    print('closure: name %s | role %s | effectiveHash %s | acceptedRevision %s | pinsVerified %s' % (
        closure.get('name'), closure.get('role'), closure.get('effectiveHash'), closure.get('acceptedRevision'), closure.get('pinsVerified')))
for key in sorted(kinds):
    print('  %5d  %s %s line %s' % (kinds[key], key[0], key[1], key[2]))
groups = {}
for row in rows:
    parts = row[0].split('/')
    group = '/'.join(parts[:parts.index('core_catalog') + 2]) if 'core_catalog' in parts else row[0]
    cell = groups.setdefault(group, [0, 0])
    cell[0] += 1
    if row[2] == 'passed':
        cell[1] += 1
for group in sorted(groups):
    print('  %-60s %4d files, %4d passed' % (group, groups[group][0], groups[group][1]))
