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
