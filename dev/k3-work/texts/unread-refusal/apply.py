# apply.py KERNELFOLDER, over left-known: the refusal of a method that only a field names is thrown away with its walk (unit.lm2 left), so its sentence is not made. To choose the
# sentence the whole tree of the program was searched for the name, once or twice for every refusal: 85 % of the translation of the forms of Mix
import sys
def ed(f,*prs):
    q=sys.argv[1]+'/'+f; s=open(q,encoding='utf-8').read()
    for a,c in prs:
        assert s.count(a)==1,(f,s.count(a),a[:130]); s=s.replace(a,c)
    open(q,'w',encoding='utf-8').write(s)
ed('unit.lm2',('''                rule :@LowerText LowerOut\\to_ref_text\\new()
                if: rule = 0
                    return: 1
                if: state\\form_sentence = 0
                    LowerOut\\text_word_to_int\\add(rule state\\form)
''','''                rule :@LowerText LowerOut\\to_ref_text\\new()
                if: rule = 0
                    return: 1
                # a method that only a field names: it is left out, and the walk with all its words is thrown away; the row is counted and nobody reads it
                if: state\\aimed_from != 0U && state\\writing >= state\\aimed_from
                    LowerOut\\text_word_to_int\\add(rule "a method that only a field names is refused")
                    unread :int Unit\\arena_refused_text_node_to_int\\note(state\\arena Unit\\state_to_ref_array\\list(state) rule state\\method)
                    LowerOut\\text_to_int\\release(rule)
                    return: unread
                if: state\\form_sentence = 0
                    LowerOut\\text_word_to_int\\add(rule state\\form)
'''))
print('unread-refusal lies')
