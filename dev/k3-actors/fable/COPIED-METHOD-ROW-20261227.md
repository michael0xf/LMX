# A compiled method in a copied Structure: its code is right already, its entry is not (fable_pc, 27 December 2026; for 230)

D, mine; asked by Opus on mac's measure (`dev/k3-work/mac/B-LETTER-ROADS-20261227.md`: of 904 letters 411 go
through the interpreter because the method called «has no row in the recipient's arena»). No code. I ran nothing.
Read: mac's page; `kernel/native_rows.lm2` `carried` (:333-355); `kernel/layout.lm2` :529-533 (`takes`, `address`);
`kernel/walk.lm2` :35584-35590, `based` (`state_owner_text_size_to_int`), `graph_node` (:33497-33545), the lines
that write an entry (:15760-15830); `kernel/calls.lm2` :20-62; `kernel/records.lm2` :264-270; my page
COMPILED-CODE-AND-THE-GRAPH-20261224.md §1; the book, 14.3.2 (:2597), 15.15.3, 17.5; WALK-NOTES section 69.
Not read: `graph_transfer.lm2` (what the copier carries), the read `Records\owner_index_method_input_to_ref\read`
on an owner that is 0, the unit of `sys.translate`, the C of any product.

## 1. What stands already: the places ARE counted from the method's own Structure

Opus asks whether a place may be counted from the method's own Structure, up by `parent` and then down by
indices. It is the rule of 24 December (COMPILED-CODE-AND-THE-GRAPH §1: «The hidden input is the OWNER: the Structure
the method stands in, in the graph of the Thread that runs it … A place is reached by its lexical path from the
owner, fixed at translation: up by `parent`, … then down by the read of today»), and by reading the walk writes it:
- walk.lm2 :35584: «THE HIDDEN INPUT `lm0_graph` OF A COMPILED METHOD IS THE OWNER IT STANDS IN, its group, in the
  graph of the Thread that runs it … A place is reached from it up by `parent`, to the lowest Structure that holds
  both, and down by the reads: nothing above that Structure is touched».
- `based` starts at `state\group`, climbs to the lowest Structure that holds the place's owner, writes one call of
  `Records\owner_above_to_ref\up` for each level, and the reads go down from there.
So the body of a method depends on its owner and on nothing else of the graph it runs in. The first job is to SHOW
that in the C (section 5), since I have it by reading only.

## 2. What is still counted from the root: the entry

