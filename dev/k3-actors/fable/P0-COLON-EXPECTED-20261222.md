# The open samples of `tests/p0_colon.lm2`: what the graph must be, by the sentences (fable_pc, 22 December 2026)

Ordered by Opus. **Paper only: I ran nothing, so «where the Reader stands» is taken from Haiku's letters and from
accepted records, and is marked «not seen» where neither says.** **D** marks a derivation of mine.

`G` is `html/LMX_grammar.en.md`, `S` is `docs/spec/LMX_semantics.en.md`, `C` is `docs/spec/CORE.md`. The form of the
print is the one of `tests/reader-own-reference.txt` (`tests/graph_dump.lm2`); every shape below has an accepted
record of the same shape, named beside it.

## 1. The rules the samples rest on

**R1. A value known when the graph is built is a record; an operation left to run stays code.** «Across DATA and
CODE it folds every subexpression whose operands are known and whose built-in operations give a defined result. A
finished primitive occupies a `{type value}` record. Thus `x :int (2 + 2)` yields a leaf `x` holding `{int 4}`»
(`C:355`). «a computed initializer with a variable, a call or a custom operator remains code» (`S:1491`, the author,
12 December). «When a known built-in operation is computed during graph construction, a standalone ready result
receives its canonical name: `2 + 2` is named `4`» (`S:688`).

**R2. The two prints of a single declaration.** Finished: `frame head="TYPE"` with the name and the value
(`colon_11_int`); with no value the name alone, «Without an initial value the record has an `uninit:T` TypeRef and
zero value bytes» (`S:696`; the middle field of `declaration_closed_by_semicolon`). Not finished: the Structure
named by the declared name, holding the cell `:`, the TYPE as one value and the expression (`colon_14_type_T`,
`decl_type_path_with_value_is_cast_shaped`); it is named by the name and not by the TYPE because «A single
declaration introduces no intermediate field named after the type» (`G:846`).

**R3. Where a single declaration ends.** It has one value: «the optional value follows the type» (`G:836`); «declares
a named place requiring `int` with value `5`» (`S:859`). A value is one expression, and an expression ends at a
comma («It ends the current expression», `G:412`) or where the next value begins («Another value, `b`, follows it
directly. That starts the next expression», `G:422`). It also ends as every short form does (`G:514-515`): at a `;`,
and at the «Return to the level of a short form … After `n :int 0` a line `\p := m` at the same indentation begins
the next item. Deeper lines remain in the body.»
**D.** So what follows the value on the same line is the next field of the list the declaration stands in. The
other reading, that the tail takes every field to the end of the line as `head: a b c` does, would nest
`invalid :int 1` inside `ok` in `ok :int 0, invalid :int 1` too, since in a short form «A comma separates fields
within the current form» (`G:378`); the accepted record `colon_e12_comma` and the kernel's own `layout.lm2` lines
stand against it.

**R4. Colons in a square.** «A colon right after a name heads a Frame; a colon with no head on its left, after a
number, after another colon or at the start of the region, is an atom. A number, signed or not, is never a head»
(`G:1006`); «reads `::` as two slice separators» (`G:1022`); «`values[::2]` has two omissions before `2`» (`G:1020`).
The print of a slice keeps each colon as `atom ":"` (`colon_05_slice`, `colon_08_slice_open`).

## 2. The samples

**Changed on 22 December by the lead's ruling (READER-FORMS, section 7): in a declaration kept as written the colon
is a cell of its own and the TYPE is one value after it, a plain word as much as a composite; no atom begins with
the colon (grammar :150, the colon is a boundary sign).** The forms of e1, e3 and e4 below are set so, and the
accepted `colon_14_type_T` moves with them: `atom ":"`, then `atom "T"`. In e1 the TYPE `@KernelPages` is the head
as written, one name, `atom "@KernelPages"` (grammar :345, «in `ptr :@Model @myModel` it is `@Model`»; the lead's
ruling of 22 December on the oracle: after a colon a head, in a list a value).

### 04 `x: c ? a : b`

```text
structure fields=1
  frame head="x" body=structure fields=1
    frame head="?:" body=structure fields=3
      atom "c"
      atom "a"
      atom "b"
```

«In the graph it is one Structure with three operands: the condition and the two branches» (`G:779`). The same
shape as `question_is_one_operation`. Reader: not seen; that record passes with a group in the middle.

