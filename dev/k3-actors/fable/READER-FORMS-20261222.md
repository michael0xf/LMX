# The forms the Reader answers «not written yet»: valid ones and refusals (fable_pc, 22 December 2026)

Ordered by Opus, for item 5 of `CORE.md` 0.7. **Paper only: I ran nothing.**

**The basis, and its limits.** The Reader has 36 messages «form not written yet: …» (46 calls with code 99 in
`kernel/reader.lm2`). Which records meet which message I took from one run output that stood in the VM,
`reader_check` of Sonnet's work checkout (`/tmp/k3-coder-fast-sonnet148`, 105 records with code 99: 91 of
`parser_set`, 8 of `parser_stream`, 6 of the Reader's own reference, the lead's numbers). It is not a run of main at
its head, so a count may be off by a record. `parser_random` and the checker over all files (136) are not in it. The
counts of the fences of the documents (`doc_examples`, `notWritten`) I do not have; the order below is by the records
and by whether the grammar's own text writes the form. The former parser's graph is shown nowhere as a criterion.

`G` is `html/LMX_grammar.en.md`, `D:` is `docs/spec/OPERATOR_DEPTH.en.md`. **D** marks a derivation of mine.

## 1. In one table

Fourteen messages have records; behind them stand eleven valid forms and nine refusals.

| The Reader's message | Records | What stands behind it |
| --- | ---: | --- |
| a dot that no word holds | 37 | V2, V3; refusals R1, R2, R3 |
| a depth dot with an operation after its group | 21 | V1 |
| a question mark or a colon glued to what is next to it | 14 | V4, V5; refusal R4 |
| a hash glued to what follows | 10 | V6 |
| a word glued after a closing bracket | 7 | V7; refusal R5 |
| a quoted text that does not close on its line | 7 | V8; refusal R6 |
| a word with an @ or a Mix mark inside it; an @ glued on both sides | 3 | V9; refusal R7 |
| a declaration whose TYPE is not a plain word; … a path that goes on in another form | 2 | V10 |
| an exact name that does not close on its line | 1 | V11; refusal R9 |
| a number that heads a Frame | 1 | V12 |
| a quoted text glued after a dot | 1 | refusal R8 |
| a byte that no form reads | 1 | not found: the record's source is to be looked up |

## 2. The valid forms, in the order to write them

### V1. The depth modifier `.(exp)op` (21 records)

«`.(exp)op` is one Structure headed `.` with two fields: the depth expression and the operation» (`G:1027`), with
the grammar's own examples `a .(2)+ b`, `a .(level())+ b`, `.(depth())method(a b)`. «For `a .(n)op b` the order is
`someLmx`, `a`, `b`, `depth := n`» (`D:30`).

Smallest source `a .(2)+ b`:

```text
structure fields=1
  frame head="." body=structure fields=2
    structure fields=1
      atom "2"
    frame head="+" body=structure fields=2
      atom "a"
      atom "b"
```

**D.** «The operation» of the sentence is the operation as every other is, a Structure headed by its sign with its
operands (`G:134`), so the second field is that Structure. The modified sign groups by the row of its sign. The
depth is one expression, kept in its group. Not folded by the builder where a modifier stands: the modifier is a
named argument of a call (`D:30`), not a built-in result. Beside the Reader: the Printer and the Writer write it
back as `a .(2)+ b`; the walk's notes `operand_depth` and `statement_depth` wait for it.

### V2. The slice assignment `.:`, spaced (inside the 37)

«Compound signs `:=`, `**`, `<=`, `&&`, `.:`, `::` and `->` are recognized whole» (`G:743`); the grammar writes
`matrix[:][:] .: row` (`G:1146`); «`.:` is a dedicated slice-broadcast assignment» (`D:19`).

`(a b c) .: f()`:

```text
structure fields=1
  frame head=".:" body=structure fields=2
    structure fields=3
      atom "a"
      atom "b"
      atom "c"
    frame head="f" body=structure fields=0
```

Beside the Reader: a row of `.:` in the table of the operations; the walk's note `sign` covers it today.

### V3. A dot that stands alone is an atom (about 4)

«A dot after indentation spaces is an ordinary `.` atom» (`G:433`). `call(` / `    . int: a b` / `    . ret: int)`:
the body of `call` holds `atom "."`, the Frame `int`, `atom "."`, the Frame `ret`. **D:** a spaced dot in the middle
of a line is the same atom, as a spaced `\` is a value (`G:1085`, «`a \ b` is three values»). `x: a .. b` (one
record) is two signs glued and no sentence names it: for the lead.

### V4. A group as the complete head before a colon (3)

«`(): value` instead has the distinct head `()` and a body containing `value` … A nonempty bounded group can also be
a complete head before a colon, as in `(Model): p`; the group is retained as the complete head» (`G:497`).

`(Model): p`:

```text
structure fields=1
  frame head="(Model)" body=structure fields=1
    atom "p"
```

The head is a composite name, a Structure of its parts; the dump prints a composite name by its text, as it does in
the accepted `frame head="(a :: T)"`. `(): p` has the head `()`, `(a b): p` the head `(a b)`.

### V5. An indexed head before a colon (about 5)

«The complete head is preserved» (`G:345`); the colon form «use the same structural rule regardless of the head
spelling» (`G:343`). `arr[i]: x` is a Frame whose head is `arr[i]` with the body `x`; `T[5]: args` likewise.
**Corrected by the lead on 22 December, and I agree:** in `stack\items[i]: x` the path is NOT the head. The path is
one Structure headed `\` (`G:1083`) and the body belongs to its last step, since how a body was written is not kept
(`G:987`): it is `\` of `stack` and the Frame headed `items[i]` with `x`. `arr[i]: x` stays as written above.

### V6. A Structure disabled by a glued `#` (10)

