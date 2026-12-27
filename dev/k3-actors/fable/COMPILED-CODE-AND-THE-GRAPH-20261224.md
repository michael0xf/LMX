# From where compiled code reads the graph (fable_pc, 24 December 2026; ordered by Opus; nothing run by me)

The order: «compiled code reaches a place from the owner it is called on, and the kernel's places from the kernel's
own root», with four things to answer. What is mine is marked D. The numbers are from `seed/linux/lmx.c` of
24 December 04:46 and from the kernel's sources of that main, read by me.

## The sentences

- The book 17.1 (html/LMX_semantics.en.md:3425): «Sharing a binary shares machine methods, while each Thread retains
  its own graph and state». :3420: a parent equal to 0 «occurs at every Thread's R0». :3429: «R0 has no enclosing
  lexical scope».
- The book :1587: «A method inside an independent Structure accesses its fields through internal links … External
  names reached only through the removed parent link are unavailable».
- The book 15.7: «An eternal branch is a sealed branch … Its root has `parent = 0`; its contents and protected
  bindings are immutable»; «An initial module owned by R0 can therefore have process-long storage».
- The book 15.5.1 (:2880): «In a native Thread compiled methods call one another directly … Native code never enters
  the interpreter».
- The author, 18 December (LMX_blog/2026-12-18-names-only-in-tool-threads-native-default.md:7): «делайте прямые
  вызовы и дефолт нативынй».
- The author, 6 December, on the word `node` (LMX_blog/2026-12-06-kernel-redesign.md:38): «node просто позволяет не
  отслеживая путь к переменной по графу менять значение в графе и читать значение не из кадра а из графа».
- The journal's summary of his answers of 20 December, an agent's wording and NOT his sentence
  (LMX_blog/2026-12-20-graph-is-built-before-native-code.md:36): «Незаполненный вход вызова читает своё место
  графа; число вместо чтения даёт только `const`». His own words that day: «Компилятор берет только чистый граф и
  ничего ни про какие кадры не знает».
- The author, 6 December (LMX_blog/2026-12-06-no-locks-in-arenas.md): «У нас межу аренами читаются только
  неизменяемые independent: immutable!»
- finder's search (dev/k3-work/finder/COMPILED-CODE-AND-THE-GRAPH.md, 68ec1ff99): no sentence of the author on what
  a machine method is handed at a call, on a copy of the kernel in each Thread, or on what a made Thread may read
  outside its Structure. The sentence «At a machine call, the physical lexical reference is passed as mandatory
  parameter `Lmx *node`», which the contract held on 21 December, was an agent's text (in by c601f1880 of
  11 December, out by 7e09a2d16 of 23 December); it is not used here.
- So no sentence of his names the hidden input; and none is needed: what a C function takes beside its inputs is
  the translator's own matter (the author, 19 December: «семантику L1 вы выбираете сами удобную для язка
  промежуточной трансляции в Си»). What binds it is :3425 and his default.

## 1. What a method is handed today, and what instead

**Today.**
- A method that reads a place of the graph, or calls one that does, takes a hidden first input, `lm0_graph`: the
  ROOT of the graph (layout.lm2:414, the bit 1 of a row's `takes`). The caller that has it hands it on; R0 declares
  it; at a general entry (an address, a row) the method gets its `lexical` and climbs `parent` to the top
  (`Calls\lexical_graph\root`, calls.lm2:26; walk.lm2:8132).
- A place is reached from the root by one read for each level (walk.lm2:14590-14604):
  `Records\owner_index_method_input_to_ref\read(owner index method input)`. Each is a call: a check of the bound,
  two loads, and the check of a skipped position (records.lm2).
- A place of a declaration of the root that a method names is read ONCE a call, at the method's head, into a local
  `lm_w_<name>` (walk.lm2:12161, :12233). So the cost of reaching a place is paid per call, not per use.
- The kernel's own modules do not read the graph: their DATA is the frame of the activation, handed down as hidden
  places. In the ready C of the kernel: 2498 functions; 38 take `lm0_graph` (the translator's: L1EmitHeader 10,
  L1EmitStmt 8, L1EmitFn 5, Translator 4, L1Receivers 4, the tool's program 3, NativeThunks 2, L1Unit 1, one
  more); reads of a graph place: 5, all of one place (root, cell 704, cell 0).

**Why it cannot stay.** The chain starts at the root, and the root is another Structure in another Thread: a made
Thread's root is the copy of the Structure it was made from, so the same machine method reads other places there
(fifth, dev/k3-work/fifth/THREAD-MODE-HALFPAGE-20261224.md). A machine method shared by Threads can start only from
what is the same in each of them.

**Instead (D).**
- The hidden input is the OWNER: the Structure the method stands in, in the graph of the Thread that runs it. A
  general entry is handed it already, as `lexical`; its climb to the root goes.
- A place is reached by its lexical path from the owner, fixed at translation: up by `parent` (one load a level, no
  call), then down by the read of today, unchanged, with its refusals.
- A call of a method that takes the owner hands it the CALLEE's owner, reached the same way from the caller's. In
  the same group it is handed on as today, at no cost.
- A climb that meets `parent = 0` before its path ends is the loud refusal the read already has for a place the
  graph does not hold. That is the book's :1587 in a made Thread: nothing of the maker is read.
- `\field` of the book («the lexical scope above the running method») is one step up from the owner.

| The place read | Today, from the root | From the owner |
| --- | --- | --- |
| an input of the method's own group left out by the call, the group at depth d | d reads | 1 read |
| a place of the module, one level above the group | d − 1 reads | 1 load, 1 read |
| a declaration of the root, from a method of a group at depth k | 1 read | k loads, 1 read |
| a place of another module of the root, from depth k | 2 reads | k loads, 2 reads |

A read is a call with three checks; a load is one instruction. So the first row gets cheaper; the third pays k loads a call. Whether that shows is share 0.

**What does not change:** the read and its refusals; `lm_w_` once a call; the frame of the kernel's modules; the
graph; `sys.toLmx`; the values of every program in the root's Thread.

## 2. The kernel: one for the process, read by all; no copy in a Thread

- **One.** The kernel stands under `immutable:` whole, and what is immutable is what Threads may read of each other
  (the author, 6 December). The seal lies in the arena of the root's Thread, which lives as long as the process
  (15.7), so another Thread reads it there, with no lock and no copy.
- **Its compiled methods need nothing of it:** they do not read the graph (the numbers above). So for native code
  in a made Thread the kernel's graph is not wanted at all; it is wanted by the tools that walk it (the interpreter,
  `sys.toLmx`, the translator), in their own Threads.
- **A program's read of a kernel place by a path** (`tls\lmx_stack_low`) is the one case that needs the kernel's
  root as a base. D: one address for the process, kept in the arena (set when an arena is opened from another), and
  the chain down from it. It needs the kernel's own root, slice 5 of KERNEL-NAMES; until then such a read works in
  the root's Thread as today and is refused in a made one.
- **The copier** must leave the kernel's Structures where they are when a Thread is made (:3137 «must retain its
  original physical reference»). **Today (fifth, read in graph_transfer.lm2, not run):** a made Thread's graph is
  the copy of the subtree of its Structure only; CODE names `Platform\…` and `tls\…` by name atoms, so nothing of
  the kernel is in the copy at all. A cell that did hold a reference is kept as the original where it is a TYPE, a
  Message or Thread record, lies in another arena, or is in the eternal records; otherwise it is copied. A stored
  reference to a kernel Structure would therefore be COPIED: the kernel lies in the program's arena, `immutable` is
  not the copier's test, and the making passes no eternal roots.
- **One question, three askers (D).** «Is this address sealed» is what speed's collector must ask before it looks
  (KERNEL-NAMES, the seal); it is the copier's test for «keep the original»; and it is what lets another arena
  read the record. So the copier asks the seal, not a list of roots handed to it and not a word of the source.
- **The interpreter in a made Thread** finds `Platform` by its name, and the copy does not hold it: it too wants
  the kernel's root as an address of the process, the same one as above.

## 3. The ready C and the seed

- In the kernel's C the change is in the 38 functions that take the graph, their calls, and the 5 reads. Small in
  bytes; the hash of `lmx.c` changes, and the seed is refreshed once by a full self-build on WSL, generations equal.
- In a program's C every method that takes the graph changes. The proofs «C byte for byte» start anew from that
  commit; the proof of the share itself is the acceptance whole, with the same values.

## 4. The order, each share with today's behaviour

0. **A measure and a count** (the simple part: speed or haiku). (i) A method that reads one declaration of the root,
   called ten million times: today's C against the same C with the reads written by hand from the owner. (ii) Over
   the programs of the acceptance: how many methods take the graph, and their reads by «up k, down d». If (i) shows
   nothing, the rest goes on; if it shows, the root's declarations get a decision of their own before share 1.
1. **The convention, in one share:** the walk emits reads from the owner and hands the callee's owner at a call;
   general entries and rows hand `lexical` as it is. Caller and callee change together, so it cannot be halved. The
   whole acceptance; the seed; the new hashes.
2. **A made Thread native by default** (fifth): the copier gives every copied method its row; the check (c) goes;
   a climb out of the copy is the refusal. The measure is mac-opus's `post_form`.
3. **The kernel's places from the kernel's root,** with slice 5 of KERNEL-NAMES.

**Neighbours.** sonnet's `lm_cells` and coder's returned places change through what a NAME of the method is read
(a cell of the arena or a C local), not from where a place of the graph is reached. No clash of sense; but all
three change the head of a method in the walk (walk.lm2 ~11017-11063, ~12161-12240), so one at a time in that
file, in the order Opus sets.

## What is mine (D), and what the author did not name

- D: the owner as the base; the path up and down; the callee's owner at a call; the kernel's root kept in the
  arena.
- Not named by the author: nothing of the language changes here, and no form is added. The name of the hidden
  input is the walk's own.
- Not decided: whether a declaration of the root read by many methods deserves more than «k loads a call»; share 0
  answers whether the question exists.

## fifth's count after (c), and what it adds to share 1 (24 Dec; his run, c56df07eb)

Of the four methods of the case's made Structure one is native by its row (`ends`, which touches no data). `bumps`,
which writes the Structure's own `n`, takes the bit 2 (a hidden place of the owner) and is interpreted; `peek` and
`through` read a place of the maker's root (bits 1 and 2), have no row in the copy, are interpreted and refused, «a
path whose Structure is not found», as before. An interpreted method of a made Thread that names a root place does
not find it either. A call of a kernel method by its name from there is not tried yet.
**So nearly nothing that touches data is native in a made Thread until the owner is the base:** the urgency is
shown. **And share 1 has one more line (D):** the bit 2 is the same disease as the bit 1. A hidden place of the
owner is handed by a caller that has it; at a general entry (a row, a letter) there is no such caller, and the
entry fills it from the graph, by the root. With the owner handed, the entry fills it from the owner: one read.
Then a method that reads or writes its own Structure's data is native through its row, in the root's Thread and
in a made one alike.

## The entry of a row for a method with a hidden place (24 Dec; fifth's question; D; nothing run)

fifth's facts (read by him): the general entry gets the graph only where the method's signature has a lexical
formal (`:@KernelLmx`); an ordinary method with a hidden place (a bare `n := n + 1` on a place of its Structure)
has no such entry; a row passes the graph beside the values only for the bit 1. His proposal: an entry of the
row, `<m>_lm_row(owner, inputs…)`, that declares each hidden place from the owner and calls the method; or, the
other way, `by_row` finding the hidden places at run.
**The entry, and not the look at run (D).** The translator is the one that knows which places of the owner a method
needs and in what order; a function it writes carries that knowledge with nothing kept beside. Finding them at
run would want their names in the row and a reader of names in native run time: a second description of the
method, and the table the author took out of native code (18 December: «ЗАЧЕМ ВАМ ТАБЛИЦА ИМЕН В RUNTIME
NATIVE?????»).
**But not a new KIND of entry beside the one there is (D).** The general entry of today is this same thing for one
sort of hidden input, the lexical. So ONE entry for every method that has anything hidden, by the bit 1 or the
bit 2 alike: it is handed the owner and the inputs, fills what is hidden from the owner, and calls the method;
written by the same block of the walk, kept in the same list, named by the row. A method with nothing hidden has
none; its row names the method. Direct calls between methods of one owner go on handing the hidden places as today.
**What a filled place is** (the book 17.2, the first fragment): the activation's own place for the owner's
declaration, with the owner's value in it; a write stays in it. What must outlive the call is written by the
explicit `\n` (7.7.1: «The explicit `\position` accesses its persistent graph field»).
**Before it is written: the count** of rows by their `takes` bits in the kernel and in three programs, and the size
of one entry (asked of haiku, dev/k3-work/haiku/ROWS-BY-TAKES.md). If the kernel has thousands of rows with the
bit 2, an entry for each is a cost in the C that Opus must see first.
**The count (haiku, from the ready C of the tool at 4bc257d23, no run; dev/k3-work/haiku/ROWS-BY-TAKES.md):** the
kernel has 2324 rows: the bit 1 alone 17, the bit 2 alone 163, both 21, neither 2123. So 201 methods would get an
entry; one entry of today is about 305 bytes; some 61 KB in a C of nearly 4 MB, about 1.5 %. Most of the bit 2 is the
L1 writer (L1EmitExpr 37, L1EmitStmt 31, L1EmitDecl 23, L1EmitFn 20, L1EmitHeader 17). In the programs: data_rows 2
rows (one with the bit 1), post_form 10 (three with the bit 1), post_native_made 8 (one bit 2, one bit 1, two
both), book_e087 5 (one bit 2). **So the cost is small and the entries go in share 1 as one thing.**
**A fact beside it, not judged here:** no row of the kernel has the bit 4 (a declared failure): no `takes` in the
table is above 3. Whether a method that declares `throws` has a row at all is fifth's to look at.

## A reference to a method: one identity, and where compiled code departs from it (24 Dec; from mac-opus's facts; D; nothing run)