### 09 `x: [::-1]`

```text
structure fields=1
  frame head="x" body=structure fields=1
    Square structure fields=2
      atom "::"
      atom "-1"
```

**Corrected on 22 December by the lead, and I agree.** I had two colon atoms here. The sign is read whole: «Compound
signs `:=`, `**`, `<=`, `&&`, `.:`, `::` and `->` are recognized whole» (`G:743`), and the sentence I leaned on speaks
of one read sign: «The analysis pairs a colon with a pending `?` in the same region first and reads `::` as two slice
separators. `:=` and `.:` stay whole» (`G:1022`): it is the analysis of the slice that takes the one sign for two
separators, not the parser. R1 for the number: unary minus over a known integer is folded («a unary minus adjoins
its operand», `G:417`), and its name is the canonical `-1`.
Reader: not seen. The accepted records `colon_06_leading_colon` and `colon_07_leading_colon_name` refuse `[:3]` and
`[:n]` as «a declaration that no single name stands before», so a colon at the start of a square is not read by R4
yet: fifth's.

### 10 `x: values[-1:]`

```text
structure fields=1
  frame head="x" body=structure fields=1
    frame head="values[" body=structure fields=2
      atom "-1"
      atom ":"
```

The suffix belongs to the head `values[` (`G:993`); the colon after a number is an atom (R4: «A number, signed or
not, is never a head. So `values[-1:1:0]` … give the same atoms»); the number is folded (R1). Reader: not seen.

### e1 `pages :@KernelPages` / `pages := arena\pages`

```text
structure fields=2
  frame head="pages" body=structure fields=2
    atom ":"
    atom "@KernelPages"
  frame head=":=" body=structure fields=2
    atom "pages"
    frame head="\" body=structure fields=2
      atom "arena"
      atom "pages"
```

The second line stands at the level of the declaration and begins the next item (R3). The assignment is one
operation whose right operand is the path (`op_assign`, `op_path_two`; «The entire path is attached», `G:1085`).
**D, the first field.** `@KernelPages` is a pointer over a Structure, and «The descriptions of `@D` and `[]D` retain
it as their ultimate target» (`html/LMX_semantics.en.md:223`). This source declares no `KernelPages`, so no
description can be made while it is read and the declaration stays as written, as `x :T` does (`colon_14_type_T`).
In a source that holds `KernelPages` the clean graph has the record with the TypeRef of absence; that is the
builder's with the names bound, not this sample's. Reader: not seen.

### e2 `n :int 0` / `\p := m`

```text
structure fields=2
  frame head="int" body=structure fields=2
    atom "n"
    atom "0"
  frame head=":=" body=structure fields=2
    frame head="\" body=structure fields=1
      atom "p"
    atom "m"
```

The grammar's own example, word for word (`G:515`). «Leading `\` selects lexical scope, as in `\state`» (`G:1085`);
the prefix is printed as in `backslash_scope_prefix`. The point of the sample: the `\` that begins the second line
is no path step of the line above. Reader: not seen.

### e3 `x :int a + b`

```text
structure fields=1
  frame head="x" body=structure fields=3
    atom ":"
    atom "int"
    frame head="+" body=structure fields=2
      atom "a"
      atom "b"
```

The value is one expression, `a + b` (R3); it has variables, so it «remains code» and the declaration is not
finished (R1, R2). **Reader: agrees in the shape** (Haiku, 6476a2b89: «frame head="x" with the atoms ":int" and the operation»); the fused `:int` goes with the ruling above.
The form Haiku wrote by hand, `frame head="int"` with the name and the operation, is the one to drop: a record
holds a value, and an operation is none. Nothing here is fifth's.

### e4 `x :int f(a)`

```text
structure fields=1
  frame head="x" body=structure fields=3
    atom ":"
    atom "int"
    frame head="f" body=structure fields=1
      atom "a"
```

As e3: «a computed initializer with a variable, a call or a custom operator remains code». Reader: not seen; by e3
it should agree.

### e5 `x :int (2 * 3)`

```text
structure fields=1
  frame head="int" body=structure fields=2
    atom "x"
    atom "6"
