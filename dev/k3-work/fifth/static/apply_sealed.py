# apply_sealed.py TREE (over refs/opus/234A and apply_selfown.py): 72.1 — the kernel's items are read into the sealed chain by ONE method, the start of a product and the
# tool that translates it. Its body is the start's (kernel/stub.lm2 as 234A has it: the chunk reserved first, the base, the kernel's own tables made inside the run,
# the pieces, the cells that wait settled once, the trim, the new mutable root), moved into kernel/splice.lm2. Two differences from the start's: the pieces are cut by
# a number of root items, not by bytes (the sources and the printed text of one graph differ in length, and every piece appends to the root, so the boundaries must be
# the same); and the native rows are bound only where asked — the tool's own native code is not the product's.
import difflib, io, os, sys

tree = sys.argv[1]
kernel = os.path.join(tree, "lmx-dev", "kernel-3", "kernel")


def load(name):
    raw = io.open(os.path.join(kernel, name), encoding="utf-8", newline="").read()
    return raw.replace("\r\n", "\n"), "\r\n" if "\r\n" in raw else "\n"


def store(name, text, nl):
    io.open(os.path.join(kernel, name), "w", encoding="utf-8", newline="").write(text.replace("\n", nl))


def one(text, old, new, where):
    assert text.count(old) == 1, (where, text.count(old), old)
    return text.replace(old, new)


# the start's own block that the method replaces, its code lines as refs of bm234 have them (the marks of the modifiers among them)
KNOWN = [
    'reserved :int Arena\\arena_bytes_to_int\\reserve(arena 8U * split + Arena\\chunks\\system)',
    'if: reserved = 0',
    'arena\\graph_base := arena\\eternal_last\\bytes',
    'roots :@KernelRootFields (cast: (@KernelRootFields) arena\\root\\storage)',
    'older_names :@KernelLmx (cast: (@KernelLmx) (roots\\names)@)',
    'older_strings :@KernelLmx (cast: (@KernelLmx) (roots\\spellings_index)@)',
    'older_native :@KernelLmx (cast: (@KernelLmx) (roots\\native)@)',
    'older_marks :@KernelLmx (cast: (@KernelLmx) (roots\\marked)@)',
    '(roots\\marked)@ := 0',
    'ModifierMarks\\arena_donor_to_int\\joined(arena older_marks)',
    'kernel_rows :size_t ((cast: (@size_t) c.lm_native_row_count))@',
    '(roots\\native)@ := (cast: (@) RowTable\\arena_kind_parent_next_width_room_to_ref_lmx\\made(arena Types\\arena_to_ref_lmx\\pointer_array(arena) arena\\root 0 2U kernel_rows))',
    'Tables\\arena_donor_to_int\\joined(arena older_native)',
    '(roots\\names)@ := 0',
    '(roots\\spellings_index)@ := 0',
    'Names\\arena_donor_to_int\\joined(arena older_names older_strings)',
    'size_t: taken := 0U, piece := 0U, least := 262144U',
    'while: taken < split && taken < least',
    'taken := Splice\\text_count_start_to_size_t_item\\item(text split taken)',
    'kernel :@KernelLmx L1Graph\\arena_bytes_count_refusal\\read(arena text taken @refusal)',
    'first_cells :size_t 0U',
    'if: kernel != 0',
    'first_cells := length(kernel)',
    'if: kernel != 0 && taken < split',
    'arena\\owing_held := 1',
    'while: kernel != 0 && taken < split',
    'piece := taken',
    'while: piece < split && piece - taken < least',
    'piece := Splice\\text_count_start_to_size_t_item\\item(text split piece)',
    'more_settled :size_t 0U',
    'if: Builder\\arena_root_bytes_count_refusal\\continued(arena kernel text + taken piece - taken @refusal @more_settled) != 0',
    'kernel := 0',
    'taken := piece',
    'if: arena\\owing_held != 0',
    'arena\\owing_held := 0',
    'if: kernel != 0 && arena\\waiting_lost = 0',
    'late :size_t 0U',
    'arena\\owing_from := first_cells',
    'if: Builder\\arena_root_from\\owing(arena kernel length(kernel) @late) != 0',
    'kernel := 0',
    'arena\\owing_from := 0U',
    'if: kernel != 0',
    'NativeRows\\arena_root_from_to_to_int\\bound(arena kernel 0U length(kernel) arena\\system_end)',
    'sealed_names :@KernelLmx (cast: (@KernelLmx) (roots\\names)@)',
    'sealed_spellings :@KernelLmx (cast: (@KernelLmx) (roots\\spellings_index)@)',
    'sealed_native :@KernelLmx (cast: (@KernelLmx) (roots\\native)@)',
    'if: reserved = 0',
    'Arena\\arena\\trim(arena)',
    'Retention\\arena_to_int\\close(arena)',
    'arena\\marks_behind := (roots\\marked)@',
    '(roots\\marked)@ := 0',
    'if: sealed_native != 0',
    'arena\\natives_sealed := (cast: (@) sealed_native)',
    '(roots\\native)@ := (cast: (@) RowTable\\arena_kind_parent_next_width_room_to_ref_lmx\\made(arena Types\\arena_to_ref_lmx\\pointer_array(arena) arena\\root sealed_native 2U 16U))',
    'if: (roots\\native)@ = 0',
    'kernel := 0',
    'if: Names\\arena_next_to_int\\fronted(arena sealed_names sealed_spellings) != 0',
    'kernel := 0',
    'if: kernel != 0',
    'root := Graph\\arena_parent_count\\create(arena 0 length(kernel))',
    'if: root != 0',
    'Memory\\destination_source_count\\copy(root\\storage kernel\\storage length(kernel) * sizeof(@))',
    'cells :@@ (cast: (@@) root\\storage)',
    'at :size_t 0U',
    'while: at < length(root)',
    'held :@KernelLmx Records\\value\\type_of((cast: (@byte) cells[at]))',
    'if: held = Types\\arena_to_ref_lmx\\structure(arena) || held = Types\\arena_to_ref_lmx\\characters(arena)',
    'child :@KernelLmx (cast: (@KernelLmx) cells[at])',
    'if: child\\parent = kernel',
    'child\\parent := root',
    'at := at + 1U',
]

