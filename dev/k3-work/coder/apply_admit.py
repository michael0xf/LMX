#!/usr/bin/env python3
# ADMISSION AT A CALL (rule 2 of STRUCTURE-AND-MODEL-20261225.md; LMX_semantics «regardless of their other fields or Structure name»): the actual's Structure against the input's Model,
# wherever the Model is declared and whoever the callee is: the same names and TYPEs at the same places, more fields only after. usage: python3 -I apply_admit.py TREE (after apply_elem.py)
import sys, pathlib
TREE=pathlib.Path(sys.argv[1]); K=TREE/'lmx-dev/kernel-3/kernel'
def patch(name, pairs):
    p=K/name; b=p.read_bytes(); nl='\r\n' if b'\r\n' in b else '\n'
    s=b.decode('utf-8').replace('\r\n','\n')
    for old,new,*n in pairs:
        times=n[0] if n else 1
        assert s.count(old)==times,(name,old[:90],s.count(old))
        s=s.replace(old,new)
    p.write_bytes(s.replace('\n',nl).encode('utf-8'))

patch('walk.lm2', [
# what a Model admits: its places, more after
('''                    at := at + 1U
                return: 0
        ---
        state_modified_to_ref_lmx:
''','''                    at := at + 1U
                return: 0
            # 1 where right certainly lacks what the Model left asks: fewer places than left, or another name or TYPE at one of left's; more places after are right's own affair
            lacks:
                arena :@KernelArena state\\arena
                if: left = 0 || right = 0 || left = right
                    return: 0
                if: length(right) < length(left)
                    return: 1
                asked :@@ (cast: (@@) left\\storage)
                offered :@@ (cast: (@@) right\\storage)
                at :size_t 0U
                while: at < length(left)
                    if: Names\\arena_slot\\lookup(arena asked + at) != Names\\arena_slot\\lookup(arena offered + at)
                        return: 1
                    if: Printer\\arena_place\\field(arena asked + at) = Printer\\field\\record && Printer\\arena_place\\field(arena offered + at) = Printer\\field\\record
                        if: WalkText\\arena_slot_to_lmx\\recorded(arena asked + at) != WalkText\\arena_slot_to_lmx\\recorded(arena offered + at)
                            return: 1
                    # a Structure held by the Model: its TYPE is its own layout, the same names and TYPEs at the same places, no more and no fewer (a child of left's, so no walk goes round)
                    mine :@byte (cast: (@byte) asked[at])
                    if: mine != 0 && Records\\value\\type_of(mine) = Types\\arena_to_ref_lmx\\structure(arena) && ((cast: (@KernelLmx) mine))\\parent = left
                        theirs :@byte (cast: (@byte) offered[at])
                        if: theirs = 0 || Records\\value\\type_of(theirs) != Types\\arena_to_ref_lmx\\structure(arena) || length((cast: (@KernelLmx) mine)) != length((cast: (@KernelLmx) theirs))
                            return: 1
                        if: Walk\\state_layout_to_int\\lacks(state (cast: (@KernelLmx) mine) (cast: (@KernelLmx) theirs)) != 0
                            return: 1
                    at := at + 1U
                return: 0
        ---
        state_modified_to_ref_lmx:
'''),
# the admission: by the places, not by which Structure it is
('''                if: Walk\\state_model_to_ref_lmx\\of_type(state shown\\type 0) != model
                    return: 0
''','''                offered :@KernelLmx Walk\\state_model_to_ref_lmx\\of_type(state shown\\type 0)
                if: offered != model && (offered = 0 || Walk\\state_layout_to_int\\lacks(state model offered) != 0)
                    return: 0
'''),
('''                    if: Walk\\state_cell_check_to_int\\form(state needed_cells + needed_at) != 0
                        listing :int 0
''','''                    if: Walk\\state_cell_check_to_int\\form(state needed_cells + needed_at) != 0
                        # the check of a candidate that is not the Model itself is not run for the candidate yet: refused, so that no check is answered by another Structure
                        if: offered != model
                            state\\wanted := Names\\arena_address\\lookup(arena (cast: (@) model))
                            Walk\\state_form_to_int\\note(state "test of a requirement (a check that the build-test phase would execute)" 0)
                            return: 0
                        listing :int 0
'''),
# a formal's Model is named from where the formal is declared, the callee's group, not from the caller
('''                        formal_model :@KernelLmx Walk\\state_model_to_ref_lmx\\of_cell(state 0 formal_cell)
                        formal_into :@KernelLmx Walk\\state_formal_to_ref_lmx\\declared(state formal_cell)
''','''                        caller_origin :@KernelLmx state\\origin
                        state\\origin := group
                        formal_model :@KernelLmx Walk\\state_model_to_ref_lmx\\of_cell(state 0 formal_cell)
                        formal_into :@KernelLmx Walk\\state_formal_to_ref_lmx\\declared(state formal_cell)
                        state\\origin := caller_origin
'''),
# the address of a Structure goes into a place `@Model` by the Model's places: the table of conversions looks at the top places (or at the Model's places where more follow), the
# admission at the deep ones (refused 15)
('''                            return: (cast: (int) (Walk\\state_layout_to_int\\differs(state required (cast: (@KernelLmx) (pointee_fields\\target)@)) = 0))''',
 '''                            return: (cast: (int) (Walk\\state_layout_to_int\\differs(state required (cast: (@KernelLmx) (pointee_fields\\target)@)) = 0 || Walk\\state_layout_to_int\\lacks(state required (cast: (@KernelLmx) (pointee_fields\\target)@)) = 0))'''),
])
patch('interpreter.lm2', [
('''Walk\\state_layout_to_int\\differs(walking model item) != 0''','''Walk\\state_layout_to_int\\lacks(walking model item) != 0'''),
('''if: required != 0 && offered != 0 && Walk\\state_layout_to_int\\differs(walking required offered) = 0''',
 '''if: required != 0 && offered != 0 && Walk\\state_layout_to_int\\lacks(walking required offered) = 0'''),
])
print('applied admit')