A method that is called by its address or by its row is entered through its ENTRY (`KernelNativeRow\address`, «the
C function that stands for the method's address where its own takes more than the signature»). The walk writes the
entry «from the root»:
- walk.lm2, the entry: «THE POINTER TO THE GRAPH of an entry is reached from its `lexical` … the top of its chain of
  parents»; «the entry is written from the root (`state\group` is 0 in it): its reads and the mark of its call go
  from there, and the mark hands the method its owner».
- calls.lm2 :36: «A Thread made by sys.thread has a graph of its own, which the machine code, compiled for the
  places of the program's root, does not read: not written yet»; and the stop by words at :62.
So the entry climbs to the top of the graph it is given and comes DOWN to the method's owner by the numbers the
owner has under the program's root. A copy stands under another top, with other numbers. That, and not the method's
reads, is why `carried` gives no row where `takes` has bit 1; its comment («reads it by the places of the program's
root») is true of the entry.

## 3. The change: whoever calls by a row hands the owner

**The owner of a method is the `parent` of its Structure, in the arena where that Structure lies. Every caller of an
entry has that Structure in its hand.** So the entry's climb and its way down go, in both products.

| Who enters | What it holds | What it hands |
| --- | --- | --- |
| a compiled call of a method it names | the callee's owner, reached from its own (as today) | no entry is used |
| a call through a place that holds a method (section 69, S2) | the Structure's address | its `parent` |
| a letter's call in the recipient (`Exchange\call\run`, by the row) | the Structure found by the path, in its own graph | its `parent` |
| the interpreter calling machine code | the node | its `parent` |
| C calling back a method that LMX handed to it | the Thread that handed it keeps the Structure with the packet of the callback | its `parent` |

A method of the kernel that reads the kernel's graph is no case of its own: its Structure lies in the kernel's
graph, which is one for the process, and its `parent` is there.

A general entry whose signature has a `lexical` input is handed the owner in it, as I wrote on 24 December («A
general entry is handed it already, as `lexical`; its climb to the root goes»). That part was not made.

## 4. The row of a copy, and a place the copy does not hold

**The row holds for the copy**, because the code then depends on one input, and the caller in the recipient's arena
hands the copy's own `parent`. `carried` loses its test of bit 1. Bits 2 (hidden places of an outer owner) and 4
(declared failures) are other causes with their own rule; they are the 10 letters of mac's fourth row.

What must be true beside it, each to be shown and not assumed:
1. **No C static of a product holds an address of the graph.** I know of none; the pointer records the Builder
   computes are data of the graph, and the copier maps them.
2. **The copy has what the code reads.** The book, 14.3.2: «Merge copies the complete used graph, including
   required references and lexical chains to a zero parent … Required copied ancestors do not become extra visible
   result fields». By that sentence a place the method reads is in the copy. What the kernel's copier carries today
   is not read by me; fifth's note of 24 December says the subtree of the Structure only.
3. **A climb that leaves the copy says words.** Where the copier did not carry a place, the climb meets a zero
   parent or the read finds no cell. Today `Records\owner_above_to_ref\up` answers 0 for an owner that is 0, in
   silence; what the read does with an owner that is 0 is to be read. Both must end in the words of a place the
   graph does not hold, at that read. The interpreter does not find such a place either, so giving no row would
   protect nothing: the two roads refuse the same read.

Not proposed: a number in the row that says how far its code climbs, compared by `carried` with the depth of the
copy. It would be exact knowledge at the copy and is cheap; it is not needed while point 3 holds. If the count of
section 5 shows many copies that lack places, it is the next step.

## 5. The cost, the jobs, the judge

**Cost.** A read costs what it costs today: the owner is one hidden input, a place of the method's own group is one
read, a level up is one load. An entry gets cheaper: one load of `parent` in place of a climb to the top and a way
down by reads.

**Jobs, in order.**
1. (sonnet) The probe: the C of a method that reads a place of its own group, one of its module and one of another
   module of the root. Expected: steps up from the hidden input and reads down; no chain from the root in the body.
2. (sonnet) The entry: handed the owner; its climb and its way down go; the same for a unit of `sys.translate`.
3. (mac) The letter's side: `by_row` hands the `parent` of the Structure it found; `carried` without the test of
   bit 1; the words of point 3.
4. (finder or fifth) What the copier carries of the lexical chain and of the places above, against :2597.

**Judge.**
- The 332 rows with `post:` pass, and the letters that go by the row rise from 399 towards 810.
- A method run in a made Thread writes a place of its module; the maker's place is unchanged, and the next read in
  the made Thread sees the write. So the copy is read, not the original.
- A method that reads a place the copy does not hold: the same words on both roads.
- The stored text and the tool's C byte for byte, but for the entries; generations equal.
- speed's count of an entry before and after.

## Not asked of the author

What a C function takes beside its inputs is the translator's own matter (the author, 19 December: «семантику L1 вы
выбираете сами»). The rule of the owner is of 24 December; this page finishes it at the entry.

## 6. What the copier carries (finder's table, then four places of the copier read by me)

finder: dev/k3-work/finder/COPIER-CARRIES-228.tsv (81b7d2499), 33 facts with file and line. Its lines are right; three
of its summaries are not what the lines say, and Opus's letter and my first draft of this section took them as given.
Read by me after that: `graph_transfer.lm2` :330-346, :455-480, :518-590, :612-642, `arena_address\find`,
`free_carry` (:1012-1050), `copy_free` (:1122-1142). I ran nothing.

**My open point is answered (F31–F33):** `up` of an owner 0 answers 0; the walk then writes words at translation; a
read through an owner 0 stops by words. No read at address 0.

**The copier already carries what a method's code names above it, for a made Thread.** `copy_free` is the copy and
then `free_carry` (:1012: «before the links are filled: the cells of the ancestors that answer to those names are
copied by the same map, the nearest one for each name»): the names the copied Structure's code reads and does not
declare are listed; for each, the ancestors are climbed, stopping at `independent` (9.3.3), and the nearest cell of
that name is copied whole by the one map. A linked ancestor then holds it «at its place and under its name» (:563),
with its length unchanged (`copied\length := length(old)`). `Thread\of` is its caller (F28). So in a made Thread:
- the climb from the owner and the indices of the machine code are right in the copy: same levels, same places;
- a place of the module that the method names is there; the ancestor's other cells are absent, as the book says
  («Required copied ancestors do not become extra visible result fields»).
That is 14.3.3's «the complete used graph, including required references and lexical chains to a zero parent»,
done. F28's summary («refused when the free carry finds something») misreads a failure code: `carried` answers
non-zero where memory is short or the names are more than 4096.

**The three summaries, by the lines:**