```

`C:355`, word for word with other numbers: «`x :int (2 + 2)` yields a leaf `x` holding `{int 4}`»; and `S:696`:
«`i :int (2 * 3)` can print as `i :int 6`». The group leaves no trace: the record is the value. Reader: not seen.

### e6 `x :int` / `y :int 6`

```text
structure fields=2
  frame head="int" body=structure fields=1
    atom "x"
  frame head="int" body=structure fields=2
    atom "y"
    atom "6"
```

The second line returns to the level of the declaration and begins the next item (R3); `y` is not the value of `x`,
which a deeper line would be (`colon_e10_vertical`). `x` is a record with no value (R2). **Reader: differs** (Haiku,
d3efefc35: this record fails); how it reads the sample is not in the letter. Fifth's.

### e7 `x :int 5 y :int 6`

```text
structure fields=2
  frame head="int" body=structure fields=2
    atom "x"
    atom "5"
  frame head="int" body=structure fields=2
    atom "y"
    atom "6"
```

R3: the one value of `x` is `5`; `y` follows it directly and starts the next expression, which is the next field of
the root; `:int 6` then declares it. The same graph as `x :int 5, y :int 6` and `x :int 5; y :int 10`
(`colon_e12_comma`, `semi_two_declarations`). **Reader: differs** (Haiku: «it reads x with the atoms ":int" and "5"
and y nested in it»). Fifth's. This is the sentence Haiku asked for; it is a derivation, R3's **D**, and the lead
confirms it or reverses it.

### e8 `D: [` / `x :int 4` / `y :int 2` / `]`

```text
structure fields=1
  frame head="D" body=structure fields=1
    Square structure fields=2
      frame head="int" body=structure fields=2
        atom "x"
        atom "4"
      frame head="int" body=structure fields=2
        atom "y"
        atom "2"
```

«`D: ( … )` is `D(( … ))`: the bracket opens an anonymous Structure, as everywhere» (`G:495`), and «Round, square
and Mix regions use the same source-level rules» (`G:484`). Inside, the second line is at the level of the first
declaration and begins the next item (R3); «An ordinary nonblank line break inside a continuing bounded form adds no
group boundary» (`G:989`). Reader: not seen.

### e13 `static :int 1; expression :int 2`

```text
structure fields=2
  frame head="int" body=structure fields=2
    atom "static"
    atom "1"
  frame head="int" body=structure fields=2
    atom "expression"
    atom "2"
```

«`;` with an open short form | That short form at the current depth» (`G:514`); «what follows is read as after
`f(a)`, with no Structure around it» (`G:386`). The shape of `semi_two_declarations`. The former parser put the
second declaration into an anonymous Structure; that sentence says there is none. The two names are plain names
here: a word is a modifier where it heads a colon form. Reader: not seen; `semi_two_declarations` passes.

### e14 `const: text :@char`

```text
structure fields=1
  frame head="const" body=structure fields=1
    frame head="@char" body=structure fields=1
      atom "text"
