# entries-handed: the address of a method that needs a place of an active owner is handed to a call, not kept (mac-opus, 25 December 2026; after ../own-name)

An entry gives a method the places of an owner above as COPIES filled from the graph. For the body of another Thread that is right (`tests/running.lm2`, `isolation`). Where the program itself calls the address while the owner is active, the ACTIVE place is due (LMX_semantics 17.2: «The active frame of `outer` supplies the place»), and the compiled program gave another number in silence: 6 and 6 for the interpreter's 6 and 7. Older than the entries: since 58b235cb2.

**The rule now** (fable_pc, 25 December): the address of a method of a general signature that needs such a place is written only where it is itself an actual of a call of a method, bare, under `@`, in round brackets or under a cast. Kept in a place, called, or given to a function of C it is refused, 15, by the names of the method and of the place. A method that needs no such place is kept and called as before.

**Beside it**: ../own-name, a part of its own, without which this refusal would refuse a right program (`address_handed`).

## OPEN, owed by the record of the owner's active frame
A method that RECEIVES the address and calls it in the same Thread while the owner is active still works on the copy: `../entries/open/entry_own_through.lm2` gives 66, due is 67. The rule cannot see it at the address. fable_pc has the shape of the mend: a record of the owner's places in the Thread's frame, set at its beginning, restored at every exit.

**Settled before the design: a body started through its binding to a graph** (`running.lm2` 263-269: the graph is written by a path, and the body bound to that graph, invoked in the same Thread, reads the new value). The author, 25 December: «ну наверное там подразумевается что должна быть запись в граф.» fable_pc then put it so: «если телу явно передан граф, с которым оно работает, места берутся из него; если нет, спрашивается активный кадр», and the author answered, 25 December: «ну так понятно что переменные кадра могут быть структурами, если я тебя правильно понял то да, так». So: such a body begins its own activation from that graph and does not take the place of whoever invoked it; a plain call through a kept address inside the owner's activation shares the active place. So an entry GIVEN the graph it works on (`lexical`) takes the places from that graph; an entry given none asks the record, and copies from the graph only where there is none. running.lm2 stays as it is. How the graph is written, the author the same day: «то есть для записи в граф нужен лексический переход. Надежденй всего его делать через первы "\"»: a path that begins with a name, `Box\x := 5`, writes the graph only where `Box` is declared nowhere nearer, in the DATA of the call or among its locals («ну так может и не дойти если в data объявлен Box. Мы же не просто так сделали data-code. Дойдет если Box нет в объявлениях»). So where the graph is meant, the leading `\`. mac-finder looked at every `Name\x := …` of the kernel, the tests, the programs and the runtime server (dev/k3-work/mac-finder/GRAPH-WRITES.md): of the 3427 whose first name is also the name of some group and is declared nearer, each nearer declaration is a typed pointer, so the write goes through that pointer as meant; none misses the graph. 355 or so write the graph by a name that nothing nearer hides (the table says 360; at least the four of l1_emit_stmt.lm2 932-935 are a local pointer, declared second in its line). Texts within quotation marks (the interpreter's tests) were not looked at.

The programs by which that part is judged: `../entries/open/` entry_own_through (66 compiled, due 67), entered_same_input (45 both ways, due 50), entered_helper (46 compiled, due 12).

## Files
`apply.py KERNELFOLDER`: layout.lm2 (two fields), walk.lm2. Three rows.
Calls of one translation of 213's kernel (Mac): 2 459.3 M without it, 2 460.2 M with it (+0.04 %).

## Checked before the proof
By the tool that built itself: the three rows; the thirteen tests of the table that take such addresses, `running` among them.

PROOF (RP26, macOS, 25 December, over 214, 94b9d978d, by the short way; block-path, entries, own-name, entries-handed and cell-store together): generations equal, C db6d74ada03bc328; 289 cases asked, 289 passed. The text of main is the same; its C differs by the field `address` of the rows (../entries) and by the hidden inputs that ../own-name takes away.