| Fact | What the lines say | Verdict |
| --- | --- | --- |
| F13, F14 (:626-640) | a target the map holds takes its copy; what Retention holds is kept; a target in the SOURCE arena that is neither copied nor eternal REFUSES the copy; a target in an arena of an ancestor Thread or in the canonical arena is kept by its address (refused with `external` or `materialize`); an address no arena holds is a number | the book's: «failed qualification is refused rather than disguised by a copy». No cell of a copy is left pointing into the source's mutable material. F14's «an eternal one of the source» has the test inverted |
| F18 (:496-503) | the «body» is the row of `Tables\arena_key_body`, a native body bound at run time; its address is carried. A method's CODE is cells of its Structure and is copied with them (F01) | the book's: «A reusable native implementation is a terminal machine implementation» |
| F12 with :554-561 | an ancestor met only by `parent` is a link and holds what the map holds. For a Structure with a run-time native body the chain above is copied WHOLE, «what the code of a body reads of its lexical chain is not seen from here» | the book's; the whole chain is the copier's caution where it cannot see the reads |

F03 (a raw address is a number), F15 (a Thread, a Message: an actor's reference), F17 (what Retention holds):
the book's. Not judged here, they do not touch B: F02 (a computed TYPE kept by its address), F09, F10, F11, F22.

**What is open.**
1. **One rule, one copier.** Only `copy_free` carries the free names; `copy` does not, and it serves a child
   (F23), a posted value and the exchange (F24–F26), the parser service (F27), reparent (F29), `Arrays\made`. By
   14.3.3 a Structure with code that goes by any of them has its used graph too. So the carry belongs to the copy of
   any Structure that has code, not to one caller. Before it moves: a count of which of those callers ever carry a
   Structure with code (finder, by the tests and programs).
2. **A name the scan does not see** leaves an absent cell: a name that comes through `import:` or `include:` (F11:
   the copier follows none; the walk does), and a path made while running. The read of an absent cell must say
   words on both roads; the read's check of a skipped position is there (my page of 24 December, §1), to be shown
   by a row.
3. **The scan and the walk must find the same cell.** The copier takes «the nearest one for each name»; the walk
   has its own climb (walk.lm2 :1254). A row: a method in a made Thread reads a place of its group, of its module
   and of the root, by the interpreter and by its row, with the same values.

**For B this changes section 4, point 2, to «shown for `Thread\of`»**, and the order of the jobs stays: the probe of
the C, the entry handed the owner, `by_row` and `carried`. Job 4 becomes the count of point 1 and the two rows of
points 2 and 3. Nothing of the copier must be mended before mac and sonnet write.

## 7. A unit of `sys.translate`: the kernel is no lexical ancestor; no parent is lent at run (27 Dec, late; Opus, on sonnet's probe)

sonnet's probe of the C (dev/k3-work/sonnet/probe-owner, reported by Opus, not read by me): in the product the bodies
count from their hidden inputs, no climb from the root in a body; in the unit the text's own places too. So section 1
holds. What the unit takes from `current()` is a place of the KERNEL (walk.lm2 `state_kernel_root_to_int\written`
writes `Thread\…\graph(Thread\…\current())`), and the Structure given to `sys.translate` has parent 0 when it runs:
translator.lm2 :473-494 lends it the Thread's graph while it translates and gives it back. Read by me: those lines;
calls.lm2 :38-48; layout.lm2 :314; stub.lm2 :402; thread.lm2 :41.

**Two things that the loan mixes, each with its own rule.**
1. **The kernel's places.** The kernel is one for the process and is no lexical ancestor of any Structure of a
   program (my page of 24 December, §2: «one address for the process, kept in the arena»; the walk says the same at
   :35586). That address exists: `arena\program_graph`, set by the stub (stub.lm2 :402) and handed to the arena of
   every made Thread (thread.lm2 :41); `Calls\product_graph\root` reads it. So a unit takes the kernel's base from
   the arena of the Thread that runs it, once at the head of a method that needs it, and never from
   `graph(current())`: in the root's Thread the two are the same address, in a made Thread the second is the copy
   of its Structure and holds no cell of the kernel. Only cells below `kernel_end` are read through it, which is
   the sealed part («only independent: immutable data is read between arenas»).
2. **The Structure's own place.** It has the parent it has. With parent 0 nothing above it exists for it (9.3.3,
   :1684: «External names reached only through the removed parent link are unavailable»), and the walk refuses such
   a read at translation already («a place above the translated Structure is read, and its parent is only lent by
   sys.translate»). With a parent, its places above are counted from the owner by `parent` at run, like any
   method's; if the parent is changed after the translation, compiled code owes nothing until it is compiled again
   (the author, 25 December).
So at run nobody lends anything: not R0 of the unit (sonnet's first offer; an entry called by its row has no R0 above
it, and a loan writes a cell of the graph that another reader would see), and not a hidden input handed down from R0
(his second; the same entry has nobody to hand it). Opus's leaning is point 2.