METHOD = """        # WHERE A PIECE OF THE KERNEL'S TEXT ENDS: before the item of the root that begins with `immutable:`, the heads-th after start. The same place in the sources
        # and in the printed text of one graph, whatever their lines and lengths, since it is a module's head
        text_count_start_heads_to_size_t:
            text :@char
            size_t: count start heads
            return: size_t
            piece:
                at :size_t start
                met :size_t 0U
                while: at < count
                    at := Splice\\text_count_start_to_size_t_item\\item(text count at)
                    if: at < count && count - at >= 10U && Memory\\left_right_count\\compare(text + at "immutable:" 10U) = 0
                        met := met + 1U
                        if: met >= heads
                            return: at
                return: count
        ---
        # THE KERNEL'S ITEMS, READ INTO THE SEALED CHAIN, one way for the start of a product and for the tool that translates it (work_plan.md, item 72.1). The run
        # is open. The chain is reserved first, so that the graph lies in one chunk; the kernel's tables of names are made inside the run; the text is loaded in
        # pieces that end before a module's head, three modules each; the cells that wait are settled once; the root is made again in the mutable chain. bound: the native rows of the running
        # program are written into the records (the start alone). 0 where the reader refuses (refusal) or memory is short
        arena_text_split_bound_refusal_to_ref_lmx:
            arena :@KernelArena
            const: text :@char
            split :size_t
            bound :int
            refusal :@@P0Document
            return: @KernelLmx
            sealed:
                root :@KernelLmx 0
                reserved :int Arena\\arena_bytes_to_int\\reserve(arena 8U * split + Arena\\chunks\\system)
                if: reserved = 0
                    arena\\graph_base := arena\\eternal_last\\bytes
                roots :@KernelRootFields (cast: (@KernelRootFields) arena\\root\\storage)
                older_names :@KernelLmx (cast: (@KernelLmx) (roots\\names)@)
                older_strings :@KernelLmx (cast: (@KernelLmx) (roots\\spellings_index)@)
                older_native :@KernelLmx (cast: (@KernelLmx) (roots\\native)@)
                older_marks :@KernelLmx (cast: (@KernelLmx) (roots\\marked)@)
                (roots\\marked)@ := 0
                ModifierMarks\\arena_donor_to_int\\joined(arena older_marks)
                kernel_rows :size_t ((cast: (@size_t) c.lm_native_row_count))@
                (roots\\native)@ := (cast: (@) RowTable\\arena_kind_parent_next_width_room_to_ref_lmx\\made(arena Types\\arena_to_ref_lmx\\pointer_array(arena) arena\\root 0 2U kernel_rows))
                Tables\\arena_donor_to_int\\joined(arena older_native)
                (roots\\names)@ := 0
                (roots\\spellings_index)@ := 0
                Names\\arena_donor_to_int\\joined(arena older_names older_strings)
                size_t: taken := 0U, piece := 0U
                taken := Splice\\text_count_start_heads_to_size_t\\piece((cast: (@char) text) split 0U 3U)
                loaded :@KernelLmx L1Graph\\arena_bytes_count_refusal\\read(arena text taken refusal)
                first_cells :size_t 0U
                if: loaded != 0
                    first_cells := length(loaded)
                if: loaded != 0 && taken < split
                    arena\\owing_held := 1
                while: loaded != 0 && taken < split
                    piece := Splice\\text_count_start_heads_to_size_t\\piece((cast: (@char) text) split taken 3U)
                    more_settled :size_t 0U
                    if: Builder\\arena_root_bytes_count_refusal\\continued(arena loaded text + taken piece - taken refusal @more_settled) != 0
                        loaded := 0
                    taken := piece
                if: arena\\owing_held != 0
                    arena\\owing_held := 0
                    if: loaded != 0 && arena\\waiting_lost = 0
                        late :size_t 0U
                        arena\\owing_from := first_cells
                        if: Builder\\arena_root_from\\owing(arena loaded length(loaded) @late) != 0
                            loaded := 0
                        arena\\owing_from := 0U
                if: loaded != 0 && bound != 0
                    NativeRows\\arena_root_from_to_to_int\\bound(arena loaded 0U length(loaded) arena\\system_end)
                sealed_names :@KernelLmx (cast: (@KernelLmx) (roots\\names)@)
                sealed_spellings :@KernelLmx (cast: (@KernelLmx) (roots\\spellings_index)@)
                sealed_native :@KernelLmx (cast: (@KernelLmx) (roots\\native)@)
                if: reserved = 0
                    Arena\\arena\\trim(arena)
                Retention\\arena_to_int\\close(arena)
                arena\\marks_behind := (roots\\marked)@
                (roots\\marked)@ := 0
                if: sealed_native != 0
                    arena\\natives_sealed := (cast: (@) sealed_native)
                    (roots\\native)@ := (cast: (@) RowTable\\arena_kind_parent_next_width_room_to_ref_lmx\\made(arena Types\\arena_to_ref_lmx\\pointer_array(arena) arena\\root sealed_native 2U 16U))
                    if: (roots\\native)@ = 0
                        loaded := 0
                if: Names\\arena_next_to_int\\fronted(arena sealed_names sealed_spellings) != 0
                    loaded := 0
                if: loaded != 0
                    root := Graph\\arena_parent_count\\create(arena 0 length(loaded))
                if: root != 0
                    Memory\\destination_source_count\\copy(root\\storage loaded\\storage length(loaded) * sizeof(@))
                    cells :@@ (cast: (@@) root\\storage)
                    at :size_t 0U
                    while: at < length(root)
                        held :@KernelLmx Records\\value\\type_of((cast: (@byte) cells[at]))
                        if: held = Types\\arena_to_ref_lmx\\structure(arena) || held = Types\\arena_to_ref_lmx\\characters(arena)
                            child :@KernelLmx (cast: (@KernelLmx) cells[at])
                            if: child\\parent = loaded
                                child\\parent := root
                        at := at + 1U
                return: root
        ---
"""

