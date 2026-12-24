# apply.py KERNELFOLDER: the owner of an activation is the nearest group above that is active, not only the next one; a nearer group that is not active still gives its names first. interpreter.lm2; over ../os
import sys,os
p=os.path.join(sys.argv[1],'interpreter.lm2'); t=open(p,encoding='utf-8').read(); k=0
def lay(o,n,c=1):
    global t,k
    assert t.count(o)==c,(t.count(o),o[:110]); t=t.replace(o,n); k+=1
lay('''                frame\\parent := Interpreter\\state_group_to_ref_InterpreterFrame\\active(state group\\parent)
''','''                frame\\parent := Interpreter\\state_group_to_ref_InterpreterFrame\\owning(state group)
''')
lay('''            active:
                at :@InterpreterFrame state\\frame
                while: at != 0 && at\\group != group
                    at := at\\parent
                return: at
''','''            active:
                at :@InterpreterFrame state\\frame
                while: at != 0 && at\\group != group
                    at := at\\parent
                return: at
            # the frame of the nearest group above that is active: a method may stand in a group that no call has entered, `record\\add` of a module whose method runs
            owning:
                above :@KernelLmx group\\parent
                while: above != 0
                    held :@InterpreterFrame Interpreter\\state_group_to_ref_InterpreterFrame\\active(state above)
                    if: held != 0
                        return: held
                    above := above\\parent
                return: 0
''')
lay('''                    if: Interpreter\\state_name_to_ref_ref\\visible(state label) = 0
                        slot :@@ (cast: (@@) head\\slots[at])
''','''                    if: Interpreter\\state_name_to_ref_ref\\visible(state label) = 0 || Interpreter\\state_group_slot_label_to_int\\nearer(state group (cast: (@@) head\\slots[at]) label) != 0
                        slot :@@ (cast: (@@) head\\slots[at])
''')
lay('''        state_group_method_to_int:
            state :@InterpreterState
            group :@KernelLmx
            method :@KernelLmx
            return: int
            started:
''','''        state_group_slot_label_to_int:
            state :@InterpreterState
            group :@KernelLmx
            slot :@@
            label :@KernelLmx
            return: int
            # 1 where the record of the name at slot, in a group above that is not active, stands nearer than the active owner that has the name
            nearer:
                at :@InterpreterFrame state\\frame
                while: at != 0 && Interpreter\\frame_name_to_ref_ref\\place(state\\arena at label) = 0
                    at := at\\parent
                if: at = 0 || at = state\\frame
                    return: 0
                above :@KernelLmx group\\parent
                while: above != 0 && above != at\\group
                    cells :@@ (cast: (@@) above\\storage)
                    if: slot >= cells && slot < cells + length(above)
                        return: 1
                    above := above\\parent
                return: 0
        ---
        state_group_method_to_int:
            state :@InterpreterState
            group :@KernelLmx
            method :@KernelLmx
            return: int
            started:
''')
open(p,'w',encoding='utf-8').write(t); print('interpreter.lm2',k)
