# The depth of an operation `.(n)` and the call of an operation by its canonical name (fable_pc, 27 December 2026)

D, mine, where marked; the rest is the books'. Asked by `opus` after mac-haiku's runs of the models
(`dev/k3-work/mac-haiku/models-to-lmx`, 77a910aeb). Not urgent for 228.

**What I read.** Books: `html/LMX_grammar.en.md` :206, :433, :743, 5.6 (:1025-1034); `html/LMX_semantics.en.md` 6.2
(:618-640), 6.2.3 (:698-708), 6.2.4 (:710-725), 14.2 (:2467-2482); `html/LMX_semantics_guide.en.md` :445-456. Contracts:
`docs/spec/OPERATOR_DEPTH.en.md` whole, `docs/spec/OPERATION_FORMS.md` 1, 2.1, 2.4, 3, 5, 7, 8, 14,
`docs/spec/examples/operator_depth/README.md` and `cases.json`, `docs/DECISIONS.md` «depth-modifier-passes-depth». My own
pages: `READER-FORMS-20261222.md` V1 and section 11, `OPERATOR-BY-TYPE-20261223.md`, `NUMBERS-LIBRARY-20261223.md`.
Kernel, the shared checkout, **released 226** (d52cb02c7): `reader.lm2:2686-2714`, `operations.lm2:56-63, :878-936`,
`fold.lm2:83-90`, `graph.lm2:144-145`, `walk.lm2:10644-10653, :26598-26616, :28340-28358, :32862-32890`,
`tests/parser_set.lm2:296-304`. **What I ran:** nothing. mac-haiku's answers are of 226 on the Mac.

## Part 1. `.(expression)` before an operation or a call

### 1.1 What the reader and the grouper give today: the book's Structure

`x: a .(2)+ b` is read as the Frame `.` with two fields, the group of the depth and the Frame of the operation with its
operands; `.(d)f(a)` the same with the call Frame (`tests/parser_set.lm2:298-304`, accepted on 226). That is grammar 5.6
word for word: «`.(exp)op` is one Structure headed `.` with two fields: the depth expression and the operation». The
grouper holds the group until the operation behind it and climbs that operation by its own priority, the `.` going with it
(`operations.lm2:880, :930`); the fold leaves the operation as written and folds its operands (`fold.lm2:83`). A cell headed
`.` has the kind `depth` (`graph.lm2:144`).

**The grouper owes nothing more.** What is missing stands in the two consumers: the walk says «A depth operand in this
position is not written yet» (`:28356`) and «A statement with a depth is not written yet» (`:10652`); the interpreter says a
value that is no number.

### 1.2 The one rule: the modifier is the last named actual `depth`

The books say it three times: «Depth is evaluated in the current frame and supplied as the ordinary named argument
`depth := value`» (grammar 5.6); «In `1 + .(2) myFunc(a b)` it goes to `myFunc`. This is equivalent to
`1 + myFunc(a b, depth := 2)` … A method without a `depth` input rejects this call» (semantics 6.2.4); «For `a .(n)op b`
the order is `someLmx`, `a`, `b`, `depth := n`» (OPERATOR_DEPTH 2).

So there is one thing to write, at one place in each road: **a Structure `.` of [group, F] is F with one more named actual,
`depth := (group)`, the last.** Nothing else knows the dot. Who takes that actual depends on what F is, and that is asked
where it is already asked:

