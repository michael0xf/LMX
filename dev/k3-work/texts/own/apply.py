# apply.py KERNELFOLDER: whose text a group is, is asked against the graph of the Thread that BEGAN the run, not of the one that is current now. layout.lm2 (one field), interpreter.lm2; over ../words
import sys,os
def laid(name,pairs):
    p=os.path.join(sys.argv[1],name); t=open(p,encoding='utf-8').read()
    for o,n,c in pairs:
        assert t.count(o)==c,(name,t.count(o),o[:100]); t=t.replace(o,n)
    open(p,'w',encoding='utf-8').write(t); print(name,len(pairs))
laid('layout.lm2',[('''            library_rule :@char
            heads :@InterpreterHead
''','''            library_rule :@char
            # the top of the graph of the Thread that began this run: a program may make another Thread current, and its text stays its own (Interpreter owned)
            own_top :@KernelLmx
            heads :@InterpreterHead
''',1)])
laid('interpreter.lm2',[
('''        frame_to_int:
            frame :@InterpreterFrame
            return: int
            # 1 where the group of the frame is of the program's own text: from it up to the top of the graph of the current Thread''','''        frame_top_to_int:
            frame :@InterpreterFrame
            top :@KernelLmx
            return: int
            # 1 where the group of the frame is of the program's own text: from it up to top, that of the graph of the Thread that began the run,''',1),
('''                thread :@KernelLmx Thread\\ref_lmx\\current()
                top :@KernelLmx 0
                if: thread != 0
                    top := Thread\\item_to_ref_lmx\\graph(thread)
                while: top != 0 && top\\parent != 0
                    top := top\\parent
                at :@KernelLmx frame\\group
''','''                at :@KernelLmx frame\\group
''',1),
('Interpreter\\frame_to_int\\owned(state\\frame)','Interpreter\\frame_top_to_int\\owned(state\\frame state\\own_top)',3),
('''                state\\arena := arena
                state\\result := result
                state\\frame := 0
''','''                state\\arena := arena
                began :@KernelLmx Thread\\ref_lmx\\current()
                state\\own_top := 0
                if: began != 0
                    state\\own_top := Thread\\item_to_ref_lmx\\graph(began)
                while: state\\own_top != 0 && state\\own_top\\parent != 0
                    state\\own_top := state\\own_top\\parent
                state\\result := result
                state\\frame := 0
''',1)])
