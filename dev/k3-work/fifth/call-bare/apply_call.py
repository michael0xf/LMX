# apply_call.py KERNEL_FOLDER: a call through a bare `@` or `lmx` with no written value is refused by words: its method is not named at the place, and
# the walk wrote a call with the running group's signature that its own reader refused (exit 14, no words). Over 80b4601155 after tolmx/apply_tolmx.py.
import io, sys
K = sys.argv[1]
p = K + "/walk.lm2"
raw = io.open(p, encoding="utf-8", newline="").read()
nl = "\r\n" if "\r\n" in raw else "\n"
s = raw.replace("\r\n", "\n")
old = """                if: through != 0 && state\\found != 0
                    shape_type :@KernelLmx state\\found
"""
new = """                if: through != 0 && (state\\found = Types\\arena_to_ref_lmx\\pointer(arena) || state\\found = Types\\arena_to_ref_lmx\\lmx_pointer(arena))
                    return: Walk\\state_form_to_int\\note(state "a call through a bare pointer, whose method is not named at the place, is not written yet" 0)
                if: through != 0 && state\\found != 0
                    shape_type :@KernelLmx state\\found
"""
assert s.count(old) == 1, s.count(old)
s = s.replace(old, new)
io.open(p, "w", encoding="utf-8", newline="").write(s.replace("\n", nl))
print("ok walk: a call through a bare pointer is refused by words")
