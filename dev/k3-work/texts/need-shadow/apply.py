# apply.py KERNELFOLDER: a name that the group of a method declares is not a need of the place of the owner under that name. The table of the needs set the bit for the text of such a group, and a
# caller that has the name for a local was given a hidden formal of it: the address of the caller was refused
import sys
def ed(f,*prs):
    q=sys.argv[1]+'/'+f; s=open(q,encoding='utf-8').read()
    for a,c in prs:
        assert s.count(a)==1,(f,s.count(a),a[:130]); s=s.replace(a,c)
    open(q,'w',encoding='utf-8').write(s)
ed('walk.lm2',('''                            stack[depth] := (cast: (@) here@)
                            positions[depth] := 0U
                            depth := depth + 1U
                state\\named := kept_named
''','''                            stack[depth] := (cast: (@) here@)
                            positions[depth] := 0U
                            depth := depth + 1U
                # a place that this node, or one between it and the owner, declares anew is not read by its own text
                shaded :size_t 0U
                while: failed = 0 && shaded < table\\place_count
                    if: ((table\\masks[node_at * table\\words + shaded / 64U] >> (shaded % 64U)) & (cast: (ulonglong) 1)) != (cast: (ulonglong) 0)
                        if: Walk\\state_shadow_to_int\\between(state node owner (cast: (@KernelLmx) table\\places[shaded])) != 0
                            table\\masks[node_at * table\\words + shaded / 64U] := table\\masks[node_at * table\\words + shaded / 64U] - ((cast: (ulonglong) 1) << (shaded % 64U))
                    shaded := shaded + 1U
                state\\named := kept_named
'''))
print('need-shadow lies')
