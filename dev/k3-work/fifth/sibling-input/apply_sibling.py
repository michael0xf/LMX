# apply_sibling.py KERNEL_FOLDER: an input that a call leaves out is read from the graph where the called method needs it only through what it calls. `demo: return: execute()`,
# `execute: log(5)`: `demo` never names `log`, so the call `Client\demo()` from outside wrote no read for it and handed 0 on to `execute` («a call through a field that holds
# no method»). The test whether the body names the input now takes the need of the places of the owner too, which the headers already go by.
import io, sys
K = sys.argv[1]
p = K + "/walk.lm2"
raw = io.open(p, encoding="utf-8", newline="").read()
nl = "\r\n" if "\r\n" in raw else "\n"
s = raw.replace("\r\n", "\n")
old = """                Memory\\address\\free(nodes)
                Memory\\address\\free(positions)
                return: named
            # the input whose cell is in state want_cell, left out by the call, read from the graph"""
new = """                Memory\\address\\free(nodes)
                Memory\\address\\free(positions)
                # a method may need the place only through what it calls, handing it on to a method beside it that reads it: the need of the owner's places says so
                if: named = 0 && state\\flat != 0 && state\\want_holder != 0 && Walk\\state_owner_to_int\\needed(state state\\want_holder callee wanted) != 0
                    named := 1
                return: named
            # the input whose cell is in state want_cell, left out by the call, read from the graph"""
assert s.count(old) == 1, s.count(old)
s = s.replace(old, new)
io.open(p, "w", encoding="utf-8", newline="").write(s.replace("\n", nl))
print("ok walk: an input needed through a call beside is read")
