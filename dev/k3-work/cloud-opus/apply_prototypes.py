#!/usr/bin/env python3
# apply_prototypes.py: usage: python3 -I apply_prototypes.py TREE
# sys.translate reads no body of a method that it leaves as a prototype: whether the method is handed the graph stands in the row of the product (KernelNativeRow takes).
# The base: 223 (b194e2387) with apply_bodies.py, apply_loops.py and apply_c_keys.py beside this script.
import sys, pathlib
TREE = pathlib.Path(sys.argv[1])
KERNEL = TREE / 'lmx-dev/kernel-3/kernel'
texts, breaks = {}, {}
def change(name, old, new):
    if name not in texts:
        b = (KERNEL / name).read_bytes()
        breaks[name] = '\r\n' if b'\r\n' in b else '\n'
        texts[name] = b.decode('utf-8').replace('\r\n', '\n')
    assert texts[name].count(old) == 1, (name, texts[name].count(old), old[:160])
    texts[name] = texts[name].replace(old, new)
change('layout.lm2', r"""            keys_wide :int
""", r"""            keys_wide :int
            # 1 at the number of each method of which the unit holds a prototype alone, and for each text of a group 1 where it is one of prototypes (unit.lm2 write)
            prototyped :@char, prototyped_room :size_t
            prototype_texts :@char
""")
change('native_rows.lm2', r"""            known:
""", r"""            known:
                if: ((cast: (@size_t) c.lm_native_row_count))@ + ((cast: (@size_t) c.lm_program_row_count))@ = 0U
                    return: 1
                return: (cast: (int) (takes(bytes count) >= 0))
            # what the C function of the method at the path takes beside its signature (KernelNativeRow takes); -1 where no row of this product has the path
            takes:
""")
change('native_rows.lm2', r"""                if: total = 0U
                    return: 1
""", r"""                if: total = 0U
                    return: -1
""")
change('native_rows.lm2', r"""                        return: 1
                return: 0
""", r"""                        return: (cast: (int) row\takes)
                return: -1
""")
change('unit.lm2', r"""                while: 1 = 1
""", r"""                while: 1 = 1
                    state\prototype_texts := as_prototypes
""")
change('unit.lm2', r"""                        state\unit := sink
""", r"""                        state\unit := sink
                        # the TYPE words of the header are looked up from the method itself: no body of a prototype was read before it
                        if: left_out != 0
                            state\method := node
                            state\group := group
                            state\list := node
                            state\index := 0U
""")
change('unit.lm2', r"""                    state\group := group
                    if: left_out != 0
""", r"""                    state\group := group
                    # A PROTOTYPE IS A HEADER, and the body of its method is not read: of all that a body tells, a call needs one thing, whether the method is handed the graph, and
                    # the row by which the product calls it says that (KernelNativeRow takes). What the method calls in its turn is compiled already with it
                    row_takes :int -1
                    if: number_now >= state\prototyped_room
                        wide_room :size_t number_now * 2U + 256U
                        widened_marks :@ Walk\address_size_to_ref\wider((cast: (@) state\prototyped) state\prototyped_room wide_room)
                        if: widened_marks = 0
                            return: 1
                        state\prototyped := (cast: (@char) widened_marks)
                        state\prototyped_room := wide_room
                    state\prototyped[number_now] := (cast: (char) left_out)
                    if: left_out != 0
""")
change('unit.lm2', r"""                        c_name :@char L1CName\name(0, 0U, 0U, named\bytes, named\used)
""", r"""                        c_name :@char L1CName\name(0, 0U, 0U, named\bytes, named\used)
                        row_takes := NativeRows\bytes_count_to_int\takes(named\bytes named\used)
""")
change('unit.lm2', r"""                    state\declarations_of := number_now
                    outcome :int Unit\state_list_key_to_int\visit(state node made\bytes 0U)
                    state\declarations_of := 0U
                    if: outcome = 0
""", r"""                    outcome :int 0
                    if: row_takes >= 0
                        state\writing := number_now
                        if: (row_takes & 1) != 0 && Walk\state_to_int\reading(state) != 0
                            return: 1
                        state\writing := 0U
                    else:
                        state\declarations_of := number_now
                        outcome := Unit\state_list_key_to_int\visit(state node made\bytes 0U)
                        state\declarations_of := 0U
                    if: outcome = 0 && row_takes < 0
""")
change('unit.lm2', r"""                                if: state\reads_graph[number] != 0 && (cast: (@byte) ((cast: (@KernelLmx) state\reach[number - 1U])\parent)) = (cast: (@byte) member) && (cast: (@byte) state\reach_bound[number - 1U]) = (cast: (@byte) gbound[holed])
""", r"""                                if: state\reads_graph[number] != 0 && state\prototyped[number] = as_prototypes[holed] && (cast: (@byte) ((cast: (@KernelLmx) state\reach[number - 1U])\parent)) = (cast: (@byte) member) && (cast: (@byte) state\reach_bound[number - 1U]) = (cast: (@byte) gbound[holed])
""")
change('unit.lm2', r"""                Memory\address\free(as_prototypes)
""", r"""                Memory\address\free(as_prototypes)
                state\prototype_texts := 0
""")
change('unit.lm2', r"""                    while: g < groups && (entry_kind[g] != 0 || (cast: (@byte) gnodes[g]) != (cast: (@byte) Walk\method_group_to_ref_lmx\of(state method)) || (cast: (@byte) gbound[g]) != (cast: (@byte) state\reach_bound[n - 1U]))
""", r"""                    # the prototypes of a group and the bodies of it that the unit holds are two texts, each with the formals of its own functions
                    while: g < groups && (entry_kind[g] != 0 || state\prototype_texts[g] != state\prototyped[n] || (cast: (@byte) gnodes[g]) != (cast: (@byte) Walk\method_group_to_ref_lmx\of(state method)) || (cast: (@byte) gbound[g]) != (cast: (@byte) state\reach_bound[n - 1U]))
""")
# nothing is written unless every text was found
for name, text in texts.items():
    (KERNEL / name).write_bytes(text.replace('\n', breaks[name]).encode('utf-8'))
print('applied', ', '.join(sorted(texts)))
HERE = pathlib.Path(__file__).resolve().parent
TESTS = TREE / 'lmx-dev/kernel-3/tests'
for f in sorted((HERE / 'kernel-3/tests').glob('*.lm2')):
    (TESTS / f.name).write_bytes(f.read_bytes().replace(b'\r\n', b'\n'))
rows = [r for r in (HERE / 'ACCEPTANCE-ROWS.tsv').read_text(encoding='utf-8').splitlines() if r]
p = TREE / 'tools/lmx_dev/acceptance_cases.tsv'
b = p.read_bytes(); nl = '\r\n' if b'\r\n' in b else '\n'
lines = b.decode('utf-8').replace('\r\n', '\n').rstrip('\n').split('\n')
have = {l.split('\t')[0] for l in lines}
lines += [r for r in rows if r.split('\t')[0] not in have]
p.write_bytes((nl.join(lines) + nl).encode('utf-8'))
print('tests and rows written')
# the row sljit_places lists every field of every record of the layout, so it is written anew from the layout of this tree
import subprocess
subprocess.run([sys.executable, '-I', str(HERE / 'gen/places.py'), str(TREE), str(TESTS / 'sljit_places.lm2')], check=True)
