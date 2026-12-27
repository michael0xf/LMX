# apply.py KERNELFOLDER: a step through a bare `@` whose known aim is a Structure with a `return:` or a method (README.md; over ../index-entry). Exact text, each once.
import sys
D=sys.argv[1]+'/'
def edit(f,pairs):
    t=open(D+f,encoding='utf-8').read()
    for a,b in pairs:
        if t.count(a)!=1: sys.exit('%s: %d times: %s'%(f,t.count(a),a[:120]))
        t=t.replace(a,b)
    open(D+f,'w',encoding='utf-8').write(t)
edit('walk.lm2',[(r"""            # the Model that the record or kept declaration at cell requires; 0 where it requires none
            of_cell:
""",r"""            # the Structure that a KNOWN AIM names, `saved :@ (copy(@X))`: X with a `return:` or a method of its own too. Such an X is no requirement of a place (of_type), but the place holds it, and its
            # fields are read by their numbers
            of_aim:
                arena :@KernelArena state\arena
                if: type = 0 || Walk\arena_type_to_int\pointer(arena type) = 0
                    return: 0
                target :@KernelLmx Walk\arena_type_to_ref_lmx\target(arena type)
                if: target = 0 || Walk\arena_type_to_int\pointer(arena target) != 0 || Walk\arena_type_to_int\structure(arena target) = 0
                    return: 0
                owner :@KernelLmx (cast: (@KernelLmx) ((cast: (@KernelTypeFields) target\storage)\target)@)
                if: owner = 0 || owner\parent = 0
                    return: 0
                # a record of the kernel's C is stepped through by C itself
                above :@KernelLmx Names\arena_address\lookup(arena (cast: (@) owner\parent))
                if: above != 0 && Printer\arena_name_word\equals(arena above "layout") != 0
                    return: 0
                return: owner
            # the Model that the record or kept declaration at cell requires; 0 where it requires none
            of_cell:
"""),
(r"""                        if: written != 0
                            model := Walk\state_model_to_ref_lmx\of_type(state written 0)
                state\wanted := kept_wanted
""",r"""                        if: written != 0
                            model := Walk\state_model_to_ref_lmx\of_type(state written 0)
                            if: model = 0
                                model := Walk\state_model_to_ref_lmx\of_aim(state written 0)
                state\wanted := kept_wanted
""")])
