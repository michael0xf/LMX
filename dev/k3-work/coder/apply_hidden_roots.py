# apply_hidden_roots.py TREE (over refs/opus/233B and dev/k3-work/fifth/aimed/apply_aimed.py, which gives `roots\code_hidden`): the set of the hidden code stands among the
# tables of the roots and is marked there with them (opus, 29 December: «the table goes among the roots, beside the others»). The field of the arena goes
import io, os, subprocess, sys

tree = sys.argv[1]
root = os.path.join(tree, "lmx-dev", "kernel-3")
files = {}


def read(name):
    if name not in files:
        files[name] = io.open(os.path.join(root, name), "r", encoding="utf-8", newline="").read().replace("\r\n", "\n")
    return files[name]


def swap(name, old, new):
    s = read(name)
    assert s.count(old) == 1, (name, s.count(old), old[:140])
    files[name] = s.replace(old, new)


swap("kernel/layout.lm2", "            code_hidden :@\n", "")
swap("kernel/arena.lm2", "                arena\\code_hidden := 0\n", "")
swap("kernel/native_rows.lm2", r'''                if: arena != 0 && arena\code_hidden != 0 && RowTable\table_width_key_to_ref_ref\find((cast: (@KernelLmx) arena\code_hidden) 1U address) != 0
                    Platform\text\abort("a call through a place that holds a method which takes places of the levels around it, where the call does not know them, is not written yet for compiled code")
''', r'''                if: arena != 0 && arena\root != 0
                    seen_roots :@KernelRootFields (cast: (@KernelRootFields) arena\root\storage)
                    if: seen_roots\code_hidden != 0 && (seen_roots\code_hidden)@ != 0 && RowTable\table_width_key_to_ref_ref\find((cast: (@KernelLmx) (seen_roots\code_hidden)@) 1U address) != 0
                        Platform\text\abort("a call through a place that holds a method which takes places of the levels around it, where the call does not know them, is not written yet for compiled code")
''')
swap("kernel/native_rows.lm2", r'''                            if: arena\code_hidden = 0
                                arena\code_hidden := (cast: (@) RowTable\arena_kind_parent_next_width_room_to_ref_lmx\made(arena Types\arena_to_ref_lmx\pointer_array(arena) arena\root 0 1U 8U))
                            if: arena\code_hidden = 0 || RowTable\arena_table_width_key_word_to_int\put(arena (cast: (@KernelLmx) arena\code_hidden) 1U code 0) != 0
''', r'''                            hidden_roots :@KernelRootFields (cast: (@KernelRootFields) arena\root\storage)
                            if: (hidden_roots\code_hidden)@ = 0
                                (hidden_roots\code_hidden)@ := (cast: (@) RowTable\arena_kind_parent_next_width_room_to_ref_lmx\made(arena Types\arena_to_ref_lmx\pointer_array(arena) arena\root 0 1U 8U))
                            if: (hidden_roots\code_hidden)@ = 0 || RowTable\arena_table_width_key_word_to_int\put(arena (cast: (@KernelLmx) (hidden_roots\code_hidden)@) 1U code 0) != 0
''')
swap("kernel/collection.lm2", r'''state_table_to_int\marked(state (cast: (@KernelLmx) arena\code_hidden) 1U)''', r'''state_table_to_int\marked(state (cast: (@KernelLmx) (roots\code_hidden)@) 1U)''')

for name, body in sorted(files.items()):
    io.open(os.path.join(root, name), "w", encoding="utf-8", newline="").write(body)
generator = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "cloud-opus", "gen", "places.py")
subprocess.run([sys.executable, "-I", generator, tree, os.path.join(root, "tests", "sljit_places.lm2")], check=True)
print("ok the hidden code stands among the tables of the roots: " + " ".join(sorted(files)))
