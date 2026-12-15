# coder: the entry of probe finds its cells through the graph from its own record (as cf_descriptor_entry does), so
# the data part and the result of the callable are not replaced; every part is checked for its kind before a field
# is looked up in it.
#   python -I s3_dyn_rewrite3.py TEST_FILE
import io
import sys

path = sys.argv[1]
text = io.open(path, encoding='utf-8', newline='').read()
assert '\r' not in text

# 1. the entry of probe
a = text.index('# The entry of probe:')
b = text.index('# The entry of Solo:')
entry = '''# The entry of probe: the chain of execution roots is walked with a bound -- a loop in it is counted in Counter\\loops,
# not waited for --, then the arena is swept where the call stands, then Counter\\entered is advanced. The cells are
# found from the record of the callable, upward to the root (as generated entries find their places).
fn: cer_probe (@: owner void; @@: refs void; size_t: nargs; @: dest void; @@: out void; @: arena c.LmxArena; @: code c.Lmx; @: inputs c.LmxWalkValue; @: result c.LmxWalkValue) int
    @: g c.LmxGraph arena\\graph_metadata
    @: decl c.Lmx 0
    @: top c.Lmx 0
    @: counter c.Lmx 0
    @: entered void 0
    @: loops void 0
    @: roots c.LmxExecutionRoots 0
    c.LmxWalkValue: one
    size_t: steps 0U
    if: owner = 0 || nargs != 0U || dest = 0 || result = 0 || code = 0 || code\\parent = 0
        return: 171
    decl := (cast: (@: c.Lmx) code\\parent)
    if: decl\\parent = 0 || c.lmx_graph_kind(g, (cast: (@: void) decl)) != 4
        return: 172
    top := (cast: (@: c.Lmx) decl\\parent)
    if: c.lmx_graph_kind(g, (cast: (@: void) top)) != 4
        return: 173
    counter := cer_named(g, top, "Counter")
    if: counter = 0 || c.lmx_graph_kind(g, (cast: (@: void) counter)) != 4
        return: 174
    entered := cer_field(g, counter, "entered")
    loops := cer_field(g, counter, "loops")
    if: entered = 0 || loops = 0
        return: 175
    roots := arena\\execution_roots
    while: roots != 0 && steps < 4096U
        if: roots\\lane != (cast: (@) arena)
            return: 176
        roots := (cast: (c.LmxExecutionRoots@) roots\\prior)
        steps := steps + 1U
    ---
    if: roots != 0
        if: c.lmx_int_store_known(loops, cer_number(g, loops) + 1) != 0
            return: 177
        ---
        return: 178
    if: c.lmx_int_store_known(loops, 0) != 0 || c.lmx_gc_sweep(arena, c.lmx_arena_generation_next(arena)) != c.LMX_GC_OK
        return: 179
    if: c.lmx_int_store_known(entered, cer_number(g, entered) + 1) != 0 || c.lmx_walk_value_num(@ one, c.LMX_TYPE_INT, 1U) != c.LMX_WALK_OK
        return: 180
    return: c.lmx_call_result_value(arena, code, @ one, dest, out, result)

'''
text = text[:a] + entry + text[b:]

# 2. the check: no data part is replaced
a = text.index('    # The data of the entry of probe holds the two cells it touches.')
b = text.index('    if: c.lmx_native_install(@ arena, probe,')
text = text[:a] + text[b:]
text = text.replace('    @: probe_data c.Lmx 0\n', '')
text = text.replace('    size_t: data_slot 0U\n', '')

io.open(path, 'w', encoding='utf-8', newline='').write(text)
blob = text.encode('utf-8')
print('file %d bytes; control bytes %d; CR %d; probe_data left %d; data_slot left %d' % (len(blob), sum(1 for c in blob if c < 32 and c not in (9, 10)), blob.count(b'\r'), text.count('probe_data'), text.count('data_slot')))
