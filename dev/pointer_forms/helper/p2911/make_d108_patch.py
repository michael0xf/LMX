# D-108 patch builder (helper, 5 Dec 2026): proper a/ b/ paths, no temp files in the tree.
# The edit itself is already applied to the working tree; this file only records the diff.
import io, difflib, subprocess

P = 'dev/pointer_forms/sonnet/s5/src/l2src/lmx_graph.lm2'
OUT = 'dev/pointer_forms/helper/p2911/d108-graph-dump-nul.patch'
NL = chr(10)

work = io.open(P, encoding='utf-8', newline='').read()
head = subprocess.run(['git', 'show', 'HEAD:' + P], capture_output=True).stdout.decode('utf-8')
dl = list(difflib.unified_diff(head.splitlines(keepends=True), work.splitlines(keepends=True),
                               fromfile='a/' + P, tofile='b/' + P, lineterm=''))
dl = [l + NL if not l.endswith(NL) else l for l in dl]
io.open(OUT, 'w', encoding='utf-8', newline='').write(''.join(dl))
print('patch written vs HEAD:', OUT, 'lines:', len(dl))
