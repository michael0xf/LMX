#!/usr/bin/env python3
# `import:` in a block inside a method (mac-sonnet for mac-opus, 28 December 2026): `python3 -I apply.py KERNELFOLDER`. Over texts' seven parts of 230 (main b9e08d361).
# The names it exposes are found from the list the statement stands in, up to the method: the block first, then those around it, then as before.
import sys, pathlib, shutil
K = pathlib.Path(sys.argv[1])

def lay(name, old, new, count=1):
    p = K / name
    s = p.read_text(encoding='utf-8')
    assert s.count(old) == count, (name, old[:120], s.count(old))
    p.write_text(s.replace(old, new), encoding='utf-8', newline='\n')

lay('walk.lm2', '''        state_copy_source_to_int:
''', r'''        state_list_to_int_within:
            state :@WalkState
            list :@KernelLmx
            return: int
            # 1 where the list is the method being written or a list inside it
            method:
                up :@KernelLmx list
                while: state\method != 0 && up != 0
                    if: up = state\method
                        return: 1
                    up := up\parent
                return: 0
        ---
        state_copy_source_to_int:
''')
# the line runs nothing wherever in the method it stands
lay('walk.lm2', r'''                # an `import:` among the lines of the method exposes names (the search of a level reads it) and runs nothing. In a block inside the method it is not written yet
                if: Walk\lmx_text_to_int\among(word "import") != 0 && state\method != 0 && state\list = state\method''', r'''                # an `import:` among the lines of the method, or of a block inside it, exposes names (the search of a level reads it) and runs nothing
                if: Walk\lmx_text_to_int\among(word "import") != 0 && Walk\state_list_to_int_within\method(state state\list) != 0''')
# a constant: the search begins at the list of the statement
lay('walk.lm2', r'''                if: state\method != 0 && state\method\parent = state\group
                    here := state\method
                while: here != 0 && here\parent != 0
                    # the index of a level knows its `import` cells''', r'''                if: state\method != 0 && state\method\parent = state\group
                    here := state\method
                    if: Walk\state_list_to_int_within\method(state state\list) != 0
                        here := state\list
                while: here != 0 && here\parent != 0
                    # the index of a level knows its `import` cells''')
# a call by the bare name: the imports of the block, then of those around it, up to the method
lay('walk.lm2', r'''                    if: group = state\group && state\method != 0 && state\method\parent = group
                        callee := Walk\state_holder_name_to_ref_lmx\exposed(state state\method name)''', r'''                    if: group = state\group && state\method != 0 && state\method\parent = group
                        around :@KernelLmx state\method
                        if: Walk\state_list_to_int_within\method(state state\list) != 0
                            around := state\list
                        while: around != 0 && state\named = 0
                            callee := Walk\state_holder_name_to_ref_lmx\exposed(state around name)
                            if: around = state\method
                                break
                            around := around\parent''')
# a call by its number
lay('walk.lm2', r'''                if: state\method != 0 && state\method\parent = state\group
                    level := state\method
                while: level != 0
                    total :size_t 0U
                    # the calls of a name are cells of the method too: of the method only the imports are asked
                    if: level != state\method''', r'''                if: state\method != 0 && state\method\parent = state\group
                    level := state\method
                    if: Walk\state_list_to_int_within\method(state state\list) != 0
                        level := state\list
                while: level != 0
                    total :size_t 0U
                    # the calls of a name are cells of the method too: of the method and its blocks only the imports are asked
                    if: Walk\state_list_to_int_within\method(state level) = 0''')

# the interpreter asks the same questions of the block it runs
lay('interpreter.lm2', r'''                walking\method := state\running_method
                met :c.NameHit sys.c\zero(c.NameHit)
                gave :int Walk\state_copy_source_to_int\imported(walking @met)''', r'''                walking\method := state\running_method
                @KernelLmx: kept_list := walking\list
                walking\list := state\running_block
                met :c.NameHit sys.c\zero(c.NameHit)
                gave :int Walk\state_copy_source_to_int\imported(walking @met)
                walking\list := kept_list''')
lay('interpreter.lm2', r'''                walking\method := state\running_method
                met :c.NameHit sys.c\zero(c.NameHit)
                met\asked := (cast: (int) index) + 1
                gave :int Walk\state_copy_source_to_int\imported(walking @met)''', r'''                walking\method := state\running_method
                @KernelLmx: kept_list := walking\list
                walking\list := state\running_block
                met :c.NameHit sys.c\zero(c.NameHit)
                met\asked := (cast: (int) index) + 1
                gave :int Walk\state_copy_source_to_int\imported(walking @met)
                walking\list := kept_list''')
lay('interpreter.lm2', r'''                    nearest :@KernelLmx Walk\state_holder_name_to_ref_lmx\exposed(walking state\running_method name)
                    if: walking\named = 1
                        return: nearest''', r'''                    around :@KernelLmx state\running_method
                    up :@KernelLmx state\running_block
                    while: up != 0 && up != state\running_method
                        up := up\parent
                    if: up = state\running_method && state\running_block != 0
                        around := state\running_block
                    while: around != 0
                        nearest :@KernelLmx Walk\state_holder_name_to_ref_lmx\exposed(walking around name)
                        if: walking\named = 1
                            return: nearest
                        if: around = state\running_method
                            break
                        around := around\parent''')
lay('interpreter.lm2', r'''                        numbering\method := state\running_method
                        numbered_method :@KernelLmx Walk\state_slot_into_to_ref_lmx_numbered\method(numbering slot @numbered_owner @numbered_place)''', r'''                        numbering\method := state\running_method
                        @KernelLmx: numbering_list := numbering\list
                        numbering\list := state\running_block
                        numbered_method :@KernelLmx Walk\state_slot_into_to_ref_lmx_numbered\method(numbering slot @numbered_owner @numbered_place)
                        numbering\list := numbering_list''')
print('import in a block laid')
here = pathlib.Path(__file__).resolve().parent
for f in sorted((here / 'kernel-3' / 'tests').glob('*.lm2')):
    shutil.copyfile(f, K.parent / 'tests' / f.name)
