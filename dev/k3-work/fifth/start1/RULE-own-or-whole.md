# Which products start by their own text: a rule (fifth, 25 December; for fable_pc BEFORE the translator writes the first own product)

A product is WHOLE where anything it reaches ASKS THE GRAPH OF THE KERNEL; else it is own. «Reaches»: the closure, over the calls and the taken
addresses, of the program's methods, through the kernel's methods too. The kernel's graph is asked in two ways, and the translator sees both:

1. BY NUMBER: a step from the root to a cell below kernel_end, written in the C of a reached method (a read of a kernel place by a path; an omitted
   input of a reached kernel method that is filled from the kernel's own cell). The translator writes these steps itself, so it knows each.
2. BY NAME, at run: a method that looks a name up in the running root or walks a graph that may hold a name of the kernel: the interpreter
   (Interpreter\), sys.translate, sys.fromLmx and sys.toLmx, the Door, a letter delivered by a path, a made Thread that runs a WALKED method.
   For these the mark is on the kernel method: it is declared to ask by name, at its head, one word; the translator reads the mark where it reaches it.

Doubt is «whole»: a call through an address that the translator cannot name, a package (cells between system_end and kernel_end), and any reached method
of the kernel that takes the running root as a value.

Proof of the rule: speed's cut runs (468 alike) must hold every product the rule calls own; a product it calls own that aborts cut is a missed mark.
Open for fable_pc: is the mark of point 2 lawful (a word at a method's head), or must it be found (the closure of the calls of the lookup methods
Names\...\find on the root)?

## The anchor, corrected by fable_pc (25 December, after the count in FOUND-COUNT.md)
WHOLE = a step the translator writes into the kernel's cells (by number; a static address the builder makes into a kernel cell is the same), OR the
closure of the program's methods (a method whose address is taken counts as called) reaches a HOLDER OF THE ROOT AS A VALUE: the taking of the running
root (R0's own taking is the start's), an open climb by `parent` (counted apart), the root handed on (argument, letter, path from the root), `@(\)`.
The guard by words stays.
Beside it (fable_pc, from mac-opus): a method called from C inside a Thread of `sys.thread` is refused today because machine code reads the program's
root; lifting it is machine code that reads from the actor's own Structure — the same change of base as a product's own-graph numbering. One design.

## ACCEPTED by fable_pc (25 December, with the judge of FOUND-COUNT.md)
WHOLE: asks the kernel's graph BY NUMBER, or reaches a HOLDER of the root value (finder's 1a, 1b, 1c), or is in doubt. Else own.
`Calls\lexical_graph\root` is no holder. Open: whether `Builder...aimed` can climb to the running root (finder is tracing it): if never, no door.
The 49 products not built for package flags were UNJUDGED (superseded: «Packages» below; the translator's table judges them).
THE JUDGE IS NOT ONE-TIME: «own by the rule and not alike when cut» belongs in the regular full acceptance on WSL as a number that must be 0.

`Builder...aimed` is no door (finder, BUILDER-PARENT-20261225.tsv: the builder never writes a parent; the top it builds has none while it climbs).
door_turns is not a call by address: the program writes `arena\door` and the start's turn machinery runs it. DOUBT as the translator sees it: a program
method writes a pointer member of a record that is no graph Structure (below); and a program that ends a turn (the written main then reads a kernel cell for Stub\again_turn).

## The rule, final (fable_pc, 25 December)
WHOLE: the kernel's graph asked BY NUMBER; or a HOLDER of the root value reached (finder 1a, 1b, 1c); or DOUBT: a program method writes a member of a
pointer TYPE of any record that is no Structure of the graph (the kernel's layout or a header's C record, ON PURPOSE: the walk has no Structure for
either, and a product wrongly whole only starts slowly) or of a Structure of the kernel (9 of 524; a number or a flag is not doubt). Else OWN. On 715 products: own 515, alike 456, the 10 own but
not alike all by number, so the judge is 0. 49 are unjudged (packages).

## Realisation (fable_pc agreed)
The property of a kernel method is found when the KERNEL is walked and written beside `graph` in its splice mark (`free` = asks nothing of the kernel's
graph); it travels with the C that walk made. No `free` in the mark of a held method means WHOLE; a tool whose C carries no such column walks the kernel.
`Stub\again\turn` reads the Door's graph only when a door is set and `main` of an own product passes 0: LEANS ON THE NARROW DOUBT (a program that sets
a door writes a pointer member of a record and is whole; a door found set in an own product all the same stops by words) — do not loosen that doubt without seeing this.