# the programs and the rows
HERE=pathlib.Path(__file__).resolve().parent
TESTS=TREE/'lmx-dev/kernel-3/tests'
rows=[r for r in (HERE/'admit-rows.tsv').read_text(encoding='utf-8').splitlines() if r]
for r in rows:
    f=r.split('\t')[1]
    (TESTS/f).write_bytes((HERE/'kernel-3/tests'/f).read_bytes().replace(b'\r\n',b'\n'))
# two requests of the refusal batches are admissions now (the same names and TYPEs are one layout): they leave the batches and run as rows of their own
for n,keys in (('refused_rows_a',('shape_local',)),('refused_rows_b',('refused_same_fields_field','refused_same_fields_return','refused_same_fields_initial'))):
    t=TESTS/(n+'.lm2')
    b=t.read_bytes(); nl=b'\r\n' if b'\r\n' in b else b'\n'
    u=b.replace(b'\r\n',b'\n').split(b'\n')
    for key in keys:
        hit=[i for i,l in enumerate(u) if ('differs: %s"'%key).encode() in l]
        assert len(hit)==1,(n,key,hit)
        i=hit[0]
        assert b'first\\ask("' in u[i-2] and b'bad := bad + 1' in u[i+1],(n,key)
        del u[i-2:i+2]
    t.write_bytes(nl.join(u))
p=TREE/'tools/lmx_dev/acceptance_cases.tsv'
b=p.read_bytes(); nl='\r\n' if b'\r\n' in b else '\n'
lines=b.decode('utf-8').replace('\r\n','\n').rstrip('\n').split('\n')
have={l.split('\t')[0] for l in lines}
lines+=[r for r in rows if r.split('\t')[0] not in have]
p.write_bytes((nl.join(lines)+nl).encode('utf-8'))
print('admit rows written')
