# apply_sibling.py KERNEL_FOLDER: an input that a call leaves out is read from the graph where the called method, or a method beside it that it calls, names it.
# Methods of a program only; the kernel's stay as they were. `demo: return: execute()`, `execute: log(5)`: `demo` never names `log`, so the call `Client\demo()` from outside wrote no read for it and handed the declared value on
# (0 for a bare `@`: «a call through a field that holds no method»; for `n :int 7` the 7 after the graph held 9). The test whether the body names the input now reads the
# methods beside the callee that it calls as well, each once. (Not the need of the owner's places: that says «all of them» after any call beside, and reads in the kernel's
# modules then asked for the graph in a method called from a foreign thread.)
import io, sys
K = sys.argv[1]
p = K + "/walk.lm2"
raw = io.open(p, encoding="utf-8", newline="").read()
nl = "\r\n" if "\r\n" in raw else "\n"
s = raw.replace("\r\n", "\n")
def sub(old, new):
    global s
    assert s.count(old) == 1, (old[:80], s.count(old))
    s = s.replace(old, new)
start = s.index("\n            input_named:\n")
end = s.index("\n            # the input whose cell is in state want_cell, left out by the call, read from the graph", start)
head, body, tail = s[:start], s[start:end], s[end:]
def inbody(old, new):
    global body
    assert body.count(old) == 1, (old[:80], body.count(old))
    body = body.replace(old, new)
inbody("""                named :int 0
                while: depth > 0U && named = 0
                    node :@KernelLmx (cast: (@KernelLmx) nodes[depth - 1U])
""", """                named :int 0
                # the methods beside the callee that it calls are read too, each once: what one of them names, the callee hands on. A program's methods only: in the kernel's
                # modules the walk would name the module's places for the graph, which a method called from a foreign thread has none of
                beside_of :@KernelLmx 0
                if: Walk\\state_node_root_to_int\\kernel_cell(state callee) = 0
                    beside_of := callee\\parent
                beside_room :size_t 1U
                if: beside_of != 0
                    beside_room := length(beside_of) + 1U
                beside_met :@@ (cast: (@@) Memory\\count_size\\allocate(beside_room sizeof(size_t)))
                if: beside_met = 0
                    Memory\\address\\free(nodes)
                    Memory\\address\\free(positions)
                    return: 1
                beside_met[0] := (cast: (@) callee)
                beside_count :size_t 1U
                beside_next :size_t 1U
                while: named = 0 && (depth > 0U || beside_next < beside_count)
                    if: depth = 0U
                        nodes[0] := (cast: (@) beside_met[beside_next])
                        positions[0] := 0U
                        beside_next := beside_next + 1U
                        depth := 1U
                    node :@KernelLmx (cast: (@KernelLmx) nodes[depth - 1U])
""")
inbody("""                    if: name != 0 && name = wanted
                        named := 1
""", """                    if: name != 0 && name = wanted
                        named := 1
                    if: named = 0 && name != 0 && beside_of != 0
                        beside :@@ Names\\arena_structure_name_index\\field(arena beside_of name 0U)
                        if: beside != 0 && Unit\\state_slot_to_int\\method(state beside) != 0
                            beside_at :size_t 0U
                            while: beside_at < beside_count && (cast: (@byte) beside_met[beside_at]) != (cast: (@byte) beside@)
                                beside_at := beside_at + 1U
                            if: beside_at >= beside_count && beside_count < beside_room
                                beside_met[beside_count] := (cast: (@) beside@)
                                beside_count := beside_count + 1U
""")
inbody("""                Memory\\address\\free(positions)
                return: named""", """                Memory\\address\\free(positions)
                Memory\\address\\free(beside_met)
                return: named""")
s = head + body + tail
io.open(p, "w", encoding="utf-8", newline="").write(s.replace("\n", nl))
print("ok walk: an input named by a method beside the callee is read")
