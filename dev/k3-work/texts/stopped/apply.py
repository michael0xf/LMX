# apply.py KERNELFOLDER: where the turn ended, `run` of the interpreter answers `ended` and tells no value; a run on a Thread that is stopped already is refused in words. interpreter.lm2, door.lm2, exchange.lm2, interpreter_post.lm2; over ../parent
import sys,os
def read(n): return open(os.path.join(sys.argv[1],n),encoding='utf-8').read()
def write(n,t): open(os.path.join(sys.argv[1],n),'w',encoding='utf-8').write(t)
def lay(t,o,n,c=1):
    assert t.count(o)==c,(t.count(o),o[:110]); return t.replace(o,n)
t=read('interpreter.lm2')
t=lay(t,'''                        at := at + 1U
                    if: flow = Interpreter\\flows\\next
                        flow := Interpreter\\state_group_method_from_count_to_int\\entered(state group method 0U taken present)
''','''                        at := at + 1U
                    # a Thread that is stopped before the first statement runs nothing
                    if: flow = Interpreter\\flows\\next && began != 0 && Thread\\item_to_int\\running(began) = 0
                        flow := Interpreter\\state_rule_to_int\\refuse(state "the Thread of this run is stopped: nothing is run")
                    if: flow = Interpreter\\flows\\next
                        flow := Interpreter\\state_group_method_from_count_to_int\\entered(state group method 0U taken present)
''')
t=lay(t,'''                        if: flow = Interpreter\\flows\\ended
                            Memory\\destination_value_count\\fill(result 0 sizeof(StaticValue))
                            result\\state := Static\\states\\known
                            flow := Interpreter\\flows\\returned
''','''                        # the turn ended, by `sys.endturn()` (arena turn_ended is 1) or by a stop of the Thread: that is an outcome, no value was computed and none is told
                        if: flow = Interpreter\\flows\\ended
                            Memory\\destination_value_count\\fill(result 0 sizeof(StaticValue))
''')
t=lay(t,'''It goes back through every call, no `catch` meets it, and the run answers 0. The''','''It goes back through every call, no `catch` meets it, and the run answers `ended`. The''')
# the Thread asked whether it still runs is the one the run began on: a program may make another current, or none (`Thread\\item\\make_current(0)`), and goes on, as compiled
t=lay(t,'''                    if: Thread\\item_to_int\\running(Thread\\ref_lmx\\current()) = 0
                        return: Interpreter\\flows\\ended
''','''                    if: state\\began != 0 && Thread\\item_to_int\\running(state\\began) = 0
                        return: Interpreter\\flows\\ended
''')
t=lay(t,'''                if: began != 0
                    state\\own_top := Thread\\item_to_ref_lmx\\graph(began)
''','''                state\\began := began
                if: began != 0
                    state\\own_top := Thread\\item_to_ref_lmx\\graph(began)
''')
write('interpreter.lm2',t)
t=read('layout.lm2')
t=lay(t,'''            own_top :@KernelLmx
            heads :@InterpreterHead
''','''            own_top :@KernelLmx
            # that Thread itself: whether it still runs is asked between the statements
            began :@KernelLmx
            heads :@InterpreterHead
''')
write('layout.lm2',t)
t=read('door.lm2')
t=lay(t,'''                        if: flow != Interpreter\\flows\\returned || value\\type != 0
''','''                        if: (flow != Interpreter\\flows\\returned && flow != Interpreter\\flows\\ended) || value\\type != 0
''')
t=lay(t,'''                    if: flow != Interpreter\\flows\\returned
                        if: rule = 0
                            rule := "the document could not be run"
''','''                    if: flow != Interpreter\\flows\\returned && flow != Interpreter\\flows\\ended
                        if: rule = 0
                            rule := "the document could not be run"
''')
write('door.lm2',t)
t=read('interpreter_post.lm2')
t=lay(t,'''                if: flow = Interpreter\\flows\\returned
                    if: arena\\turn_ended != 0
''','''                if: flow = Interpreter\\flows\\returned || flow = Interpreter\\flows\\ended
                    if: arena\\turn_ended != 0
''')
write('interpreter_post.lm2',t)
t=read('exchange.lm2')
t=lay(t,'''                if: flow = Interpreter\\flows\\returned
                    return: Exchange\\served\\done
                words@ := rule
''','''                # where the method ended the turn there is no value: whoever waits gets the bare note that closes the wait and calls nothing, as from machine code (replied)
                if: flow = Interpreter\\flows\\returned || flow = Interpreter\\flows\\ended
                    return: Exchange\\served\\done
                words@ := rule
''')
write('exchange.lm2',t); print('interpreter.lm2 5, layout.lm2 1, door.lm2 2, interpreter_post.lm2 1, exchange.lm2 1')