```

`const:` is a colon form like any other («use the same structural rule regardless of the head spelling», `G:343`);
its body is the declaration. «A pointer is also a primitive» and, with no value, «the record has an `uninit:T`
TypeRef and zero value bytes» (`S:694-696`), so it is finished and printed with its name alone (R2).
**Not checked:** that the print writes the head of a pointer TYPE as `@char`; no accepted record shows a
declaration record of a pointer TYPE. Reader: not seen.

## 3. In one table

| Sample | Fields at the root | The Reader | Whose |
| --- | --- | --- | --- |
| 04 | one Frame `x` holding `?:` of three | not seen | |
| 09 | a Square of two: the sign `::` and `-1` | a leading colon in a square is refused today | fifth |
| 10 | `values[` of two: `-1` and a colon | not seen | |
| e1 | a declaration kept as written; `:=` over a path | not seen | |
| e2 | a record; `:=` whose left is `\p` | not seen | |
| e3 | the declaration kept as written with `+` | agrees | Haiku's hand record goes |
| e4 | the declaration kept as written with the call | not seen | |
| e5 | the record `{int 6}` | not seen | |
| e6 | two records | differs | fifth |
| e7 | two records | differs: nests `y` in `x` | fifth |
| e8 | a Square of two records | not seen | |
| e13 | two records, no Structure around the second | not seen | |
| e14 | `const` holding a record with no value | not seen | |

For the lead: R3's **D** decides e7 (and stands behind e12 already). The reading of `::` in a square was
corrected by the lead: one sign.

## 4. Three open causes of the random sources (helper's RANDOM-CLASSES.md), asked by the lead

Paper only, as above. `G` line numbers are those of `html/LMX_grammar.en.md`.

### Cause 5, «a deeper line is a group of its own» (8 pairs, family 9): the generator is wrong

The source of the family is written with a line ending chosen at random for each line: LF, a lone CR, or CR LF
(`parser_random.lm2:199-208`). The grammar: «A line ends with LF; CR is ignored» (`G:1157`). A lone CR ends no line.
**D.** Where the line `n:` ends with a lone CR, the source is `n:` and `    b` on ONE line, a short form with the
inline tail `b`, and `    c` is a deeper line after it. Then: «When vertical children follow an inline tail, entering
and leaving their level creates a separate Structure field. Those fields are not merged into the inline tail»
(`G:347`). That is the graph the Reader gives:

```text
frame head="n" body=structure fields=2
  atom "b"
  structure fields=1
    atom "c"
```

The Reader is right; the generator's comment «7.1: LF, CR and CRLF line endings are retained as written» is not
the sentence. To confirm without me: in each of the 8 pairs the byte after `n:` is 0x0D with no 0x0A after it. The
mend is the generator's: only LF and CR LF end a line; a lone CR may stay in the sources as a byte that is ignored,
with the expectation written for the lines it joins. Where all the endings are LF or CR LF, the body is the two
fields `b` and `c` (`G:453`: «K → K | Continue with a sibling»), and a pair that differs there would be fifth's.

**Confirmed by helper from the bytes of the run (22 December):** all eight pairs hold a lone CR. Five have it right
after `n:` (records 14, 84, 85, 96, 121); three have it elsewhere (47 after `a` and after `c`, 67 after `a`, 120
after `b` and `c`), where the same sentence joins other lines. In none is every ending LF or CR LF, so none is the
Reader's.

### Cause 4, an index suffix after a call (`e()[…]`): the generator is wrong; the head's name follows the pattern

«The same rule applies after `)` and `]`. In `f(a)[i]` the index selects an element of the call result» (`G:503`).
So the call and the square are one operation, not two fields; the Reader is right, and the shape is the accepted
`index_on_call`:

```text
frame head="var[]" body=structure fields=1+n     the indexed expression, then the n fields of the square
```

The name `var[]`: no sentence gives it. **D.** It follows the pattern of `G:743`: «A sign that has a prefix and a
postfix form with one operand takes the name of its form as the head: `++var`, `var++`, `--var` and `var--` … and
`var@` for the postfix dereference». An index after an expression that is no plain name is a postfix form of that
kind; after a plain name the head is the name with its bracket, `arr[` (`G:501`). A name that follows from a rule
is ours; the documents should still say it. Proposed for `docs/spec/LMX_grammar`, both editions, after the sentence
on `var@`: «An index suffix after an expression that is not a plain name has the head `var[]`: the indexed
expression is its first field, the fields of the square follow.»

### Cause 7, `matrix :[]`: the Reader is right in content

Helper's doubt was that the space before the colon makes it an atom. The single form is exactly this spelling: «In
a single declaration `:TYPE` adjoins the type and is separated from the name and value» (`G:1134`), and the grammar
names the very case: «just as `value :[]` has a symbolic head» (`G:497`). So it declares `matrix` with the head `[]`.
**D, the print.** No sentence makes `[]` alone a complete TYPE (it names no element), so the declaration is not a
record and stays as written, its head printed as its parts, the way the accepted `grouped_type_heads` prints
`array :[](R)Model`:

```text
frame head="matrix" body=structure fields=2
  atom ":"
  Square structure fields=0
```

The generator's `frame head="[]"` with the name alone is the print of a finished record, which this is not.

### Cause 6, `value :int, other :int` (to confirm): confirmed, the Reader is right

Two declarations, each `frame head="int"` with its name alone: the comma ends the first (`G:412`; the EBNF,
`single_declaration ::= name … ":" type_head [ … expression ]`, `G:1467-1468`). A TYPE shared by several names is
the group form: «In `int: a b c := 1` all three names have type `int`» (`G:848`).
