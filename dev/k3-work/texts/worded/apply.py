# apply.py KERNELFOLDER: a value is read with the word of its TYPE before it only where the reader was given no TYPE; the bytes of an answer of machine code and of an element have none. interpreter.lm2; over ../alias
import sys,os
p=os.path.join(sys.argv[1],'interpreter.lm2'); t=open(p,encoding='utf-8').read(); k=0
def lay(o,n,c=1):
    global t,k
    assert t.count(o)==c,(t.count(o),o[:110]); t=t.replace(o,n); k+=1
lay('''                return: Interpreter\\state_type_record_value_to_int\\loaded(state Records\\value\\type_of(record) record value)
''','''                return: Interpreter\\state_type_record_value_to_int\\loaded(state 0 record value)
''')
lay('''                # an element of an Array of Structures is the instance, with the record's own TYPE
                if: type = 0
                    type := Records\\value\\type_of(record)
''','''                # a TYPE that is given says that these are bytes with nothing before them, an element or what machine code answered; 0 says that the word of the TYPE stands before the record. The word is
                # not looked for where it may not be: that is memory of someone else
                worded :int 0
                # an element of an Array of Structures is the instance, with the record's own TYPE
                if: type = 0
                    type := Records\\value\\type_of(record)
                    worded := 1
''')
lay('''                if: Records\\value\\type_of(record) = type
                    # a fraction as written''','''                if: worded != 0
                    # a fraction as written''')
lay('''                    Memory\\destination_source_count\\copy((cast: (@byte) (shelf + 1)) record Types\\item\\bytes(type))
                    Static\\arena_record_result_to_int\\literal(arena (cast: (@byte) (shelf + 1)) value)
                    Memory\\address\\free(shelf)
                if: value\\state''','''                    Memory\\destination_source_count\\copy((cast: (@byte) (shelf + 1)) record Types\\item\\bytes(type))
                    exact :int Numbers\\arena_record_to_int\\exact(arena (cast: (@byte) (shelf + 1)) @(value\\negative) @(value\\magnitude) @(value\\exponent))
                    if: exact != 0
                        value\\state := Static\\states\\known
                        value\\floating := 1
                        value\\type := 0
                    else:
                        Static\\arena_record_result_to_int\\literal(arena (cast: (@byte) (shelf + 1)) value)
                    Memory\\address\\free(shelf)
                    if: exact != 0
                        return: Interpreter\\flows\\next
                if: value\\state''')
open(p,'w',encoding='utf-8').write(t); print('interpreter.lm2',k)
