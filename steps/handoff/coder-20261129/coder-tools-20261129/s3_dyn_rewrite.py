# coder: rewrite the program text and the drive of the dynamic test from the sub form to the root-code form with
# phases (each call record is evaluated through the C door, as generated native code does).
#   python -I s3_dyn_rewrite.py TEST_FILE
import io
import sys

path = sys.argv[1]
text = io.open(path, encoding='utf-8', newline='').read()
assert '\r' not in text

a = text.index('    if: c.fputs("Counter:')
b = text.index('", file) < 0 || c.fclose(file) != 0', a) + len('", file) < 0 || c.fclose(file) != 0')
old_program = text[a:b]
program = (
    '@: Counter (int: entered 0; int: loops 0; int: seen 0)\\n'
    'fn: probe () int\\n    return: 1\\nend: probe\\n'
    '@: Host (int: a 1; return: int; add(probe(); Counter\\\\seen := a; return: a); Solo(int: hits 0))\\n'
    '@: Pick (return: @; Args(int: a 7); PickCode(int: ignored probe(); return: Host\\\\add); PickArgs(int: ignored probe(); return: node\\\\Args))\\n'
    '@: Phase1 (call(args := Pick\\\\Args; code := Pick\\\\PickCode()))\\n'
    '@: Phase2 (call(code := Host\\\\add; args := Pick\\\\PickArgs()))\\n'
    '@: Phase3 (call(code := Host\\\\Solo))\\n'
    '@: Phase4 (int: r 0; r := call(code := Host\\\\Solo))\\n'
)
new_program = '    if: c.fputs("' + program + '", file) < 0 || c.fclose(file) != 0'
text = text[:a] + new_program + text[b:]

a = text.index('    counter := cer_named(g, root, "Counter")')
b = text.index('    c.lmx_execution_roots_restore(@ arena, before)')
drive = '''    counter := cer_named(g, root, "Counter")
    probe := cer_named(g, root, "probe")
    host := cer_named(g, root, "Host")
    phase1 := cer_named(g, root, "Phase1")
    phase2 := cer_named(g, root, "Phase2")
    phase3 := cer_named(g, root, "Phase3")
    phase4 := cer_named(g, root, "Phase4")
    if: counter = 0 || probe = 0 || host = 0 || phase1 = 0 || phase2 = 0 || phase3 = 0 || phase4 = 0
        return: 165
    solo := (cast: (@: c.Lmx) cer_field(g, host, "Solo"))
    entered := cer_field(g, counter, "entered")
    loops := cer_field(g, counter, "loops")
    seen := cer_field(g, counter, "seen")
    hits := cer_field(g, solo, "hits")
    call1 := (cast: (@: c.Lmx) c.lmx_graph_get_in(g, phase1, 0U))
    call2 := (cast: (@: c.Lmx) c.lmx_graph_get_in(g, phase2, 0U))
    call3 := (cast: (@: c.Lmx) c.lmx_graph_get_in(g, phase3, 0U))
    call4 := (cast: (@: c.Lmx) c.lmx_graph_get_in(g, (cast: (@: c.Lmx) c.lmx_graph_get_in(g, phase4, 1U)), 2U))
    if: solo = 0 || entered = 0 || loops = 0 || seen = 0 || hits = 0 || call1 = 0 || call2 = 0 || call3 = 0 || call4 = 0
        return: 166
    # The data of the entry of probe holds the two cells it touches.
    probe_data := c.lmx_graph_lmx(g, 0, 2U)
    data_slot := c.lmx_graph_named(g, probe, c.lmx_graph_intern("data", 4U))
    if: probe_data = 0 || data_slot >= c.lmx_graph_count(probe) || c.lmx_graph_put_in(g, probe_data, 0U, entered) != 0 || c.lmx_graph_put_in(g, probe_data, 1U, loops) != 0 || c.lmx_graph_put_in(g, probe, data_slot, (cast: (@: void) probe_data)) != 0
        return: 167
    probe_data\\parent := probe
    if: c.lmx_native_install(@ arena, probe, (cast: (c.LmxPrimitiveEntry) c.cer_probe), 0, 0, 0, 0, 0) != 0 || c.lmx_native_install(@ arena, solo, (cast: (c.LmxPrimitiveEntry) c.cer_solo), 0, 0, 0, 0, 0) != 0
        return: 1
    before := c.lmx_execution_roots_mark(@ arena)
    # The source graph remains a root of the sweep.
    c.lmx_execution_roots_push(@ arena, @ roots, 0, 0U, 0, 0U, (cast: (@: void) root), 0)
    # Each record is evaluated where it is written, as generated code evaluates it.
    status := c.lmx_graph_eval_explicit_call(g, phase1, call1)
    if: status != 0 || cer_number(g, entered) != 2 || cer_number(g, loops) != 0 || cer_number(g, seen) != 7
        c.fprintf(c.stderr, "explicit roots: first order status=%d entered=%d loops=%d seen=%d\\n", status, cer_number(g, entered), cer_number(g, loops), cer_number(g, seen))
        return: 169
    status := c.lmx_graph_eval_explicit_call(g, phase2, call2)
    if: status != 0 || cer_number(g, entered) != 4 || cer_number(g, loops) != 0 || cer_number(g, seen) != 7
        c.fprintf(c.stderr, "explicit roots: second order status=%d entered=%d loops=%d seen=%d\\n", status, cer_number(g, entered), cer_number(g, loops), cer_number(g, seen))
        return: 170
    # A null parent is permitted and is not checked on entry: the Structure runs without DATA.
    solo\\parent := 0
    status := c.lmx_graph_eval_explicit_call(g, phase3, call3)
    if: status != 0 || cer_number(g, hits) != 1 || solo\\parent != 0
        c.fprintf(c.stderr, "explicit roots: null parent statement status=%d hits=%d\\n", status, cer_number(g, hits))
        return: 171
    status := c.lmx_graph_eval_explicit_call_value(g, phase4, call4, 1, @ result)
    if: status != 5 || cer_number(g, hits) != 1 || cer_number(g, entered) != 4 || arena\\activation != 0 || arena\\execution_roots != @ roots
        c.fprintf(c.stderr, "explicit roots: null parent value status=%d hits=%d\\n", status, cer_number(g, hits))
        return: 172
'''
text = text[:a] + drive + text[b:]

# declarations: the main_code / solo_null / solo_value locals are gone, the phases and the records are in
a = text.index('    @: main_code c.Lmx 0\n')
b = text.index('    @: probe_data c.Lmx 0\n')
text = text[:a] + '''    @: phase1 c.Lmx 0
    @: phase2 c.Lmx 0
    @: phase3 c.Lmx 0
    @: phase4 c.Lmx 0
    @: call1 c.Lmx 0
    @: call2 c.Lmx 0
    @: call3 c.Lmx 0
    @: call4 c.Lmx 0
    @: entered void 0
    @: loops void 0
    @: hits void 0
    @: seen void 0
''' + text[b:]

io.open(path, 'w', encoding='utf-8', newline='').write(text)
blob = text.encode('utf-8')
print('old program %d chars; file %d bytes; control bytes %d; CR %d' % (len(old_program), len(blob), sum(1 for c in blob if c < 32 and c not in (9, 10)), blob.count(b'\r')))
