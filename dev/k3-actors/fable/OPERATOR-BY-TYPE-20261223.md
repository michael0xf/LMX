# How the implementation of an operator is chosen by the TYPE of its expression (fable_pc, 23 December 2026)

Asked by Opus after the author's answer on `**`. One mechanism for `+`, `*`, `**`, `<`, unary `-` and a program's own
operator. By the author's text; what is mine is marked D.

## The author's text

1. 23 Dec (LMX_blog/2026-12-23-operator-implementation-by-type.md): «здесь подход тот же самый что мы применяли при
   вычислении выражений … В языке есть типы которых нет в Си -- real, decimal и тп. И мы используем библиотечные методы
   для операций с ними. Оператор принимает тип выражения и не привязан возвращаемым типом к чему-то одному, в языке есть
   все механизмы типизации примитивов и выбор а реализации (если не хватает скажи об этом)».
2. html/LMX_semantics.en.md:826 «Numeric types and operations are selected through ordinary constructors, descriptions,
   and callable values … `bigint`, `real`, and `decimal` … A backend library is an implementation choice».
3. :209 «Fields describing width, range, or spelling do not create arithmetic operations by themselves: those
   operations are callable expressions.»
4. :607 «The common type is determined from available operands by the ordinary rules, including contextual literal
   conversion. Its descriptor is automatically substituted into the corresponding generic-method input» (`T :lmx`,
   `T: left right`, `return: T`).
5. :588-590 a user operation is a record of `sys.operators`: `operation :@`, the ordinary method's address, and
   `template :lmx` with `left`, `right`. «native L2 does not look them up by string names.»
6. :2123-2140, «`case` branches and implementation selection»: `math: case: double: (x :double, return: double, sqrt:
   return: c.sqrt(x)) float: (…c.sqrtf(x))`; `T :lmx type(x)`; `math\(choose(T))\sqrt(x)`. «`choose` considers only
   `case` branches in order and selects the first match: `satisfies` for Structures, or the base type for primitives.»
7. :181 «The builder computes an expression with the same grouper and the same operation rules as the interpreter. Its
   result is the one that the same expression gives after translation, compiled as C99 … a table of bare-number
   spellings … gives each spelling written without a suffix an automatically assigned type that holds it exactly, among
   the machine integers and floating-point types, `bigint`, `decimal` and `real` … an automatically assigned type is
   automatically converted to the type actually required.»
8. :547 «The selected operation's numeric contract determines negative or fractional powers, exceptional values and
   conversion.» :629 «The selected method determines whether to obtain a value, select a place …».
9. :227 «An argument is converted to the input type before the body executes; the result is converted separately to
   the receiving place's type.»

His «the same approach as in computing expressions» is sentence 7 with his words of 14 and 17 December: no one type
for all numbers, the most exact type that holds the value, the result as the compiled C expression gives it.

## The mechanism (D, mine: it only joins 4, 5 and 6)

An occurrence of an operation is a sign, a form (prefix, suffix, two-sided) and its operands. Three steps, the same
for every sign:

1. **The TYPE of the expression**, T: the common type of the operands by the ordinary rules (4). A bare number
   carries its automatically assigned exact TYPE (7) and is converted to what the other side requires.
2. **The implementation**: the `case` branch for T of the Structure that the sign's record of `sys.operators` names
   (5, 6). This is `choose(T)`, done at translation: the translator has the address before execution (5).
3. **The call** (9): the operands are converted to the branch's inputs, the body runs, the result has the TYPE the
   branch's `return:` says and is converted separately to the place that receives it.

So (1) an implementation for a TYPE stands as a `case` branch, found by the key (sign, form, T). (2) The TYPE of the
result is said by the chosen branch and not by the sign: `<` on `int` returns a logical value, `+` on `decimal` returns
`decimal`, and one sign may return different TYPEs in different branches («не привязан возвращаемым типом к чему-то
одному»).

**The rows the kernel brings.** For a machine TYPE and a sign that C has, the branch IS the C operation: the
translator prints the operator, and its result TYPE is C99's. That is the base case, not a method. For a TYPE that C
does not have (`decimal`, `real`, `bigint`), or a sign that C does not have (`**`), the branch is an ordinary method of
the kernel's library, written in LMX or calling a `c.` function («мы используем библиотечные методы»).

## What the fold, the interpreter and the native translator each ask (3)

All three ask ONE method of the kernel the same question: «sign, form, the TYPEs of the operands» → «T, the branch,
the result TYPE». Then:
- the native translator prints the C operator for a machine row, a call for a library row;
- the interpreter computes a machine row by C99's rule for that TYPE (sentence 7) and calls a library row;
- the fold does what the interpreter does, at the building of the graph, where every operand is known, the row is the
  kernel's and its result is defined (:179). A user's row is never run there (:191).
