# One-pass reader and one walk per method: design (sonnet, 16 December 2026)

**Status.** A design for Opus and fable_pc. Nothing here is implemented. The facts about the present kernel are read from
`lmx-dev/kernel-3` at `8e4654584` (published `main`); what I did not read is listed in section 9. Rules are quoted from
[CORE §8 #one-pass-reader](../../../docs/spec/CORE.md#one-pass-reader), the
[author's words of 16 December](../../../LMX_blog/2026-12-16-elementary-structures-one-pass-reader.md) and
[grammar §3.2](../../../html/LMX_grammar.en.md#operators) ("Operator forms and spacing").

## 0. The order, and its limits

CORE §8: "Data in memory are elementary Structures (`parent`, `length`, `storage`) and `{type value}` records. The reader is one
pass with visibility back (the elements already read) and up (the stack of open lists). Each element goes to the end of the open
list: a value fills the empty operand of the last operation or is appended; a prefix sign appends an operation with an empty
operand; a postfix sign wraps the last operand in place; a binary sign descends the right side of the open expression while the
operation there has a lower priority (also an equal one for a right-associative sign) and wraps what it reached as its left
operand; a comma or the end of the list closes the expression. [...] One walk over the finished graph then writes a method,
looking names up back and up and returning each node's TYPE to its caller. There is no working graph, no log beside the graph,
no second grouping, and no code that writes code that builds the graph."

The limits on checks (fable_pc, FABLE-SONNET-CHECKS-1216, the author's words): the reader refuses only what it cannot read; the
walk refuses only where it cannot write; native L2 checks nothing; interpreted L2 and L3 check no more than the JVM does
(null, index, cast, stored element type, division by zero, array size) and need only the operation and the TYPE in the record.
Opus's addition: compiled L3 refuses at compilation what the JVM refuses at linking (a write to a constant by name, once).

The rule as the MCP gives it (`docs/spec/LMX_semantics.en.md#automatic-check-limit`, lines 83 to 91, section hash `98f7216d...`):
"Native L2 checks nothing automatically. Interpreted L2 and L3 check no more than the JVM does; this is the maximum." While
running, an operation checks only its own operands, at its own place (a null pointer, an array index, a type that does not fit
in a cast or in an element written to an array, integer division by zero, a negative array size, the end of the stack or memory).
"The types of operands, reading a local place that has no value yet, access, and writing to a constant by name are checked by
compiled L3 once, when the code is compiled. [...] The interpreter checks them when it reaches the operation." "There are no
other automatic checks. A check is no separate pass, leaves no record and sends no message." And: "A check that the program
itself writes (`satisfies`, `required`, `test`) is its own code and keeps its rules."

So the design below **leaves no room for L3's checks**: no field, flag or hook for them in the graph or in the walk. What the
walk keeps (`place`, `sort`, `static`) is what writing needs.

Acceptance (work_plan, 16 December): the `expression-`, `binding-` and `forms-reference` trees, and the lowered count does not
fall below **2366** (87 refused at `8e4654584`). Nothing new is repaired in Binding or Expression meanwhile.

**Version 3** (19:50): Opus approved this as the plan (Q1, Q4, Q6 answered, stage 0 and stage 1 to start for the built-in signs, window Q first on the
machine); fable_pc ruled on the rest (FABLE-ONE-PASS-RULINGS-1216: five answers, five corrections); both are written into the sections below and recorded in section 8.

## 1. What the kernel does now (read, not guessed)

| Stage | Module (lines) | What it holds while it runs |
| --- | --- | --- |
| field reader | `fields.lm2` (1447), `parser.lm2` (1772) | a stack of contexts (`Fields kind`: item, list, colon, group, call, square, depth, run, mix, quoted) so that the depth of the source never takes the C stack; **flat fields** in each list; the comma never reaches the graph |
| settle | `builder.lm2` (852) | after the whole graph is read, every Structure after those inside it: `name :T value` whose TYPE admits the value becomes a `{type value}` record under the name; else it stays ONE cell (`declaration`) that "THE reader" (`Builder arena_place_declared_to_ref_lmx`) reads |
| Binding | `binding.lm2` (4708), 25 records in `layout.lm2` | a walk of each method over the flat fields; a frame (`BindingFrame`, about 40 fields) per open list; a **log**: `BindingList`, `BindingField {slot, class, after, opens}`, `BindingResult` rows keyed by slot; level indexes; the name index (window N) |
| Expression | `expression.lm2` (1467) | groups the LOG of each list into `ExpressionNode`s (forms `operand infix prefix suffix subscript conditional separator head`), roots per list, two stacks (`operands`, `steps` with a strength), 64 rows of signs; refusals E1 to E21 |
| Typing | `typing.lm2` (1297) | a post-order pass over those nodes: TYPE, owner, levels, kind, sort and the static integer of each node |
| Lowerer | `lower*.lm2` (about 6000) | reads the nodes through about 230 accessor calls (`Expression walk_node_*`: slot 69, form 41, right 25, left 24, root 22, opened 11, roots 11, ...) and about 130 reads of Binding's rows, and writes L1 text with a stack of what is left to write |

Four walks over every expression (Binding's scan, Expression's grouping, Typing's post-order, the Lowerer's write), and a working
graph beside the graph. The measured cost (P2, 35 gdb samples of the census exe): Binding 26 of 35 samples inclusive, Names 16,
Printer 12, Operand 9, Lower 8; the census takes 145 to 154 s for 2453 methods.

**Why the repairs keep coming.** Expression groups a *log*: it never sees the characters. Everything the reader knew while it read
(what stands before, whether a sign adjoins its operand, whether the field before it ended a group) has to be rebuilt from
`class`, `after`, `yields`, `suffixed` and `before_kind`. Rule A, the postfix role from the table of signs (h3) and the address
Frame (`addr`) of today are three such rebuilds. grammar §3.2 says the grouper "determines operation boundaries from adjacency,
spacing and registered forms"; the reader has adjacency and spacing in hand, and the log has lost them.

## 2. The reader

### 2.1 Data (no new record type)

* Everything is `KernelLmx {parent, length, storage}` and `{type value}` records. An **operation** is a Structure **named by its
  sign** (the name bound to the address by `Names arena_address_record bind`) with one or two slots: this is exactly what
  `SyntaxGraph arena_parent_name_left_right_count operation` already builds, and grammar §3.2: "The operation head retains its name
  and its body retains one or two operands. Thus `counter++` has head `++` and one field `counter`."
* The conditional is the Structure `?` of three positions: the condition and the two branches, with no group inside (fable_pc, FABLE-CONDITIONAL-1216, final; the author:
  «Ну в структуре с таким именем три подструктуры -- так же?»: it carries the same facts, and one Structure less; the method still gets the condition and only the
  chosen branch). A path `a\b\c` is ONE Structure named `\`
  whose slots are its members (`SyntaxGraph arena_parent_items_count path`: "A single path Structure, named backslash"), not a
  nest of binary nodes. A leading `\` selects the lexical scope (`\state`) and a standalone `\` denotes it (grammar 6.1); the prefix
  dereference is withdrawn (rules §6, §7), so a one-slot `\` node is the scope step, never a dereference. A call is the Frame it already is (head and body list); a user operator word `a plus b` is a Structure named
  `plus` with the two operands, the shape of `plus: a b` (semantics 7.6.1: one common argument sequence for every operation).
* An operand is whatever the reader appends today (atom, literal record, group, square, Frame, `declaration` cell). Only
  operations are new.
* `parent` is the one link both readers and walks use: the parent of a completed operand is the operation that holds it, or the
  list. The chain upward from the last operand is the right spine; no stack of pending operations is kept.

### 2.2 State: the stack of contexts, nothing beside the graph

**Superseded by section 10** (the reader is written new and small; `Operations` is not hooked into `Fields`). What follows says what the append rules need; section 10 gives the records.

The stack of contexts exists (`fields.lm2`, "a stack of contexts, so the depth of a source never takes the depth of the C stack").
A context for a list gets three more fields, freed with the context: `last` (the most recently completed operand, 0 at the start
of an expression), `hole` (the node and the index of the one empty operand that waits, 0 when none waits), `wait_depth` (a `.(E)`
modifier waiting for its operation). Where a path grows by a step the hole is a (node, index) pair, not a raw pointer, because the
storage of a path is reallocated.

### 2.3 The append rules (each from the table of signs: priority, rightward, threshold, uses)

**The heads of the unary uses** (fable_pc, FABLE-UNARY-SIDE-1216, final, from the redesign of Astra: «Унарная операция хранится структурой с головой
оператора и одним операндом» and «Унарная операция имеет одного ребёнка, двусторонняя — двух»; OPERATION_FORMS.md, 1). A two-sided operation is the
sign with two operands; a prefix one is the sign with one operand (`-`, `+`, `!`, `~`, `@`, and `\` for the lexical scope); where one sign has two unary
operations they have two heads: `++var` and `var++`, `--var` and `var--`, and `var@` for the dereference (final, fable_pc: after the pattern of `var++`; the redesign
has no name for it, and where a rule or an existing pattern gives the answer it is decided without asking the author). The form of a registered operator comes from its template: left/right 0/1 is prefix, 1/0 suffix,
1/1 two-sided. An empty position, while an operation waits, is the record of the absent pointer TYPE that `Graph arena_parent_count create` gives every slot.
The heads are made and read in four small methods of `kernel/operations.lm2` only (`usage`, `sign`, `prefixed`, `suffixed`).

The strength of a node on the spine is a function of its head and its operands, so no flag is stored in the graph: a path of two members or more, named by the
step `\`, has the priority of the step; a conditional, named `?`, has 15; any other node of one operand is a prefix node and has the threshold of its sign; any other
has the priority of its sign (the sign being the one that the head stands for: `++var` stands for `++`). A suffix node (`var++`, `var--`, `var@`) is complete when
it is made and becomes the last operand, so it never stands among the ancestors of it. The rule "ascend through the parent while it pops" below is the loop
`Expression walk_priority_rightward_to_int reduced`, written on parents instead of a stack.

```text
pops(p, sign):  strength(p) > priority(sign)
                or (strength(p) = priority(sign) and sign is left-associative and p is an infix node);
                an open conditional (its second slot is empty) is never popped by a sign, only closed by its colon.

value v        hole waits  ->  fill the hole;  v.parent := the node
               nothing waits -> v is appended to the list as the root of a NEW expression   ("a value after a value")
               last := v

prefix sign    like a value: an operation of one operand (head: the sign, `++var`, `--var`); hole := its operand
               (a prefix sign when nothing waits begins a new expression: f(a -b) has two actuals, a and (-b))

suffix sign    needs last and nothing waiting (else E7);   t := last
               ascend:  while parent(t) is not the list and strength(parent(t)) >= priority(sign):  t := parent(t)
               wrap t in a new node of one operand (head `var++`, `var--`, `var@`) in place of t;  last := the new node

infix sign     needs last and nothing waiting (else E7);   t := last
               ascend:  while parent(t) is not the list and pops(parent(t), sign):  t := parent(t)
               make n with slot0 := t, put n where t was (in its parent's slot, or as the root in the list), hole := slot 1 of n

?              ascend while strength(parent) > 15 (a right-associative sign, so an equal one does not pop);
               n := conditional of three positions with its condition t;   hole := position 1 (the first branch)
:              ascend from last through every ancestor until a conditional whose position 2 is empty;
               none in the list: in a square it separates the parts of a slice, elsewhere E5; an empty first branch is E3;
               hole := position 2 of that conditional
step \          as an infix sign (it adjoins both sides), after the ascent: if t is a path node, the next member is appended to it (no new
               node); else a path is made with t as its first member; hole := the next member. A leading \ glued to a word is the
               lexical-scope step (`\state`): a node of one operand named \, no dereference.
, or the end   nothing may wait (else E7, a conditional with an empty second arm E4, an open one E1);
               the ascent closes every ancestor (this is where a built-in sign over finished records is folded, 2.5)
```

Worked, with the priorities of `Expression binding_to_ref_walk make` (`+ -` 100, `*` 110, `**` 131 right-associative, prefix `-`
threshold 130, prefix `@` 160, suffix `@` 155, `:=` 10 right-associative, `?` 15):

* `a + b * c - d`: `+` wraps `a`; `b` fills; `*` finds the parent `+` (100) not popping (110) and wraps `b` inside it; `c` fills; `-`
  ascends through `*` (110 > 100) and through `+` (100 = 100, left-associative, infix) to the list and wraps the whole: `((a + (b * c)) - d)`.
* `-a * b` is `((-a) * b)` (threshold 130 pops for 110); `-a ** b` is `(-(a ** b))` (130 does not pop for 131). Both are what the stacks give today.
* `@x@`: the suffix `@` (155) ascends through the prefix `@` (threshold 160), so the result is `((@x)@)`, as the comment in `make` has it.
* `c ? a : b + 1`: `?` makes the conditional with `c`; `a` fills slot 1; `:` finds the open conditional and aims the hole at slot 2; `b + 1` builds under it.
* `x := y := z` nests to the right (equal priority, right-associative: no pop): `(x := (y := z))`.

**Fixity comes from adjacency, not from what follows.** The use of a sign (prefix, suffix, infix) is told by the characters:
glued to the next operand only: prefix; glued to the one before only: suffix; spaced on both sides (or a line break that lets the
expression continue): infix; glued on both sides: refused (`a-b`, `x:=5`: "are errors"). The contexts already look at such
neighbours (`Fields leading`: a colon after a blank; `based`: a base after the square; `squared`: a square glued after a word). This removes the class of what *follows* (`Expression walk_from_to_int ahead`,
`Operand left_right_allowed_to_int usage` with its `right` argument) from the sign decision altogether: the sign decision then needs the use the characters
tell and the uses the table allows for the sign (E7 where it allows none). A standalone `@` is the TYPE `@` except as the postfix
after a group, a call, an element, an exact name or `++`/`--` (rule A, unchanged).

**Four exceptions** (fable_pc, from the grammar; the author: «Унарные операторы примыкают всегда. Двусторонние всегда с пробелом» and
«Точней не с пробелом а с допускающим продолжение выражения разделителем»):

1. The step `\` adjoins on both sides and is no error: "The entire path is attached" (grammar 6.1).
2. `.(E)` belongs to the sign after it: the adjacency of the sign is measured from the dot (`a .(2)+ b`); the result is "one Structure
   headed `.` with two fields", the depth expression and the operation (grammar 5.6).
3. A sign alone in its list stays an atom, not E7: `[*]` is "Structure `[` with the atom `*`", and so is `[*(1:0)]` (grammar 5.7).
4. A Frame headed by a sign directly in a square keeps its fields as written, without grouping or folding: in `[/: 0=0]` the `0=0` is a
   pair of axes, not a comparison (grammar 5.7). The context of such a body is a **raw list**: the append rules are not applied in it.

### 2.4 The other forms

* **Declaration `x :T value`.** `:T` after a name finds `T` back and up: system TYPEs and pointer heads at once, TYPEs read earlier,
  and the enclosing Structures (a record that names itself: `next :@Node` inside `Node`). Where `T` is found, a `{T value}` record is
  written under the name and the declared value fills its slot as an operand (`hole`). Otherwise the declaration stays the ONE cell it
  is today and **the walk decides by the role** (fable_pc, from semantics 7.1): in CODE a later sibling is allowed ("A method
  described earlier in DATA can use a later sibling after that DATA has been completed"); in DATA it is refused ("An unresolved word
  does not retroactively become a reference because a matching declaration later appears"). The author's general rule for records
  (`LMX_blog/2026-12-08-record-when-it-compiles.md`): a record is written only where it can be, otherwise the form stays a tree.
  One rare case: `T` is found at an outer level while a nearer level, still open, declares `T` later; the corpus count of it is
  printed, and at 0 no rule is needed. The number of cells that stay is printed too.
* **Groups, calls, squares, Frames** are lists of their own on the stack of contexts; a finished one is a completed operand of the
  context below (`Fields ended`/`hand`). A square **glued to the expression before it** is its index (`arr[`, `f(a)[i]`, `m[i][j]`);
  a separated square is a value of its own (`a [i]` and `f(a) [i]` are two values; grammar 2.5). `f(x)` and `.(E)` (a depth modifier
  waits in `wait_depth` for the operation after it; none follows: E9) keep the shapes the parser gives them.
* **User operators** (CORE section 8; the author, 17 December, [the graph and the expressions without translation](../../../LMX_blog/2026-12-17-graph-and-expressions-without-translation.md)):
  a user operator is resolved through the operator table; its operators are registered and compiled before the graph that uses them is built, so the
  reader finds the registered sign in the table and a definition never serves the build it stands in. (The sentence that stood here, «a registration is an
  ordinary declaration, effective from its place onward», came from a letter of fable_pc and is withdrawn: CORE does not say it.) No kernel module uses
  one; only `tests/registry_check.lm2` does, so they are the last form (F6).
* **Comma, semicolon, blank line, `;`**: as today (`Fields separator`, `commaed`): they close the expression and are never stored.

### 2.5 Closing and folding

An operation is **sealed** when the ascent passes it (a sign that pops it arrives) or when its list ends. At that moment, if the sign
is built in and every operand is a finished `{type value}` record, the node is replaced by the record of its value (`x :int (2 + 2)`
is `{int 4}` under the name `x`). That is `Static` (588 lines) moved to where the operation closes. A fold that has no value
(division or remainder by zero, a shift by a count out of range) is not folded and not refused: the node stays, and L3 or the
interpreter meets it at the operation (JVM: division by zero). Where the walk needs a static value and the operation has none
(an extent), it cannot write the array TYPE: that refusal is the walk's (3.5).

### 2.6 What the reader refuses (only what it cannot read)

E1 a `?` without its `:`, E2 a `?` without a condition, E3 an empty first arm, E4 an empty second arm, E5 a `:` closing no `?`
outside a square, E6 a third slice separator, E7 a sign that no use of it fits here (nothing before, or a waiting operand: `a * * b`; a sign alone in its list is an atom, not E7), E9 a `.(E)` with no operation.
That is eight of the rules Expression carries; each has a record in `expression-reference.txt`. Besides them, **a literal that cannot be
written as a finished value of its TYPE** (`x :uint8_t 300`) is refused by the reader: it cannot write the record (fable_pc).

## 3. The walk

### 3.1 Contract

```text
walk(node) -> WalkType      WalkType { type, owner, levels, kind, sort, static, place, start }
```

`type`, `owner`, `levels`, `kind` and `sort` are what Typing assigns today (`ExpressionNode`: `type`, `owner`, `levels`, `kind`,
`sort`, `done`); `static` is `StaticValue` (state, sign, magnitude) for what is a static integer without being a literal
(`sizeof`, `sys alignof`, a name of a constant); `place` tells whether the node denotes a place (a variable, a member, a
dereference, an index): the one thing assignment and address need to write their text; `start` is the offset in the L1 buffer
where the text of this node began, so that a parent which needs a conversion around a child inserts it there, once. A node
returns its `WalkType` into the frame of its caller; no node stores a TYPE in a table.

The walk is **plain recursion that returns the `WalkType` to its caller** (fable_pc; the explicit stacks of the present Lowerer came
from the bootstrap, and the author asked since when the bootstrap shapes the architecture). The reader keeps its stack of contexts,
because the depth of its input is the depth of the source. Before the walk is written one probe checks that the bootstrap carries
recursion through two methods of one group: `recursive_group_cycle.lm2` (`k3-flow` `c3cc0ac72`, window Q2). The walk replaces Typing's
pass, the Lowerer's stack of "what is left to write", Expression's tables and the numbering of nodes.

### 3.2 Names, back and up

One lookup, `Visible find(walk, name)`, replaces Binding's scans: **back** along the preceding slots of the list the word stands
in (CODE: a local is seen after its declaration; DATA: the whole level is seen from a method body, and only the earlier fields
from a declared value inside the DATA), **up** along `parent` through the lists, the Frame, the group, the module and the roots;
then system words, doors (`c.x`) and `sys` forms. The rules are P3 §3.1 (`design/stage-3-translator/P3-BINDING.md`), the repeated
declarations of 13 December (an explicit `(i)` prefix, B5) included. The level index (`BindingLevelIndex`) and the name index
of window N are caches derived from the graph, not logs of the walk, and stay. Operation nodes hold no declarations, so a
lookup passes them on the way up; the extra hops are the nesting of one expression.

### 3.3 Statements and forms

The statement forms are those the Lowerer writes today: declarations, `if`/`else`/`while`/`until`, `break`/`continue`, `return`,
calls and assignments as statements, `os:`, `sys` forms. The plan of frames, places and owners (`LowerOwner`, `LowerShapeFact`) is
made from the DATA before the body is written, as now; the walk reads it. **Calls**: the actuals of a call are matched with the
inputs of what it calls by the one counter of positions (semantics 7.6) while the call is walked: the named and positional actuals
fill the next position, a default stands where none is given. **Receivers** (`cast`, `sizeof`, `length`, `parent`, `os`,
...) are read by their word through the contract table (`BindingContract`), unchanged.

### 3.4 What it writes

The L1 text the Lowerer writes today, by the writers it has (`lower_text.lm2`, `lower_ref.lm2`, `lower_call.lm2`,
`lower_synth.lm2`), fed by the `WalkType` of the children instead of the node accessors. Where C does the conversion itself no
text is written; where L1 needs an explicit `cast:` the parent inserts it at the child's `start`. *I have not yet read how every
conversion is written in `lower.lm2`; section 9.*

### 3.5 What the walk refuses (only where it cannot write)

| Cannot write because | Rules now |
| --- | --- |
| a name leads to no address | B1, B2 (a path step with no member), B3 (a step through a value that is no Structure), B5 (an ambiguous reference: which address?), B10 |
| a head is not callable, a signature is no description | B6, B7 |
| no branch of `os:` can be chosen | B8 |
| a call cannot be written: an actual names no input, fills one twice, too many, a positional after a named | E10, E11, E12, E13 |
| a form takes a fixed number of expressions and has another number | E17 |
| the TYPE of an array cannot be written: an extent is not a static non-negative integer or is a slice | E14, E18, E20, E21 |
| a form this walk does not write yet | B9 (and the form's own refusal, until it is written) |
| a left side of `:=`, or the operand of `@`, is no place: there is no address to write to | E8 |
| the conversion table has no way from the TYPE of the value to the TYPE of the place; the value is not examined; a TYPE is a value of TYPE `lmx`, so E15 needs no rule of its own | E16, E15 |
| a direct call does not supply a `required` input: the source shows it (author, 5 December: «"required" требует чтобы аргумент передавался _явно_ _в любом_ случае»); nothing is emitted for it; through a reference compiled L3 and the interpreter check before CODE, native L2 does not | E22 |

## 4. What goes, what stays

**Goes**, in this order and only when the old path is no longer used for any method: the Binding log (`BindingList`,
`BindingField`, `BindingFrame` class/after/yields/suffixed/before_kind, `BindingResult` rows); Expression (`ExpressionNode`,
`ExpressionRoots`, `ExpressionStep`, `ExpressionWalk`, the grouping and E1 to E21 as a list); Typing as a pass; Static as a pass;
`Operand` classes as the decision of a sign; the **pass of Builder over the finished graph** (`Builder graph`, `settle`, `literal`: the reader writes the literal records and the declared values itself, 2.4; the classification of a TYPE head stays as a helper of the reader and the walk); and **`Flatten`**, the temporary adapter of stage 1 that feeds the old path from the new graph, which is deleted with the old path at stage 4 (it is no part of the design, only of the transition).

**What the limit takes out of native L2**: the flow pass (a read of a place that has no value yet: `automatic-check-limit`, second
bullet; out of the bootstrap's translation today) and every check that would only run when an operation is reached. **What it does
not take out**, by fable_pc's reading: "The translator rejects known incompatibility" (CORE §4) means every translation, L2 included
(the author, 29 November: «транслятору придется пользоваться тем что есть, то есть ругаться на любой найденный satisfies=0»). That is
no check in native code; there is nothing to write. So E8 (a left side that is no place has no address), E16 (the conversion table
has no way from the TYPE of the value to the TYPE of the place; the value is not examined) and E15 (dissolved into the table) stay
as refusals of the walk, and E22 stays for a direct call (3.5). The walk keeps `place` where it writes an assignment or an
address: information for writing. The reference cases that expect E16, E15, E8 (25, 10, 8 records of `typing-reference.txt`) are
read against these rulings, not rewritten wholesale.

**Stays**: Names, Types, the registry of operators, the Lowerer's text writers and its plan of frames and places, Printer (which
prints operation nodes in operator form, so text to graph to text is the identity), the level and name indexes.

## 5. The plan, beside the old path

There are two seams. The reader changes the **graph**; the walk changes the **writer**. Each is landed with the old path alive.

**Stage 0 (days).** Measure, before writing, from the sources: for each form the number of methods that use it, from the census
(how many expressions of each node form and receiver). A first estimate by pattern from the sources of `kernel/` and `tests/`
(2430 methods with a body; counts by a pattern, so approximate): a call in 2114, a path step in 2220, `if`/`while` in 2023,
`cast`/`sizeof`/`length` in 1337, `:=` in 1511, an address `@x` in 1257, a square in 807, a postfix dereference in 674. By the *rarest form in the method*:
84 methods use only names, literals, signs, `:=` and `return`; 67 add control and paths; 689 add calls; 253 add squares; 1337 use
`cast`, `sizeof` or `length` with the rest. So the measure of progress is **the share of expressions written by the new walk**, not
the share of methods, until calls, paths and the three receivers are in.

**Stage 1a: the reader builds operations (the main line).** *Section 10 replaces the hook of point 1 and the order of 1a and 1b: the new reader comes first, then the rules, then the records.*
1. A module `Operations` holds the append rules of 2.3 (about 400 lines) and is called by `Fields` when a field is appended. (Superseded: it is called by the new reader, section 10.)
2. `Flatten`: the in-order text of an operation graph back into the flat fields the old Binding reads (a composite name for a glued
   prefix, the atoms of a path, the squares), built per method only for the methods the old path still writes. About 150 lines.
3. Printer prints operations in operator form.
4. Acceptance, all on the corpus and with no machine other than the usual windows:
   (a) the **round trip**: for every list of the 192 modules and for the 1100 + 150 + 10 records of `parser-set-`, `parser-stream-`
   and `parser-output-reference.txt`, `Flatten` of the new graph prints equal to what the old reader printed (the old references
   are the oracle of the flatten, byte for byte);
   (b) the **grouping**: for every expression of the corpus the tree of the reader equals the tree of Expression (a canonical
   bracketed text compared in a test, `tests/onepass_check.lm2`), E1 to E9 on the same cases; a difference is decided from the rule
   (grammar §3.2, the table of signs), never from the output;
   (c) the 213 of 1100 records of `parser-set-reference.txt` that print a sign as an atom (and 4 of 10 of `parser-output-`, 15 of
   150 of `parser-stream-`) print an operation node and are **rewritten from the rule**, each with the quote, the flatten of the
   new text being the old text.
   Lowered count: 2366 or more, text of the L1 unit unchanged (the old path is fed by `Flatten`).
   Not in 1a: the raw list of exception 4 and the depth modifier are written with the first form that needs them, with their own cases.

   **First slice (written, to run in a window):** `kernel/operations.lm2` (the append rules, `OperationList` in `layout.lm2`) and
   `tests/onepass_check.lm2`. The test reads the sources of `expression-reference.txt` as `ExpressionCheck` does, and for every list of
   the CODE that Expression grouped and that holds no square, depth modifier, word that names an operation or sign without a node, it
   reads the same fields a second time with Operations, giving each sign the use that Expression's node says, and compares the two trees
   in the notation of `ExpressionCheck`. That tests the order of the reductions alone; the fixity from the characters is the next slice.

**Stage 1b: the reader writes the records.** The reader writes the literal records, the `{T value}` records and the declared values
itself (2.4), and the pass of Builder over the finished graph (`graph`, `settle`, `literal`) goes, so that there are not two passes.
Acceptance: the printed graph of the corpus unchanged where the TYPE is known back and up, the cells that stay counted and printed
with the rare nearer-level case, the reference cases of the Builder (`BUILDER-CASES.md`) unchanged.

**Stage 2: the walk in shadow beside the old Lowerer, by forms.** For every expression the old path lowers, the new walk types it
and writes its text; the two texts and TYPEs are compared; a difference is a finding (and is decided from the rule); the old text
is still the one used. Forms in the order of what unlocks the most expressions: (F1) names, literals, signs of all kinds, `:=`,
conditional, groups, `return`; (F2) `if`/`while`/`break`, paths over records, `@`, postfix `@`, `++`/`--`; (F3) calls (the counter
of positions, defaults, named actuals), `Group\method`, doors; (F4) squares (index, slice, Array literal); (F5) `cast`, `sizeof`,
`length`; (F6) the rest: callbacks, synthetic calls, user operators, `::`, `depth`. Each form is accepted when the shadow compares
equal over **all** 192 modules, and the number of compared expressions, the number refused as "not written yet", and the census
time are printed with the census.

**Stage 3: the switch.** Per method, where every expression is written by the new walk and the shadow has had no difference over
the corpus for that form, the new text is the text. The number of methods switched rises with the forms; the lowered count must
not fall below 2366, and a method the new walk refuses and the old path writes is counted.

**Stage 4: the removal** (section 4). The references of Binding, Expression and Typing are retired or rewritten for the walk; the
references of the parser stay (stage 1). The census must time at a fraction of today's: no log, no second grouping, one walk.
**`Flatten` is removed: a condition of acceptance** (Opus, fable_pc).

## 6. Why this order

* The reader first, with `Flatten`, because it gives a differential test at the scale of the whole corpus **without any
  semantics**: the grouping of every expression in the kernel is compared with Expression's before anything else is touched, and
  the round trip is checked against the old references.
* The walk in shadow, because the L1 text of the whole kernel is the oracle of the migration, not of the language: a difference
  is read against the rules, and the references are written from the rules.
* Nothing in Binding or Expression is repaired in the meantime: each is read, not changed, until its removal.

## 7. Cost and risks

* **Stage 1a** is small in code (about 600 lines) and large in references (232 records rewritten by hand from the rule); **1b** moves Builder's passes (about 850 lines) into the reader.
* **Stage 2** is the bulk: the lookup (about 1500 of Binding's 4708 lines), Typing's rules (about 900 of 1297), the writers' inputs
  (about 230 accessor calls and 130 reads of rows). It is the only stage where the old code is not just moved.
* **Forward references of TYPE names** cannot be settled at read time; they stay cells and the walk decides by the role (2.4: CODE
  allows, DATA refuses). The count of cells that stay is a number to print.
* **Adjacency** is only as good as what the contexts keep of it. Today a glued prefix and its word are ONE field with a composite
  name; the reader must see the sign and the word separately at read time (it sees the characters), and `Flatten` must rebuild the
  composite for the old path.
* **User operators**: found in the operator table, registered and compiled before the graph that uses them is built (CORE section 8): no problem of the one pass.
* **Time**: the old path and the walk run together during stages 2 and 3, so the census is slower than today until stage 4.

## 8. Rulings, and what is open

Opus: Q1 the operation named by its sign with one or two operands (grammar §3.2); Q4 a record only where it can be written, otherwise the
form stays a tree and the walk resolves a forward TYPE (the author's rule of 8 December), printing the number of cells that stay; Q6
zero differences per form over the whole corpus, lower_run values unchanged and the lowered count at least 2366 at every switch; user
operators (F6) come last; window Q first.

fable_pc (FABLE-ONE-PASS-RULINGS-1216): (1) fixity from adjacency alone, with the four exceptions of 2.3; (2) the
conditional of three positions (the condition and the two branches, final after FABLE-CONDITIONAL-1216) and the path as ONE `\` Structure (rules §1, §6); (3) a user operator is registered and compiled before the graph that uses it is built, and the reader finds it in the operator table (CORE section 8; the first reading of this letter, «an ordinary declaration effective from its place onward», is withdrawn); (4) a forward TYPE: the record where `T` is visible back and up, else the cell, and the walk decides by the role; (5) E22
refused for a direct call; (6) E8, E15, E16 are translation refusals because "the translator rejects known incompatibility"
means every translation, E16 by the conversion table for the pairs it names; between integer TYPEs, and for a literal out of its TYPE, there is no E16 any more: the built-in conversion keeps the low bits (LMX_semantics 2.6, OPEN-NUMBER-1217). Corrections A to E are in the text:
a separated square is not an index (2.4); the prefix `\` is no dereference and the doubled backslash is gone (2.1, 2.3); Builder's
pass goes (4, stage 1b); the walk is plain recursion (3.1); `Flatten` is removed at stage 4 as a condition of acceptance.

**Open**: the shape of the depth modifier in the graph (`.(E)op` is one Structure headed `.`: does the infix operation keep its operands
inside it, or stand beside it?); whether the members of a path hold the names as written or ready pointer records at read time (9).

## 9. Evidence, and what is not verified

**Evidence from a scratch prototype** (Python, run before the order to write only L2; never committed, deleted). The append rules of
2.3 on the parents were run beside a port of the stack grouping of Expression (`operation`, `question`, `colon`, `operand`, `finish`,
`reduce`, `reduced`), on the same tokens with the same fixity: on every sequence of up to five tokens out of seventeen (1.42 million,
prefix, infix and suffix signs, `?`, `:`) and on 400 000 random sequences of 6 to 14 tokens the two gave the same trees; the rule of the
refusal differed only where two faults stand together (a question mark that waits, then a sign). The claim of 2.3 that a node of one operand
among the ancestors is always a prefix node held in every run. On the 73 cases of
`expression-reference.txt` that a prototype with the fixity from adjacency could read, 55 gave the expected tree. **The other 18 are
not faults of the rules:** eight references contradict grammar §3.2 and are to be **rewritten from the rule, quoted**: `prefix_power`
(`- a ** b`), `group_power` (`(- a) ** b`), `prefix_chain` (`- - a`), `prefix_not_bitnot` (`! ~ a`), `prefix_increment` (`++ a`),
`suffix_then_value` (`a ++ b`), `suffix_end` (`a --`), `minus_binary` (`a -b`, expected `(- a b)`; grammar line 408: `f(a -b)` is two
arguments): "A unary operation always adjoins its operand: neither a space nor a line break may stand between them" and `1 +2`
"contains a separate `1` and unary `+2`, not addition"; likewise, found by reading, `call_one_sum` (`f(a -b)`) and `cast_minus`
(`cast: int - 1`). Two are refusals by class (`refuse_type_product`, `refuse_assign_a_type`): the reader groups, the walk refuses.
Three print a glued sign inside the atom (`suffix_deref_word`, `address_then_deref_word`, `address_glued_then_step`), which `Flatten`
rebuilds. The rest were artifacts of the prototype's own reading of a head colon or of a line continuation.

**Not verified:**

* How `lower.lm2` writes each conversion (where a cast is inserted and where C converts alone): 3.4 rests on `start` and has to be checked against the writers.
* The exact set of fields the contexts keep about adjacency (`leading`, `based`, `squared`, the `Fields flag` group): 2.3 needs the neighbours of every sign, and I read the names and comments of the methods, not all their bodies.
* `::` and `.:` in the append rules: stated for the other signs only.
* The members of a path at read time: grammar 6.1 says the ordinary slots of its `storage` "contain pointers"; I keep the names as
  written and leave the pointers to the walk. `SyntaxGraph path` takes ready pointer records "or expression Structures that will
  produce pointers in frame"; whether the reader should write them is open.
* How a glued prefix is stored today (composite name) in every case; `Flatten` has to rebuild exactly that.
* The share of expressions per form: estimated by pattern from the sources (stage 0), not counted by the kernel.
* Whether any consumer other than the Lowerer reads Expression's nodes (the census, the L1 checks): I counted accessor calls in `lower*.lm2` only.

## 10. Addendum: the reader is written new and small (16 December, evening)

**Order** (Opus, from fable_pc, FABLE-ELEMENTARY-READER-1216; the author: «вот следовали бы вы архитектуре с такой же дотошностью»). `Operations` is not hooked
into `Fields`. The one-pass reader is written new and small, **beside the old one**; the append rules of 2.3 are its core. The old reader stays until the trees are
equal; then `scan.lm2` (1602 lines), `parser.lm2` (1772), `fields.lm2` (1447) and Builder's pass (852), about 5 700 lines, go. This section replaces 2.2 and the
hook of stage 1a; sections 3 to 9 stand.

### 10.1 Why the present reader is big, and why the new one need not be

The present reader has 12 records with 169 fields (`P0Stream` 65, `P0Layout` 24, `P0Context` 23, ...), because it can stop at any byte and go on when more bytes
arrive (`parse_begin`, `parse_append`, `parse_continue`). No kernel module does that: `parser_service.lm2:102` hands over the whole text (`parse_borrowed`), and
nothing in `kernel/` calls the other entries or `parse_file`; only `tests/p0_colon.lm2`, `tests/parser_set.lm2` and `tests/parser_stream.lm2` read a text in parts (to check that every split
gives the whole). With the text whole nothing is carried between calls, and the look-back and look-up of CORE §8 are positions in the text and the chain of open
lists. Grammar-check row 12 (portions in streaming reading) holds trivially; the cases that only split a text into parts fall away.

### 10.2 The two records

```text
Reader                                           # one per read: where the pass stands (12 fields)
    text :@char, end :size_t                       # the bytes, borrowed, and where they end
    at :size_t, line :size_t                       # the position, and the number of the line it is on
    arena :@KernelArena, scratch :@KernelArena     # the graph; the scratch of the open lists, freed at the end
    open :@ReadList                                # the list on top; the others are reached by `below`
    columns :@size_t, column_count :size_t, column_room :size_t
                                                   # the columns that made the levels: one run, a bracket's levels after its base
    code :int, fault :size_t, message :@char       # the refusal: its code, its position, its words (line and column are counted from the position once, when reported)

ReadList                                         # one per open list: a level, a bracket, a head's body, a run (about 15 fields when every form is written; form (1) has 10)
    below :@ReadList                               # the list under it
    kind :int, closer :char                        # root, body, declaration, bracket or run; the sign a bracket waits for
    head :@KernelLmx                               # the name its Structure takes (a Frame's head, or the parts of a composite), 0 for a group
    level :size_t                                  # its first level: an index into `columns`
    values :@@, count :size_t, room :size_t        # the roots read so far (a name is bound to its value when the value is made: Names keys its relation by the address of the value)
    last :@, holder :@KernelLmx, waiting :@KernelLmx                  # the append rules (2.3): the last operand, the operation that holds it, the one that waits for an operand
    segment :size_t, mark :int                     # the first root of the segment a `;` has not wrapped; something stands since the last separator
    slot :size_t, line :size_t                     # the place kept for its Structure in the list below; the line it was opened on
```

Why each field, and what is **not** kept (a reason is asked for every further field):

| Field | Reason |
| --- | --- |
| `text`, `end`, `at` | the whole text is in hand; every look-ahead (the next line's level, the end of a quote) is a position in it, and a nested document is a range of the same text |
| `slot` | a list takes its place in the list below **when it opens** (a field with no value yet), as the old `P0Level.slot` does, so that a comment at a shallower level, which goes to the list below at once, stands after the Frame it follows in the written order, and the Structure is written into its place when the list closes |
| `line` (reader and list) | a colon Frame opened on the line being read is a **short form**, the one `;` closes; on a later line it is a vertical body, where `;` parts segments (grammar 2.3). One number each, no flag to clear |
| `columns`, `column_count`, `column_room` | a deeper indent opens one level whatever its width, a dedent must come back to a column that made a level (code 17); a bracket's first indented line gives its level 0, so a bracket starts a fresh run after its base and truncates back at its closer |
| `open`, `below` | the stack of open lists; "up" in CORE §8 |
| `kind`, `closer` | `closer` tells a bracket from a level and what closes it; `kind` tells how a list ends: a body by a dedent, a fence, a blank line, `;` (short) or the end; a **declaration** body (`name :T value`) also by a comma; a **run** by the first space or sign |
| `head` | a Frame's name, or the composite name (the Structure of the parts) of a run |
| `level` | which line starts close the list (a level above it) and where a bracket's columns begin |
| `values`, `count`, `room` | the roots of the open list: a Structure has its length at its close, so they wait in scratch, as `P0Body` does (the only part of the old state this keeps); no name is kept beside them, because `Names` keys the relation by the address of the value (`arena_slot` is "compatibility at the caller boundary only; no slot-keyed storage"), so an atom is named when it is made and a Frame when its Structure is written |
| `last`, `holder`, `waiting` | the append rules; the position of `last` in `holder`, and the empty position of `waiting`, are found by looking at its two or three slots, so the old `index` and `slot` go |
| `segment`, `mark` | `;` wraps the roots since `segment` into one anonymous Structure; a separator with nothing since the last one (`mark` = 0) writes a skipped position; one number and one bit replace the field flags (`separated`, `semicolon`, `closed`, `skipped`, `comma`, `colon`, `prefix`, `blank`, `inactive`) that existed because the grouping came later |
| `code`, `fault`, `message` | one `refuse(reader, code, at, message)`; the codes of the old reader (1, 4, 5, 6, 8, 13, 17, 18, 19, 20, 23 to 27, 29 to 31, 33) arrive for the same texts at the same places |

**Not kept**: the layout line pass (`P0Layout`, 24 fields), the events and the pending delimiter, the queue of comments (`P0Comment`): **no look-ahead to the structure of a later line** (Opus, from the author: the reader sees back and up, not forward; FABLE-READER-LEVELS-1216): the comment lines of a run are passed over, the line after them gives the level they stand at no shallower than, and they are placed at once by looking back at the lists that stand open; a marker acts at the line it stands on, the stream in a stream (`P0Stream.under`), the fence and quote states (`P0Fence`, `P0Quoted`: a block
text, a raw comment and a quoted token are **one scan** from start to end in a local function), the soft and hard levels (`hard` is read only by `join`, whose loop closes the same
levels either way), the contexts' flags (`expect_field`, `headless`, `closed`, `returned`, `prefix_chain`, `after_count`, `implicit`, `depth_end`, `suffix`, `prefixing`, `disabled`, `leading`, `first`):
each answered a question the old reader had to ask because it read without looking back.

### 10.3 The one loop

```text
read(reader):                                    # the whole text, from `at` to `end`
    push(reader, root)
    while reader.code = 0 and reader.at < reader.end:
        if reader.at is the start of a line:  line_start(reader)
        else:                                 element(reader)
    finish(reader)                               # the end: close every list; a bracket still open is refused

line_start(reader):                              # the only place that reads columns and dots (grammar 2.4 to 2.7)
    a blank line            close the lists to the root (an open ( or [ : refuse 5), restart `columns`; a `;` segment ends
    `***` / `===` at col 0  one scan to the closing fence: a raw comment (a `#` field) or a block text (one field)
    a comment-only line     passed over with the others of its run; the line after them gives the level `level` they stand at no shallower than (a blank line and the end: 0); each stands at its own level `own` (the columns read, none pushed or popped): `own > level` closes the lists deeper than `own` and goes into the one on top, any other enters `level` as the line itself will; it opens no level that the line after it does not (FABLE-READER-1216: one loop, `place`)
    level := the dots, or the place of the indent in `columns` (a deeper indent pushes, a dedent pops; no match: refuse 17)
    close the lists whose level is above `level`;  a jump of more than one level: refuse 13
    a deeper line after a scalar opens an anonymous body; a body that had a tail on its opening line gets one anonymous body for its later lines
    `---` or dots alone     the marker acts at once, at level K: it closes the lists deeper than K and opens its anonymous list for the lines at K + 1; an anonymous list that a line opened and that got no field writes no Structure, and comments in it go to the list below (FABLE-READER-LEVELS-1216; grammar 2.6.1: a marker written after a scalar opens the anonymous Structure itself)
element(reader):                                 # whatever stands at the position
    skip spaces and tabs
    end of line   at := past it; line += 1       (a short form stays open: the next line_start decides)
    '#'           a comment to the end of the line; glued to a head or an opening bracket: the Structure is disabled, its name takes the #
    ',' ';'       separator(reader):  close the expression (nothing may wait: E7);  ';' closes the innermost short body, else wraps the segment;  mark = 0: a skipped position
    '(' '[' '{'   push a bracket list; glued after a value it is a call, an index, a part of a composite head (a run)
    ')' ']' '}'   the top must be the bracket that this closes (else refuse 33); close it; give its Structure to the list below
    '"' '\'' ... one scan to the closing quote (raw runs, escapes); marks in a string: `read_range` on each, the same reader called again
    ':'           glued after a value: that value is the head of a new body (push); spaced before a type glued to it: a single declaration (a declaration body whose first
                  field is the name before it); otherwise an atom
    otherwise     a unit: a run of pieces with no space between them (a word, a number, a series of `@`, a sign, a path step, `.(E)`, brackets);
                  a value goes to `give`; a sign goes to Operations by adjacency (prefix, infix, suffix; the four exceptions of 2.3)
give(reader, value):  Operations value (2.3): fill the waiting operand, or append the value as the root of a new expression
close(reader):        nothing may wait (E1, E4, E7); wrap the last segment if `;` made segments; make the Structure (`Graph arena_parent_count create`, `parent` of
                      each Structure root, the names); give it to the list below as one value, named `head`
```

The loop reads each byte once to build. What it looks at beside the byte it is on is **local and bounded**: the end of a line, the level of the next content line, the closing fence of a block text or a quote.
There is no pre-scan for the matching closer of a bracket (the old `Scan paren`/`bracket` find it first, once per bracket, and cost the depth over again): a bracket is a list on the stack, and its closer closes it.
A bracket the closer of which is missing is found at the end of the input or at a blank line, as the old reader does.

### 10.4 Where each form lives

| Form (grammar) | Where | State it uses |
| --- | --- | --- |
| levels by dots or indent, blank line, `---`, a line of dots (2.4, 2.6) | `line_start` | `columns`, `level`, `below` |
| comment lines, `#name` disabled (2.7) | `line_start`; `element` | none |
| `head:` with a tail, vertical body, the wrap of the later lines (2.1, 2.4) | `element` colon, `line_start` | a `body` list, `line` |
| `;` and `,`, skipped positions, trailing separators (2.3) | `separator` | `segment`, `mark`, `line` |
| `( [ {`, calls, indexes, the adjacency of `a[i]` and `a [i]` (2.5) | `element` bracket | `closer`, `level`, `columns` base |
| strings, chars, numbers, raw quotes, block texts, raw comments (1.3, 1.4, 2.7) | local scans | none |
| marks `{...}` and marks in strings (2.8) | a bracket with `closer = '}'` (levels from zero); `read_range` in strings | the same two records |
| composite heads, `@`, `[n]@(m)T`, `(Model): p`, paths, `.(E)op` (4, 5, 6.1) | the run | `kind = run`, `head` |
| single declaration `x :T value` (4.1, 6.2) | `element` colon | `kind = declaration`; the record at 1b |
| signs, `?` and `:`, the path step (3) | Operations | `last`, `holder`, `waiting` |
| refusals | `refuse` | `code`, `fault`, `message` |

### 10.5 The plan, with its gates

The reader is written **by forms**, and a form it does not yet write is **refused as such** (a code of its own, `99`, never a tree that differs): the number of records it reads equal only grows, and a record read wrongly is a failure at once.

* **Oracles, all existing.** (a) `parser-set-reference.txt` (1100 records, each parsed, built by Builder and printed by `GraphDump`, or `REFUSED code line:column`), `parser-stream-reference.txt` (150), `parser-output-reference.txt` (10), each read **whole**; (b) `parser_random.lm2`, 16 seeds of 64 sources **written from the rules** with their expected dump (independent of the old reader) and the round trip through `sys\toLmx`; (c) the 192 modules of the kernel: the printed graph of each, old reader and new, equal; (d) the census at the end: lowered at least 2368, text of the L1 unit unchanged. A new test, `tests/reader_check.lm2`, runs (a) and (c) for the new reader and prints three numbers: equal, refused as not yet written, wrong (must be 0).
* **R0, no operations: the graph the old reader writes** (atoms, literal spellings, composite names, Frames), then Builder as it is. Order of forms: (1) root, levels by indent, atoms, `head:`, comments, blank lines; (2) brackets, calls, `,` and `;`, skipped positions; (3) dots, `---`, delimiters, the wrap; (4) strings, chars, numbers, raw quotes, block and raw comment fences; (5) composite heads, squares, paths; (6) single declarations, `.(E)`, `#name`; (7) Mix marks and marks in strings; (8) the rest of `rules`. Gate for each form: wrong = 0 on (a) and (b), then (c) for the modules that use only the forms written.
* **R1, the rules in.** The append rules of 2.3 (`kernel/operations.lm2`, written and checked against Expression's grouping on the 73 cases) are called by `give` and by the signs; `Flatten` prints the operations as the old atoms and composites; the 232 reference records that print a sign as an atom are rewritten from the rule, each with its quote (the plan of 5, (c)); `onepass_check` compares the trees with Expression's over the corpus.
* **R2, the records.** Literals and the declared values are written as they are read; Builder's pass goes (5, stage 1b).
* **R3, the switch.** `parser_service` calls the new reader; the old one is kept until the trees are equal over (a) to (d); then the removal above, with the tests that only split a text into parts.

### 10.6 What I have not verified, and what is open

* **The behaviour that is the old reader's, not the grammar's** (the author: «берите поведение старого парсера за эталон»): the width of a Mix mark as part of an indent, the first indented line of a bracket as its level 0, the wrap of the later lines of a body that had a tail. I read these in `parser.lm2` and reproduce them; whether each comes out the same is what the gates test, form by form.
* **Where the old reader looked forward, the new one looks back** (Opus, 16 December: "NO LOOKAHEAD. The author's reader sees back and up, not forward"; fable_pc, FABLE-READER-LEVELS-1216 and FABLE-READER-1216). (a) The old reader queued the comment lines and placed them when the next event's level was known. The new one passes over the run of comment lines, reads the level of the line after them, and places them by looking back: a comment line stands at its own level, but no shallower than the line after it. The one tree that differs from the old reader's is this: for comments at the levels 3, 2, 3 before a line at level 1 the third stays in the list of the second, not in the deeper list again (their order is kept). The references print without comments (`fields=N` counts none), so no count changes; a record that prints comments and pins the old place is rewritten from the rule, with its quote. (b) `---` and a line of dots at level K act at once (close what is deeper, open the anonymous list for K + 1; an empty one writes nothing), where the old reader let them wait for the next line's level. The records that depended on the wait are rewritten the same way. The one byte of look-ahead that reading a unit needs (what follows a word: `:`, `(`, `[`) is not a look-ahead to a later line and stays.
* **The run** (composite heads): the old reader decides the pieces of a head with five scans (`compact_piece`, `base_follows`, `counter_after`, `head_base`, `explicit_frame`). I have read their callers, not yet all their bodies; the run here is the same decisions taken by looking back and at the next byte, and form (5) of R0 is where it is proved or not.
* **A composite head against an operation**: `@Model` after `:` is a TYPE head (a composite name), and `@x` in an expression is the prefix operation. The reader cannot tell `return: @P0Document` (a type) from `p := @x` (an address) by position alone; R0 writes the composite as the old reader does, and R1 writes the operation and lets `Flatten` rebuild the composite, so the walk decides by the role, as 2.4 says of a forward TYPE.
* **Size**: about 1 500 lines for the reader and 420 for the rules, an estimate from the forms above, not a count.

### 10.7 R1 in the reader: how the operations go in (plan, written before the code; 16 December, night)

What the first windows showed (S44, S45: 263 of 1100 parser-set records equal, census 2404/85 with the 36 new methods lowered) and a count over the 60 707 code lines of `kernel/` and `tests/`: the lines that the forms of R0 alone read are 25.9 %; the rest wait for a path `\` (25 417 lines), a declaration `x :T` (23 501), a sign (17 633), `@` (14 244), `:=` (10 216), a quote (3 778), a character (766). A bracket that goes over lines is in 4 lines, `;` and a Mix mark in none. So the kernel is read only when the operations are in; `;`, brackets over lines, `***`, `===` and dots serve the equality of the references and come after.

**Decisions for the code (each answers a question that the code meets at once):**

1. **The roots of a list are the roots of its expression state.** `ReadList` holds `ops :@OperationList`; `values`, `count` and `room` go (they are `ops\roots`, `root_count`, `root_room`). One `OperationList` per list costs the table of the signs once per read (in `ReadState`), not per list: the table moves from `Expression make` to `Operations` (one function, the same rows; Expression keeps its own until it goes).
2. **A child list keeps its place in the list below by a placeholder that is a real value**: a Structure of no slot, given to the list below with `Operations ... value`, so that the rules see an operand (`wrap`, `Records value type_of` read it). The child remembers where it stands (`holder`, `index`: the operation and the position, or the roots) and at its close writes its own Structure there, and into `last` of the list below where the placeholder is still the last operand (a suffix `@` after a group wraps the real one).
3. **A comment is appended to the roots without touching `last`, `waiting`, `holder` or `index`**; a new field `root_index` of `OperationList` names the root of the expression in progress, because `position` read `root_count - 1`, which a comment after the root would make wrong.
4. **The use of a sign is told by the characters**, as 2.3 says, and the token by the scanner that exists (`scan_compact_atom_piece`, whose registry reads `:=`, `**`, `->`, `<<=` whole): glued to the next operand only is prefix; glued to the one before only is suffix; spaced on both sides, or at the end of a line that lets the expression go on, is infix; glued on both is refused, except the step `\`. What counts as glued is read from grammar 3.2 with its quotation before the code, not from what Expression does.
5. **The refusals of the rules E1 to E9 are the reader's** (2.6) with the codes 200 + the number of the rule (a code of P0 stays 4 to 33, 99 stays "not written yet"); the place is the sign (E7), the `?` (E1, E2), the `:` (E5), the end of the list (E4).
6. **Not in this step**: `x :T value`, `.(E)`, a user operator, a sign inside a word. They stay 99.
7. **The check**: `onepass_check` (Operations against Expression on the 73 cases, a difference decided from the rule, quoted); `reader_check` gets `Flatten`, which prints the operations back as the atoms the old reader printed (a prefix glued to its atom, `\` and the signs as atoms between) and compares with the references whose old shape is a faithful token stream; every other record (the 232) and the refusals E are written from the rules, each with its quotation.

**Open for the lead:** whether the code `200 + E` is wanted (the walk reports the same rules as `refusal\rule`), and whether R1 goes before `;` and the brackets over lines.

### 10.8 The reader as written (17 December, after S54): the forms, the rulings, the measures, what is open

**Where it stands.** `kernel/reader.lm2` (1 507 lines), `kernel/operations.lm2` (531) and the lists of `kernel/layout.lm2` are on `main`; the old reader (scan, parser, fields, Builder) stays until the trees are equal. The reader refuses a form it does not write **by the code 99 with its cause** (`form not written yet: ...`), never by a tree that differs; the refusals of the rules of the operations are 200 + the rule (201 `?` without a colon, 202 `?` without a condition, 203 and 204 an empty arm, 205 a colon that closes no `?`, 207 a sign without an operand); the codes of P0 (4 to 33) stay what P0 gave.

**The forms written** (each one against the references before it was counted):

| Form | Where in the reader | Note |
| --- | --- | --- |
| levels by indent, comment lines at their own level (no shallower than the line after them), blank line, a fence of dashes as a marker (25, 26 refused) | `line`, `item`, `place`, `level_of`, `blank`, `marker` | a blank line closes every list to the root, ends the expression in progress (E7 if a sign waits) and ends a fragment |
| heads `word:` and `@:`, `@@:`, a head that is a run with squares and a colon (`[]@char:`) | `piece`, `address`, `open` | the last is a Frame named by the Structure of its parts |
| brackets `( [ { `, calls, indexes, a Square after a group or a Square, brackets over several lines | `open`, `shut`, `level_of` | a closer closes the short forms and the anonymous Structures open inside its bracket, whichever line opened them; after a bracket over lines the bodies directly below it are on the line it ends on |
| `,` and `;`, skipped positions, segments | `separator`, `semicolon`, `part` | `;` closes only a short form opened on its own line; a separator that begins a line follows the last field above it; a skipped position is kept in every list; a blank line ends a fragment that `part` parts on its own |
| the single declaration `x :T tail` | `declaration` | the pair P0 writes (the name stays in the roots, the Frame named by the colon's word follows); T is a word, a run of `@` and a word, a path `@Calls\Host`, or a run with squares (`:[]@char`, `:[3]int`, `:@[]int`: the Structure of the parts, the colon taking the first word piece or standing alone before a square) |
| signs: prefix, infix, suffix by the characters, `?` `:`, the step `\` | `sign`, `Operations` | adjacency (grammar 3.2); unary = one operand with its own head (`++var`, `var++`, `var@`) |
| quoted texts of one line, characters, exact names, numbers as spelling records | `quoted`, `word` | NUL refused 30; a triple quote, a quote over lines, a prefixed quote: 99 |
| the marks of a string | `marks`, `attach` | the old scan of the braces (`mark_end`, `protected_end`), each mark read by the reader again on its text; a failure inside gives no tree; the tree is named `{N` and noted aside after the atom (R0 shape, FABLE-STRING-MARK-1216: at R2 an anchor record beside the root, read only for a caller that asks, no 99 from a string) |

**What is not written** (the causes of the 368 records of `parser-set` and the 69 of `parser-stream` that answer 99, S53): a dot that no word holds (65: `.(E)`, depth designators), level dots (59), block texts and raw comments `===` `***` (48), a Mix mark that begins a line or goes on over lines (36 + 16 + 2), a quote over several lines (30 + 8), a hash glued to what follows, the disabled Structures `#(` and `#head:` (22), a backslash spaced or glued on one side (20: the `spacing` records, which the grammar calls invalid, so their references are to be written from the rule with a code), a word with an `@` inside (17: `x@y` is one atom of the old reader), a glued `?` or `:` (16), a quote glued to what follows (14: the raw quotes of three or more), a TYPE that is a counted group (`@(N)int`), a bracket glued to what is no word (9), a Mix comment mark `{#` (9), a number that heads a Frame (3).

**The rulings behind the code** (each quoted in its letter, each closed in the grammar by the lead):

* FABLE-SEMICOLON-1216: `;` closes the innermost short Frame (a single declaration counts) and does nothing else; with none open it ends the block and the list is parted (every block, the last too, wrapped; closed short forms and skipped positions stand by themselves).
* FABLE-SEMICOLON-LINE-1216: a `;` that begins a deeper line divides the body of the Frame above it, it does not close that Frame; `; ;` and `;; c` keep a skipped position as on one line (the 16 records 1023 to 1026, 1039 to 1042, 1055 to 1058, 1071 to 1074 are written from the rule in `reader-own-reference.txt`).
* FABLE-READER-READ-1216: a closer on a deeper line (`(a` / `  b` / `    c)`), the name of a single declaration closed by its own `;`, an empty marker after a waiting sign (E7), and the blank line as a fragment end.
* FABLE-STRING-MARK-1216: the Mix tree of a string belongs to the string and is no part of the graph; R0 keeps the shape the 40 references print.

**The measures** (Windows; S52, S53 and the sanitizer run on Linux):

| Window | tree | parser-set equal / unwritten / operations | stream equal | own cases | kernel lines read alone | census |
| --- | --- | --- | --- | --- | --- | --- |
| S51 | main 345c2e20c | 313 / (not kept) | 56 | 5 | not yet | 2450 / 85 |
| S52 | `fc1d1c071` | 478 / 432 / 159 | 68 | 42 of 42 | 61 569 of 61 701 | 2475 / 85 |
| S53 | `06ccc8a3b` (main) | 526 / 368 / 159 | 68 | 61 of 61 | 61 707 of 61 839 | 2478 / 85 |

`wrong` is 0 in every window. The sanitizer run (AddressSanitizer and UBSan, gcc 11.4, the C regenerated for the Linux data model lp64) of `reader_check` at `06ccc8a3b` found nothing; it gave the same numbers as S53.

**Open, for the lead and for fable_pc** (nothing here blocks the next window):

1. The spaced or one-sided backslash, `a \ b`, `a\ b`, `a \b` (the `spacing4_paths` and `spacing5_path` records): the old reader prints three atoms for each; grammar 3.2 says the step adjoins on both sides. Which refusal code and which words does the new reader give, so that these references can be written from the rule?
2. A Mix mark that stands inside an operation (`x := "a{m}"`) goes aside in the list as a comment does; at R2 it leaves the graph (FABLE-STRING-MARK-1216).
3. The composite TYPE of a declaration whose base is not a system TYPE (`items :[5]T`): the old reader prints a one-cell Frame with an atom `]T` that is an artefact of its scan; the reader writes the same pair and Builder decides; whether that shape is to be reproduced or refused is for R2.
4. The switch (R3) by file: the new reader first and the old one where it answers 99 would let the modules that the whole-file read of `kernel_lines_check` reads go first.

## 11. Stage 2, the walk (17 December, after stage 1b): the first slice, as written, and the shadow that follows

Stage 1b is closed (main `ff60f5a53`): the reader owns the records, and Builder's pass over its graph changes nothing on 62 164 lines and 196 modules. The walk reads that graph.

### 11.1 What is written (the TYPE walk, form F1)

`kernel/walk.lm2` (module `Walk`; records `WalkType {type, sort}` and `WalkState` in `layout.lm2`). **Plain recursion**: `Walk state_slot_out_to_int type(state slot out)` gives the TYPE of the node in the cell `slot` into the cell `out`; an operation takes two cells (three for a conditional) from a stack of cells in the state and gives them back, so that no TYPE is kept in a table of nodes and nothing is written to the graph. A form the walk does not write yet is **named** in `state form` (the first one met) and the walk goes no further in it; the check counts the expressions by that name.

| node | how it is told | the TYPE (the rule of Typing, `walk_number_closed_to_int`) |
| --- | --- | --- |
| a literal | `Printer arena_place field` is `literal` or `record` and its name is a spelling | the record's TYPE: a number or a character constant of the TYPE its record holds (family decimal, hex, octal, quoted: the target), a string of its Array |
| a word | `atom` | the TYPE it was declared with, looked for **back** along the cells of the list the statement stands in, then in the **whole group** that holds the method |
| a group of one expression | unnamed Structure of length 1 | that expression |
| an operation of two | a Structure named by a sign of the table, `Operations list_node_to_int usage` = 1 | an assignment is its left side; a comparison or a logical operation an int; a shift the promotion of its left side; any other operation of C what the usual arithmetic conversions make of its operands, a pointer moved by a number (or a number moving a pointer) being the TYPE of the pointer and two pointers told apart by a `ptrdiff_t` |
| an operation of one | usage 2 | `-`, `+`, `~`: the promotion of the operand; `!`: an int |
| a conditional | usage 4, three positions | the TYPE both branches have, or the usual conversions of two numbers, else none |

The kind of a sign (arithmetic, bitwise, shift, comparison, logical, assignment, address, step, increment, other) is the one Expression gives the rows of its table; Operations' table leaves it 0 for the reader, so the walk fills it in its own copy of the table when it opens. A declaration is read as Typing reads it: a **record** under the name has the TYPE of the record (the target of its absence for a declaration with no value); the **one cell** of a declaration the TYPE did not admit has the TYPE its head `:T` writes (`Builder arena_place_declared_to_ref_lmx head`, then `classify`); a **block** `T: a b` (a Frame whose head is a TYPE of the system) declares its atoms of `T`; a run of `@` before it (`@int: p`) is, in the graph the reader writes, a prefix operation for each `@` that holds the block, and the walk puts one pointer over the TYPE for each. What is none of these (a Structure of the program, a method, a group, a TYPE written as an operand) is the form `name`.

The forms **not written yet**, by the name the check prints: `frame` (a call, a block, a receiver, any named Structure that is no sign of the table), `declaration`, `square`, `path` (the step `\` of two or more), `suffix` (`var++`, `var--`, `var@`), `address` (`@x`), `dereference` (a prefix `\`), `increment` (`++var`, `--var`), `sign` (`->`, `**`, `?`), `group_of_many`, `name`, `depth`, `operand_form`. They are the forms F2 to F6 of section 5.

### 11.2 How it is checked: the typing reference

`tests/walk_check.lm2` reads each of the 240 records of `typing-reference.txt` with **the one-pass reader**, takes the statement of the method `run` of the group `probe`, walks it, writes the tree in the notation of the reference (a sign and its operands in brackets, `pre `/`post ` before a unary sign, the TYPE of each node between `<` and `>`) and compares it with the one tree the reference gives. The records whose expected text is a refusal (`E8`, `E15`, `E16`, `B7`... : 60), or holds the lists of a group, a frame or a square, are not compared. It prints the counts, the expressions not written yet **by form**, and, for every record that differs, the source, what the reference says, what the walk says and the rule of Typing that the walk applied last. The expectations are the reference's, which Opus wrote from the rules; a difference is decided from the rule, never by changing the walk to the output.

### 11.3 The shadow beside the old Lowerer (next)

**S59 (k3-walk `c66f0686`)**: of the 240 records, 62 expect a refusal, 2 are refused by the reader (`++ a` and `a ++`, E7 by the adjacency rule: the reference's sources are spaced and old), 5 hold several statements, 64 hold lists in their expected text; **83 are compared and 83 are equal, none differs**; 24 expressions are not written yet (path 7, dereference 5, suffix 5, name 4, address 2, operand_form 1).

The reference is small. The measure that Opus asked for is the same on the kernel: **the number of expressions that the new walk writes equal to what the old Lowerer writes** (text and TYPE), the not-written-yet count per form, the census unchanged. What I learned from the old writer (`lower.lm2 job_node_to_int expression`) fixes the shape of it:

* the text of an expression is written by one function of a stack of what is left to write; it is called once for each expression the statement writers need (condition, declared value, assignment, return, an actual of a call), and a call or a value written out before the line stands in the line as a variable (`r1`, `s1`): the forms with calls are F3;
* an operation of two is `left sign right` with a space on each side of the sign, and a bracket round an operand whose strength is smaller than its own (equal and on the side the direction of the sign does not allow); strength is 1000 for an operand, 170 for a prefix, 160 for a suffix, 150 for a square or a place of the DATA, 15 for a conditional, the priority of the sign for an operation of two;
* **a prefix operation is written `sign(operand)` with the brackets always**, a suffix `(operand)sign`;
* **the conditional `?:` is not written** (the rule `expression_form`): the old path refuses the method that has it;
* a local variable is written by its word; a place of the DATA of the method is written as a step of its frame (`f\a`, `lm_s\formal_0`...): the text of a name of the DATA is what the walk does not write yet (its TYPE it knows), until the frames are the walk's.

The trace: the old path writes one line for each expression it writes when the environment names `LMX_LOWER_TRACE`: module, group, method, the TYPE as `arena_type_text_to_int spelled` says it, and the text; the walk writes the same line for each expression it can write, and the form for each it cannot; a script of the analysis matches the two **by module, group, method and text** (a text identifies its expression and no alignment of two walks is needed), and counts equal, different TYPE, text that the old path does not write, and expressions of the old path that the walk does not write yet. The old path is changed in one place, a wrapper of `expression` that is silent without the variable.

### 11.4 Open points

1. In the graph the reader writes, `@int: p` is a prefix `@` over the block `int: p` and `[]@char: names` is one block named by the squares: the first is what the unary rule gives (one operand); the walk reads both. Is that the form the kernel keeps for a block that declares pointers?
2. The conditional `?:` is a form the old Lowerer refuses (`expression_form`). The text the new walk would write for it, `c ? a : b` with the brackets of its strength 15, is therefore a **new written form**: the shadow has nothing of the old path to compare it with, and its check is **a run of a method that uses it** (the lowered C executed and its result read), not the shadow. Until then the walk types it (the reference gives the TYPE) and says `conditional` for its text (a P line).
3. `Typing`'s `place` and `kind` (the `Binding kinds` of a node) are not carried: the walk keeps `type` and `sort` and will take `place` where the text of an assignment or an address needs it (F2).

## 12. Stage 2, S61: numbers that stay as written, names by level, and what C does not allow (17 December, after S60 and FABLE-WALK-READ-1217)

S60 (k3-walk `c062445ee`) was green on its gates (reader_check wrong 0, the pass of Builder a no-op on 63 227 lines, the census +47 = the new methods and 0 newly refused, walk_check 83 of 83, the shadow 3 966 equal and no two known TYPEs apart) and the shadow found by itself what fable's letter FABLE-WALK-READ-1217 then named: a number inside an operation in the body of a declaration (`i :size_t at + 1U`) had no TYPE. Opus took the 03 form for all of it. This section is what S61 (k3-f2 `3eca6a5fa`) does and why.

### 12.1 A number that is an operand stays as written

The rule (01-LMX-rules 3, "a number in an expression and the ready field", and 03, numeric operand): while an expression needs a choice of the numeric representation, its numeric operand is kept as written, a record of `literal_spelling` that holds its digits; a precision that only the operation can choose is not lost. A field `x :ldouble 0.1` and a value `x :int (2 + 2)` are finished primitives and are typed records at once.

* **The reader** (`word`) no longer types a number as it reads it. A character constant and a wide string need no operation and are typed at once. A single declaration `x :T value` that its TYPE admits is settled into the record of its value as its list closes (Builder `settle`), as before, and the count of a square in a TYPE head is typed as before. Nothing on main reads this graph yet; at R3, if an old pass still needs typed nested numbers, they are typed in the reader for that window only (Opus).
* **GraphDump** printed a spelled number and a typed one the same way, which is why the gate of stage 1b could not see the case. It now prints a number that stays as written as the number its digits give (what the typed record prints, so that every reference keeps its text) and, from `print_marked`, with a mark after it: `1U~`.
* **The measure** (kernel_lines_check) prints the graph twice before and after the pass of Builder, as it is and marked. The first pair is the old measure (marks off): it must stay 0. Where only the marked pair differs, the pass has typed a number that the reader left as written: counted apart (stats 16 and 17). A new suite of reader_check, `reader-numbers-reference.txt`, asks for the marks (comments 2) and holds the cases written from the rule. reader_check is also run on the reader's own graph (`LMX_READER_BUILDER`, no pass of Builder after it), which the earlier windows did not do: its default prints through `ParserStreamCheck rendered`, which runs the pass.

### 12.2 The walk gives a number its TYPE

* An integer: the first TYPE of its suffix and radix that holds its value (C99 6.4.4.1): `Literal arena_radix_value_suffix target`, which allocates nothing.
* A floating number (C99 6.4.4.2; Opus's wording): its own C TYPE is double, `f` makes it float and `l` ldouble; beside a typed operand the usual conversions follow; beside an ldouble it is ldouble; alone it is the widest, ldouble. A floating number without a suffix is therefore **open** (a flag of the cell, `open`) until the operation that takes it chooses (`state_left_right_to_int decide`); a sign over an open number leaves it open; two open numbers stand as the widest.
* The text of an open number is not written yet (`floating_precision`): beside an ldouble the number must be written `0.1L`, or its digits are lost (fable's 7). That is an open point of the writer (F6).

### 12.3 A name is looked up by level, and a repeated one is refused

LMX semantics, declaration visibility and declaration levels: a nested declaration shadows the outer one; a CODE local becomes visible when it is reached; the method's own list and the DATA of its group are **one level**; at one level the same name declared twice is allowed, but a bare use of it is ambiguous (COMPILE-REFUSALS B5: "a repeated name used without `(i)`"; Opus: B5 refuses a use of a name with a second declaration of the same name at its level, not a second declaration as such). `find` therefore goes level by level from the list of the statement up, counts the declarations of the name at the nearest level that has any, and answers 1 (one, its TYPE known), 2 (one whose TYPE the walk does not know, or any cell that may declare the name and is not understood: never 0), or 3 (more than one: the form `refused B5`).

What declares: a record under the name; the one cell of a declaration (read by its head only where its name is the one wanted: fable's 9); a block that declares, whose head is a TYPE of the system or has a run of `@` over it (`@Rec: n` declares `n` with no TYPE known), through its atoms and the left operands of its assignments (`int: a := 1, b := a`), also from inside the block among its first cells; a modifier (`const: n :int 5`), whose declarations count as cells of the list that holds it. A Frame headed by any other word is a call and declares nothing.

### 12.4 What C does not allow, Arrays, the promotions, the arms

* An operand that is an **Array** is a form not written yet (`array`): an ordinary operation over Arrays is pointwise (ARRAY_EXPRESSIONS; L2 spec, array expression forms), and `a + 1` would be pointer arithmetic in C.
* `%`, a shift and `& | ^ ~` take integers only, `* /` numbers, `+` two numbers or a pointer and an integer, `-` also two pointers to one TYPE (`Admission same`), `!` a scalar (C99 6.5.3.3, 6.5.5 to 6.5.7, 6.5.10 to 6.5.12): anything else has **no TYPE**, and the writer refuses the text (`refused: no TYPE by the rules`).
* The promotions of C99 6.3.1.1 are done in the walk's own method: Static promotes what is narrower than an int; a `wchar_t` is `int` where int holds every value of it (fable's 8). Static is untouched, so the census does not change.
* The arms of a conditional are one TYPE where `Admission same` says their fields are (`@uint` and `@uint32_t`). The conditional as a **place's** value (`x :longlong (c ? big : 0.5)` must not go through double) is F2 (fable's 6b); `:=` in an actual belongs to the callee's place (semantics 6.1.3) and goes with F3 (fable's 3).

### 12.5 The records and the driver

`walk-own-reference.txt`: 44 records on the header of the typing reference, each from its rule. `walk_check` takes the expression of a record to be the last of its method `run`, down through the blocks and bodies it ends with; a record may say `nyw FORM` (the walk must not write the expression and must name that form first) and end with `text TEXT` (the text the walk writes, `refused`, or `nyw FORM`). The shadow driver now does what the old Lowerer does: a body is visited as the statements it holds, a block that declares gives only its assignments' values, a call of a door (`c.free(p)`) is one text and is not entered; a local that a block declares is written `<local>` (the old Lowerer keeps it in a field of a frame it makes for the group, `lm_gp<N>\item_<K>`); the N lines tell the name they do not find.

## 13. Stage 3, the switch of the lowering to the walk (18 December, after S116): what is measured, the plan, what I ask

### 13.1 Measured (from the sources and the shadows, nothing guessed)

* The shadow of `kernel/` (105 modules; S115 on TinyCC): the walk writes the TYPE of 23 010 expressions and declines 135 (`name` 51, `group_of_many` 19, `square` 18, `path_*` 26, `sign` 7, `call_method` 6, `cast` 6, two long C texts); against the trace of the old Lowerer **no TYPE differs, none is lacking**, 25 the walk has and the old path has not.
* What the old Lowerer **reads** of the old passes (a grep of `lower*.lm2` and `l1_*.lm2`, counts of uses): of **Binding** 139, of which `walk_slot_to_ref_result result` 34 (the row of a name or a call: of its fields the Lowerer reads **noun 18, kind 27, place 10, target 30, container 6, word 3, head 5, source 2, count 2, occurrence 1**; `selection`, `unit`, `head_owner`, `head_levels`, `head_alias`, `data` almost or not at all) and the enums `denotes`, `stands`, `nouns`, `kinds`, `answers`; of **Expression** 237, of which the node accessors `walk_node_to_ref slot` 69, `form` 41, `left` 24, `right` 25, `opened` 11, `unwrapped` 6, `actuals` 6, `roots` 11, and the forms `operand`, `infix`, `prefix`, `suffix`, `subscript`; of **Typing** 4 and of **Static** 1.
* The text writers of the Lowerer (`lower.lm2` 2 025 lines, `lower_ref` 1 757, `lower_call` 997, `lower_unit` 761, `lower_synth` 267, and `l1_*` ~5 500) are **not** the thing to replace (section 4: they stay); what they stand on is a **row per name** (what it is, where it stands, what it points to) and a **node view per expression** (its form and its two or three children).

### 13.2 The plan: replace what the writers stand on, not the writers

1. **A result row for a name, made by the walk.** The walk already finds the declaration of a name by level (`Walk find`, `state_container_limit_to_int scan`). It writes, for each name occurrence it resolves, the same row as `BindingResult` (noun, kind, place, target, container, word, head, source: the ten fields above, no others), at the slot, in a side table of the walk (the row is the thing the Lowerer asks for by the slot; it is a table of the walk, as `Binding`'s is, freed with it). Gate **R**: in the shadow, for every name of `kernel/` the row of the walk equals the row of Binding in those fields (printed as a line `R|…`, compared like the TYPEs), and the number of names with no row, and of rows that differ, is printed; a difference is decided from the rule (semantics, name resolution), not from the old output.
2. **A node view over the graph.** The reader already builds the operation as a Frame of the graph (stage 1a: `-` over `5`, an `if`, a call). The Lowerer's `Expression walk_node_*` become reads of the graph: form = the head of the Frame by the table of signs (`Operations list_node_to_int usage`), left/right/opened/actuals = its cells. Gate **N**: the view equals the Expression node for every expression of the corpus (the same canonical text of the tree as `onepass_check`).
3. **The Lowerer reads the walk's row and the view, method by method.** A switch per method, by a flag the census reads (where the walk has no refusal for the method, rows and view agree in the shadow): the L1 text of the method is built from the new inputs; gate **L**: the text of the L1 unit of every switched method is **byte-equal** to the old one (the census compares), the number of lowered methods does not fall below 2 366, the census time is printed.
4. **Removal** (section 4), when every method is switched and the three gates hold over the corpus for a day of windows: Binding's log, Expression, Typing as a pass, Static as a pass; the `Flatten` of 1a is not needed (the Lowerer no longer reads the flat form).

### 13.3 One function per method (Opus, 17 December: CORE §8 #no-graph-as-code, «The generated C holds one function per method, whose lines follow the written operations»)

The Lowerer writes the function of a method as one group (its owner as the group whose DATA are the parameters, the context `e` and the frame `f`; `lower.lm2` head): the seven wrappers per method that Haiku found are the Python bootstrap's, not the Lowerer's. The switch must keep that and say it in its gate: the census counts, in the C of each case, the functions per reached method, and the acceptance is **one**; a frame preparation or an argument passing that is not inside the function of the method or at its call site is a defect of the switch, not of the bootstrap. I do not know yet, and have not measured, how many functions the old Lowerer's L1 gives per method (the C of a case is 17 MB for the bootstrap); the first thing of step 3 is to count them from a census, before a line is changed.

### 13.4 What I do not know, and what I ask

* The row of a **call** (the `data` field, `selection`, the numbering `lm_s<site>`) and of a **frame** (the owner of the DATA, the places of the inputs): the Lowerer reads them through `target` (30 uses) and `container`; whether the walk can write `target` without the whole of `Binding`'s method lookup (`walk_result_to_ref_data`) is the first thing to read in step 1; if it cannot, the row of a call stays Binding's until the walk resolves calls to their callee's frame (F3 has the callee's group; it needs the callee's DATA contract).
* The 135 declined expressions block a switch only in the methods that hold one; they are listed by method in the shadow. A method with one is not switched (the old path writes it) until its form is written, each with its sentence.
* **I ask Opus for:** (a) approval of this order (rows, view, switch per method, removal), or the order he wants instead; (b) whether Gate L, byte equality of the L1 text, is the bar, or a looser bar (the C of a case equal in its behaviour, not in its text); (c) a window plan: the shadow takes 18 to 22 minutes in the VM and the byte comparison of all methods is one more run of the census (about 5 minutes), so each gate is one window.

### 13.5 Opus's answers (18 December 2026), the design as approved

(a) **The order as written in 13.2:** R (rows), N (node reads from the graph), L (the switch per method), then the removal.
(b) **Two bars, one after the other.** First, in step 3 (L): the L1 text of every switched method is **byte-equal** to the old Lowerer's. It proves that the walk reproduces the old Lowerer, and every difference is named. Then a separate step brings the output to **one C function per reached method** (CORE §8 #no-graph-as-code: «The generated C holds one function per method, whose lines follow the written operations»); that step's bar is **behaviour**: the kernel natives pass, and the census shows functions = reached methods. The old Lowerer's functions per method are counted FIRST (the first act of step 3); if it already gives one, the second step is empty.
(c) **A staged switch is accepted:** the row of a CALL keeps Binding's row until F3 resolves the callees to their frame. No sentence forbids a staged switch, and step 4 (the deletion of Binding) cannot happen while any row still comes from Binding.
The 135 declined expressions and F6 go alongside, each by its sentence; for the words of an `os:` block (`int`, `entry`, `API`), the grammar or the semantics is quoted before they are typed, and where none says what they are there, Opus is asked.

### 13.6 Step R as measured (18 December, S117 to S119), and the step N that follows from it

**R, the numbers** (TinyCC, the census of all 205 modules with the trace, 2 666 methods lowered and 84 refused, and the shadow of the 105 modules of `kernel/`; the rows are compared per method as multisets, `compare_rows2.py`): the names the walk resolved and the names Binding bound as a variable: **115 326 rows equal in name, kind and place**; the place differs in 68 (a name that is a variable in one place and the step of a path in another, both in one method); 286 names are the walk's alone (the atoms of declarations the shadow types as words, which Binding binds as declarations) and 1 216 are Binding's alone (the steps of a path `x\member` of expressions the walk writes as one step, and the names of expressions it does not write). **The position of the slot a name denotes** (`target`) is equal in 94 018 and differs in 2 871: the two numbers are read from different bases (Binding's from its `container`, the walk's from the list the scan read), so the number is a proxy and not an identity; the test that is an identity is the slot itself (below).
**What the walk now knows for a name:** the kind (variable), the place by Binding's own rule (found in CODE is local; else the Structure of the group is input, a Structure with no parent is the module, any other is group; a modifier block stands where the Structure that holds it stands), the slot of the declaration (`first_cell`) and the Structure it was read in (`first_owner`). `word`, `kind`, `head`, `source` of the row are not yet written.

**N, as 13.6 first proposed it, SUPERSEDED by 13.7 (the table is not filled; the Lowerer reads a view over the graph, as 13.2 said): ** The Lowerer does not read the graph and a view of it; it reads the table `ExpressionWalk` (the array of `ExpressionNode`: slot, form, left, right, second, opens, depth, type, owner, levels, kind, sort, done, and the roots) that Expression's grouping and Typing fill. The walk already knows, for each expression it writes, the form, the children and the TYPE; the smallest switch is that **the walk fills that same table**, so that `Expression walk_node_*` and the Lowerer stay as they are. Gate **N** is then an equality of two tables for a method, node by node (the tree in a canonical text and, for each node, its sort, TYPE, owner, levels and kind), printed by both sides in the census and compared offline; the numbering of the nodes need not be equal, the tree is. This asks of the walk what it does not hold yet: the **owner**, the **levels** and the **kind** of a node (the head of the TYPE of the variable it names, from the row of the name: `head_kind`, `head_owner`, `head_levels` of Binding's row), and the node **sort**. Calls keep Binding's row (Opus, 13.5 c).

**Opus's conditions on 13.6 (18 December 2026).** (1) «The walk fills ExpressionWalk» is accepted as an **intermediate** step only: the old accessors stay until the end and Expression is removed last. The final state is the Lowerer reading the **graph**, with no side table (the author, 7 December, «no shadow structures»; CORE §8: the graph is data, walked): so **no new field and no new table is added to ExpressionWalk for the walk's sake**, and ExpressionWalk goes with the old path. (2) The identity test of `target` is made with both passes in **one process**: the census driver runs the walk over the same method and compares the slot by pointer; it is test code, deleted with the old path.

### 13.7 A finding about step N (18 December, read from the code before any line was written)

The old census (`lower_draft`: Parser → Binding → Expression → Lowerer) reads the graph of the **old parser**, in which an operation is flat atoms (`a`, `+`, `b`) and the `slot` of an Expression node is the atom of the sign; the walk and the shadow read the graph of the **one-pass reader**, in which an operation is a Frame headed by the sign. There is no `Flatten` in the tree. Two consequences. (1) A slot of the old table is never a slot of the new graph, so the identity test of 13.6 (2) (the slot compared by pointer in one process) cannot be made for rows, nodes or TYPEs; all three are compared **by text per method**, as the rows of S117 to S119 were. (2) `ExpressionNode.opens` is a number in **Binding's own table of lists**, and `ExpressionWalk` also holds `lists`, `roots`, `operands`, `steps`: filling that table from the new graph would reproduce Binding's list numbering, which is not what a new path is for. Step N is therefore the form 13.2 gave and not the shorter one of 13.6: a **view over the reader's graph**: the accessors that the Lowerer calls (`slot`, `form`, `left`, `right`, `second`, `opened`/`actuals`, the roots of a list, `inner`/`unwrapped`, `parts`, `type`, `owner`, `levels`, `kind`, `sort`; 240 uses in `lower*` and `l1_*`), read from the Frame, the head of which is looked up in the table of signs (`Operations list_node_to_int usage`), with TYPE, owner, levels and kind from the walk; the Lowerer takes SLOTS where it takes node numbers (it pushes them on its stacks as `size_t`, which a slot also is). The structure of the trees is already equal by the acceptance of stage 1a (`onepass_check`: the tree of the reader equals the tree of Expression for every expression of the corpus), so the gate of N that remains is the per-node sort/TYPE/owner/levels/kind, by text. **Order:** the view's `form`, `left`, `right`, `second` first, compared by text with the old trees in the census (no Lowerer line changes); then the rest of the accessors; then the Lowerer on slots, method by method (L). **Cost, my estimate, not measured:** about 600 lines for the view, about 240 call sites in the Lowerer, three or four windows. **Open for Opus:** the methods whose module the reader refuses (forms it does not read yet) stay on the old path, counted: part of the staged switch, or not.

### 13.8 Correction of 13.7 (18 December, after reading the Lowerer's expression writer)

13.7 said that step N is a view with about 600 lines, 240 changed call sites and three or four windows. **That was wrong.** The Lowerer's trees are binary and left-associative (`a\b\c` is `(a\b)\c` for it; the reader's graph holds one Frame `\` with n operands, so the intermediate node has no slot); it asks Binding's row for the left and the right slot at 34 places and uses the row to decide the text (a place of the frame of the group, a constant written as its literal, the address of a method as its record in the context); and its statements are driven by Binding's logged lists (`opens` is a number in Binding's table). The statement layer and the expression layer are one engine on the old data. What is needed is a **new lowering** that reads the reader's graph and takes TYPE, places and targets from the walk, built beside the old one and compared with it method by method; its size I estimate, from line counts and not by measure, at 2 500 to 3 500 lines (the old one: lower 2 025, lower_ref 1 757, lower_call 997, lower_unit 761, lower_synth 267 and small files, about 6 100). Slices, each compared with the old text in the census (the equal count printed): (1) the text of an expression with real places (the walk writes `<place>` now; the old trace `T` has `lm_s\formal_0`, `lm_gp…`, `lm_r…`); (2) the statements of a body; (3) calls and their numbering; (4) the unit (frames, owners, headers); (5) the switch per method. Slice 1 changes nothing of the Lowerer.

### 13.9 The calling convention of the new lowering (opus, 18 December; slice 2 measured, slice 3 begins)

**Measure that raised the question.** The census of the old Lowerer with the M trace (S135, 205 modules) gave 2 673 method blocks, of which **340 are free of calls** and of the unit-wide names (`lm_v<n>`, `lm_s<n>`, `lm_r<n>`, `lm_t<n>`, `lm_spare`, `LmEntry_l_<Group>_<method>_<hash>`); the rest spend 142 379 of their 245 000 lines on the frame protocol of a call (a record of the callee's shape for every call, an entry function for every method, names with a hash of the method). The statement writer of the walk (slice 2) wrote, on 16 modules, 3 blocks, all three equal to the old block; it waits at the first call (a path through a module or a group).

**The decision** (opus; the sentences are those he opened, and I opened them again in the tree): one C function per method, its formals as C parameters, the hidden place parameters that its contract needs (the actual owner for direct outer writes and references, the address of a cell for a transparent place), its result returned; no frame records and no entry functions per call; the general entry by the node of the graph only where a call is not a known native-to-native call (a dynamic call, the interpreter). The quotations: CORE.md 0.5 (line 202): «The general entry of a native method is a C function that takes a node of the clean graph. The node is not a parameter of every variant: a known native-to-native call is a direct C call with the actual values and the hidden place arguments its contract needs, and an eligible machine L2 method also has a direct C-compatible entry with explicit arguments»; the same section: «Methods share a DATA declaration, and calls own separate formal places. Pass values where this preserves identity. Carry the actual owner for direct outer writes, addressable references and suspended calls»; CORE.md section 8 (line 750): «Known native-to-native calls remain direct machine calls with the required explicit and hidden parameters. An activation's native locals need not carry arena value-record headers»; L2_L3_CODING_INSTRUCTION.md line 820: «Known native→native calls remain direct C calls. Hidden autofill values can be ordinary parameters; transparent places carry the required cell address; the retained fallback gives an own place. Native locals do not require artificial arena record headers». **Where it differs from the old text, named:** the old text is not the target for calls.

**The gates.** The M equality (the old block equal to the block the walk writes) stays the bar for the 340 call-free blocks (slice 2). For every method with a call the gate is **behaviour**: the kernel natives built from the new unit are run and their output is compared with that of the natives built from the old unit (reader_check, typing, expression, static, physical, printer, binding, lower_run, conversion, builder_pair, lower_draft: the twelve of the step R comparison, whose old outputs are in hand). Slice 3 begins by designing that gate.

### 13.10 The speed of the walk, and the order to the self-translation (18 December, S145 to S154; opus's orders after them)

**The speed, measured** (TinyCC, the shadow over all 205 modules; the outputs byte-equal at every step, apart from the lines of the one method changed): 3 016 s, 263 MB at the start; 743.6 s after the early return of `headed` by its head word and the comparison of the name pointer before anything else in `scan` (CORE 0.5: «The walker recognizes a simple word head by its canonical pointer»; no table, no cache: kernel-implementation, «creates no new name table»); 546.5 s after the climb of a name stops at the module (CORE 0.5: «Import selects eligible root constant declarations, preserving original identities and parents»; semantics: «When building a namespace, `import` supplies root constant declarations from its selected sources»; L2 spec: «Import exposes eligible root constant declarations by reference»). The root of the tree had been 87 per cent of the cells the climb read and held none of the 300 200 hits. What is left is the cost of a CALL in the old lowering, about 60 ns for a method that only reads a field (`Types arena_to_ref_lmx structure`), so that `Names arena_slot lookup` (six nested calls) costs 0.5 µs and `Printer arena_place field` of a Frame cell 2.7 µs, though the probe itself is 0.12 µs. That is the frame protocol that 13.9 removes; it comes with the unit and is not tuned in the old natives.

**The memory of a native, measured** (the syntax check on `x: 1`: 0.09 s, 63.9 MB): 45.1 MB of it are 687 chunks of 64 KB that `lm_build_graph` makes at start (the C runtime of the Python bootstrap, lmx-dev/bootstrap/runtime.py): every native carries and builds the source graph of the WHOLE program (the translated C of the entry is 17 MB, of the shadow 25 MB, whatever the entry reaches). Opus's rulings: the bootstrap emitter emits the closure of what the entry reaches (Haiku, Python); the kernel's own unit emits no `lm_build_graph` for methods that are called directly (this note, slice 4).

**The author's words, 18 December, as opus gave them to me** (to be quoted wherever slice 4 is described): «Каким образом методов Си может быть больше чем структур? Их не может быть больше в принципе потому что любому "методу"(то есть вызываемой структуре) (тем более методу ядра) соответствует одна-две структуры LMX потому что parent структура становится частью начала метода -- иного пути просто нет. Всего же структур должно получиться еще меньше-- за счёт данных. Куда вы например таблицы положите? Они могут лежать только в графе в виде структур.» and «Напоминаю, узлы графа прямо передаются в скомпилированные методы и прямо в методе заполняются локальные перменные Си-метода нативного, по другому это работать не может. А все служебные методы очевидно присутствуют и в LMX в самособирающейся версии. Вы парсер-то написали? Если вы написали парсер на LMX то убирайте уже затравку.» The author then took the count back (18 December, as opus gave it to me): «Беру свои слова обратно --я согласен с вами что дублей одного метода LMX может быть много. Это вам решать сколько сделать методов из одной структуры. Но это должно автогенериться общим путем -- без каких-то особых служебных структур либо методов (все служебное генерится и компилируется общим путем)». So the requirements for slice 4 are these (opus): (1) how many C functions one LMX method becomes is our design; (2) every C function is generated by the general path from the graph, with no special service structures or methods: no hand-written runtime pieces and no special-cased tables, and everything of service kind (the entries a graph node needs, the registration) is generated and compiled by the same general path; (3) every table (names, types, calls, registration) is a Structure of the graph, never a C array or a table built by C; C holds the method functions and the declarations printed from records. The census of slice 4 prints, per unit, the functions, the methods and the Structures of the graph, and what each function is generated from; the earlier requirement «functions ≤ methods ≤ Structures» is withdrawn.

**The order to the self-translation** (the shortest that removes the bootstrap): A. the call-free blocks equal to the old ones (340 of 2 673; S154: 127 equal, 27 different, 14 in methods the old did not lower; waiting forms path_step 1 517, frame_head 1 363, cast_type 277, statement_field 143, operand_form 114, frame_call 71); B. the CALL (13.9 and the author's sentence: a compiled method receives the graph node, or the values that stand for it, and fills its own C locals; one function per method); C. the unit (the closure of an entry, the declarations printed from the records, the tables as Structures; the census above); D. the behaviour gate on the smallest real native, then the larger ones; E. the self-translation: the translator built from the new unit translates the kernel, the C is built, translates again, the two C texts equal (generations 2 and 3), and the bootstrap goes.

### 13.11 The cases that keep a record, and the test that names each (opus, 18 December, before the code of slice 3 B)

**The sentence** (CORE 0.5): «Methods share a DATA declaration, and calls own separate formal places. Pass values where this preserves identity. Carry the actual owner for direct outer writes, addressable references and suspended calls». The author asked whether direct calls can imitate the LMX frame; the answer is that a known call is a direct C call with the actual values (CORE 0.5: «a known native-to-native call is a direct C call with the actual values and the hidden place arguments its contract needs»; «The node is not a parameter of every variant»), and that two cases, and only these, carry something more (opus named a third, the suspended call, and withdrew it, below). The walk tells each one from the graph, so that no case is a guess:

1. **An addressable reference**: a local whose address escapes (`@x` stored in a place that outlives the call, returned, or passed where the callee keeps it) lives in a frame record, not in a C local; the walk knows it by an `@` operation (prefix `@`, or the address of a path) applied to a word that the type walk resolved to a local (`Binding stands local`). Every other local is a C local. Gate D cases of `tests/lower-run-reference.txt`: `ref_default_address`, `ref_assignment_and_actual`, `ref_call_through_a_reference`, `pointer_head_local`.
2. **A direct outer write**: a write to a place of an outer level (the context, `lm_x<d>`: the group's DATA, or a level above, which the call shares) goes through the actual owner passed as a hidden parameter; the walk knows it by the place of the left side of an assignment resolved by `Binding stands` to the group, the module or an outer level, never the method's own. Cases: `fill_shares_the_frame`, `recursion_on_the_shared_place`, `lexical_place_with_the_frame`, `bump_leaves_the_caller_place`, `fact_keeps_the_caller_place` (the last two say what must NOT be shared: a formal is a place of the callee).
3. **A suspended call is not a case of B**: the author's rule, CORE 7 #post-between-threads: «Общение с другими L3Thread, их не-independent immutable частями, идет через post … это просто отсутствие прямых вызовов (их очевидно делает другой поток L3Thread, результат отдает через почту). Все системные одераторы вы должны разделить на те которые зачем-то меняют какой-то свой граф (то есть не independent immutable) -- они могут наодиться только в арене самого L3Thread либо в другом L3Thread (и тогда прямо не вызываются) и те которые … independent immutable -- к таким все потоки все L3Thread могут обращаться одновременно.» A direct C call never crosses a Thread; a call to another Thread is a post, so no frame of a direct call is ever suspended by the call itself. The interpreter and native mixing is a question with the author, and no bridge between them is built until he answers.

Everything else is a C local and a direct call with values. The census of slice 4 prints, for each unit, how many methods have each of the two cases, so that the cost of the records is a number and not a belief. The behaviour gate D runs, for each case, the native built from the new unit and the native built from the old unit on the same test and compares the result (the old fails of `lower_run`, a known exit 5, are counted apart).

### 13.12 The call, at the level of design (slice 3 B; written 18 December before any code, held for the actor map of C)

**What is fixed by the sentences already quoted.** One C function per reached method, generated by the general path from the graph with no service method of its own (the author's withdrawal in 13.10); a known call is a DIRECT C call with the actual values and the hidden place arguments its contract needs (CORE 0.5); the native part has no node entry, no hook and no provision for the interpreter (the author's correction, relayed by opus: «нативная часть не должна как-то подстраиваться под какие-то будущие расширения»), and no bridge is built; a call never crosses a Thread (CORE 7 #post-between-threads): a call to another Thread is a post.

**The shape.** `T Module_group_method(F1 f1, F2 f2, ..., Owner *x1, ...)`: the formals of the DATA in the order of their declaration (record, declaration and block names count one each, as `lm_s\formal_<i>` counts them in slice 1); the result is the C return value (the `return:` description of the group); the hidden parameters are the owners of the outer places that the method writes (`lm_x<d>`, d the steps up), passed as the actual owner by the caller (CORE 0.5: «Carry the actual owner for direct outer writes, addressable references and suspended calls»). The locals are C locals. The two cases that keep a record are those of 13.11 (an address that escapes; an outer write), and the walk tells them from the graph.

**The call text.** `Module_group_method(a, b)` with the actuals as expressions. C leaves the order of the evaluation of the arguments unspecified (C99 6.5.2.2p10), and LMX does not (the case `named_actual_effect_order`: the actuals are evaluated in the order WRITTEN, and a named actual `y := ..., x := ...` is evaluated where it stands, then given to the input the label names). So an actual that holds a call or a write is first put into a temporary, in the order written, only where another actual of the same call also holds a call or a write; every other actual stays inside the call. Because a direct call is a C expression, `a || f(b)` and `a && f(b)` keep the short circuit of C and need no hoisting at all (the cases `or_stops_at_a_true_left`, `and_stops_at_a_false_left`); the old Lowerer hoists every call into a frame because its calls are statements.

**A place without a source is zero, not garbage** (the journal of 14 December, `native-l2-checks-nothing`, applied on 16 December: a place read before a write in native code is not refused because «кадр обнулён при подготовке вызова»): a C local that stands for a place of the frame of the method with no value written for it is emitted ZEROED (`T x = {0}` for a record, `= 0` for a scalar, `= NULL` for a pointer); the bootstrap leaves such a local uninitialised, and Haiku found one in a probe. The test: `lexical_place_without_a_frame` and `omitted_input_takes_the_active_value` of tests/lower-run-reference.txt, and one new case that reads a declared, unwritten local before any write and expects 0.

**What the gate D names for each point:** the order of the actuals `named_actual_effect_order`, `sum_nested_actual`, `sum_through_doubled`; the shared place and the copy `fill_shares_the_frame`, `recursion_on_the_shared_place`, `recursion_with_a_copy`, `bump_leaves_the_caller_place`, `fact_keeps_the_caller_place`; the short circuit `or_stops_at_a_true_left`, `or_goes_on_at_a_false_left`, `and_stops_at_a_false_left`, `and_goes_on_at_a_true_left`; the addresses `ref_default_address`, `ref_assignment_and_actual`, `ref_call_through_a_reference`, `pointer_head_local`; the zero place as above.

### 13.13 The first slice of C: `toLmx` as a printer Thread reached by post (design for opus, 18 December; no code before he has seen it)

**Why this one.** fable_pc's map (dev/k3-actors/fable/ACTOR-MAP-20261218.md, section 4) sorts the system operators by the author's rule of two kinds (CORE 7 #post-between-threads): `fromLmx` already goes to the parser Thread by mail; `toLmx` is the one operator that is a direct call into code with a graph of its own: `sys\toLmx` (sys.lm2:21 to 25) runs `Printer arena_structure text(arena operand)` in the calling Thread, on the caller's arena, and reads the names there. By R2 («ТАБЛИЦА ИМЕН ИСПОЛЬЗУЕТСЯ ТОЛЬКО В fromLmx toLmx, А ЭТО ДЕЛАЮТ СИСТЕМНЫЕ УТИЛИТЫ КОТОРЫЕ САМИ В СВОИХ L3 THREAD») the printer is a tool in a Thread of its own. It is also the best first actor: its input is a graph and its output is a text, it has no state beyond the text it writes, and the parser service of the same kind (parser_service.lm2: a child Thread on its own lane, a request in its mailbox, a reply into the asker's, a donor arena) is the pattern to copy.

**The three pieces, in this order, each with its own gate.**

1. **Cut `printer → builder` and `printer → admission` (source only; the printer stays a direct call).** Haiku found the two calls: `printer.lm2:1120` (in `Printer arena_place field`: `Builder arena_place_declared_to_ref_lmx head`, which asks `Builder arena_name_to_int coloned`, `Builder arena_pointer_colon_to_int marks` and `Builder arena_name_to_ref_lmx head`) and `printer.lm2:615` (`Printer arena_value_to_int written`: `Admission arena_type_count_storage defaulted`). Both are READS of the graph that decide what a cell is; none writes. They are kind I (no graph of their own), so they go into one leaf module of pure predicates on cells (working name `Cells`: «what a cell is»: declared, coloned, pointer-colon marks, head of a declaration, defaulted Array), which Builder, Admission and Printer all call; no new mechanism, no mirror. Gate: the old natives byte-equal (the S158 recipe), and `printer` (tests/printer.lm2) prints the same text.
2. **The printer service (post).** `printer_service.lm2`, the pattern of `parser_service.lm2`: `PrinterService arena_thread start` makes the service arena by `Message canonical_chunk_size open(canonical ...)` and starts it as a child on its own lane; a request is `{number, graph}`; the graph that stays with its owner travels as a COPY of the used part («merge строит копию используемой части графа», the author, 6 Dec; the pattern of translation_packet.lm2), the reply is `{number, text}` in a donor arena of the service that the asker takes (R10); `sys\toLmx` becomes `post` and wait with the asker's turn limit, as `fromLmx` does. The names the printer reads are the rows of the graph it was given: a graph travels as its arena and the rows stay valid (fable, 3.2), so the first slice needs no name service. Gate: the same printed text through post as through the direct call, on every source of tests/printer-sources.txt and on the graphs of the parser set; and the failure cases (no arena, no memory, the turn limit) answer 0 as `toLmx` does today.
3. **The unit of the printer.** After 1, `Printer` reaches 17 modules (8 919 lines, 17 % of the kernel) by module in fable's count; the reach by method is Haiku's part C. The unit is the call tree of the service's turn method (`PrinterService serve`), and the bootstrap emitter's closure (the task given to Haiku) is what makes it a unit of its own today; the kernel's own unit (slice 4) emits it the same way, with no `lm_build_graph` (CORE 8: «The program graph is built once from its source and then only walked»). Gate: the census of the unit prints its modules and methods; the printer's unit holds no `walk`, `typing`, `binding`, `lower*`, `l1_*`, `reader`, `parser*` (the Must-not-reach column of the map).

**What it does not do.** It does not build the name service, does not change `Names`, does not make the printer read names by mail (D4 waits for the author), and gives the interpreter nothing.