«In `#Draft:` the whole Structure and its nested fields are disabled. The same applies to `#block: a b` and
`#(a b)`. A disabled Structure keeps the `#` in its name, for example `#Draft` or just `#`» (`G:630-632`).

`#(a b)`:

```text
structure fields=1
  frame head="#" body=structure fields=2
    atom "a"
    atom "b"
```

`f(#(b c))` holds that Frame as its one actual; `#a[i] y` is the Frame `#a[` with `i`, then `y`. Beside the Reader:
«The translator skips such names», so the walk passes a disabled field over and notes nothing (its notes
`operand_disabled`, `statement_disabled` go); the Writer writes the `#` back.

### V7. The occurrence selector in a step of a path (2)

«A repeated name is selected by a zero-based occurrence: `S\(number)field`. The whole `(number)field` head is
retained, with the number expression and name or call inside» (`G:1095`). `x: a\(i)b`: the path has two fields, `a`
and ONE step whose head is the composite `(i)b`: the group with its expression, then the word. No Square, and no
atom that begins with a bracket. Beside the Reader: the walk's steps of a path and the Writer.

### V8. A string with a spliced line end (1 or more of the 7)

«A backslash immediately followed by a physical line ending splices that ending out of the value. Any spaces on the
next line remain literal contents» (`G:233`). `y: (a "x\` newline `y" b)` gives the one text `xy` between `a` and
`b`. Three more records carry the same message (875, 878, 912); I did not open their sources: they may be the
multiline quoted text of 1.4.2.

### V9. A Mix mark inside a word (1)

`a{m}b@`. Mix is a superstructure and its grammar is carried over (the author, 20 December). Last among the valid
forms; its sentence is grammar 2.8.

### V10. A TYPE whose base is an indexed item (2)

`p :@a[1] x`, `p :@a\b[1] x`. «A single declaration's complete requirement can come from a type variable or a
computed expression» (`G:850`); an extent or a base written as an expression keeps the ordinary rules (`G:915`).
The declaration stays as written with its head as parts: `atom ":"`, `atom "@"`, the indexed item, then the value.
**D:** the base is read as one expression, so `a[1]` is the Frame `a[` with `1`.

### V11. An exact name over several lines (1)

«Spaces, operation signs and line breaks inside the backticks belong to the name» (`G:166`). A name that closes on a
later line is one atom with its backticks. Only a name that never closes is a refusal (R9).

### V12. A colon after a number (1)

«A number, signed or not, is never a head» and the colon after it «is an atom» (`G:1006`). `1: x` is three fields.

## 3. The refusals: words, never 99

Each of these is a text the documents do not allow. The answer is a refusal with the rule's words, as `x:=5` has
today (`sign_assign_glued_refused`, REFUSED 207).

| # | The text | The words | The sentence | About |
| --- | --- | --- | --- | ---: |
| R1 | `a .+ b`, `a .** b`, `a .= b`, `a .:: b`, `a .Lib\op b`, `(a b).+` | a dot before an operation needs its group: `.(depth)op` | «There are no general `.op`, `..op` or `...op` abbreviations» (`D:19`) | 12 |
| R2 | `a.:x`, `a.: x`, `c.: x 1` | a sign of two operands is separated from both | «A binary operation is separated from both operands» (`G:730`); «`a-b` and `x:=5` are errors» (`G:741`) | 8 |
| R3 | `x: f(a).b`, `x: a[1].b`, `x: a .b`, `x: .b`, `c. .abs(-7)` | a dot joins a name and its first member only | «One dot between an initial identifier and its first member is accepted for any identifier root» (`G:1091`); a later step is written `\` (`G:1087`). **D** | 7 |
| R4 | `x: a?b:c`, `x: a ?b :c`, `f(a?b:c)` | a question mark needs its own colon, both spaced | «A **separate colon** divides the alternatives»; «The question mark has no partner, so the conditional expression is incomplete» (`G:779-781`) | 6 |
| R5 | `y: f()g`, `a[1]b` | a word stands glued after the closing bracket of a call or of an index | between two fields stands a space, a comma, or a boundary «inside attached unary, call, type and path forms» (`G:1398-1404`, the EBNF's field_boundary); a word after `)` of a call or `]` of an index is none of those. **Corrected on 22 December:** `(1)x` is NOT of this kind: it is the occurrence form of a name, valid wherever a name is (`html/LMX_semantics.en.md` :849, «A frame reference, path step, call target or named actual uses `(i)name`»), one composite name of two parts | 1 |
| R6 | `b: "abc` and the line ends | a quoted text does not close on its line | «An unescaped physical newline before the closing quote is an error» (`G:233`) | 3 |
| R7 | `x: x@y` (**`a\@b` taken out on 24 December, see below the table**) | a word stands glued after a postfix `@`, as in R5 | «Attached prefix `@x` takes an address; attached postfix `x@` dereferences» (`G:152`); to address a path, `@(S\field)` (`G:745`). **D** | 2 |
| R8 | ``x: a.`op` `` (**withdrawn on 24 December, see below the table: it is a reading**) | an exact name stands glued after a dot | «There are no historical dotted aliases» (`D:65`); the name rules give a dot inside a word, not before a quoted one. **D** | 1 |
| R9 | an exact name that never closes | an exact name is not closed | «The closing backtick is required» (`G:186`) | — |

`x: a ?b :c` is refused today as «not written yet» by the accepted record `colon_04b_spacing5`; that record moves to
R4's words.

