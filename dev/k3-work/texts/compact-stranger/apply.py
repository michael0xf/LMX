# apply.py KERNELFOLDER (opus, by mac-numbers, 27 December): a tool that does not know its own kernel writes the kernel's methods too, and the entries of those whose address the kernel takes. An entry is
# written for no method of the work list, as the code of the root is, so what it calls was counted as called by the root of the PROGRAM: a recipe with `start: compact` was refused for `return: 5`.
# The text of a method of the kernel is the kernel's, whoever stands in the work list
import sys
def ed(f,*prs):
    q=sys.argv[1]+'/'+f; s=open(q,encoding='utf-8').read()
    for a,c in prs:
        assert s.count(a)==1,(f,s.count(a),a[:130]); s=s.replace(a,c)
    open(q,'w',encoding='utf-8').write(s)
ed('walk.lm2',('''                if: whose = 0U
                    state\\root_asks := 1
                    return: 0
''','''                if: whose = 0U
                    # the entry of a method of the kernel is no text of the program
                    if: state\\method != 0 && state\\method != state\\code_root && Walk\\state_node_root_to_int\\kernel_cell(state state\\method) != 0
                        return: 0
                    state\\root_asks := 1
                    return: 0
'''),('''            # the method reached_number is called by the code of the root
            rooted:
''','''            # the method reached_number is called by the code of the root; by the entry of a method of the kernel it is not
            rooted:
                if: state\\method != 0 && state\\method != state\\code_root && Walk\\state_node_root_to_int\\kernel_cell(state state\\method) != 0
                    return: 0
'''))
print('compact-stranger lies')