**His two cases.** One text given to two translations, a unit run in a made Thread: the unit depends on the
Structure's own subtree, on its chain where it has one (carried to a made Thread by `free_carry`, section 6), and on
the base of point 1, which every arena holds. All three are right in any Thread that holds the Structure or its copy.

**The loan while translating** is the translator's own means of finding the kernel's names by the ordinary climb. It
may stay until the kernel has a root of its own for names (KERNEL-NAMES, slice 5); then the lookup is «the lexical
chain to a zero parent, then the kernel's root», and the loan goes.

## 8. Section 6 said more than the lines: a named Structure above is NOT carried (mac's row, 27 Dec, late)

mac, dev/k3-work/mac/copied-rows/copied_reads.lm2 with its README (main), on the released 227, by the interpreter: a
letter's method in a made Thread reads its own group (`CopiedWorker\Box\here`, 30) and does not read
`CopiedShared\k` (another Structure of the root) nor `CopiedReads\s` (the program's Structure): «a path whose
Structure is not found is not interpreted yet». The row of section 6, point 3, is red before any machine row.

**My reading was too wide.** `free_carry` (graph_transfer.lm2 :1040-1047) takes a cell of an ancestor only where
its form is `Printer\field\record` or `Printer\field\declaration`. A named Structure with a body is
`Printer\field\frame` (printer.lm2 :10-27: record 4, frame 13, declaration 14). So what is carried of the chain is a
named value of an ancestor (`k :int 7` written in the module itself); a Structure of an ancestor that the code
names by the first step of a path is passed over in silence. I read that test and did not ask what form a named
Structure has. mac's other guess (the interpreter looks elsewhere) is not needed: the cell is absent in the copy.
Asked of mac, to make it sure: the same row with `k :int 7` written at the root and read by its bare name.

**Against the book, and the mend.** 14.3.3: «the complete used graph, including required references». A Structure
that a carried method names is used. So `free_carry` takes a `frame` too, and what it carries is scanned in its turn
for the names IT reads and does not declare, by the one map, until nothing new is found («one source target becomes
one copied target and cycles remain cycles»). What Retention holds stays by its address inside the copy as it does
now (F17), so the kernel's Structures are not copied by this. More than 4096 names, or a name found in no ancestor,
are not silence: the first is the refusal of the copy that is there, the second leaves the cell absent and its read
says words (point 2 of section 6).

**What a program sees, and it follows from the book:** a made Thread that names a Structure of its maker's module
has its own copy of it, as it stood when the Thread was made; later writes of the maker are not seen there, and its
own are not seen by the maker (:3635, «Each L3 Thread is independent in lexical context and memory … not … a shared
program graph»). Sharing goes by letters. To be told to the author as a consequence, not asked.

**For B.** The row is red today on both roads alike, so no machine row can be judged by it yet; steps 1–3 of
section 5 do not wait. The mend of the copier is a job of its own (who: Opus), and its judge is mac's row, 2730.
Point 1 of section 6 («one rule, one copier») stands and is the same change seen from the callers.

## 9. Section 8 is WITHDRAWN: a made Thread has its Structure and nothing above it (28 Dec, 00:20; mac and Opus)

mac wrote the mend of section 8 in his folder (dev/k3-work/mac/copy-frames; `copied_reads` 2730) and met two rows of
the table that expect the opposite: `copy_path_outside` (691, exit 2: «a pointer place to a target outside the
copied part: refused by words, the copy never answers») and `post_native_made` (601: `peek` reads `Heard\bumps` of
the maker's root and is refused). Both were written on my ruling of 23–24 December (THREAD-OF-A-PROGRAM :347, «A
read outside the copy fails; it never reads the maker»; COMPILED-CODE-AND-THE-GRAPH §1, «A climb that meets
`parent = 0` before its path ends is the loud refusal … nothing of the maker is read»). He asks which of my two
rules holds. **The one of December 23–24. Section 8 was wrong, and so was the sentence of section 6 that called the
carry «14.3.3 … done».**

**Why.** 14.3.3 is the contract of `merge` («Deep copying with one map», under 14.3). The making of a Thread has
sentences of its own, and tonight I ruled from the copier with those not open:
- 15.4: «A Message owns an isolated graph».
- 15.5: «A child actor inherits its parent's conversion table. Other data and references—parent state, bootstrap
  settings, method Arrays, eternal branches and service references—are supplied explicitly when creating
  `lmx_message` or `lmx_thread`».
- 17.1 (:3630, :3635): «A parent equal to 0 … occurs at every Thread's R0»; «Each L3 Thread is independent in
  lexical context and memory … not parent(R0), a shared lexical frame or a shared program graph».
- 9.3.3 (:1684), of a root with parent 0: «External names reached only through the removed parent link are
  unavailable».
- The author's textbook («Откуда берётся первое письмо»): `life\startChild(@Painter …)` and then everything the
  actor needs — its own address, the screen, the keyboard, the journal, the route — by the first letter
  `blue\Start\begin(selfAddress := blue screen := screen …)`.
So what a made Thread has is the Structure it was made from; whatever else it needs is given by the creating call or
by a letter. A name or a stored address that leads above that Structure is not there: words at the read, on both
roads, and nothing of the maker is read or copied in silence. Opus's question, `p :@int @(Outside\cell)` written in
DATA: the same sentence («Other data and references»); not carried; the row's exit 2 stands.

**What follows.**
1. `copy_path_outside` and `post_native_made` keep their expectations. mac's copy-frames is not joined. His
   `copied_reads` is kept with the book's answers: the read of its own group is answered (30); the letters that
   read `CopiedShared\k` and `CopiedReads\s` are refused by words and not answered, by the interpreter and by the
   row alike.
2. **The carry of named values is against the same sentences.** `free_carry` came on 26 December (coder,
   a9a4cf702, with the root made an owner; released in 226) and stands behind four rows: `root_worker_read`,
   `root_worker_write`, `root_worker_array`, `root_worker_independent`. I had not judged it. A value of the maker's
   root is «parent state» as much as a Structure of it is; no rule tells the two apart. So it goes, and the first
   three rows become refusals by words. Not tonight and not by my word alone: first a count (finder) of every test,
   program and example where code of a made Thread names something above its Structure; and the author is told,
   since it turns a released answer.
3. Section 6, point 1 («one rule, one copier») is narrowed: 14.3.3 governs `merge` and a copy inside one Thread. A
   letter carries what its own contract says; a Thread is made by 15.5.
4. For B nothing changes in the order of the jobs. A machine method in a made Thread reads its own Structure by its
   row; a read above it climbs out of the copy and says the words the read has. Section 7 stands: the kernel's base
   is the one thing every Thread holds without being given it.

**My fault, twice in one evening on one page:** I ruled on the copier from the copier's lines and one sentence of
`merge`, without opening my own pages of 23–24 December or looking in the table for the rows of a made Thread. Both
stood there, one of them marked for me.

## 10. Section 9 does not stand either: the author's textbook program names Structures beside its actors. The question goes to the author (28 Dec, 01:10)

finder's count for section 9 (dev/k3-work/finder: THREAD-MADE-TESTS-228.tsv, ABOVE-THREAD-BARE-228.tsv,
ABOVE-THREAD-228.tsv; Opus's summary: only the four `root_worker_*` name a value above; «touches no program of
ours»). Its third table says more than the summary, and I read the program itself:
`html/textbook/Kukushka_Martyshka.lmx`. `Screen`, `Keyboard`, `Painter`, `Journal` are started by
`life\startChild(@Screen, lane := ui)` and the like (:437-442). Inside `Screen` (:213-283), whose Thread is made
from `@Screen`:
- `track :@Track (merge(@Track, ()))` (:225) — `Track` (:189) stands beside `Screen`, a prototype with values;
- `NewPen\reset(track)` (:230, :248) and `track :@Track TrackLookup\find(screen owner)` (:244, :278) — methods of
  Structures beside it;
