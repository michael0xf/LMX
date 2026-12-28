# apply.py KERNELFOLDER, for 231, over 230: a path from outside into a Structure written as `copy(..)` or `merge(..)` reads what is written and is refused by one rule on both roads (fable_pc, 28 December; LMX_semantics 14.3)
import sys
def ed(f,*prs):
    q=sys.argv[1]+'/'+f; s=open(q,encoding='utf-8',newline='').read()
    for a,c in prs:
        assert s.count(a)==1,(f,s.count(a),a[:130]); s=s.replace(a,c)
    open(q,'w',encoding='utf-8',newline='').write(s)
C="a path into a Structure written as a `copy`: take it into the frame first, `c :@ (copy(..))`"
M="a path into a Structure written as a `merge`: take it into the frame first, `m :@ (merge(..))`"
ed('walk.lm2',
('''                            # `Copied\\x` where Copied is written `copy(@A)`: the field is that of the source, whose records the copy shares (LMX_semantics 14.3.1)
''','''                            # `Copied\\x` where Copied is written `copy(@A)`: the result is a value of a frame; the path reads what is written, and no field x is (LMX_semantics 14.3, 17.3.11)
'''),
('''                                # the result of a `merge` is composed once a frame, at its first use, and the uses share it: a read of the source at each use would be another value after a store into the source
                                if: gave != 0 && composed != 0
                                    return: Walk\\state_form_to_int\\note(state "a path into a Structure written as a `merge`: take it into the frame first, `m :@ merge(..)`" 0)
                                if: gave = 1 && given\\hits = 1 && given\\unknown = 0 && given\\type != 0
                                    state\\pathtype := given\\type
                                    state\\steptype := given\\type
                                    out\\path_cell := given\\cell
                                    out\\path_owner := given\\owner
                                    out\\container := 0
                                    Walk\\state_name_place_to_int\\row(state name 5)
                                    return: 0
''','''                                if: gave != 0 && composed != 0
                                    return: Walk\\state_rule_to_int\\refuse(state "'''+M+'''")
                                if: gave != 0
                                    return: Walk\\state_rule_to_int\\refuse(state "'''+C+'''")
'''))
ed('interpreter.lm2',
('''                # `Copied\\x` where the Structure is written `copy(@A)`: the field of the source (LMX_semantics 14.3.1)
''','''                # `Copied\\x` where the Structure is written `copy(@A)`: the path reads what is written, and no field x is (LMX_semantics 14.3, 17.3.11)
'''),
('''                        return: Interpreter\\state_rule_to_int\\refuse(state "a path into a Structure written as a merge is not interpreted yet: take it into the frame first")
                    if: found != 0 && given_by = 1
                        count := 1U
''','''                        return: Interpreter\\state_rule_to_int\\refuse(state "'''+M+'''")
                    if: found != 0 && given_by = 1
                        return: Interpreter\\state_rule_to_int\\refuse(state "'''+C+'''")
'''))
print('copy-from-outside lies')
