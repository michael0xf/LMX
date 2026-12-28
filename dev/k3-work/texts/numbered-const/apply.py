# apply.py KERNELFOLDER, for 230, after import-code and numbered-call: `(1)k`, the occurrence of a constant that several sources of an `import:` give (LMX_semantics.en.md:377), read only
import sys
def ed(f,*prs):
    q=sys.argv[1]+'/'+f; s=open(q,encoding='utf-8').read()
    for a,c in prs:
        assert s.count(a)==1,(f,s.count(a),a[:130]); s=s.replace(a,c)
    open(q,'w',encoding='utf-8').write(s)
ed('walk.lm2',('''                            if: block_word = 0 || Printer\\arena_name_word\\equals(arena block_word "const") = 0
                                continue
                            into\\hits := 0
                            into\\unknown := 0
                            into\\level := 2
''','''                            if: block_word = 0 || Printer\\arena_name_word\\equals(arena block_word "const") = 0
                                continue
                            # `(i)name`: the sources of a level that give the name are counted in the order written
                            if: numbered > 0
                                gave := gave + 1
                                chosen := source
                                if: gave != numbered
                                    continue
                                into\\asked := 1
                            into\\hits := 0
                            into\\unknown := 0
                            into\\level := 2
'''),('''                            state\\copy_owner := probe\\owner
                            state\\copy_merge := 0
                            gave := gave + 1
                    if: gave != 0
                        return: gave
                    here := here\\parent
''','''                            state\\copy_owner := probe\\owner
                            state\\copy_merge := 0
                            if: numbered > 0
                                return: 1
                            gave := gave + 1
                    # the level has the name and not that occurrence of it
                    if: gave != 0 && numbered > 0
                        return: 2
                    if: gave != 0
                        return: gave
                    here := here\\parent
'''),('''            imported:
                arena :@KernelArena state\\arena
                here :@KernelLmx state\\group
''','''            imported:
                arena :@KernelArena state\\arena
                numbered :int into\\asked
                here :@KernelLmx state\\group
'''),('''                    return: Walk\\state_form_to_int\\note(state "occurrence_place" "An occurrence `(i)name` of a name that no local declares is not written yet in a method.")
                if: asked = 5
                    owner :@KernelLmx met\\owner
''','''                    return: Walk\\state_form_to_int\\note(state "occurrence_place" "An occurrence `(i)name` of a name that no local declares is not written yet in a method.")
                # a constant of a source: its cell is read, as by the bare name
                if: asked = 5 && met\\owner = state\\copy_owner
                    return: Walk\\state_met_text_to_int\\spot(state @met text)
                if: asked = 5
                    owner :@KernelLmx met\\owner
'''))
ed('interpreter.lm2',('''                found :@@ Interpreter\\state_name_index_to_ref_ref\\occurrence(state named (cast: (size_t) answer\\magnitude))
                if: found = 0
''','''                found :@@ Interpreter\\state_name_index_to_ref_ref\\occurrence(state named (cast: (size_t) answer\\magnitude))
                if: found = 0 && Interpreter\\state_name_to_ref_ref\\visible(state named) = 0 && answer\\magnitude < 1000ULL
                    found := Interpreter\\state_name_index_to_ref_ref\\imported(state named (cast: (size_t) answer\\magnitude))
                if: found = 0
'''),('''        state_name_index_to_ref_ref:
            state :@InterpreterState
            name :@KernelLmx
            index :size_t
            return: @@
''','''        state_name_index_to_ref_ref:
            state :@InterpreterState
            name :@KernelLmx
            index :size_t
            return: @@
            # the constant number index among those that the `import:` lines of the nearest level that has it give: its cell in the source
            imported:
                walking :@WalkState Interpreter\\state_to_ref_WalkState\\asked(state)
                if: walking = 0 || name = 0 || state\\frame = 0
                    return: 0
                @KernelLmx: kept_wanted := walking\\wanted, kept_group := walking\\group, kept_method := walking\\method
                walking\\wanted := name
                walking\\group := state\\frame\\group
                walking\\method := state\\running_method
                met :c.NameHit sys.c\\zero(c.NameHit)
                met\\asked := (cast: (int) index) + 1
                gave :int Walk\\state_copy_source_to_int\\imported(walking @met)
                walking\\wanted := kept_wanted
                walking\\group := kept_group
                walking\\method := kept_method
                if: gave != 1
                    return: 0
                return: met\\cell
'''))
print('numbered-const lies')