- `throws: copy(@LibraryFailures)` (:223, :242); TYPEs `@Track`, `@Pen`, `@Segment`, `@StepInput`.
`Painter` names `Route`, `StepInput`, `KeyInput`, `EscapeRule` (`partial(@(EscapeRule\handle) …)`, :360), `Keyboard`
names `KeyInput`. What the first letter carries (`blue\Start\begin(selfAddress := blue screen := screen …)`) is the
addresses of the other actors and values made while running.

**So «a made Thread has its Structure and nothing above it» would refuse the author's own program**, and section 9
cannot be the rule as I wrote it. And section 8 («what the code names is carried, as it stood») is what that program
needs, but it turns the two rows of 24 December and reads 15.5's «parent state … supplied explicitly» as «state made
while running and references», which is a reading, not a sentence. No rule of the book tells a prototype beside the
actor (`Track`) from a counter beside it (`Heard\bumps`): both are Structures of the graph with values.

**Two readings, each with sentences of his; I have now ruled both ways in one night. It is his to say.**
- (A) The actor has its own copy of what its code names in the program (Structures and values), as it stood when
  the Thread was made; after that nothing of the maker is read or written. 14.3.3's copy; 15.5's list is what is
  made while running. The textbook runs. Rows 601 and 691 take new answers (4 and 0, with the maker's cell shown
  untouched); mac's copy-frames is joined; `free_carry` stays and takes Structures.
