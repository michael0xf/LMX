# coder: a scratch variant of the explicit-roots test for one question: a path write of the admitted value from the
# body, after the sweep of probe() -- does it reach the static cell, and is the value read 7 right after the sweep?
# Writes SCRATCH.lm2 (entry cer_seen_check); the tree's test is not touched.
#   python -I s3_seen_scratch.py TREE_TEST SCRATCH_OUT
import io
import sys

src, out = sys.argv[1:3]
text = io.open(src, encoding='utf-8', newline='').read()
assert '\r' not in text


def once(old, new):
    global text
    assert text.count(old) == 1, (text.count(old), old)
    text = text.replace(old, new)


once('fn: cer_roots_check () int', 'fn: cer_seen_check () int')
once('Counter:\\n    int: entered 0\\n    int: loops 0\\nend: Counter', 'Counter:\\n    int: entered 0\\n    int: loops 0\\n    int: seen 0\\n    int: seen2 0\\nend: Counter')
once('    add:\\n        probe()\\n        return: a\\n    end: add\\n', '    add:\\n        probe()\\n        Counter\\\\seen := a\\n        Counter\\\\seen2 := a\\n        return: a\\n    end: add\\n')
once('    @: hits void 0\n', '    @: hits void 0\n    @: seen void 0\n    @: seen2 void 0\n')
once('    if: solo = 0 || entered = 0 || loops = 0 || hits = 0 || call1 = 0', '    seen := cer_field(g, counter, "seen")\n    seen2 := cer_field(g, counter, "seen2")\n    if: seen = 0 || seen2 = 0 || solo = 0 || entered = 0 || loops = 0 || hits = 0 || call1 = 0')
once('    status := c.lmx_graph_eval_record(g, phase2, (cast: (@: void) call2), @ result)\n',
     '    c.fprintf(c.stderr, "seen after the first order: %d %d\\n", cer_number(g, seen), cer_number(g, seen2))\n'
     '    status := c.lmx_graph_eval_record(g, phase2, (cast: (@: void) call2), @ result)\n')
io.open(out, 'w', encoding='utf-8', newline='').write(text)
print('scratch written: %d bytes' % len(text.encode('utf-8')))
