# apply.py KERNELFOLDER: one refusal where the walk already refused (mac-sonnet, 29 December; mac-opus). kernel/translator.lm2: the next phase of a unit whose
# walk refused prints what the walk left. A method the walk refused is left unfinished, so what the Reader, the Builder or L1Unit says of such a unit follows from
# the walk's refusals and misleads (the «cast TYPE» words of a timing test and of the Commander came from it). It is not told any more; the line that L1Unit prints
# the unit stays (five rows of the table hold it). Where the walk refused nothing, L1Unit speaks as before: this phase is not reached then.
import pathlib, sys

p = pathlib.Path(sys.argv[1]) / 'translator.lm2'
s = p.read_bytes().decode('utf-8')
old = '''                if: refused = 0
                    printed :@char L1Unit\\write(arena := arena, declarations := declaration_graph, methods := method_graph, source := "R0", refused_rule := @detail, refused_node := @culprit, every := 1)
                    if: printed = 0
                        LowerOut\\text_word_to_int\\add(rule "the unit as the walk left it is refused by L1Unit: ")
                    else:
                        Memory\\address\\free(printed)
                        LowerOut\\text_word_to_int\\add(rule "L1Unit prints the unit as the walk left it, without the methods the walk refused")
                if: detail != 0
                    LowerOut\\text_word_to_int\\add(rule detail)
                slots[count] := Translator\\arena_parent_rule_node\\diagnostic(arena made rule\\bytes culprit)
'''
new = '''                printed_whole :int 0
                if: refused = 0
                    printed :@char L1Unit\\write(arena := arena, declarations := declaration_graph, methods := method_graph, source := "R0", refused_rule := @detail, refused_node := @culprit, every := 1)
                    if: printed != 0
                        Memory\\address\\free(printed)
                        printed_whole := 1
                # what the Reader, the Builder or L1Unit says of a unit the walk left unfinished follows from the walk's own refusals: it is not told
                if: printed_whole = 0
                    LowerOut\\text_to_int\\release(rule)
                    return: errors
                LowerOut\\text_word_to_int\\add(rule "L1Unit prints the unit as the walk left it, without the methods the walk refused")
                slots[count] := Translator\\arena_parent_rule_node\\diagnostic(arena made rule\\bytes culprit)
'''
if s.count(old) != 1:
    sys.exit('translator.lm2: the next phase is not where it was: %d places' % s.count(old))
p.write_bytes(s.replace(old, new).encode('utf-8'))
print('one refusal: a unit the walk left unfinished is not judged a second time')