- (B) The actor has its Structure only; everything else is given by the creating call or a letter. Rows 601 and 691
  stand; `free_carry` goes (four rows become refusals); the textbook's program is rewritten so that each actor holds
  or is given what it uses.
My leaning is (A), by his program. **Until his word nothing moves:** the released answers stay (601, 691 as they
are; `free_carry` as it is), copy-frames stays in mac's folder unjoined, `copied_reads` judges nothing. B's steps 1–3
do not depend on it.

**Section 10, two sentences I had not weighed (28 Dec, found while explaining the question to the author; read, nothing run).**
- `html/textbook/textbook.ru.md` :2018, the table «Что предоставляет мастерская / О чём мы условились»: «`lifecycle\startChild` — Создаёт
  отдельного актора по указанному образцу, переносит нужные ему программы и данные, возвращает адрес для писем.» (in the textbook since
  a449e5a9c, 20 Dec). A sentence, not only an example, and it is (A).
- Book 14.3.3, first sentence: «Merge копирует весь используемый граф, включая необходимые ссылки и лексические цепочки до нулевого
  parent»; last sentence: «Карта копирования не захватывает кадры вызывающего кода». Together they give (A) its boundary: the used
  graph as it stands, by one map; never the maker's frame (row `root_worker_read` expects 5, the graph's value, not 9). The second rule
  of 14.3.3 (`independent` + `immutable` keeps the physical reference) is how a large library is not copied per actor.
- 15.5 («состояние родителя … передаются явно») then reads: what the actor's code does not name — frames' values, addresses of other
  actors, settings.
The released kernel 228 is neither (A) nor (B): a named VALUE beside is carried (`free_carry`), a named STRUCTURE beside is refused
(rows `post_native_made`, `copy_path_outside`). The leaning (A) is stronger; the word is still the author's — asked, not answered.

## 11. CLOSED by the book and the contract: a made Thread is merge's deep copy of the used graph — (A). The question to the author is withdrawn (28 Dec)

D, mine; read, nothing run. The author asked why merge's rules do not close the question. They do; I had not found the sentence
that ties creating a Thread to them.
- Book 15.8.1 (`html/LMX_semantics.ru.md` :3152, en :3151): «Создание выполняемого Message по модели, напротив, использует глубокое
  построение графа и отдельную арену. Изменяемые настройки копируются; допущенные вечные ветви и общие нативные реализации сохраняют
  ссылки по тому же исключению, что merge.»
- Contract `docs/spec/LMX_semantics.en.md` :3429: the same, and «A child actor inherits the primitive conversion table, but not the
  parent's entire live context»; :3234: «One merge copies the complete used graph with required references and lexical chains to a
  zero parent, using one map … including necessary copied lexical ancestors».
- 14.3.3, last sentence: the map does not capture the frames of the calling code. Textbook :2018 (startChild «переносит нужные ему
  программы и данные»).
15.5 and 17.1 say that nothing is SHARED and that what the template does not use does not come by itself; I over-read them on
23–24 December as «its Structure only». Sections 9 and 10 are withdrawn on that; section 8 stands without its doubt.

**The rule for `sys.thread(@S)`.** The new Thread's graph is merge's deep copy of S into its own arena, by one map: a reference cell
and its used target; needed lexical ancestors, `parent` links through the map. Mine, as the reading of «used graph … lexical chains»:
a name that the code of S (and of what is copied with it, transitively) finds lexically in an ancestor — a Structure or a place — is
used, and its target is copied (a Structure whole, by the same rule); what the code does not name is not copied, and a name not
found in the copy is refused by words. Values are those of the graph when the Thread is made, never the maker's frame. Kept by
reference: `independent` + `immutable` branches after the check, admitted eternal branches, reusable native implementations.
Afterwards nothing is shared.

**What moves (sent to Opus and mac):** row 691 `copy_path_outside` → 6, exit 0, the maker's cell unchanged; row 601
`post_native_made` → `peek` reads the copy's `Heard\bumps`; `free_carry` and mac's `copy-frames` are two halves of the one rule, the
aim is one pass of the copier by the one map; `copied_reads` judges again; a count of the time and memory of making a Thread, before
and after. NOT READ: how the kernel's `merge` copies the lexical chain today.

The author did not write «(A)»; he pointed at merge's rules. The decision stands on the sentences above.

## 12. The same for merge within one arena: the book means the copy; merge is not touched before a probe and a count (28 Dec)

