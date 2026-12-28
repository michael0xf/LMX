# apply_debug.py KERNEL_FOLDER (DEBUG-STAND-AND-STEP-20261227.md, the first slice, fifth's half; over join229): the point before each statement, the stand on the
# thread's own stack, where each frame stands and its number, the observation of the calls; interpreter_debug.lm2 is copied beside. The control letters are mac's
# (kernel/control.lm2: Control\letter\take and wait, Control\letter_answer\reply)
import io, sys, os, shutil
K = sys.argv[1]
def edit(name, pairs):
    p = K + "/" + name
    raw = io.open(p, encoding="utf-8", newline="").read()
    nl = "\r\n" if "\r\n" in raw else "\n"
    s = raw.replace("\r\n", "\n")
    for old, new in pairs:
        assert s.count(old) == 1, (name, old[:100], s.count(old))
        s = s.replace(old, new)
    io.open(p, "w", encoding="utf-8", newline="").write(s.replace("\n", nl))
edit("layout.lm2", [
(r"""            # the requests this Thread has sent to the parser service, which number their replies
            requests :@size_t
""", r"""            # the requests this Thread has sent to the parser service, which number their replies
            requests :@size_t
            # the control letters waiting in the box (kernel/control.lm2 counts them), the activations of the interpreter numbered so far and the stands
            control :@int, activations :@size_t, stands :@size_t
            # the control call whose reply waits for a stand, and a stop at the next point wanted (a `pause` of a Thread that runs nothing leaves both)
            asked :@@, marked :@int
"""),
(r"""            block :@KernelLmx
            # which inputs an explicit actual of this call supplied, by the number of the place (LMX_semantics 17.3.10)
            supplied :ulonglong
""", r"""            block :@KernelLmx
            # which inputs an explicit actual of this call supplied, by the number of the place (LMX_semantics 17.3.10)
            supplied :ulonglong
            # for the debugger: the method of the activation, the list and the number of the statement that runs, and the number of the activation
            method :@KernelLmx
            at_list :@KernelLmx, at :size_t, number :size_t
"""),
])
edit("message.lm2", [
(r"""                    thread\requests := RuntimeRecords\arena_value_to_ref_size_t\make(arena 0U)
""", r"""                    thread\requests := RuntimeRecords\arena_value_to_ref_size_t\make(arena 0U)
                    thread\control := RuntimeRecords\arena_value_to_ref_int\make(arena 0)
                    thread\activations := RuntimeRecords\arena_value_to_ref_size_t\make(arena 0U)
                    thread\stands := RuntimeRecords\arena_value_to_ref_size_t\make(arena 0U)
                    thread\asked := RuntimeRecords\arena_value_to_ref_ref\make(arena 0)
                    thread\marked := RuntimeRecords\arena_value_to_ref_int\make(arena 0)
"""),
])
edit("interpreter.lm2", [
# a frame of a call carries its method and its number
(r"""                frame\group := group
                frame\places := Graph\arena_parent_count\create(state\arena 0 4U)
                frame\used := 0U
""", r"""                frame\group := group
                frame\method := method
                frame\at_list := 0
                frame\at := 0U
                frame\number := InterpreterDebug\state_to_size_t\numbered(state)
                frame\places := Graph\arena_parent_count\create(state\arena 0 4U)
                frame\used := 0U
"""),
# a list keeps the frame's place of the list around it
(r"""            walked:
                flow :int Interpreter\flows\next
                # a block that a suspended activation stands in has its level already""", r"""            statements:
                at_frame :@InterpreterFrame state\frame
                kept_list :@KernelLmx 0
                kept_at :size_t 0U
                if: at_frame != 0
                    kept_list := at_frame\at_list
                    kept_at := at_frame\at
                flow :int Interpreter\state_structure_to_int\step_list(state code)
                if: at_frame != 0
                    at_frame\at_list := kept_list
                    at_frame\at := kept_at
                return: flow
            walked:
                flow :int Interpreter\flows\next
                # a block that a suspended activation stands in has its level already"""),
# the point before a statement
(r"""                    if: walking != 0 && Walk\state_slot_to_int\disabled(walking cells + at) != 0
                        at := at + 1U
                        continue
""", r"""                    if: walking != 0 && Walk\state_slot_to_int\disabled(walking cells + at) != 0
                        at := at + 1U
                        continue
                    if: state\frame != 0
                        state\frame\at_list := code
                        state\frame\at := at
                    # the observation point: a control letter waits, or the run was marked to stop here (DEBUG-STAND-AND-STEP, section 1)
                    if: state\began != 0 && InterpreterDebug\thread_to_int\wanted(state\began) != 0
                        stood :int InterpreterDebug\state_to_int\stand(state)
                        if: stood != Interpreter\flows\next
                            return: stood
"""),
])
s = io.open(K + "/interpreter.lm2", encoding="utf-8").read().replace("\r\n", "\n")
a = s.index("        state_structure_to_int:\n")
b = s.index("            statements:\n                if: Interpreter\\state_to_size_t\\spent(state) != 0", a)
s = s[:b] + "            step_list:\n" + s[b + len("            statements:\n"):]
io.open(K + "/interpreter.lm2", "w", encoding="utf-8", newline="\n").write(s)
# the end of a turn that ran a method, on both roads (by the row and interpreted): a control call still kept and no stand made is answered (fable_pc, 28 December)
edit("exchange.lm2", [
(r"""            called:
                words@ := 0
""", r"""            called:
                made :int made_once()
                current :@KernelLmx Thread\ref_lmx\current()
                if: current != 0
                    InterpreterDebug\thread_value_to_int\ended(current value made)
                return: made
            made_once:
                words@ := 0
"""),
])
shutil.copy(os.path.join(os.path.dirname(os.path.abspath(__file__)), "interpreter_debug.lm2"), K + "/interpreter_debug.lm2")
print("ok the point, the stand, the numbers and the observation")
