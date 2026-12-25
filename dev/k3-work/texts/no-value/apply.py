# apply.py KERNELFOLDER: a method that reaches the end of its body, or leaves it by a bare `return`, gives no value, whatever its group describes (LMX_semantics: «Bare return exits without a value; ordinary
# completion of the body likewise leaves the call without a return value»); only a USE of that value is refused. interpreter.lm2, by words
import sys,os
p=os.path.join(sys.argv[1],'interpreter.lm2'); t=open(p,encoding='utf-8').read(); n=0
def lay(o,w,k=1):
    global t,n
    assert t.count(o)==k,(t.count(o),o[:90]); t=t.replace(o,w); n+=k
lay('''                # a bare `return` leaves a procedure with no value
''','''                # a bare `return` leaves the method with no value
''')
lay('''Printer\\arena_name_word\\equals(arena word "return") != 0 && state\\frame\\procedure != 0
''','''Printer\\arena_name_word\\equals(arena word "return") != 0
''')
lay('''if: flow = Interpreter\\flows\\next && (frame\\procedure != 0 || Interpreter\\state_structure_to_int\\until_whole(state method) != 0)
''','''# the end of the body leaves the call without a value, as a bare `return` does (LMX_semantics, the description of a result): who asks for it is refused
                        if: flow = Interpreter\\flows\\next
''')
lay('refuse(state "a method that ends without return: is not interpreted yet")','refuse(state "a break or a continue that stands in no loop")')
lay('"the call of a method whose group describes no result gives no value"','"a call that gives no value is used as a value"',2)
# a statement that is a call goes to `called` itself; within an expression its value is asked for
lay('''                if: what = Builder\\cells\\call
                    return: called()
                if: what = Builder\\cells\\operation
                    return: operated()
''','''                if: what = Builder\\cells\\call
                    return: called_for_value()
                if: what = Builder\\cells\\operation
                    return: operated()
''')
i=t.index('            operated:\n'); o='                    return: called()\n'; j=t.index(o,i); t=t[:j]+'                    return: called_for_value()\n'+t[j+len(o):]; n+=1
lay('''            # the integer of the expression at slot, in the state's answer
            computed:
''','''            # a call within an expression: its value is asked for
            called_for_value:
                came :int called()
                if: came = Interpreter\\flows\\next && state\\answer\\state = Static\\states\\none
                    return: Interpreter\\state_rule_to_int\\refuse(state "a call that gives no value is used as a value")
                return: came
            # the integer of the expression at slot, in the state's answer
            computed:
''')
open(p,'w',encoding='utf-8').write(t); print('interpreter.lm2',n)
p=os.path.join(sys.argv[1],'interpreter_numbers.lm2'); t=open(p,encoding='utf-8').read(); n=0
lay('"the call of a method whose group describes no result gives no value"','"a call that gives no value is used as a value"'); open(p,'w',encoding='utf-8').write(t); print('interpreter_numbers.lm2',n)
if len(sys.argv)>2:   # apply.py KERNELFOLDER TESTSFOLDER: the two expectations of interpreter_check too
    p=os.path.join(sys.argv[2],'interpreter_check.lm2'); t=open(p,encoding='utf-8').read(); n=0
    lay('the call of a method whose group describes no result gives no value','a call that gives no value is used as a value')
    i=t.index('InterpreterCheck\\text_value_rule_to_int\\one("x :int 1" 0 "a method that ends without return: is not interpreted yet"'); a=t.rindex('\n',0,i)+1; b=t.index('\n',i)+1; t=t[:a]+t[b:]; n+=1
    open(p,'w',encoding='utf-8').write(t); print('interpreter_check.lm2',n)
