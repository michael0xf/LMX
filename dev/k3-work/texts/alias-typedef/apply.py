# apply.py KERNELFOLDER: the typedefs of the signatures that the aliases of the modules name (`Host :: @(Calls\host_data)`). A path of such an alias is read as the text of the module where the alias
# stands. It was read as the text of whatever method the walk had last: after a method of the program the names of the kernel are hidden, the typedef was passed over in silence, and a native row
# that spells it was refused, «a declaration spells a type word that is no system TYPE and no type of the unit»
import sys
def ed(f,*prs):
    q=sys.argv[1]+'/'+f; s=open(q,encoding='utf-8').read()
    for a,c in prs:
        assert s.count(a)==1,(f,s.count(a),a[:130]); s=s.replace(a,c)
    open(q,'w',encoding='utf-8').write(s)
ed('walk.lm2',('''                            module := (cast: (@KernelLmx) module_cell@)
                    if: module != 0
                        cells :@@ (cast: (@@) module\\storage)
                        at :size_t 0U
                        while: at < length(module)
''','''                            module := (cast: (@KernelLmx) module_cell@)
                    if: module != 0
                        cells :@@ (cast: (@@) module\\storage)
                        at :size_t 0U
                        # whose names a path sees is told by where it stands (state_to_int system_method): here in this module, or in the cell number at of the root
                        state\\method := module
                        while: at < length(module)
                            state\\index := at
'''))
ed('unit.lm2',('''                    if: outcome = 0
                        aliased_answer :int Walk\\state_holder_text_to_int\\aliases(state root declarations 0U)
''','''                    walked_method :@KernelLmx state\\method
                    walked_index :size_t state\\index
                    if: outcome = 0
                        aliased_answer :int Walk\\state_holder_text_to_int\\aliases(state root declarations 0U)
'''),('''                    if: outcome = 0
                        neither :@KernelLmx UnitDeclarations\\arena_groups_count_to_ref_lmx\\mixed(arena groups group_count)
''','''                    state\\method := walked_method
                    state\\index := walked_index
                    if: outcome = 0
                        neither :@KernelLmx UnitDeclarations\\arena_groups_count_to_ref_lmx\\mixed(arena groups group_count)
'''))
print('alias-typedef lies')
