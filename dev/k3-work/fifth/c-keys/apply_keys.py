# apply_keys.py KERNELFOLDER (over 230): every C call written in a product has its row, whichever module holds it (opus, 28 December): a method that compiled code never
# calls, as the target of a `post`, runs by the interpreter, which calls C through these rows alone. The wide walk of the keys, that ran only for a product carrying
# SLJIT, runs for every product; what no compiled text holds keeps no row and is refused as before
import io, sys
p = sys.argv[1] + "/unit.lm2"
raw = io.open(p, encoding="utf-8", newline="").read()
nl = "\r\n" if "\r\n" in raw else "\n"
s = raw.replace("\r\n", "\n")
old = '''                if: (state\\code_root = 0 || state\\code_root\\parent = 0) && Unit\\arena_root_to_int\\machine(arena root) != 0
                    state\\keys_wide := 1
                    at_module :size_t 0U
'''
new = '''                # every product gives each C call written in it a row, whichever module holds it: a method that compiled code never calls, as the target of a `post`,
                # runs by the interpreter, which calls C through these rows alone
                if: state\\code_root = 0 || state\\code_root\\parent = 0
                    state\\keys_wide := 1
                if: (state\\code_root = 0 || state\\code_root\\parent = 0) && Unit\\arena_root_to_int\\machine(arena root) != 0
                    at_module :size_t 0U
'''
assert s.count(old) == 1, s.count(old)
s = s.replace(old, new)
io.open(p, "w", encoding="utf-8", newline="").write(s.replace("\n", nl))
print("ok every product has a row for each C call written in it")