| F | Who takes `depth` | Where it is decided |
| --- | --- | --- |
| a call | the input `depth` of the method, by the binding of a named actual that both roads have (`walk.lm2:26616`); a method with no such input refuses it by the words of a named actual that names no input | the binder of actuals |
| an operation whose row is a METHOD that takes its own depth (a registered operator of `sys.operators`, a custom method: «A custom handler may interpret depth differently») | the input `depth` of that method, the same binding | the one question of an operation (`Operations … typed`, OPERATOR-BY-TYPE) |
| an operation of the kernel's own signs with the standard elementwise profile (`+ - * / …`, whatever the TYPE of a cell, machine or library) | the common **Map**: one method of the kernel that takes the row, the operands and the depth, selects the cells and calls the BASE of the row on each, «without re-entering the same automatic Map wrapper» | the one question |
| a whole-Array operation `[op]`, a reducer, a consumer of DATA or TYPE | its own contract («absence retains that receiver's default») | the one question |
| anything else (a word that is no call, a path that names no method) | nobody: refused by words | the unwrapping itself |

**No operator gets a road of its own**, because the depth never reaches a sign: it reaches the binder (a method's input) or
the Map (one method for every sign with the profile). A library row such as `decimal` `+` needs no `depth` input: its
method is the BASE, and the Map stands before it.

The depth of the receiver form is the same actual already written: «`` `+`(a, b, depth := 0) ``» (OPERATION_FORMS 14). So
the consumer takes the depth of an occurrence from the `.` or from the named actual of the call by name (Part 2), in one
method, and both writings join there.

### 1.3 What can be answered before the Array operations stand

The Map with no Array among the operands has no axes to walk: «Original scalars have no missing Array axes to diagnose»,
«Original scalars contribute no axes» (OPERATOR_DEPTH 2, 4), «An empty frame tuple means one call». So the BASE is called
once. **D:** that holds for any admitted depth, a positive one too; `1 .(2)+ 2` is 3. The contract's own negative cases
refuse a scalar pair only for a depth that is no admitted integer, and none for a positive one.

What is said NOW, in the contract's own words and not as «not written yet» (mac-haiku's class (c)):

| Source | Outcome (`cases.json`) | Who says it |
| --- | --- | --- |
| `1 .()+ 2` | the missing expression is not a default depth | the translator and the interpreter, before anything runs |
| `1 .((1 2))+ 3` | a group of two values is not one `int`; the first is not chosen | the same |
| `1 .(1.5)+ 2` | a depth that is no `int`; no conversion | the same |
| `1 .(-1)+ 2` | a known negative depth, refused by the standard profile of `+`; a custom method keeps its own contract | the same, only for a row with the standard profile |
| `first .(nextDepth())+ second`, negative at run | the interpreter's diagnostic, the depth obtained once, before the base | the interpreter. **D:** native L2 adds no check of its own here (semantics 14.1.1: native L2 has no automatic checks); with no Array it has nothing to walk |
| `` `.+`(1 2) ``, `` `.(2)+`(rows 10) `` | the ordinary refusal of a name that is not declared | the lookup (Part 2): no depth is read out of a name |

**Once, on demand, not in an unused branch.** The depth is an actual like the others, so it is obtained where the operation
is obtained: `0 && (5 .(get())+ 6)`, `1 || (…)`, `1 ? 42 : (…)` call `get` no times (example 005: 0, 1, 42, calls 0).
**D:** it is obtained after the operands, being the last actual («the order is `someLmx`, `a`, `b`, `depth := n`»); both
roads keep that order, so a program with effects in both answers alike.

«The modifier creates no frame variable. A visible name `depth` alone does not affect traversal»: a method reads its depth
only as its own input. mac-haiku's f1_02 answers 3 on both roads today; it stays a row.

### 1.4 What stays refused by words until the Array operations stand

- A depth where an operand is an Array: the frames and the cells, `d <= K`, the assembly of the result, `$x` held whole.
- `.(d)[op]` and `[op]` itself; `.(d):=` and the updates over Arrays (OPERATOR_DEPTH 5).
- A depth before a registered operator, until `sys.operators` has the program's rows (OPERATOR-BY-TYPE, slice 4).

The words name what is absent («the depth of an operation over an Array is not written yet»), never a private word of the
dot: the unwrapping itself is written in slice 1 and refuses nothing.

### 1.5 Slices, each with its judge

1. **`.(d)` before a call**, operand and statement positions, both roads: the call with the last named actual. Judge:
   semantics 6.2.4, `1 + .(2) myFunc(a b)` equals `1 + myFunc(a b, depth := 2)`; a method with no input `depth` refused by
   the words of a named actual; the depth obtained once (a counting method as the depth: one call); the three lines of
   example 005 with a call in place of `+`: no call; a caller's variable `depth` does not reach the method; the method's
   own default with no modifier. Small; it may go into 228.
2. **The admission of a depth, one method**: exactly one expression, of TYPE `int`; a known negative refused for a row with
   the standard profile. Judge: the four negative cases of `cases.json` on both roads, each by its own words (mac-haiku
   f1_01, f1_08a to f1_08d, f2_10).
3. **`.(d)` before a sign of the kernel, no Array among the operands**: the base once. Judge: mac-haiku's f1_03 to f1_07,
   f1_10 to f1_12, f2_09, f2_11, f2_17; example 005 gives `(0 1 42 0)`; `10 + (.(0)-3)` is 7.
4. **`.(d)` before a registered operator**: after the program's rows of `sys.operators`. Judge: example 003,
   `(10 10 10 1)`.
5. **The Map over Arrays**, with the Array expressions: examples 001 and 004, the table of OPERATOR_DEPTH 4.

## Part 2. `` `var++`(items[next()]) ``: the four names as methods one may call

### 2.1 It is the same row, and the books say so

Semantics 14.2 gives the «Canonical method» of each form; the guide: «Exact identifiers name the same operations as their
operator spellings»; OPERATION_FORMS 7.3: «Вызов `` `var++`(x) `` и соответствующее операндное применение используют один
resolver и заранее выбранное определение»; 7.2: «Эти записи — альтернативы одного применения. В каждом случае `next()`
достигается один раз, определяется одно место, выполняются одно чтение прежнего значения и одна успешная запись нового».

### 2.2 Where the two writings join: the row of an occurrence, one method

The two are different Structures and different keys. `x++` is the Frame headed `var++` (five bytes), made by the grouper
(`operations.lm2:63`). `` `var++`(x) `` is a call Frame whose head keeps its quotes: «Обе внешние обратные кавычки … входят в
ключ», «`+` / `` `+` ``: имя голой операции и отдельное точное имя» (OPERATION_FORMS 2.1). And «Точный идентификатор проходит
обычный lookup» (7.1), «Таблица … не перехватывает пользовательские имена перед обычным lookup» (8.2).

So the join is not in the reader and not in the grouper. It is one method that both roads and the fold ask about a Frame:
**which row of the table of signs does this occurrence stand for, if any.**

1. The head is the name of a variant as the grouper wrote it (`+`, `var++`, …): that row.
2. The head is an exact identifier. It goes through the ORDINARY lookup first: a declaration of the program with that key is
   the answer, and the Frame is an ordinary call of it, with values (f2_07: `` `++counter` `` updates nothing, 57 today).
   Only where the program declares none does the lookup reach its outermost level, **the actor's table of operations**,
   which answers to the exact key of each row: the row's canonical name between two backticks. **D:** the table is that
   level; no cell is added to the root of a program for it, so a compact product carries nothing new. Comparing the bytes
   inside the quotes with a row's key is a comparison of keys, not a second parse: `` `.+` `` and `` `.(2)+` `` match no row
   and get the ordinary refusal.
3. Neither: no row; the Frame is what it was.

From the row on there is one road: the one question (`typed`), the roles of the row, the Map. The walk has this reading
already in one private place, for `` @(`+`\throws) `` (`walk.lm2:32885-32889`: the quotes taken off, `Operations … row`
asked). That place becomes a caller of the method.

### 2.3 `x` is a PLACE by the row's contract: no new kind of input

«At runtime the method determines each argument's role. It obtains a VALUE once on demand, selects a destination for PLACE»
(semantics 6.2.3); «Для `` `:=`(target, value) `` первый аргумент имеет роль PLACE, а не чтение старого значения»
(OPERATION_FORMS 3); «Аргументом служит целый уже сгруппированный атом, способный обозначать PLACE» (7.2).

A role is a fact of the ROW, not a TYPE of an input and not a mark the caller writes. `x++` writes no `@` and neither does
`` `var++`(x) ``: the single field of the list is handed to the same code that resolves the place of `x++` today, because
after 2.2 it is the same occurrence. The same holds for `` `:=`(target, value) `` and the compound assignments. The rule
«the address of an Array is written, `@b`» is about a pointer input of an ordinary method and is not touched.

A method of a PROGRAM that wants a place of its caller has what the book gives it today: a pointer input with `@x` written
by the caller, or an input `@:` that receives the written expression. A third way is not designed here and nothing asks for
it: the four names are rows of the kernel.

### 2.4 Slice and judge

**The row of an occurrence**, with the three callers (fold, walk, interpreter). Judge: f2_06, `` `++var`(x) `` is 8 as
`++x`; the guide's pair, `` `var++`(items[next()]) `` with `next` counted: one call, one read, one store, as
`items[next()]++`; `` `+`(a, b) `` as `a + b`; `` `:=`(target, value) `` stores; a program that declares its own
`` `var++` `` gets its own method called, with a value; f2_07 stays 57; `` `.+`(1 2) `` and `` `.(2)+`(rows 10) `` refused
as names not declared. With slice 3 of Part 1: `` `+`(a, b, depth := 0) `` equals `a .(0)+ b`.

## Not asked of the author

Every rule here stands in his books and contracts. Three things are mine and change no rule: a positive depth over scalars
calls the base once; the depth is obtained after the operands; the actor's table of operations is the outermost level of
the lookup of an exact identifier, with no cells added to a root.

## finder's count, the same day (`dev/k3-work/finder/DEPTH-AND-CANONICAL-20261227.md`, 7ea1f37af)

Live uses in our own LMX: the depth modifier three times, all in `lmx-dev/kernel-3/programs/`; a quoted name called twenty
times, all in tests and none of them one of the update names (`` `->` ``, `` `take` ``, a name of two quoted steps). Nothing
in the kernel, the libraries or the applications. So no slice here has to keep an existing program running.

The three programs are rows of the acceptance table already, all refused today:

- `scalar_broadcast`, `x :int (a .(0)* b)` with two `int`: **6**. It is the ready row of slice 3.
- `broadcast_times`, `a .(0)* b` on two `[2][2]int`: elementwise, `p[3]` is **32**; slice 5.
- `broadcast_matrix`, `a .(0)[*] b`: its comment promises «the matrix product: 50». The contract says otherwise:
  «`A [*] B` receives whole matrices; `A .(0)[*] B` selects scalar cells and needs an actual base-product contract
  admitting them, otherwise it diagnoses the application» (OPERATOR_DEPTH 2). 50 is the answer of `a [*] b` with no
  modifier. When the row leaves its refusal, its expected outcome is the contract's, a diagnostic of the application
  (or 32, if the base product comes to admit two scalars), never 50; the comment is to be mended with it.
