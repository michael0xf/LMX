# Lingvamyxa (LMX) grammar

<a id="scope"></a>
Lingvamyxa (LMX) uses one notation for data, executable programs, type descriptions and marked-up text. Its basic unit is a **Structure**: an ordered collection of fields. A field may be a name, a number, text or another Structure. This is enough to describe records, trees, configurations, messages and tables.

The **pure graph** is the grammatical representation of the written Structures and their links. Parsing preserves field order, nesting and the boundaries of source forms. The graph can contain any grammatically valid data, including repeated names, literals and Structures.

The entire grammar describes Structures. For example, `f(1)` is a Structure with head `f` and one atom, `1`, in its body. The parser does not mark it as a call or declaration. Treating that Structure as executable code—the CODE role—is described in [semantics](LMX_semantics.en.md#data-code-roles). In other contexts it remains data even while the program is running.

## One notation for data and marks

The same notation can present a hierarchy and a table together. Here `meta` describes the report, `columns` describes five table fields, and `rows` supplies their values in order.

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

Marks can overlap: `{end: blue}` ends the `blue` range while retaining the others. Marks inside a string literal form separate markup and remain in its text. The [Mix section](#mix) explains their placement and boundaries.

## Contents

1. [Structures and elementary values](#structure)
2. [Writing structures](#source-forms)
3. [Expressions](#expression)
4. [Composite heads](#paths)
5. [Square regions and modifiers](#array-rank-and-values)
6. [Paths and assignment notation](#field-paths-and-updates)
7. [Structural grammar reference](#grammar-reference)

The [semantics](LMX_semantics.en.md) explains execution and the [guide](LMX_semantics_guide.en.md) develops complete programs. Here the progression is from the visible source to the structure it describes.

<a id="structure"></a>
## 1. Structures and elementary values

### 1.1 Fields, Structures and Frames

A Structure keeps its fields in order. A field can contain another Structure, so the same rule describes both a short record and a large tree. For a Structure written inside another, the enclosing Structure is its **parent**.

Each field position is a separate **occurrence**, even when its name or value is repeated. Anonymous fields also have their own positions. A **primitive value**, such as a number, ends the nesting: it does not itself consist of fields.

A **Frame** is a form with a **head** and a **body**, which is a Structure of fields. In `print(1 2 3)`, `print` is the head and the body contains three fields. The head is stored separately from the body fields.

The same forms can describe a model, expression, query or configuration. Parsing preserves their structure independently of their later use. See [the retained Structure](#graph-records-and-execution) for details.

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

Case, Unicode, spaces and line breaks remain as written. A backslash inside the name is an ordinary character. The closing backtick is required; the character with code 0 is not allowed in a name.

The structural grammar has no reserved names: `node` is parsed in the same way as `field`. Semantics determines a name's meaning during execution; this section determines its spelling and boundaries.

<a id="numbers"></a>
### 1.3 Numbers

Numeric literals use the ANSI C/C99 model: decimal, octal and hexadecimal integers; decimal and hexadecimal floating constants; and the corresponding suffixes and exponents.

```lmx
0 123 0123 0x7B 123u 123UL 123ll 0xffULL
1.0 .5 1. 1e9 1.25e-3 1.0f 1.0L 0x1.8p+2 0x1p-4
```

Whitespace separates neighboring numeric fields. Operator characters remain part of the common token stream: `1+2` contains two numbers and `+`. Numeric-looking text enclosed in backticks is an exact name.

One boundary deserves attention when reading compact expressions. The immediate pair `.(` starts an [operation modifier](#operation-depth) before its dot can become part of a number. Thus `1.(2)+3` begins with number `1`, while `1.+2` begins with number `1.`. The ordinary decimals `1.5`, `.5` and `1.` remain valid.

### 1.4 Text and character values

LMX provides quoted literals for short text and raw forms for text that should keep its contents without escapes. Every literal is one atom, even when its source occupies several lines. Lines inside a protected literal do not create levels or close an outer Structure.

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

A closing ordinary quote must be followed by a field boundary. Adjacent ordinary string literals are separated by a space and remain distinct fields. Only their consumer can combine them:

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

A larger raw passage is enclosed by two pure lines containing the same number N of `=` characters, where 3 ≤ N ≤ 80. Both fences start at column zero; only spaces or tabs may follow the characters. The fence lines are excluded from the value:

```lmx
===
line one
line two
===
```

The text may contain any characters, including the character with code 0. A word of M delimiter characters, where M > N, loses one character, leaving M − 1. For example, with N = 3:

```lmx
===
====
=====
===
```

The value contains the lines `===` and `====`. A closing fence is required; fences do not nest.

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

A colon form at source level N opens an implicit body at N + 1. A newline alone does not finish it. The next visible level, delimiter or completion event determines whether the body continues. If vertical children follow an existing inline tail, their down/up transition preserves a new Structure field; it does not flatten their tokens into that tail. The level rules below explain the boundary.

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
An empty `f:` and an explicitly empty vertical body have the same empty Frame as `f()`. A body containing `()` has one field and remains different:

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

A sequence of fields can be written with spaces or commas: `f(a b)` and `f(a, b)`. A form using `:=` opens a short right-side form. In `f(a := 1; b := 2)`, the semicolon closes it before `b := 2`; a comma would leave it open.

Separators inside a nested region belong to that region. One trailing separator is allowed, including at file root. Repeated separators such as `a,,c`, `a;;c`, `a,;c` and `a;,c` preserve a skipped position; a leading separator can skip the first. Positions are retained: a later field does not move into the skipped position.

<a id="levels"></a>
### 2.4 One tree, two vertical notations

A **source level** is depth in the tree being written. Vertical composition has one source-level tree model and two surface notations.

In dotted notation, leading dots set the level; spaces and tabs between them do not change it. In indented notation, each new, deeper indentation opens one level regardless of the number of spaces. A dedent returns to one of the established levels. Dotted delimiters can also be used with indented notation.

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
| Decrease by more than one | Requires an admitted completion marker |
| Blank physical line | Complete all open short/vertical forms to this document's root |

A scalar does not become a named head merely because a deeper line follows it; the increase opens an anonymous Structure field. A one-level cut closes the preceding block without a separate closing word. The next item is then read normally at its own level.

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

Here the marker at level 1 completes the empty `twice` Frame. The following level 2 opens an anonymous sibling under `r`, containing `3`. The marker keeps `twice` and the following anonymous section as separate fields.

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

The body has four fields: `a`, `b`, an anonymous Structure containing `c`, and the separate field `d`. The deeper line is a real structural increase, not merely visual continuation. A dot after relaxed indentation spaces is an ordinary `.` atom; dots in the canonical leading zone give levels. An immediate `.(` is recognized first as a modifier.

Empty `()` is a bounded Structure. `(): value` instead has the distinct head `()` and a body containing `value`, just as `[]: value` has a symbolic head. A nonempty bounded group can also be a complete head before a colon, as in `(Model): p`; the group is retained as the complete head.

A closing bracket without an opener is an error. A bracket inside Mix cannot close an outer pair: `x: a {)} b` is invalid. Protected literal and raw-comment contents do not supply structural brackets. The [blank-line rule](#blank-line-boundary) also applies inside a bounded form and reports a missing internal closer at that boundary.

A square region can stand alone, precede a head or follow another item. Parsing preserves its position and attachment. These forms are described under [composite heads](#paths) and [square regions](#array-rank-and-values).

<a id="trailers"></a>
### 2.6 Trailers: completing Structures

A **trailer** is a boundary that completes an open Structure. It can be a character, a line or the end-of-input event; a separate closing word is not always needed. The trailer is retained separately from the body's fields.

| Boundary | What it completes |
|---|---|
| `;` with an open short form | That short form at the current depth |
| A matching `)` or `]` | Its bounded region and any short forms open within it |
| A one-level decrease in source level | The current vertical block |
| A level marker or `---` fence | The open tail down to the marker's level |
| `end: head` | The open Structure with the specified head |
| A terminal form at the opening head's level | The body whose final field is that form |
| A blank physical line | All blocks down to the document root, resetting the level to 0 |
| End of input, EOF | Remaining forms that need no matching closing bracket |

An ordinary newline merely moves reading to the next line. That line's level and the open forms determine its nesting. A blank physical line creates a distinct, complete boundary, described [below](#blank-line-boundary).

<a id="markers"></a>
#### 2.6.1 Level markers and fences

A line containing only level dots, optionally followed by a comment, marks its own level K. If children at K + 1 follow, it opens an anonymous Structure at K. Otherwise it separates or closes a section. One marker can complete the preceding anonymous section and begin the next.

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

The indented fences delimit two anonymous child sections within `match`. The final fence is at level 0 and completes `match` as a whole. The fence's depth therefore determines the boundary: `---` inside a block and `---` at the root make different transitions.

An anonymous section ends at another marker at K, an ordinary item at K − 1, an appropriate named or terminal trailer, a blank line or EOF. A blank line closes to the document root without opening the next anonymous sibling at K.

<a id="close"></a>
#### 2.6.2 Closing by head

The trailer `end: head` closes the open Structure headed by `head`. Its head is repeated literally after the colon:

```lmx
D:
    Point:
        Inner:
            int: x 4
    end: Point
    int: y 2
```

`end: Point` completes the open tail down to `Point`, after which the field `int: y 2` continues the body of `D`. A one-level decrease needs no such trailer; here it explicitly completes several nested forms.

The target above is the head `Point`. The Structure `dataset: harvest` is closed by `end: dataset`, while `[]: matrix` is closed by `end: []`. Body fields do not participate in target selection. The head's spelling is retained, including an exact name's enclosing backticks. Bare `end` and the sequence `end head` do not form a trailer.

```lmx
[]: matrix
    1 2
    3 4
end: []
```

When Structures with the same head are open at different levels, the closing line's level distinguishes them. A parent-level close selects the parent Structure and cuts its open tail; an inner close selects the inner Structure. An ambiguous target, a target outside the open chain or an inappropriate level is a boundary error.

A named trailer does not replace a matching bracket. `Name :: description` contains no Frame headed by `Name`, so this notation alone opens no `end: Name` target. An explicitly nested Frame retains its own closing rules.

#### 2.6.3 Terminal forms

A body can end with a terminal form at its opening head's level. For example, the final `return` below is at the level of `square`:

```lmx
SquareData:
    int: x
    return: int
    square:
    return: x * x
```

That form becomes the final field in the body of `square` and completes it. A `return` written deeper inside the body does not create this outer trailer. `until: condition` can occupy the corresponding completion position. Their behavior is described in the semantics sections on [return](LMX_semantics.en.md#return-in-data) and [control flow](LMX_semantics.en.md#branches).

Ordinary Structure completion by a level decrease, fence, blank line or EOF adds no terminal field to its body.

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

A blank line adds no graph field. Leading and repeated blank lines leave the level at 0. A later line with the old indentation is read relative to the new root; it does not continue the closed Structure. A single newline between two nonempty lines, or a single final newline at the end of a file, does not by itself form a blank line.

Blankness is determined from physical source before comments are removed. A line containing `#`, level dots or other text is not blank. Inside an exact identifier, raw text or a raw comment, blank lines remain contents and do not close outer blocks. The string literal `""` is also contents: one field with empty text.

Complete block closure does not supply missing `)` or `]` characters: an unmatched bracket pair is an error at that boundary. Inside Mix, a blank line closes blocks to the local Mix root and resets its level to 0; the outer wrapper still needs its `}`. Pending markup is attached to the current document before the reset and cannot move into the next block.

<a id="comments"></a>
### 2.7 Comments and disabled source

`#` starts a comment through the physical line end or current document end, whichever comes first. The preceding source is parsed normally. Comments remain in the retained graph for source printing.

```lmx
print: count # current count
# a comment-only line is not a blank line
```

`%` after indentation disables an item and its vertical body while retaining them in the graph. Space after `%` is optional. The disabled fragment must remain grammatically valid: levels, brackets and literals follow the ordinary rules.

A pure column-zero line of N asterisks, where 3 ≤ N ≤ 80, opens a raw file comment; an equally long pure line closes it. Only trailing spaces or tabs are allowed on those fences. Inside, any characters are allowed, including the character with code 0; brackets and indentation remain text. A word of M asterisks, where M > N, loses one character: M − 1 remain, and the word stays content. Shorter runs are kept in full. Fences do not nest; a closing fence is required.

Within a Mix document, the closing `}` ends a line comment. Consequently `{#)}` is valid: the `)` is comment text and `}` closes the local document.

<a id="mix"></a>
### 2.8 Mix markup

#### 2.8.1 Local source and attachment

Mix adds marks alongside ordinary fields. Levels inside braces begin at zero regardless of the opening brace’s position. Quotes, comments and nested forms follow the common rules.

Each `{...}` form is parsed as a separate document. In `{end: blue}`, the parser retains a separate Structure headed by `end` with the field `blue`. Mix semantics then connects such documents into markup and uses `blue` as the range's closing value.

```lmx
item: {color: red} value
item: value {color: red}
{color: red}    item: value
```

Inline and trailing marks belong to the current field sequence. A leading mark is placed before the ordinary item at that item's level. In relaxed notation its prefix width may occupy part of the indentation; in dotted notation the dots still determine the level.

Marks on separate, unindented lines belong to the next ordinary item. If a blank line or the document end comes first, they remain in the current block. Indented standalone Mix lines follow the ordinary levels.

Braces are parsed source. Malformed marks outside strings are errors, and a delimiter inside a mark cannot match an outer opener. Internal line endings do not become outer level events. A blank line completes the current local block without closing the Mix wrapper or the enclosing outer form. A protected `}` inside a literal is content.

<a id="mix-overlay"></a>
#### 2.8.2 Intersecting intervals

`{color: red}` opens a mark with head `color` and value `red`, which can later be used to close it. This is its **closing value**. `{end}` closes the latest active explicit mark; `{end: red}` closes the latest active mark with value `red`, regardless of its head.

```lmx
{color: red}
{color: green}
text
{end: red}
{end: green}
```

Closing `red` leaves `green` active, so the intervals intersect. Repeated closing values are selected latest-first. The markup preserves the full chain of overlapping intervals. Their display and the handling of an unfinished interval are described in [Mix semantics](LMX_semantics.en.md#mix). The form `{end}` is bounded by its own braces and is distinct from an outer `end: head` trailer.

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

An **Expression** consists of ordinary LMX fields: names, literals, operator symbols and nested Structures. It is an LMX Structure with all the properties of a Structure. For example, `1 + 2` retains three fields: `1`, `+` and `2`.

This chapter introduces Expression notation before the semantic section [“Expressions and operations”](LMX_semantics.en.md#assignment-inside-expression). Within an evaluated expression, parenthesized, short and block forms are fully equivalent: they establish grouping. Square brackets retain array operations in the same structural LMX form; the other forms are recursively allowed inside them. The parser retains the nesting and boundaries of all four forms.

<a id="no-inference"></a>
### 3.1 Fields and nested forms

Neighboring fields and a nested Structure have distinct spellings:

```lmx
b: merge A C
b: merge(@A @C)
```

In the first line, the body of `b` contains three neighboring atoms: `merge`, `A` and `C`. In the second it contains a Frame headed by `merge`, with two body fields. Parentheses establish which body owns those fields. A colon or vertical form can express the same nesting.

Group boundaries are retained as well. In `f(copy(@A))`, the body of `f` directly contains the `copy` Frame; in `f((copy(@A)))`, it contains an anonymous group holding that Frame. The group's parentheses are part of the written structure.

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

Composite symbols `:=`, `.:`, `**`, `::`, `->` and compound assignments are read whole. For example, `::` does not split into two colons opening nested bodies. The exception for two slice separators belongs specifically to the [square index context](#array-slices).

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

`linear(2 + 3 * 4)` is a Frame with head `linear` and an ordinary sequence of body fields. `P times 3` consists of the names `P` and `times` and the number `3`. These names introduce no separate grammar mode: their spelling, parentheses and nesting follow the rules already described. Their meanings are covered in the semantics sections on [`linear`](LMX_semantics.en.md#expression-notation) and [sequence operations](LMX_semantics.en.md#functional-receivers).

<a id="conditional-slice-grammar"></a>
### 3.5 The `?` and `:` form

A question mark and a colon belong to one conditional form:

```lmx
condition ? first() : second()
```

At the current structural level, the colon matches the nearest question mark that is still awaiting it. This colon therefore separates the two conditional parts rather than a Frame's head and body. Nested groups, complete Frames, Mix and protected literals have their own boundaries; a character inside them does not close an outer pair.

The same rule applies inside square brackets: in `values[flag ? 1 : 2:6]`, the first colon completes the conditional part and the second separates slice fields. Further slice forms appear [below](#array-slices).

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

In `@(N)Lib\T`, the group `(N)` belongs to the `@` prefix and is followed by the path `Lib\T`. `[](2)@(3)` retains two prefixes with their own groups and no separate base after them. The contents follow the same rules as an ordinary group and can include expressions and nested forms.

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

The first group contains three fields, the second is empty and the third contains one atom, `arr2`. Nested forms inside square brackets follow the common rules for levels, literals and separators. The graph retains both the contents and their written form.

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

One or two colons at the current level separate the fields of slice notation: start, stop and step. Any of these fields can be omitted:

```lmx
values[lo():hi():step()]
values[::2]
values[::-1]
values[flag ? 1 : 2:6]
values[(flag ? 1 : 2):6]
```

Every present field retains its expression. `values[::2]` has two omissions before `2`; `values[0::2]` has an explicit `0` in the first position and one omission in the second. An empty group, as in `a[()]`, is a written field.

A colon first matches a pending `?` in the same region. At the current index-suffix level, `::` is two slice separators; inside a nested ordinary group it remains one operator token. `:=` and `.:` stay whole in both contexts.

<a id="operation-depth"></a>
### 5.6 An attached modifier

A modifier is written as `.(expression)` immediately before an operator symbol or Frame head:

```lmx
a .(d + 1)+ b
a .(2)[*] b
.(d)myFunc(A, B)
```

The parentheses contain an ordinary source form. The parser retains its boundaries and its attachment to the following item. An immediate `.(` is recognized before its dot can become part of a number or level notation. Inside a literal, comment or exact name, these characters remain contents.

The modifier's meaning as operation depth and its Array-processing rules are described in the [section on operation depth](LMX_semantics.en.md#operation-depth).

### 5.7 Compact square operations

The form `[op …]` begins with an operator symbol immediately after its opening bracket. Recognition uses the whole compact form, rather than just one initial symbol. A space in `[ op]` leaves an ordinary square group.

| Source | What follows the operator symbol |
|---|---|
| `A [*] B` | Nothing |
| `A [* -> 1 0] B` | The output part `-> 1 0` |
| `A [* ()] B` | An explicit empty group |
| `A [* 1:0] B` | The pair `1:0` |
| `A [+ 1:0; reduce := min] B` | A pair and the setting field `reduce := min` |
| `A [/ 0=0] B` | The pair `0=0` |
| `[+ 1:] A` | A pair with its right part omitted |

An empty group `()` and an absent group are retained separately. An output part `->` or setting field does not supply an empty group in place of an absent one. Nested expressions and options follow the same notation rules.

Exact `` `[* 1:0]` `` is one identifier, including its backticks; its square characters create no separate region. The behavior of compact square operations is described in the [section on square operations](LMX_semantics.en.md#whole-indexed-square-operations).

<a id="field-paths-and-updates"></a>
## 6. Paths and assignment notation

### 6.1 Path steps

A backslash separates each successive step in a path. It can be followed by a name, a square region, or a square region together with a name:

```lmx
result\harvest
struct\struct2\field
struct[i]\[j]
s\[2]field
s\[myIndex()]field
```

In the last two lines, the square region and the following name `field` belong to one path step. The brackets can contain a complete source form, so `myIndex()` is retained as a Frame. For a later operation, this is occurrence-selection notation; lookup, numbering and index-type rules are explained in the [semantics of paths](LMX_semantics.en.md#graph-field-occurrences).

Adjacent square suffixes and backslash-separated steps have different boundaries: `s[i][j]` and `s[i]\[j]` are retained differently in the graph. The prefix forms `@x` and `\x` also differ from the path `x\field` in their position relative to the name.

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

The first two lines have a separately bounded group on each side. In the remaining examples, the square regions belong to the item on the left of `:=` or `.:`. Colons inside these regions separate slice fields, while the outer operator stays one token. Value-evaluation order, writes to locations and slice broadcasting are explained under [group assignment](LMX_semantics.en.md#group-assign) and [Array operations](LMX_semantics.en.md#array-operations).

<a id="grammar-reference"></a>
## 7. Structural grammar reference

<a id="positions"></a>
### 7.1 Unicode and line endings

Unicode is accepted. CRLF is not normalized; both LF and CRLF are accepted.

<a id="automaton"></a>
### 7.2 Common nesting rules

Parentheses, square brackets and braces use the same rules for atoms, separators and levels. Each bracketed region ends with its matching bracket; the enclosing Structure then continues.

Inside literals and raw comments, brackets and markup signs are contents. A blank line closes blocks only outside such contents, as described in the [trailer rules](#blank-line-boundary).

The document end completes short and vertical forms. Open brackets, quotes, and paired text or comment fences must still be closed.

<a id="graph-records-and-execution"></a>
#### 7.2.1 The retained result

Parsing retains field order, nesting, heads, written boundaries, comments and Mix markup. This representation can be used to reconstruct the source form.

This also applies to terminal primitive data. For example, `int: value 5` retains the name `value`, the description `int` and the number `5`, although their representation can be more compact than an ordinary nested Structure. `int: value other` retains its full structural form. The compact representation is described under [value representation](LMX_semantics.en.md#type-reference-layout).

<a id="foreign"></a>
### 7.3 Compact heads with dots

In heads beginning with `c.` or `py.`, internal dots remain within one token. That token continues until horizontal whitespace, newline, `,`, `;`, `(`, `)`, `:`, comment start or item end:

```lmx
c.sqrt(9)
py.math.sqrt(9)
```

The first head is `c.sqrt`, the second is `py.math.sqrt`; each has one body containing the atom `9`. The dots remain part of the complete head. Brackets following it use the ordinary Frame and suffix rules.

Exact `` `py.abs` `` is an ordinary exact identifier, including its backticks. Its dot belongs to the protected token. The use of `c.` and `py.` heads for external environments is explained in the semantics of [C](LMX_semantics.en.md#c-boundary) and [Python](LMX_semantics.en.md#python-gateway).

<a id="ebnf"></a>
### 7.4 Summary of source forms

#### 7.4.1 Written forms

| Form | Example | What it describes |
|---|---|---|
| Atom | `name`, `5`, `"text"` | One field |
| Frame | `f(a b)`, `f: a b` | Head `f` and a body with fields `a`, `b` |
| Anonymous group | `(a b)`, `[a b]` | One field containing two nested fields |
| Composite head | `[][3]int: matrix` | The entire head stands before the colon |
| Suffix | `values[i]` | A square region attached to `values` |
| Mix | `{color: red}` | A separate markup document |

Vertical notation describes the same Structure through [nesting levels](#levels). The full formal notation is given in the [canonical grammar](https://github.com/michael0xf/LMX/blob/main/docs/spec/LMX_grammar.en.md#ebnf).

<a id="normal-form"></a>
#### 7.4.2 Structural boundaries

The head, body fields and trailer are distinguished by position. A nested group occupies one field; an absent field and an empty group are different. A comma separates fields, while `;` closes a short form or creates a boundary between anonymous Structures under the [separator rule](#separators). These distinctions remain regardless of how the data will be used.

<a id="fixtures"></a>
### 7.5 Reading protected boundaries

The following examples combine the literal rules. In this example with N = 3, parentheses and `#` within raw text are contents; a four-quote run contributes three quotes without closing the literal:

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

The [factory example](LMX_semantics_guide.en.md#factory-result) also shows block ownership: `Product`, `Factory` and `Demo` remain three root Structures separated by blank lines. Replacing each such boundary with a `---` fence at level 0 preserves the tree.

### Reading further

[Semantics](LMX_semantics.en.md) develops values, methods, execution and ownership. The [guide](LMX_semantics_guide.en.md) connects those rules through complete examples. The [canonical grammar](https://github.com/michael0xf/lmx/blob/main/docs/spec/LMX_grammar.en.md) contains the source specification; [square parsing](../docs/spec/BRACKET_SUBPARSER.en.md), [type declarations](../docs/spec/TYPE_DECLARATION_FORMS.md), [Array storage](../docs/spec/ARRAY_STORAGE.en.md) and [expression grouping](../docs/spec/EXPRESSION_ALGORITHM.md) give the specialised contracts referenced here.
