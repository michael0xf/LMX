# coder: migrate the machine row dyn/graph_scalar_working.lm2 from the removed receiver form `call: data Touch` by the
# decision of Sol and Astra (CODER-K2-S3-STATE-E-20261126-01-SOL-ASTRA): ONE Touch is built by the owner as a child of
# the data object it creates in C (slots x/y/z/saved stay 0-3, Touch is the named slot 4); both reached call sites --
# Snapshot and the finally of GSHold -- choose it by `call(code := data\Touch)`, without actuals and result; the former
# gs_touch and the outer C entries stay. The assertions are not touched.
#   python -I migrate_gsw.py TEST_FILE
import io
import sys

path = sys.argv[1]
text = io.open(path, encoding='utf-8', newline='').read()
assert '\r' not in text


def once(old, new):
    global text
    assert text.count(old) == 1, (text.count(old), old)
    text = text.replace(old, new)


once(
    '# The assertion owner uses the C ABI. The Code bodies below are parsed and\n'
    '# executed as ordinary Structures over supplied typed DATA, without a fake fn.\n',
    '# The assertion owner uses the C ABI. The Code bodies below are parsed and\n'
    '# executed as ordinary Structures over supplied typed DATA, without a fake fn.\n'
    '# The nested launch over the same data goes through the structural link (step 21.7 K2, S3: no form of call supplies\n'
    '# a data): the owner builds Touch as a child of the data object it creates, in its slot 4, and both bodies choose it\n'
    '# by `call(code := data\\Touch)`, over parent(Touch) = that data; the former records `call: data Touch` are no form.\n',
)
once('    @: data c.Lmx c.lmx_graph_lmx(g, 0, 4U)\n', '    @: data c.Lmx c.lmx_graph_lmx(g, 0, 5U)\n')
once(
    '    touch_code := (cast: (@: c.Lmx) c.lmx_graph_get(root, c.lmx_graph_named(g, root, c.lmx_graph_intern("Touch", 5U))))\n',
    '    # Touch is a child of the data object: its parent is the data the nested launch runs over.\n'
    '    touch_code := (cast: (@: c.Lmx) c.lmx_graph_lmx(g, data, 0U))\n'
    '    # The name of a slot is the name of the cell it holds (as a named Structure carries its own).\n'
    '    if: touch_code = 0 || c.lmx_graph_put(data, 4U, (cast: (@: void) touch_code)) != 0 || c.lmx_graph_name(g, (cast: (@: void) touch_code), "Touch", 5U) != 0\n'
    '        return: 84\n',
)
# the program: no Structure Touch at the root; both sites choose the child by the one-argument form
once('\\nsub: Read ()\\n    saved := x\\nend: Read\\n\\nTouch:\\nend: Touch\\n\\nSnapshot:\\n    x := y\\n    call: data Touch\\n',
     '\\nsub: Read ()\\n    saved := x\\nend: Read\\n\\nSnapshot:\\n    x := y\\n    call(code := data\\\\Touch)\\n')
once('\\n    finally:\\n        call: data Touch\\n    end: finally\\n',
     '\\n    finally:\\n        call(code := data\\\\Touch)\\n    end: finally\\n')
# the only remaining mention of the former record is the one in the comment of the owner
assert text.count('call: data Touch') == 1 and '`call: data Touch`' in text
io.open(path, 'w', encoding='utf-8', newline='').write(text)
blob = text.encode('utf-8')
print('migrated: %d bytes; control bytes %d; CR %d; new call sites %d' % (len(blob), sum(1 for c in blob if c < 32 and c not in (9, 10)), blob.count(b'\r'), text.count('call(code := data\\\\Touch)')))
