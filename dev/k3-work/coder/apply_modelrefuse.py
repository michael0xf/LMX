#!/usr/bin/env python3
# A pointer to a Structure of a program that declares a result and holds a method has no C type of its name: said by words instead of C that does not build, until it is a model (plan 29).
# The kernel declares C types for its signatures. usage: python3 -I apply_modelrefuse.py TREE (over kernel 223)
import sys, pathlib
TREE=pathlib.Path(sys.argv[1]); K=TREE/'lmx-dev/kernel-3/kernel'
p=K/'walk.lm2'; b=p.read_bytes(); nl='\r\n' if b'\r\n' in b else '\n'
s=b.decode('utf-8').replace('\r\n','\n')
def sub(old,new):
    global s
    assert s.count(old)==1,(s.count(old),old[:80])
    s=s.replace(old,new)
sub('''                if: type != 0
                    return: Walk\\state_type_to_int\\bare(state type)
                ats :size_t Builder\\arena_word_to_size_t\\ats(arena head)
''','''                if: type != 0
                    if: Walk\\state_type_to_int\\bare(state type) != 0
                        return: 1
                    if: Walk\\state_type_to_int\\unnamed_result(state type) = 0
                        return: 0
                    # a signature named by a word is the TYPE of a function, and C declares it
                    named_at :size_t Builder\\arena_word_to_size_t\\ats(arena head)
                    if: named_at < length(head) && Records\\value\\type_of((cast: (@byte) head)) = Types\\arena_to_ref_lmx\\characters(arena)
                        named :@KernelLmx Names\\arena_bytes_count\\intern(arena (cast: (@char) head\\storage) + named_at length(head) - named_at)
                        if: named != 0 && Walk\\state_name_to_ref_lmx\\signature(state named) != 0
                            return: 0
                    return: 1
                ats :size_t Builder\\arena_word_to_size_t\\ats(arena head)
''')
sub('''            bare:
                arena :@KernelArena state\\arena
                current :@KernelLmx type
''','''            unnamed_result:
                # 1 where the TYPE points to a Structure of a program that declares a result and holds a method: C has no type of its name
                arena :@KernelArena state\\arena
                if: type = 0 || Walk\\arena_type_to_int\\pointer(arena type) = 0
                    return: 0
                aimed_at :@KernelLmx Walk\\arena_type_to_ref_lmx\\target(arena type)
                if: aimed_at = 0 || Walk\\arena_type_to_int\\pointer(arena aimed_at) != 0 || Walk\\arena_type_to_int\\structure(arena aimed_at) = 0
                    return: 0
                held_owner :@KernelLmx (cast: (@KernelLmx) ((cast: (@KernelTypeFields) aimed_at\\storage)\\target)@)
                if: held_owner = 0 || held_owner\\parent = 0 || Walk\\state_node_root_to_int\\kernel_cell(state held_owner) != 0 || Walk\\state_group_to_int\\declares_result(state held_owner) = 0 || Unit\\state_slot_to_int\\holds_method(state (cast: (@@) @held_owner)) = 0
                    return: 0
                owner_above :@KernelLmx Names\\arena_address\\lookup(arena (cast: (@) held_owner\\parent))
                return: (cast: (int) (owner_above = 0 || Printer\\arena_name_word\\equals(arena owner_above "layout") = 0))
            bare:
                arena :@KernelArena state\\arena
                current :@KernelLmx type
''')
# a record the Builder finished (`r :@Calc 0`) is written from its own TYPE
sub('''                    spelled :@KernelLmx WalkText\\arena_slot_to_lmx\\item(arena slot)
                    if: spelled = 0
                        return: Walk\\state_form_to_int\\note(state "record_text" "A record written as text is not written yet.")
''','''                    if: Walk\\state_type_to_int\\unnamed_result(state Records\\value\\type_of(Printer\\arena_slot_to_ref_byte\\recorded(arena slot))) != 0
                        return: Walk\\state_form_to_int\\note(state "a pointer to a Structure that declares a result and holds a method is not written yet" 0)
                    spelled :@KernelLmx WalkText\\arena_slot_to_lmx\\item(arena slot)
                    if: spelled = 0
                        return: Walk\\state_form_to_int\\note(state "record_text" "A record written as text is not written yet.")
''')
p.write_bytes(s.replace('\n',nl).encode('utf-8'))
print('applied modelrefuse')
# the programs and the rows
HERE=pathlib.Path(__file__).resolve().parent
TESTS=TREE/'lmx-dev/kernel-3/tests'
rows=[r for r in (HERE/'modelrefuse-rows.tsv').read_text(encoding='utf-8').splitlines() if r]
for r in rows:
    f=r.split('\t')[1]
    src=HERE/'kernel-3'/f[3:] if f.startswith('../') else HERE/'kernel-3/tests'/f
    (TESTS/f).write_bytes(src.read_bytes().replace(b'\r\n',b'\n'))
q=TREE/'tools/lmx_dev/acceptance_cases.tsv'
b=q.read_bytes(); nl='\r\n' if b'\r\n' in b else '\n'
lines=b.decode('utf-8').replace('\r\n','\n').rstrip('\n').split('\n')
have={l.split('\t')[0] for l in lines}
lines+=[r for r in rows if r.split('\t')[0] not in have]
q.write_bytes((nl.join(lines)+nl).encode('utf-8'))
print('modelrefuse rows written')
