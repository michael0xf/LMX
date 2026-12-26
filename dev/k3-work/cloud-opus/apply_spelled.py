#!/usr/bin/env python3
# The unit of a selected Structure declares every record that the headers of its methods spell. usage: python3 -I apply_spelled.py TREE
# The base: the kernel 222 (80b4601155) with the two shares of sonnet, ecdcc28c2f and 812b69c59e; the texts below stand in 222 alone too.
# The emitter (tests/sljit_emit.lm2) is taken whole from kernel-3/tests beside this script: it holds 812b69c59e.
import sys, pathlib
TREE = pathlib.Path(sys.argv[1])
HERE = pathlib.Path(__file__).resolve().parent
p = TREE / 'lmx-dev/kernel-3/kernel/unit.lm2'
b = p.read_bytes(); nl = '\r\n' if b'\r\n' in b else '\n'
s = b.decode('utf-8').replace('\r\n', '\n')
assert 'header_from :size_t' not in s, 'applied already'
def once(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old[:100])
    s = s.replace(old, new)
once("""                    Unit\\unit_key_to_int\\header(state\\unit key\\bytes 0U)
""","""                    Unit\\unit_key_to_int\\header(state\\unit key\\bytes 0U)
                    header_from :size_t state\\unit\\used
""")
once("""                        if: Walk\\state_group_text_to_int_values\\formals(state holder state\\unit) != 0
                            if: state\\form != 0
                                Unit\\arena_refused_word_node_to_int\\note(state\\arena Unit\\state_to_ref_array\\list(state) state\\form state\\wanted)
                            return: 1
""","""                        if: Walk\\state_group_text_to_int_values\\formals(state holder state\\unit) != 0
                            if: state\\form != 0
                                Unit\\arena_refused_word_node_to_int\\note(state\\arena Unit\\state_to_ref_array\\list(state) state\\form state\\wanted)
                            return: 1
                    if: Unit\\arena_text_from_to_int\\spelled(state\\arena state\\unit header_from) != 0
                        return: 1
""")
once("""        text_text_to_int:
            protos :@LowerText
""","""        # THE TYPES THAT A HEADER SPELLS, on whatever road each was written, are noted for the declarations of a selected Structure (WalkText note): the unit declares the
        # records it spells and no others, and its reader refuses a TYPE word that nothing declares. The TYPE stands after the first ` :` of a line. 0, or 1 where memory is short
        arena_text_from_to_int:
            arena :@KernelArena
            text :@LowerText
            from :size_t
            return: int
            spelled:
                if: arena\\spelled_names = 0
                    return: 0
                at :size_t from
                while: at < text\\used
                    stop :size_t at
                    while: stop < text\\used && text\\bytes[stop] != '\\n'
                        stop := stop + 1U
                    mark :size_t at
                    while: mark + 1U < stop && (text\\bytes[mark] != ' ' || text\\bytes[mark + 1U] != ':')
                        mark := mark + 1U
                    if: mark + 2U < stop && WalkText\\arena_bytes_length_to_int\\note(arena text\\bytes + (mark + 2U) stop - (mark + 2U)) != 0
                        return: 1
                    at := stop + 1U
                return: 0
        ---
        text_text_to_int:
            protos :@LowerText
""")
p.write_bytes(s.replace('\n', nl).encode('utf-8'))
print('applied spelled')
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
