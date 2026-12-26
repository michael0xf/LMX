# The phases of a traced translation, set by gdb at the boundaries of the steps (a measurement only).
#   CF4_TRACE=out.tsv gdb -q -batch -x trace_gdb.py --args TRACED_TOOL recipe.lm2 FOLDER program.lm2 OUT
# cf4_phase (trace_rt.c):
#   0 the start of the tool, up to the kernel's graph built (not recorded)
#   1 the tail of the tool's own text continues the graph (the Builder's pass at the start)
#   2 the Thread begins; the recipe, the program file and the folders of the packages are read; and what follows the compilation (the texts, the files)
#   3 the program continues the graph (the Builder's pass over the old cells), each time
#   4 the first walk, with Splice held, outside phase 8
#   5 the second walk, where the unit is written once more, outside phase 8
#   6 the declarations of the unit
#   7 the L1 text read back, the C printed, joined and checked
#   8 inside Walk state_node_size_size_to_int_reach from: what the groups reached from a caller take by `context:`, asked for a call (walk.lm2 context_taken)
import gdb, subprocess
tool = gdb.objfiles()[0].filename
symbols = [l.split()[-1] for l in subprocess.run(['nm', tool], capture_output=True, text=True).stdout.splitlines()]
def named(prefix):
    found = [s for s in symbols if s.startswith(prefix)]
    assert len(found) == 1, (prefix, found)
    return found[0]
state = {'loaded': 0, 'walks': 0, 'now': 0, 'kept': []}
def phase(n):
    state['now'] = n
    gdb.parse_and_eval('cf4_phase = %d' % n)
def reach_in():
    state['kept'].append(state['now']); phase(8)
def reach_out():
    phase(state['kept'].pop())
class Leave(gdb.FinishBreakpoint):
    def __init__(self, act):
        super().__init__(gdb.newest_frame(), internal=True); self.act = act
    def stop(self):
        self.act(); return False
class Enter(gdb.Breakpoint):
    def __init__(self, name, on_enter=None, on_leave=None):
        super().__init__(named(name), internal=True); self.on_enter = on_enter; self.on_leave = on_leave
    def stop(self):
        if self.on_enter: self.on_enter()
        if self.on_leave: Leave(self.on_leave)
        return False
def continued_in():
    phase(3 if state['loaded'] else 1)
def continued_out():
    if state['loaded']: phase(4)
def loaded():
    gdb.parse_and_eval('cf4_root((void *)$rax)'); state['loaded'] = 1; phase(2)
def walk_open():
    state['walks'] += 1
    if state['walks'] == 2: phase(5)
gdb.execute('set pagination off'); gdb.execute('set confirm off')
Enter('l_Builder_arena_root_bytes_count_refusal_c', continued_in, continued_out)
Enter('l_Stub_load_graph_', None, loaded)
Enter('l_Walk_arena_to_ref_state_open_', walk_open)
Enter('l_UnitDeclarations_arena_module_groups_cou_d345', lambda: phase(6))
Enter('l_Translator_arena_phase_errors_declaratio', lambda: phase(7))
Enter('l_Tool_arena_root_made_compile_', None, lambda: phase(2))
Enter('l_Walk_state_node_size_size_to_int_reach_f', reach_in, reach_out)
Enter('l_Stub_finish_run_', lambda: gdb.parse_and_eval('cf4_dump()'))
gdb.execute('run')
