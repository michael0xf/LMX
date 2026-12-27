# apply.py KERNELFOLDER, over graph-field: a path into the unnamed Structure that a declaration is given, `Rs :@ (` fields `)`, `Rs\field` and `Rs\(i)field`. The head was written by its bare name, as
# a local of the method is; a declaration of the root reaches the method as a hidden formal, `lm_Rs[0]`, and the C did not compile. The head is written as any read of it is
import sys
def ed(f,*prs):
    q=sys.argv[1]+'/'+f; s=open(q,encoding='utf-8').read()
    for a,c in prs:
        assert s.count(a)==1,(f,s.count(a),a[:130]); s=s.replace(a,c)
    open(q,'w',encoding='utf-8').write(s)
ed('walk.lm2',
('''                    if: base_word != 0 && LowerOut\\text_name_to_int\\add(text base_word) != 0
                        return: 2
                    if: base_word = 0
                        base_written''','''                    # a word is written as its read is: a place of an owner above is a hidden formal
                    by_read :int (cast: (int) (base_word = 0 || Printer\\arena_place\\field(arena operands) = Printer\\field\\atom))
                    if: by_read = 0 && LowerOut\\text_name_to_int\\add(text base_word) != 0
                        return: 2
                    if: by_read != 0
                        base_written'''),
('''LowerOut\\text_char_to_int\\put(text '(') != 0 || LowerOut\\text_name_to_int\\add(text base_name) != 0 || LowerOut\\text_word_to_int\\add(text ", ") != 0
                    return: 2
                state\\callee := 0
''','''LowerOut\\text_char_to_int\\put(text '(') != 0
                    return: 2
                state\\callee := 0
                if: Printer\\arena_place\\field(arena operands) = Printer\\field\\atom
                    head_written :int Walk\\state_slot_text_to_int\\node(state operands text)
                    if: head_written != 0
                        return: head_written
                else:
                    if: LowerOut\\text_name_to_int\\add(text base_name) != 0
                        return: 2
                if: LowerOut\\text_word_to_int\\add(text ", ") != 0
                    return: 2
'''))
print('root-group lies')
