# apply.py KERNELFOLDER: the methods under `os:` get their native rows, and the interpreter reads the branch of the platform the program is built for. modifiers.lm2, walk.lm2, native_rows.lm2, interpreter.lm2; over main
import sys,os
def read(n): return open(os.path.join(sys.argv[1],n),encoding='utf-8').read()
def write(n,t): open(os.path.join(sys.argv[1],n),'w',encoding='utf-8').write(t)
def lay(t,o,n,c=1):
    assert t.count(o)==c,(t.count(o),o[:110]); return t.replace(o,n)
t=read('modifiers.lm2')
i=t.index('        import: @layout\n')+len('        import: @layout\n')
t=t[:i]+'''        # THE BRANCH OF AN `os:` THAT A NAME IS TAKEN FROM: that of the target where it has the name, else `default`: what the branch of the target lacks is default's, a name at a time. target 0 is a
        # platform with no branch of its own name. 0 where neither has the name. The one reading of the rule: the walk, the binding of the native rows and by the walk the interpreter ask here
        arena_os_target_name_to_ref_lmx:
            arena :@KernelArena
            divided :@KernelLmx
            target :@KernelLmx
            name :@KernelLmx
            return: @KernelLmx
            branch:
                cells :@@ (cast: (@@) divided\\storage)
                @KernelLmx: picked := 0, other := 0
                at :size_t 0U
                while: at < length(divided)
                    word :@KernelLmx Names\\arena_slot\\lookup(arena cells + at)
                    if: word != 0 && Printer\\arena_place\\field(arena cells + at) = Printer\\field\\frame
                        if: target != 0 && word = target
                            picked := (cast: (@KernelLmx) cells[at])
                        if: Printer\\arena_name_word\\equals(arena word "default") != 0
                            other := (cast: (@KernelLmx) cells[at])
                    at := at + 1U
                if: picked != 0 && Modifiers\\arena_holder_name_to_int\\framed(arena picked name) != 0
                    return: picked
                if: other != 0 && Modifiers\\arena_holder_name_to_int\\framed(arena other name) != 0
                    return: other
                return: 0
        ---
        arena_holder_name_to_int:
            arena :@KernelArena
            holder :@KernelLmx
            name :@KernelLmx
            return: int
            # 1 where a Frame of the name stands in holder
            framed:
                cells :@@ (cast: (@@) holder\\storage)
                at :size_t 0U
                while: at < length(holder)
                    if: Names\\arena_slot\\lookup(arena cells + at) = name && Printer\\arena_place\\field(arena cells + at) = Printer\\field\\frame
                        return: 1
                    at := at + 1U
                return: 0
        ---
'''+t[i:]
write('modifiers.lm2',t)
t=read('walk.lm2')
i=t.index('                    os_branches :@@ (cast: (@@) os_cell\\storage)\n'); e='''                            chosen_at := chosen_at + 1U
                        if: os_picked = os_other
                            os_picked := 0
                        else:
                            os_picked := os_other
'''
j=t.index(e,i)+len(e)
t=t[:i]+'''                    # what the branch of the target lacks is default's, a name at a time
                    chosen_cell :@KernelLmx Modifiers\\arena_os_target_name_to_ref_lmx\\branch(arena os_cell state\\target name)
                    if: chosen_cell != 0
                        chosen_cells :@@ (cast: (@@) chosen_cell\\storage)
                        chosen_at :size_t 0U
                        while: chosen_at < length(chosen_cell) && found = 0
                            if: Names\\arena_slot\\lookup(arena chosen_cells + chosen_at) = name && Printer\\arena_place\\field(arena chosen_cells + chosen_at) = Printer\\field\\frame
                                state\\named := state\\named + 1
                                found := (cast: (@KernelLmx) (chosen_cells + chosen_at)@)
                            chosen_at := chosen_at + 1U
'''+t[j:]
write('walk.lm2',t)
t=read('native_rows.lm2')
t=lay(t,'''                    each := each + 1U
                return: 0
        ---
        arena_base_from_to_word_names_modules_count_to_int:
''','''                    # the methods of an `os:` stand in its branches: the one of the platform this program is built for, or default's, by the name of this step
                    if: cells[each] != 0 && Names\\arena_slot\\lookup(arena cells + each) != 0 && Printer\\arena_name_word\\equals(arena Names\\arena_slot\\lookup(arena cells + each) "os") != 0 && Records\\value\\type_of((cast: (@byte) cells[each])) = Types\\arena_to_ref_lmx\\structure(arena)
                        platform :@char Target\\target\\name()
                        standing :@KernelLmx Modifiers\\arena_os_target_name_to_ref_lmx\\branch(arena (cast: (@KernelLmx) cells[each]) Names\\arena_bytes_count\\intern(arena platform Memory\\text\\measure(platform)) word)
                        if: standing != 0
                            if: NativeRows\\arena_base_bytes_count_from_to_found_met\\reached(arena standing bytes count 0U length(standing) found met) != 0
                                return: 1
                    each := each + 1U
                return: 0
        ---
        arena_base_from_to_word_names_modules_count_to_int:
''')
write('native_rows.lm2',t)
t=read('interpreter.lm2')
t=lay(t,'''                    state\\names := Walk\\arena_to_ref_state\\open(state\\arena)
''','''                    state\\names := Walk\\arena_to_ref_state\\open(state\\arena)
                    # the branches of `os:` are read as this program was built, not as `default` stands
                    if: state\\names != 0
                        platform :@char Target\\target\\name()
                        state\\names\\target := Names\\arena_bytes_count\\intern(state\\arena platform Memory\\text\\measure(platform))
''')
write('interpreter.lm2',t); print('modifiers.lm2 1, walk.lm2 1, native_rows.lm2 1, interpreter.lm2 1')