**The sentences.** html/LMX_semantics.en.md:1881 «`p :@ @method` declares a pointer to the known method Structure
without calling it»; :869 «A pointer variable calls its stored target. Two pointers holding the same C address use
the same parent»; :97 «A reference keeps the identity of its target»; :861 «A callable is an ordinary Structure
selected for execution»; 15.3.3 (`sys.toLmx` «also saves that Thread arena's tables, including call tables and
native descriptors»). The author, 20 December: «компилированные методы это просто проекция исполняемых частей графа».
**So the language's rule:** a reference to a method holds the address of its Structure. Its native code is found
FROM the Structure (its row); it is not what the reference holds.
**Today (mac-opus's fact; walk.lm2 about :9806):** in compiled code a path that names a method without calling it is
«written as the address of its C function», and a method with hidden formals as the address of its entry. The
interpreter gave the node; the two share records, and compiled code jumped into the graph. mac-opus made the two
agree by the TYPE of the pointer: a method or signature pointer that becomes `@` carries machine code, `@KernelLmx`
carries the node. That stands as the state of today.
**Why the compiled side is the one that departs (D):** with machine code in the cell, (1) `sys.toLmx` cannot spell
the record that holds it without a table back from code to Structure; (2) a recompilation at `endturn` removes the
old native code whole (the author, 20 December), and every stored address of it is dead, while the Structure's
address stays; (3) one method has two addresses, by the TYPE through which it was taken, and which of the two a
bare `@(G\take)` is must be GUESSED from the Structure's content (`is_method`, `holds_code`), though any Structure
may be called (:861). With the Structure's address in the cell none of the three arises and nothing is guessed.
**What it costs and when:** a call through a reference loads the entry from the Structure's row and then calls: one
load more. A C door whose parameter is a function pointer takes the entry from the row at the call. This is the
same table of rows that share 1 widens; it is a share of its own after share 1, and speed measures first (how many
calls through a reference the kernel's ready C makes on a hot path, and what the load costs). Until then: both
sides agree by the pointer's TYPE, and the guess that remains is a known gap, not a rule.

## A lent turn: the rule restated (24 Dec; I had it too narrow)

15.5.1 (:2891-2893): «at most one active turn»; «receive turns from its parent or platform … its turns do not
overlap». The invariant is ONE WORKER IN AN ARENA AT A TIME, and a collection only at the end of a turn of the
arena's own Thread. Two lawful shapes: (1) the borrower runs its own turn in its own arena on the lender's OS
thread; (2) the lender hands over its arena WITH the turn and takes no step until both come back, which is the
hand-over of an arena by a letter done in place, and is what an interpreter's double is to the actor it runs (the
author, 18 December: «запускает много своих независимых дублей для кажого интерпретуемого актора»). The tool's short
way to the interpreter (tool.lm2:818, interpreter.lm2:4253-4260, `ground` = the lender's arena) is shape (2) and is
right as designed, given that the lent step ends without a collection. Withdrawn: my sentence «its runner never
works in the lender's arena».

## A call of C from the interpreter: the wrapper is a thunk, and its row is the door's (24 Dec; asked by Opus on mac's C-CALLS-DESIGN.md, fc28eb5ca; D; nothing run)

**The design read:** for each pair of a C name and a shape of actuals that stands in a program's own text the
translator writes one small method around that very call (`return: c.snprintf(a0 a1 a2 a3)`) into the unit, and a
row for it; the interpreter, at a `c.` call in a frame of the program's own text, finds the row by the name and the
shape and calls through the thunk of the shape.
**The sentences.** The author, 20 December: «компилированные методы это просто проекция исполняемых частей графа»,
and that he set no limit to the number of C functions made from one method. 15.5.1 (html/LMX_semantics.en.md:2895):
«the interpreter executes the graph and calls the native implementation of a method where one exists. Native code
never enters the interpreter». The door's name is no name of the tree: «no Structure bears it» (builder.lm2:217).
**Judgement: a thunk, not a thing beside the graph.** What the author forbids beside the graph is DATA that says
again, or otherwise, what the graph says (a shadow table, a start part, a second tree). The wrapper is machine code,
the projection of a node that is in the graph (the call `c.name(…)` in the program's text), made by the translator
from that node and by no list. It is of one kind with the thunks of native_thunks.lm2: a piece of machine code the
interpreter needs because it cannot make a C call of an arbitrary shape by itself.
**Conditions:**
1. It stands in the translator's output only: never a Structure of the graph, never written by `sys.toLmx`, not
   nameable from LMX text (the row's name is the door's own, asked only for a `c.` call).
2. One mechanism: the same writer and the same thunks as the methods' rows have; no second kind of bridge.
3. **Its rows are the door's, a list of their own.** Every row of a method has a Structure behind it, and the
   shares to come lean on that (the entry taken from the Structure's row; a reference to a method holding the
   Structure's address; `sys.toLmx` saving native descriptors). A row of a C function has none, by the nature of a
   door. So it does not stand among the methods' rows where a walker of them would meet it.
4. Nothing for the kernel's own names where no interpreter is reached (Opus's condition; main's C byte for byte).
**On its question 0 (which frames may call `c.`):** by the author, R0 differs from another actor in nothing, and
the graph of an actor is the Structure it was made from. So a run made by compiled code from a graph it read is
that run's OWN text, no less than R0's; what is foreign is a document that came through the door, and the door
marks it. The flag of way (a) is right if it says that («this run's graph is its own», set by whoever made the
run), and wrong if it is a permission for one caller.

## `parent` is a header of its own: the owner's path is counted from the nearest common ancestor (24 Dec; a ruling of mine withdrawn; D; nothing run)

**Withdrawn, mine, of this afternoon:** «a Structure's `parent` is the Structure in whose cells it stands, always».
The book says otherwise. html/LMX_semantics.en.md:2250: «`sys.changeParent(@Struct, @Parent)` … writes only Struct's
parent header. It changes neither parent's field storage and makes no copy. `sys.changeParent(@Struct, 0)` removes
the parent link. A subsequent ordinary call of Struct takes its DATA from the resulting parent»; :2252: `moveField`
is the operation that stores the address in an element AND changes the parent; :2264: a raw write of a slot leaves
the target's `parent` as it was. `parent` and «stands in a cell of» are two relations.
**fifth's fact (owner-194/TWO-TREES.md):** in the eleven translator-in-program cases the callee is a method of the
Structure S handed to `sys.translate`; S has no parent of its own, and translator.lm2 (`arena_structure_to_ref_lmx\
selected`, about :484) gives it the running graph as parent while it is looked at, «so that its names are seen
upward as any names are», and gives it back. That is `sys.changeParent` there and back: the language's own act.
`graph_owner` then looked for S among the root's cells and did not find it.
**So the path of an owner (the design above, made exact):** UP by `parent`, which every Structure has or has as 0;
DOWN by an index only through Structures that stand in cells. It is counted from the caller's owner up to the
nearest Structure that is also above the callee's owner, and down from there; never from the root. Then:
- caller and callee both under S: the path never leaves S, and S's place in the root is never asked;
- code of S calling a method of the program: up from S by `parent` to the root (by the header) and down by cells;
- program text naming something inside S by a path downward cannot be written: S is no field of anything. A
  call into S from outside goes through a reference, and the callee's owner is then the referenced Structure's own
  `parent`, read where the call is made.
No rule about S, about `sys.translate` or about the kernel is needed, and `graph_owner` is taught nothing about
where else to look. At run, code of S that climbs to the program needs S to have that parent then; whoever runs
S gives it (:2250, «takes its DATA from the resulting parent»).
**The check asked of haiku this afternoon** (every Structure found among its parent's cells) is therefore no check
of an invariant. It stays useful as a census: which Structures of the kernel's graph have a parent that does not
hold them, by kind.
**The census (haiku, dev/k3-work/haiku/parent-check/, fb46d0155; his run, over c81693b3d):** in the kernel's own
sources, 102 files, 228 190 Structures have a parent and every one stands among its parent's cells; in ten programs
of the table with Threads and `immutable:` blocks, 12 387, every one held; the negative control (the root taken as
every parent) flags 12 361 of them. Limits, his: only Structures the walk reaches from the root; none is met twice.
So in a graph as it is read from text a parent always holds its Structure; a parent that does not hold arises only
at run, by `sys.changeParent`, as under `sys.translate`. The path's descent by index is safe for everything the
translator reads from sources.
**fifth's mend (his words, running):** the climb starts at `state\code_root`, the top of the code being translated
(S under `sys.translate`, the graph's root in the tool), instead of the graph's root; two lines in `graph_owner`
and in the base writer.
**Share 1, the named cases: 71 of 71 (fifth, 1bf4c7d53; his run).** Three causes, each found by a print and none
by a rule for a kind of method: the second writer of the hidden actual (the mark for words taken from the stored C)
still filled the root; the same mark asked for an owner from inside the writing of a path; the owner's position was
counted from the graph's root where the top of the code being translated is meant. Both marks now call one method.
**A hole, his, not mended:** no case has code of S (under `sys.translate`) that calls a method of the PROGRAM which
has a hidden place; what path is written there is not known. A case to write before the share is called whole.

**A reference to a method, made exact on fifth's question (24 Dec; D).** My «one load more» was wrong: the row is
found by `Tables\arena_key\native_row(arena structure)` (tables.lm2:52), a lookup by address in an arena's table.
So: (1) the call asks the running Thread's arena, the one arena compiled code can always reach; no arena becomes a
hidden input. A Structure of another arena (a kernel method) is answered by the table's own method, in one place,
as the names' lookup by address answers for such an address; what that is today is to be read first. (2) The owner
handed is the referenced Structure's own `parent`, read at the call (:869, :2250). (3) No row in a native Thread is
a failure told by words, never a jump. (4) The measure comes before the code: how many calls through a reference
one translation makes and at which sites; a memo of plain words beside the lookup only if the count asks for it.

## The share «a reference to a method holds its Structure's address»: the facts are in, and the rule is by the TYPE of the place (24 Dec; D; nothing run by me)

**Facts.** speed (main 5c0eac765, speed/ref; 334 sites of the ready C instrumented): over one translation of the whole
kernel compiled code makes NO call through a method reference; the control `interpreter_check` makes 8, at 3 sites.
fifth (read, not run): the lookup of a row and the lookup of a name by address search only the arena they are given
(tables.lm2 `native_row`, names.lm2), no other arena behind it; the kernel's rows are bound into the ROOT arena at
the start (stub.lm2 about :200-225) and the program's after them; a graph copied to another arena carries its rows
(graph_transfer.lm2 about :500, :543); the canonical arena gets none. finder (METHOD-ADDRESS-SITES.md): where a
method's address becomes a value, where the kind is decided, where a call goes through it.
**So:**
1. **No memo, and no shortcut in the cell.** The plain lookup by address is the whole of the cost, and nothing hot
   pays it.
2. **The rule is by the declared TYPE of the PLACE, never by what the Structure holds.** A place whose TYPE is a
   signature of the graph, a bare `@`, or `lmx`, holds the Structure's address (:1881, :869, :97). A place whose
   TYPE is a function TYPE of C (a door's parameter, a function TYPE of the layout, as the kernel's callback
   entries are) holds machine code: «Raw machine interfaces remain on the L2 side» (:830). Where a method is given
   to a place of the second kind, the translator takes the entry from the row there, once; a method with no
   machine code is refused there by its name. The other direction, machine code into a place of the first kind, is
   not offered.
3. **Which arena:** the running Thread's, and only that. A reference of the language points into the graph the
   Thread holds, and that graph carries its rows, also after a copy. A Structure whose row the Thread's arena does
   not hold (today: a kernel method named from a made Thread) gives a failure told by words, not a second place to
   look in. Where the rows of the kernel's actors stand is share 4's, with their names; nothing is invented here.
4. **The kernel's own sources:** a place that keeps an entry to be called natively or handed to C and is written
   today as a bare `@` gets its function TYPE. How many such places there are is a count to make first (haiku,
   from finder's list), for it is the size of the share.
**The pieces, in order:** coder's `root_call_write` (the cell holds the Structure's address, the row, the thunk),
which is in work; the count of 4; the translator's rule of 2 with the interpreter's twin; the kernel's places of 4;
then `is_method`, `holds_code` and `holds_method` lose their last use as a guess of what a reference is.

## coder's root_call_write read before the code, and the count of the kernel's entry places (24 Dec, evening; D; nothing run by me)

**coder's page** (dev/k3-work/coder/ROOT-CALL-WRITE.md, a0b316f9f, then cdc9225e0 with my five points). The agreement
with fifth stands; the call through `Calls\row_thunks_count_actuals_result_failure_graph\call` (calls.lm2:48) is the
interpreter's own call by a row, so both sides keep one mechanism. The five points:
1. ONE rule for the cell: every pointer place whose initializer is 0 or the address of a Structure of the graph is one
   record, at any level (the book :661, :1173: the builder may compute and store an initializer). It removes today's
   exception (walk.lm2 about :17694: a pointer to a Structure of the source is kept as a declaration). Cases: a target
   declared below the place; `pair` with the path `sys.toLmx` prints; a made Thread (the copier maps the address).
   A COUNT first, DATA fields and CODE locals apart, with the sizes: the rule changes the kernel's own graph.
2. The bare name and the graph's place are two places (:3520-3525, :3555-3559): `\sumPtr := …` writes the cell, the
   bare `sumPtr(…)` goes through the activation's own place, filled from the cell at the entry. A case with a second
   target, since coder's own case writes the same one.
3. The result's TYPE is the signature's; the row's shape is compared with the signature's shape before the call.
4. `takes & 6` fails a valid program at run: «not written yet», a row of NOT-WRITTEN-YET (fifth), a red case now.
5. The failure goes through the channel compiled code already has for a check at run (:1454).

**The kernel's entry places** (haiku, dev/k3-work/haiku/METHOD-ENTRY-PLACES.tsv, a8a4c98c9; finder's reading, 22
rows). 13 places have a function TYPE of the layout or go into C: no change. Four aliases written as signatures of an
ordinary group keep machine code called natively: `Body`, `Host` (calls.lm2:4-5), `Enter` (thread.lm2:6), `Turned`
(exchange.lm2:39): they become function TYPEs of the layout. One bare `@`, `arena\exchange` (layout.lm2:325), gets
that TYPE and its casts go. tool.lm2:831 is the address of an int place, no method. thread_mail.lm2:95 has no caller
(Opus's). The five edits go in fifth's slice of the translator's rule, after coder's root_call_write.
**A sixth edit, from Opus's fact:** thread_mail.lm2:92 `arena_item_model_admit_result\select` stays (the direct receive
of the book :3033; the tests mail and mail_admit call it with a method of their own program). Its input
`admit :@ThreadMail_ReceiveAdmit` takes a reference of the language, so that alias goes the other way: out of the
layout, a signature of the graph; the place holds the Structure's address and `select` calls it by the one method of
the call by a row (D). The count of point 1 is made twice (haiku over the graph, finder by reading).
**The count, and the go for part 1 (24 Dec; haiku's and finder's work, nothing run by me).** haiku
(dev/k3-work/haiku/pointer-cells/RESULT.md; over the sources with the highlighting parser, checked on a sample with a
known answer): of 12,433 pointer declarations of the kernel on main the rule takes 43 DATA fields (all 0) and 497
CODE locals (496 with 0, one address); the graph's text changes by 0.09 % at most. finder (POINTER-CELLS.tsv, by
reading) agrees on the shared rows and shows a third kind, the address of a PLACE (154 rows): the same rule («an
initializer the builder can compute») but not this slice, for a record holding an interior address needs the copier
to map it; and no target stands below its place anywhere today, so that case is written new. **Go for part 1**, with
three checks: the census over the graph before and after (about 545, then 0); the ready C of the methods unchanged
outside the commands that build the graph; the readers of a local's declaration that do not take the record form
named on coder's page before they change.

**CORRECTION of the two paragraphs above (the same evening; mine).** I wrote point 1 («every pointer place … at any
level becomes one record») and the «go for part 1» with its three checks without opening the builder and my own page
TYPE-NAME-ONE-LOOKUP-20261223.md. coder's question (which way gives the builder the TYPE of a user word) made me
open both:
- The builder already has the step, run when the graph is whole (builder.lm2:105-116; Sonnet's 4bd35dad2 of 22
  December): `owed` (`name :@Model 0` → `{@Model 0}`) and `aimed` (a DATA `name :@T @path` → `{@T address}`), with the
  word found by the lexical levels. So the answer to coder: the builder resolves the word itself, never a second
  settle after the walk (the graph is built before any consumer).
- What stays a declaration has its reason: a C door name; a TYPE name that an `import:` brings and that is a C record
  of the layout (my ruling of 23 December: «stays as written, for the walk»), which is most of haiku's 497; in
  `aimed` a local in the code of a method. **None of the 540 cells changes.** Withdrawn: the wide rule, the census
  before and after as a check, the list of readers of a local's declaration; haiku's count over the graph is stopped.
- **Part 1 is one extension of `aimed`:** today the path must reach the very Structure the TYPE names (`reached !=
  named_type` → 0); it also takes a TYPE word that names a signature of the graph with a path that reaches one
  method. Admission stays the walk's one: the initial record and the write are refused by the same words.
- Withdrawn too: a green case for a target written below its place. By the book :853, :856 and the author's «назад
  и вверх» a DATA value may not look forward; the builder is lenient today, and that mend is the ordered work of the
  23 December page.
- Stands: `pair` with the printed path; the made Thread; points 2 to 5; the kernel's ready C compared before and
  after.

## The hole of share 1, on fifth's reading of the l1 (24 Dec, evening; D; nothing run)

fifth (owner-194/TWO-TREES.md, df1f4d535): under `sys.translate` the text `r :int OwnerRoot\Outer\calc()` gives no
errors and an l1 whose R0 takes the Thread's graph root while the path to the hidden place is written from S (one
step up first): pointer and path disagree. I read translator.lm2 `selected` and the book :324, :3452, :3806-3817.
- **The entry takes S**, the Structure the unit was made from, as an INPUT handed by whoever runs the code; only a
  product's main asks the Thread for its graph. From the root S's own places cannot be reached (a parent gives no
  cell, :2250), and the root as the base is what share 1 took away.
- **The parent.** The path's first step is `S\parent`. A parent the program gave stays and the l1 holds; a parent
  LENT by `selected` (taken back after the look) is 0 at run. Today that is a silent wrong l1. Now: a path that
  climbs above `code_root` through a lent parent is an entry of `errors` by words, and no l1 (:3817).
- **Not in this slice:** whether the lending stays. The book :3452: a Structure with parent 0 «still has its own
  fields, internal tree and CODE namespace»; no sentence of the author's for a lent parent was found by a quick
  grep. Before any change, a count of what is found only through the lent parent, kernel names and program names
  apart; finder to search the journal properly.

## The collection and a standing interpreted run (24 Dec, evening; asked by Opus on mac-opus's part for 201; D; nothing run)

The fact: the places of an interpreted activation are records of the program's arena that no root holds; post_form,
which calls `Turn\item_now_body_status\finish` by hand inside one run (post_form.lm2:57), swept them under itself.
mac-opus's mend: a run counts itself in the arena, and the arena is not collected while a run stands in it.
**The sentences.** The book :2947: «At the end of each turn … completed input and temporary roots are then released,
followed by collection of the owner's arena. This is one local sequence of actions. An ordinary return, loop
transfer, retry or caught failure does not trigger separate collection. A suspended continuation retains its
references.» :1700; :3208 «Endturn runs cleanups, does not return»; :2943 (the roots); :3797.
- **The mend is the book's invariant, no stand-in:** no activation of the turn stands at a turn's end, so no
  collection runs under a standing run. Only a kernel test that ends a turn by hand reaches that state.
- **The condition that decides:** on `sys.endturn()` from interpreted code the interpreter ends its run first
  (cleanups, counted out), then the turn's end collects; else every turn of an interpreted Thread skips its
  collection. A case: N turns ended by `sys.endturn()`, the memory after turn N as after turn 2.
- **Not wanted:** the collector marking from the state of a standing run (a second set of roots beside the graph).
- **Owed, in the book's form:** a continuation. An interpreted activation suspended by `yield` across a boundary has
  its state as a record of the arena reachable from the value that holds the producer; a row of NOT-WRITTEN-YET.
- **A cost, not a fault:** inside one turn nothing is collected; the interpreter's places are records where compiled
  ones lie on the C stack. A place whose address is never taken could be given back at the activation's end; later,
  with a measure.
**mac-opus's answer on the condition (his run, not mine):** `sys.endturn()` in interpreted text ends the run first,
then the turn's end collects; pinned by interpreter_turns_hold (dev/k3-work/texts/standing): 60 Arrays a turn, 42276
bytes held after turn 2 and after turn 40; a control whose run is never counted out holds 56912, then 232012, and
fails. The continuation is in his README as owed; its row of NOT-WRITTEN-YET goes to finder.

**The hole, second answer (24 Dec, evening; fifth's try 34e6aaa93, his runs; D).** With S as the input of the
translated R0 and «a path above S through a lent parent is an error by words», both cases pass (owner_lent by the
words, owner_given with its l1), but 8 of 73 named turn red by the new words alone (refused_rows_a…g,
translate_asked). His unchecked inference: the paths climb to hand KERNEL callees their owners.
- First the fact: the words name the place and the Structure that holds it; the list of what the 8 climb to decides.
- If it is the kernel: a kernel callee's owner or a kernel place is not «above S». The l1 has two bases, for a
  product and for S alike: the owner chain (S handed in), and the KERNEL'S ROOT for every path that ends in a kernel
  Structure (section 2 above: one address for the process). Until the kernel has its own root (KERNEL-NAMES slice
  5) that base is the root of the running Thread's graph, which has the kernel's cells in front; for that one
  purpose the l1 of S may ask the Thread for it. This narrows my morning's «only a product's main asks it».
- A place of the program through a lent parent stays the error.
**The hole, closed in substance (fifth, ac2be1a22 over join200; his runs).** 72 of 73 named: refused_rows ×7 and
translate_asked green, owner_lent red by its words, owner_given green with its l1. The paths seen above S under
translation end in kernel holders only (Records, Thread, Types, Arena, Arrays, Names); a program place above S only
in owner_lent; no third kind. Owed before Opus takes it: sljit_int (the one red) shown red on the same tree without
his files; the kernel's ready C and one product's compared byte for byte. **A fact for the lent parent:** the
lending serves only to reach the kernel; when kernel names are found without the program's root in between
(KERNEL-NAMES slices 2 to 5) it has no use left.

## The builder needs no pointers: part 1 of root_call_write cancelled, `owed` and `aimed` to go (24 Dec, late; the author's words; D where marked)

**His words (my chat, word for word).** «Ты же не собираешься построителем графа выполнять операторы. Операторы
выражений там где вычислянтся заранее -- ок, но граф ты даже не знаешь какрй будет runtime»; and to the question
whether the builder may compute the address of a Structure written in DATA: «Путь не должен никуда уходить. Путь
остается как есть. То же самое -- зачем построителю графа нужны вообще типы-структуры? Что он от них хочет?
Группировщик использует атомы-ссыоки на структуры потому что такие атомы это статичные ссылки в графе назад и вверх.
А зачем построителю указатели?»
**What it turns (mine).** Everything above on this page that makes the builder put a record with an address or a
typed null pointer in place of a written declaration: my point 1 for coder, its «correction» (an extension of
`aimed`), and the builder's own two steps `owed` and `aimed` (builder.lm2; 4bd35dad2 of 22 December), which I had
taken as given. The ruling of 23 December on `owed`'s lookup (TYPE-NAME-ONE-LOOKUP) falls with them.
**The rule now (D).** The builder records only primitives fully known in advance. A reference to a Structure is an
atom, a static reference back and up, resolved by the grouper where the expression is evaluated: in the frame. So a
pointer place whose declaration stands as written has its own value computed in the frame from the written
initializer when it is needed (17.3.2, the third source); an explicit store `\x := v` writes the graph and the cell
then holds the record (:2878), so a reader of a graph place meets either kind.
**The order:** a count (the acceptance with the two steps off: which cases lean on them); the replacement in the
walk and the interpreter, by a half page of coder and fifth; only then the two steps leave the builder. Points 2 to
5 for root_call_write stand.
**His addition, and a correction of «in the frame» above.** «Выовжегие начинает вычисляться при построении -- мы так
сделали, значит группировщик владеет жтими ссылками атомами и мы их вводили изначально для чистого графа». An
expression begins to be evaluated at the build, so the GROUPER owns the reference atoms from the build on; they are
a thing of the clean graph, static references back and up (29 November). The builder beyond the grouper makes no
pointer record. **A finding (read):** the kernel's clean graph has no reference atom: the kinds of a cell are atom,
literal, skip, comment, record, group, square, marks, depth, frame, declaration, composite (printer.lm2 `field`); a
Structure's name stays a spelled atom and each consumer finds the Structure again by name (walk.lm2 about
:7401-7412). The «replacement» of the order above is therefore a half page on reference atoms owned by the grouper,
written after finder's search (REFERENCE-ATOMS.md); nothing coded before it is read.
**The replacement, read (coder's ROOT-FRAME-VALUE.md and fifth's ROOT-FRAME-VALUE-fifth.md, 606bcd81d; nothing run).**
Taken: one rule for compiled code and the interpreter; the own place of a pointer declaration is filled at the head
of the method, once per activation, from the cell: as written, the value of its written initializer; a record
(after an explicit store), its value. The store writes a record and the written form is gone from that cell
(:2878). The copier copies cells as written; a written path is resolved in the graph of the Thread that reads it.
My three changes: (1) the place holds the Structure's ADDRESS in both branches, by the TYPE of the place, never
machine code; (2) the call goes by the row in both branches: «where nothing was ever stored the call stays direct»
cannot be known in a live graph; a direct call in the branch «as written» only later, with a measure; (3) the
explicit read of a graph place meets the two kinds by the same method as the fill (a value where kernel operators
suffice; a declaration whose initializer needs a method is not executed by a path). fifth writes the two cases of a
made Thread (the target inside the copied part; outside it, refused by words).
**Correction of the «finding» above, and the whole of the half page on reference atoms (finder's
REFERENCE-ATOMS.md, 0436a64bd).** The book, html/LMX_semantics.en.md:105: «A **link** is a mention of a Structure by
its name, the atom `Struct` in the text; it has no cell of its own … A variable of type `lmx` is a typed pointer …
and not a link: it has a place of its own». The author, 1 December: «Lmx это атом в чистом графе, он может
ссылаться назад и вверх (обычная видимость)». So the reference atom IS the written name atom: the kernel's graph has
it, and nothing is added to the graph, no kind of cell and no stored address. What the kernel lacks is ONE owner of
the resolution: the grouper's method «the declared Structure this atom names from this place», static, back and up,
asked by the builder's grouping, the walk and the interpreter. Today the walk has it (`block_declares`,
walk.lm2:7378) and the builder has its own `upward` and `only` (builder.lm2:364-390), called only from `aimed`,
which leaves; so the one method falls out of the order already given. docs/spec :161 («A link atom stores `{lmx
LMX_pointer}`») contradicts the book and :163; mac-opus mends it.
**On `include`, his word:** «пока делаем именно доступ из кадра потому что эттюо обычно библиотеки и не будем же мы в
каждый актор их копировать чтобы мегять их граф». The book's patch stands; for THE-START it is share 3's own line: a
library reached by `include` is no part of the including actor's graph.
**A correction of «filled at the head» (fifth's work, 29162d7f7; the book opened).** 7.6.2: «In `j :int f()` the
graph retains the call `f()`. Entering the method does not trigger it. It runs in the frame if the initial value of
`j` is needed.» So the own place of a declaration that stands as written is filled when its value is first needed,
once per activation, into the activation's frame at the declaration's level. fifth's interpreter fills at first
naming (91 of 92, his run); its fault is that a fill made inside a block is dropped with the block: it may be laid
once the fill lands in the activation's frame. Compiled code may fill at the head only where that cannot be seen
(no call and no store before the first naming), else a mark that the place is filled.

## WITHDRAWN: «the store writes a record into a declaration» (25 Dec; mine; the book opened; nothing run)

Above («The replacement, read … Taken») I accepted point 2 of coder's ROOT-FRAME-VALUE: an explicit store `\x := v`
into a cell that holds a declaration writes a record there and the written form is gone. Its «:2878» was a line of
walk.lm2, not of the book, and I had not opened 14.1.1. The sentences:

- html/LMX_semantics.en.md, anchor frame-and-graph-assignment: «A source declaration `novalue :int` has no
  initialized payload to receive a graph store. … `S\novalue := 5` cannot write a missing payload or change its
  absence type to int and is rejected by the translator and interpreter.»
- the same file :3361: «Writing a value into the graph changes the existing `value` bytes in a `{type value}`
  record. An uninitialized primitive leaf has no value cell to receive such a write.»
- docs/spec/LMX_semantics.en.md :1352-1360: «The same holds for any non-Array declaration whose type admits
  absence»; «A computed declaration `i :int f()` retains the written computation rather than an initialized int
  leaf; `struct\i := 5` is rejected under the ordinary named-place/admission rules.»
- the case tests/absent_store.lm2.

**The rule (the book's).** A named store changes the value bytes of a record that exists, and nothing else. A
declaration with no value, and a declaration that retains its written value, receive no named store: refused. The
cell gets another record only by the slot replacement through an admitted `[]@` view.

**What it gives (D).** The record of a place never moves under a named store, so an address of a place taken at
any time of an activation stays its address: the caller's head may take the hidden input's address (fifth's
store_bare, exit 139, was the store replacing the record, not the head). No «first need» for an address; «filled
when first needed» (7.6.2) stays the rule of a declared VALUE that must be computed.

**What changes.** fifth's store slices 1-2 are not laid. coder's share is the READ of a graph place of either kind
and the path through a pointer field as written; no store of the «as written» kind. A case that wants a pointer
field it can store into declares it with a record: `p :@X 0`. With `aimed` out, `p :@X @X` stands as written and a
store by name into it is refused where it was taken before: a consequence of the author's «зачем построителю
указатели» and the sentences, to be said in the share's note. Also withdrawn: my condition in WALK-NOTES 28 «a store
into such a field answers "not written yet" until written».

## CORRECTION of «What it gives» above: the head hands a COPY, and that is the compiled side's fault (25 Dec; fifth's run on the base; the book opened; nothing run by me)

Above I wrote that the caller's head takes the hidden input's ADDRESS and that it therefore stays good. Wrong in
fact. fifth (main 10c3b39fc, no slice): store_bare with `p :@int 0` is still red; the caller's head has
`int * lm_h1 = *((int **)…chosen(…p…));` and the call gets `&lm_h1`: a copy of the VALUE, made before the caller's
statements. I had read `chosen(…)` in the walk and not the dereference after it.

**The book** (html/LMX_semantics.en.md). 17.2 :3635: «Each call, including recursive and reentrant calls, owns the
inputs declared in its DATA, CODE locals, control state and result»; «In the absence of an active owner the usual
value source rules apply»; «Once the owning DATA activation ends, a later call creates new places from ordinary
sources». 17.3: «Writing an explicit graph path changes the graph.» 17.3.2: source 3, «A ready initial value or
retained computation description». 7.6.2 :1249: «`i :int (2 * 3)` already holds `6` by the time of the call. In
`j :int f()` … It runs in the frame if the initial value of `j` is needed.»

**The rule.** The call's own place for an owner's place, where the owner has no active frame, is made per call. A
ready value is taken from the record as it stands AT THE CALL; a retained computation runs at first need (the
filled mark is for that kind only). Every TYPE alike.

**Where compiled code departs (D).** (a) The copy is taken at the caller's head: a store by path before the call
is missed (fifth's case). (b) One copy serves the caller's whole activation: two calls would share one «own
place» — a prediction, asked of fifth as one case on the base (`n := n + 1` on the owner's place, called twice:
the book gives 2 and 2).

**The mend.** The copy at the call site, a fresh local per call. The head is an optimisation only where it cannot
be seen. A count first (asked of Opus to place): the number of such head copies in the tool's ready C and the
added graph reads of one translation with the copies at the calls.

**Stands from the section above:** the refusal of a named store into a declaration without a ready value, and
all that follows from it for fifth's slices and coder's share.

**Beside it:** store_through with `link :@Model 0` prints C that does not compile (fifth's run): the translator
must refuse by words what it cannot write.

**Departure (b) refuted (fifth's run on the base 10c3b39fc).** The two-calls case gives a = 2, b = 2, `Shared\n` = 1:
the own place is per call already. Only (a) stands: the copy is taken too early. The same fault for an int
(`n :int 5`, `Shared\n := 7`, the callee reads 5 on 204), so no kind is special. The author's own words on it, 20
December (LMX_blog/2026-12-20-graph-is-built-before-native-code.md): «компиляция не имеет никакого отношения к
публикации в граф». The mend (ordered by Opus, fifth's): the copy moves into the call for values read through an
address. My condition: «a computed declared value stays at the head» only for a value kernel operators give with
no call and no read of a place; an initializer that calls or reads a place is not run at the head (7.6.2). Asked
with the result: the call count of one translation before and after; the int case and the two-calls case stay in
the table.

**The mend is written (fifth, main 6f230a2e8, dev/k3-work/fifth/percall; read by me, run by him).** The local of a
call site is declared at the head and the value is copied inside the call (`Records\place_source_bytes_to_ref`),
one local per call site; walk.lm2 `hidden`, the foreign branch only. Cases stale_int (7), stale_zero, stale_bump
(2 and 2), stale_twice (two calls in one expression), stale_loop, stale_actual: PASS; 168 of 168 named before the
last three were added. The computed kind (`n :int base + 1` read by a callee) is refused by words today, so
nothing that calls or reads a place runs at the head; a literal value stays there. Calls of one translation
(speed's calls.sh): 2 966 375 028 before, 2 963 066 536 after. Not run, by his own line: the whole table, and the
interpreter's answer to the same cases (one rule, so the same numbers are owed). Accepted by design.

## OPEN, for the author: a stored pointer after `sys.toLmx` / `sys.fromLmx` (25 Dec; found on coder's question; nothing run)

Three requirements that do not fit together:
(a) the author, 24 Dec: the builder makes no pointers, a written path stays as written;
(b) 14.1.1 as I applied it in «WITHDRAWN» above: a named store changes only a record that exists, so a declaration
    that stands as written takes no store;
(c) the introduction and 15.3.3 (:3008): `sys.toLmx` and `sys.fromLmx` restore the live graph.

Minimal case: `p :@int 0`; the program stores `S\p := @(S\cell)`; `sys.toLmx` prints the record as a written
reference; `sys.fromLmx` gives, by (a), a declaration as written; by (b) the next `S\p := …` is refused. The
restored program is not the saved one.

(a) and (c) are his. So (b) must give for a declaration that HAS a written value: a named store replaces the
written value, the place keeps its TYPE (the same paragraph of the book: «The general graph-assignment rules also
permit replacing method Structures such as if, for, copy, merge, or import and their arguments. The chosen place
keeps its type»). The refusal for a declaration with NO value stays (the book's explicit sentence). That would
bring coder's struck point 2 back for that kind. Put to the author with the example; nothing changes until he
answers: fifth's store slices stay out (the no-value kind), coder's share stays the read, cases declare `0`.

## The spelling of a forward reference in `sys.toLmx` (25 Dec; coder's question; D; nothing run)

Not a refused graph: :3008 «The text preserves enough information to reconstruct the graph: … shared references,
cycles». :920: «An explicit path starting from an already available object can reach a later field of that
object; the path's first segment must already be available.» Grammar 6.1: «Leading `\` selects lexical scope, as
in `\state`. Standalone `\` denotes that scope and `@\` takes its address.»
1. A cell directly in the printed Structure, aiming at a later field B of it: `@(\B)`.
2. A cell inside a named child A: `@(parent(A)\B)` (:3628) — least sure; «not written yet» until a case shows the
   Reader and the evaluation give it.
3. A path that stands as written is printed as written, never respelled (the author, 24 Dec).
4. Check both ways: the restored cell aims at the restored B; the text printed again is the same text.

## The author weighs builder-computed addresses again (25 Dec, late; my assessment; nothing run)

On the open question above he wrote (my chat, word for word): «"Адрес числом напечатать нельзя, поэтому p
печатается ссылкой: p :@int @(\cell)." -- во-первых, адрес можно записать числом. Смещением от начала арены.
Во-вторых, оцени корректность вычисления адресов построителем графа в случае если разрешим вычислять и потом
записывать как ты предлагал @(\cell)».

**An address as a number.** He is right, I was wrong to say it cannot be printed. An offset from the start of the
arena is good wherever the arena comes back as it was, byte for byte: an image of the arena, a start without
parsing. In a graph REBUILT from text by `sys.fromLmx` the same record lands at another offset (the live arena
carries what was allocated and swept at run; the rebuilt one does not), so for text the address that survives is a
path: by names, or by positions where a name repeats or is absent.

**The builder computing `p :@int @(\cell)`.** The book, :201: «the graph builder stores all fully determined
primitives in `{type value}` records … When their operands are known and the result is defined, it computes that
result during construction»; :330 «Ready pointer values have the same primitive treatment». These are the
sentences `owed` and `aimed` cite (builder.lm2 :199-203, :268-271).
Correct when:
1. every step of the reference is static — names back and up, the scope sign, literal indices. A step through a
   run-time value (a pointer, a call, a computed index) cannot be computed: it stays as written, found in the frame;
2. the resolution is the ONE the translator uses (today the builder has its own `upward`/`only`, the walk its own
   `block_declares`: two resolvers may bind one path to two places);
3. a target that comes later in the text (every cycle has one) is completed at the end of the build, before any
   code runs; not found by then is a refusal by words;
4. the result is an ordinary pointer record: the copier, merge, a transfer between arenas and `sys.toLmx` treat it
   as they already treat a pointer stored at run (copy_path_stored); an element of an Array that can be resized
   is held as descriptor and index, not a raw address.
Eager against «at first need»: they differ only if the graph is edited between the build and the first use; for a
value that was saved, eager is the faithful one (the pointer was a value when saved, not a computation).
What it gives: the restored `p` is a record again and takes a named store — the open question closes with 14.1.1
untouched. What it turns: the removal of `aimed`/`owed` under way (fifth). Opus asked to hold that removal until
his answer.

## DECIDED by the author: the builder may compute addresses under the four conditions (25 Dec, my chat, word for word)

«разрешите при этих четырёх условиях и отмените моё "зачем построителю указатели"».

So the section «The builder needs no pointers» above is superseded for pointers, and with it the order to take
`owed` and `aimed` out. The four conditions of the section before this one are now his. What stands from 24 Dec:
the builder executes no operator whose operands are not known; copy, merge, import and include are the frame; the
graph lies as written.

- `aimed` and `owed` stay (D: I read the cancellation as covering the typed null of `owed` too). fifth's share
  «owed and aimed out» is cancelled; what remains of it is the read of a reference with a run-time step and the
  path through a pointer field.
- «OPEN, for the author: a stored pointer after `sys.toLmx` / `sys.fromLmx`» is closed: the restored pointer is a
  record and takes a named store. 14.1.1 is untouched: no value, or a value that needs a run-time step or a call,
  refuses a named store.
- New work named by the conditions (Opus places; each design to me first): `aimed` to cover a static place of any
  TYPE (`p :@int @(Shared\cell)` is left as written today, fifth's fact); one resolver for the builder and the
  translator (the grouper's one owner of the resolution); cases for a later target, a cycle and a target that
  never comes; coder's Writer forms for a pointer record as the main road of the round trip.
- Not revived by itself: coder's root_call_write part 1 (the address of a method's Structure); allowed in
  principle under the same conditions, a design of its own if Opus plans it.

## coder's design for the static pointers, read (25 Dec; dev/k3-work/coder/DESIGN-STATIC-POINTERS.md; D; nothing run)

Four slices: (1) one resolution of names, a method `(level, name) → cell` made of the walk's with no state of the
walk in it, the builder's `upward`/`only` gone; (2) `aimed` takes a static place of any TYPE; (3) later targets
finished after the last Structure is built, else a refusal by words; (4) the Writer from a nested Structure. The
proof of the whole: store at run → `sys.toLmx` → `sys.fromLmx` → the read aims at the restored target → a named
store is taken → the second print equals the first. Order accepted.

- **Q1:** slice 1 first. The builder runs in every product at its start, the translator's resolution ran in the
  tool: where the two bind one path to two cells, compiled code reads one place and the pointer record aims at
  another, silently. The one method must be a module both link, carried by a product at its start.
- **Q2:** `copy` does nothing to the pointer record (:2418 «`copy` preserves target-record addresses»): new slots,
  shared record. `merge` and the copier of a made Thread map the target as any record, since a place of a
  primitive TYPE is its own arena record (:330); only an element inline in an Array's storage needs the Array's
  map plus the position.
- **Caution:** static is a property of the place. An explicit graph path (`\cell`, `A\b\c`) names the graph's
  record. A bare name of a primitive sibling in DATA (`@cell`) names the call's own place (17.2), known only at
  the call: it stays as written. A bare name of a Structure is static. Cases of each asked.
- Also asked: a non-admitted target stays as written (one place refuses); «before any code» is «before the builder
  hands the graph out», also for a `sys.fromLmx` in mid-run; an ambiguous later name is refused; copy_path_stored
  and one merge in the proof; the call count of a start before and after.

## The journal is to be filtered (the author, 25 Dec, my chat, word for word)

«заодно профильтруйте журнал -- удалите мои реплики которые уже неакутальны, чтобы потом не путаться». finder
catalogues the candidates (dev/k3-work/finder/journal-filter/CANDIDATES.md), I judge each row, Opus deletes by the
table with the removed remarks named in the commit. A quote is removed whole or cut at a sentence with «[…]»,
never reworded; a summary that repeats a removed remark is rewritten with a link to what replaced it. Certain now:
the two sentences on pointers in the 24 Dec entry, and the three passages on the slot's name in the 1 Dec entry.

**The journal filter, his rule for doubtful remarks (25 Dec, my chat, word for word):** «удаляй все
неоднозначности которые могут сбить с толку». Asked about «зачем построителю графа нужны вообще типы-структуры? Что
он от них хочет?» (Opus had left it: the cancellation named only the pointers). So that sentence goes, and in the
table a remark that a reader could take for the opposite of the rule that stands is removed, not kept with a note.
Done by Opus already: «А зачем построителю указатели?» and the three passages on the slot's name of 1 Dec; the
documents of the night are committed and pushed (html 77226fb8c, docs/spec cee0525ae).

**The journal filter, first batch judged (25 Dec; finder's CANDIDATES.md, 38 rows; passages of the doubtful rows
opened by me).** To remove, by finder's row numbers: 3, 4 (the 27 Nov `;` rule), 5, 6 and one sentence of 7 (the
slot-keyed table of 30 Nov), 10-13 and one sentence of 14 (1 Dec: operator kinds, «lmx … не считаем указателем»,
point 10, «lmx это link»), 15 (lmx-link), 16 («убрали все не-infix формы»), 17 (the grouper unwrapping a group),
18 (until: an order and its cancellation), 19, 20 (the depth example and the lexical-variable way), 21, 22 (`%`),
23 (comma wraps the operator part), 25, 27 (T07, organisational), 28 (17 Dec waiting), 31 («сборщику мусора там
делать нечего»), 36/37 («зачем построителю графа нужны вообще типы-структуры»). Kept: 1, 2, 24, 26, 29, 30, 32,
33, 34, 35. Done before: 8, 9, 38. Sent to Opus to delete, name in the commit, and push. A second pass is asked
of finder (operator forms of 3 Dec, the `;` lineage of 10 Dec, `end:` of 4 Dec, the quotes of 6-23 Dec, q/).

**The journal filter, CORRECTED after finder's second pass (25 Dec).** Three of my first verdicts were wrong; I had
taken finder's label «kind 2» without opening the passages. Rows 3 and 4 (27 Nov, `;`) STAND: the 17 Dec entry
quotes that remark as the rule and links to it. Row 11 (1 Dec :59, the two unary kinds of operator) STANDS. Row 10:
only the clause «операторы infix и postfix убираем,» is cut. Row 16: the excerpt goes, the clarifications after it
(:84-92) stay. Second pass (rows 39-52): only row 49 is removed (5 Dec, point 3, «просто убираем "required"…»);
39, 40, 41, 44-48, 50-52 are kept. Sent to Opus before the batch was applied (his last journal commit was
6f9a87d57). Mine to remember: a row labelled «replaced» is opened like a doubtful one before it is condemned.

**The journal filter, the first batch applied (Opus, 25 Dec).** He read every place before cutting and kept four
against my table, with grounds in the text: row 23 (the comma of 8 Dec — restored «в общем виде» on 9 Dec, so «Да,
правильно» stands), row 25 (the first reply of 12 Dec on TYPE counts — the replaced wording is not in the file),
row 18 (only the order on `until` and its cancellation went; «until будет себя вести как end» stays), row 13 (only
the clause on the last declaration went). Agreed. His own find, agreed and to be cut: 1 Dec, points 6 and 12, the
clause «повторные объявления переменных одного уровня запрещаем» — the book :2270 «Repeated declarations are
allowed … selecting that name requires `(i)`». In the journal too: 2026-12-25-graph-mutations-are-not-forbidden.md.
The measure of the ring check in native L2 is with speed.

## The Writer from a nested Structure: a stated limit (25 Dec; coder's probe on join208; D; nothing run by me)

coder's probe: `Root: A: next :@B @(parent(A)\B)` / `B: v :int 7`, read `p :@B Root\A\next`: the translator
answers 15 «a form is not written yet: path_level next».

- `parent(A)\B` is dropped whatever the translator answers: by condition 1 a step that is a call is a run-time
  step, the builder leaves the reference as written, the restored cell is a declaration and refuses a named
  store. It would restore the target but not the kind.
- No other static writing exists. The static first segments of the book are a name back and up (:920), the scope
  sign `\` (grammar 6.1) and a literal index. Inside a child A of the printed Structure the printed root has no
  name, the scope sign is A, and a bare later name is no reference (:920, last sentence; condition 3 completes a
  later field reached by a path with an available first segment, not a bare forward name). There is no static
  step «one level up» past an unnamed root.
- So slice 4 states the limit: a pointer record in a cell of a nested Structure whose target is declared later
  and is reached by no named ancestor inside the printed text is refused by words that name the cell and the
  target. All else prints: an earlier target; a target under a named ancestor; a later field of the printed
  Structure from a direct cell (`@(\B)`).
- **Open point of the language, not asked of the author yet:** a static step upward. To be taken to him only with
  a real program that the limit bites (a Thread's own graph saved whole is the one to watch).

## «One resolution of names»: one stateless function for the static part (25 Dec; coder's question on slice 1a; D; nothing run)

coder's fact (join208): the translator's resolution of a Structure's name (`Walk\state_name_to_ref_lmx\structure`,
inline, aliased) reaches 53 methods, writes 24 fields of the walk's state (caches, registries, diagnoses) and
enters itself (structure → path → structure).

The author's condition asks for one ANSWER for one name from one place; it does not ask that the builder resolve
all the translator can. Taken: coder's (б).
1. One function with no state, F(place, name) → cell | none | «not static». Domain: a name declared in the graph
   as written, by the lexical levels back and up; the steps of a static path; a later field of an available
   Structure.
2. F answers «not static» wherever a composition (`copy`, `merge`, `import`, `include`) that could supply the name
   stands on a level it climbs; the builder then leaves the reference as written. Composition is the frame.
3. The translator calls the same F for that part and runs aliases, inline and composition only where F says none
   or «not static»; its caches may remember F's answers.
4. Proof before the builder's `upward`/`only` go: a counted comparison of F with the walk's final answer over the
   whole table and one translation of the kernel: mismatches 0, with the number of comparisons.
5. The module is linked by a product's builder at its start and by the walk in the tool; the start's call count
   before and after.
Rejected: (а) the whole machine as an object held by the builder — it would carry frame matters into the build and
into every product's start.

**F counted on one translation of the kernel (coder, his run, 25 Dec):** 163 728 matches, 0 mismatches; «not
static» 1 039 474 (86 % of the askings, reasons not yet broken down). The way to 0: 1433 mismatches, then 326,
each time F changed and not the translator: (1) F took a field's declaration (`state :@WriterState`) for a
Structure — now only a frame or a group; (2) it took a declaring group headed by a system TYPE word (`size_t: a :=
…`) — system TYPE words are no names, as in the walk's `structure_typed`. Both accepted: faults of the first F,
not a widened domain; «name → Structure» and «the last step to a place of any TYPE» are two questions to keep
apart. F today: lexical levels back and up, the first that holds the name; «not static» on a level with
`copy`/`merge`/`os`, where an `import` brings the name, or two of one name; it lives in builder.lm2; the walk only
counts. Owed before the switch: the 86 % by reason; and the set of DATA declarations that `aimed`/`owed` make
records today against the F-based set (equal, or F's larger; each loss listed — it would refuse a named store).

**CORRECTION (coder, the same hour): «0 mismatches» is NOT yet proved.** His counter filed «the translator found a
Structure, F answered "none"» under «not static» instead of under mismatches. He stopped the table run and redoes
the count. The outcomes, as I gave them back: F and the walk give one cell — a match; F gives a cell and the walk
another or none — a mismatch; F says «none» and the walk finds a Structure — a mismatch (or F owed a «not static»
with a reason); F says «not static» — a deferral counted by reason, with how often the walk's cell is the one F
would have given; both say none — a match of refusals, counted apart. I had passed «0 mismatches» to the author;
corrected to him.

**F counted by five outcomes, one translation of the kernel (coder, his run, main before 211).** Matches 163 680;
matched refusals 3 802; MISMATCHES 10, all of one kind: the walk finds a Structure where F says «none» — the name
`size_t` 7 times (in write 4, read 2, open_directory 1), `uint64_t` 2, `ulong` 1. Cause: asked for «the Structure
named size_t» the walk's plain `structure` hands back a declaring group headed by that system TYPE word; F does
not look system TYPE words up. Deferrals by reason: import 886 271 (F's candidate would have matched 0), os
149 399 (667), copy/merge 5 454 (365), two of one name 0.

**Judged (D):** the ten are the translator's fault — a declaring group headed by a system TYPE word is no
Structure of that name; the walk keeps this rule in `structure_typed` and in the refusal «a block of a TYPE as a
value», and departs from it in plain `structure`. Mend there, one test shared by both doors; proof: the kernel's
ready C byte-equal (a moved byte means one of the ten places leaned on the group: that place comes to me), then
the count again with 0. F is not shy: 85 % of «not static» is names of other modules; the conservative tests cost
about a thousand answers in a million; no narrowing now. Then the whole table, then the set of records
(`aimed`/`owed` today against the F-based builder).

**After the mend of the walk's plain search (coder, his run):** the kernel's C has 0 lines of difference; the
count on one translation of the kernel: matches 165 638, MISMATCHES 0; deferrals import 896 206 (0 would have
matched), os 150 584 (667), copy/merge 5 454 (365), two of one name 0; matched refusals 0 now (system TYPE words
return before the point of the count). Accepted on the kernel's translation. Next: the table by translations,
the set of records against today's `aimed`/`owed`, then the walk calls F and the builder's two methods go.

## The value of a name of C in the interpreter (25 Dec; mac-opus's two lines, Opus agreed, mac writes; D; nothing run)

The design: the value of `c.NAME` reaches the interpreter by a row the program carries, one a name; the width,
sign and kind are asked of C99 (`sizeof((N) + 0)`, `((N) * 0 - 1) < 0`, `((N) * 0 + 1) / 2 != 0`); the value is
read each time; a name only handed on to a call of C (`c.stdout`) gets no row and is refused as today. The same
family as the thunk for a call of C (24 Dec). Agreed, with one hole closed:

The probes do not compile where N is a pointer, and «an operand of a comparison» does not say N is a number
(`f = c.stdout`, `c.environ = 0`): the native code would build and the row would not — a right program failing to
build. So a row is made only where THE CONTEXT FORCES A NUMBER: the name goes into a place of a number's TYPE; it
is an operand of an operation that exists only for numbers; or of `+`, `-`, a comparison whose other operand is a
place of a number's TYPE or a written number other than 0. A written 0 forces nothing (:1983: zero is admitted as
the null address by the ordinary rule): there the name gets no row and the interpreter refuses that use by words;
native code is untouched. Cases asked: a pointer of C compared with 0 builds, runs natively, and is refused by
words when interpreted; `e :int c.errno`, `e = 0` agrees both ways. Also: the width, sign and kind stand in the
row as constants of the build; the value goes through the ordinary conversion table; a name with no row met in a
text read at run is refused by words.

**Corrected by mac-opus, agreed (the same hour):** my third point was wrong for `+` and `-` — a pointer plus or
minus a number is good C, so a number on the other side forces nothing. The rule: `number - N` forces a number; a
comparison forces where the other side is a place of a number's TYPE or a written number other than 0; a sum
forces only where the whole sum must be a number (it goes into a number's place or stands under `*` and the like),
and then the demand goes down to both sides. Third guard of the build: `N + 1` with a pointer of C in N builds and
its interpreted twin refuses by words. «Right» means right by C's rules: a program wrong by C may get C's error
from the row's probes, like any misuse of a `c.` name; a program right by C never fails to build for a row.

**F over the table, and a rule of mine corrected (coder, his runs, 25 Dec).** With the tool that had the mend
«a system TYPE word is no name»: 0 mismatches in every part (matches 310 588 + 27 389 + 284 623 by thirds, 5 774
in the package rows). Deferrals: import about 3.6 M (0 would have matched), `os` about 1.53 M of which about 836
thousand would have matched (nearly all in one third: F is shy where a level holds `os`), copy/merge about 55
thousand (about 5 thousand), two of one name 0.

Then Opus took that mend out of 212: eight programs refused «name size_t» — `Clock\size_t` is a real Structure
with a method. **My sentence «system TYPE words are no names» was wrong:** the language reserves no words. The
rule now, one check for F and the walk: what decides is the CELL found, not its spelling — a group of declarations
(`size_t: a := 0U, b := 1U`) is not the Structure of that name; a frame with fields and methods is, whatever it is
called. If the graph tells them apart by the cell's kind, the head's word leaves the test. The eight programs
become cases. `os` is not narrowed until the set of records (`aimed`/`owed` today against the F-based builder)
shows a loss.

**How a declaring group is told from a Structure of a TYPE's name (coder's fact, 25 Dec).** By the cell's kind
they cannot be told: `size_t: a := 1`, `Clock\size_t` with its methods and `Model: a :int 1` are all frames. In
clock.lm2 `size_t:` holds `return: size_t` and the methods `now`, `half` (a group named by its result), and
`uint64_t: start now` three lines below is a declaring group: one head form, told apart by the contents. The check
accepted for slice 1a, one for F and the walk: the head is a system TYPE word AND nothing nested is a Structure
(only declarations, records, words, `:=`) → a group of declarations, not the Structure of that name. Declaring
groups under a USER type are not covered; no TYPE look-up is added (it would make the resolution of a name enter
itself); a probe is asked instead: a Structure `Model` and a nearer declaring group headed by the same word, then
`Model\v` — what the walk resolves today. If it takes the declaring group, that is a row of its own.

**`os` narrowed (coder's probe, 25 Dec; D).** With `Model:` in the root and `Holder: empty :@Model 0 /
aimed_at :@Model @Model`, F deferred both records by reason `os`: the kernel's root `os:` blocks (platform.lm2,
l1_platform.lm2; inside only `include:` of C headers) stand in every program's graph, so an F-based builder would
make no `owed` and no `aimed` record for a root Structure. The narrowing, found and not declared: F asks of a
composition «may it supply THIS name». `os:` — a direct cell of ANY branch that declares the name (all branches,
not today's platform: the graph lies as written); what stands inside a branch is asked in turn — an `include:` of
a C header supplies only names of C (`c.name`), so no; an include of LMX text, an `import`, a `copy`, a `merge`
inside a branch stay «yes»; a nested `os` is the same rule. `import`, `copy`, `merge` on the level itself
unchanged. Proof: the probe makes both records; in the recount every deferral that becomes an answer is a match
(the 836 thousand move into matches, mismatches 0); then the set of records, today's builder against the F-based
one. Case: a root `os:` whose branches declare `Model` — no record, the reference stays as written.

**The probe on a user-TYPE head (coder, tool 212 unchanged), and the book's answer.** In DATA a nearer `Model: p q`
takes the name: `Model\v` gives 15 «path_level v», without it 7; in CODE the line is a call of `Model`. Decided by
the book, no question left: grammar :850 «An ordinary user Structure `Model: ...` declares a Structure, not
variables of its type»; semantics :487 «An ordinary nested `Model:` remains a Structure; its head alone declares no
variable of type Model». So `Model: p q` is a Structure of two cells that shadows the outer one; nothing to mend,
and the check (a system TYPE word in the head and nothing nested that is a Structure → declarations; any other
head → a Structure) is complete. A head with a prefix (`@Model: a b`) is a TYPE form of another spelling. My worry
«the size_t fault under a user's name» is withdrawn. Asked: what code an ordinary missing field gives (a missing
field is the rule's refusal, 11, not 15). Left as today: a group headed by a TYPE variable.

**After `os` was narrowed: 148 766 new mismatches, and my conclusion on shyness withdrawn (coder, 25 Dec).** The
walk finds a Structure where F says «none» for the kernel's modules that stand under `immutable:` (`LowerOut`,
`L1Graph`, `RuntimeRecords`, `Printer`, `Memory`, `Types`): F looked only at the direct cells of a level, the walk
also at cells of groups under a modifier. F's side, mended by the walk's own test, recursively (:383 «including
those under modifiers»: a modifier block is no level). The `os` deferrals had HIDDEN these misses, so «F is not
shy; the caution costs a thousand in a million» (his, and mine from his numbers) was wrong — and import's «0 would
have matched» was the same blindness. Given in advance for import, the same question as for `os`: `import: @A` may
supply a name iff A's root declares it, directly or under a modifier; A found by F, A not static → conservative; a
ring cut by a list local to the call; F never answers a cell found through an import (it acts in the frame); a
name both declared and suppliable → «not static». One check for «a group of declarations» in both doors of the
walk and in F, chosen between the walk's `state_frame_to_int\declaring` (wider) and coder's stateless one by a
count of their disagreements, not by preference. The case «a root `os` whose branches declare `Model`» makes no
record, as due, and answers 15 «a path through a pointer field of the graph» — the known owed form.

**CORRECTION to the paragraph above (coder, the same hour): my forecast on import was wrong.** F's check of an
import is ALREADY by name: `Builder\arena_level_name_to_int\imported` finds the target A in the root and looks
there for a Structure of the name. So the 886 thousand deferrals are names that do come through an import, and
«0 would have matched» is by construction (F never answers through an import), not blindness; no records are lost
where a level holds `import: @layout`. I had ruled without reading that method. What stands: the reverse hole —
inside A it looks only at direct cells, not under modifiers, so F may ANSWER where the name comes through the
import; the recount shows it as mismatches, and then F looks under modifiers there too (:383). The choice between
the two «group of declarations» checks goes by coder's pass over the whole graph with both on every named
Structure.

## An owner's places through an entry (25 Dec; mac-opus's question; D for the consequences; nothing run)

His finding: `order` of the group `pair` writes `calls`, an input of `run`, which hands `@(pair\order)` to C. Called
directly, `order` writes run's own place. Called by C through an entry, «the entry makes the places as for a
foreign owner, and the write goes to the cell of the graph»: run's `calls` stays 0, silently. The two general
signatures (Calls\Body, Calls\Host) have had such entries; any other is refused (`method_ref_hidden`, 15).

The book: 17.2 «The active frame of `outer` supplies the place. A write updates it immediately … In the absence of
an active owner the usual value source rules apply»; 17.3 «Writing an own place changes that place … Writing an
explicit graph path changes the graph. These operations remain distinct»; the author, 25 Dec: «…чтобы запись ушла
в граф, нужно сделать явное присваивание через "\"».

Ruled:
1. A bare name never writes the graph's cell. With no active owner the name has a place of the call's own, filled
   by the usual sources (17.3.2) — fifth's per-call rule. An entry that hands the graph's cell is a fault, the
   general signatures included.
2. Called back by C while the owner is active, the book wants the active frame's place, and the entry cannot find
   it: REFUSED, 15, for every hidden place read or written (`method_ref_hidden`, as today).
3. The general signatures are the entry of a new lane, where no owner can be active: the entry stays and hands
   per-call places.
Before the binding of the general ones changes: the count of who leans on a bare write reaching the graph through
such an entry (the methods, which write, who reads the cell after); each is mended by an explicit path. What lifts
2 one day: a record of the Thread's frame, set while the owner is active, for owners that have an address-taken
method needing their places — a slice of its own, not now.

**CORRECTION to «An owner's places through an entry» (mac-opus, his run, 25 Dec).** Two things in it were wrong.
(a) His, relayed by me: through an entry a bare write does NOT go to the graph's cell — the entry hands copies
since fifth's percall; point 1 was met already. (b) Mine: «the general signatures are the entry of a new lane,
where no owner can be active» — true of a Thread's body, not of a signature. His probe: `entry :@Calls\Host
@(lexical\bump)`, `entry(@Data)` twice, `bump` does `calls := calls + 1`, `calls` is run's input, 5: the
interpreter gives 6, 7 and run sees 7; the compiled program 6, 6 and run sees 5, with no word; older than his
part. The book wants the interpreter's (17.2). Refusing every such address breaks running.lm2, a lawful use (its
bodies write `isolation` bare in Threads of their own).

Ruled: his (1) now — the address of a method with hidden places refused (15) where it is kept in a place, called,
or handed to a function of C; allowed as an actual of a call of the language. The hole it leaves (a method that
receives the address and calls it in the same Thread while the owner is active) is written down as a hole, the
program kept open with the book's answer, no row pinning the wrong number. (2) is what the book describes and is
a part of its own: each activation that owns places needed by an address-taken method sets a record of their
addresses in the Thread's frame and restores the former at every exit; the entry asks it of the running Thread and
takes the per-call copy only where there is none; it lifts `method_ref_hidden` for every signature.

**To settle before (2), not settled:** running.lm2 :263-269 sets `RunningCheck\isolation := 9` by a path, binds
`owner_read` into a node, invokes it in the SAME Thread while a method of RunningCheck is active, and expects 9
(«reads the published value of the owner's place»). With the record the entry would hand the active method's own
place (5). Is such an invoke a call of the method (17.2) or a turn of the body's graph? If no sentence decides, to
the author with the two programs.

**CORRECTION of «the ten are the translator's fault» (coder, 25 Dec, after reading the method).** The translator
ALREADY leaves declaring blocks out in its level search (`state_holder_at_to_int\cell` takes a cell only where
`declaring = 0`; the same in `under`); what it handed out for `size_t`, `uint64_t`, `ulong` were real Structures
with methods (path steps to groups named by their result). The fault was F's, which had thrown the system words
out whole. I had ruled from coder's sentence without opening the method. Nothing of the size_t mend of the walk
lands, wide or narrow.

**F on the kernel's translation, with modifiers and the narrowed `os`:** matches 316 359, matched refusals 5 786,
mismatches 1; deferrals import 902 681 (0, by construction), os 6, copy/merge 5 478 (1 071), two of one name 0;
no `owed`/`aimed` record in the kernel's graph either way.

**The one mismatch and the choice of the check.** `uint` asked from `binary` (platform.lm2 :534, `room :uint
(cast: (uint) size)`): F finds `Platform\uint` (:75-77: `uint:` / `return: uint` / `---`), the walk does not —
its `state_frame_to_int\declaring` allows `return:` lines. Chosen: the WALK's check. A `return:` in DATA is a
result description, not a field and not a method; a TYPE-headed block is a Structure of that name only where it
holds a method (`Clock\size_t` has `now`, `half`). F gets a stateless twin, proved equal at the two places where
the translator asks, then the walk calls the twin with the kernel's C byte-equal. The block itself is dead.

**A nearer place hides a Structure of the same name (17.2, 17.3.1).** Both the plain search and F climb past a
nearer declaration of the name that is a place and take a Structure above (mac-opus met it: a group with the input
`lexical` beside a group called so). By the book the name means the place there. A change of the translator's
resolution: the count first (asks with a nearer place below the Structure taken, by kind), then one test shared by
F, the walk and mac-opus's needs. For the builder «a place» is «not static».

## The place of a free name when no method of the owner itself is active (25 Dec; mac-opus's plain_inside; D)

`PlainBox: base :int 40`; `inner: raise: base := base + x, return: base`; `outer: raised: base := 1, return:
inner\raise(by) + base`; `run`, elsewhere, calls `PlainBox\outer\raised(5)`. Compiled: 12 (`raise` works on the
place `raised` has). Interpreted: 46 (`raise` makes a place of its own from the graph). A third reading of 17.3.2
alone would give 7.

Ruled: 12. 17.2 ex. 2 «The active frame of `outer` supplies the place» — the caller's frame holds the place of the
same lexical declaration and the callee has the name free; 17.3 «A transparent caller binding refers to an existing
place in the caller's context»; 7.2.2 «the preceding Step DATA activation has ended» — a call from outside
activates the owner's DATA for as long as it lasts; 17.3.2's «a value from an active frame» fills an OWN place.
The rule: (1) the place of a free name is the place an active frame of this Thread holds for the same lexical
declaration; (2) where none holds one, the call that ENTERS the owner's text from outside activates it for that
call, filled by the usual sources at the call (percall); (3) everything called below shares it. My morning's «a
place of the call's own» meant the entering call and did not say so. The interpreter changes; percall does not.
Cases asked: two calls below one outside call share; two outside calls do not; an explicit path write inside the
call does not move the bare name's value; a recursion. Not mended by this: a chain that passes through a method
outside the owner — the same hole as the entries, owed by the record of the owner's active frame.

**F over the whole table (coder, tool 212, 25 Dec).** 185 mismatches of 1.81 M, all explained: 171 (`Calls`,
`Exchange`, `Platform`) — the translator has two rules at the root that F lacked: of two of one name the program
takes its own, and a program does not see a name of the kernel without the dot; 8 (`dot_import`) — `import: K.*`,
which the builder's `imported` does not know (it knows only `@X`), so F has its own check now (`@X`, `K.*`, under
modifiers; an unknown source → «not static»); 6 (`uint`) — the walk's twin taken. Deferrals: copy/merge 55 437
(13 514 would have matched), os 2 352 (2 245), import 3 644 143 (0), two on a level 12 022 (63). Records: `owed`
32, `aimed` 8, the language's 5 kept; lost 0; extra 2 (the root rule, they go).

Ruled: the two root rules are the author's rule of 25 Dec (a name without the dot — among the text's own
declarations and what `import` exposes; with the dot — among what is connected), so F has them by right. «Who
asks» is to be taken by F from the place (a fact of the graph), not told by the caller. Today's `imported` not
knowing `K.*` may make a wrong record in silence: one case with the book's answer (no record), to enter the table
with F. Owed in the run on 214: mismatches 0; records lost 0 and extra 0; the twin at the walk's three places;
the count of «the nearest declaration is a place» without the dotted names.

**The rule in the interpreter, and a wrong number found by it (mac-opus, his runs, 25 Dec).** The interpreter is
written to the rule (dev/k3-work/texts/owner-entered): plain_inside 12; two calls below one outside call share;
two outside calls do not; a path written inside does not move the bare name's value; a recursion; percall's six
stay. interpreter_kept, fifth text, changes 508 → 505: right also by :980 («A bare input x in an active call reads
the selected logical place; `D\x` addresses the original graph»); the compiled twin answers 55.

Asked whether the two ways agree where the method in between has an input of the very name, he found: compiled
20, interpreted 45, due 50. The walk (:20119, «a caller below the owner that declares the name itself … passes the
address of that place, as the owner does») handed the called method the caller's OWN input for the owner's place,
by the name alone — binding through the caller by name, ended by the author on 23 Dec («отмена неявного
динамического связывания + private -> dynamic ->context»). Mended (dev/k3-work/texts/own-input): such a caller is
as one outside the owner; 45 both ways; row own_input_kept (87; it gave 18); no call of the kernel leaned on it.
Asked: the twin case where the called method stands UNDER the group that declares the input (they share), and the
ready C byte-equal.

**The three programs that will judge «the record of the owner's active frame»** (dev/k3-work/texts/entries/open/,
due answers in comments, no rows): entry_own_through — compiled 66, interpreted 67, due 67; entered_same_input —
45 both, due 50; entered_helper — compiled 46, interpreted 12, due 12.

**running.lm2 :263-269 settled (the author, 25 Dec, my chat, word for word): «ну наверное там подразумевается что
должна быть запись в граф.»** My reading, said back to him (D): the test writes the graph by an explicit path and
the body bound to that graph reads it; a body started through its binding to a graph begins its own activation
from that graph and does not take the place of whoever invoked it; a plain call through a kept address inside the
owner's activation shares the active place. For the design of the record of the owner's active frame: an entry
GIVEN the graph it works on (`lexical`) takes the places from that graph; an entry given none asks the record and
copies from the graph only where there is none. The test stays as it is; no question to the author remains.

**CONFIRMED by the author (25 Dec, my chat, word for word):** to my «если телу явно передан граф, с которым оно
работает, места берутся из него; если нет, спрашивается активный кадр» — «ну так понятно что переменные кадра
могут быть структурами, если я тебя правильно понял то да, так». The graph handed to a body is such a variable of
its frame holding a Structure. Relayed to Opus and mac-opus.

**A write into the graph needs a lexical step (the author, 25 Dec, my chat, word for word):** «то есть для записи
в граф нужен лексический переход. Надежденй всего его делать через первы "\" (бывшее node) тогда не запутаешься,
а прочие варианты подразумевают некий уровень абстракции, очевидно». A bare `x := 5` writes the place of the call;
`\x := 5` — the leading `\` selects the lexical scope (grammar #field-paths-and-updates; 17.3.1) — writes the
graph's record. A path through a Structure's name, a pointer or a view reaches the graph through a name or a
reference. For the work: where the kernel or a test means a write into the graph it is written with the leading
`\`. Relayed to Opus for the journal.

**CORRECTED by the author (25 Dec, my chat, word for word):** to my «Путь через имя Structure (Box\x := 5) … тоже
дойдёт до графа» — «ну так может и не дойти если в data объявлен Box. Мы же не просто так сделали data-code.
Дойдет если Box нет в объявлениях». So a path that begins with a name writes the graph's Structure only where no
nearer declaration of that name stands (DATA of the call, a local); where DATA declares `Box` it is a variable of
the frame and the path goes through it. Hence the leading `\` is the surest. The same rule as «a nearer
declaration that is a place hides a Structure of the same name» (17.2, 17.3.1; coder's count, mac-opus's mend).

**And on my word «a variable of the frame» (the author, 25 Dec, my chat, word for word):** «это может быть и
структурой кадра, структуры у нас это не переменные. Но отличие от структур графа то же самое что и с
переменными, это временные явления которые создаются на основе графа только компилятором, или интерпретатором
когда он делает call». The frame holds variables and Structures of the frame; a Structure is not a variable; both
are temporary, made from the graph by the compiler or by the interpreter at a call. `Box\x := 5` where DATA
declares `Box:` writes the frame's `Box` (14.1.1: «Frame writes remain unpublished unless an explicit operation
writes the graph»).

**And of merge (the author, 25 Dec, my chat, word for word):** «тоже самое с merge -- если мы не опубликуем явно
созданную структуру то она пропадет вместе с кадром». The Structure `merge` makes is a Structure of the frame; it
lasts with the frame unless the program publishes it — stores its address into a slot of the graph. His rule of
24 Dec from the other side (copy, merge, import, include: only the frame).

**The ways to publish, completed by the author (25 Dec, my chat, word for word):** to my «через ведущую \ или по
индексу» — «или через лексическое окружение». Three ways to write into the graph: the leading `\`; an index; the
lexical environment (a path whose first name is declared nowhere in the frame and is found lexically in the
graph). The leading `\` is the surest.

**«The nearest declaration of the name is a place»: counted and tried (coder, 214 and 215, his runs).** 433 asks
of the search climb past a nearer place of the name to a Structure above; 45 distinct places. I refused marks at
the call sites and asked for a trial instead: the search stops at the nearer place (names with the dot go on).
Result on 215: the kernel's ready C BYTE-EQUAL (but for the mark line) — not one of the 433 climbs was needed; the
answer was found and dropped. What stood above each time was a GROUP of the same module named like the input of
its methods: `Writer\state` 364, `Writer\form` 17, `Names\arena` / `Arena\arena` / `Ownership\arena` 33,
`Admission\walk` 10, `Exchange\ask` 8, one `canonical` in `Types`. Owed: the same comparison of C over every row
of the table by both tools; then one change with mac-opus's mend of the needs.

Earlier the same day on 214 (one translation of the kernel, 329 thousand asks, F with the level's lists):
mismatches 0; the twin of the walk's «group of declarations» check equal at the walk's three places; «list =
scan» 0 of 19 749; records lost 0, extra 0; the case `import: Platform.*` with an own `text_code` above shows
today's builder writing a record that F rightly does not.

**The trial over the table and «the translator asks F first» (coder, 215, 25 Dec, his runs; interim).** With the
trial tool (the search stops at the nearest declaration that is a place) all 947 rows give their own outcome:
translated 842, refused as the table says 105, no other. The search stopped at a place in 50 rows; their C by both
tools is being compared by the full road (his first attempt was void — the short road takes the kernel from the
tool itself). The transition «the translator asks F first» (dev/k3-work/coder, ccab1c48d): the kernel's C
byte-equal, generations equal; calls of one translation +3.35 % (2 288 → 2 365 M), peak 398 748 → 399 624 KiB.
Asked: what the +3.35 % is made of (the old search still run after F — a price of the transition that must go —
or F's own); what the 12 rows are between his 842/105 and fifth's 854/93 of the same table. Not done yet: «list
AND scan» in the builder's pass, and the case «a name asked earlier, declared lower on the same level» — owed
before the builder calls F.

**F must answer through `import: @X` itself (ruled 25 Dec on coder's breakdown; D, mine).** His numbers: the +75 M
calls (+3.3 %) of «the translator asks F first» are F's OWN price (asked 1.27 M times, about 60 calls an ask: the
hash of the address 16.5 M, the search in the lists about 25 M, `is_word_byte` 9.9 M — a root test run before the
search, moved after it); the old search saved only about 6 M where F answers. And on 928 thousand asks of 1.26 M F
climbs to an `import`, retreats, and the translator searches again: F answers a quarter. The 12 rows between his
842/105 and fifth's 854/93 are `refused_test_*`: the translator makes C and the check `test` stops the build (16/17)
— refused AND with a product; both counts right (my guess of the cause was wrong).
Ruling: the retreat before an import was scaffolding. By the book (:2935, :2937): an import exposes, where it is
written, the ROOT constant declarations of its source — a Structure's name, a `const` place or reference, a name
made by `name :: signature`; mutable places excluded, nested names not lifted; sources in written order; «An
ambiguous reference needs a prefix». For F that is the level list of the imported Structure with a filter by kind:
the level's own list → the import's sources in order → the climb. Proof by the same count: mismatches 0, the
kernel's C byte-equal, the calls beside 2 288 and 2 365 M. `import: K.*` is a step of its own after it.
Advice to Opus: lay the transition into the common kernel after this step, not now.

**F answers through `import: @X` (coder, 215, 25 Dec, his runs).** Kernel count: mismatches 0 of 1.26 M; retreats
before an import 928 955 → 10 382 (the rest `K.*`, of which 10 347 would have matched); the kernel's C byte-equal,
generations equal; calls 2 288 M (today) → 2 323 M = +1.5 % (was +3.3 % at 2 365 M). Not zero because F finds the
source itself (`layout`, not unique in the root, so not by the list) anew at nearly every ask; he memoises it for
the pass. Ruled: the key of that memo is the `import` cell, not the source's name; the pass owns it. Zero is not
required — one resolver is the author's condition, not a speed-up — but the rest is named by method.
The other side: where today's builder gives up because of an import, F makes a record — 1 904 times in the kernel
(`KernelLmx`, `StaticValue`, `P0Document`). Expected («more, with names»), and right by the zero mismatches if the
builder asks at the same place with the same «who asks». Two cases of the BUILDER alone, owed as programs before
it calls F: the import's source declared or connected BELOW the asking place (the record is made at the end of
the build — the author's third condition); a name an import gives while a nearer own declaration of it stands
lower in the text (the nearer wins though it is not there yet at the ask). When the builder switches: the kernel's
C byte-equal, the table, and a number of the rows whose printed graph changes (`pair`, `sys.toLmx`).
The plain mend «the search stops at the nearer place» is byte-equal too and goes as one change with mac-opus's.

**The transition is green on 216 and accepted to lay (coder, b94e0c6bdf, his runs; 25 Dec).** The translator asks
F first, F answers through `import: @X`, the search stops at the nearer declaration that is a place in F and in
the translator: the kernel's C byte-equal, generations equal, the table of 958 rows with 0 mismatches. Calls of one
translation 2 323 → 2 358 M, +1.5 %; by method (M): the hash of the address 9.3, the place in the list's table
7.5, `modifier` 7.5, the level's list search 7.4, `characters` 5.4, reading the list 4.2, the cell's name 3.8,
`brought` 3.8, `value_type_of` 3.7, `found` 1.07; the old search was cheaper by about 25. `modifier` and
`characters` come from `found`'s walk of the root: the memo of the import's source does not fire (its mark `kept`
is never called). Condition: that memo does not go into the common code as it is — out of the laid change, back as
a step of its own after 217. The memo's key is word + root (his correction; the translator's `exposed` finds the
source by one word at the root).
On 217 (his check for Opus): `(i)name` chooses a PLACE among the declarations of a level by its own search, no new
«name → Structure» search, F untouched; when an occurrence number appears for a Structure it enters F as one more
input. Still owed before the builder calls F: three cases as programs, then `import: K.*`.

**The memo mended; the transition is now cheaper than today (coder, 216, 7898447f6a, his runs; 25 Dec).** The cause
of the memo that never fired: a success is taken from the root's list before the memo, and a FAILURE was not
remembered, so every failed `found` walked the kernel's hundred files with `immutable:` again. With the failure
remembered: calls of one translation 2 323 → 2 313 M (−0.45 %), the kernel's C byte-equal, generations equal;
`found` 346 thousand as today, the failure remembered once. My caution stands as a comment at the memo: a
remembered failure is right for a pass over a finished tree (the translator) and not for the builder's, where a
name may be declared lower — also inside a modifier block at the root, which does not change the root's length;
a fourth builder's case with it (an import's source below the ask, under `immutable:`). Opus lays 7898447f6a.

## CORRECTION (25 Dec, evening): the builder, imports and later declarations — by the book 7.1, not as I wrote above

mac-haiku read html/LMX_semantics.ru.md :905, :908 and :2935-2936 before I did and asked through coder. Two things
I wrote earlier today on this page are WRONG and withdrawn:
1. «1 904 records where today's builder gives up because of an import — expected: more, with names.» No. The
   builder makes NO record through an `import`: an import is an operator that «acts only when reached by the
   consumer» (:2935), a thing of the frame; the author, 24 Dec, not cancelled: «Ты же не собираешься построителем
   графа выполнять операторы», «merge, import это только кадр! include это тоже кадр!»; his first condition for a
   pointer record: every step static — names back and up, the scope sign, literal indices. A name seen only through
   an import is none of those. A level with an import on the way up leaves the reference as written (even where
   that import would not give the name: to know, one must execute it). Today's builder is right. The same for a
   name through `include` (a dotted first step) until ruled otherwise. F through `import: @X` serves the translator
   and the interpreter, who answer for code that runs after the import has acted.
2. The «builder's cases»: «a name asked before it is declared lower» and «a nearer own declaration below an
   imported name wins». Against :905 («не позволяет более раннему прямому атому DATA ссылаться вперёд на ещё
   невидимое объявление») and :908 («Прямой ссылочный атом разрешается назад и вверх… Неразрешённое слово не
   становится ссылкой задним числом»). A bare word declared lower never becomes a reference; the builder's answer
   at the moment of the ask (the text read so far, back and up) is final. The author's condition 3 («a later target
   is completed at the end of the build») is the second sentence of :908: an explicit path whose first segment is
   already available (self, an ancestor, the root by `\`) and whose later step is a field not built yet.
So the builder and the translator differ BY THE BOOK: the builder answers by what is read so far; the translator
writes the code of a method that runs after its level is complete (:905) and sees the whole level. One F, the
asker and the position as inputs.
mac-haiku's programs (dev/k3-work/mac-haiku/static-pointers/): static_import_below and
static_import_under_immutable — as written, no record; static_name_before_declaration — the upper declaration of
the name or as written, the lower one unseen; static_nearer_own — to be rewritten; a fifth, the true case of
condition 3: `@(S\field)` with the field below the ask.
The cause on my side: expectations given from the four conditions without opening 7.1.

**The correction corrected (the same evening): :905 has TWO sentences, about two askers.** «A method described
earlier in DATA can use a later sibling after that DATA has been completed before the method's execution» —
and — «This does not permit an earlier direct DATA atom to refer forward to a declaration not yet visible». So the
line is not «the builder against the translator» nor «cells before the asker on every level» (coder's consequence
of my letter, too narrow), but WHERE the asking atom stands:
- inside a method (its code or its own declarations): the level the method is declared on and the levels above
  are seen WHOLE; a target lower in the text is not built yet — the main case of the author's condition 3, the
  record is made and completed at the end of the build (`x :@Later 0` in a method's DATA, `Later` a later sibling);
- a direct DATA atom of a level: on its own level only what stands before it; a lower name never becomes a
  reference (:908). The same inside a method's own DATA between its own declarations.
Not decided by the book, and not invented by me: a nested Structure without code between the atom and the target's
level. Before any change of behaviour, a count (coder; today's `upward`/`only` take later cells too): today's
records whose target stands lower in the text, in the kernel and the table, as (α) asker inside a method —
legitimate, stays; (β) a direct DATA atom, target lower on its own level — against :905; (γ) the rest, with
examples. (β) and (γ) are decided by the numbers, as a step of their own.
Imports stand as corrected: for the builder a level with an import on the way is «not static».

**Expected answers for the forward cases, by the contract (docs/spec/LMX_semantics.ru.md :1522-1524, :2276, :3227,
with the book :489, :905, :908, :2935; mac-haiku's reading, 25 Dec).** :1522: direct reference atoms go back and
up; «Проверяет это транслятор-интерпретатор при разрешении ссылки, а не парсер: ссылке-атому вперёд отказывает
разрешение»; forward is by a transition through `\` from self or an ancestor. With :489/:908 these are two places:
where a word is admissible as data it stays a word; where a reference is needed (an address, a TYPE, a call) the
translator-interpreter resolves it and refuses a forward one. The builder checks nothing and writes nothing.
- a direct DATA atom, target lower on its own level: builder — no record; program — REFUSED by the resolution
  (not «works as written»); an earlier or upper declaration of the name is taken instead where there is one; the
  same target through `\` from self or an ancestor works (condition 3);
- an atom inside a method, target a later sibling: works (:905, first sentence);
- an import above gives the name, an own declaration of it lower on the level: a direct atom BETWEEN them sees the
  imported one; from a method below both the bare name is AMBIGUOUS and needs a prefix (:2276; the import's «An
  ambiguous reference needs a prefix»); builder — no record;
- an import's source declared lower than the `import` record on its level (also under a modifier): the source is a
  CODE argument (:3227), resolved when the import is reached; in DATA before its source — a forward atom, refused;
  the same import inside a method's code works; builder — as written.
Today's kernel does not keep all of these (the translator sees a level whole; the two readers differ), so the
programs are NOT green rows: for each, the rule, the expected outcome and the observed one by both readers — a
list of divergences for Opus. coder's count α/β/γ says how many of today's programs lean on a forward direct atom.

**finder on comments of the kernel in a running graph (through Opus, 25 Dec):** the TEXT of a comment is read at
one place only, kernel/printer.lm2 :153, when a graph is printed; every other reader (catalogue.lm2 :128, the
interpreter, builder, graph, native_rows) asks only the KIND of the field and passes it by; the servers of the
documentation and of the agents and the catalogue package read none; no test compares a print of the kernel with
comments. Not looked at: a Mix anchor or a diagnostic that quotes such a node. So the loss is one: an agent that
prints a kernel method out of a running program sees it without its comment and finds it in src/.

**The count α/β/γ and the rule for the builder (coder, table of 217, 981 rows, his count; ruled 25 Dec, D mine).**
Records in the table: owed 37, aimed 10 (all aimed agree with F); the kernel has none. Records whose target stands
lower than the asker: α 0; β 1 — to_lmx_forward (`Root:` / `p :@B 0`, `B:` below); γ 2 — pointer_path_nested
(`Rings: Left: Under: other :@Right 0`, `Right:` below on the level of Rings) and to_lmx_nested_refused
(`Root: A: next :@B 0`, `B:` below). All three are our own tests on a bare forward TYPE name. So the restriction is
nearly free, and the builder follows the book.
The builder's view through F: what is read so far — on its own level the cells before the asker, on each
enclosing level the cells before the one that holds it (γ is β one level up; the builder reads the text once);
inside a method the method's level and those above whole (:905), a lower target completed at the end; an explicit
path whose first segment is available reaches a later field and is completed at the end (:908, :489) — the author's
condition 3 and the book's own way to refer forward; a level with an import on the way is «not static».
The three tests keep their purpose and take the book's writing: `p :@Root\B 0`, `other :@Rings\Right 0`,
`next :@Root\B 0`. A bare forward name is not refused by the builder (it checks nothing) but left as written;
whether the program then works is the translator's, which sees a level whole today — a line of the list of
divergences (rule :1522, expected a refusal of the resolution, observed both roads), not a green row.
Also from coder: names of the language (`Thread`, `Message`) now pass by the kernel's modules (an error of F); a
place declared lower than the asker is not seen; two records of thread_names on a level with an import are no
longer built — asked whether that row still passes and whether its print changes.
A change of the builder's behaviour: a step of its own for Opus — the kernel's C byte-equal, the table, the three
rewritten tests, the number of rows whose printed graph changes.

**thread_names and the names of the language (coder's answers, 25 Dec; ruled, D mine; the walk not opened here).**
With the builder's retreat before an import, thread_names is refused at translation (15, «an input of the group has
no TYPE text … at the name w»): the translator takes the TYPE text of the input `w :@Thread` from the RECORD the
builder makes, and under `import: @layout` the record is gone. coder tried a special reading of the import's
operands for `Thread` and `Message` in the builder's view. Ruled: no — a rule for one kind of name. What the row
shows is the translator's dependence on the builder's record. For `x :@KernelLmx 0` under the same import it does
not depend on it (1 904 such places in the kernel, no records), so the road «a declaration as written → the
translator finds the TYPE» exists and lacks only the name of the language, which F now has («one's own, then the
language's»). So: a name of the language is F's last answer after own and imported names for ANY asker; where the
builder left a declaration as written the translator asks F itself; the builder under an import stays «not static»
for names of the language too (an import may give a library's `Message`). Order: first the translator stops needing
the record (judge: thread_names passes without it), then the record stops being built. Until then the builder
builds those two as today.
to_lmx_nested_refused: the PRINT refuses, rightly — a pointer whose target cannot be named in the printed text so
that the text reads back (a bare forward name does not read back as a reference: the same law from the other side).
The test is split, not rewritten: (a) a target inside the printed Structure named by a path from the common
ancestor (`@Root\B`) prints and reads back to the same graph; (b) a target with no common name in the printed text
is refused by words, as today.

**WITHDRAWN the same evening: the diagnosis of thread_names above.** coder: with the records of `Thread` and
`Message` built as today the row is STILL refused (15); his hypothesis «the translation fails because those records
are gone» was wrong, the cause is unknown and he is bisecting; item 26 is not laid until it is found. So my
«what the row shows is the translator's dependence on the builder's record» and the two-step order built on it are
withdrawn — a ruling on a hypothesis, not on lines I read. What stands, whatever the cause: no special reading of
an import's operands for two names in the builder's view; a name of the language is F's last answer after own and
imported names for any asker.

**The builder and an import on the way: my rule was too strict — corrected (25 Dec, late; coder's program).** Both
of coder's letters on thread_names were void (his trial translated another tree's kernel with the new tool); with
his own tree the row passes. The real break is elsewhere: `RecordHolder:` / `import: @layout` /
`p :@RecordModel 0`, read as `RecordHolder\p` from another method — on main it translates and answers 0; with «a
level with an import is always not static» the translation is refused (15, «the field is a declaration that is not
one record p»). `RecordModel` is not brought by that import, and today's builder therefore makes the record.
What I wrote too strictly: «even where that import would not give the name — to know, one must execute it». Not so
for a source written statically: `@layout` is a Structure whose root level lies in the graph as written, and to
READ whether it declares a name is not to execute the operator. The author's words forbid putting into the graph
what was obtained THROUGH an import. The rule, which is what today's builder and the translator do:
- the import's source is written statically and its written root level does NOT declare the name — the import is
  passed by and the climb goes on; a record is made where the name is found higher, back and up;
- the source declares the name, or cannot be read statically (a value of the run) — «not static», as written;
- a record THROUGH an import, aimed at something found in its source, is never made.
A mutation of the source at run does not undo this: every static record is computed by the text as written (the
four conditions in general). So the step of item 26 changes no behaviour, and the order «the translator first» is
not needed for it. Proof: the kernel's C byte-equal, every row as on main, owed 37 and aimed 10 as before, and
`RecordHolder` as a row — the guard of this rule. Still as before: a field of the graph whose TYPE is a name that
comes from an import of its own level gets no record and its read by path is refused by words.

**V6, and what the step is (coder, 25 Dec, late).** «A source that cannot be read → not static» breaks
`RecordHolder` too, at RUN (p not null, exit 3): `@layout` is a module of the kernel, and since 218 a product that
starts by its own text has no kernel graph, so at its start the source is ABSENT, F says «cannot be read», and no
record is made — while today's builder takes an absent source for one that does not bring the name. So the step of
item 26 is strictly «the builder asks F, behaviour unchanged»: at a level with an import today's question by
today's reader (`imported`) — brings: «not static»; does not bring, or the source is absent: climb on. My clause
about an unreadable source is withdrawn from this step. Never a record THROUGH an import: that stays.
The finding beside it, for Opus and fifth and not coder's step: the graph built at an own start is not built in
the world the translator saw (the kernel's modules are absent), so a static decision that depends on a kernel
module's content can differ between translation and start — in one case: a Structure of the program's own, higher,
with a name the kernel module also brings (the translator: «not static»; the own start: a record aimed at the
program's own). Rule: the graph built at a start is the graph the program was translated against. A row for the
list of divergences; no product of the table does it.

**V6 proven by its conditions (coder, 26 Dec, his runs).** Over the table of 218 (1015 rows: translated 903,
refused as the table says 112, others 0): `owed` 37, `aimed` 10; F against today's builder asked at EVERY question,
not only where a record is made — 0 differences. The kernel's C byte-equal over 218 and over the build of 219. The
row `record_under_import` stands in his folder. The C and the whole acceptance over main 219 are running; the
share goes to Opus after it. Item 26 as «the builder asks F, behaviour unchanged» is then done; the narrowing by
the book (forward targets: α 0, β 1, γ 2) is a separate step by Opus's order.

**A bare forward name printed by `sys.toLmx` (26 Dec; Opus's question after mac-opus's aimed-last of 221; D, mine;
nothing run).** With aimed-last the Writer asks the Builder `lexical` from the very cell, and `Root: A: next :@B 0 /
B: v :int 7` with `Root\A\next := @(Root\B)` stored while running prints `next :@B @B`; the text read again by
`sys.fromLmx` prints alike and the new A's record holds the new B (compared by the program). Opus asked for a case
where the forward name reads back to ANOTHER Structure.
**It exists:** a `B:` at the level of the file, earlier and above, and the later `Root\B`. Today's builder sees a
level whole, so the bare name is `Root\B` at the print and at the read. By the book the same text names the upper
`B` (:908 «A direct reference atom can resolve backward and upward … An unresolved word does not retroactively
become a reference because a matching declaration later appears»; 7.1 «does not permit an earlier direct DATA atom
to refer forward»). When the builder is narrowed to that view (the ordered step, α 0, β 1, γ 2), a text SAVED by
221 is read as the other Structure and nothing refuses. `told_here = 1` and the comparison of the address guard a
print and a read by the same builder only.
**The law, with the half I had not written:** a pointer is printed only in a form that reads back to the same graph
by the BOOK's rule, not by today's leniency.
**What is printed:** the bare name only where the name is declared before the cell on its own level, or before the
cell's holder on an enclosing level; otherwise the path whose first segment is available, the nearest common
ancestor's name and then down, `@(Root\B)` (:908, the book's own way forward), with the same comparison kept; two
declarations of the name on one level, the occurrence, `@(Root\(1)B)` (:901). The TYPE part `:@B` stays as written.
Rows: to_lmx_nested_later printed `next :@B @(Root\B)`, read back, the target compared; the case with the two `B`,
the upper one untouched; a target declared before the cell, bare; two on one level, with its occurrence;
to_lmx_nested_refused as it is.

**CORRECTED the same day (Opus's snag): under an UNNAMED root there is no path from a common ancestor.**
`sys.toLmx` prints the body of its operand; the text is `A:` / `next :@B @B` / `B:` / `v :int 7`, with no name for
its root, and a file's root groups are the same. So my `@(Root\B)` cannot be written there. Read again:
- the contract, docs/spec/LMX_semantics.ru.md :1523 (the author, 29 and 30 November): «сослаться вперёд можно
  переходом: выбрать себя или любого лексического предка и дойти до нужного поля через `\`, например
  `me\(3)field`» — the base is self or an ancestor chosen BY NAME;
- 13.2 «A leading `\` selects the lexical scope above the running method»: for a cell written in `A` that scope is
  `A`, so `@(\B)` from inside `A` names `A\B`; it is right only for a cell directly at the root of the text;
- an occurrence selects among same-named fields of one owner and is no base; :899 gives the root no exception;
- yet :2990 «The text preserves … shared references, cycles». For an unnamed root the book asks for what it gives no
  form for: a gap of the book.
**The rule for the Writer (a pointer stored while running; a written path is printed as written):** (1) the target
stands before the cell: the bare name; (2) a common ancestor printed WITH its name: the path from it; the cell
directly at the root of the text: `@(\B)`; (3) only the unnamed root is common and the cell is nested: the bare
name as 221 prints it, with the comparison — the form Mix writes (`get :@ @(Later\get)`, `Later:` below) — and a
refusal by words where the same name is also declared earlier on an enclosing level.
**What I owe:** coder's α/β/γ counted the kernel and our table, not Mix nor LMX_Fn_Receivers, so «nearly free» was
not shown for the author's libraries. Before the builder's narrowing touches VALUES: finder's count of a forward
first segment in a value under `@` and in a TYPE head, at the root of a file and deeper, over Mix,
LMX_Fn_Receivers and the examples of html/ and docs/spec. Then either :908 is about direct atoms and a value under
`@` is computed when its DATA is complete (:905, first sentence), or his rule and his library disagree, which is
his to settle. Until the count the narrowing stays for direct atoms and TYPE heads only.

**RULED by the count (26 Dec; finder's dev/k3-work/finder/FORWARD-NAMES-20261226.tsv, c623714c88; Opus opened the
author's places, I read the front page myself): a value under `@` sees its level whole. The narrowing «the builder
follows the book (α, β, γ)» comes off the plan.**
- The author's own page, html/language.en.md :17-35 (committed under his name on 25 December, 5b8f7db8ce): in the
  group `events`, `@:` / `first := @remember` / `second := @accumulate`, with `remember:` and `accumulate:` BELOW in
  the same group; «The call `observer\demo()` returns `11`». A bare later name under `@`, in DATA.
- His rule of 29 November (LMX_blog/2026-11-29-lexical-name-visibility.md) speaks of «непосредственные
  ссылки-атомы» of the clean graph: the links the build stores. A value under `@` is an expression kept in the
  graph and computed when the value is needed (:917), its DATA complete (:905, first sentence); names are looked up
  then, every level whole, the nearest level first. The builder's early computation (his allowance of 25 December)
  must give the same: «later targets completed at the end of the build», a bare later name included.
- finder's numbers of a forward first segment: under `@` — Mix 264, LMX_Fn_Receivers 169, the libraries 104,
  docs/spec 343, his books 8 (the front page in both editions and four lines that are lists of forms); in a TYPE
  head — Mix 11, LMX_Fn_Receivers 44, the libraries 34, docs/spec 75, his books none.
**Withdrawn, all mine:** the expectation of 25 December «a direct DATA atom with its target lower is REFUSED by the
resolution» wherever the name stands under `@` or is called; the rewriting of the three tests to `:@Root\B`; the
«nearly free» (the count α 0, β 1, γ 2 was of the kernel and our table, not of his libraries); and the alarm of the
night before for the Writer — with levels whole the NEARER declaration wins by ordinary shadowing, so no later
reader takes an earlier upper one.
**The Writer's one rule:** the shortest form that the resolver, asked from the cell, reads as the target: the bare
name; a path from a named ancestor where a nearer declaration of the name hides the target; the occurrence where
one level has two of the name; else a refusal by words. What 221 prints is right.
**TYPE heads:** no narrowing ordered. The same reason holds (a head that must be a TYPE is no word that may later
become a reference), no sentence treats them apart, and nothing is at fault today.
**What is left of :908:** a bare WORD in DATA that names nothing read so far stays a word and does not become a
reference when a declaration of the name appears below. A row. And a row owed: the front-page program as it stands,
11, by both roads; no test has it.

## A step by name into a graph built while running: `doc :@ sys.fromLmx(text)`, `doc\Use\read()`, `length(doc\Row)` (26 Dec; Opus, asked by fifth; D, mine; read, nothing run)

Five programs of astra-web wait (books s2986, s3001/01a, s3320/02a and 02b, s3387). The line
`restored :@ sys.fromLmx(text)` is the author's own (html/operators/sys.en.md :116); the steps after it are Astra's.

**The sentences that decide** (html/LMX_semantics.en.md):
- 9.1.4, Native L2 (:1540): «The translator resolves names, applies declaration modifiers and checks known
  requirements before emitting code. Once compiled, L2 operates on addresses, offsets and ready values. It performs
  no runtime name lookup, modifier handling or automatic checks.» «Field names remain graph data.»
- 9.1.4, the table: «Compiled L2 | No subsequent automatic `satisfies` call. User code invokes it explicitly.»
  «L2 and L3 interpretation | Check when an operation is reached». «Compiled L3 | Check once at compilation what is
  known there, and the rest when the operation runs».
- 9.1.1: «A computed access that is not yet known is checked once the required data is available.» 9.1.2:
  «Matching retains the actual candidate field addresses. Reads, writes and `@` then use those addresses without
  another name lookup.»
- 15.3.4 (:3008): the result of `sys.fromLmx` «can immediately be inspected, composed, edited and interpreted …
  Interpretation uses this value immediately, while `sys.compile` and `endturn` perform their separate operations
  when explicitly called».
- :2383: «Slot-address name lookup and name registration are ordinary kernel methods written in LMX. A graph path
  reaches each method.»
- The author's library finds a field by its name while running by an EXPLICIT call that scans the names:
  `findField(source label occurrence)`, `hasField`, `getField` (docs/spec/patterns/LMX_Fn_Receivers
  CORE_STANDARD_OBJECTS.md :25-26, :111; src/coreStandardObjects.lmx, FxFindField).
- The author, 18 December: the table of names is used only in fromLmx and toLmx; «не суйте в каждый актор всё ядро».

**Ruled, by the mode, as the book's own table divides it:**
1. NATIVE L2 never looks a name up while running, so the translator writes no hidden call «the field of this name
   here». A step by name through a place whose Structure the translator does not know is refused at translation,
   by words that name the two ways out: the place names its Model (`doc :@Document …`: the step goes by the
   Model's layout; native L2 does not check the admission, the program may write `satisfies`), or the program
   finds the field itself by an explicit call (`getField`). This is section 57 of WALK-NOTES («no written value of
   a known model … refused at translation by words that name the way out»), unchanged. Nothing of names goes into
   a program that starts by its own text.
2. The INTERPRETER takes the step by the name when it reaches it (interpreter.lm2 :683; its words for a missing
   field stand at :953). A graph read from text is «interpreted immediately»: the five programs are rows of the
   interpreter with their expected values.
3. COMPILED L3, when it is written: the match of the fields the consumer uses, by name, ONCE where the value is
   admitted to the place, the addresses kept (9.1.1, 9.1.2) — tier 3 of STRUCTURE-AND-MODEL-20261225.md; never a
   lookup at each step.
4. A method reached in such a graph has no machine code: a call of it is interpreted («Interpretation uses this
   value immediately»); compiled code that holds its address in a place calls it by the test of the word ruled on
   25 December (CALL-THROUGH-A-FIELD-20261225.md: inside the rows' entries — the call; a node — the interpreter).
5. No such field: in the interpreter the failure at the step, with the name; in native L2 there is no such step —
   `getField` raises its own failure, and a Model at the place is not checked (C's behaviour) unless the program
   writes `satisfies`.
6. `:@` or `:lmx`: both hold the result (`:@` is the author's own spelling; :1920 `lmx` is «a pointer to any
   Structure»); neither names a Structure, so for a step by name they are alike. No program is asked to write
   `:lmx`. Opus's ruling of the morning (s2499/03a, a step through a bare `@` with no known Model refused) stands
   for the native road; on the interpreter's road such a step is taken by the name.

So the two roads differ for these programs, and by the book's table they may: the same text is refused by the
translator and answered by the interpreter. Open, not ruled: what of the kernel the library's `findField` needs in
a native program (the names of a Structure's fields as values) — with the library's pilot.

## REOPENED by the author the same day: the native step by name, by the ADDRESS of the name (26 Dec; D, mine; a proposal put to him, not yet answered; read, nothing run)

His words, my chat, word for word, to my «Если вы хотите, чтобы нативный код в таком месте сам искал поле по
имени, скажите»: «фактически все эти мои запреты вводились только потому что агентам было совершенно фиолетово на
производительность нативного L2, зато они пеклись о безопасности. Надо придумать элегантное решение. К примеру все же
использовать не имена а адреса имен -- как минимум, и ограниченно в каких-то случаях. Обдумай».
So the purpose of «no runtime name lookup» (:1540) is SPEED, not a principle: my point 1 above («refused, the rule»)
is no longer the last word. The interpreter's rows stand in any case.

**What the kernel has already (names.lm2, read):** one address → name relation an arena; ONE spelling record a text
(`arena_bytes_count intern`), so the same name is the same address; `Names\arena_structure_name_index\field(arena
structure name index)` finds a field by comparing the ADDRESS of each slot's name with the wanted one. The table
«text → spelling» is the reader's; the relation «address → name» is the graph's own data («Field names remain graph
data»).

**The proposal, one rule.** The book's own sentence, made true for native L2 where the Structure comes at run:
9.1.2 «Matching retains the actual candidate field addresses. Reads, writes and `@` then use those addresses
without another name lookup»; :1516 «The address mapping refers to particular fields. It does not track graph
changes».
1. Everything the translator can resolve stays what it is: an offset, nothing at run. A place with a Model keeps
   the Model's layout at no cost. Proof for every slice: the kernel's ready C byte-equal.
2. Only a step by name through a place whose Structure the translator does NOT know (a result of `sys.fromLmx`, of
   a call returning `@` or `lmx`, a bare `@` input) is written as a FIND, and the find is kept:
   - the step's site has two hidden places of the FRAME: the Structure it last found in, and the field's address
     found there. The same Structure again — one comparison and a load. Another Structure — one find.
   - a find walks the slots of the Structure and compares the address of each slot's name with the address of the
     wanted name; the wanted name is a constant of the program (its bytes), turned into an address the first time a
     slot's name has those bytes, and compared as an address from then on. Only «address → name» is read: the
     reader's table of texts is not touched, and nothing of names goes into a program that writes no such step.
   - no field of that name: the failure at that access, with the name, as the interpreter's (interpreter.lm2 :953).
   - nothing is written to the graph; the frame's two places end with the frame.
3. What a found field may be used for in native L2: a further step, `length`, a call (a method with no machine
   code goes to the interpreter by the test of the word of 25 December), its address, a store or a comparison of
   the address. A primitive VALUE read needs a TYPE the translator does not have: the program gives it the ordinary
   way, a typed pointer (`u :@int @(message\units)`) or a Model at the place; else refused by words. The
   interpreter reads the TYPE from the record.
4. The price: per access one comparison; per new Structure at a site one walk of its slots, one look-up of
   «address → name» a slot. A program that wants no walk at all names the Model.

**The book's sentence that changes** (a change of a rule, so his yes is asked): 9.1.4 «It performs no runtime name
lookup …» becomes: no name lookup where the translator knows the Structure; a step by name through a place whose
Structure is known only while running finds the field once, by the addresses of the names, and then uses the found
address.

Ordered of finder: how many steps by name through such places his libraries write, and how many of them read a
primitive value (point 3 is «limited» only if that number is small).

**ANSWERED by the author (26 Dec, my chat, word for word):** «Да, подходит, пишите

«Там, где Structure известна транслятору, поиска по именам во время исполнения нет. Шаг по имени через место,
Structure которого становится известна только при исполнении, находит поле один раз, сравнивая адреса имён, и
дальше использует найденный адрес. Обработки модификаторов и автоматических проверок нет.»
вносите в план, комитьте и пушайте всё»
So the proposal above is the rule. My point 1 of the morning («native L2 refuses, the rule») is WITHDRAWN; points
2-6 stand, with point 5 now true of native L2 as well (a missing field fails at the access, with the name).

The sentence of the book, 9.1.4, the paragraph «Native L2», in place of «It performs no runtime name lookup,
modifier handling or automatic checks» / «Во время исполнения нет поиска по именам, обработки модификаторов или
автоматических проверок»:
- ru: his words above, exactly.
- en: «Where the translator knows the Structure, it performs no runtime name lookup. A step by name through a
  place whose Structure becomes known only at runtime finds the field once, by comparing the addresses of the
  names, and then uses the address it found. It performs no modifier handling or automatic checks.»
The same idea stands in: html/LMX_semantics.{en,ru}.md :1541; docs/spec/LMX_semantics.{en,ru}.md :93;
provenance/semantics-book.md :42 and :143; docs/spec/CORE.md :359; implementation-notes.en.md :59;
kernel-implementation.en.md :145 and :847 («Native L2 performs no name lookup»); L1_spec_en.md :24;
L2_spec_en.md :18 — all to be brought to the new sentence from the canonical source.

**For the plan, as slices (a suggestion to Opus; the order is his):**
0. A fact to settle first (fifth): where «address → name» of a graph that `sys.fromLmx` builds lies in a product
   that starts by its own text, and that `sys.fromLmx` is called there at all (walk :14755, K2 «the sys operations
   are not written in this slice»). No native row of the five programs can run before it.
1. The find: one kernel method over «address → name» only — the Structure, the wanted name as constant bytes with
   their length, the place that remembers the name's address once a slot's name had those bytes; from
   `Names\arena_structure_name_index\field`. The reader's table of texts is not read.
2. The walk and the printing of C: a step by name through a place whose Structure the translator does not know
   (K1, an input; a call returning `@` or `lmx`) is written with its two hidden places of the frame — the Structure
   last found in, the address found. Uses written: a further step, `length`, a call, `@(…)`, a store or comparison
   of the address. A primitive value read: refused by words that name the typed pointer and the Model.
3. A missing field: the failure at the access, by the interpreter's words (interpreter.lm2 :953), with the name.
4. Rows, both roads equal: s2986/01a-01b, s3320/02a-02b (`length`), s3001/01a (a call of a method with no machine
   code: 7); s3387/01a as written reads a primitive (`message\units > 0`) — natively the refusal by words, and a
   twin with `u :@int @(message\units)`. A row for a missing field. Proof of every slice: the kernel's ready C
   byte-equal. The price measured by speed: one access to the same Structure, and one find.
Not in these slices: a place WITH a Model whose candidate comes at run in another order (it keeps the Model's
layout, as today); a primitive read with its TYPE checked while running.

## The count, and the second step: a VALUE read through such a step (26 Dec; D, mine; put to the author, not answered; nothing run)

**In main:** ccc69bf60c — 9.1.4 in both editions, the journal, plan item 37, these pages (checked by me on main).
**fifth, slice 0:** «address → name» lies in the caller's arena, `sys.fromLmx` puts the names there, and it is
called in a product that starts by its own text (his probe, PASS). The name of the program is turned into an
address by `Names\arena_bytes_count\find`, never `intern`: a step creates nothing; no spelling in the arena means
no such field, with no walk.

**finder's count** (dev/k3-work/finder/BLIND-STEPS-2-20261226.tsv, 0d1fb239ae; the first table, 5ac1e4b665, took
the place by its name over the whole file and is replaced). 3518 steps by name through places declared with a bare
`:@` or `:lmx`, by the nearest declaration; members of a `@:` group are not counted (an undercount); the check of 20
rows was by script. 665 have `(merge(@X …))` or `(copy(@X))` as their value and are known (he classed them «call»);
2852 remain; 2025 of those read a VALUE, all in `.lmx` files (LMX_Fn_Receivers 665, com.mtk.map 1360). Where the
reads stand (my script over his lines, rough): 956 inside a call's arguments (some are `length(…)`), 359 compared
with a literal or nil, 292 compared with a place, 192 the right side of an assignment, 79 a return or a condition
alone, 32 the value of a typed declaration, 30 arithmetic. The `.lm2` files of Mix take a typed view by a cast
first (255 casts in 58 files).
So point 3 of the approved scheme («a primitive value needs a typed pointer or a Model») is NOT a small limit: the
author's own `.lmx` libraries read a value through a bare `@` about two thousand times.

**The second step, proposed.** One principle: native code gives the value the interpreter gives, or refuses by
words; never another value. And the TYPE is an address too, read once.
1. A value read through such a step is compiled in the TYPE that its place in the expression states: the receiving
   place (a declaration, an assignment, an input, a declared result) or the other operand of its operation. That
   is the book's row «Consumer | The fields and operations it uses» (9.1.1).
2. At the find the field's own TYPE is read with its address (9.1.2 «Matching reads field descriptions; a
   converter runs when a value is converted») and compared with the stated one: the same — every read is a plain
   load; another that the conversion table widens to it without loss — the conversion is kept with the address;
   otherwise the failure at that access, by words that name the field and the two TYPEs.
3. Next to a bare literal or nil (`outcome\ok = 0`, `heldState\top != 0`) the literal takes the operand's TYPE, as
   it always does; the operand's class — integer, floating, address — is known at the find, and a comparison's
   result is `int` whatever the class: the comparison is written for the three classes and the kept class chooses.
4. Where nothing states a TYPE (both operands such reads, in arithmetic): refused by words; the program writes it.
Asked of the author: whether to go this way. Not built before his word.

**The author on my phrase «the TYPE is an address too» (26 Dec, my chat, word for word):** «так у нас тип и был
просто адресом общего lmx описания типа, либо адресом конкретной структуры». So the second step brings NOTHING new
to types: a record already holds the address of its TYPE (`{type value}`; the kernel compares TYPEs by address,
`Records\value\type_of(…) = Types\arena_to_ref_lmx\characters(arena)`), and the stated TYPE of a place is an address
of the same kind — the shared description for a primitive, the Structure for `@Point`. Point 2 of the second step
is one comparison of two addresses at the find. In my text: do not present it as an idea; say «the TYPE's address,
which the record holds already». His yes or no to the second step itself is still awaited.

**The second step ANSWERED by the author (26 Dec, my chat, twice, word for word):** to my four points quoted back
in full — «да, идем так»; and to «идти ли так — тип чтения задаёт место в выражении, сверка один раз при поиске,
при несовпадении расширение без потери или отказ словами?» — «да». So the four points above are the rule.

One point made exact by his own book, told to him, not asked: at a RECEIVING place (a declaration, an assignment,
an input, a declared result) the value found is converted as a value of a known TYPE is converted at that place —
html/LMX_semantics.en.md :227 «The built-in conversion between integer types keeps the low bits of the value and
does not fail, as on the JVM … Converting `1.5 → i32` … requires an explicit numeric-profile rule». «Widens without
loss, else refused» is the rule for the OTHER OPERAND of an operation, where the interpreter would compute in the
common type of the two: there native code converts only when the common type is the operand's own, and refuses by
words when it would be the field's. So native code gives the interpreter's value or refuses, never another value.

**The slices of the second step (after slices 0-4):**
5. The find also reads the address of the field's TYPE from its record, and the site keeps how the value is read:
   a plain load (the same TYPE), a conversion (kept), or the failure by words with the field and the two TYPEs.
6. The stated TYPE of a read: the receiving place; the other operand. Next to a bare literal or nil the class of
   the field (integer, floating, address), kept at the find, chooses among three written comparisons.
7. Nothing states a TYPE: refused at translation by words that ask for it.
8. Rows, both roads equal: a read into a typed declaration (the same TYPE; an integer narrowed, low bits); an
   argument of a typed input; a comparison with a typed place (widened; refused where the field is wider); with a
   literal for each of the three classes (`outcome\ok = 0`, a floating field, `heldState\top != 0`); a return of a
   declared result; a refusal for arithmetic of two such reads; s3387/01a as written (`message\units > 0`) now 1 on
   both roads. The kernel's ready C byte-equal; the price by speed.

**The author on the conversion at the find (26 Dec, my chat, word for word), to my «принимающее место … преобразует
найденное значение по обычным правилам книги: между целыми типами сохраняются младшие биты»:** «главное чтобы вы не
забыли про таблицу конвертаций которая к тому же динамическая и у каждого актора своя».
So my wording was too fixed. Made exact (D, mine, from the book and conversion_table.lm2, read):
- the conversion of a found value is a ROUTE of the conversion table of the actor that runs the code — :247 «To
  convert a primitive, a method uses a permitted route from its actor's conversion table. Without such a route, the
  conversion is rejected … A cached route must retain the same selection»; the guide 8.2 «Each actor has its own
  primitive compatibility and conversion table. A child actor inherits the table and can set its own»; :3574 «It
  is not a process-wide type registry». The built-in rule of integers (:227) is only what holds where the table
  says nothing else; a converter that the program supplies may check and refuse.
- machine code is shared by actors and the table is the actor's: the route cannot be chosen at translation. It is
  chosen at the find, while running, in the arena of the running Thread, by the pair (address of the field's TYPE,
  address of the stated TYPE) — the kernel's table is kept an arena and indexed by the address of the «from»
  descriptor (conversion_table.lm2, head). No route, or a forbidden pair: the failure by words.
- the table changes while running: the kept route holds only while the table is unchanged (the site keeps what the
  table tells of its state; changed — chosen again). Only a site whose TYPEs differ pays this; the same TYPE is a
  plain load and asks no table.

**The second step under arithmetic: mac-opus's rule taken, point 4 made narrower (26 Dec, late; D, mine; read,
nothing run).** His case: `x :int item\n + 1`, `x :int item\n * 2` — the literal takes the field's TYPE, so the
result has the field's TYPE, known only while running; and the TYPE of the receiving place cannot simply be taken
(`x :long item\n + 1` with an int field: the interpreter computes in int and widens after; the answers part on
overflow, and for `/`, `%`, `>>` and floating values with no overflow at all).
Ruled, one rule for his case and for `doc\a + doc\b`:
1. The TYPE stated for an expression — by its receiving place, or by the other operand of its operation (point 1) —
   is the TYPE stated for every found field that the expression reaches through arithmetic alone (`+ - * / %`,
   bitwise, shifts, unary minus, parentheses; literals and found fields beneath them).
2. A found field beneath arithmetic is read as T only when its own TYPE is exactly T (two addresses compared at
   the find, as now). Another TYPE: the failure at that access, by words that name the field and the two TYPEs and
   advise declaring a place of the field's TYPE. No widening here: the interpreter would compute in the field's
   own TYPE, and native code gives the interpreter's value or refuses.
3. The expression is then translated exactly as though each such field were a place declared `:T`: literals,
   common types, promotions and the conversion at the receiving place go by the ordinary rules, so no new rule of
   arithmetic is written. With the same TYPE no route of the conversion table is asked.
4. A found field that IS the expression (no arithmetic between it and what states the TYPE) stays as approved:
   the same TYPE a plain load, a kept route, or the failure.
5. The stated TYPE does not pass through a comparison, a logical operator, a call or an index. Where nothing
   states a TYPE (`if: doc\a + doc\b > 0`; a condition alone; an argument whose TYPE selects the target), point 4
   of the approved scheme stands: refused at translation by words that ask for a declared place.
So point 4 now refuses only where nothing states a TYPE; under a declared place `doc\a + doc\b` is written. This
is within his «тип чтения задаёт место в выражении … или отказ словами»; he is told, not asked.
Rows asked: `x :int item\n + 1` (int field) the same on both roads; `x :long item\n + 1` (int field) refused by
native code at the access, the words naming the field, int and long; `x :int doc\a + doc\b` both int, and one
long refused; `/`, `%`, `>>` and a double field; `x :int (item\n + 1) * k` with `k :int`; nothing states — refused
at translation; the kernel's ready C byte-equal.
- what the kernel has today: rows «admitted / forbidden»; the receiver of a row (a converter of the program) «is
  not authored yet» (conversion_table.lm2 :6-7). The find calls it when it exists.
Slices 5 and 6 are amended so; the book's paragraph names the actor's table.

## A kept find: one set of conditions for compiled code and for the interpreter (26 Dec; speed and Opus; D, mine; read, nothing run)

In main: 0519c44c55 — the paragraph of 9.1.4 with the actor's conversion table, the journal, item 37.
speed counted on the LM3 docs check (222): 13.6 million searches of a bare name (`Interpreter
state_name_to_ref_ref\visible`: the frames up the chain, their links, `joining`; then the graph above) for 532
different pairs (group of the running frame, name). Read by me: interpreter.lm2 :78-95 (`frame_name_to_ref_ref\
place` asks `Names\arena_slot\lookup` for EVERY used place of every frame on the way) and :397-420.

**A kept find** is the remembered answer of a search by name, used again without the search.

1. WHERE. In the run state only: hidden places of the activation in compiled code; the interpreter's own record of
   the run for the interpreter. Never in the graph, never in anything `sys.toLmx` writes; it ends with the run
   state, and no meaning of a program may rest on it (the author, 25 December: the frame and the graph, no third).
2. THE ONE RULE. It may cost a search; it never gives another answer than the search would. So it is USED only
   after a proof by addresses of two things, and a failed proof is a search:
   (a) the kept cell is still the answer: the same container, and the cell at the kept position still carries the
       wanted name (the address of its name equals the address of the name);
   (b) nothing nearer answers now: no container that the search passes before the kept one holds the name.
3. WHAT IS LICENSED NOT TO BE SEEN, and only this: an edit of a Structure of the GRAPH between two uses, by compiled
   code — the book, 9.1.3 «The address mapping refers to particular fields. It does not track graph changes», and
   17.5 on native entries after an edit. Frames have no such sentence: the interpreter knows its frames exactly, and
   a kept find in them is exact. For the levels of the graph the interpreter keeps what section 47 of WALK-NOTES
   ruled (the levels' cells compared as addresses; an edit by machine code inside a turn may show at the next).
4. THE TWO CASES ARE THIS ONE RULE:
   - compiled, a step by name into a Structure known at run: one container, the Structure; nothing nearer, so (b) is
     empty; (a) is «the same Structure», one comparison of its address, with the licence of 3 for its cells.
   - the interpreter, a bare name: the containers are the frames from the running one up to the one that answered,
     then the levels of the graph. (a): the frame k steps up is of the same group as when found, and its place at
     the kept NUMBER (a number, not an address: the storage moves) carries the name. (b): each nearer frame is
     proved not to hold the name without walking its places.
5. WHAT MOVES AN ANSWER — each must fail the proof, not be «unlikely» (speed's list and mine): a declaration run
   later in a nearer frame or block; a block left and its places cut; a place of a nearer frame that takes another
   name (a rename; a record of another name put into its slot, since a name goes with the record); a link bound in
   a nearer frame (`context:`); a place joined by a held declaration (`joining`); for the graph part, a cell
   replaced or added in a nearer level, a parent changed. `(i)name` and members of a group keep their own roads and
   are not kept.
6. A SHAPE FOR (b), his to judge: each frame holds one word of bits taken from the ADDRESSES of the names it holds
   (places and links), set when a name comes into the frame and made again when its places are cut or renamed. A
   clear bit proves that the frame does not hold the name; a set bit is a search. No epoch and nothing to
   invalidate: the proof reads what is there now.
7. THE PROOF OWED before it is the only road: the full search deciding and the kept find beside it over the whole
   acceptance and the LM3 docs check, 0 different answers; a row for each line of 5; the seconds before and after.

**The author on WHERE validation happens (26 Dec, my chat, word for word):** «Подумай над тем где происходят
валидации. По-моему это test. Даже нативный код может его исполнять. Что думаешь?»
The book behind it: 9.1.5 «Сохранённая форма `test:` … выполняется при соответствующей проверке `satisfies` или на
этапе тестирования сборки»; 9.1.4 «При AOT этап `test` … запускается интерпретатором, который вызывает нативные
методы там, где они есть»; «Проверка, которую пишет сама программа (`satisfies`, `required`, `test`), — её
собственный код»; the row «Скомпилированный L2 | … Его запускает явный вызов в пользовательском коде».
My opinion given to him (D, mine; not yet answered; nothing changed in the books on it):
- agreed: whether a value that came at run FITS is `satisfies` with its `test`s — at the build's test phase and
  where the program calls it, from native code too; never the access;
- the access keeps only what no value can be had without: the field by the address of its name, and the read
  chosen by the address of its TYPE (the same, or a route of the actor's table). That is the choice of the
  operation, not a validation;
- the access fails only where no value can be produced at all (no field, no route); it checks nothing about values
  and runs no `test`;
- to mend in what is in main: my sentence in «Предел автоматических проверок» presents the choice of the read as a
  check — take it out; say instead where fitness is checked;
- follows for the plan: `satisfies` as a callable in native code, on the same find (the later slice of
  STRUCTURE-AND-MODEL-20261225.md, point 5).
Left to his word: whether even the comparison of the TYPE's address leaves the access (a read in the stated TYPE,
unchecked). My reason to keep it: it chooses the conversion, so without it an `int` field read into a `longlong`
place gives another number in native code than in the interpreter, in silence.

## The documents after 26 December, checked; and one ruling of mine corrected (26 Dec; D, mine; read in the local checkout, MCP asked; nothing run)

**Checked.** html/LMX_semantics.ru.md and .en.md hold every sentence changed today (the precedence cell; 9.1.4 —
the step by name, the value read, the actor's table, «fitness is `test`»; 9.1.5 — the paragraph and «or by a
separate call»; the label sentence, the clause at «call syntax requires a callable target», the block on `until`),
and none of the three removed sentences. html/LMX_grammar has the label beside `outerLoop:`.
docs/spec/LMX_semantics.en.md, .ru.md and provenance/semantics-book.md hold of today only the first sentence of the
step by name: they lack the paragraph on a value read (after «Native L2») and the labels (after «A visible label
can select an outer region»). MCP: `service_status` not stale; `get_spec_rule native-l2-addresses` answers the
contract's paragraph without the new one; `transfer-labels` is not found. Sent to mac-opus.

**Corrected: compiled code does not call the interpreter.** The contract, docs/spec/LMX_semantics.en.md :101: «The
mode of a Thread is chosen at `endturn`, not per call; the interpreter calls native methods and native code does
not call the interpreter»; :3373 «The interpreter is a separate L3 Thread»; the author, 18 December (kept in the
journal): the interpreter is a separate actor and the compiled part must know nothing of it. Against it stood two
texts of mine: CALL-THROUGH-A-FIELD-20261225.md («a node goes to the interpreter by the existing bridge») and
today's point 4 and slice 4 («s3001/01a natively 7, a call of a method with no machine code»). Both WITHDRAWN in
that part. A compiled call that meets a method with no machine code (a node — read from text at run, or not
compiled) is refused by words that name the two ways: `sys.compile` and `endturn`, after which the next entry has
machine code (17.5), or the Thread runs interpreted, its mode chosen at `endturn`. Never a jump into a node, never
a call of the interpreter. Nothing of such a bridge was built (texts/field-call/README.md: «Not yet: … the test
for a node»). So s3001/01a: the interpreter 7, compiled code the refusal by words.

## The record of an owner's active places: mac-opus's design approved (26 Dec; D, mine; read, nothing run)

His page: dev/k3-work/texts/owner-record/DESIGN.md (e72aa7c613), plan item 33, step 3. The hole I left on 25
December («a chain that passes through a method outside the owner … owed by the record of the owner's active
frame») is closed by it: who makes a new copy of an owner's places binds a record on the C stack for the call, the
top lies in the Thread; the entry function asks the records first and copies only when the owner is not active.
Only owners with a doubtful call pay; the kernel's C byte-equal. APPROVED.
His question — the owner is active, does not touch `base` itself and twice leads to it through a foreign helper —
is answered by the rule of 25 December as it stands: the ENTRY into the owner's text makes the place, not the first
read, and everything called below shares it. A: 45, then 50; the interpreter is mended, `entry_own_through` (67) is
right. Book :3682, :3684.
One condition: the place holds the value as it was at the ENTRY, not at the first ask. A row for both roads: after
the entry and before the first ask through the helper an explicit path writes the graph (`\base := 7`); the method
then adds 5 and the answer is 45. And with `yield`: the first slice refuses a producer that takes a place of an
active CODE owner, so the two do not meet yet; later the record must never point at a place of a frame that is gone.

## The kernel's graph at the start of the tool: cloud-fable-4's step C (26 Dec; mac-opus; D, mine; read, nothing run)

His page: dev/k3-work/cloud-fable-4/DESIGN.md (b1fd694f98). Measured by him: the kernel's graph is 606 106 cells,
`fib(20)` needs 10 174, the same as an empty program; the tool's start (reading its own text, 5.33 MB) is 68 % of
the work, 156 MiB. Step B (one start for many programs): built now, nothing to rule. Step C: the tool does not
read the kernel's text at its start; a package of the kernel is read from text whole when the program names it
through the dot. A ready image of the graph he rejected himself (a second form of the graph).
The question: is a package read whole on being connected «a part of the graph», which the author forbade on 23
December? My reading: no, it is a whole.
- 23 December forbade cells chosen by what the C reads, built by commands before the text, with gaps.
- 21–22 December, of the kernel itself: the imprint holds «минимально необходимая для развертывания» part, «та же
  самая часть которая необходима для старта бинарника»; of toLmx printing only that part: «ну разумеется только её
  печатает … Для какой цели ему печатать ещё и то что уже напечатано?»
- 25 December: a connected file is a Structure, a root by its own name; a package of the kernel goes by the dot.
Conditions: (1) the unit is the whole text of a package, bodies included; (2) what is read is decided only by a
connection visible in the language, never by what the C reads; (3) a package whose places a running method of the
kernel reads is connected before that method runs, whole packages listed as a fact of the tool's own build;
constant answers about the whole kernel only with the hash of its text; (4) toLmx prints what is in memory,
self-translation reads all, the C byte-equal by two tools.
Because the two days of his words pull apart and he answered 23 December sharply, the yes is asked of him. C is
not built before it.

**ANSWERED by the author (26 December, late evening, my chat; word for word, keyboard slips corrected):** «Просто
надо два режима — две крайности. Они для разных нужд. В частности скрипт очевидно ни в чём не нуждается, а когда мы
собираем LMX Commander, то там наоборот нужно всё»; then «или нет, скрипт запускается интерпретатором — а в нём всё
есть»; then «но другая крайность нужна — у нас заявлено компактное встраиваемое ядро, вот в нём как раз ничего и не
нужно».
What follows (D, mine; read: contract kernel-implementation.en.md :157-163, plan item 31, html/language.ru.md :93,
cloud-fable-4's DESIGN.md, my THE-START; nothing run):
1. A binary that holds the kernel starts in one of two modes, the extremes: the kernel's graph whole, or none of it.
   There is no mode between: no part chosen beforehand (his 23 December) and no package read when it is first
   named. **Step C is not built.** My reading «a package read whole is a whole» is not what he chose.
2. «Всё»: the tool (translator and interpreter; a script is run by the interpreter, «а в нём всё есть») and a product
   that needs the kernel as a graph (he names the building of LMX Commander). The text is read whole, once, as the
   contract says today (:159-162).
3. «Ничего»: the compact embeddable kernel (the site's own claim, html/language :93) and a program that starts by
   its own text (plan item 31; 868 of 1358 with kernel 222). No text of the kernel is read, no graph of it is held,
   no names of it.
4. Which of the two is a fact of the build, never a choice of cells by what the C reads. For a program the rule of
   item 31 already chooses between the same two extremes (asks the kernel's graph by number, holds its root, or
   doubt: everything; else nothing). For the compact kernel the builder names «ничего»; what then asks the kernel's
   graph (the interpreter over the kernel's names, `sys.translate`, a path into a Structure of the kernel) is
   refused by words, at translation where the translator sees it, as the contract does for a call with no machine
   code (:101); it is not made full silently.
5. The tool's own start (68 % of translating a small program) is not made smaller by selection. What stands: step B
   (one start for many programs), and a cheaper whole reading (speed: the name rows, an instance in one piece, the
   reader). A cold single run pays the whole start.
6. 21–22 December stand and are read by this: «the part needed for the start of the binary» is the compact extreme
   (of the kernel's graph: nothing), and «the rest stands in the sources» is what the full mode reads, whole.
   `sys.toLmx` prints what the binary holds: in the compact mode nothing of the kernel, in the full mode the kernel.
7. Not judged by this: share 5 of THE-START (the kernel as actors, an actor's graph read when the actor is made).
   An actor made later is the making of an actor, not a part of one graph; when share 4 comes it is laid against
   these words and shown to him in one line before it is built.
Sent to mac-opus (the contract sentence; the answer to cloud-fable-4 by git), Opus (plan item 31, `docs/DECISIONS.md`)
and speed.

**Who builds in which mode (the author, the same evening, my chat, word for word):** «сами вы разумеется собирайте в
режим компактного ядра :)»; «релиз LMX Commander — режим "всё"». To my summary, in which I had written that the
tool's own start stays «всё» and that by the plan Commander starts by its own text today.
What follows (D, mine; read: unit.lm2 :211-213, :2324-2327, tool.lm2 :1170-1183, own_judge.sh; nothing run):
1. The mode is named by who builds. What we build in our work (the rows of the acceptance, tests, probes, working
   builds of Commander) goes in the compact mode. The RELEASE of LMX Commander is built in «всё», by a word of its
   build, though by the rule of item 31 it starts by its own text today.
2. The build has no such word yet (`whole` in the recipe, tool.lm2 :1178, is of the catalogue). It is the word plan
   item 41 already asks for («режим в рецепте сборки»): one word, two values. «Всё»: the product is written whole
   whatever the walk found. «Ничего»: strict, a refusal by words where the kernel's graph is asked (the contract,
   #start-modes). No word: the rule of item 31 as today, which chooses between the same two and gives the compact
   one wherever the program allows it; so no row of the table changes its answer.
3. We never name «всё» for a working build. A row that is whole because it tests the kernel's graph (the
   interpreter, the graph functions) has that need by what it is; a row whole only «in doubt» is the remainder of
   item 31 and goes on shrinking.
4. The tool that does the building is not a product of this choice: it reads the kernel to translate. His first
   sentence may also mean the tool; I said my reading to him plainly and he can turn it.
Sent to Opus (plan items 31, 41, 24) and mac-opus (nothing to change in #start-modes).

## A method writes a root place while the root's code runs: Opus's 10 confirmed (26 Dec; D, mine; read, nothing run)

Opus, for coder and 226: `k :int 5` at the root; the root's code calls `RootWrite\run()`, which calls `change`
(`k := 9`, `k += 1`) and then `seen` (`return: k`). Rows root_write and root_once of 24 December wanted 5; he rules
10. Confirmed: it is my «5 9» of the same day (SUSPENSION-20261226, «the place of a free name») from the other side.
The book 17.2, second example (the free name bound to the owner, «The active frame of `outer` supplies the place.
A write updates it immediately»), and :3686 «A call made inside an owner's activation shares the owner's places; a
copy is taken from the graph only when no frame of the owner is active». The root's statements are the CODE of R0's
Structure and their running is its activation: R0 differs in nothing. :3906 «A root declaration alone creates no
permanent process-global frame» speaks of the time when no code of the root runs, and gives the second half: after
the root's code has ended a letter or an entry from C begins from the graph, 5. Rows asked: the root reads `k`
after the call, 10; the graph still holds 5 (by `sys.toLmx` or an entry after the root's code); both roads the same.

## A field read through a typed pointer is read in place (26 Dec; Opus, from cloud-sonnet-3; D, mine; read, nothing run)

`b\x` with `b :@Body` is written today as a call that asks at every read and store: null, the owner's length, the
TYPE of the cell and its bytes (dev/k3-work/cloud-sonnet-3/CAUSES.md: n-body 12.5 times C by hand; in place 1.5).
Ruled: in native L2 the read and the store are in place. «Is the position skipped, is the cell of the TYPE» is
answered once at translation: semantics :1541 «Where the translator knows the Structure, it performs no runtime
name lookup … It performs no modifier handling or automatic checks». The TYPE of a cell can change under a pointer
only by an edit of the graph (a slot replaced by an index, changeParent, fromLmx, a cell put before the field), and
:1514 says of that «It does not track graph changes»; the author: such changes reach compiled code at the
compilation on endturn. The null owner is the machine's signal: :3632 «Native L2 follows its C machine contract».
The interpreter keeps asking and answers by words; compiled L3 keeps the null test. The kernel's own code gets the
same. Conditions and rows in my letter to Opus; the work is mac-opus's, first after 224.

## When a `merge` written in DATA is composed, and what it sees (26 Dec, late; mac-opus and Opus; D, mine; read, nothing run)

The case: `Original: x :int 5`, `Combined: merge(@Original @Replacement)` in DATA; the code writes `Original\x := 7`
and then reads `Combined\x`. The kernel gives 7 on both roads (walk.lm2 :23796: «each activation has its own copy,
taken from its source as the graph holds it now»). His reason: the result lives only in the frame, so every access
composes it anew. Ruled: 7 is right; the reason is another one, and two rows tell them apart.
- When: 7.2 (:1010) «`import`, `copy` and `merge` use their source-argument contracts when reached by the consuming
  operation. An explicit source call is then evaluated when needed; inspecting a path, preparing a namespace or
  reading a signature does not execute it early». So a stored composition is the one member of an owner's places
  that is NOT made at the entry (plain places are: the owner record, value at the ENTRY). The write stands before
  the first demand, the sources are read as they are at the demand: 7.
- How often: once for the frame. 14.3.1 «A demanded producer of a source runs once»; 13.x (:2462) «A Structure made
  in the frame, the result of `merge` included, lasts as long as the frame»; the author, 25 Dec: «если мы не
  опубликуем явно созданную структуру то она пропадет вместе с кадром». It is not composed anew at every access.
- What: deep, 14.3.3 («It does not retain the original mutable Model»): its records are its own.
- Outside a frame that holds it: 17.3.11 «`D\S` for `S: merge: A B` reads the written Structure without performing
  merge»; the author, 24 Dec: the graph lies as written. An explicit path into the graph finds the written call and
  no field `x`: refused by words.
- A method inside Combined naming a bare `x`: called inside the activation that composed Combined it shares that
  Structure (:3686); with no frame active its own activation composes from the graph as it holds it then. That is
  what the kernel's comment says, per activation.
Rows that tell «once for the frame» from «anew at every access»: read `Combined\x` (5), then `Original\x := 7`,
read again — 5; `Combined\y := 3`, then `Combined\y` — 3, and `Replacement\y` still 9. And: a second call after
the frame has ended composes anew; a path with the leading `\` to `Combined\x` is refused; both roads the same.

**Whose frame holds the composed Structure, and who shares it (27 Dec, night; mac-opus's three bounds; D, mine;
read, nothing run).** His example: `Combined: merge(@Original @Replacement)` at the root, `Probe\run` reads and
writes `Combined\x`. He proposed: the frame of the method that first reached it; a neighbour `Other\go()` called
from `run` composes its own. Ruled otherwise, by one test: put a plain `k :int 5` of the root in the place of
`Combined` — every answer must be the same, except the moment of making.
1. WHOSE. `Combined` is a place of its OWNER, the Structure whose DATA declare it (here the root); the composed
   Structure is held where that owner's places are held: by the owner's own activation while its code runs (the
   root's code: until it ends, so a second call of `run` from the same root code sees the SAME Structure with its
   writes), or, with no frame of the owner active, by the record made at the entry that came into the owner's text
   (plan item 33, the owner record: until that entry returns; the next entry composes anew). Never «the method
   that first reached it». (:3686; the root place 5 9 and Opus's 10 of 26 Dec.)
2. WHO SHARES. Everything called inside that activation: a method inside Combined AND `Other\go()`. `Combined` in
   `go` is a free name bound to the root; «A call made inside an owner's activation shares the owner's places». The
   answer does depend on whether the owner is active — 17.2, second example, «The active frame of `outer` supplies
   the place»; what the book refuses without `context:` is an unrelated caller's CODE LOCAL («does not suffice»),
   and a place of the lexical owner is not one. The chain through a foreign helper (45, then 50) was ruled so.
3. WHEN, for a method inside Combined that nobody holds: at the first access to a name the merge gives, not at the
   entry (:1010 «preparing a namespace … does not execute it early»). Agreed; it mends «5 instead of 7». A write
   as the first access composes and then writes.
4. `@Combined` inside the holding activation is the address of the composed Structure: 14.3.2 «Pass a complete
   result as `@Combined`», 17.3.11 («Taking `@x` … obtains x's value»; «Taking `@(D\field)` addresses the …
   record in the graph»). So `sys.toLmx(@Combined)` there prints the result, and the written call is printed by an
   explicit path or where nothing holds it. Today's answer (the written call everywhere) is to be named in the
   slice, not left in silence.
For the slices: the hidden place lies with the owner's other places, so that the owner record carries it with no
second mechanism; (a) and (b) are one case — a call below that names the place — and get one treatment; until the
holder is the owner's, such a call is refused by words, never answered by a second composition in silence.