One answer in all three, because none of them decides the TYPE or the rule by itself. The exact arithmetic of bare
fractions is then not a mode of the fold: `0.1 + 0.2` is the `decimal` branch of `+`, chosen because the table of
spellings gave both sides `decimal`.

## `**` as a consequence (4)

C has no operator for it, so every row is a library method:
- integer T: the product of n factors with the low bits kept, as `*` keeps them; for n < 0 it is `1 / (x ** -n)` by the
  integer row of `/`. From this body alone: `0 ** 0` is 1 (no factors), `2 ** -2` is 0, `0 ** -1` is a division by
  zero and is handled as `/` handles it (refused where the fold knows it, :179).
- `double`: `c.pow`. `2.0 ** -2` is 0.25, `0.0 ** 0` is 1.
- mixed sides: T by step 1, as for `+`.
Nothing is ruled for `**` itself. Whether the integer branch should rather return another TYPE for a negative power is
a choice of the kernel's library; I take the one that keeps an integer expression an integer, as `/` does.

## What the kernel has today and what it lacks (5)

Has: the table of signs (`operations.lm2`: sign, form, priority) for grouping; `static.lm2`, C99's operations on
integers and the exact arithmetic of open numbers; `fold.lm2`, which replaces an operation of known integers;
`numbers.lm2`, the table of bare spellings with `decimal` as a value form; `conversion_table.lm2`, pairs admitted or
forbidden, with no converter bodies; the walk printing C operators.
Lacks: the one question above (the fold, the walk and the interpreter each know the rule by themselves); `**` («not
written yet»); `sys.operators` (no match in the kernel); `case` with `choose` and the automatic `T :lmx` input (to be
checked against the examples' table); `decimal`, `real`, `bigint` as TYPEs with rows (`real` is `double` in
`types.lm2`; `decimal` exists only inside a bare number's record).

## What I could not find in the language (for the author, three lines)

1. How a program adds its own implementation of a sign the KERNEL already has, for its own TYPE (`+` on its `Vector`):
   where that `case` branch is written and how it joins the kernel's rows. 6.2 speaks of a program's own operators only.
2. The common type of two operands when one is a type C does not have (`decimal` with `double`, `bigint` with
   `ulonglong`, `real` with `decimal`): C's rule covers machine types, and the conversion table says which conversions
   are permitted, not in which of the two TYPEs the operation is done.
3. The written form of a registration in `sys.operators`: the book shows the body under `operators:` and the uses, and
   says the uses are «not a new spelling for the registration API», which itself is not shown.

## Slices (for coder, after the group forms)

1. The one question as a method; the fold, the interpreter and the walk ask it. No behaviour changes: C byte for byte.
2. `**`: the integer and the `double` rows through it. Cases: `2 ** 3 ** 2` 512, `-2 ** 2` −4, `2 ** -2` 0, `0 ** 0` 1,
   `2.0 ** -2` 0.25, the same folded, interpreted and native.
3. `case`, `choose(T)` and the automatic `T :lmx`: the book's `math\(choose(T))\sqrt(x)` (:2123).
4. `sys.operators`: the book's `acceleration` (:593).
5. `decimal` as a TYPE with its rows; the fold of bare fractions goes through them and `static.lm2` loses its own
   fraction arithmetic. `bigint` and `real` after.

## The author's answer on the common type (23 Dec, in my chat)

Verbatim: «мое мнение opus предлагает костыль. Общий тип это lmx -- дескриптор любого общего типа. Так же мы можем
выбирать общий при вычислении рукописных выражений, к примеру если нецелое то наиболее вместительный нецелый,но в
конкретных выражениях нам достаточно опираться на имеющиеся типы и на таблицу конвертации. Таблицы подобных таблице
конвретации вы можете создавать сколько надо -- я же не могу писать весь код за вас»; then «то есть я не вижу тут вообще
нужды в типе "any"».
So my «could not find 2» was no gap: withdrawn. The common type of a pair is an `lmx` descriptor READ FROM A TABLE OF
PAIRS, ordinary LMX data beside the conversion table: C99's usual conversions are the rows the kernel brings for
machine TYPEs; rows for `decimal`, `real`, `bigint` are ours to author; a pair with no row is refused until a row is
written. No rule of the language decides it and none ends in «the programmer writes the conversion». No type «any»
stands anywhere in this design (html :422 «no `any` type is introduced»). «Could not find 3» was answered by :590
(Opus); «1» stands as Opus put it, not yet answered by him.

## Checked against the author's own words (mac-sonnet, `dev/k3-work/mac-sonnet/OPERATOR-BY-TYPE-quotes-20261223.md`)

`html/` is not verbatim speech of his; these are, and they were missing above:
- LMX_blog/2026-12-13-choose-ordered-types.md:6-8, selection by TWO types, his written form:
  `struct\choose(type(a))\choose(type(b))\field`, `struct\choose(type(a) type(b))\field`,
  `struct\choose(type(a b))\field # type(a b) возвращает (t1 t2)`.
  So the key of an implementation may be the ORDERED TYPEs of the operands themselves, not only one common T: a
  branch may stand for a pair. The table of pairs gives T where no branch stands for the pair.
- LMX_blog/2026-12-08-square-operation-first.md:30 «все операторы мы будем делать расширяемыми»: a program's own
  implementation of a sign the kernel has is intended; it answers my «could not find 1».
- LMX_blog/2026-12-12-type-counts-template-structure.md:105 «все встроенные математические операторы имеют привелегию
  которую не имеют кастомные операторы. Построитель графа знает встроенные в ядро операторы (причем все, без исключений
  …)»: the ground for «a machine row is the C operation, the base case, not a method».
- LMX_blog/2026-12-17-author-numbers-table-overflow.md:38 «тут нет диллемы выбора типа так как тип определяется
  выражением».
Marked mine by the check and standing as D: that the BRANCH says the result TYPE; `choose(T)` done at translation;
one method with that signature; bare fractions as the `decimal` branch of `+`; a SIGN C lacks as a library method.
The record of `sys.operators` holds the address of a METHOD (html :590), not of a Structure of branches: how a sign's
branches are reached from its record is to be said on mac-opus's page 3, from his form above.

## `target\throws` of an operator (23 Dec, late; on fifth's question; D; nothing run)

The books write `throws: copy(@`[*]`\throws)`, `copy(@`[**]`\throws)`, `copy(@`:=`\throws)` (:782, :806, :1865). The
rule, :1690: «Every selected operation exposes its finite list of recoverable failures at `target\throws`,
including operators and system methods … uses the actual resize operation's failure list without calling it. If
the program explicitly chooses among several operations, its failure description uses the selected target or the
union of all reachable targets' lists … Translation diagnostics remain outside the recoverable-failure list.»
The book names no failure of these operators (searched). So:
- the list is the ACTUAL one: what the operator's implementations declare. For an operator whose implementation is
  the machine's own operation it is empty, and `copy` of it adds nothing (fifth's reading, right);
