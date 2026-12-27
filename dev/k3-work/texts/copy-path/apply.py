# apply.py KERNELFOLDER: a path to a field that a written `copy` gives, `Copied\x` (README.md; over ../aim-callable). Exact text, each once.
import sys
D=sys.argv[1]+'/'
def edit(f,pairs):
    t=open(D+f,encoding='utf-8').read()
    for a,b in pairs:
        if t.count(a)!=1: sys.exit('%s: %d times: %s'%(f,t.count(a),a[:120]))
        t=t.replace(a,b)
    open(D+f,'w',encoding='utf-8').write(t)
edit('interpreter.lm2',[(r"""                if: count != 1U
                    return: Interpreter\state_rule_to_int\refuse(state "a path that names no one value is not interpreted yet")
                state\target := (cast: (@byte) found@)
                state\aimed_type := 0
                state\stored_into := base
""",r"""                # `Copied\x` where the Structure is written `copy(@A)`: the field of the source (LMX_semantics 14.3.1)
                given_by :int 0
                if: count = 0U && found = 0 && group_head = 0
                    found := Interpreter\arena_holder_label_kind_to_ref_ref\sourced(arena base Names\arena_slot\lookup(arena steps + (length(holder) - 1U)) @given_by)
                    if: given_by = 2
                        return: Interpreter\state_rule_to_int\refuse(state "a path into a Structure written as a merge is not interpreted yet: take it into the frame first")
                    if: found != 0 && given_by = 1
                        count := 1U
                if: count != 1U
                    return: Interpreter\state_rule_to_int\refuse(state "a path that names no one value is not interpreted yet")
                state\target := (cast: (@byte) found@)
                state\aimed_type := 0
                state\stored_into := base
""")])
edit('walk.lm2',[(r"""                            if: met\hits = 0
                                return: Walk\state_form_to_int\note(state "path_level" "A step names no Structure, no declared place""",r"""                            # `Copied\x` where Copied is written `copy(@A)`: the field is that of the source, whose records the copy shares (LMX_semantics 14.3.1)
                            if: met\hits = 0
                                given :c.NameHit sys.c\zero(c.NameHit)
                                given\level := 2
                                owner_before :@KernelLmx state\copy_owner
                                merge_before :int state\copy_merge
                                state\wanted := name
                                state\copy_merge := 0
                                gave :int Walk\state_copy_source_to_int\gives(state @given out\container)
                                composed :int state\copy_merge
                                state\copy_owner := owner_before
                                state\copy_merge := merge_before
                                if: gave > 1
                                    return: Walk\state_rule_to_int\refuse(state "the name is declared more than once at this level; write (i)name")
                                if: gave < 0
                                    return: Walk\state_form_to_int\note(state "a field that the sources of a `merge` give in different TYPEs" 0)
                                # the result of a `merge` is composed once a frame, at its first use, and the uses share it: a read of the source at each use would be another value after a store into the source
                                if: gave != 0 && composed != 0
                                    return: Walk\state_form_to_int\note(state "a path into a Structure written as a `merge`: take it into the frame first, `m :@ merge(..)`" 0)
                                if: gave = 1 && given\hits = 1 && given\unknown = 0 && given\type != 0
                                    state\pathtype := given\type
                                    state\steptype := given\type
                                    out\path_cell := given\cell
                                    out\path_owner := given\owner
                                    out\container := 0
                                    Walk\state_name_place_to_int\row(state name 5)
                                    return: 0
                            if: met\hits = 0
                                return: Walk\state_form_to_int\note(state "path_level" "A step names no Structure, no declared place""")])