Opus's question, by mac's reading of the copier (repeated by neither of us): merge, copy and the Thread's copy go through one context
and one map, but by NAMES merge takes nothing — an ancestor is copied as a link along `parent`, whole only when it holds a native
body or somebody refers to it; what the code reads by name comes with the Thread's own scan only. So does a method of a merge
result, in one arena, read the source's living ancestor or a copy?

D, mine; read, one syntax check, nothing run. **The copy; the Thread does not differ.** Guide 7.2 (en :1558, :1590): «`merge` creates
an independent copy of the used graph, including the required lexical owners … The source graph remains unchanged», «Mutable
methods and the parents they need are copied»; book 14.3.3 «Mutable used graph material receives distinct storage»; 14.3.4 (ru
:2614) after `merge` the copied method uses the copied parent and lexical owner; 14.3.5 merge duplicates «mutable records and their
required lexical relationships» together. No sentence makes the arena a condition.

Not shown by the book: no example and no row goes above the source's own Structure (guide's Product/Factory; rows merge_model,
merge_shared, merge_twice, copy_merge_frame). «Used = what the code names in an ancestor» is my reading; told to the author, not
answered.

Order: Opus's slice stands (the scan into the one pass for the Thread's copy only, merge byte for byte). Before merge is touched:
the probe `probes/merge_ancestor_name.lm2` (13 = the copy, 28 = the living ancestor; syntax accepted by the kernel-3 reader; to be
run on released 228 by both roads) and finder's count of merge sources whose methods name something above or beside them. Nothing
relies on the living one → merge joins the one pass in 230 with a count of time and memory; the author's own program relies on it →
two texts of his disagree, the minimal example goes to him. The cost is said: every merge copies the helpers its methods name unless
native or `independent` + `immutable`.

## 13. Eternal branches across arenas: the order of lives holds the owner's memory; the interim copy is lawful (28 Dec)

Opus, from mac: `eternal_roots` is filled by nobody, a child may outlive its maker; what holds the maker's memory when a branch
`independent` `immutable` is kept by reference across arenas? D, mine; read, nothing run.
- 15.7 (ru :3121): the owner holds every created occurrence until its whole arena is destroyed; the lifetime is the owner's.
- 15.7.1: another Message's reference is an outer terminal for its collector, the ownership stays; the Array of references gives
  access and is not needed for holding; merge and creating a Message neither inherit nor extend it. So an empty `eternal_roots`
  is no fault.
- 15.7.2 (ru :3139): the owner of every eternal branch used by a Message or its descendants is that Message or its ancestor in
  the chain of `Thread.parent`, «иначе прежняя цепочка надзора перестала бы гарантировать жизнь владельца»; `adopt` checks it,
  `independent:` copies what would fall out.
- 15.9 (ru :3181): a running child outlives the closing of its parent only by an explicit permitted transfer to another living
  parent.
**The rule for the Thread's copy:** by reference — an eternal branch whose owner is the maker or its ancestor by `Thread.parent`,
a module's sealed ranges and the canonical graph, reusable native implementations; an eternal branch of another owner is copied
with both qualifiers; the rest is copied. **Owed by the kernel, not the copier:** a maker's arena is not released while its child
lives (15.9's cascade) and `adopt`'s check. Until both exist with rows, the Thread's copy copies such a branch: equal and
immutable, no answer differs, only memory. Not a blocker for 231.

**Section 12, the count and the run (28 Dec, later).** Opus ran the probe on released 228 and the checked 229: neither 13 nor 28 —
both roads refuse by words (translated: exit 15 at the local `made`, perhaps the form of the local; interpreted: the copy's parent is
a zero parent, `Config` is not found). finder's count, by reading: 107 pairs (a merge source, a name outside it) in the kernel's
rows, patterns, com.mtk.map, the books and the textbook — 44 a pointer in DATA, 26 read, 37 a helper called by name; none relies
on the living original (limits: names, not flows; aliases not followed; programs inside the strings of interpreter_*.lm2 not
counted). So merge joins the one pass in 231, after mac's slice for the Thread, with the count of cost; the 37 helpers are where
it may grow. Rows merge_copy_independent (one qualifier: copied, 0) and merge_retain_beside / _nested / _one_source (both: kept, 1)
are as 14.3.3 (ru :2606); a row for «неудачная квалификация отклоняется, а не скрывается копированием» I did not see.

**The documents (the author's order of 28 Dec):** html 15.5, 15.8.1, 17.1 in both editions (93bcf9b28 and the two replacements
after my reading), docs/DECISIONS.md (Opus), docs/spec §24 with its source (mac-opus, b4faff4e0). Read by me in place.

**Section 13, corrected the same day.** «Owed by the kernel: the cascade and `adopt`'s check» was written from Opus's letter and is
too much. Read in the released tree: `Thread\made_to_ref_lmx\of` (thread.lm2 :26-60) adds the made Thread to its maker's children
and calls the copier with 0 for the eternal roots; a parent's close stops its children, grandchildren first (thread.lm2 :679-740);
orphan.lm2 and reparent.lm2 hold an adoption with the owners' preflight (reparent.lm2 :270 cites 15.7.2), rows orphan_carry and
orphan_print_after_adopt; no form of a program reaches `adopt`. What may be missing is one case (thread.lm2 :809, an overdue child's
lane still running native code, or a made Thread's lane when R0 returns): asked of Opus. The author asked for the kernel number:
after 231 by Opus's plan, 232 at the earliest, not promised.

**Section 13, closed for the plan (28 Dec).** mac withdrew «a child may outlive its maker»: reasoning, not reading; read by him on
6a9eb0ed1, not run — the made Thread is its maker's child (thread.lm2 :50), an arena is released only after its lane ended and
`closing_children` answers deferred or overdue while children remain (settle.lm2), `Stub\finish` releases nothing while a Thread
runs (stub.lm2 ~212, Opus read :191-221 the same), Orphan adopt is called from tests only. Opus: 231 the Thread's copy (copies
such a branch), 232 the reference. The slice of 232: the row at the program's level (the maker ends while its made child runs,
ASan on WSL), the copier keeps the reference where the owner is an ancestor by `Thread.parent`, and the one unread point — what
`Reparent\child_proposed\preflight` says of a reference into the former parent's arena — with a row beside orphan_carry.

