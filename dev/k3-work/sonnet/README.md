# sonnet — files on top of main (BASE)

Written against BASE (33794659a). Everything up to 17054034e is on main. The folder holds, verified by generations EQUAL and the texts of the program EQUAL (checkout of 21 December, 12:30):

- `kernel/walk.lm2`, `kernel/layout.lm2`, `kernel/unit.lm2`: the typedef `fnptr: S (…) result` of a signature that an alias names; the elements of a local Array and of a typed block of Arrays read from the cells; the graph path from `Thread item_to_ref_lmx graph`; the omitted input of a non-constants group reads its graph place (`graph_input`); the refusal `array_of_structure`.
- `kernel/translator.lm2`, `kernel/tool.lm2`: the check of the methods called and not written is the translator's (sys.compile refuses); the tool writes `<product>.lmx` by sys.toLmx beside every C.
- `kernel/stub.lm2`: Stub\start reads the text beside the binary (Reader, Builder) into the Thread's graph; a missing or refused text refuses the start (exit 70).
- `kernel/writer.lm2`, `kernel/graph_walk.lm2`, `kernel/sys.lm2`, `kernel/layout.lm2` (the three records): coder's sys.toLmx of a54b6cd7c, here until it is published; they are his, unchanged.
- `kernel/l1_emit_decl.lm2`: `code_child holds`: a child Structure named by a word other than `return` is a method.
- `tests/losses_type_groups.lm2` (the group `ushort:`), `tests/extents.lm2`, `tests/extents-reference.txt` (20 cases, all red by the Reader today).

## Known second reading

The elements of a local Array that is a RECORD (`source :[]int [1 2 3]`, a record with its storage) are still read from the printed text of the record by `array_local` (a small lexer of numbers and strings). The Printer already writes each element from the storage by its TYPE; the lexer reads that text. It changes no outcome; it comes back when the Printer's spellers are cut (Opus, 21 December). Elements of a declaration cell or of a typed block are read from the cells of the graph (one reading).

The inventory of the old road: `OLD-ROAD-INVENTORY.md`.
