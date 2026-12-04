# Lingvamyxa (LMX) grammar

<a id="scope"></a>
Lingvamyxa (LMX) uses one notation for data, executable programs, type descriptions and marked-up text. Its basic unit is a **Structure**: an ordered collection of fields. A field may be a name, a number, text or another Structure. This is enough to describe records, trees, configurations, messages and tables.

Syntax builds data; a **method**, the operation that consumes a written form, gives it meaning. The **pure graph** is the grammatical representation of the written Structures and their links. Building it checks syntax and preserves any grammatically valid data.

Semantic rules apply to the data and code involved in compiling and executing selected calls. A Structure used as a call's data context undergoes the corresponding checks. Other data remain in the graph independently of those checks.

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
end: harvest
```

The table consumer groups cells by the declared column count. Alignment is visual: extra spaces do not create empty cells, and a missing cell must be expressed explicitly. The anonymous group `(serial "id")` combines two description fields into one field of the `columns` Structure.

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
end: harvest
{end: system}
```

Marks can overlap: `{end: blue}` closes the active mark with value `blue` without discarding other active marks. A renderer can show the latest value while retaining the full chain. Marks inside a string have their own context and leave the string text intact. The [Mix section](#mix) explains their placement and closing rules.

## Contents

1. [Structures and elementary values](#structure)
2. [Writing structures](#source-forms)
3. [Methods and expressions](#methods-and-expressions)
4. [Addresses and type descriptions](#paths)
5. [Arrays and indexing](#array-rank-and-values)
6. [Field paths and updates](#field-paths-and-updates)
7. [Structural grammar reference](#grammar-reference)

The [semantics](LMX_semantics.en.md) explains execution and the [guide](LMX_semantics_guide.en.md) develops complete programs. Here the progression is from the visible source to the structure it describes.

<a id="structure"></a>
## 1. Structures and elementary values

### 1.1 Fields, Structures and Frames

A Structure keeps its fields in order. A field can itself contain a Structure, so the same rule describes both a short record and a large tree. For a Structure written inside another, the enclosing Structure is its **parent**. A reference to an existing Structure preserves that target's original parent.

Each field position is a separate **occurrence**, even when its name or value is repeated. Anonymous fields also have their own positions. A **primitive value**, such as a number, ends this nesting. An **Array** is an indexed collection whose elements occupy one flat storage. The receiving method determines how to use the contents of Structures and Arrays.

A **Frame** is a Structure with a **head** and one argument Structure, its **body**. The head identifies what will consume the body. In `print(1 2 3)`, `print` is the head and the body contains three fields. The head is stored separately from the body fields.

A Structure is data. It may describe code, a call, a model, an expression, a query or a configuration. Its written shape alone does not execute it. This separation lets a program inspect and modify the same Structures that methods later interpret. The [parser reference](#graph-records-and-execution) explains how the full written graph is retained.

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

The name is the complete **token**: the written byte sequence, including both enclosing backticks. A doubled internal backtick also retains both bytes. Thus bare `x` and exact `` `x` `` are different names. Two backticks alone form a two-byte name. The scanner preserves case, Unicode spelling, spaces, indentation, line breaks and backslashes inside an exact token. A backslash introduces no escape, and the contents are not parsed again. An unfinished token or a zero byte, NUL, inside it is an error.

This equality rule applies to field names, formal parameters, named actuals, method references and closing targets. Bare `node` has a reserved contextual meaning; exact `` `node` `` is a different ordinary key.

Some methods also accept a name supplied as a string. **NAME** is the role of an argument that the method uses as a name. Where a string is allowed, its value supplies the key: for example, `"field"` supplies the five bytes `field`, without quotation marks. A computed name follows the same method's rules. Even a path-looking string supplies one key.

An empty string, where allowed, supplies a present zero-length name; an absent name is a different case. NUL inside a name is rejected when the string is consumed as NAME. In an ordinary value position the string remains text. Names, addresses and repeated occurrences are developed under [field paths](#field-paths-and-updates).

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

Double-quoted strings and single-quoted character constants follow C99, including `L"..."`, `L'...'`, escapes and physical-line splicing.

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

After a closing ordinary quote, a field boundary is required: horizontal space, newline, comma, semicolon, `(`, `)` or item end. Otherwise the source is missing a separator. Adjacent string literals remain separate fields; they are not implicitly concatenated as in C.

<a id="raw-quotes"></a>
#### 1.4.2 Triple quotes

Three double quotes or three single quotes open raw text. A run of exactly three matching quotes closes it. One or two matching quotes are content; a run of four or more stays inside the literal and contributes one fewer quote to the value. The other quote character is always ordinary content.

```lmx
text: """line one
line two # not a comment
line three: not a Frame"""
```

Backslashes do not escape, and no C escapes, line splicing or implicit concatenation occur. Newlines, NUL, brackets and comment-looking text can be included because the value carries its length. After closure, the next field may follow space, newline, `,`, `;`, `(`, `)`, `[` or `]`, or the item may end.

The parser retains the written delimiters and contents. Quote-run shortening and value-newline normalization happen when the value is decoded. A multiline literal still needs the ordinary child level when placed in a vertical body; its internal lines are not a separate block.

<a id="block-text"></a>
#### 1.4.3 Block text and encodings

For a larger raw passage, use a pure line of 3–80 equals signs at column zero. A line with exactly the same number closes it:

```lmx
===
line one
line two
===
```

Only trailing spaces or tabs may follow a fence. Indentation, a title or a comment would make it a different line. Fences do not nest: a different-length run inside is content. The fence lines are excluded from the value, and a missing closing fence is an error.

Block text preserves raw length-bearing contents, including NUL. Backslashes have no escape meaning and quote runs are not shortened. Interline value breaks are preserved after newline normalization. The fence does not change the current source level; it supplies its one value to the current body, including an open short Frame.

Encoding is specified separately: `utf8`, `utf16`, `utf32` and text-unit width markers are supplied as ordinary data or methods. The receiving method validates or converts the raw value's bytes; the literal notation keeps the common rules.

<a id="source-forms"></a>
## 2. Writing structures

The **structural parser**, called **P0**, reads these atoms and their boundaries into the written tree. It uses one set of rules for every head. Compact calls, colon forms, bounded groups and vertical bodies are different ways of expressing that tree.

<a id="frames"></a>
### 2.1 Compact, short and vertical forms

A compact Frame bounds its body with parentheses. A short Frame puts the body after a colon. A vertical Frame places its fields one level deeper, using indentation or leading dots.

```lmx
f(a b c)
f: a b c
f:
    a
    b
    c
```

Each example gives `f` the same three ordered fields. Commas can separate those fields explicitly: `f(a, b, c)`. The colon creates a head-and-body form. `if:`, `int:`, `[]:` and user-defined heads share this structural rule; the method later determines what their fields mean. For example, `outerLoop:` is an ordinary Frame with the head `outerLoop`.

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

An empty opening-line tail can receive a nonempty vertical body. Bare `f`, without a colon or attached body, remains an atom in P0; the parser does not turn it into a call by looking up its name. Parentheses do not by themselves choose execution either. The ordinary receiving role determines whether the resulting form is data or a call.

Headless atoms, expressions and empty groups are valid fields of a body. A consumer can interpret those fields, but it cannot retroactively remove their written boundaries. An empty group is a present value; it is not a missing argument.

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

In both cases the parenthesized region contains two anonymous Structures, `(1)` and `(2)`. In the second line that region is the body of `f`. The same segmentation applies in vertical bodies and square regions handled by the common parser. In a typed multidimensional initializer, these Structures supply rows, as described under [Arrays](#array-rank-and-values).

A flat sequence of positional arguments can be written with spaces or commas: `f(a b)` and `f(a, b)`. A named actual written with `:=` opens a short right-side form. In `f(a := 1; b := 2)`, the semicolon closes that form before the next assignment; a comma would leave it open.

Separators inside a nested region belong to that region. One trailing separator is allowed, including at file root. Repeated separators such as `a,,c`, `a;;c`, `a,;c` and `a;,c` preserve a skipped position; a leading separator can skip the first. When the form is used for a call, its method accepts the skip only where the corresponding input has an allowed default. Other arguments do not shift into the missing position.

<a id="levels"></a>
### 2.4 One tree, two vertical notations

A **source level** is depth in the tree being written. It is independent of execution profiles. Vertical composition has one source-level tree model and two surface notations.

In canonical notation, count dots in the leading zone; spaces and tabs do not change the level. In relaxed notation, an indentation stack maps columns to the same levels. The first deeper column opens exactly one next level, however many spaces were added. A dedent returns to a known column. Dotted delimiters remain available in relaxed notation.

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

Both forms put `x` and `y` in the body of `Point`. One physical line can contain several nested Frames, and one Frame can occupy several lines. In the table below, K is the current level, K + 1 is its immediate child level, and K − 1 is its parent level.

| Next level or event | Effect |
|---|---|
| K → K + 1 | Open a Structure field under the current parent |
| K → K | Continue with a sibling, subject to the open short or bounded context |
| K → K − 1 | Complete the current vertical Structure |
| Increase by more than one | Invalid jump |
| Decrease by more than one | Requires an admitted completion marker |
| Blank physical line | Complete all open short/vertical forms to this document's root |

A scalar does not become a named head merely because a deeper line follows it; the increase opens an anonymous Structure field. A one-level cut closes the preceding block without requiring a special closing method. The next item is then read normally at its own level.

After a newline, the level counter returns to the level of the physical line that ended, not to the deepest inline head on it. Extra colons do not allow a jump over a visible level on the next line.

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

Here the marker at level 1 completes the empty `twice` Frame. The following level 2 opens an anonymous sibling under `r`, containing `3`. The parser does not move that field into `twice` to satisfy an expected argument count.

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

Empty `()` is a bounded Structure. `(): value` instead has the distinct head `()` and a body containing `value`, just as `[]: value` has a symbolic head. A nonempty bounded group can also be a complete head before a colon, as in `(Model): p`; its method decides whether that head is admissible.

A closing bracket without an opener is an error. A bracket inside Mix cannot close an outer pair: `x: a {)} b` is invalid. Protected literal and raw-comment contents do not supply structural brackets. The [blank-line rule](#blank-line-boundary) also applies inside a bounded form and reports a missing internal closer at that boundary.

Square regions can supply an Array value, an initializer, a type axis, an index or an operation. P0 retains their written forms. When those forms participate in a call, the receiving role and written position select the contract before its effects. A failed index never becomes a type description as a fallback. Their detailed forms follow under [types](#paths) and [Arrays](#array-rank-and-values).

<a id="markers"></a>
### 2.6 Visible boundaries and anonymous sections

A line containing only level dots, optionally followed by an admitted comment, marks its own level K. If children at K + 1 follow, it opens an anonymous Structure at K. Otherwise it separates or closes a section. One marker can close the preceding anonymous section and begin the next.

A fence of 3–80 dashes after the leading zone serves the same purpose. It is a structural boundary, not a method call: it has no arguments and cannot prefix an ordinary `else:` or `return:` item. Apart from separately anchored Mix, only horizontal whitespace and a `#` comment may follow the fence.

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

The markers delimit two anonymous child sections under `match`. Without a smaller level between same-level anonymous siblings, indentation alone would not show their boundary. A dash fence can close several levels down to its own K. Replacing a named close with a fence requires the profile to admit it unambiguously.

An anonymous section ends at another marker at K, an ordinary item at K − 1, an admitted named or terminal close, a blank-line boundary or EOF (end of input). A blank line closes to the document root; it does not open the next anonymous sibling at K.

<a id="close"></a>
### 2.7 Named and terminal completion

A named close makes a boundary explicit and checks its target:

```lmx
D:
    Point:
        Inner:
            int: x 4
    end: Point
    int: y 2
```

`end: Point` closes the open tail down to `Point` before `y` continues in `D`. A one-level decrease needs no named close, but this larger decrease requires an admitted cutter. Bracket pairs must still match.

The target is written as one literal atom. The method determines the allowed targets: usually its head name or the name supplied through its `name` argument or name position. For example, `[]: matrix` declares the name `matrix`, so the form can close with `end: matrix`. If its name argument is not one admitted atom, the head is used. A method may allow exact identifiers, strings and operator atoms alongside ordinary names. The ordinary closing form requires a colon: bare `end` and `end target` do not form a close.

Identical target names at different levels are distinguished by the closing line's level. A parent-level close selects the parent and cuts its open tail; an inner-level close selects the inner target. Ambiguous, invisible or positionally invalid targets are errors. An ordinary body-position `end:` is not executable and is rejected unless a profile gives it another non-runtime meaning.

`return`, `return: value` and `until: condition` can also complete forms in contexts that admit them. A **terminal return** written at the opening level of an executable Structure appends the return action to its body and closes it. The same `return` inside the body is an ordinary internal return.

```lmx
SquareData:
    int: x
    return: int
    square:
    return: x * x
```

Here the last `return` is at `square`'s opening level. The receiving contracts distinguish the result description `return: int` in data from the executable return in `square`.

An anonymous body ending in `until:` is an inline postcondition loop. A named Frame in data describes an ordinary Structure whose body is that loop; defining it does not run it. In code the Frame calls its selected head with its tail as actual arguments. The head must name a callable or Structure, and the selected Structure uses its actual parent as data. The loop thus uses the ordinary method rules.

No named Structure requires a terminal word merely to be declared. An ordinary cut, blank line or EOF can complete it; reaching the end does not synthesize `return`. A signature expression written with `::` creates no colon Frame and no special `end: SignatureName` target. Any explicit Frame inside its description keeps its own closing rules.

<a id="blank-line-boundary"></a>
### 2.8 A blank line completes the current block

Outside protected contents, a physical line containing nothing or only spaces/tabs closes all open short and vertical forms to the current document root. The next fragment begins at level zero.

```lmx
Root:
    Child:
        Leaf:
            int: value 1

Next:
    int: value 2
```

`Root` and `Next` are separate root fields. The blank line needs no additional trailer. Without that line or another admitted cutter, the multi-level jump to `Next:` would be invalid.

The boundary creates no field, anonymous Structure, method call, value or return. Leading, repeated and already-root blank lines are harmless. A later line with the old indentation is checked from the new root; it cannot resume the closed form. One newline between nonempty lines and one final newline at EOF are not blank lines.

Blankness is recognized from the original physical line before comments are removed. A line with `#`, level dots or other source text is not blank. Empty lines inside raw text, exact identifiers or raw comments remain contents. Disabled `%` bodies still undergo the same syntactic check.

An extra root-level fence immediately before a blank line adds no boundary. A blank line cannot repair an unfinished `(` or `[`; that is an error at the boundary. Inside Mix it closes the local block while keeping the surrounding Mix document, whose `}` is still required. Deferred Mix-only marks are attached before the reset and cannot migrate into the next block.

LF, CRLF and lone CR give the same tree, including when input arrives in portions. EOF completes an otherwise valid block with or without a final LF. Printing and reparsing must preserve this tree: decorative blank lines belong only where full block completion is intended. In particular, an empty `f:` before a blank line remains empty, and subsequent declarations cannot enter its body.

<a id="comments"></a>
### 2.9 Comments and disabled source

`#` starts a comment through the physical line end or current document end, whichever comes first. The preceding source is parsed normally. Comments remain in the retained graph for source printing; their text does not execute.

```lmx
print: count # current count
# a comment-only line is not a blank line
```

`%` at the start of an item, after its indentation zone, disables that item and its vertical body. Space after `%` is optional and does not change its level. P0 retains an inactive placeholder and checks levels, admitted closers, paired regions and literal closure. The disabled body supplies no ordinary definitions or semantic operations.

A pure column-zero line of 3–80 asterisks opens a raw file comment; an equally long pure line closes it. Only trailing spaces or tabs are allowed on those fences. Interior lines are retained but not parsed as code, so malformed brackets or levels inside them are harmless. Fences do not nest, a different-length run is content, and a missing closing fence is an error.

Within a Mix document, the closing `}` ends a line comment. Consequently `{#)}` is valid: the `)` is comment text and `}` closes the local document.

<a id="mix"></a>
### 2.10 Mix markup

#### 2.10.1 Local source and attachment

Mix adds marks alongside the ordinary fields. Braces enter the same parser with a fresh local level-zero root, independent of the opening brace's column. Quotes, comments, nested forms and levels keep their normal rules.

```lmx
item: {color: red} value
item: value {color: red}
{color: red}    item: value
```

Inline and trailing marks belong to the current field sequence. A leading mark is placed before the ordinary item at that item's level. In relaxed notation its prefix width may occupy part of the indentation; in dotted notation the dots still determine the level.

Column-zero lines containing only Mix forms are queued in source order for the next ordinary item. At a blank-line boundary or EOF they are attached to the current/end context before that context closes. Other standalone Mix lines follow ordinary levels.

Braces are parsed source. Malformed marks outside strings are errors, and a delimiter inside a mark cannot match an outer opener. Internal line endings do not become outer level events. A blank line completes the current local block without closing the Mix wrapper or the enclosing outer form. A protected `}` inside a literal is content.

<a id="mix-overlay"></a>
#### 2.10.2 Intersecting intervals

A document-processing method may read marks as intervals; an ordinary method can skip them. `{color: red}` opens a mark with head `color` and value `red`, which can later be used to close it. This is its **closing value**. `{end}` closes the latest active explicit mark; `{end: red}` closes the latest active mark with value `red`, regardless of its head.

```lmx
{color: red}
{color: green}
text
{end: red}
{end: green}
```

Closing `red` leaves `green` active, so the intervals intersect. Repeated closing values are selected latest-first. The full active chain is retained even if a renderer displays only the latest value. At the document boundary, a profile can diagnose an unclosed mark or let its interval extend to the end. Bare `{end}` belongs to this document contract; the ordinary source ban on bare `end` does not apply inside this mark.

#### 2.10.3 Marks inside strings

Once a string's payload has been delimited, its text can be scanned for Mix marks in a separate context. This neither changes the string boundary nor removes mark text from the string value. Valid marks produce associated Mix trees at displayed-character positions; a character such as 🙂 counts as one, not as two UTF-16 units.

A malformed candidate inside a string is ignored as a mark without invalidating the string:

```lmx
x: "text{)}text{mix}"
```

This remains one string with one Mix tree, for `{mix}`. Its marks do not join the outer active chain. Source-level Mix outside strings keeps the ordinary error rules above.
<a id="methods-and-expressions"></a>
## 3. Methods and expressions

### 3.1 How a method reads its fields

A method's **contract** says which fields it accepts and how it uses them. Its **signature** describes ordered inputs and a result requirement. Parsing preserves the written fields. When a concrete call is compiled or executed, its contract assigns roles and checks the data relevant to that call. These checks cover the call's data context and executable body; they are not an automatic validation pass over unrelated contents of the graph.

| Role | What the method receives |
|---|---|
| NAME | A written or admitted computed name; the identifier names something rather than reading a variable |
| TYPE | A complete description of the allowed type, such as `int` |
| VALUE | The argument's value, obtained when needed |
| PLACE | A writable location, such as a variable or Array slot |
| DATA | A retained Structure that the method reads as data |
| RAW | A retained expression; the method decides when to evaluate it |

An **Expression** is a Structure consumed as an expression. Its evaluation belongs to **CODE**, the context in which instructions are executed. A **DATA** context describes stored data and method Structures. During semantic consumption, ordinary user structural forms outside Expression take the DATA declaration role; Expression is CODE, while system or special methods keep their own contracts. Colon and compact forms follow the same execution model.

Methods are ordinary Structures declared in DATA. Let `C` be the selected executable Structure. Its actual parent, `parent(C)`, serves as DATA: it describes the input variables and result. A reference or path used to find `C` preserves that parent.

`call(@C)` calls `C` without a separate argument Structure. In `call(@A @C)`, Structure `A` contains the actual arguments; `C()` and `C(args)` express the corresponding calls by name. Error handlers in `catch` use the same organization: shared DATA and nested named CODE bodies whose actual parent is that DATA. Execution is explained under [calls](LMX_semantics.en.md#call-receivers) and [handlers](LMX_semantics.en.md#catch-common-model).

P0 preserves CODE nesting and bare names as parts of the source graph. Using these Structures in CODE/Expression follows ordinary method resolution and the [check of the actual parent](LMX_semantics.en.md#expression-structure-parent-guard).

<a id="no-inference"></a>
#### 3.1.1 Write every argument boundary

Whitespace separates fields; it does not infer a call from the number of arguments a method expects. Let `A` and `C` be existing Structures. In `b: merge A C`, the body contains three neighboring atoms, `merge`, `A`, and `C`. To give `merge` a body and pass the whole Structures, write `merge(@A @C)`, `merge: @A @C`, or a vertical Frame. Likewise, `print: getTypedValue values[i]` does not invent a nested `getTypedValue(values[i])`.

The rule is the same for every head: source notation determines nesting. For example, `args: int(v, j)` and `args: (int: v j)` explicitly place the `int` Frame inside `args`. In this declaration, `v` is the variable name and `j` its initializer.

One selected method processes an ordered sequence of actual expressions. An **`lmx` link** refers to the Array representing a Structure. When used as a value, its contents keep their group boundary. For example, with `S: 2 + 3`, the expression `1 + 2 + S + 4` groups as `1 + 2 + (2 + 3) + 4` and gives 12.

When S1 and S2 denote data, the space between them in `1 + 2 + S1 S2 + 4` separates two expressions: `1 + 2 + S1` and `S2 + 4`. The other spaces remain inside those expressions. With `S1: 3` and `S2: 5`, the results are two elements of the same LMX group: `(6 9)`. An lmx that denotes an operator follows its operator template and priority. A computed result is obtained once and processed under the same grouping and receiving contract.

The graph can also store an incomplete arithmetic expression:

```lmx
S1: 3 +
S2: 5
```

Both Structures are grammatically valid. Using S1 numerically in `1 + 2 + S1 S2 + 4` reveals the missing right operand inside S1. S2 begins the separate expression `S2 + 4` and does not complete the contents of S1.

To pass a whole named Structure explicitly, use `@S`; [address forms](#paths) distinguish this pointer from a bare link. The selected method determines whether it receives a whole value or reads the group's fields. Grouping preserves the selected method and its requirements for the number of written arguments.

```lmx
Struct:
    merge(@A @B)
    merge(@C @D)
    copy(@E)
```

Here `A`–`E` denote existing Structures. Each `merge` receives two sources, while `copy` receives one. Each call keeps its own body.

A group around a call is also retained: `f(copy(@A))` directly contains the `copy` call, `f((copy(@A)))` contains a group with that call, and `f(arg0 := (copy(@A)))` supplies the group to the named input `arg0`. Explicit calls inside groups are evaluated as demanded by the receiving method.

#### 3.1.2 Declarations supplied as data

A declaration actual such as `int: item next()` is supplied as a DATA Structure under its declaration contract. Passing it does not execute that declaration or its initializer. It occupies the next method input in argument order. An outer `formal := declaration` can explicitly select the input named `formal`. The inner name `item` belongs to the supplied declaration: it does not select an input of the called method or change the order of subsequent arguments.

```lmx
merge((int: x 1) (int: y 2))
```

The two grouped declarations supply two structural source values. An ordinary explicit `Producer()` remains a call in the CODE arguments of `import`, `copy` or `merge`, including when their result is accepted in DATA. At every nesting level, demanded explicit calls execute while other Structures retain their DATA role.

`dynamic:` also uses ordinary Frames. `dynamic: int: x` retains an explicit type and permission to receive a dynamic binding. `dynamic: x` combines that permission with a type computed from the admitted actual or selected source. It contributes an ordinary formal position in DATA and an own local in CODE. Reading or filling an own place needs no modifier on the caller; a direct dynamic write additionally needs source `dynamic` and ordinary lexical write permission. Signature extraction, reflection and partial application preserve the declaration, its input position and the written way to compute its type in the original context.

<a id="operators"></a>
### 3.2 Expressions and operator shapes

An expression-like Structure remains data until a method consumes it as an expression. Semantic grouping and admission serve that use during call compilation or execution; they do not reject unrelated stored data just because it resembles an expression. P0 splits unquoted compact spelling into ordinary names, values and operator fields:

```lmx
print: 1+2*3
```

The body retains `1`, `+`, `2`, `*`, `3`. Exact quoted identifiers are never split this way. Later **grouping** selects the operator's occurrences without executing them. Execution obtains only the values actually needed.

A binary infix operation receives one left occurrence, an optional depth and one right occurrence. A group or Array can be that one occurrence: `(a b c) op (d e f)` still has two operands. Separate unary operations have their own templates: depth and right for a prefix operation, left and depth for a suffix operation. A template with both left and right operands is checked first, followed by prefix or suffix templates. A unary operation needs its own template; a missing left operand in a binary operation does not create one. The [depth modifier](#operation-depth) supplies the optional middle input, not another operand.

An operator symbol is not a portable bare identifier. A direct method call uses its published exact key, for example `` `+`(a, b) ``. The bare token `+` and exact token `` `+` `` have different name bytes; quoting is not an aliasing or argument-role rule. Attached updates use the full forms `++var`, `var++`, `--var` and `var--`, where `var` is their one argument position.

#### 3.2.1 Priority and evaluation order

LMX precedence extends C: every operation with a C counterpart keeps that operation's relative precedence and associativity. The correspondence follows the operation's meaning: LMX `:=` matches C assignment `=`, and LMX `=` matches C equality `==`. Additional LMX and user-defined operations extend this table.

| From tighter to looser | Operations | Association |
|---|---|---|
| Access | Call, index, field path, suffix update | Left to right |
| Unary | Prefix operations and addresses | Right to left, with the power rule below |
| Multiplication | `*`, `/`, `%` | Left to right |
| Addition | `+`, `-` | Left to right |
| Shifts | `<<`, `>>` | Left to right |
| Relations | `<`, `<=`, `>`, `>=` | Left to right |
| Equality | `=`, `!=` | Left to right |
| Bitwise | `&`, then `^`, then `\|` | Left to right |
| Logical | `&&`, then `\|\|` | Left to right |
| Conditional | `?:` | Right to left |
| Assignment | `:=`, `.:`, compound assignments | Right to left |

The additional power operation `**` has priority 131 and an asymmetric unary boundary: `-2 ** 2` means `-(2 ** 2)`, while `2 ** -2` means `2 ** (-2)`. A chain `a ** b ** c` means `a ** (b ** c)`: the right-side minimum priority is also 131, so the following power operation belongs to the right operand. Calls, indexes and field access bind first.

Grouping preserves demand. `0 && touch()` does not call `touch`. Assignment resolves its written PLACE once and obtains dependencies when needed. `:=`, `.:`, `**` and compound assignments remain single tokens; `=` compares values. [Updates](#field-paths-and-updates) explains their writable targets.

`sys\name` consumes its written identifier under NAME. `sys\priority` reads an available operator's ready priority. Neither query supplies missing fields or executes an implementation. In particular, `sys\name(NAME)` is not a lookup of a field's name by its address.

<a id="expression-notation"></a>
### 3.3 Explicit left-to-right expressions

`linear` is an ordinary method that evaluates its current region from left to right without comparing priorities at that level:

```lmx
linear(2 + 3 * 4)
```

This gives 20, while the ordinary expression gives 14. Explicit nested groups retain their boundaries. Ordinary receiving roles and short-circuit behavior apply within `linear`.

<a id="receiver-library-syntax"></a>
### 3.4 Describing callable types

Callable type descriptions use the same expression mechanism. When consumed as a signature declaration, `::` declares its left name and accepts one complete DATA description on the right:

```lmx
SumSignature :: (int: a; int: b; return: int)
```

Here `SumSignature` is the name being declared, and the whole group on the right is one signature description: two `int` inputs, `a` and `b`, and an `int` result. The semicolons close the short declarations inside the group. The description lists the requirements for a future call; it contains no executable body. The left name is consumed as NAME.

`::` is one token, recognized before a single colon. Surrounding spaces are optional: `SumSignature::(int: a; int: b; return: int)` preserves the same boundaries.

The constructor `->` describes the same signature kind through type operands. Inputs come first and the final TYPE is the result:

```lmx
int -> (int int)
int -> (int -> int)
```

In the first line, the left `int` describes the first input, the first `int` inside the group describes the second input, and the last describes the result. In the second line, the outer `->` has one `int` input; its result is a callable value with its own signature, `int -> int`. That nested signature remains one result type.

The explicit call `` `->`(tokens := (int int int)) `` supplies the same sequence of three types as one named argument, `tokens`: two input types followed by the result type.

`->` has addition priority, while `::` has assignment priority. Thus `f :: int -> (int int)` and `f :: (int -> (int int))` describe the same signature. A description with named inputs and a sequence of types built with `->` can specify the same signature. In the named form, names such as `a` and `b` map named arguments to input positions. A call executes the selected method: its parent supplies DATA, and its own declarations determine defaults and other argument rules.

Signatures match by their input count, order and complete requirements, and by the presence of a result and its complete requirement. Input names and initializers do not affect that match. For example, `int: x computeDefault()` describes one `int` input; signature extraction does not call `computeDefault()`. For a computed type, its computation description and original context are retained. Ordinary nested Structure definitions add no input. The [semantics of signatures](LMX_semantics.en.md#fn-signature) gives their full compatibility rules.

<a id="postfix-pattern-grammar"></a>
### 3.5 Libraries use the same notation

Library methods use the common call forms and their own argument contracts. For example, `satisfies` checks whether a value meets a requirement, and sequence methods work with references stored in ordinary Structures. Generated LMX preserves anonymous groups, operand boundaries, blank-line completion and explicit cutters just as handwritten source does.

Pattern operations are another application of ordinary expressions. A **Pattern** describes a sequence pattern. The operation `then` joins successive parts; `times` gives an exact repetition count, `atLeast` a minimum, `atMost` a maximum, and `optional` allows zero or one repetition. For example, `P times 3` repeats Pattern `P` three times. Repetition has multiplication priority; `then` has addition priority. The operation `|` selects Pattern alternatives while keeping its priority. Arity is checked after grouping. Detailed contracts are in the [Pattern specification](../docs/spec/CORE_SEQUENCES_REGEX.en.md#patterns).

<a id="conditional-slice-grammar"></a>
### 3.6 Conditional expressions

A conditional selects one of two retained expression branches:

```lmx
condition ? first() : second()
```

At the current structural level, `:` belongs to the nearest pending `?` before it can become a head/body or slice separator. Nested groups, complete Frames, Mix, protected literals and exact names keep their own contexts. The condition occupies the operation's left position; both branches are retained as RAW. A true condition selects `first()`, and a false condition selects `second()`; only the selected branch is evaluated. The explicit call `` `?:`(condition, first(), second()) `` keeps the same lazy contract.

Conditional priority is below `||` and above assignment, with right association. It changes neither the public left/depth/right model nor demand inside the chosen branch. The interaction with index colons appears under [slices](#array-slices).

<a id="paths"></a>
## 4. Addresses and type descriptions

### 4.1 Values, links and addresses

An address lets an operation refer to an existing place. In VALUE position, `@x` obtains the address of `x`; `\x` dereferences an address without executing the referenced code. A declaration head such as `@int:` describes a place that holds a typed pointer.

```lmx
int: value 5
@int: p @value
```

Here `p` is the declared name, `@int` is its type requirement, and `@value` supplies the pointer value. Structures follow the same rule. If `Model` describes the required Structure and `myModel` is an existing value, `@Model: p @myModel` requires the target to satisfy `Model`. The form `@: p @myModel` retains a pointer without that requirement.

A bare Structure name commonly supplies an `lmx` link. `@link` supplies an ordinary pointer to the link's target Structure with the same address value. To store this address in an ordinary pointer, use `p := @link`.

The language distinguishes **L3**, the checked high-level profile, and **L2**, LMX with low-level operations and the explicit C interface. L3 and interpreted L2 check reached Array accesses; native L2 omits those automatic checks. This changes enforcement, not which indexes are valid. Address operations remain subject to their selected level's contract. [Execution levels](LMX_semantics.en.md#scope) explains the full boundary without changing source grammar.

### 4.2 The role determines the reading

A type requirement describes what an accepted value must satisfy. The parser retains its written form. When a call needs TYPE, the receiving method checks the description and **interns** it: equal requirements share one immutable type Structure. This is the **canonical description**, and a reference to it is called a **TypeRef**.

A complete constructor can return that type without a colon. Adding `: name` starts an ordinary declaration Frame: the constructed type becomes the head, and `name` names the declared place.

The role determines how a form is read. In the table, `T` is a type description, `x` an existing value, and `arr` an indexable target:

| Form and role | Reading |
|---|---|
| `@T` in TYPE | Pointer type whose target satisfies `T` |
| `@x` in VALUE | Address of existing `x` |
| `@T: p @x` | Typed pointer declaration |
| `[5]T` in TYPE | One Array axis of extent 5 and element requirement `T` |
| `arr[5]` in VALUE/PLACE | Index 5 of an existing target |
| `arr[5]: args` | A call of the indexed target under its contract |
| `arr[5] := value` | Write to the indexed place |

A declaration's whole type requirement is before the colon. Prefixes compose from the outside toward their base:

```lmx
[]@int: pointers
@[]int: arrayPtr
[][]int: plane
[][3]int: matrix
[2][5]int: fixed
```

An Array of pointers and a pointer to an Array are different requirements. Repeated `@` prefixes describe supported finite pointer depth. Repeated square prefixes describe Array axes.

A group attached immediately to a TYPE prefix gives its repetition count: R in `[](R)Model` is the number of Array axes, and P in `@(P)Model` is pointer depth. After `[]`, the group can also supply an Array of exact axis sizes. It belongs to the prefix, including when the base type is omitted. In `@(N)Lib\T`, N gives the depth, and the path `Lib\T` selects base type `T` inside `Lib`. An Array with element requirement `Model` is written `[]Model`. In `(Model): p`, the group itself is the head; its receiving method determines whether that head is allowed.

The distinction also preserves compact declaration calls. When NAME is expected, `@(name)` and `[](name)` have the declaration contracts of `@: name` and `[]: name`. In TYPE, the attached group supplies a count. The written context and receiving role settle this before evaluating it; a missing base does not make the role undecidable. `F(@T, @x)` has two written actuals regardless of any future signature lookup.

For an Array declaration the optional name and square initializer are separate fields. The following lines show independent declaration variants:

```lmx
[]Model: arr [Model Model]
[]Model: [Model Model]
[]int: values [1 2 3]
[]int: [1 2 3]
@Model: ptr
@int: left
[]Model: arr
[]int: values
```

These are alternative declarations. The initializer is not an index attached to an inferred name. NAME is not evaluated as an initializer source; TYPE reads the complete requirement, and VALUE/PLACE reads an indexed value or writable place. General method heads retain their own contracts: a colon does not turn every composite head into a type. Competing contracts produce the ordinary ambiguity diagnostic before effects, without selection by capitalization, failed evaluation or trial execution.
<a id="array-rank-and-values"></a>
## 5. Arrays and indexing

### 5.1 One Array, one value

An Array has one flat element storage. Its type describes its **axes**, the dimensions used for coordinates, and its **rank** is their count. A matrix has two axes, and a three-dimensional table has three. Rows and layers use the same shared storage even when the initializer writes them as separate groups.

When a method consumes a standalone square group in VALUE position, it constructs one anonymous Array:

```lmx
[1 2 3]
[]
[arr2]
```

The first has three elements, the second is a present empty Array, and the third holds `arr2` as one element. Each form supplies the receiving method with one Array value containing the written elements. This uses an unrestricted VALUE constructor, as in `[]@: [items]`, where `items` stands for the written elements. In TYPE position, empty `[]` describes byte storage; that distinct role is explained below.

A typed declaration reads its square initializer with the declared element requirement. It need not construct an intermediate universal Array merely to convert it. In ordinary DATA, anonymous square and round fields have the same structural meaning; in VALUE, the square constructor remains distinct from a round group. An index suffix and a TYPE prefix also keep their separate receiving roles.

<a id="sized-array-postfix"></a>
### 5.2 Axis sizes belong to the type

Each leading `[]` or `[expression]` adds one axis, from outermost to innermost. Empty brackets leave its size unspecified. A nonempty bracket supplies an exact nonnegative extent:

```lmx
[][3]int: matrix [1 2 3 4 5 6]
[2][5]int: fixed [[1 2 3 4 5] [1 2 3 4 5]]
```

`matrix` has rank two and a fixed row width of 3; its other extent follows from six elements. `fixed` has shape `[2,5]` and ten elements. Both are flat Arrays. `[2][3]int` and `[3][2]int` are different types even at equal total length. `[][]int` and `[](2)int` describe the same type with two unspecified axes.

An extent is a full ordinary expression, not a digits-only constant. Its inner names, calls, indexes, groups and conditionals keep their normal roles:

```lmx
[][sizes[axis]]int: matrix
[][length(row)]int: another
[rows()][cols + 1]int: measured
```

The outer region is TYPE; the inner `sizes[axis]` is a VALUE index. Each written extent is obtained once, left to right, before initializer elements are admitted. Nested separators belong to their own regions. The result must be one finite nonnegative integer: zero is valid, while a negative, noninteger, multiple or absent result is a diagnostic. Checked size arithmetic cannot overflow into an apparently valid smaller count. Compilation diagnoses known violations when the requirement is used by a call; execution checks dynamically obtained extents under that call's contract. Merely retaining the expression in the pure graph performs neither check.

The same rule works with a structural element requirement. `[2]Struct: var [a b]` declares a named Array, and `[2]Struct: [a b]` makes an anonymous value; each element must satisfy `Struct`.

An Array's descriptor is a record describing its instance and storage. Executing an Array declaration always creates its descriptor, even when no initializer is given. Individual primitive elements may remain uninitialized. If all sizes are specified, fixed storage is also allocated immediately. Parsing source alone only retains the declaration in the graph.

<a id="dynamic-type-postfix"></a>
### 5.3 Calculated counts and untyped storage

The attached count form expresses repeated constructors without repeating them in source:

| Form | Requirement |
|---|---|
| `[](3)int` | `[][][]int` |
| `@(3)int` | `@@@int` |
| `[](R)@(P)int` | R Array axes whose elements are depth-P pointers to int |
| `@(P)[](R)int` | P pointer levels to an Array of rank R |
| `[](2)@(3)` | `[][]@@@` |

A count is a complete integer expression retained by P0 and obtained once in its original context when the TYPE contract uses it. That contract requires a positive finite count supported by available resources. Several written counts are obtained in consumption order. The parser retains each count expression without repeating prefixes in the graph. Pointer construction allocates no chain of target objects.

After `[]`, the same region may supply a nonempty one-dimensional Array of integer sizes instead of a rank count:

```lmx
[]int: sizes [2 2 3 3]
[](sizes)int: volume
[]([2 3])int: plane
```

`volume` has the requirement `[2][2][3][3]int`; `plane` has `[2][3]int`. The sizes are read outermost to innermost, obtained once and normalized to the shared TypeRef. Each extent follows the nonnegative-size rule; the number of axes is not guessed from the initializer.

The element base can be omitted. `[](3)` is a complete untyped Array requirement with three unspecified axes; `[]([2 3])` is an untyped fixed shape `[2,3]`. When the element type is absent, as in untyped `[]`, the implied element **size** is `sizeof(unsigned char)`, one C byte. Arbitrary flat data can be copied into this byte storage bytewise. Ordinary length and allocation rules still apply. The platform determines the number of bits in a C byte. Reference Arrays `[]@` and `[]lmx` explicitly require their respective element types.

`[](3)`, `[]@`, `[5]@` and `[](2)@(3)` can stand alone as TYPE values. Adding `: name` declares the corresponding place. A rank count leaves axis sizes unspecified and does not initialize primitive elements. A broader type requirement can admit a more specific one without retagging the actual value or discarding its precise type; reverse admission is not implied.

### 5.4 Initializers, retained shape and storage

#### 5.4.1 Rows validate an initializer

A typed rank initializer can express rectangular rows through semicolons or explicit row groups:

```lmx
[][]int: [1 2; 3 4; 5 6]
[][]int: [[1 2] [3 4] [5 6]]
```

These alternative forms supply the same six elements and the same initializer rows `[3,2]`. The method checks the rows, obtains elements once in source order and flattens them into one storage. Row boundaries do not become persistent axis sizes. To retain shape `[3,2]`, write `[3][2]int`.

If these forms are used as typed rank initializers, unequal row lengths violate that contract:

```lmx
[][]int: [a b c; a b c d; a b c d e]
[][]int: [[a b c] [a b d] [a b c d]]
```

The forms are grammatically valid and may remain in the pure graph. A shape diagnostic arises during compilation or execution of a call that consumes them as typed initializers. Ordinary DATA can use the same field lengths without a rectangular-shape requirement:

```lmx
Struct: [a b c] [a b d] [a b c d]
Struct: (a b c) (a b d) (a b c d)
```

These alternative DATA forms preserve three anonymous Structures of lengths 3, 3 and 4.

A comma separates elements within a row; a current-level semicolon ends it. Nested calls, literals and groups protect their own separators. An ordinary newline inside a continued bounded initializer is whitespace and supplies no row boundary. A real increase in source level still follows the ordinary structural rules.

#### 5.4.2 Which dimensions can be recovered

Known extents come from the canonical type. One unknown extent can be derived from length only when division by the positive product of all known extents is exact. Thus `[][3]int: [1 2 3 4 5 6]` determines the missing extent as 2. Five elements would not fit, and neither padding nor truncation repairs the mismatch.

With several unspecified axes, total length does not determine their sizes uniquely: six elements could have shape `[2,3]` or `[3,2]`. Thus `[][]int: [1 2 3 4 5 6]` retains a valid six-element Array with unspecified sizes. Flat operations remain available; an operation needing those sizes reports the missing shape. Explicit rows must agree with the written extents.

Zero-sized shapes retain the same rule. `[0][]int: []` and `[][0]int: []` are valid incomplete shapes; the other extent is not inferred from zero elements. `[2][0]int: []` is fully specified.

#### 5.4.3 Type and storage are separate

An Array's length is its current number of elements; a dynamic Array's capacity is the number of elements for which storage is reserved. Executing the declaration creates an instance descriptor, even without an initializer. If every extent is fixed, including zero, storage is allocated with fixed immutable size and no capacity. Any unspecified extent selects dynamic storage. Its reserve is proportional to specified axes, with no universal numeric multiplier. Only a dynamic Array whose capacity equals length may omit the separate reserve entry.

The canonical TYPE stores the full requirement. Equal requirements share a TypeRef. Names, initializer rows, current length and reserve do not participate in that identity. A TYPE consumer interns a requirement when a call uses it, including a requirement behind a pointer type; merely mentioning it in stored data performs no interning. Consuming a pointer declaration does not allocate the target Array.

Size-changing operations obey the written bounds. A cached type pair cannot prove a mutable value's current length. Type admission and copying into an existing Array are separate: [assignment](#field-paths-and-updates) preserves the target storage under its applicable contract.

In `sys\descriptor(sys\typeof(obj))`, the inner `typeof` call obtains the type of value `obj`. Its TypeRef points to the canonical type description, and the outer `descriptor` returns that Structure. Given the Array or Structure itself, `descriptor` returns addresses of its three descriptor fields: `parent`, `length` and `storage`.

### 5.5 Indexes and slices

One scalar suffix on an Array is flat access at any rank: `arr[k]` selects element k by length. A complete adjacent coordinate chain, such as `arr[i][j][k]`, addresses one flat multidimensional Array. It does not follow three separately allocated Arrays. Adjacent indexes reduce to one linear index and one length check in L3. A chain with slices selects retained axes; a backslash interrupts the dense coordinate chain and starts an ordinary Structure path.

For an Array indexing operation, a scalar index must be nonnegative and within the allowed bounds. Compilation diagnoses a known negative index when preparing the call that uses it; L3 and interpreted L2 check reached computed indexes. Native L2's lack of an automatic check does not make invalid access valid. Backward movement from an existing address uses a pointer under its backing-storage contract:

```lmx
@int: p @values[1]
\(p - 1)
```

This example requires valid backing for the resulting address. Negative slice bounds have a different, from-end meaning.

<a id="array-slices"></a>
#### 5.5.1 Slice boundaries

Inside an index suffix, the region called INDEX, one or two current-level colons divide start, stop and step. Every present field is a complete ordinary expression. Omitting a field leaves that bound or step unspecified, so the slice method applies its default. An explicit zero or empty group remains a supplied value; omission does not request an argument from the dynamic context.

```lmx
values[lo():hi():step()]
values[::2]
values[::-1]
values[flag ? 1 : 2:6]
values[(flag ? 1 : 2):6]
```

A pending conditional owns its colon first. At this INDEX level, `::` is two slice separators; within a nested ordinary group it remains the signature operator. `:=` and `.:` stay complete tokens. Negative bounds are interpreted from the end under the slice contract, while a negative scalar index remains invalid.

An index such as `a[()]` is still an index occurrence even if its expression gives an empty result. Evaluation does not change its receiving role into TYPE. Selecting a flat operation also leaves the Array's rank and type unchanged; it performs no hidden reshape.

<a id="operation-depth"></a>
### 5.6 Operation depth

A depth modifier lets a method receive selected cells of an Array. The only attached form is `.(expression)op`, also available before a square operation or an ordinary function call:

```lmx
a .(d + 1)+ b
a .(2)[*] b
.(d)myFunc(A, B)
```

The depth expression is retained as ordinary source and obtained exactly once when the operation is demanded. An unselected branch has no depth-expression effects. The immediate `.(` pair wins over number and layout scanning outside protected contents; strings, comments and exact names keep it as text.

For standard Array traversal, explicit **depth 0 means maximum traversal**. A rank-K Array is traversed through all K axes. Positive depth d visits its first d axes and supplies a cell of rank K − d. A call using this traversal diagnoses a depth greater than K or a negative depth rather than clipping it; an unconsumed depth expression remains ordinary graph data.

The base method receives each selected cell without automatically mapping over it again. This elementwise mapping is called Map. On a matrix, depth 1 supplies rows; scalar `+` rejects them unless a suitable whole-row body is defined. Depth 2 or 0 supplies scalar elements. A custom row method can explicitly perform further Array operations itself.

Absent depth keeps the selected method's default. Ordinary elementwise arithmetic defaults to maximum traversal, so absence and explicit 0 agree there. Square operations on whole Arrays, reductions and DATA/TYPE/RAW consumers keep their own defaults. `A [*] B` may receive whole Arrays; `A .(0)[*] B` first selects their elements and must satisfy the selected base contract.

An operation uses the input order left, depth, right according to its unary or binary form. Each declared side receives one occurrence, while depth receives the modifier value. Where admitted, an exact method call can give it by name, as in `` `+`(a, b, depth := 1) ``. An ordinary function's own argument named `depth` stays distinct from an outer modifier; direct custom-operand calls preserve declared named actuals.

The common modifier transports the declared integer type, including negative integers. Only the chosen standard traversal imposes the nonnegative and rank rules. A custom method may give `-1` an explicit meaning as a mode or count: `a .(-1)myOp b` must reach that contract without a premature traversal error. Matching frames, scalar actuals and explicitly held `$x` values follow the [depth contract](../docs/spec/OPERATOR_DEPTH.en.md).

### 5.7 Whole and indexed square operations

Square operation notation describes a method together with its axis configuration. Recognition uses the complete compact `[op …]` production before an ordinary square group. A space immediately after the opener, `[ op]`, keeps ordinary group grammar. Position is checked as well: `A [*1:0] B` is admissible, while `[*1:0]int: a` is an operation in an invalid TYPE position.

| Form | Axis list | Meaning |
|---|---|---|
| `A [*] B` | Absent | Declared default matrix multiplication |
| `A [* -> 1 0] B` | Absent | Default multiplication with output permutation |
| `A [* ()] B` | Present empty | Explicit indexed outer product |
| `A [* 1:0] B` | Present | Indexed product with default summation |
| `A [+ 1:0; reduce := min] B` | Present | Indexed addition with reducer `min` |
| `A [/] B` | Absent | Whole right solve |
| `A [/ 0=0] B` | Present | Declared indexed division |
| `[+ 1:] A` / `[* 1:] A` | Present | Unary sum / product |

Axes in these rules are numbered from zero. `1:0` links axis 1 of the left Array to axis 0 of the right and reduces results over the shared coordinate; `reduce := min` selects the minimum for that reduction. In `0=0`, the shared coordinate remains in the result. `-> 1 0` swaps the two output axes.

Empty `()` explicitly supplies a list with no linked axes. An option or output `->` alone leaves the list absent, so the method's default still applies. A unary `[* -> ...] A` uses its declared geometry contract; names and argument preparation do not choose an algorithm by trial execution. Ordinary Array `*` remains elementwise; matrix multiplication is `[*]`.

Bracket notation and an explicit call of the exact method `` `[]` `` use ordinary resolution and the same argument preparation for the selected contract. The exact key includes the backticks, with bytes `60 5B 5D 60`. Configuration is retained as ordinary Structures and method references. Exact `` `[* 1:0]` `` is a literal name; adding a depth modifier does not alter the method's name.

A Structure of type `[]@` participates in ordinary Array expressions using its elements' actual types. An Array returned by an operation remains one argument.

### 5.8 Combining an expression for execution

`fuse(expression)` is an ordinary RAW method: it receives a retained expression under its contract. The profile for scalar work and Map traversal produces a fresh result. The applicable profile's contract determines whether reductions, contractions and combined stores are admitted. The method uses the common grammar and expression grouping.

<a id="field-paths-and-updates"></a>
## 6. Field paths and updates

### 6.1 Following the actual Structure

A backslash follows a field in the current Structure:

```lmx
result\harvest
s\[2]field
```

The second path selects occurrence 2 of `field`, counting only fields with that name from zero at `s`'s root level. Fields with other names and unnamed fields, including repeated identical literals, may occur between the matches; they do not advance this count. In `struct\[index]field`, `index` may be any ordinary expression, as in `s\[myIndex()]field`; it is not restricted to a literal number. When the path is used by a call, that expression must yield `size_t`, an unsigned type for sizes and indexes. The written name belongs to that same path step. Unqualified lookup through `s\field` requires one occurrence when the path is used; merely storing the path performs no lookup. The pure graph permits repetitions of any Structures, literals and named elements, including fields received from streams. Occurrence selection applies to any such named field, not only to Structure-valued fields.

In the [paired example](LMX_semantics_guide.en.md#graph-data-and-call-validation), `Model` stores two fields `x` with values 5 and 8. `Model\[1]x` reads 8 directly. Neither `Model\read()` nor `Model\read(x := 5)` compiles: preparing either call makes Model its DATA and encounters two variable declarations named `x`. Supplying a named argument does not remove either declaration. The stored graph is valid; the particular calls violate its declaration rules.

Names and positions can describe the same graph path:

| Named path | Corresponding indexed path |
|---|---|
| `struct\struct2\field` | `struct[i]\[j]` |
| `struct\struct2\field[k]` | `struct[i]\[j]\[k]` |

The backslashes preserve separate Structure steps. They do not extend an adjacent coordinate chain on one Array. A Structure index `S[i]` counts all physical slots, regardless of their names, and reads the selected slot as an `@` reference. C `.` and `->` are not LMX field-path notation.

Bare `node` identifies the **lexical context**, the scope determined by the code's position in the source tree. That context stays fixed across nested bodies. It is not the current DATA or field-stream recipient, nor a dynamically selected namespace. A different path to a callable also does not alter its actual parent. Address-taking, dereference and field following are distinct: `@x`, `\x`, and `x\field` retain those respective roles; field and index chains bind before prefix operators.

A name can be looked up in a scope with an occurrence where needed. Finding a field's name from its address and searching in reverse are different operations. `sys\name(NAME)` simply exposes its written token under NAME. The [names and graph operations](LMX_semantics.en.md#field-name-keys) specify these contracts without adding path syntax.

### 6.2 Declaration and assignment

A declaration introduces a place under a type requirement. Assignment writes an existing PLACE:

```lmx
int: i 3
i := 4
```

The first line declares `i`; the second changes it. `i: 4` is a Frame governed by the head's contract, not another assignment spelling. Compilation and execution of a concrete call apply the declaration rules to its DATA and CODE. Two distinct variable declarations with the same name at one level are rejected in that semantic context. Explicit actual arguments, including named ones, do not make duplicate DATA declarations valid. Repeated execution of the same original declaration, for example during a loop or recursion, remains valid. These call checks do not prohibit storing repeated Structures, literals or named elements in the pure graph, and storage alone does not guarantee that the Structure can serve as a particular call's DATA.

An indexed write is also assignment. `Struct[2] := [a b]` writes an existing third place; `[2]Struct: var [a b]` declares an Array type and value. Their receiving roles are established before any expression is executed.

For an existing typed Array, `:=` obtains the right-side values and copies them into the target storage with exact target shape. It also supports scalar fill where its contract permits. Type admission does not replace that storage or retag the value. Untyped `[]` retains its [byte-copy contract](#dynamic-type-postfix).

### 6.3 Group assignment and slice broadcasting

A group of writable places can be the left side of assignment. Here `a`, `b` and `c` are existing variables, and `Pair` is an existing named Structure:

```lmx
(a b c) := (c a b)
(a b) := (copy(@Pair))
```

The right-side values are obtained before the first write. The first example rotates values without overwriting a value still needed. The second passes one written group on the right; `@Pair` supplies the whole named source to `copy`, and assignment consumes the returned value's elements under its own contract. Returning an lmx does not itself insert new outer arguments. Removing the group is not a universal equivalence.

Slice assignment follows the same preservation of source values:

```lmx
values[::-1] := values
values[:] := 0
matrix[:][:] .: row
```

`:=` performs corresponding-element assignment or admitted scalar fill. The separate method `.:` performs **slice assignment with broadcasting**: the right-hand value's axes align with the destination from the right, and each extent must match or be 1. The destination shape stays fixed; see the [detailed slice contract](../docs/spec/TERNARY_AND_SLICES.en.md#slice-values).
<a id="grammar-reference"></a>
## 7. Structural grammar reference

The following details describe the parser and its result. They make source tools, incremental reading and exact roundtrips follow the same rules as ordinary reading.

<a id="positions"></a>
### 7.1 Source coordinates

Source spans refer to the original bytes. CRLF is one logical line ending occupying two bytes; LF and lone CR each occupy one. The input buffer is not rewritten to normalize them. With line and column numbers starting at 1, in `a`, CR, LF, `b` the byte `b` has offset 3 from the start and coordinates 2:1: line 2, column 1. A position on the LF of a CRLF pair has the coordinates after its CR.

A source slice is a byte range whose end is exclusive. If a slice ends between CR and LF, its final CR counts as a lone CR within that slice. String-value decoding and newline normalization are separate from these source coordinates. Generated text uses LF; input can retain all three line-ending forms.

A byte offset, a Unicode scalar position in a written token and a character position in displayed text answer different questions. Mix string marks use displayed-character positions. Saved parser state retains the appropriate spans and boundaries without confusing these coordinate systems.

<a id="automaton"></a>
### 7.2 One source-event automaton

P0 is one recursive parser. A complete read and continuation from saved state use the same automaton. Its state consists of source position and span base, lexical mode, normalized level, open-form stack and output insertion cursor. The compact notation is `P0 = (S, E, delta, O)`: state S consumes events E through transitions delta and produces output O.

Lexical modes protect ordinary C strings, exact identifiers, triple-quoted raw strings, block text, raw comments and line comments. The mode names are `SOURCE`, `C_STRING`, `EXACT_IDENTIFIER`, `PYTHON_RAW_QUOTE`, `BLOCK_STRING`, `RAW_COMMENT` and `LINE_COMMENT`. Brackets, colons, separators and closing words inside a protected payload stay contents until that mode ends. A line comment ends at newline or its document's end, including Mix `}`.

The form stack holds the local level-zero root, vertical forms, short heads with their implicit body level, round/index contexts and Mix with its own local root. Events include a level change, blank line, atom, head, colon, conditional question, newline, comma, semicolon, paired delimiters, a candidate tail cutter and EOF. A physical line is not a separate parsing grammar.

Every structural `[` enters one square component inside this parser. The component recognizes its own category, current-level separators and final `]`; it delegates each expression, literal and nested region back to P0. It resumes at the returned `nextPosition`, immediately after the region, instead of searching ahead for a nested `}` or other closer. A completed square form returns immediately after its own `]`. Recognition and position checks precede semantic expression grouping. All Expression consumers use one common grouper; backend emission and actual preparation consume that shared result.

A blank physical line is detected from the original line and lexical mode before generic whitespace or comment removal. The completion event acts at virtual level −1, closes to the local root, resolves pending Mix-only anchors, and adds no output field or instruction. Unmatched internal pairs are errors at that boundary, with their opener positions; the current Mix wrapper is not such an internal pair. Repeating the boundary leaves the already closed block unchanged. Disabled-body validation uses the same event.

EOF finishes forms that admit EOF completion and then the root. It needs no final blank line or trailer. Unfinished bounded forms or lexical modes remain errors. For Mix continuation, the consumer receives source spans, child-document boundaries and token state before resumption, while the complete nested graph is retained. Live bindings belong to the document owner. The [square-parser contract](../docs/spec/BRACKET_SUBPARSER.en.md) gives the full delegation interface.

<a id="graph-records-and-execution"></a>
#### 7.2.1 The retained result

P0 retains Structures, complete Frame heads, ordinary atoms, groups, expressions, Mix flags, comments and source spans. Operators, modifiers, method bodies and square contents remain written LMX graph Structures. The parser does not execute initializers, intern types, allocate Array instances, resolve functions or prepare a namespace. Contracts supply those meanings when compiling or executing calls that use the data. The source graph is preserved, including unrelated data that those calls do not use.

Primitive values are stored in the graph's shared memory region, its **arena**. We write their memory representation as `{type value}`: `type` is a TypeRef, a reference to the canonical type description, and `value` is the value's bytes. For an initialized value, the Lmx cell contains the address of the first `value` byte, with the TypeRef immediately before it.

For an uninitialized primitive, `type` refers to an absence description and `value` occupies zero bytes, with no space reserved for a future value. Numeric zero is stored as an initialized value of its numeric type. Declarations containing calls or computed expressions remain written Structures.

Explicit graph assignment can replace written fragments. Ordinary graph reads and writes through `\` and `[]` obey the Structure/Array rules; a semantic role alone adds no prohibition. When source is printed, retained `{#MIX}` marks are placed at their anchors. With no marks, that placement step has nothing to add. [Graph representation](LMX_semantics.en.md#program-representation) and [graph assignment](LMX_semantics.en.md#graph-fragment-assignment) describe the corresponding execution contracts.

<a id="foreign"></a>
### 7.3 Specialised external heads and source profiles

#### 7.3.1 The explicit C interface

`c.name` is an explicit C-surface head. Its compact token continues until horizontal space, newline, `,`, `;`, `(`, `)`, `:`, comment start or item end. Dots within the target remain in the token; calls and indexes use ordinary bounded forms. Every C name passes through the same boundary, without name-specific parser registration.

In an evaluated call, C functions and macros receive obtained L2 values, not source expression text to substitute. Literal `c.sizeof` has its C-operator role; an arbitrary macro expanding into `sizeof` does not inherit that role. This distinction is applied after ordinary expression preparation.

Type names such as `int`, `char` and `size_t` need no `c.` prefix. An unresolved LMX name does not turn into a C name, and the prefix is not a universal grammar for C declarators, tags or labels. The separate `C:` method accepts explicitly supplied string text; placing a string under a level-looking name does not make it code. The [L2 specification](../docs/spec/L2_spec_en.md#lowlevel-abi) defines the execution boundary.

#### 7.3.2 The Python interface

The `py.` prefix names Python in a selected session, in L2 or L3. Its token uses the same compact boundaries as `c.`:

```lmx
py.math.sqrt(9)
```

P0 retains the complete head `py.math.sqrt` and one ordinary argument group. Dots remain inside the head, whitespace ends it, and exact `` `py.abs` `` remains an ordinary exact LMX identifier. This explicit prefix does not make every dotted spelling an external name.

The operation preserves its arguments until reached execution. Python then resolves the name and attributes in the selected session, including names introduced after translation. `installPython`, `openPython` and `closePython` are ordinary methods managing that environment. The [Python boundary](LMX_semantics.en.md#python-gateway) explains the session's execution contract.

#### 7.3.3 Source profiles

The file is itself a Structure, and its extension selects the outer source profile. `L2: (...)` is an ordinary method record retained in the graph; its consumer determines the code level. An `.lm2` file is treated as wrapped in that method. `L1` and `L3` resolve as ordinary names and do not themselves select profiles. A method catalogue introduces no new grammar. Execution-level definitions and root behavior are in the [semantics](LMX_semantics.en.md#scope).

<a id="ebnf"></a>
### 7.4 Formal projection

#### 7.4.1 Surface forms

The EBNF below writes the parser's rules compactly. `::=` introduces a rule, `|` separates alternatives, unquoted square brackets mark an optional part, and braces mark repetition. Suffixes `*` and `+` mean zero or more and one or more repetitions respectively. LMX characters are quoted; text between `? … ?` states a condition in words.

Read these rules together with the lexical modes and source levels above. `name`, `atom_or_value` and `symbolic_head` refer to the kinds of items already explained. Comments explain the grammar. In particular, `newline/source-level composition` follows the level-transition rules: a blank physical line completes the block to its local root before whitespace is skipped.

Every anonymous group is retained. Empty `f()`, `f:` and an empty vertical form have the same body; `f: ()` has one empty Structure field. A bare identifier remains an atom. Availability, role, argument count and operand discovery are checked by the semantic consumer when the data participate in compiling or executing calls, not as a condition for storing the graph. The square productions share one delegated component and keep their position constraints.

```ebnf
    program             ::= { empty_line | physical_item }

    physical_item       ::= raw_file_comment_block
                          | block_string_literal
                          | logical_line

    raw_file_comment_block
                        ::= raw_comment_fence(N) trailing_horizontal_space newline
                              raw_ignored_line*
                            raw_comment_fence(N) trailing_horizontal_space newline
                            where 3 <= N <= 80

    raw_comment_fence(N)
                        ::= exactly N "*" characters at column 0

    block_string_literal
                        ::= block_string_fence(N) trailing_horizontal_space newline
                              block_string_content_line*
                            block_string_fence(N) trailing_horizontal_space newline
                            where 3 <= N <= 80

    block_string_fence(N)
                        ::= exactly N "=" characters at column 0

    trailing_horizontal_space
                        ::= { " " | tab }

    horizontal_space    ::= " " | tab

    logical_line        ::= source_level line_content (newline | EOF)

    indentation         ::= { "." | " " | tab }

    source_level        ::= integer source level assigned by the
                            source-level normalization prepass

    source-level normalization prepass:
                            maps the physical source spelling to source-level
                            item/level events
                            before the structural grammar consumes it;
                            in canonical dotted notation, source_level is the
                            count of leading dot characters, stopping before .(;
                            in relaxed indentation notation, source_level is
                            computed by the indentation-stack rule.

    empty_line          ::= trailing_horizontal_space newline
                            BLANK_LINE: full closure at virtual level -1;
                            completes current short/vertical block to this
                            document's root; emits no field; preserves lexical
                            shielding and rejects unmatched internal pairs

    line_content        ::= dot_only_marker [ comment_body ]
                          | comment_body
                          | disabled_body [ comment_body ]
                          | line_item_sequence [ comment_body ]

    dot_only_marker     ::= empty content after indentation
                            valid only if source_level > 0;
                            may delimit/open an anonymous Structure at that level

    comment_body        ::= "#" ignored_until_newline_or_document_end

    disabled_body       ::= "%" enabled_line_body

    enabled_line_body   ::= line_item_sequence

    compact_frame       ::= name "(" [ argument_list ] ")"

    line_frame          ::= source_level line_item_sequence newline

    line_item_sequence  ::= source_item
                            { semicolon_segment_separator source_item }
                            [ semicolon_segment_separator ]

    source_item         ::= colon_frame_body
                          | nullary_line_body
                          | structural_value

    colon_frame_body    ::= head ":" [ line_arguments ]
                            inline tail and following vertical children at
                            N+1 together form the assembled body; zero fields
                            give the same empty Frame-body as name(). A blank
                            physical line completes the entire current block.

    semicolon_segment_separator
                         ::= ";"

    // At the current scan depth, semicolon closes an open short form.
    // Otherwise it separates anonymous Structure segments in the surrounding
    // bounded or vertical body. This includes compact_frame bodies and
    // square regions handled by the common parser. Comma separates fields
    // within the current form, including an open short form.

    head                ::= { type_prefix } head_base
                          | type_prefix { type_prefix }
                          | common_composed_head

    head_base           ::= bare_identifier | exact_identifier | foreign_head
                          | symbolic_head | square_form(DECLARATION_HEAD)
                          | bounded_structure

    foreign_head        ::= ("c." | "py.") compact_foreign_tail
    compact_foreign_tail ::= ? nonempty foreign spelling up to the common LMX boundary in §7.3 ?

    type_prefix         ::= array_axis_prefix | dynamic_array_rank_prefix
                          | pointer_prefix | dynamic_pointer_count_prefix
    array_axis_prefix   ::= square_form(TYPE_AXIS)
    dynamic_array_rank_prefix ::= square_form(EMPTY_TYPE_AXIS) "(" expression ")"
    pointer_prefix      ::= "@"
    dynamic_pointer_count_prefix ::= "@" "(" expression ")"
    // An explicit base TYPE follows the prefixes; it may also be omitted.
    // In TYPE an attached (...) after []/@ belongs to the count prefix,
    // never to head_base. A following base is not the trigger for this role.
    // An Array TYPE without an element base has a void element requirement;
    // an explicit terminal @ retains its reference element requirement.
    // Expressions and bounded heads use the common parser and receiving role.
    // Compact declaration NAME consumption is retained outside TYPE.

    // common_composed_head is retained source under the same automaton.
    // Its validity is resolved by the normal method-head consumer, not
    // by an array parser, a spelling whitelist, or trial execution.
    // A bounded description keeps its group; P0 does not normalize it.

    nullary_line_body   ::= name
                            an ordinary atom; semantic resolution does not
                            introduce a P0 call or consume neighboring fields

    line_arguments      ::= short_tail

    short_tail          ::= short_field
                            { short_tail_field_separator short_field }
                            [ "," ]

    short_tail_field_separator
                         ::= horizontal_space+
                          | ","

    short_field         ::= colon_frame_body
                          | structural_value

    // In ordinary physical short-line form, comma separates fields in the
    // current short form. Semicolon is not a short-tail field separator: it
    // terminates the current short form and exposes the following segment at
    // the surrounding scan depth.
    // Physical newline is not a short-form trailer; after newline, the next
    // source-level event decides whether the open frame receives more fields
    // or is completed by level rules. A blank physical line is a distinct
    // full boundary at virtual level -1, not ordinary newline composition.
    // Operator-token consumption is deferred to a later consumer.
    // The token :: keeps its left identifier and right DATA fields; it is
    // not two colon_frame_body separators and does not unwrap a group.

    argument_list       ::= bounded_item_sequence

    bounded_item_sequence
                         ::= bounded_item { bounded_item_separator bounded_item }
                             [ bounded_item_separator ]

    bounded_item_separator
                         ::= horizontal_space+
                          | comma_field_separator
                          | semicolon_segment_separator
                          | newline/source-level composition

    comma_field_separator
                         ::= ","

    bounded_item        ::= colon_frame_body
                          | nullary_line_body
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
    // trailer by itself; the following source level determines continuation
    // or closure. Inside a bounded form that continues across a physical
    // newline, the next physical line must remain inside that bounded form:
    // it must be at the corresponding deeper dotted source level or, in
    // relaxed notation, at an indentation column deeper than the line that
    // opened the bounded form. A line whose next source token is the matching
    // RPAREN/RBRACKET is the closing line and may return to the opener level.
    // The matching RPAREN/RBRACKET closes the bounded Structure; if a short
    // form is still open inside it, that short form is completed as part of
    // closing the bounded context.

    bounded_structure   ::= "(" [ argument_list | vertical_argument_list ] ")"

    source_fragment     ::= P0 source parsed in a local level-0 context

    mix_structure       ::= "{" source_fragment "}"
                            parsed by the same P0 source/token rules in a
                            local level-0 context and stored as a Mix-flagged
                            Structure node

    access_suffix       ::= index_access_suffix | path_step
                            attached to a preceding admitted target
    index_access_suffix ::= square_form(INDEX)
    path_step           ::= "\" name
                          | "\" square_form(INDEX)
                          | "\" square_form(OCCURRENCE) name
    // A path step retains its boundary; it does not extend a dense Array
    // coordinate chain. The name after an occurrence pair stays in its step.

    square_form(context) ::= "[" square_body(context) "]"
    // Every structural [ enters this same subparser. The common P0
    // validates the recognized production against the enclosing position.
    // Recognize the full compact operation production first; a leading
    // sign alone is insufficient. Whitespace before the designator keeps
    // the ordinary group production. The helper owns its final ] and
    // delegates each expression and nested region to the common P0.
    square_body(TYPE_AXIS)         ::= [ expression ]
    square_body(EMPTY_TYPE_AXIS)   ::= empty
    square_body(DECLARATION_HEAD)  ::= empty
    square_body(VALUE_OR_DATA)     ::= [ argument_list | vertical_argument_list ]
    square_body(INDEX)             ::= index_body
    square_body(OCCURRENCE)        ::= expression
    square_body(OPERATION)         ::= square_operation_body

    index_body          ::= expression
                          | [ expression ] ":" [ expression ]
                            [ ":" [ expression ] ]
    // A pending conditional consumes its own colon first. At the current
    // INDEX level :: is two slice separators; nested :: remains an operand.
    // := and .: are complete tokens, never split into these colons.

    square_operation_body ::= operation_designator
                              [ explicit_axis_rules ]
                              [ output_permutation ] { ordinary_option }
    // Axis-list absence differs from present empty (). Options/-> do not
    // manufacture that list. All rule expressions/options use common P0.

    vertical_argument_list
                         ::= newline source_line { source_line }
                            where each contained source_line follows the same
                            source-level rules as ordinary vertical composition

    structural_value
                         ::= compact_frame
                          | bounded_structure
                          | square_form(VALUE_OR_DATA)
                          | square_form(OPERATION)
                          | indexed_or_named_occurrence
                          | mix_structure
                          | atom_or_value

    indexed_or_named_occurrence ::= admitted_target access_suffix
                                    { access_suffix }

    expression          ::= expression_region
    // One common parser retains the bounded region and its groups.
    // linear(...) is an ordinary method Frame, not a separate grammar mode.
```

<a id="normal-form"></a>
#### 7.4.2 The structural result

In the projection below, `Structure(...)` and `Frame(...)` denote construction of the parse result. A Frame keeps its head, body and completion reason separately. Comma separates fields. Semicolon closes an open short form at its scan depth; otherwise it divides the bounded or vertical body into anonymous Structures, including the body of a compact Frame. A matching bounded closer, an ordinary level cut, a blank-line boundary, EOF and an admitted named or terminal close retain their distinct reasons. An ordinary next item stays ordinary after the previous form ends.

```ebnf
    SourceFile
        ::= RootBlock

    RootBlock
        ::= Block(0)

    Block(K)
        ::= Structure({ BlockElement(K) })

    BlockElement(K)
        ::= FrameElement(K)
         |  ValueElement(K)
         |  ExpressionElement(K)
         |  AnonymousStructure(K)

    FrameElement(K)
        ::= Frame(Head, BodyStructure, FrameTrailer)

    Head
        ::= BareIdentifier
         |  ExactIdentifier
         |  SymbolicHead
         |  ProfileHeadPath
         |  RetainedComposedHeadForm
             // Complete written groups/prefixes under the same P0 model;
             // normalization and canonical TypeRef interning occur only in the consumer.

    BodyStructure
        ::= Structure({ Field })

    Field
        ::= FrameElement(current)
         |  ValueElement(current)
         |  ExpressionElement(current)
         |  BoundedStructure
         |  CompactFrame
         |  AnonymousStructure(current)

    ValueElement(K)
        ::= NumericLiteral
         |  StringLiteral
         |  BareIdentifier
         |  ExactIdentifier

    ExpressionElement(K)
        ::= ExpressionStructure

    CompactFrame
        ::= Frame(Head, BoundedBody, RPAREN_BOUNDED)

    BoundedStructure
        ::= Structure({ BoundedElement }, RPAREN_BOUNDED | RBRACKET_BOUNDED)

    BoundedElement
        ::= FrameElement(bounded)
         |  ValueElement(bounded)
         |  ExpressionElement(bounded)
         |  CompactFrame
         |  BoundedStructure

    AnonymousStructure(K)
        ::= Structure({ BlockElement(K + 1) })
```

<a id="fixtures"></a>
### 7.5 Reading protected boundaries

The following examples combine the literal rules. Parentheses and `#` within raw text are contents; a four-quote run contributes three quotes without closing the literal:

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

The fence supplies one value to `doc`; its column-zero position does not open a separate source level. These are applications of the common lexical and structural rules, including protected newlines and matched delimiters.

The [factory example](LMX_semantics_guide.en.md#factory-result) also shows block ownership: `Product`, `Factory` and `Demo` remain three root declarations separated by blank lines. Replacing those boundaries with correctly positioned admitted fences preserves the tree and behavior. In this example, two `merge` calls create independent deep copies whose `payload` fields hold 10 and 20 respectively; `Demo\run()` returns 30.

### Reading further

[Semantics](LMX_semantics.en.md) develops values, methods, execution and ownership. The [guide](LMX_semantics_guide.en.md) connects those rules through complete examples. The [canonical grammar](https://github.com/michael0xf/lmx/blob/main/docs/spec/LMX_grammar.en.md) contains the source specification; [square parsing](../docs/spec/BRACKET_SUBPARSER.en.md), [type declarations](../docs/spec/TYPE_DECLARATION_FORMS.md), [Array storage](../docs/spec/ARRAY_STORAGE.en.md) and [expression grouping](../docs/spec/EXPRESSION_ALGORITHM.md) give the specialised contracts referenced here.