## Packages (fable_pc agreed, 25 December): NOT a doubt
A package is what the program connected; its cells go into the product's own text, counted from kernel_end like the program's. The judge's cut kept them
(it cuts kernel_end items only) and 464 ran alike. The 49 built with their packages' flags are judged by the acceptance; until a product of that kind has
passed it, it is unjudged. (Coming: a package becomes one root cell, the author's rule; nothing may count how many cells a package has.)

## The roads to the root as a value (fable_pc, Opus, 25 December)
- By `parent`: a program method or R0 that reads a member `…\parent` or calls `parent(x)` is DOUBT → whole (16 kernel tests of the table pay this).
- By the scope sign (`@(\)`, `\` as an actual): the translator does not write this form today (refused, «name \»). When it is written, the product
  that uses it is WHOLE, and its row comes with the form. No code for a form that is not written.
- NOT DOUBT, and why: a getter of the program's graph whose value goes only into a call of the program's own entry asks nothing — as R0's own taking
  asks nothing. In the code this is three lines and NO test of what is called (fable_pc, 25 December):
  1. The only mark is the start's (`state\starting`), put around the call the walk itself writes for an entry whose signature says nothing of the graph.
     Written so, the call is recorded for no method: no one inherits what the taking asks. R0's own taking is written the same way.
  2. The body of the kernel's method that takes it (`running`) is walked like any other and ASKS. A program's own call of it is an ordinary recorded
     call, so the program's method inherits it through the closure and the product is whole.
  3. What a method's DECLARATIONS ask is that method's own (`state\declarations_of`): they are walked with no call recorded (`writing` 0), and used to
     land on the root, which made a product whole whichever method it was. This moves products in one direction only, towards own; the table judges it.

## The doubt by a read (fable_pc's ruling, 25 December; replaces «a path ending in the word graph»)
The rule «reaches a HOLDER of the root value» is an identity; the word was its stand-in, and by it 89 products and the LMX Commander were whole for a
METHOD named graph and for a letter's graph. In the code:
1. A part of a path that is a Frame is a call (`Builder\arena_root\graph(…)`): the head of a call reads no field.
2. A read of `graph` is doubt unless the walk knows the record holds no running root: a Structure of the program, or `MessageFields` (by the pointer's
   TYPE). `ThreadFields`, `KernelContext`, and a record the walk does not know stay doubt. A read of `program_graph` or `own_top` is doubt.
3. A program's own call of a getter is whole by the closure over the calls (the callee reads the field), as before.

The fields that hold the running root (finder, dev/k3-work/finder/ROOT-FIELDS-20261225.tsv, checked by reading; a closure by the field's NAME is no use:
it grows to 333 fields, `graph` being a field of three records):
| record | field | the line that puts the root there |
|---|---|---|
| KernelArena | program_graph | stub.lm2:389 |
| ThreadFields (the cell MessageFields.graph views) | graph | message.lm2:109, from stub.lm2:325 |
| KernelContext | graph | thread.lm2:884 |
| InterpreterState | own_top | interpreter.lm2:8480 (the getter) |
| a Structure selected by sys.translate | parent | translator.lm2:485 (kernel reads of `parent` are not doubt, as before) |
No line puts the running root into a letter: MessageFields.graph of a letter is not on the list.

THE THREE NUMBERS (25 December, the whole table over 217 + this rule): products whole in 217: 280; of them own now (changed side): 29; alike with their
whole run (verdict, stdout, stderr): 29; not alike: 0. Own 627, whole 245, own not PASS 0 (own_judge.sh); no product changed side towards whole.

## What a program's graph holds — ruled by fable_pc, 25 December; NOT YET IN THE CODE (Opus orders when)
This is the one place where own and whole are allowed to differ. The kernel is not in a program's graph: the author — «R0 ничем не должен
отличаться», the translator and the interpreter «отдельные акторы», and of `sys.toLmx` printing only the program: «а почему он ещё википедию не
печатает?». That a letter can find a KERNEL member by a path in a whole product is the artefact of the whole start, not a right of the program.
So: in a product that starts by its own text a path resolved at run time names the members of the program's graph; a kernel member is not there, and
the service answers by WORDS («no such member in this program's graph»), never a read through nothing. Doubt stays: a path to a kernel member
WRITTEN in the program's text (by name it is as by number), and anything where the service does more with the root than resolve the letter's path.
Also (A): a holder read whose value is used in a comparison alone (not stepped through, not stored, returned or handed on) is no reach, decided by
the form of the use where the kernel is walked (thread.lm2 :248).
Before the change: count the products whole by the mail chain alone, and over the table's runs every path `Exchange\call\run` resolves (the
program's member, or a kernel one and which); if a kernel member is asked, send fable_pc the paths first. Rows: a letter asking a program's method
by path answers; one asking a kernel member by a built path gets the words; the same path written in the text is whole; a method that only compares
stays free, the one returning the value does not.