**Corrected on 24 December by the author's word on `p\@field`** («Там должны быть просто приоритеты, причем здесь \@ ?»,
`LMX_blog/2026-12-24-path-and-address-by-priorities.md`). A spelling that the order of signs reads gets no refusal of
its own.
- **R7, `a\@b`: no refusal.** «Prefix `@` binds before postfix `@`, which binds before path `\`» (`G:745`): it is
  `a\(@b)`, a computed step, the same graph as the spelling with the brackets. `x@y` stays an error, and by adjacency
  alone: a word glued after a postfix sign, the fault of R5 (`f()g`), with no rule about `@` on two sides.
- **R8, ``a.`op` ``: no refusal (D).** «One dot between an initial identifier and its first member is accepted for
  any identifier root» (`G:1091`), and an exact name is a name, whole token (`G:166`, `G:175`). So it is the root `a`
  and its first member `` `op` ``. The sentence I cited («no historical dotted aliases») is about `a .+ b`, not this.
- **R3 stays:** the dot is no sign of the order (`G:745` names calls, indices, the two `@` and `\`); the book gives
  it one place, after an initial identifier, and `.(`; a step after a call or an index is written `\`.
- **R5 stays:** adjacency.

## 4. Messages with no record in this run

Twenty-two of the 36 messages met no record here: Mix marks over several lines, a percent sign, a run of `=` or `*`
that begins an indented line, a closer left of the line its bracket opened on, a slice colon, the forms of a
declaration's head, and others. The leading colon of a slice (`[:3]`, `[::-1]`) is among the documents' own
examples (`G:1014-1016`) and is refused as «a declaration that no single name stands before»: it belongs right
after V2. For the rest: no record waits, so each is judged when a record or an example of the documents needs it.

## 5. What a record must do when its form is mixed

Some records hold valid and refused lines in one file: record 266 has `(a b c) .: f()` beside `(a b c).:f()` and
`a.:f()`; record 295 has `T[5]: args` beside `S\(5)name`. The former parser gave a graph for all of them. By the
rules above part of such a file is refused, so the whole file is. Such a record is split into one source a form,
each with its own expectation; else a refusal hides the valid forms beside it.

## 6. For the lead

1. Three shapes are mine and decide the print: V1 (the operation with its operands as the second field of `.`), V5
   (the whole path as the head) and V7 (one composite step). Confirm or reverse before fifth writes them.
2. `x: a .. b`, and the record «a byte that no form reads»: no sentence found, and one source not looked up.
3. R3, R5, R7 and R8 are refusals by derivation. If a sentence gives one of those texts a meaning, it moves to
   section 2.

## 7. A glued TYPE is one value in every place (the lead's rule, checked; 22 December)

fifth found that with the parts of a head spread among the fields, `[k]field` and `[k] field` give one graph. The
lead's rule: a glued TYPE is ONE value wherever it stands: the head before a colon, a field of a list, an actual,
the field after the `:` of a declaration kept as written. **The rule is right, and it corrects my own form** for
`r :@[2]q` (I wrote `:`, `@`, the Square and `q` in one row) and the accepted `grouped_type_heads`.

**The sentences.** «The prefixes and the base form a single head. Write them **with no spaces between them** …
Spaces in `[] @int` and `[n] @(N)T` split the head» (`G:913`). «A composite form can omit the base. For example,
`[](3)`, `[]@`, `[5]@` and `[](2)@(3)` are already complete heads» (`G:939`). «The graph retains the complete written
head `[n]@(m)T` and both expression Structures» (`G:951`). «A computed type remains one Structure in its source form»
(`docs/spec/LMX_semantics.en.md:3011`). And the author, 1 December: one form of a TYPE at any place, no rules per
slot.

**1. How it is told from a written group `([3] int)`, with no mark of spelling.** By what the kernel has already.
A field is a value and a name (`layout.lm2:109-113`: the name is «a canonical string, the Structure of the parts of
a composite name, or 0»), and `Printer\arena_place\field` tells the kinds by them (`printer.lm2:1256-1278`): a value
that is a name record is an atom; a Structure with no name is a group; a Structure with a name is a Frame.
**D.** A bare word is a field whose value is its own name. A glued TYPE standing alone is the same thing with a
composite name: the field's value is the composite Structure, and the slot is named by that very Structure. So:

| The field | Its value | Its name |
| --- | --- | --- |
| `int` | the name record | itself |
| `[3]int` | the composite Structure of the parts | itself |
| `([3] int)` | a Structure of two fields | none |
| `[3]int: x` or `[3]int(x)` | the body | the composite Structure |

One more row in `field`: a Structure whose name is itself is a bare composite. Nothing is kept of the spelling; it
is the difference between `f` and `(f)`, which the graph holds anyway. `[k] field` stays two fields, a Square and
an atom.

**2. How the dump prints it.** Not as its parts in the row of its neighbours, which is what made the two graphs
one. One line of its own, and the parts under it:

```text
atom parts=2
  Square structure fields=1
    atom "3"
  atom "int"
```

A group stays `structure fields=2`. A Frame headed by a composite keeps the print it has (`frame head="(a :: T)"`).
So `r :@[2]q`, kept as written, is `frame head="r"` of two cells: `atom ":"`, then `atom parts=3` holding
`atom "@"`, the Square with `2`, and `atom "q"`.

**3. What moves.** One branch of the Reader does the spreading: «and elsewhere, where it is a TYPE, its parts as
fields» (`reader.lm2:1593-1594`), with the declaration's twin at `:1988`. Every record that passes it moves, and a
probe at that branch counts them; by name I know `grouped_type_heads` and its two neighbours in the Reader's own
reference, the sample of `parser_output`, the nine records with a `]…` atom, record 293 (`return: [](2)int`, three
fields that are one) and the `prefix_type_*` records 283, 288, 290, 295. The consumers that read the parts in a
row: the Builder's reading of a declaration's head, `SquareParts`, the Printer and the Writer, and
`context_named\carry`, which copies a composite as one already (`graph_transfer.lm2:214-215`).

**One thing the rule brings with it, for the lead.** In a declaration kept as written the TYPE is then one value
after the cell `:` for a composite and for a path (`decl_type_path_is_cast_shaped` has it so today), while a plain
word is fused with its colon, `atom ":T"` (`colon_14_type_T`, and my forms for e1, e3 and e4). «One form at any
place» asks the same for the word: `atom ":"`, then `atom "T"`. If you take it, those records move too; if not, the
word is the one exception and should be said to be one.

## 8. Atoms and heads of the two references that are no word (asked by the lead; a script, 22 December)

The script read every `atom "…"` and every `frame head="…"` of `tests/reader-own-reference.txt` (389 atoms, 219
heads) and `tests/parser-set-reference.txt` (3,456 atoms, 2,169 heads) and set aside what is no word by `G:148` (the
separators) and `G:150` (the boundary signs), no number, no quoted text, no exact name.

**Decided already.** The colon fused with its TYPE: 5 atoms of the own reference (`:T`, `:int`, `:@KernelPages`) and
26 of the set (`:int` 13, `:real` 3, `:@int` 3, `:decimal` 2, `:@a` 2, `:lmx`, `:@@int`, `:c.FILE`, `:c`). The nine
`]…` atoms of the set.

**New, all in the set, none in the own reference:**

| The atoms | Count | Why no word | What the grammar gives |
| --- | ---: | --- | --- |
| `@value`, `@x`, `@y`, `@@y`, `@cell`, `@@pp`, `@p`, `@int`, `@@x`, `@b` | 16 | the address sign fused with its word | «Attached prefix `@x` takes an address … Both are unary Structures» (`G:152`): `frame head="@"` over the word, once for each `@` (the accepted `op_address`) |
| `p@` (11), `1@` | 12 | the dereference fused | the same sentence: `frame head="var@"` (the accepted `op_dereference`) |
| `py.` (8), `c.` (4), `a.` (3) | 15 | a word that ends with a dot | they come from `c.: x`, `c. .abs(-7)`, `a.:x`: refusals R2 and R3 above, so the records leave as graphs |
| `x@y` | 1 | an `@` inside a word | refusal R7 |
| `@@` | 1 | a run of `@` alone | a head of prefixes with no base (`G:939`): one composite value by section 7, not an atom of two signs |
| the signs standing as atoms: `+` 76, `:=` 59, `?` 33, `.` 32, `::` 19, `.:` 13, `-` 13, `=` 9, `&&` 4, `*` 4, `--` 3, `%` 2, `>`, `->`, `**`, `**=`, `!` | 271 | an operator as a field among its operands | «Unary and binary operations are Structures headed by their operator» (`G:134`). These are the flat rows of the former parser, the content of the 185 records «not compared»; the oracle turns them into Frames |

Three signs are rightly atoms where they stand alone, and need a look record by record, not a rule: `:` (68: a
slice separator, or after a number, `G:1006`), `\` (45: the scope standing alone, `G:1085`; a step of a path
written flat is not) and `@` (20: «A standalone `@` is the type `@`», `G:730`).

**Heads.** Fused with the address sign in the set: `@arr[`, `@[`, `@for` (3 heads): `@encoded[i]` is the address of
the indexed item (`G:745`), `frame head="@"` over the index, as the accepted `index_word_under_address`. Heads that
are a composite TYPE (`@[]int`, `@@int`, `@(2)int`, `[](2)int`, `[]@`, `(Model)` and 20 more) and heads that are a
quoted key (10) are heads the grammar gives. The own reference has none to mend.

So after the two slices in hand, the kinds left are three: the address and the dereference fused with a word (28
atoms, 3 heads), and the flat operators (271), which the oracle already owns. I found no fourth kind.

## 9. V13. The arguments of a matrix operation (asked by the lead, 22 December)

`G:` is `html/LMX_grammar.en.md`, `T:` is `docs/spec/TENSOR_EXPRESSIONS.md` (Russian; the quotations are mine in
English). Paper: no record of `parser-set-reference.txt` holds a square operation with arguments (the sources stand
in `tests/printer-sources.txt` and `tests/pair-sources.txt`, which carry no expected graph), so the texts are here;
when records are made I put them into ORACLE-OPERATIONS by number.

### What the sentences fix

1. **The head is the name of the operation, `[*]`.** «`A [*] B` … the atom `[*]`: the operation without arguments»
   (`G:1044`, the third column); «The configuration is kept apart from the canonical name. The exact name
   `` `[*: 1:0]` `` stays a literal identifier» (`T:487`). So the arguments never enter the head.
2. **A and B are its operands**, in order; the prefix form has one. «A square operation has a binary form, separated
   from both operands … and a prefix form, which adjoins its operand» (`G:1054`). «`A [op: args] B`: `left`, `right`
   and `args`; `[op: args]A`: `right` and `args`» (`T:344-345`).
3. **The arguments are ONE input, `args`, held as the general parser built them.** «`args` is everything written
   after the colon up to `]`, in the form in which the general parser built it. One common template method of LMX
   reads it and builds the configuration» (`T:357`); the DATA of the template names the input: `right :@, args :@`
   (`T:354`). So the clean graph holds no `axisRules`, no `contract`: the method makes those when it runs.
4. **Inside `args` the signs are cells and no operations.** This is the list's own exception, and it has three
   sentences: the table gives `A [/: 0=0] B` as «the atoms `0`, `=`, `0`» and `A [*: 1:0] B` as «the atoms `1`, `:`,
   `0`» (`G:1047-1049`); «Spaces inside a configuration already recognised obey ITS grammar» (`T:410`); «The sign
   inside a link describes coordinates and does not ask the kernel to be a multiplication» (`T:423`). So in the list
   after `op:` nothing is grouped, nothing folded (`0 = 0` is not the number 1) and the spacing rule of a binary
   sign is not asked. A GROUP inside the list has its ordinary context («Expressions of indices, sizes and parameters
   are read by the general parser», `T:414`): `[*: (n + 1):0]` holds the addition as an operation in its group.
5. **A setting is an ordinary named actual.** «`reduce := min` passes an ordinary reference to a method as a named
   setting … Other options are the same ordinary named fields» (`T:464`). The table: «Frame `+`, then the setting
   field» (`G:1048`): the semicolon closes the list, and what follows it in the square is an ordinary field, where
   the usual expression rules hold (`G:915`).
6. **No arguments and an empty list differ.** «An empty group `()` and an absent group are retained separately»
   (`G:1074`); «The absence of `args` and the empty list differ» (`T:357`).
7. **`[*(1:0)]` and `[op(1:0)]` are the colon form.** «the same as `A [*: 1:0] B`» (`G:1051`).

### Where the table leaves the shape open: two proposals each, and my choice

**Point 1. Where `args` stands in the operation.**
- (a) A named actual after the operands: `args := (cells)`. It is how the operation would be called by name
  (`` `[*]`(A B args := (1:0)) ``, as `T:491` writes `` `[/]`(A B) ``), and how the other service input goes:
  «Explicit depth is passed as named `depth := value`; without a modifier the argument is not added»
  (`docs/spec/OPERATOR_DEPTH.en.md` :28). Without arguments nothing is added, which is the accepted `A [*] B`.
- (b) An unnamed third Structure. Then the prefix form with arguments, `[+]` of A and the list, is two cells as the
  binary form without arguments is, and the left side would need a skipped position to tell them apart.
- **My choice: (a).** No cell of the operation is ambiguous, a setting stands beside it in the same form, and
  toLmx can tell the list from an operand by its name.

**Point 2. How the list is held.**
- (a) Its cells in a row, as the general parser built them: `1`, `:`, `0`; a comma between rules leaves nothing
  (`G:412`: a comma ends an expression and adds no Structure around single fields).
- (b) One Structure a rule. But a comma serves two things in a configuration: between rules (`0 = 0, 2:1`) and
  between the positions of the output part (`-> 1,0`, `T:407`), so the builder would have to know the
  configuration's grammar, which `T:357` gives to the method.
- **My choice: (a).** It is the sentence. The cost, said plainly: with unary rules, `1:, 2:` and `1:2, :` are the
  same cells. No form of the documents writes two unary rules; if one is needed, that is a question of the
  configuration's grammar for the author, not of the graph.

**Point 3. The empty list.** `[*: ()]` gives `args := (())`, the list holding the one cell `()` «as built»; `[*()]`
would give `args := ()`. Both are «present and empty» after the common removal of single-element wrappers
(`H:` 6.1). **My choice:** keep both as built; no special case in the builder.

### The forms

`A [*] B`: accepted today (`tests/parser_set.lm2` :418): the operation `[*]` of two, no third cell. toLmx writes `A [*] B`.

```text
structure fields=1
  frame head="[*]" body=structure fields=2
    atom "A"
    atom "B"
```

`A [*: 1:0] B`: the pair is three cells. toLmx writes `A [*: 1 : 0] B`.

```text
structure fields=1
  frame head="[*]" body=structure fields=3
    atom "A"
    atom "B"
    frame head=":=" body=structure fields=2
      atom "args"
      structure fields=3
        atom "1"
        atom ":"
        atom "0"
```

`A [*(1:0)] B`: «the same as `A [*: 1:0] B`» (the table); which bracket wrote a body is not kept (`G:987`). toLmx writes `A [*: 1 : 0] B`.

```text
structure fields=1
  frame head="[*]" body=structure fields=3
    atom "A"
    atom "B"
    frame head=":=" body=structure fields=2
      atom "args"
      structure fields=3
        atom "1"
        atom ":"
        atom "0"
```

`A [*: ()] B`: the present empty list: the one cell `()`. toLmx writes `A [*: ()] B`.

```text
structure fields=1
  frame head="[*]" body=structure fields=3
    atom "A"
    atom "B"
    frame head=":=" body=structure fields=2
      atom "args"
      structure fields=1
        structure fields=0
```

`A [*: -> 1 0] B`: the output part: the atom `->`, then the positions. toLmx writes `A [*: -> 1 0] B`.

```text
structure fields=1
  frame head="[*]" body=structure fields=3
    atom "A"
    atom "B"
    frame head=":=" body=structure fields=2
      atom "args"
      structure fields=3
        atom "->"
        atom "1"
        atom "0"
```

`A [/: 0=0] B`: «the atoms `0`, `=`, `0`»; glued or spaced the same cells, nothing folded. toLmx writes `A [/: 0 = 0] B`.

```text
structure fields=1
  frame head="[/]" body=structure fields=3
    atom "A"
    atom "B"
    frame head=":=" body=structure fields=2
      atom "args"
      structure fields=3
        atom "0"
        atom "="
        atom "0"
```

`A [+: 1:0; reduce := min] B`: the setting is an ordinary named actual beside `args`. toLmx writes `A [+: 1 : 0; reduce := min] B`.

```text
structure fields=1
  frame head="[+]" body=structure fields=4
    atom "A"
    atom "B"
    frame head=":=" body=structure fields=2
      atom "args"
      structure fields=3
        atom "1"
        atom ":"
        atom "0"
    frame head=":=" body=structure fields=2
      atom "reduce"
      atom "min"
```

`[+: 1:]A`: the prefix form: one operand; the omitted part of the pair is simply absent after its colon. toLmx writes `[+: 1 :]A`.

```text
structure fields=1
  frame head="[+]" body=structure fields=2
    atom "A"
    frame head=":=" body=structure fields=2
      atom "args"
      structure fields=2
        atom "1"
        atom ":"
```

`A [lo(1:0)] B`: a name for a sign («with a name, `[op(1:0)]` is a Frame» for the general parser; the same operation in the clean graph). toLmx writes `A [lo: 1 : 0] B`.

```text
structure fields=1
  frame head="[lo]" body=structure fields=3
    atom "A"
    atom "B"
    frame head=":=" body=structure fields=2
      atom "args"
      structure fields=3
        atom "1"
        atom ":"
        atom "0"
```

`A [*: a:b] B`: a colon right after a NAME heads a Frame (`G:1006`), so a pair of names is one cell. toLmx writes `A [*: a: b] B`.

```text
structure fields=1
  frame head="[*]" body=structure fields=3
    atom "A"
    atom "B"
    frame head=":=" body=structure fields=2
      atom "args"
      structure fields=1
        frame head="a" body=structure fields=1
          atom "b"
```

`A [*: 0=0, 2:1] B`: two rules: six cells in a row (the choice of point 2 below). toLmx writes `A [*: 0 = 0, 2 : 1] B`.

```text
structure fields=1
  frame head="[*]" body=structure fields=3
    atom "A"
    atom "B"
    frame head=":=" body=structure fields=2
      atom "args"
      structure fields=6
        atom "0"
        atom "="
        atom "0"
        atom "2"
        atom ":"
        atom "1"
```

### Not V13 forms

- `x: [*: 1:0, 2:1]` (of Coder's list): the square stands alone, with no operand on either side. «A square
  operation has a binary form … and a prefix form, which adjoins its operand» (`G:1054`): this is neither, so it is
  no operation. It stays what the general parser gives, a Square holding the Frame `*` with its cells. Whether the
  cells of that Frame are then read by the usual rules (and the glued `1:0` stays atoms only because a colon is no
  binary sign) is the ordinary square; nothing of this section applies.
- `A [*:` with nothing closing it, and a square operation under a depth modifier (`x: a .(0)[+] b`): the first is
  the Reader's refusal of an unclosed bracket; the second is V1 over this form, `frame head="."` of the depth group
  and the operation `[+]`.

### What it touches beside the Reader

The Builder (the pattern «operand, square that names an operation, operand» and the prefix one; `G:1072`: «Once the
name is resolved, the matrix operator template reads the operation arguments»), the Writer (the compact form with
the list after `op:` and the settings after `;`; a list is written with spaces between its cells, which reads back
as the same cells), `tests/pair.lm2` for the proof of the pair, and the walk, which has nothing to compile here
until the common template method exists: a note, «a matrix operation with arguments».

## 10. A TYPE that begins with `@` and is a path or an indexed item (22 December, on Opus's question)

One shape, the common parser's, the same behind a declaration's colon and in a cast group:

| source | graph |
| --- | --- |
| `entry :@Calls\Host` | `\` of the Frame `@`[`Calls`] and `Host` (accepted own `decl_type_path_is_cast_shaped`) |
| `p :@a\b[1] x` | `\` of the Frame `@`[`a`] and the Frame `b[`[`1`] |
| `p :@a[1] x` | the Frame `@` of one child, the Frame `a[`[`1`] |

The sentences: `G:745` (indices bind before prefix `@`, prefix `@` before path `\`); the EBNF `G:1576-1577`
(a path step and an index are suffixes «attached to the preceding source item») and `G:1442-1444` (no path among
the bases of a head); the EBNF comment `G:1456-1457` («Each nested region uses the common parser»); the author,
1 December: one type form at any place. `G:913` («The prefixes and the base form a single head») speaks of the base
TYPE of 5.2; the composite of `:@(P)Model` is that head. What 4.2 says of `item :@(N)Lib\T` is the meaning of the
value in a TYPE position, read by the consumer: the prefixes on the first item are those of the TYPE the path
leads to. **D**: the walk cites that sentence where it reads so.

Left for after the judged tree: a bare `@Word` behind the colon is the one name `atom "@Word"` (five records),
and before a path step it is the Frame; by the same rule the bare one should end as the Frame.

A quoted text takes no postfix `@` (`G:1116`); after a closing quote `(`, `[` and `:` stand, a glued word, a glued
quote and a suffix sign are refused (`G:240`).

## 11. The depth modifier before a path, a square or a colon; `\: 1` (22 December, on Opus's question)

**One rule (corrected the same day; «glued» was wrong, found by fifth).** The operation of `.(exp)` is the NEXT
source item after the group on the line, glued or spaced: a sign, a call, a square, a word or a path. The author's
text, `html/LMX_semantics.en.md` :670: «In `1 + .(2) myFunc(a b)` it goes to `myFunc`», and :672 «to the operation
or method directly after it»; the accepted line `tests/parser_set.lm2` :372 `x: a .(2) + b`. With an item the
Structure `.` has its two fields (`G:1606-1609`); where none follows (the end of the line, a closing bracket, a
colon, a comma) it is `REFUSED 34` at the dot, as the nine accepted own records.
Whether a name or a square is an operation is the semantic analysis's to know (5.7: «At any given point `op` has
one meaning»). A path as the operation: `docs/spec/OPERATOR_DEPTH.en.md` :13 and `x .(1 + 1)DepthProbe\apply 20`;
a square: «`A .(0)[*] B` selects scalar cells»; `.(d):` «is not an assignment alias» (:16).

| record | source | answer |
| --- | --- | --- |
| 416 | ``x: .(f(2))Lib\`op with (spaces)\` tail`` | valid: `.` of the group and the path, then `tail` |
| 425 | `x: a .(0)[+ -] b` | valid: `a`, `.` of the group and the Square, `b`; the Square holds ONE field, the Frame `-` of [the Frame `+` of two Skips, Skip] (corrected the same day: my two atoms had no sentence) |
| 562 | seven lines | valid; line 6 is `a`, `.` of the group and the path `Lib\op`, `b`; lines 4-5 are not folded (**D**); line 7 continues line 6 by `G:730` (**D**) |
| 267 | the same with `a .(0): f()` | `REFUSED 34` at that dot |
| stream 70 | `a..(2) b.. c` | valid: the word `a.`, `.` of the group `(2)` and the word `b..`, then `c` (the item after the group is spaced) |
| 558 | `\: 1` | the Frame headed `\` with the body `1`: `G:1056` (a sign with a colon right after it heads a Frame), `G:150` (`\` is a sign), EBNF `G:1443`, `G:1446` |

**Signs with no operand (`y: + -`, `y: [+ -]`, 425).** The usual grouping, every absent operand a PositionalSkip:
`+ -` is `_ + _ - _`, the Frame `-` of [the Frame `+` of two Skips, Skip]. `html/LMX_semantics.en.md` :632-636
(an incomplete expression is a valid graph, «The error belongs to that numeric use»), `G:725` («A required operand
does not come from an arbitrary neighbouring Structure … an operation consumed as an expression must satisfy its
operand contract»), `G:146`, `G:915`. The Reader's 207 for it has no sentence. `[*]` does not reach this rule: 5.7
names it first. **D**: the edge of a region stands to a sign as the edge of a line; a sign alone in its region is
the Frame of two Skips.

## 12. The last twelve sources that answer 99 (22 December, on Opus's question)

No branch for one spelling: where the common road gives a reading, that is the reading; a refusal carries the code
and place of an accepted record of the same fault. Seven readings, five refusals. **D** marks what no sentence
says in so many words.

| # | source | answer | the sentence |
| --- | --- | --- | --- |
| 1 | `  f(` and `)` left of the opener's level | `REFUSED 13 2:1`, as own `group_shallow` | `G:484` «Inside a bounded form, a continued physical line must be deeper than the line that opened it. Only a line beginning with the matching closer may return to the opener's level» |
| 2 | `  ===` (an indented run of `=` or `*`) | no fence: the run is read as signs by the sign rules, and a run that spells no sign is `REFUSED 207` at its first character (`1:3`), as `{..` | `G:288` «Both fences start at column zero», `G:646` «A pure column-zero line of N asterisks»; `G:150` (the signs form operators) |
| 3 | `#{a}` | a reading: the Mix Structure, disabled, `#` in its name (**D** for the dump's line, as `#[a]`) | `G:630` «the whole Structure and its nested fields are disabled. The same applies to `#block: a b` and `#(a b)`», `G:632`; a Mix form is a Structure (EBNF `mix_structure`) |
| 4 | `:int 5` | a reading: the atoms `:`, `int`, `5` | `G:1006` «a colon with no head on its left, after a number, after another colon or at the start of the region, is an atom» |
| 5 | `1 :int 5` | a reading: the atoms `1`, `:`, `int`, `5` | `G:1006` the same, and «A number, signed or not, is never a head» |
| 6 | `x :[]int(1) 5` | a reading: `x` of `:`, the composite of the empty Square and the Frame `int` with `1`, `5` (**D** for the composite's parts) | `G:913` «The prefixes and the base form a single head»; `G:857` «the complete expression `type(sample)` supplies the requirement»; own `grouped_type_heads` |
| 7 | `x :(int) 5` | a reading: `x` of `:`, the group of `int`, `5` | `G:853` «A single declaration's complete requirement can come from a type variable or a computed expression»; section 10 (the common grouping behind the colon) |
| 8 | `x :S\p@ 5` | a reading: `x` of `:`, `\` of [`S`, `var@` of `p`], `5` | `G:745` «Prefix `@` binds before postfix `@`, which binds before path `\`»; `G:1083` «A computation Structure in a slot is evaluated to obtain the pointer for the next transition»; what `@` means in a TYPE (`G:1116`) is the consumer's |
| 9 | `x :S\ p 5` | `REFUSED 207 1:5`, as own `backslash_glued_before_refused` | `G:1085` «`a\ b` is an error» |
| 10 | `p@[1]` | a reading: `var[]` of [`var@` of `p`, `1`], as own `index_then_path_step` indexes a group | `G:501` «The opening `[` of an index must immediately follow the expression being indexed» |
| 11 | `fo{# c` (not closed) | `REFUSED`, the code and place the Reader gives an unclosed bracket at the end of the document (own `unclosed_square_at_end`, `mix_blank_line_unclosed_wrapper` hold `REFUSED` alone) | `G:484` «Round, square and Mix regions use the same source-level rules»; `G:618` «the outer wrapper still needs its `}`»; `G:648` (the closing `}` ends a line comment in a Mix document) |
| 12 | `fo{)}r` | `REFUSED 33 1:4`, as own `off_lost` | `G:499` «A closing bracket without an opener is an error. A bracket inside Mix cannot close an outer pair: `x: a {)} b` is invalid» |

With these the message «form not written yet» and the code 99 have no source left in the Reader.

## 13. Fourteen more sources of the pair test that answer 99 (22 December, on Opus's question)

All fourteen are readings by the common road; none is a refusal. One rule is used four times and stated once:

**What is a head.** A head is what the EBNF's `head` gives (`G:1438-1446`, `G:1461-1463`): its prefixes, a base
(a name, an exact name, a quoted text, a sign, a square, a bounded group) and the squares glued to it. A head with
a group glued, or with a colon right after it, is a Frame, and the complete head is retained (`G:345`, `G:497`).
A call and the result of a suffix are no heads BEFORE A COLON: a colon after them has «no head on its left» and is
an atom (`G:1006`). **Corrected the same day:** a GROUP glued behind an item is the call of that item whatever the
item is, a call among them: the author's text has it, `html/LMX_semantics.en.md` :2148 «Direct `choose(T)(args)`
invokes the selected target». So `f(x)(y)` is the Frame headed by the call `f(x)` with `y`, and no refusal.

| # | source | reading | the sentence |
| --- | --- | --- | --- |
| 1 | `[+: 1:] A` | two fields: the Square holding the Frame `+` of `1`, `:`; then `A` | `G:1054` «a prefix form, which adjoins its operand»: with the space it is neither form, so no operation (section 9, «Not V13 forms») |
| 2 | `#[*: 1:0] A` | two fields: the disabled Square (`#` in its name, as `#[a]`) holding the Frame `*` of `1`, `:`, `0`; then `A` | `G:630-632`; the same |
| 3 | `values[foo: 1:0]` | the index of `values` holding the Frame `foo` of `1`, `:`, `0` | `G:1006` «`values[lo:hi]` gives a Frame `lo` with the body `hi`»; a colon after a number is an atom |
| 4 | `#[](3)x: 1` | the disabled Frame headed `#[](3)x` with `1`, as `#(a b): c` | `G:630-632`; `G:913` (the prefix, its group and the base are one head) |
| 5 | `f(x)[0]: y` | three fields: `var[]` of [the Frame `f` of `x`, `0`], the atom `:`, `y` | the rule above: an indexed call is no head; the same as `#f(a): x` of ORACLE-OWN |
| 6 | `h: x -@y` | `h` of two fields: `x`, and the Frame `-` of one child, the Frame `@` of `y` | `G:417` «`f(a -b)` … Two arguments, `a` and `(-b)`: a unary minus adjoins its operand»; `G:730` |
| 7 | `s :"text"` | `s` of `:` and the quoted text | `G:853`; a quoted text is a base of a head (`G:1442-1445`) |
| 12 | `s :"text" 0` | `s` of `:`, the quoted text, `0` | the same |
| 8 | `f :() 1` | `f` of `:`, the empty group, `1` | `G:497` «Empty `()` is a bounded Structure»; `G:853` |
| 9 | `f :(a :int, b) a + b` | `f` of `:`, the group of [the Frame `int` of `a`; `b`], and the Frame `+` of `a` and `b` (corrected the same day, found by helper: a declaration with a written word TYPE is the Frame of the TYPE, own `p0_e6_no_value_then_one`) | the common grouping behind the colon (section 10; section 12, row 7); what the group means there is the consumer's |
| 10 | `a[1](2)` | the Frame headed `a[1]` with `2` | the rule above: `a[1]` is a base with its square; own `empty_index_heads_before_a_colon` prints such a head |
| 11, 13 | `(a + b)(1)` | the Frame headed by the group `(a + b)` with `1` | `G:497` «A nonempty bounded group can also be a complete head … the group is retained as the complete head»; `G:363` (the colon form and the bracket form are one Frame) |
| 14 | `p :@a\[b] 0` | `p` of `:`, `\` of [the Frame `@` of `a`, the Square of `b`], `0` | `G:1584-1587` (a square is a path step); section 10 |

**D**: the dump's line for a disabled square (rows 2 and 4) and for a head that is an indexed word (row 10).
By the same rule `p@:` is `var@` of `p` and the atom `:`, not a Frame headed `p@`; if a record holds the Frame, it
is to correct.

**Left for after the Reader is closed (Opus's question).** One TYPE behind the colon has two shapes today: `int`[y, 6]
for a plain word (the Frame of the TYPE, `G:345`) and `y`[`:`, TYPE, 6] for every other TYPE. With the bare `@Word`
of section 10 it is one question: is it one form in two shapes, and does any consumer need the difference.

## 14. Three codes fifth chose without a sentence, and the head of `(a + b)(1)` (22 December, on Opus's question)

| source | fifth's answer | by the sentences |
| --- | --- | --- |
| `f(x)(y)` | `REFUSED 18` | a reading: the Frame headed by the call `f(x)`, body `y`. `html/LMX_semantics.en.md` :2148 «Direct `choose(T)(args)` invokes the selected target where its selection context is already established»; :1823 «a callable pointer can be called». My «a call is no head» of section 13 was too wide and is narrowed there to the colon |
| `x :a(1)(2) 5` | `REFUSED 207` | a reading: `x` of `:`, that same Frame headed by `a(1)` with `2`, and `5`: a computed TYPE on the common road, as `y :f(2) 5` |
| `{a} .` | `REFUSED 6` | no branch for the mark: the line is a level marker with a leading mark, and it is read as `.` alone on that line is read, the mark staying in the current block. `G:527` «A line containing only level dots … marks its own level K … Otherwise it separates or closes a section», `G:669` «in dotted notation the dots still determine the level», `G:671` «If a blank line or the document end comes first, they remain in the current block». If a level marker with no parent is refused there, it is that refusal (code 8 of the stream's `refused_delimiter`) at the dot, not 6 |

The head of `(a + b)(1)` printed as `(+(a b))`: right. The group is retained as the head (`G:497`) and its inside
is built by the common parser like every region; my record's `(a + b)` was a guess of the dump's line. The record
takes the Reader's print.

By the corrected rule a group glued behind a dereference (`p@(1)`) is a call of what `p` points to, not 18 (**D**).