- where an operator has implementations by TYPE (the `case` branches of its Structure), the list is the union of
  their methods' own `throws`: nothing is kept in a second place;
- the implicit `interpreter` failure (a length that does not fit, an index out of range; :1981, :2031) is not in
  the list: «implicit failures whose lists need not be written» (:1707); a refusal at translation is not in it;
- no branch for «an empty list»: the read finds what stands there.

## The description of a primitive as a value at run time (24 Dec; asked by Opus for the books' e104, e107; D; nothing run)

Wanted: `sys.descriptor(int)`, `type(x)` of a plain `double`, `choose(T)` with `T :lmx type(x)`. Today only the
description of an Array is read, from its record.
**The book.** :2054 «`type(x)` returns the `lmx` value from the `type` field of the `{type value}` record …
Constant primitive, pointer and Array types use shared descriptions». :221 «The translator and interpreter … use
the process-wide type tables. They prepare canonical descriptions for primitives, pointers and Arrays. Before a
graph enters compilation, the descriptions referenced by its finished records must be available». :1854 «Ready
static primitive, pointer and Array descriptions are shared across the process». :143 «Restoration in another
context finds or creates shared canonical type descriptions and relocates the references to them». 12.2:
«`savedType`, `typeInfo`, and `currentTypeInfo` refer to the same immutable type description».
1. **One for the process, immutable; not one for an arena.** In the kernel that is the canonical arena, from which
   every arena of the process is opened. So the address of the description of `double` is the same in a Thread of
   another arena, and `T = type(y)` compares two addresses, as the book compares.
2. **Where the cell lies: in the graph, and it is there already.** Every `{type value}` record holds in its `type`
   word the address of the canonical description; that word is set when the graph is built at the start, for every
   record (:143). So:
   - `type(x)` of a place that has its record at run time is one load of that word;
   - where the TYPE is known at translation and the place has no record at run time (a plain `double` of C), and
     for `sys.descriptor(int)`, the expression is fully determined, and by :177 the builder stores its finished
     record, `{lmx address of the description}`: a literal of the method's own graph. The compiled method reads
     that record. It is bound at the start by the act that sets every other TYPE word.
   Opus's leaning, then, with the place named: no table beside the graph, no search by a name at a read.
