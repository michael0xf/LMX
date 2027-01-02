# apply_header_level.py TREE (over hn234 and fifth's apply_libname.py): HOW AN INPUT IS WRITTEN IS DECIDED BY ITS DECLARATION. The header writer asked what an input is (an
# Array of no written extent, a copied Array, a second input of the name) with no level set, so the names of its TYPE were read from whatever method was walked last: for an input
# `@[]Model` a foreign method does not see `Model`, the head stayed as written and the signature of the native row refused (admit_array_model, «the native rows and thunks of
# the unit are not written», 11). The questions are asked from the level of the header
import io, os, sys

tree = sys.argv[1]
path = os.path.join(tree, "lmx-dev", "kernel-3", "kernel", "walk.lm2")
s = io.open(path, "r", encoding="utf-8", newline="").read().replace("\r\n", "\n")


def swap(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old[:200])
    s = s.replace(old, new)


# the second input of one name asks the same of the declaration
swap(r'''                    if: again != 0U && (L1Text\ctype\of((cast: (@char) state\want_name\storage) length(state\want_name)) != 0 || (state\want_head = 0 && (Walk\state_array_empty_to_int\empty(state state\want_cell) != 0''', r'''                    # what the input is, is asked at the level of its header, here and below
                    state\origin := holder
                    if: again != 0U && (L1Text\ctype\of((cast: (@char) state\want_name\storage) length(state\want_name)) != 0 || (state\want_head = 0 && (Walk\state_array_empty_to_int\empty(state state\want_cell) != 0''')

start = s.index(r'''                    # a pointer place to an Array takes the descriptor the caller gives: no copy (LMX_semantics :1983)
                    if: state\want_head = 0 && Walk\state_array_empty_to_int\empty(state state\want_cell) != 0
''')
stop = s.index(r'''                    if: array_of != 0 && Walk\arena_type_to_int\array(arena array_of) != 0 && Walk\arena_type_to_int\pointer(arena array_of) = 0
''', start)
old = s[start:stop]
asked = old[old.index(r'''                    array_of :@KernelLmx 0
'''):]
printed = old[:old.index(r'''                    # an Array formal receives copied elements''') if "# an Array formal receives copied elements" in old else old.index(r'''                    array_of :@KernelLmx 0
''')]
comment = old[len(printed):old.index(r'''                    array_of :@KernelLmx 0
''')]
head_line = r'''                    if: state\want_head = 0 && Walk\state_array_empty_to_int\empty(state state\want_cell) != 0
'''
assert printed.count(head_line) == 1 and asked.count(r'''array_of := Walk\state_formal_to_ref_lmx\declared(state state\want_cell)''') == 1, (printed, asked)
body = asked.replace("\n                    ", "\n                        ").replace(r'''                    array_of :@KernelLmx 0''', r'''                    array_of :@KernelLmx 0
                    if: emptied = 0''', 1)
new = r'''                    state\origin := holder
                    emptied :int 0
                    if: state\want_head = 0
                        emptied := Walk\state_array_empty_to_int\empty(state state\want_cell)
''' + comment + body.rstrip(" ") + r'''                    state\origin := 0
''' + printed.replace(head_line, r'''                    if: emptied != 0
''')
s = s[:start] + new + s[stop:]
io.open(path, "w", encoding="utf-8", newline="").write(s)
sys.stdout.write(new)
print("ok an input's header is asked at its own level")
