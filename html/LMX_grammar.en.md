# Lingvamyxa (LMX) grammar

<a id="scope"></a>
Lingvamyxa (LMX) uses one notation for data, programs, type descriptions and marked-up text. Its basic unit is a **Structure**: an ordered collection of fields. A field contains a name, a number, text or another Structure.

The **pure graph** is the grammatical representation of the written Structures and their links. Parsing preserves field order, nesting and the boundaries of source forms. The graph can contain any grammatically valid data, including repeated names, literals and Structures.

`f(1)` is a Structure with head `f` and one atom, `1`, in its body. The parser retains this form without marking it as a call or declaration. When executed in CODE, it calls `f` under the [semantic rules](LMX_semantics.en.md#data-code-roles); in other contexts it remains data, including while the program is running.

<a id="parser-semantic-boundary"></a>
## Source levels and semantic roles

The source parser P0 builds the tree from indentation and the common structural boundaries. A decrease to any established level completes the intervening vertical blocks and selects the next field's parent. This rule applies equally to DATA and CODE, including decreases through several levels. Indentation is sufficient to complete a block; an explicit closing word or fence is optional.

`return`, `end` and `until` are parsed as ordinary atoms and Frames and remain at their written levels. When the program is processed, `return` in DATA describes the result, while `return` in CODE returns from the current method. The use of `end` for a Structure or a Mix mark is explained [below](#close).

In this method-body fragment, `if`, `else` and the last `return` are siblings:

```lmx
@size_t: place reserve_query\find(arena item)
if: place = 0
    \result := item\length
else:
    \result := \place
return: 0
```

After either branch, `return: 0` returns from the enclosing method. It is at the same level as `if` and `else`, so it belongs to the method body rather than the last branch.

Stored data uses the same indentation rule. The following root has three fields headed by `Document`, `end` and `return`. The last two contain `heading` and `"label"` respectively:

```lmx
Document:
    section:
        leaf: 1
end: heading
return: "label"
```

A fence of 3–80 dashes explicitly sets a structural boundary. The rules for [blank lines](#blank-line-boundary), [brackets](#bounded) and [literals](#c-strings) are described separately. Each Mix mark is parsed as a local document by the same parser; the Mix handler reads its fields under the [markup rules](#mix).

## One notation for data and marks

The following record contains a hierarchy and a table: `meta` describes the report, `columns` describes five table fields, and `rows` supplies their values in order.

```lmx
dataset: harvest
    meta:
        title: "Regional harvest report"
        season: 2026
        source:
            organization: `Field Bureau`
            system: `manual survey`
        location:
            country: Uruguay
            region: `north field group`
        note:
            "This part is XML-like tree data: nested named Structures."
    ---
    table:
        columns: (serial "id") region           crop    (real "tons") (decimal "moisture")
        rows:
                 1             "north field"    wheat   12.50         0.14
                 2             "south field"    corn    8.75          0.19
                 3             "east ridge"     barley  10.00         0.16
                 4             "river lowland"  rice    21.30         0.22
end: dataset
```

The `rows` body contains a sequence of fields, with five written on each line. Alignment makes the table easier to read; extra spaces do not create empty fields. The anonymous group `(serial "id")` combines two fields into one field of the `columns` Structure. The hierarchy and table use the same notation rules.

**Mix** is overlapping markup attached to the same source. A mark describes a range of text or data; ranges may intersect without having to form a tree. The second example adds these marks to the report:

```lmx
{style: system}
dataset: harvest
    meta:
{style: title} {color: blue}
        title: "Regional harvest report"
{style: date}
        season: 2026
{end: title}
        month: April
{end: date}
        source:
            organization: `Field Bureau`
            system: `manual survey`
        location: {color: green}
            country: Uruguay
            region: `north field group`
        note:
            "This part is {red} marked {end} document data over ordinary Structures."
    --- {end: blue}
    table:
        columns: (serial "id") region           crop    (real "tons") (decimal "moisture")
{end: green}
        rows:
{gray}           1             "north field"    wheat   12.50         0.14
{cyan}           2             "south field"    corn    8.75          0.19
{gray}           3             "east ridge"     barley  10.00         0.16
{cyan}           4             "river lowland"  rice    21.30         0.22
end: dataset
{end: system}
```

`{end: blue}` ends only the `blue` range; the other ranges remain open. Marks inside a string literal form separate markup and remain in its text. See [Mix](#mix) for their placement and boundaries.

## Contents

1. [Structures and elementary values](#structure)
2. [Writing structures](#source-forms)
3. [Expressions](#expression)
4. [Composite heads](#paths)
5. [Square regions and modifiers](#array-rank-and-values)
6. [Paths and assignment notation](#field-paths-and-updates)
7. [Structural grammar reference](#grammar-reference)
8. [Formal grammar (EBNF)](#ebnf)

The [semantics](LMX_semantics.en.md) explains execution and the [guide](LMX_semantics_guide.en.md) develops complete programs.

<a id="structure"></a>
## 1. Structures and elementary values

### 1.1 Fields, Structures and Frames

A Structure retains field order and nesting. The enclosing Structure is the **parent** of a nested Structure.

Each field position is a separate **occurrence**, even when its name or value is repeated. Anonymous fields also have their own positions. A **primitive value**, such as a number, ends the nesting: it does not itself consist of fields.

A **Frame** is a form with a **head** and a **body**, which is a Structure of fields. In `print(1 2 3)`, `print` is the head and the body contains three fields. The head is stored separately from the body fields.

Models, expressions, queries and configurations follow these same rules. See [the retained Structure](#graph-records-and-execution) for the parsing result.

<a id="atoms"></a>
<a id="identifiers"></a>
### 1.2 Names

An **atom** is one indivisible source item: an identifier or a **literal**, a value written directly in the source. An unquoted name is a **bare identifier**. Its portable form starts with an ASCII letter or underscore and continues with letters, digits or underscores:

```text
[A-Za-z_][A-Za-z0-9_]*
```

Backticks delimit an **exact identifier** when a name needs spaces, punctuation or another spelling that ordinary syntax would split:

```lmx
plainName
`exact name`
`@name`
`++counter`
```

The name includes the entire **token**, including its enclosing backticks. Thus bare `x` and exact `` `x` `` are different names, and two backticks alone form a two-byte name. A doubled internal backtick also retains both characters.

```lmx
Names:
    x: first
    `x`: second
    `x y`: third
```

`Names` contains three Frames with different heads. The third head is one exact name containing a space; its body contains only the atom `third`.

Case, Unicode, spaces and line breaks remain as written. A backslash inside the name is an ordinary character. The closing backtick is required; the character with code 0 is not allowed in a name.

The structural grammar has no reserved names: `node` is parsed in the same way as `field`. Semantics determines a name's meaning during execution; this section determines its spelling and boundaries.

Names of the parser and of the clean graph are wider than names of the language. LMX is first a language for describing data, and the programming language is built on top of it. The parser therefore takes as a bare name whatever the data grammar does not use for its own structure, and the clean graph keeps that name as written; this is computed from the parser's own set of forbidden characters, not from a list of allowed ones: the structural characters and signs of the data grammar. The forbidden set is two lists: the structure — space, tab, line breaks, `,` `;` `(` `)` `[` `]` `{` `}` `#`, the backtick and both quotes — and the signs `= : . \ ? + - * / % ! < > & | ^ ~`. Every other byte belongs to a word: `@`, `$`, `_` and every non-ASCII byte too, except the byte with code 0, which no name holds; outside raw text, block text and comments that byte is refused. A dot inside a word is a byte of the word (7.3), and a word does not start with a digit, which starts a number. `@` is not among them: it plays no role in the parser and is an ordinary word character, so `@x` is one word and `@ x` is two words, `@` and `x`. The parser takes as a name or a head whatever its syntax, needed to build the tree, does not forbid. The translator's grammar is unchanged. The parser knows no unary operators: a sign is an atom of its own, and `1 +2` is `1`, `+`, `2`. The language narrows names only inside the tree of compiled methods (the call tree that `sys\compile` compiles): a variable and a Structure there take the portable form above, and the semantic analysis of compilation checks it, not the parser. Access into described data takes any name: `data\field\[getHrenIndex()]всякаяХрень` selects, inside `data\field`, the occurrence of the field `всякаяХрень` whose number `getHrenIndex()` computes. A typed data declaration takes any name as well: the builder of the clean graph already analyses primitive types and stores such a declaration as a value record, so `всякаяХрень` may just as well be an array of primitives, and `data\field\всякаяХрень[getHrenIndex()]` indexes it. `data\field\всякаяХрень[getHrenIndex()]` is an array element; `data\field\[getHrenIndex()]всякаяХрень` is not an array but an occurrence of the name. Both forms are possible outside the tree of compiled methods.

<a id="numbers"></a>
### 1.3 Numbers

Numeric literals use the ANSI C/C99 model: decimal, octal and hexadecimal integers; decimal and hexadecimal floating constants; and the corresponding suffixes and exponents.

```lmx
0 123 0123 0x7B 123u 123UL 123ll 0xffULL
1.0 .5 1. 1e9 1.25e-3 1.0f 1.0L 0x1.8p+2 0x1p-4
```

Whitespace separates neighboring numeric fields. Operator characters remain part of the common token stream: `1+2` contains two numbers and `+`. Numeric-looking text enclosed in backticks is an exact name.

The pair `.(` starts a [depth modifier](#operation-depth): its dot is not part of the preceding number. Thus `1.(2)+3` begins with number `1`, while `1.+2` begins with number `1.`. The ordinary decimals `1.5`, `.5` and `1.` are valid. A dot directly before a digit starts a number wherever it stands, so `.5` is the number 0.5 at the start of a line too (2.4). A number runs as a C preprocessing number does: from its digit, or from a dot and a digit, through the bytes of a word, a dot that `(` does not follow, and a `+` or `-` right after `e`, `E`, `p` or `P`. A spelling that names no number, such as `08`, `0x` or `1e`, is still one field: the builder keeps it as its spelling, like a number that fits no TYPE, and only compilation refuses it.

### 1.4 Text and character values

Ordinary quotes support escapes; raw forms retain contents without escaping. Every literal occupies one field. Its internal lines neither create levels nor close an outer Structure.

<a id="c-strings"></a>
#### 1.4.1 Ordinary quotes

Double-quoted string literals and single-quoted character constants follow C99, including `L"..."`, `L'...'`, escapes and physical-line splicing. `""` is a string literal with empty contents; it occupies one field, like any other literal.

```lmx
"hello"
"line one\nline two"
"quote: \" and backslash: \\"
"octal A: \101; hex A: \x41; lambda: \u03BB"
"grinning face: \U0001F600"
L"wide text"
'a'
```

An octal escape consumes at most three digits; `\x` consumes the following hexadecimal digits under the C rule. `\uXXXX` and `\UXXXXXXXX` are universal character names. A character constant has a numeric value; multicharacter and wide constants follow the selected C profile.

A backslash immediately followed by a physical line ending splices that ending out of the value. Any spaces on the next line remain literal contents. An unescaped physical newline before the closing quote is an error.

```lmx
"physical\
line break"
```

A closing ordinary quote must be followed by a field boundary. Adjacent ordinary string literals are separated by a space and remain distinct fields. Combining their values is an operation on already parsed data:

```lmx
str := "должен" "стоять" "пробел" ",не как в Си"
```

<a id="raw-quotes"></a>
#### 1.4.2 Multiline quoted text

Text is enclosed by runs of N identical double (`"`) or single (`'`) quotes, where 3 ≤ N ≤ 80. The entire opening run sets N; exactly N matching quotes close the text.

The literal begins in the usual position of a field. Inside, any characters, including the character with code 0, are written as they are. A backslash is an ordinary character; indentation and line breaks belong to the text and do not set nesting levels.

An interior run of M quotes of the chosen kind, where M > N, loses one quote: M − 1 remain, and the run stays content. Shorter runs are kept in full.

For example, here N = 4 and the value is `hello`:

```lmx
text: """"hello""""
```

With the same N = 4, an interior run of five quotes contributes four quotes to the value:

```lmx
text: """"a"""""b""""
text: ''''a'''''b''''
```

The values are `a""""b` and `a''''b`. In both cases, only the four-quote run after `b` closes the literal.

To begin the text with quotes of the same kind, choose a different delimiter; otherwise those quotes become part of the opening run. Both forms allow quotes of the other kind to be written freely:

```lmx
"""''''text"""
'''text""'''
```

An example with N = 3 spanning several lines:

```lmx
text: """line one
line two # not a comment
line three: not a Frame"""
```

<a id="block-text"></a>
#### 1.4.3 Block text

A larger raw passage is enclosed by two pure lines containing the same number N of `=` characters, where 3 ≤ N ≤ 80. Both fences start at column zero; only spaces or tabs may follow the characters. The fence lines are excluded from the value, and so is the line break before the closing fence: it ends the last line of the text.

```lmx
===
line one
line two
===
```

The value is `line one`, a line break and `line two`. A value that ends with a line break is written with an empty line before the closing fence; fences on adjacent lines give an empty value.

The text may contain any characters, including the character with code 0. A word of M delimiter characters, where M > N, loses one character, leaving M − 1. For example, with N = 3:

```lmx
===
====
=====
===
```

The value contains the lines `===` and `====`. A closing fence is required; fences do not nest.

The fences stand at column zero and give a block text no level of its own: it is read like a line one level below the innermost open head, that is, as the body of `x:`, or after a short Frame `a: b` as an anonymous Structure beside `b`, or one level below a preceding marker. Where no head is open, it is a field of the document root.

```lmx
x:
===
text
===
y
```

`text` is the body of `x`; `y` is a root field.

<a id="source-forms"></a>
## 2. Writing structures

A Structure has four written forms: parentheses, short form, block form and square brackets. The same nesting rules apply to every head. The first three forms are covered below; square forms are covered in [chapter 5](#array-rank-and-values).

<a id="frames"></a>
### 2.1 Compact, short and vertical forms

A compact Frame bounds its body with parentheses. A short Frame puts the body after a colon. The block, or vertical, form places its fields one level deeper, using indentation or leading dots.

```lmx
f(a b c)
f: a b c
f:
    a
    b
    c
```

In all three examples, the Frame headed by `f` contains the same three ordered fields. Commas can separate them explicitly: `f(a, b, c)`. The colon creates a head-and-body form. `if:`, `int:`, `[]:` and `outerLoop:` use the same structural rule regardless of the head spelling.

The head is retained in full. For example, `int: i 5` has head `int` and two fields; `@Model: ptr @myModel` has the complete head `@Model`. The fields after the head and colon are called its **tail**. In `@: ptr Model: Other`, the first Frame's head is only `@`, and its tail contains a second Frame, `Model: Other`. The colon's position determines this boundary.

A colon form at source level N opens a body at N + 1. A newline alone does not close it: continuation depends on the next line’s level and the delimiters. When vertical children follow an inline tail, entering and leaving their level creates a separate Structure field. Those fields are not merged into the inline tail. See the [level rules](#levels).

<a id="anonymous"></a>
### 2.2 Anonymous groups and empty bodies

Parentheses mark the boundaries of an anonymous LMX group: it is an Array and a Structure of the same language. A group stays one field even when it is the only field supplied to a Frame.

| Source | Written body of `f` |
|---|---|
| `f()` | No fields |
| `f(())` | One empty Structure |
| `f(a b)` | Two fields |
| `f((a b))` | One Structure containing two fields |
| `f(a (1 2 3) b)` | Three fields; the middle one is a Structure |

<a id="empty-colon"></a>
An empty `f:` and an explicitly empty vertical body have the same empty Frame as `f()`. A bracket opens an anonymous Structure wherever it stands, so `f: ()` is `f(())` and `f: () ()` is `f(()())`:

```lmx
f:
---
f: ()
```

An empty opening-line tail can receive a nonempty vertical body. Bare `f`, without a colon or attached body, remains one atom. Parentheses, colons and source levels determine nesting.

Headless atoms, sequences of operator tokens and empty groups can all be fields of a body. An empty group occupies one field; a missing field and a field containing an empty group produce different Structures.

<a id="separators"></a>
### 2.3 Fields, segments and missing positions

A comma separates fields within the current form. If a short Frame is open at the current depth, a semicolon closes it. In a bounded or vertical body with no open short form, a semicolon divides the contents into segments, each of which becomes an anonymous Structure.

```lmx
head: arg0, arg1
head: arg0; arg1
(a bc d; efgh sdf; ddg g)
```

The first line gives `head` two fields. On the second line the semicolon ends the short `head` form before `arg1`. The parenthesized example contains three anonymous child Structures with lengths 3, 2 and 2. A segment may span several nonblank lines at its level and ends at a semicolon or at its body's end.

A compact Frame's body follows the same rule:

```lmx
(1; 2)
f(1; 2)
```

In both cases the parenthesized region contains two anonymous Structures, `(1)` and `(2)`. In the second line that region is the body of `f`. The same rule applies in vertical bodies, square brackets and the document root, including a local Mix document. Examples of these boundaries inside square brackets appear [below](#array-rank-and-values).

A sequence of fields can be written with spaces or commas: `f(a b)` and `f(a, b)`. Ordinary actuals follow this rule: `subtract(right left)` supplies two simple values, and `subtract(right + 1, left)` makes the boundary after a computed value clear. The operator `:=` does not open a short form: `f(a := 1 b := 2)` and `f(a := 1, b := 2)` each supply two named actuals. A semicolon retains its structural role; it is not an ordinary actual separator.

Separators inside a nested region belong to that region. One trailing separator is allowed, including at file root. Repeated separators such as `a,,c`, `a;;c`, `a,;c` and `a;,c` preserve a skipped position; a leading separator can skip the first. Positions are retained: a later field does not move into the skipped position.

A comma ends an Expression ([grouping](../docs/spec/EXPRESSION_GROUPING.md)), and an Expression is a Structure. So each expression that a comma separates, if it has several fields (it holds a sign at its own level), becomes an anonymous Structure of its fields: `f(a, -b)` holds `a` and a Structure with `-` and `b`, two actuals; `f(a + 1, b)` holds `(a + 1)` and `b`; `f(a b - c, d)` holds `a`, `(b - c)` and `d`. The parser finds where an expression begins by the signs and by adjacency: a value right after a value begins the next expression, so the comma never gathers earlier expressions or declarations into its Structure. A part of one field stays that field, and a list without commas stays as its fields: `f(a b, c)` holds `a`, `b` and `c`, and `f(a -b)` holds `a`, `-` and `b`, a subtraction. A Frame is one field whatever its head. The parser knows the signs; a word operator is found later by binding. A semicolon, unlike the comma, makes every segment an anonymous Structure. A line break adds no boundary: the lines of a vertical body are one sequence of fields, and an expression that must not continue onto the next line is ended by a comma.

<a id="levels"></a>
### 2.4 One tree, two vertical notations

A **level** is depth in the tree being written, specified by leading dots or indentation.

In dotted notation, leading dots set the level; spaces and tabs between them do not change it. In indented notation, each new, deeper indentation opens one level regardless of the number of spaces. A dedent returns to one of the established levels. Dotted delimiters can also be used with indented notation.

A dot after indentation spaces is an ordinary `.` atom; leading dots in canonical notation set levels. The adjacent pair `.(` starts a [modifier](#operation-depth). A dot directly before a digit is neither a level dot nor an atom: it starts a number (1.3). The leading dots that set a level stop before it, as they stop before `.(`: `.5` at the start of a line is the number 0.5 at level 0, `..5` is the number `.5` at level 1, and the number 5 at level 1 is written `. 5`.

```lmx
Point:
. int: x 4
. int: y 5
```

```lmx
Point:
    int: x 4
    int: y 5
```

Both forms put two fields in the body of `Point`: `int: x 4` and `int: y 5`. One physical line can contain several nested Frames, and one Frame can occupy several lines. In the table below, K is the current level, K + 1 is its immediate child level, and K − 1 is its parent level.

| Next level or event | Effect |
|---|---|
| K → K + 1 | Open a Structure field under the current parent |
| K → K | Continue with a sibling, subject to the open short or bounded context |
| K → K − 1 | Complete the current vertical Structure |
| Increase by more than one | Invalid jump |
| Decrease through several levels | Complete the intervening blocks and follow the indicated established level, in DATA and CODE |
| Blank physical line | Complete all open short/vertical forms to this document's root |

A deeper line after a scalar opens an anonymous Structure field. A decrease to any established level closes the intervening blocks in DATA and CODE.

Nested forms within a line do not change that line’s own level. The next indentation is relative to that level, so extra colons do not allow a nesting level to be skipped.

```lmx
r:
. twice:
. . 3
---
```

The consecutive levels 0 → 1 → 2 put `3` inside `twice`. This has the same ownership as `r: twice: 3` or `r: twice(3)`. Changing the marker changes the tree:

```lmx
r: twice:
. ---
. . 3
---
```

The marker at level 1 completes the empty `twice` Frame. The following level 2 creates an anonymous Structure containing `3` alongside it; both fields belong to `r`.

<a id="bounded"></a>
### 2.5 Boundaries inside parentheses and square brackets

Round, square and Mix regions use the same source-level rules. Inside a bounded form, a continued physical line must be deeper than the line that opened it. Only a line beginning with the matching closer may return to the opener's level. A matching `)` or `]` closes its own region and any short forms open inside it; a different closing device cannot supply a missing bracket.

```lmx
D: (
    a
    b
        c
    d
)
```

`D: ( … )` is `D(( … ))`: the bracket opens an anonymous Structure, as everywhere. It has four fields: `a`, `b`, an anonymous Structure with the single field `c`, then `d`. The line containing `c` creates a nested Structure because it is one level deeper. The line containing `d` returns to the level of `a` and `b`.

Empty `()` is a bounded Structure. `(): value` instead has the distinct head `()` and a body containing `value`, just as `[]: value` has a symbolic head. A nonempty bounded group can also be a complete head before a colon, as in `(Model): p`; the group is retained as the complete head.

A closing bracket without an opener is an error. A bracket inside Mix cannot close an outer pair: `x: a {)} b` is invalid. Protected literal and raw-comment contents do not supply structural brackets. The [blank-line rule](#blank-line-boundary) also applies inside a bounded form and reports a missing internal closer at that boundary.

A square region can stand alone, precede a head or follow another item. Parsing keeps its place in the field sequence; like `@`, a square glued to a word belongs to that word: `arr[index]` is the Structure named `arr[`, while `arr [index]` is the atom `arr` followed by a free `[` Structure. `arr[` is the usual start of a named Structure; the bracket enters the name so that the consumer can tell this kind apart. After `)` or `]` a square is a free `[`, with or without a space: `m[i][j]` is `m[` with `i` and then `[` with `j`, the same as `m[i] [j]`, and `f(a)[i]` is the Frame `f` and then `[` with `i`. Whether such a square indexes the item before it is decided by the translator, in the context where an index is wanted. These forms are described under [composite heads](#paths) and [square regions](#array-rank-and-values).

<a id="trailers"></a>
### 2.6 Structural boundaries

A structural boundary determines where a body ends. A decrease to an established level is sufficient in DATA and CODE. The parser retains written `end` and `return` forms as fields; the following subsections describe how they are processed when executing code or reading data.

| Boundary | What it completes |
|---|---|
| `;` with an open short form | That short form at the current depth |
| A new line at the short form's own level | That short form: it ends with the return to its level. A block form under it does not end it, because the level stays the same (the author, 10 Dec: «ДЕЙСТВУЕТ ПРАВИЛО "короткая форма заканчивается с возвратом на уровень короткой формы." ДАВНО ОТЛАЖЕННОЕ. Причём это правило универсально работает и для блочной формы -- она не заканчивает короткую форму именно из за того что уровень остаётся тем же (из-за отступа)»). So in `int: n 0` followed by `\p := m` at the same level, the second line begins a new item. The boundary is the level, not the line break: an expression that is no short form stays one stream of atoms across lines (the author: «Так как выражение это не короткая форма, старый парсер автоматически  делал выражение одним потоком атомов без учёта перевода строк.ТАМ ЭТО РАБОТАЕТ!  Возможно он не делал структуру там где запятая, но это расширение. А базовый функционал был завязан _на отступы_ а не на переводы строк») |
| A matching `)` or `]` | Its bounded region and any short forms open within it |
| A decrease to an established source level | The intervening vertical blocks; no closing word is awaited |
| A level marker or `---` fence | The open tail down to the marker's level |
| A blank physical line | All blocks down to the document root, resetting the level to 0 |
| End of input, EOF | Remaining forms that need no matching closing bracket |

After an ordinary newline, nesting depends on the next line’s level and the open forms. A blank physical line closes blocks [to the document root](#blank-line-boundary).

<a id="markers"></a>
#### 2.6.1 Level markers and fences

A line containing only level dots, optionally followed by a comment, marks its own level K. If children at K + 1 follow, it opens an anonymous Structure at K. Otherwise it separates or closes a section. One marker can complete the preceding anonymous section and begin the next.

A marker one level below the deepest open level stands in that level's body: written after a scalar, it opens the anonymous Structure field itself, with no second Structure around it. A level is open when a Frame left open on a line above holds it (`b:`, or `b: x`, whose deeper lines form one continuation Structure in its body) or an earlier item line at that level opened it. A marker two or more levels below the deepest open level is refused: a level cannot be skipped.

```lmx
a
.
. . b
c
```

The tree is `a`, an anonymous Structure holding `b`, and `c`. After `a: x` instead of `a`, the marker stands at the open level of `a`, and the continuation Structure of `a` holds the marker's anonymous Structure with `b`.

A fence of 3–80 dashes after the leading zone serves the same purpose. It can be followed by horizontal whitespace, a `#` comment and separately attached Mix markup. An ordinary item such as `else:` or `return:` is written separately from the fence.

```lmx
match: value
    ---
        1
        print: World
    ---
        2
        print: Hello
---
```

The indented fences delimit two anonymous child sections within `match`. The final fence is at level 0 and completes `match` as a whole.

An anonymous section ends at the applicable lower level, another marker, a bounded delimiter, a blank line or EOF. These boundaries are sufficient in DATA and CODE. A blank line closes blocks to the document root without opening a new anonymous sibling.

<a id="close"></a>
#### 2.6.2 Optional semantic end

In `end: head`, the parser retains an ordinary Frame at the level of that line. If a semantic handler uses it to complete a Structure, the handler matches `head` against the target Frame’s complete written head and checks its source position. For example, the head of `dataset: harvest` is `dataset`, and the head of `[]: matrix` is `[]`. An exact identifier is matched by its full spelling, including backticks.

```lmx
D:
    Point:
        Inner:
            int: x 4
    end: Point
    int: y 2
```

`D` has three sibling fields headed by `Point`, `end` and `int`. The dedent before `end` has already completed the body of `Point`. If `end: Point` is used to indicate completion, the handler checks that its target is the existing `Point` Frame and that this completion is valid in the given context. Every field keeps its original parent. The nesting is also valid without the `end` field. In stored data, `end` can simply name a field.

`Name :: description` remains an ordinary expression with its operands and the `::` token; when checking `end`, the handler matches it to an actual written Frame. The parser requires the matching `)` or `]` to complete a round or square form. In Mix, the marks `{end: value}` and `{end}` close markup ranges under the [Mix rules](#mix-overlay).

#### 2.6.3 Return in DATA and CODE

`return` in DATA describes a method’s result. In CODE, it returns from the method:

```lmx
SquareData:
    int: x
    return: int
    square:
        return: x * x
```

`return: int` is in `SquareData` and specifies the result type of methods that use `SquareData` as their DATA. `return: x * x` is in the CODE of `square` and returns the product. The first `return` is alongside the declaration of `square` and belongs to `SquareData`; the second is nested in the body of `square`.

A `return` written after a call, `if` or `else` at the same body level executes in the method containing them, as in the [indentation example](#parser-semantic-boundary).

`until: condition` also remains at its written level. When processing a loop, this field supplies its postcondition; see [control flow](LMX_semantics.en.md#branches). Completion by indentation, a fence, a blank line or EOF only bounds the body and supplies no return value. Result descriptions and executable returns are covered in [return semantics](LMX_semantics.en.md#return-in-data).

<a id="blank-line-boundary"></a>
#### 2.6.4 Blank physical lines

**A blank physical line closes all open blocks to the current document root and resets the level counter to 0. For block completion, it is equivalent to a `---` fence at level 0.** A physical line is blank when nothing, or only spaces and tabs, occurs between one line ending and the next.

```lmx
Root:
    Child:
        Leaf:
            int: value 1

Next:
    int: value 2
```

`Root` and `Next` are separate root fields. The blank line completes all three nested blocks before `Next`. A separate, unindented `---` line can replace it while retaining the same boundary.

The [factory example](LMX_semantics_guide.en.md#factory-result) also shows block ownership: `Product`, `Factory` and `Demo` remain three root Structures separated by blank lines. Replacing each such boundary with a `---` fence at level 0 preserves the tree.

A blank line adds no graph field. Leading and repeated blank lines leave the level at 0. A later line with the old indentation is read relative to the new root; it does not continue the closed Structure. A single newline between two nonempty lines, or a single final newline at the end of a file, does not by itself form a blank line.

Blankness is determined from physical source before comments are removed. A line containing `#`, level dots or other text is not blank. Inside an exact identifier, raw text or a raw comment, blank lines remain contents and do not close outer blocks. The string literal `""` is also contents: one field with empty text.

Complete block closure does not supply missing `)` or `]` characters: an unmatched bracket pair is an error at that boundary. Inside Mix, a blank line closes blocks to the local Mix root and resets its level to 0; the outer wrapper still needs its `}`. Pending markup is attached to the current document before the reset and cannot move into the next block.

<a id="comments"></a>
### 2.7 Comments and disabled source

`#` followed by a space, a tab or the line end starts a comment through the physical line end or current document end, whichever comes first. The preceding source is parsed normally. Comments remain in the retained graph for source printing.

```lmx
print: count # current count
# a comment-only line is not a blank line
```

`#` written immediately before a structure disables it, together with its vertical body, while retaining them in the graph: right before the head of a Frame (`#Draft:`, `#block: a b`) or right before the opening bracket of an anonymous Structure (`#(a b)`). The `#` becomes part of the structure's name: `#Draft` for a named structure, `#` for an anonymous one; the translator ignores such names. A comment `#` is followed by whitespace or the line end, so `# Draft:` is a comment. A `#` followed by anything else, such as `#abc` or `#)`, is an error. The disabled fragment must remain grammatically valid: levels, brackets and literals follow the ordinary rules.

```lmx
#Draft:
    title: "Draft"
    pages: 12
Published:
    title: "First edition"
```

The `#` applies to `Draft` together with its two nested lines. `Published` begins at the same level as `Draft`, outside the disabled fragment.

A pure column-zero line of N asterisks, where 3 ≤ N ≤ 80, opens a raw file comment; an equally long pure line closes it. Only trailing spaces or tabs are allowed on those fences. Inside, any characters are allowed, including the character with code 0; brackets and indentation remain text. A word of M asterisks, where M > N, loses one character: M − 1 remain, and the word stays content. Shorter runs are kept in full. Fences do not nest; a closing fence is required.

Within a Mix document, the closing `}` ends a line comment. Consequently `{# )}` is valid: the `)` is comment text and `}` closes the local document.

<a id="mix"></a>
### 2.8 Mix markup

#### 2.8.1 Local source and attachment

Mix adds marks alongside ordinary fields. Levels inside braces begin at zero regardless of the opening brace’s position, and they are measured from column zero, as in any document: lines indented under `y: {` stand one level below the local root and form an anonymous Structure in the Mix, while lines at column zero are its fields. Quotes, comments and nested forms follow the common rules.

Each `{...}` form is parsed as a separate document. In `{end: blue}`, the parser retains a Frame headed by `end` with the field `blue`. The Mix handler reads this document as a mark that closes the latest active range with value `blue`.

```lmx
item: {color: red} value
item: value {color: red}
{color: red}    item: value
```

A mark whose `{` directly follows a byte of a word, and whose closing `}` is directly followed by another byte of a word, is cut out of the word: `fo{# c}r` is the one word `for`, and the mark is in no field of the graph (the author, 10 Dec). Marks written one after another with no space between them count as one mark. A mark anywhere else stands among the fields as before: after a space, at the start or the end of a word, before `(`, `[` or `:`, after `.`, `\` or `@`.

Inline and trailing marks belong to the current field sequence. A leading mark is placed before the ordinary item at that item's level. In relaxed notation its prefix width may occupy part of the indentation; in dotted notation the dots still determine the level.

Marks on separate, unindented lines belong to the next ordinary item. If a blank line or the document end comes first, they remain in the current block. Indented standalone Mix lines follow the ordinary levels.

A grammar error inside Mix outside a string makes the source invalid. A bracket inside Mix cannot close an outer bracket; internal line endings do not change outer nesting. A blank line closes blocks to the local Mix root while retaining the Mix wrapper and the outer form. A `}` inside a literal remains text.

<a id="mix-overlay"></a>
#### 2.8.2 Intersecting intervals

`{color: red}` opens a mark with head `color` and value `red`. `{end: red}` closes the latest active mark with value `red`, regardless of its head; `{end}` closes the latest active explicit mark.

```lmx
{color: red}
{color: green}
text
{end: red}
{end: green}
```

Closing `red` leaves `green` active, so the intervals intersect. Marks with the same value close latest-first. All intervals are retained in the markup. Their display and the handling of an unfinished interval are described in [Mix semantics](LMX_semantics.en.md#mix). The braces `{...}` bound the source of one mark; the opening and closing marks set the range’s boundaries.

#### 2.8.3 Marks inside strings

Mix marks inside a string belong to that string and remain in its text. Their positions are counted in characters: for example, 🙂 occupies one position.

A malformed candidate inside a string is ignored as a mark without invalidating the string:

```lmx
x: "text{)}text{mix}"
```

This remains one string with one Mix tree, for `{mix}`. Its marks do not join the outer active chain. Source-level Mix outside strings keeps the ordinary error rules above.
<a id="methods-and-expressions"></a>
<a id="expression"></a>
## 3. Expressions

An **Expression** is a Structure containing names, literals, operator symbols and nested Structures. For example, `1 + 2` retains three fields: `1`, `+` and `2`.

The parser retains the nesting and boundaries of all four written forms. **During Expression evaluation**, parentheses, short forms and block forms are equivalent: they establish grouping. Square brackets retain array operations in the same LMX form, with the other forms nested inside. Evaluation is described in [Expression semantics](LMX_semantics.en.md#assignment-inside-expression).

<a id="no-inference"></a>
### 3.1 Fields and nested forms

Neighboring fields and a nested Structure have distinct spellings:

```lmx
b: merge A C
b: merge(@A @C)
```

In the first line, the body of `b` contains three neighboring atoms: `merge`, `A` and `C`. In the second it contains a Frame headed by `merge`, with two body fields. Parentheses establish which body owns those fields. A colon or vertical form can express the same nesting.

The graph stores all nested Structures as written: both `(((1)))` and `(((1 2 3)))` retain every nesting level. Building the graph unwraps nothing.

**Expression evaluation semantics.** The runtime removes single-element wrappers — nested groups containing one item: `(((1)))` → `1`, while `(((1 2 3)))` → `(1 2 3)`. The three-element group itself remains one group. This is evaluation behavior, described in [expression semantics](LMX_semantics.en.md#expression-structural-grouping); it does not change the source graph.

The graph can store an arbitrary sequence of operator tokens:

```lmx
S1: 3 +
S2: 5
```

Both Structures are grammatically valid. `S1` contains two fields: the number `3` and the token `+`. Operand requirements arise when the Structure is consumed as an expression; they are explained in the [semantics of grouping](LMX_semantics.en.md#expression-structural-grouping).

<a id="operators"></a>
### 3.2 Operator tokens

Spaces around operator symbols can be omitted:

```lmx
print: 1+2*3
```

The body retains five fields: `1`, `+`, `2`, `*`, `3`. The exact identifier `` `1+2*3` `` is retained whole as one name. Likewise, `+` and exact `` `+` `` are different tokens: the enclosing backticks belong to the name.

Composite symbols `:=`, `.:`, `**`, `::`, `->` and compound assignments are read whole. `==` is not among them: the parser reads it as two `=` atoms, so `a == b` is `a`, `=`, `=`, `b`. The translator refuses it, because LMX has no operation `==`: equality is `=`. For example, `::` does not split into two colons opening nested bodies. Inside a square the parser reads it whole as well; the reading of the square, at compile time, counts it as two slice separators ([5.7](#array-slices)).

Prefix and suffix positions are also retained in the source form: `++counter`, `counter++`, `--counter`, `counter--`. Exact `` `++counter` `` remains one atom. When a group precedes or follows a symbol, its boundary is retained: `(a b c) op (d e f)` contains two groups around `op`.

Operator matching, precedence and evaluation order are described in the [semantics of expressions](LMX_semantics.en.md#assignment-inside-expression).

<a id="receiver-library-syntax"></a>
### 3.3 Composite symbols and groups

Operator tokens combine with the same Frames and groups as any other fields:

```lmx
SumSignature :: (int: a; int: b; return: int)
int -> (int int)
int -> (int -> int)
```

In the first line, one group to the right of `::` contains three short Frames. The semicolons complete the first two short forms; the closing parenthesis completes the third and the whole group. In the second line, the group contains two `int` atoms; in the third it contains the sequence `int`, `->`, `int`.

Spaces around `::` are optional: `SumSignature::(int: a; int: b; return: int)` retains the same boundaries. Neither the names nor the operator symbols in these examples change the nesting rules. Their use for type descriptions is explained in [signature semantics](LMX_semantics.en.md#fn-signature).

<a id="expression-notation"></a>
<a id="postfix-pattern-grammar"></a>
### 3.4 Names use the common form

`linear(2 + 3 * 4)` is a Frame with head `linear` and fields `2`, `+`, `3`, `*`, `4`. `P times 3` contains three neighboring fields: the names `P` and `times` and the number `3`. The parser retains this distinction between a nested body and a sequence of atoms. Evaluation of these forms is described in the semantics of [`linear`](LMX_semantics.en.md#expression-notation) and [sequence operations](LMX_semantics.en.md#functional-receivers).

<a id="conditional-slice-grammar"></a>
### 3.5 The `?` and `:` form

A question mark and a colon belong to one conditional form:

```lmx
condition ? first() : second()
```

The parser has no rule for this form: `?` and a spaced `:` are ordinary sign atoms, and a colon directly after a name makes a Frame head, as everywhere. The semantic analysis reads the conditional by the same principle as a slice: at the current structural level, the atom `:` matches the nearest question mark that is still awaiting it. A colon glued to a name makes an ordinary Frame, and nothing reads it differently after `?`: `flag ? a : b` is the conditional, while in `flag ? a: b` the Frame `a: b` leaves the `?` unpaired (the author, 9 Dec: «по-моему это обыгрывается как срез -- просто потоком атомов, отдельное ":" просто можно сделать оператором»). Nested groups, complete Frames, Mix and protected literals have their own boundaries; a character inside them does not close an outer pair.

Inside square brackets the reading is the same: in `values[flag ? 1 : 2:6]` every colon is an atom, because a number is never a head; the semantic analysis pairs the first colon with `?` and reads the second as the slice separator. Further slice forms appear [below](#array-slices).

<a id="custom-operator-example"></a>
### 3.6 A user-defined operator

The following example demonstrates **Expression evaluation**. The method `addPercent` increases the left value by the percentage on the right. Its parent Structure `Percent` holds the argument fields and result description — the method's **DATA**. Its child Structure `addPercent` contains the executable body — **CODE**:

```lmx
Percent:
    @int: left
    int: depth
    @int: right
    const: int: PRIORITY sys\priority("+")
    return: int
    addPercent:
        return: \left + \left * \right / 100

Example:
    return: int
    run:
        return: 200 Percent\addPercent 5 * 2
```

The fields `left` and `right` receive pointers to operands of type `int`; `\left` and `\right` read their values. `depth` is provided for the `.(d)` modifier; no modifier is supplied here. The `PRIORITY` constant gives the method the same precedence as `+`, so the right operand of `addPercent` is the result of `5 * 2`, or `10`.

`Example\run()` returns **220**: `200 + 200 * 10 / 100`. In the expression, `Percent\addPercent` selects the method defined above with its DATA. The rules for recognizing this form are covered in [user-defined operator semantics](LMX_semantics.en.md#operand-receiver).

<a id="linked-expression-blocks"></a>
### 3.7 An expression built from named blocks

Links to Structures let an expression be assembled from blocks. Bare `Width`, `Height` and `Area` in this example are **links of type `lmx`**. During Expression evaluation, each link forms its own subgroup:

```lmx
Width: 8 + 2

Height: 3 + 1

Area: Width * Height

Calculation:
    return: int
    run:
        return: 2 * Area + 5
```

`Area` combines the `Width` and `Height` blocks through multiplication. The expression in `Calculation\run()` groups as `2 * ((8 + 2) * (3 + 1)) + 5` and yields **85**. The inner groups produce `10` and `4`, then `Area` produces `40`.

The graph retains the written Structures and the links between them. The grouping above describes runtime Expression evaluation. A bare block name supplies an `lmx` link; `@Area` would supply an ordinary pointer to the entire Structure. See [grouping semantics](LMX_semantics.en.md#expression-structural-grouping) and [`lmx` links](LMX_semantics.en.md#lmx-link) for details.

<a id="paths"></a>
## 4. Composite heads

### 4.1 The head before the colon

A Frame's head can consist of several attached parts. The colon separates the entire head from the body:

```lmx
int: value 5
@int: p @value
[]@int: pointers
@[]int: arrayPtr
[][3]int: matrix
```

The first line has head `int` and body fields `value` and `5`. The second has head `@int` and body fields `p` and `@value`. The remaining heads are `[]@int`, `@[]int` and `[][3]int` respectively. Prefix order is preserved.

The names `int`, `Model` and any other names follow the common lexical rules. A composite head can also have a bounded base: `(Model): p`. The whole group `(Model)` precedes the colon, while `p` is in the body.

### 4.2 Attached groups

An attached round group can follow an `@` or `[]` prefix. It is retained with that prefix:

```lmx
@(P)Model: pointer
[](R)Model: array
@(N)Lib\T: item
[](2)@(3): data
```

In `@(N)Lib\T`, the group `(N)` belongs to the `@` prefix. The path `Lib\T` after it is the stream `Lib`, `\`, `T`; before a colon, its last step heads the Frame, and the translator joins the prefix and the earlier steps to it (6.1). `[](2)@(3)` retains two prefixes with their own groups and no separate base after them. The contents follow the same rules as an ordinary group and can include expressions and nested forms.

The body after a colon also retains each field separately:

```lmx
[]Model: arr [Model Model]
[]Model: [Model Model]
[]int: values [1 2 3]
[]int: [1 2 3]
```

The first body's two fields are the name `arr` and a square group. The second body contains only the square group. The final two lines show the same distinction with a different head. Interpreting composite heads as [type descriptions](LMX_semantics.en.md#admission), [pointers](LMX_semantics.en.md#lmx-link) or [Arrays](LMX_semantics.en.md#arrays) belongs to semantics.

<a id="array-rank-and-values"></a>
## 5. Square regions and modifiers

### 5.1 A standalone square group

Square brackets bound their own source region:

```lmx
[1 2 3]
[]
[arr2]
```

The first group contains three fields, the second is empty and the third contains one atom, `arr2`. Nested forms inside square brackets follow the common rules for levels, literals and separators. The graph retains the contents as a Structure headed `[`. Inside square brackets the general parser runs, as inside parentheses; there is no separate parser for square regions. The name `[` is all the parser needs. What a square Structure means, a group, a prefix of a head, an index, a slice or a matrix operation, is decided from the graph by the semantic analysis at compilation or interpretation, not when the clean graph is built (5.5.1, 5.7).

<a id="sized-array-postfix"></a>
### 5.2 Square prefixes

Square regions before a base belong to a composite head. Empty and nonempty prefixes can follow one another:

```lmx
[][3]int: matrix [1 2 3 4 5 6]
[2][5]int: fixed [[1 2 3 4 5] [1 2 3 4 5]]
```

The prefixes and base `int` appear before the colon; the body fields follow it. A prefix can contain a complete expression rather than only a numeric constant:

```lmx
[][sizes[axis]]int: matrix
[][length(row)]int: another
[rows()][cols + 1]int: measured
```

In the second line, `[length(row)]` contains a Frame headed by `length`, with body `row`. In the third, the two square regions have separate boundaries. Nested brackets and separators belong to their own regions.

<a id="dynamic-type-postfix"></a>
### 5.3 A group after a prefix

A round group following `[]` or `@` is retained as part of that prefix. It can contain a number, a name, a nested square group or a more complex form:

```lmx
[](3)int: volume
[](sizes)int: shaped
[]([2 3])int: plane
@(depth)Model: pointer
```

In `[]([2 3])int`, the round group contains one square group. The base after the prefixes is optional: `[](3)`, `[]@`, `[5]@` and `[](2)@(3)` are complete composite forms. Adding `: name` separates them from a body containing one field, `name`.

### 5.4 Nested groups and segments

Inside a square region with no open short form, a semicolon divides the region into anonymous Structures. Nested brackets can also show those boundaries:

```lmx
[][]int: [1 2; 3 4; 5 6]
[][]int: [[1 2] [3 4] [5 6]]
```

In both cases the outer square region contains three groups of two fields. A comma within a segment separates its fields, while a semicolon completes the segment. Separators belong to nested regions in the same way as inside parentheses.

Neighboring groups can contain any number of fields:

```lmx
Struct: [a b c] [a b d] [a b c d]
Struct: (a b c) (a b d) (a b c d)
```

Each line gives `Struct` a body containing three anonymous Structures of lengths 3, 3 and 4. The grammar retains these lengths. Requirements for using such data as an Array initializer are explained in [Array semantics](LMX_semantics.en.md#arrays).

All four body forms can be combined inside a square region:

```lmx
[
    round(1 2)
    short: 3 4
    block:
        5 6
    [7 8]
]
```

There are four fields: the Frames `round`, `short` and `block`, followed by an anonymous square Structure. Each of these four Structures contains two numeric fields. The graph retains each Structure and its fields; whether a body was written in parentheses, in short form or as a block is a spelling and is not retained.

An ordinary nonblank line break inside a continuing bounded form adds no group boundary. A change in source level follows the common nesting rules from the [section on levels](#levels).

### 5.5 Index suffixes

A square region following an item forms an attached suffix. Several suffixes can appear consecutively:

```lmx
arr[k]
arr[i][j][k]
arr[index()]
```

In the last line the bounded region contains an `index` Frame with an empty body. The suffix contents remain a complete written form. A backslash begins a separate [path step](#field-paths-and-updates).

<a id="array-slices"></a>
#### 5.5.1 Colons inside a suffix

The general parser reads colons inside a suffix as anywhere else. A colon right after a name heads a Frame; a colon with no head on its left, after a number, after another colon or at the start of the region, is an atom. A number, signed or not, is never a head. So `values[-1:1:0]` and `values[-1 : 1 : 0]` give the same atoms, and `values[lo:hi]` gives a Frame `lo` with the body `hi`.

The semantic analysis at compilation or interpretation reads a square region that names no matrix operation (5.7) as an index or a slice of the item before it, with or without a space between them. In slice notation one or two colons separate start, stop and step, and any of these can be omitted:

```lmx
values[lo():hi():step()]
values[::2]
values[::-1]
values[flag ? 1 : 2:6]
values[(flag ? 1 : 2):6]
```

In the slice it builds every present field keeps its expression. `values[::2]` has two omissions before `2`; `values[0::2]` has an explicit `0` in the first position and one omission in the second. An empty group, as in `a[()]`, is a written field.

The analysis pairs a colon with a pending `?` in the same region first and reads `::` as two slice separators. `:=` and `.:` stay whole.

<a id="operation-depth"></a>
### 5.6 The depth modifier

A depth modifier is written as `.(expression)` immediately before the operation or call it modifies:

```lmx
a .(d + 1)+ b
a .(2)[*] b
1 + .(2) myFunc(a b)
```

The modifier is a field of its own: the parser stores it as a Frame headed by `.` whose body is the expression, and attaches it to nothing. Writing it next to an operator or apart from it is formatting: `a .(2)+ b` and `a .(2) + b` give one graph. The parentheses contain an ordinary source form. An immediate `.(` is recognized before its dot can become part of a number or level notation. Inside a literal, comment or exact name, these characters remain contents.

The grouper gives the item immediately after the modifier, an operation or a call, the named argument `depth`: `1 + .(2) myFunc(a b)` calls `myFunc(a b, depth := 2)`. The modifier's meaning as operation depth and its Array-processing rules are described in the [section on operation depth](LMX_semantics.en.md#operation-depth).

### 5.7 Compact square operations

A matrix operation is named in square brackets. Without arguments the bracket closes at once: `a [-] b`. Arguments follow a colon right after the operation: `a [*: 1:0] b`. The general parser reads the brackets; there is no separate parser:

| Source | General parser | Semantic analysis (compilation or interpretation) |
|---|---|---|
| `A [*] B` | Structure `[` with the atom `*` | the atom `[*]`: the operation without arguments |
| `A [*: -> 1 0] B` | Frame `*` with the body `-> 1 0` | the operation with the output part `-> 1 0` |
| `A [*: ()] B` | Frame `*` whose body is an empty group | the operation with a present empty list |
| `A [*: 1:0] B` | Frame `*` with the atoms `1`, `:`, `0` | the operation with the pair `1:0` |
| `A [+: 1:0; reduce := min] B` | Frame `+`, then the setting field | the operation with the pair and the setting `reduce := min` |
| `A [/: 0=0] B` | Frame `/` with the atoms `0`, `=`, `0` | the operation with the pair `0=0` |
| `[+: 1:] A` | Frame `+` with the atoms `1`, `:` | the prefix operation with a pair whose right part is omitted |
| `A [*(1:0)] B` | the atom `*` followed by the group `(1:0)`; with a name, `[op(1:0)]` is a Frame | the same as `A [*: 1:0] B` |
| `values[-1:1:0]` | atoms `-`, `1`, `:`, `1`, `:`, `0` | the slice: start `-1`, stop `1`, step `0` |

`op:` is the ordinary head form: a sign or a name with a colon right after it heads a Frame. Arguments are everything after the colon up to `]`.

The parser needs only the square's name: `[`, or `arr[` when the square is glued after the word `arr`; everything else is semantics, and not of building the clean graph but of compilation or interpretation. The parser reads the region by the same rules as anywhere: no separate branch, no expectation of an index or a slice, nothing remembered about how a field was spelled, and no expression grouper inside the region. The semantic analysis then reads the graph. The bracket tells it that an index or a slice of an array, or a matrix operation, is expected; a sign right after `[` narrows this to a slice or an operation. It first decides whether the region names an operation. A single operation atom is the operation without arguments. A Frame `op: …` is the operation `op` with arguments when `op` names a matrix operation, and the start of a slice otherwise. Operators, methods and values share one namespace, so in a given scope `op` is one of the three: `[op: a : b]` is the operation `op` with the arguments `a : b` if `op` is a matrix operator, the call `op(a : b)` if `op` is a method, and the slice `op : a : b` if `op` is a value. `[-1:1:0]` is a slice, because `-` is followed by `1`, not by a colon; the operation `-` with arguments takes a colon right after it, as in `[-: 1:0]`. Only a region that names no operation is an index or a slice. Square brackets behave like `@` everywhere, because `[N]` is a kind of the type `[]`: a square glued to a word belongs to it and is written into the graph with it. `arr[index] := 0` gives the Structure `arr[`, while in `arr [index] := 0` the atom `arr` is followed by a free square, just as `@type` differs from `@ type`; in `STRUCT\[index]field` the square is glued to `field`. The index and every part of a slice is any expression. Forms that give the same graph mean the same: `f(x)` and `f: x` are one Frame, so `[f(x)]` and `[f: x]` mean the same by what `f` is: the operation `f` with the arguments `x` when `f` is a matrix operator, the call `f(x)`, whose value is the index or a part of the slice, when `f` is a method, and the slice `f : x` when `f` is a value. Thus `values[lo():hi():step()]` with methods `lo`, `hi` and `step` is a slice of three computed parts, and `a[i()]` is an index by the call when `i` is a method and the slice `a[i:]` when `i` is a value. A group, as in `a[(f(x))]`, is always one expression. The operation's arguments are read by one templated LMX method under the [matrix operator template](../docs/spec/TENSOR_EXPRESSIONS.md#matrix-operator-template); an index or a slice goes to the expression grouper.

An empty group `()` and an absent group are retained separately. An output part `->` or setting field does not supply an empty group in place of an absent one.

Exact `` `[*: 1:0]` `` is one identifier, including its backticks; its square characters create no separate region. The behavior of compact square operations is described in the [section on square operations](LMX_semantics.en.md#whole-indexed-square-operations).

<a id="field-paths-and-updates"></a>
## 6. Paths and assignment notation

### 6.1 Path steps

A path is written with backslashes between its steps. The parser does not assemble paths: the backslash is an ordinary sign, so `struct\struct2\field` and `struct \ struct2 \ field` give the same graph, the stream of atoms `struct`, `\`, `struct2`, `\`, `field`. The translator reads the backslashes and assembles the path in the general way. A step can be a name, a square region, or a square region followed by a name:

```lmx
result\harvest
struct\struct2\field
struct[i]\[j]
s\[2]field
s\[myIndex()]field
```

In the last two lines, the square region and the name `field` form one step for the translator; in the graph the square stays glued to `field`, as the prefix of a composite head does (4.2). The bracket contents are a complete source form: `myIndex()` is retained as a Frame. How the index selects a field occurrence is described in the [semantics of paths](LMX_semantics.en.md#graph-field-occurrences).

An occurrence index distinguishes repeated names in data:

```lmx
Record:
    int: x 10
    int: y 20
    int: x 30
end: Record

Record\[0]x
Record\[1]x
```

`Record` retains both `x` fields and the `y` field between them. `[0]x` and `[1]x` specify the first and second occurrences of the name `x`: the index counts fields with that name. In each path, the square region and `x` form one step for the translator.

Adjacent square suffixes and backslash-separated steps have different boundaries: `s[i][j]` and `s[i]\[j]` are retained differently in the graph. The prefix forms `@x` and `\x` also differ from the path `x\field` in their position relative to the name. `@` is an ordinary word character: `@type` is one word, while `@ type` is two words, `@` and `type`. In `@struct\field\field2` the parser keeps `@struct`, `\`, `field`, `\`, `field2`; the semantic analysis joins the path and takes the address of `field2`.

### 6.2 Colons and operator symbols

A single colon separates a head from its body; the composite symbols `:=` and `.:` are retained as operator tokens:

```lmx
int: i 3
i := 4
i: 4
```

The first line is a Frame with head `int` and body `i 3`. The second places one token, `:=`, between `i` and `4`. The third is a Frame with head `i` and one body field, `4`. These forms already differ in their written structure. Their use for declaring and changing values is explained in [assignment semantics](LMX_semantics.en.md#assign-known).

### 6.3 Groups and slices around an operator

Whole groups or forms with suffixes can appear on either side of an operator symbol:

```lmx
(a b c) := (c a b)
(a b) := (copy(@Pair))
values[::-1] := values
values[:] := 0
matrix[:][:] .: row
```

The first two lines have a separately bounded group on each side. In the remaining examples, the square regions belong to the item on the left of `:=` or `.:`. Colons inside these regions separate slice fields, while the outer operator stays one token. Evaluation order, assignment and slice broadcasting are described under [group assignment](LMX_semantics.en.md#group-assign) and [Array operations](LMX_semantics.en.md#array-operations).

<a id="grammar-reference"></a>
## 7. Structural grammar reference

<a id="positions"></a>
### 7.1 Unicode and line endings

Source text accepts Unicode. LF, CRLF and CR line endings are retained as written; a CRLF pair counts as one line ending and is not converted to LF.

<a id="automaton"></a>
### 7.2 Common nesting rules

Parentheses, square brackets and braces use the same rules for atoms, separators and levels. Each bracketed region ends with its matching bracket; the enclosing Structure then continues.

Inside literals and raw comments, brackets and markup signs are contents. A blank line closes blocks only outside such contents, as described in the [blank-line boundaries](#blank-line-boundary).

The document end completes short and vertical forms. Open brackets, quotes, and paired text or comment fences must still be closed.

<a id="graph-records-and-execution"></a>
#### 7.2.1 The retained result

Parsing retains field order, nesting, heads, comments and Mix markup as structure. Spellings — indentation, fences, blank lines, separators, short, block and bracketed forms — leave no record of their own; `sys\toLmx` prints the retained structure in the standard formatting.

The terminal primitive field `int: value 5` retains the name `value` and the pair `{int 5}`. `int: value other` retains its full structural form. The compact primitive record is described under [value representation](LMX_semantics.en.md#type-reference-layout).

```lmx
Plain:
    int: value 5

Structured:
    int: value other
```

In `Plain`, the name `value` is linked to the pair `{int 5}`: the written `int` remains part of the data. `Structured` contains a complete Frame headed by `int`, with two fields, `value` and `other`. In both cases the graph retains the complete structure, and `sys\toLmx` prints it in the standard formatting.

<a id="foreign"></a>
### 7.3 Dots inside a word

A dot inside a word is a byte of the word, like a letter: the parser keeps the whole word as one token whatever it begins with, and knows no prefix such as `c.` or `py.`. The word ends at horizontal whitespace, newline, `,`, `;`, a bracket, `:`, a sign, comment start or item end:

```lmx
c.sqrt(9)
py.math.sqrt(9)
```

The first head is `c.sqrt`, the second is `py.math.sqrt`; each has one body containing the atom `9`. `file.txt` and `a.b` are single words in the same way. The meaning of such a word is semantics: whether `c.` and `py.` heads reach an external environment, and that a dotted path is refused inside the tree of compiled methods, is decided at compilation, not by the parser. Brackets following a word use the ordinary Frame and suffix rules.

Exact `` `py.abs` `` is an ordinary exact identifier, including its backticks. Its dot belongs to the protected token. The use of `c.` and `py.` heads for external environments is explained in the semantics of [C](LMX_semantics.en.md#c-boundary) and [Python](LMX_semantics.en.md#python-gateway).

<a id="fixtures"></a>

### 7.4 Literals and the outer Structure

Here N = 3. Parentheses and `#` inside raw text remain contents; a four-quote run contributes three quotes without closing the literal:

```lmx
f("""a
) # not syntax
"""" stays data
b""", '''c
( # not syntax
'''' stays data
d''', tail)
```

A block fence closes only with its original length. Here the shorter `===` line is text:

```lmx
doc:
====
alpha
=== literal content
beta
====
end: doc
```

All text between the fences forms one field of `doc`. Although the fences are unindented, the value remains inside `doc`.

<a id="ebnf"></a>
## 8. Formal grammar (EBNF)

### 8.1 Source forms

The EBNF records the forms described above. `::=` introduces a rule, `|` separates alternatives, unquoted square brackets mark an optional part, and braces mark repetition. The suffixes `*` and `+` mean zero or more and one or more repetitions. LMX characters appear in quotes; `? … ?` describes a condition in words.

Lexical classes follow the rules for [names](#identifiers), [literals](#c-strings), [raw blocks](#raw-quotes) and [comments](#comments). Line endings outside protected forms follow the common [level rules](#levels): a blank physical line completes blocks to the local root and resets the level to 0.

The graph retains every written group. Empty `f()`, `f:` and vertical forms have the same empty body; `f: ()` is `f(())`. The parameters `PREFIX`, `GROUP` and `INDEX` distinguish a square prefix, a standalone group and an index suffix. The rule `expression ::= source_region` uses the same content rules. Single-element wrappers are removed during evaluation under the [Expression rules](LMX_semantics.en.md#expression-structural-grouping); the source graph retains every group.

```ebnf
    program             ::= { empty_line | physical_item }

    // Unicode is accepted. Written line endings are retained, not normalized.
    newline             ::= CRLF | LF | CR
    // CRLF is one line ending. A protected literal's line endings are content.

    physical_item       ::= raw_file_comment_block
                          | block_string_literal
                          | logical_line

    raw_file_comment_block
                        ::= raw_comment_fence(N) trailing_horizontal_space newline
                              raw_block_content("*", N)
                            raw_comment_fence(N) trailing_horizontal_space
                              (newline | EOF)
                            where 3 <= N <= 80

    raw_comment_fence(N)
                        ::= exactly N "*" characters at column 0

    block_string_literal
                        ::= block_string_fence(N) trailing_horizontal_space newline
                              raw_block_content("=", N)
                            block_string_fence(N) trailing_horizontal_space
                              (newline | EOF)
                            where 3 <= N <= 80

    block_string_fence(N)
                        ::= exactly N "=" characters at column 0

    raw_block_content(C, N)
                        ::= ? all characters before the matching closing fence,
                            except the line break that ends the line before it;
                            the closing fence itself is excluded ?

    // The closing fence is a pure column-zero line of exactly N characters C,
    // followed only by optional spaces/tabs and the line or input end.
    // Fences do not nest. Inside the content, a word made entirely of M
    // delimiter characters, M > N, contributes M - 1 characters to the value.
    // Such a longer word stays content; shorter words stay unchanged.

    raw_quoted_literal  ::= quote_run(Q, N) raw_quoted_content(Q, N)
                            quote_run(Q, N)
                            where Q is DOUBLE_QUOTE or SINGLE_QUOTE
                            and 3 <= N <= 80

    quote_run(Q, N)      ::= ? a complete consecutive run of N characters Q ?

    raw_quoted_content(Q, N)
                        ::= { raw_character_other_than(Q)
                            | interior_quote_run(Q, N) }

    raw_character_other_than(Q)
                        ::= ? any character other than the chosen quote Q ?

    interior_quote_run(Q, N)
                        ::= quote_run(Q, M)
                            where M != N

    // DOUBLE_QUOTE is U+0022; SINGLE_QUOTE is U+0027.
    // The entire opening run determines N. Exactly N matching quotes close.
    // An interior run M > N contributes M - 1 quotes and remains content;
    // a shorter run contributes all M quotes. No run is split to find a closer.
    // For text beginning with the chosen quote, use another delimiter.
    // All raw contents admit any character, including code 0.
    // A backslash is ordinary. Internal indentation, blank lines and other
    // source-looking text neither create levels nor close outer Structures.
    // The written spelling is retained alongside the literal's value rules.

    atom_or_value       ::= numeric_literal
                          | ordinary_string_literal
                          | character_literal
                          | raw_quoted_literal
                          | bare_identifier
                          | exact_identifier
                          | symbolic_head

    numeric_literal     ::= ? a numeric spelling under the number rules ?
    ordinary_string_literal
                        ::= ? an ordinary C99 double-quoted literal,
                            including its optional L prefix and escapes ?
    character_literal   ::= ? a C99 single-quoted character constant,
                            including its optional L prefix and escapes ?
    bare_identifier     ::= ? an unquoted identifier under the name rules: a run of
                            bytes outside the parser's forbidden set; a dot inside
                            it is a byte of the word (7.3) ?
    exact_identifier    ::= ? a complete backtick-delimited identifier ?
    symbolic_head       ::= ? a complete symbolic token under the lexical rules ?
    name                ::= bare_identifier | exact_identifier

    // These lexical classes reserve no names.
    // The call target is selected during semantic processing.
    // Adjacent ordinary string literals require a separator and remain
    // distinct fields; combining their values belongs to their consumer.
    // Raw quote runs are recognized as complete runs, before ordinary quotes.

    trailing_horizontal_space
                        ::= { " " | tab }

    horizontal_space    ::= " " | tab

    logical_line        ::= source_level line_content (newline | EOF)

    indentation         ::= { "." | " " | tab }

    source_level        ::= ? the level determined by the source notation ?

    // Canonical leading dots give the level; the leading zone stops before .( and before
    // a dot followed by a digit, which starts a number.
    // In indented notation, the established indentation columns give levels.
    // These are the common structural level rules, not fields in the graph.
    // Protected literal and raw-comment contents produce no outer level events.

    empty_line          ::= trailing_horizontal_space newline
                            BLANK_LINE: complete all blocks to this document's root
                            and reset the source level to 0; emit no field;
                            retain lexical shielding and reject unmatched
                            internal bracket pairs

    line_content        ::= dot_only_marker [ comment_body ]
                          | level_fence [ comment_body ]
                          | comment_body
                          | line_item_sequence [ comment_body ]

    dot_only_marker     ::= empty content after indentation
                            valid only if source_level > 0;
                            may delimit/open an anonymous Structure at that level

    level_fence         ::= ? a run of N "-" characters after the leading zone,
                            where 3 <= N <= 80, with the permitted trailing
                            whitespace, comment and attached Mix markup ?

    // return, end and until use ordinary atom/Frame productions.
    // P0 retains their fields at the written levels; the semantic handler
    // reads them in DATA, CODE or Mix. An explicit end is optional.

    comment_body        ::= "#" ? followed by a space, a tab, the line end
                            or the document end ?
                            ignored_until_newline_or_document_end

    compact_frame       ::= head "(" [ field_list ] ")"

    line_frame          ::= source_level line_item_sequence newline

    line_item_sequence  ::= retained_field_sequence
                            { semicolon_boundary retained_field_sequence }
                            [ semicolon_boundary ]

    retained_field_sequence
                        ::= source_item { field_boundary source_item }
                            [ comma_field_separator ]

    field_boundary      ::= horizontal_space+
                          | comma_field_separator
                          | lexical_token_boundary

    lexical_token_boundary
                        ::= ? a scanner boundary between adjacent tokens,
                            as between 1, + and 2 in the source 1+2 ?

    source_item         ::= [ disable_prefix ] colon_frame_body
                          | bare_atom_body
                          | [ disable_prefix ] structural_value

    disable_prefix      ::= "#" ? written with no space before a Frame head
                            or the opening bracket of an anonymous
                            Structure; the # joins the structure's
                            name (#name, or # for an anonymous
                            Structure) ?

    colon_frame_body    ::= head ":" [ line_fields ]
                            inline tail and following vertical children at
                            N+1 together form the assembled body; zero fields
                            give the same empty Frame-body as name(). A blank
                            physical line completes the entire current block.

    semicolon_boundary  ::= ";"
                            ? close the open short form at this depth;
                            otherwise delimit anonymous Structure segments ?

    // At the current scan depth, semicolon closes an open short form.
    // Otherwise it separates anonymous Structure segments in the surrounding
    // bounded or vertical body. This includes compact_frame bodies and
    // square regions handled by the common parser. Comma separates fields
    // within the current form, including an open short form.
    // Repeated comma/semicolon boundaries retain missing positions under
    // the common separator rule. Repeated spaces alone create no omission.

    head                ::= { prefix_form } head_base
                          | prefix_form { prefix_form }
                          | common_composed_head

    head_base           ::= bare_identifier | exact_identifier | quoted_head
                          | symbolic_head | square_form
                          | bounded_structure
    quoted_head         ::= ordinary_string_literal | raw_quoted_literal
                          | character_literal
    // The parser takes as a head whatever its syntax does not forbid.
    // The translator's grammar is unchanged (1.2).


    prefix_form         ::= square_prefix | attached_square_prefix
                          | at_prefix | attached_at_prefix
    square_prefix       ::= square_form
    attached_square_prefix ::= square_form bounded_structure
    at_prefix           ::= "@"
    attached_at_prefix  ::= "@" bounded_structure
    // Prefixes and their attached groups are retained as written.
    // The base after a prefix may be absent. Each nested region uses
    // the common parser. A bounded head retains its complete group.

    common_composed_head
                        ::= ? a complete retained head with its written
                            prefixes, base and the squares glued to
                            it, as `@` is; path steps stay separate
                            fields (5.7, 6.1) ?

    bare_atom_body      ::= name
                            one ordinary atom with no attached body

    line_fields         ::= short_tail

    short_tail          ::= short_field
                            { short_tail_field_separator short_field }
                            [ "," ]

    short_tail_field_separator
                         ::= horizontal_space+
                          | ","
                          | lexical_token_boundary

    short_field         ::= colon_frame_body
                          | structural_value

    // In ordinary physical short-line form, comma separates fields in the
    // current short form. Semicolon is not a short-tail field separator: it
    // terminates the current short form and exposes the following segment at
    // the surrounding scan depth.
    // Physical newline is not a short-form boundary; after newline, the next
    // source-level event decides whether the open frame receives more fields
    // or is completed by level rules. A blank physical line is a distinct
    // complete boundary that resets the level to 0.
    // The token :: remains one symbol between source fields; it is
    // not two colon_frame_body separators and preserves group boundaries.

    field_list          ::= bounded_item_sequence

    bounded_item_sequence
                         ::= bounded_item { bounded_item_boundary bounded_item }
                             [ bounded_item_boundary ]

    bounded_item_boundary
                         ::= horizontal_space+
                          | comma_field_separator
                          | semicolon_boundary
                          | lexical_token_boundary
                          | newline/source-level composition

    comma_field_separator
                         ::= ","

    bounded_item        ::= colon_frame_body
                          | bare_atom_body
                          | structural_value

    // Inside bounded Structures, short colon-forms may appear inline.
    // Horizontal whitespace separates simple bounded fields only when no
    // short colon-form is open. Inside an open short colon-form it remains
    // the short-tail field separator. Comma is also a short-tail field
    // separator within that form. Semicolon closes the open short form.
    // With no short form open at that depth, semicolon delimits anonymous
    // Structure segments inside the bounded body. compact_frame and
    // bounded_structure bodies follow this same rule.
    // Newline/source-level composition is not a short-form
    // boundary by itself; the following source level determines continuation
    // or closure. Inside a bounded form that continues across a physical
    // newline, the next physical line must remain inside that bounded form:
    // it must be at the corresponding deeper dotted source level or, in
    // relaxed notation, at an indentation column deeper than the line that
    // opened the bounded form. A line whose next source token is the matching
    // RPAREN/RBRACKET is the closing line and may return to the opener level.
    // The matching RPAREN/RBRACKET closes the bounded Structure; if a short
    // form is still open inside it, that short form is completed as part of
    // closing the bounded context.

    bounded_structure   ::= "(" [ field_list | vertical_field_list ] ")"

    source_fragment     ::= P0 source parsed in a local level-0 context

    mix_structure       ::= "{" source_fragment "}"
                            parsed by the same P0 source/token rules in a
                            local level-0 context and stored as a Mix-flagged
                            Structure node

    access_suffix       ::= index_access_suffix | path_step
                            attached to the preceding source item
    index_access_suffix ::= square_form
    path_step           ::= "\" name
                          | "\" square_form
                          | "\" square_form name
    // These productions describe the written form of a path. The parser
    // keeps the backslash as an ordinary sign atom, and spaces around it
    // change nothing; the translator assembles the steps (6.1).
    // `@` before a path addresses its last step: in `@struct\field\field2`
    // the semantic analysis joins the path and takes the address of `field2`.

    square_form         ::= "[" [ field_list | vertical_field_list ] "]"
    // The general parser reads a square region like any bounded region;
    // there is no separate square parser. A colon right after a name or a
    // sign heads a Frame; a colon with no head on its left is an atom, and a
    // number is never a head. What the square Structure means, a head
    // prefix, a group, an index, a slice, an occurrence or a matrix
    // operation, is decided from the graph by the semantic analysis at
    // compilation or interpretation (5.5.1, 5.7).

    depth_modifier      ::= "." bounded_structure
                            ? a field of its own: a Frame headed by "."
                            whose body is the bounded structure ?

    // The immediate .( is one modifier opening, not a level dot or part
    // of a number. Its region uses the same structural parser. The grouper
    // gives the item after it, an operation or a call, the named argument
    // depth.

    source_line         ::= empty_line | physical_item

    vertical_field_list
                         ::= newline source_line { source_line }
                            where each contained source_line follows the same
                            source-level rules as ordinary vertical composition

    structural_value
                         ::= compact_frame
                          | bounded_structure
                          | square_form
                          | item_with_suffixes
                          | depth_modifier
                          | mix_structure
                          | atom_or_value

    item_with_suffixes  ::= preceding_item access_suffix
                            { access_suffix }

    preceding_item      ::= ? the source item immediately before an attached
                            suffix, with its complete groups and prefixes ?

    source_region       ::= line_item_sequence
    // One common parser retains the bounded region and its groups.
    // Source-region labels describe retained fields, not a distinct graph kind.

    expression          ::= source_region
    // A descriptive name for the same Structure considered as an Expression.
    // Round, short, vertical and square forms retain all written fields
    // and nesting. Square regions recursively admit the other forms.
    // Runtime grouping and removal of single-element Expression wrappers
    // are evaluation semantics, not productions or graph rewrites here.
```

<a id="normal-form"></a>
### 8.2 Structural result

In the following schema, `Structure(...)` and `Frame(...)` describe the parse result. A Frame retains its head and its body. How the body was completed — a semicolon, a matching bracket, a level decrease, a marker, a blank line or the end of input — is a spelling and is not retained.

A comma separates fields. A semicolon closes a short form at its depth or, with no such form open, delimits anonymous Structures. These boundaries govern graph construction; method execution and expression evaluation are described by semantics.

```ebnf
    SourceFile
        ::= RootBlock

    RootBlock
        ::= Block(0)

    Block(K)
        ::= Structure({ BlockElement(K) })

    BlockElement(K)
        ::= FrameElement(K)
         |  AtomElement(K)
         |  BoundedStructure
         |  AnonymousStructure(K)
         |  ComposedForm
         |  MixStructure

    FrameElement(K)
        ::= Frame(Head, BodyStructure)

    Head
        ::= BareIdentifier
         |  ExactIdentifier
         |  SymbolicHead
         |  CompactDottedHead
         |  RetainedComposedHeadForm

    BodyStructure
        ::= Structure({ BlockElement(current) })

    AtomElement(K)
        ::= NumericLiteral
         |  StringLiteral
         |  CharacterLiteral
         |  BareIdentifier
         |  ExactIdentifier
         |  OperatorToken

    BoundedStructure
        ::= Structure({ BlockElement(bounded) },
                      RPAREN_BOUNDED | RBRACKET_BOUNDED)

    AnonymousStructure(K)
        ::= Structure({ BlockElement(K + 1) })

    ComposedForm
        ::= RetainedPrefixesAndBase
         |  RetainedItemWithSuffixes
         |  RetainedSquareOperation
         |  RetainedModifiedForm

    MixStructure
        ::= Structure(LocalRootBlock, MIX_BRACES)

    // Written end/return/until remain ordinary fields at their source levels.
    // Semantic interpretation uses their original occurrences at those levels.
    // All Structures and literal spellings remain as written; evaluating
    // an Expression later does not modify this grammatical result.
```

### Reading further

[Semantics](LMX_semantics.en.md) describes values, methods, execution and ownership; the [guide](LMX_semantics_guide.en.md) shows them in complete examples. The source specification is in the [canonical grammar](https://github.com/michael0xf/lmx/blob/main/docs/spec/LMX_grammar.en.md). Further details: [square-form parsing](../docs/spec/BRACKET_SUBPARSER.en.md), [type declarations](../docs/spec/TYPE_DECLARATION_FORMS.md), [Array storage](../docs/spec/ARRAY_STORAGE.en.md) and [Expression grouping](../docs/spec/EXPRESSION_ALGORITHM.md).