stub, nl = load("stub.lm2")
rows = stub.split("\n")
a = next(i for i, r in enumerate(rows) if r.strip().startswith("reserved :int Arena\\arena_bytes_to_int\\reserve("))
b = next(i for i in range(a, len(rows)) if rows[i].strip() == "settled :size_t 0U" and rows[i - 1].strip() == "at := at + 1U")
body = "\n".join(rows[a:b])
code = [r.strip() for r in rows[a:b] if r.strip() and not r.strip().startswith("#")]
unknown = [x for x in difflib.unified_diff(KNOWN, code, lineterm="", n=0) if not x.startswith(("---", "+++", "@@"))]
assert not unknown, ("the block that the method takes the place of is not the known one; mend the method first", unknown[:12])
# the lines the method takes must be the start's as it stands: the native table's two makings are copied from it, so they are compared
for row in body.split("\n"):
    s = row.strip()
    if s.startswith("(roots\\native)@ := (cast: (@) RowTable"):
        assert s in METHOD.replace("\\\\", "\\"), ("the start's native table changed", s)
pad = rows[a][: len(rows[a]) - len(rows[a].lstrip())]
k = a - 1
while rows[k].strip().startswith("#"):
    k -= 1
assert rows[k].strip() == "if: sealing != 0", rows[k]
rows[a:b] = [pad + "root := Splice\\arena_text_split_bound_refusal_to_ref_lmx\\sealed(arena text split 1 @refusal)",
             pad + "if: root != 0"]
# the lines after it stood under `if: root != 0` before; the loop over the root's cells is in the method now
stub = "\n".join(rows)
store("stub.lm2", stub, nl)

splice, nl = load("splice.lm2")
anchor = "        text_count_to_size_t:\n            text :@char\n            count :size_t\n            return: size_t\n"
splice = one(splice, anchor, METHOD.replace("\\\\", "\\") + anchor, "splice")
store("splice.lm2", splice, nl)

tool, nl = load("tool.lm2")
tool = one(tool, """                        root := L1Graph\\arena_bytes_count_refusal\\read(arena whole\\bytes + started whole\\used - started @refusal)
""", """                        if: Retention\\arena_to_int\\open(arena) = 0
                            root := Splice\\arena_text_split_bound_refusal_to_ref_lmx\\sealed(arena whole\\bytes + started whole\\used - started 0 @refusal)
                        if: root = 0 && refusal != 0
                            Document\\document\\close(refusal)
                            refusal := 0
                            root := L1Graph\\arena_bytes_count_refusal\\read(arena whole\\bytes + started whole\\used - started @refusal)
""", "tool")
store("tool.lm2", tool, nl)
print("applied sealed: the start and the tool read the kernel's items into the sealed chain by one method")
