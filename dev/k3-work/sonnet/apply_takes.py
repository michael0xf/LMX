#!/usr/bin/env python3
# Item 36, sys.translate: a compiled method of the kernel that the unit hands the graph (`sys.fromLmx` the chief) is called. The unit states `lm0_graph` as the first formal
# of its prototype and passes it as the first actual, while the row's thunk takes the graph beside the values and only where the product's method takes it
# (`sys.toLmx` takes none). So the prototype decides: where its first formal is `lm0_graph`, a second helper takes the graph from the first actual and hands the rest.
# A row with owner places or places of a failure (bits 2 and 4), and a row that takes the graph where the prototype states none, are refused as before.
# usage: python3 -I apply_takes.py TREE
import sys, pathlib

p = pathlib.Path(sys.argv[1]) / "lmx-dev/kernel-3/tests/sljit_emit.lm2"
b = p.read_bytes()
nl = "\r\n" if b"\r\n" in b else "\n"
s = b.decode("utf-8").replace("\r\n", "\n")


def once(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old)
    s = s.replace(old, new)


once('''            if: row\\takes != 0U
                return: SljitRefusal\\reason\\told(s n "a call of a compiled method that takes an owner")
''', '''            # whether the prototype states the graph first, the hidden first formal of a method that takes it in the unit's walk
            graphed :int 0
            stated_cells :@@ (cast: (@@) declared\\storage)
            k_stated :size_t 0U
            while: k_stated < length(declared)
                if: SljitEmit\\cell_of\\floating(stated_cells + k_stated) != 0
                    first_name :@KernelLmx Names\\arena_slot\\lookup(arena stated_cells + k_stated)
                    if: first_name != 0 && Printer\\arena_name_word\\equals(arena first_name "lm0_graph") != 0
                        graphed := 1
                    break
                k_stated := k_stated + 1U
            if: row\\takes != 0U && (graphed = 0 || (row\\takes & 6U) != 0U)
                return: SljitRefusal\\reason\\told(s n "a call of a compiled method that takes an owner")
''')

once('''            helper :@SljitUnit\\Out @(SljitUnit\\out\\called)
''', '''            helper :@SljitUnit\\Out @(SljitUnit\\out\\called)
            if: graphed != 0
                helper := @(SljitUnit\\out\\called_graph)
''')

start = s.index('''            graph :@KernelLmx Thread\\item_to_ref_lmx\\graph(Thread\\ref_lmx\\current())
            return: Calls\\row_thunks_count_actuals_result_failure_graph\\call(''')
line_end = s.index("\n", s.index("return: Calls\\row_thunks_count_actuals_result_failure_graph\\call(", start)) + 1
head = s.rindex("        called:\n", 0, start)
body = s[head:line_end]
graph_line = "            graph :@KernelLmx Thread\\item_to_ref_lmx\\graph(Thread\\ref_lmx\\current())\n"
assert body.count(graph_line) == 1 and body.count(" actuals result failure ") == 1
second = body.replace("        called:\n", "        # the same call where the first actual is the graph: the thunk takes it beside the values\n        called_graph:\n", 1)
second = second.replace(graph_line, "            values :@@ actuals\n            graph :@KernelLmx ((cast: (@@KernelLmx) values[0]))@\n")
second = second.replace(" actuals result failure ", " (values + 1) result failure ")
s = s[:line_end] + second + s[line_end:]

p.write_bytes(s.replace("\n", nl).encode("utf-8"))
print("applied takes")