**Section 13, the rule we all forgot (the author, my chat, 28 Dec, slips corrected):** «У нас было правило, что ребёнок
самоуничтожается, если родитель перестал флаг свой сбрасывать». Book 15.9 (ru :3176); docs/DECISIONS.md :962 (a title only);
his words of 15 September in provenance/semantics-sources/l1.txt :1095 («ребёнок и родитель взаимно опрашиваются (в приоритете
ребёнок опрашивает — он и должен оставлять след, что живой)»). In the released tree, read and not run: turn.lm2 :144-156 — at
the end of its turn a Thread with a parent writes a stamp into its `alive` mark when the mark is 0, and sets `running := 0` when
the mark is older than the slot's limit; thread.lm2 :812-836 `poll_children` — the parent resets the mark of a child within the
limit and closes an overdue one. Sent to Opus: the rule line for DECISIONS; the second half of the row of 232 (the parent stops
serving, the made child closes itself); and a question — `Thread\made_to_ref_lmx\of` passes `(cast: (ulong) -1)` as the limit; if
that is the limit of these two checks, a made Thread never closes itself by the rule.

## 14. No infinite limit; R0 as any actor; one limit for every Thread (the author, 28 Dec)

The author, my chat, 28 December (slips corrected), to my sentence that a Thread made by a program gets the limit «infinity»:
«не было такого, это агенты придумали. Заглушка-экзекутор это не актор, r0 ничем не должен отличаться от других акторов».

Facts, read by Opus and by me, nothing run: thread.lm2 :46 passes `(cast: (ulong) -1)`, stub.lm2 :404 passes 3600000U for R0;
the value goes to `Schedule\arena_owner_limit\create` and is the `slot\limit` that turn.lm2 :144-156 and `poll_children` compare
the age of the `alive` mark with. So a made Thread never closes itself on its parent's silence and is never found overdue. The
same `-1`: interpreter.lm2 :11885, :11913; parser_service.lm2 :46; tool.lm2 :2084, :2086.

His sentences that settle «how long» (provenance/semantics-sources/l1.txt): :1101, 15 September — «если у тебя у каждого
родителя стоит таймаут на ребёнка и у ребёнка на родителя таймаут и в каждой буквально точке (цикл, вход, выход) проверяется
running, у одной арены строго один поток, то у тебя зависание никогда не будет дольше чем таймаут, это схема железобетонная»;
:12863 — the timeouts are «a runtime policy value with a default, settable per runtime»; :13344-13354 — the stub is the «parent
of the root L3 Thread», holds the timeout on the root and leaves the OS process when it expires.

D, mine, the number: one limit for every Thread, a named value of the kernel written once; the default is what R0 has today
(3600000U) until the author names another; the stub and `Thread\made_to_ref_lmx\of` read it in the slice of 232, the kernel's
own Threads too if the table stays green. A turn longer than the limit is a hang by the scheme; a long job ends its turns.
«Settable per runtime» comes with the launch parameters. To be read with the slice: whether the stub holds the timeout on the
root. Documents: a line and two quotations in DECISIONS; one sentence in html 15.9, both editions (sent to Opus; I read it in
place after publication).
