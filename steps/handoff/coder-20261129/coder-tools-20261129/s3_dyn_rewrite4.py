# coder: the observable of the two orders is the result of the call itself -- `return: a` gives the actual admitted
# before the sweep and read after it --: the records of Phase1 and Phase2 are read by a value consumer.
#   python -I s3_dyn_rewrite4.py TEST_FILE
import io
import sys

path = sys.argv[1]
text = io.open(path, encoding='utf-8', newline='').read()
assert '\r' not in text

old_body = '    add:\\n        probe()\\n        Counter\\\\seen := a\\n        return: a\\n    end: add\\n'
new_body = '    add:\\n        probe()\\n        return: a\\n    end: add\\n'
assert text.count(old_body) == 1, text.count(old_body)
text = text.replace(old_body, new_body)
assert text.count('    int: seen 0\\nend: Counter') == 1
text = text.replace('    int: seen 0\\nend: Counter', 'end: Counter')
text = text.replace('    @: seen void 0\n', '')
text = text.replace('    seen := cer_field(g, counter, "seen")\n', '')
text = text.replace(' || seen = 0 || hits = 0', ' || hits = 0')
text = text.replace('    int: status 0\n    c.memset', '    int: status 0\n    int: number -1000\n    c.memset')

a = text.index('    # Each record is evaluated where it is written, as generated code evaluates it.')
b = text.index('    # A null parent is permitted and is not checked on entry: the Structure runs without DATA.')
drive = '''    # Each record is read where it is written, as the assignment `r := call(...)` reads it: the result is the actual
    # a 7, admitted from Pick\\Args, and read by the body after the sweep of the second operand and after its own.
    status := c.lmx_graph_eval_record(g, phase1, (cast: (@: void) call1), @ result)
    number := -1000
    if: c.lmx_graph_result_int(g, @ result, @ number) != 0
        number := -1000
    if: status != 0 || number != 7 || cer_number(g, entered) != 2 || cer_number(g, loops) != 0
        c.fprintf(c.stderr, "explicit roots: first order status=%d number=%d entered=%d loops=%d\\n", status, number, cer_number(g, entered), cer_number(g, loops))
        return: 169
    status := c.lmx_graph_eval_record(g, phase2, (cast: (@: void) call2), @ result)
    number := -1000
    if: c.lmx_graph_result_int(g, @ result, @ number) != 0
        number := -1000
    if: status != 0 || number != 7 || cer_number(g, entered) != 4 || cer_number(g, loops) != 0
        c.fprintf(c.stderr, "explicit roots: second order status=%d number=%d entered=%d loops=%d\\n", status, number, cer_number(g, entered), cer_number(g, loops))
        return: 170
'''
text = text[:a] + drive + text[b:]
io.open(path, 'w', encoding='utf-8', newline='').write(text)
blob = text.encode('utf-8')
print('file %d bytes; control bytes %d; CR %d; seen left %d' % (len(blob), sum(1 for c in blob if c < 32 and c not in (9, 10)), blob.count(b'\r'), text.count('seen')))
