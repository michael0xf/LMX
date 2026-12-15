# coder: migrate the machine row dyn/graph_fn_data_typed.lm2 from the removed receiver forms (`call: F\data Before`,
# `call: F\data Verify`, `call: merged VerifyMerge`) by the decision of Sol and Astra
# (CODER-K2-S3-STATE-E-20261126-01-SOL-ASTRA): Before, Verify and VerifyMerge get a real parent with ONE named
# reference input (Observer, MergeObserver); the former reached places pass the exact F.data or the current merged as
# the actual; in the callbacks the target is taken from the full Value and the counter context from the parent of the
# observer. The forms and addresses of F.data and merged, the alias chains and the assertions are not touched.
#   python -I migrate_fdt.py TEST_FILE
import io
import sys

path = sys.argv[1]
text = io.open(path, encoding='utf-8', newline='').read()
assert '\r' not in text


def once(old, new, count=1):
    global text
    assert text.count(old) == count, (text.count(old), old)
    text = text.replace(old, new)


# --- the callbacks -------------------------------------------------------------------------
once(
    '    @: root c.Lmx (cast: (@: c.Lmx) code\\parent)\n'
    '    @: original c.Lmx (cast: (@: c.Lmx) c.lmx_graph_space_find(g, root, c.lmx_graph_intern("D", 1U)))\n'
    '    @: data c.Lmx (cast: (@: c.Lmx) owner)\n',
    '    # The counter context is the parent of the observer; the target is the full Value of its one input.\n'
    '    @: root c.Lmx (cast: (@: c.Lmx) code\\parent\\parent)\n'
    '    @: original c.Lmx (cast: (@: c.Lmx) c.lmx_graph_space_find(g, root, c.lmx_graph_intern("D", 1U)))\n'
    '    @: data c.Lmx (cast: (@: c.Lmx) c.lmx_graph_target(g, inputs\\ref))\n',
)
once('    if: g = 0 || original = 0 || nargs != 0U || c.lmx_graph_value_int(g, c.lmx_graph_get_in(g, root, checked_slot), @ checked) != 0 || checked != after\n',
     '    if: g = 0 || original = 0 || data = 0 || nargs != 1U || c.lmx_graph_value_int(g, c.lmx_graph_get_in(g, root, checked_slot), @ checked) != 0 || checked != after\n')
once(
    '    @: root c.Lmx (cast: (@: c.Lmx) code\\parent)\n'
    '    @: m c.Lmx (cast: (@: c.Lmx) c.lmx_graph_space_find(g, root, c.lmx_graph_intern("M", 1U)))\n'
    '    @: n c.Lmx (cast: (@: c.Lmx) c.lmx_graph_space_find(g, root, c.lmx_graph_intern("N", 1U)))\n'
    '    @: merged c.Lmx (cast: (@: c.Lmx) owner)\n',
    '    # The counter context is the parent of the observer; the target is the full Value of its one input.\n'
    '    @: root c.Lmx (cast: (@: c.Lmx) code\\parent\\parent)\n'
    '    @: m c.Lmx (cast: (@: c.Lmx) c.lmx_graph_space_find(g, root, c.lmx_graph_intern("M", 1U)))\n'
    '    @: n c.Lmx (cast: (@: c.Lmx) c.lmx_graph_space_find(g, root, c.lmx_graph_intern("N", 1U)))\n'
    '    @: merged c.Lmx (cast: (@: c.Lmx) c.lmx_graph_target(g, inputs\\ref))\n',
)
once('    if: nargs != 0U || merged = m || merged = n || ', '    if: nargs != 1U || merged = 0 || merged = m || merged = n || ')

# --- the merge program and its owner -------------------------------------------------------
once('VerifyMerge:\\nend: VerifyMerge\\nsub: MergeWork () ()\\n',
     'MergeObserver:\\n    @: target M\\n    VerifyMerge:\\n    end: VerifyMerge\\nend: MergeObserver\\nsub: MergeWork () ()\\n')
once('call: merged VerifyMerge', 'MergeObserver\\\\VerifyMerge(target := merged)', 3)
once('    @: verify c.Lmx 0\n', '    @: observer c.Lmx 0\n    @: verify c.Lmx 0\n', 2)
once('    verify := (cast: (@: c.Lmx) fd_named(g, root, "VerifyMerge"))\n',
     '    observer := (cast: (@: c.Lmx) fd_named(g, root, "MergeObserver"))\n'
     '    verify := (cast: (@: c.Lmx) fd_named(g, observer, "VerifyMerge"))\n')

# --- the mapped program and its owner ------------------------------------------------------
once('Before:\\nend: Before\\nVerify:\\nend: Verify\\nTransfer:\\n',
     'Observer:\\n    @: target D\\n    Before:\\n    end: Before\\n    Verify:\\n    end: Verify\\nend: Observer\\nTransfer:\\n')
once('    call: F\\\\data Before\\n    F()\\n', '    Observer\\\\Before(target := F\\\\data)\\n    F()\\n')
once('    call: F\\\\data Verify\\nend: Make\\n', '    Observer\\\\Verify(target := F\\\\data)\\nend: Make\\n')
once(
    '    before := (cast: (@: c.Lmx) fd_named(g, root, "Before"))\n'
    '    verify := (cast: (@: c.Lmx) fd_named(g, root, "Verify"))\n',
    '    observer := (cast: (@: c.Lmx) fd_named(g, root, "Observer"))\n'
    '    before := (cast: (@: c.Lmx) fd_named(g, observer, "Before"))\n'
    '    verify := (cast: (@: c.Lmx) fd_named(g, observer, "Verify"))\n',
)
assert text.count('call: ') == 0, text.count('call: ')

# --- the comment of the owner, last: it names the former records ----------------------------
once(
    '# The C ABI supplies exact scalar bytes and observes physical identities.\n',
    '# The C ABI supplies exact scalar bytes and observes physical identities.\n'
    '# The code that runs over a given data goes through an observer (step 21.7 K2, S3: no form of call supplies a\n'
    '# data): Before, Verify and VerifyMerge have a real parent with one named reference input; the former places pass\n'
    '# the exact F.data or the current merged as the actual, the callbacks take the target from the full Value. The\n'
    '# former records `call: F\\data Before`, `call: F\\data Verify` and `call: merged VerifyMerge` are no form.\n',
)
io.open(path, 'w', encoding='utf-8', newline='').write(text)
blob = text.encode('utf-8')
print('migrated: %d bytes; control bytes %d; CR %d; observer sites %d' % (len(blob), sum(1 for c in blob if c < 32 and c not in (9, 10)), blob.count(b'\r'), text.count('target :=')))