3. **`choose(T)`**: the key of a `case` branch headed by a primitive is that same description («the base type for
   primitives»; :223 «Branch selection checks exact key identity»), a literal of the graph likewise; where T is
   known at translation the branch is chosen there.
4. **Not in this:** a computed TYPE (`[n]int` with `n` at run) has its description in the frame (:2054); a user
   Structure «is its own type in its graph. It has no entry in the process-wide type table» (:223), so across
   Threads two copies are two TYPEs by identity and one by `satisfies`.
5. **`sys.descriptor(S)` of an instance** is another thing under the same word: 13.4 «a Structure holding addresses
   of S's three actual header fields, in the order `parent`, `length`, `storage`», live addresses through which
   `(d\length)@ := n` writes past `sys.resize`. A slice of its own with its own cases; now only if e104 or e107
   call it on an instance.

**The fact, and what it turns (examples, 24 Dec; read from code and refusals):** today `type(x)` and
`sys.descriptor(int)` are Frames as written; no builder, reader or fold names them; the walk reads `int` as a name
(e104 answers 15, «name int»). So point 2 is a slice. And e104 does call `sys.descriptor(obj)` on an Array.
**One correction of point 2 (D).** «The finished record of the expression» holds only where the operand is a TYPE
that is written: `sys.descriptor(int)` is fully determined, and the builder makes `{lmx address}` (:177). `type(x)`
of a variable is NOT folded: :191 «A variable, user call or user operator leaves the part of the expression that
depends on it in the graph». Its cell is the TYPE word of x's own DECLARATION record, which the builder has made
and the start has bound; the translator knows which record that is. It adds no record: «компилятор граф не
строит».
**What e104 needs, line by line:**
| The line | What it is | Whose |
| --- | --- | --- |
| `savedType :lmx type(obj)` | the TYPE word of an Array's record | done (examples, 9b150e679) |
| `sys.descriptor(type(obj))` | the description itself, of a value known as a description | the walk |
| `sys.descriptor(savedType)` | `savedType` is an `lmx`: told AT RUN whether it points at a shared description (the canonical arena owns it: then itself) or at an instance (then the three addresses); 12.2 «Resemblance in names or fields does not turn a user Structure into a system … descriptor» | the operator, at run |
| `sys.descriptor(int)` | a TYPE written as an operand: the builder's finished record | the fold |
| `sys.descriptor(obj)` | 13.4: a Structure of three live addresses, `parent`, `length`, `storage` | a slice of its own |

## `type(x)` of a local that has no finished record (24 Dec; on examples' question; D; nothing run)

examples: for `x :double 4.0` the word is the type word of the `{type value}` record, read by owner and index. For
`x :double` with no value and `x :double f()` there is no finished record: what is read then?
**The same word in all three:** the declaration stands in the graph in every shape and carries its declared TYPE.
:339 «A primitive is stored directly as its type and value; an uninitialized primitive has a type but no value
bytes»; the grammar :1720 `NamedRecord(DeclaredType, ValueOrRetainedComputation)`; :2054 «For a frame variable this
is its declared type even after structural admission». So the cell is the DeclaredType of x's declaration, and
`type(x)` is one load of it.
**What I do not know, asked of examples:** what the graph of today holds in that cell for the two shapes with no
finished record: the address of the canonical description, bound when the graph is built, or the written name.
**If it is the written name, the lack is the builder's and not the method's (D):** a declaration with a constant
TYPE and no value is, by :339, a record with its type word and no value bytes; the type word is bound by the act
that binds every other one (:143, :221). Until that slice the two shapes are refused by name. Not taken: the look
of the description by its spelling from the compiled method (`Literal arena_spelled system`): a search by a name
at every read, and a second way to a word the graph is to hold.
**The fact (examples; read from the builder's and the printer's code, the graph not dumped):** `x :double 4.0` is a
`{type value}` record whose type is the description; `x :double` with no value is a record too, of the absent-value
family, whose target is the description; only `x :double f()` stays a Structure {`:`, TYPE, frame} whose TYPE cell
is the written NAME, bound to no description. And a written TYPE as a value, `T :lmx int`, is not taken today (15,
«name int», from a run).
**So:** shapes 1 and 2 are one load now. **One slice for the builder, two places of one rule (D):** a written
constant TYPE is bound to its canonical description when the graph is built, (i) as the declared TYPE of a
declaration whose value is a retained computation, and (ii) in a value position (`T :lmx int`,
`sys.descriptor(int)`), where the builder stores the finished `{lmx address}` (:177). Until then shape 3 and (ii) are
refused by name. A case for shapes 1 and 2, since the fact is read and not run: `a :double 4.0`, `b :double`,
`c :int`; `type(a) = type(b)` holds, `type(a) = type(c)` does not.
