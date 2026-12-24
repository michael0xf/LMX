# apply.py KERNELFOLDER [pause]: the checks of a build are held by the graph of the interpreter's Thread from before its lane starts. interpreter.lm2. `pause` puts 20 ms between the start and the letter, for the proof of the fault only
import sys,os
p=os.path.join(sys.argv[1],'interpreter.lm2'); t=open(p,encoding='utf-8').read(); k=0
def lay(o,n):
    global t,k
    assert t.count(o)==1,(t.count(o),o[:110]); t=t.replace(o,n); k+=1
if 'only' not in sys.argv:
    lay('''                graph :@KernelLmx Graph\\arena_parent_count\\create(arena 0 0U)
                if: asker = 0 || graph = 0
                    Platform\\text\\line("tool: the checks of the build were not run: no memory for the asking Thread")
''','''                graph :@KernelLmx Graph\\arena_parent_count\\create(arena 0 1U)
                if: asker = 0 || graph = 0
                    Platform\\text\\line("tool: the checks of the build were not run: no memory for the asking Thread")
''')
    lay('''                schedule :@KernelLmx Thread\\item_to_ref_lmx\\schedule(service)
                if: Schedule\\item_now\\wait(schedule Clock\\ulong\\now()) != 0 || RunningLane\\arena_schedule\\start(arena schedule) != 0
''','''                # the graph of the interpreter's Thread holds the checks. The lane may end its first turn before the letter with them has come, and the collection at the end of a turn lets go what
                # nothing in the arena names (interpreter_check, 3 runs of 120: «more arguments than the method has inputs»). Here, after the Thread has its parent: taking a child walks the
                # whole graph of the child, and the checks lead to the whole program
                ((cast: (@@) graph\\storage))[0] := (cast: (@) tests)
                schedule :@KernelLmx Thread\\item_to_ref_lmx\\schedule(service)
                if: Schedule\\item_now\\wait(schedule Clock\\ulong\\now()) != 0 || RunningLane\\arena_schedule\\start(arena schedule) != 0
''')
if 'pause' in sys.argv:
    lay('''                Thread\\item\\make_current(asker)
                code :int Interpreter\\arena_asker_service_tests_to_int\\asked(home asker service tests)
''','''                Thread\\item\\make_current(asker)
                Platform\\ms\\milliseconds(20U)
                code :int Interpreter\\arena_asker_service_tests_to_int\\asked(home asker service tests)
''')
open(p,'w',encoding='utf-8').write(t); print('interpreter.lm2',k)
