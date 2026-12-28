# apply_table.py KERNELFOLDER (over 231 as frozen, tree 9f23cd46): the module of the dense tables (kernel/row_table.lm2, beside this file) and the journal of a checkpoint
# in the arena; nothing uses them yet (apply_names.py and the tables of mac-opus and coder do)
import io, os, shutil, sys

kernel = sys.argv[1]
if not os.path.exists(os.path.join(kernel, "layout.lm2")):
    sys.exit("apply_table.py: no kernel folder (no layout.lm2): " + kernel)
here = os.path.dirname(os.path.abspath(sys.argv[0]))
src = os.path.join(here, "kernel", "row_table.lm2")
if not os.path.exists(src):
    src = os.path.join(here, "row_table.lm2")

def mend(name, pairs):
    path = os.path.join(kernel, name)
    raw = io.open(path, encoding="utf-8", newline="").read()
    nl = "\r\n" if "\r\n" in raw else "\n"
    text = raw.replace("\r\n", "\n")
    for old, new in pairs:
        assert text.count(old) == 1, (name, text.count(old), old)
        text = text.replace(old, new)
    io.open(path, "w", encoding="utf-8", newline="").write(text.replace("\n", nl))

shutil.copyfile(src, os.path.join(kernel, "row_table.lm2"))
mend("layout.lm2", [("""            waiting_cells :@
""", """            waiting_cells :@
            # the journal of the open checkpoint (KernelTableJournal, kernel/row_table.lm2): what stood in a row of a table before the trial wrote it; 0 when no point is open
            journal :@
"""), ("""        KernelNameIndex:
""", """        KernelTableJournal:
            # four words a written cell: the table, the storage of its Array then, the cell, the word that stood
            entries :@@
            count :size_t, room :size_t, depth :size_t
        KernelNameIndex:
""")])
mend("arena.lm2", [("""                arena\\kernel_spellings := 0
""", """                arena\\kernel_spellings := 0
                arena\\journal := 0
""")])
# the module is listed among the components of src/ (tools/layout_src.sh), where the tree holds the script
script = os.path.join(kernel, "..", "..", "..", "tools", "layout_src.sh")
if os.path.exists(script):
    text = io.open(script, encoding="utf-8", newline="").read()
    listed = 'records) echo "records runtime_records arrays" ;;'
    assert text.count(listed) == 1, ("layout_src.sh", text.count(listed))
    io.open(script, "w", encoding="utf-8", newline="").write(text.replace(listed, 'records) echo "records runtime_records arrays row_table" ;;'))
print("ok the module of the tables and the journal of a checkpoint")
