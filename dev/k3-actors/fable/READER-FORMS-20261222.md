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
| R5 | `y: f()g` | a word stands glued after a closing bracket | the one place a word follows a group is the occurrence selector of a step (`G:1095`); no sentence gives `f()g` a meaning. **D** | 1 |
| R6 | `b: "abc` and the line ends | a quoted text does not close on its line | «An unescaped physical newline before the closing quote is an error» (`G:233`) | 3 |
| R7 | `x: x@y`, `a\@b` | an @ touches a word on both sides | «Attached prefix `@x` takes an address; attached postfix `x@` dereferences» (`G:152`); to address a path, `@(S\field)` (`G:745`). **D** | 2 |
| R8 | ``x: a.`op` `` | an exact name stands glued after a dot | «There are no historical dotted aliases» (`D:65`); the name rules give a dot inside a word, not before a quoted one. **D** | 1 |
| R9 | an exact name that never closes | an exact name is not closed | «The closing backtick is required» (`G:186`) | — |

`x: a ?b :c` is refused today as «not written yet» by the accepted record `colon_04b_spacing5`; that record moves to
R4's words.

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
