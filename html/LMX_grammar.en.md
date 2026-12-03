# Lingvamyxa: reading and writing source

LMX uses one notation for data, executable code, type descriptions, and marked-up text. Learning its grammar starts with a small question: **which fields belong together?** Once those boundaries are clear, a method determines what the fields mean.

This chapter explains source notation, from a short record to expressions, multidimensional arrays (called Arrays), and Mix markup inside braces. [Semantics](LMX_semantics.en.md) explains what the resulting program does; the [practical guide](LMX_semantics_guide.en.md) develops complete examples.

## Data and markup in one example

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

The table consumer groups cells by the declared column count. Alignment is visual: extra spaces do not create empty cells, and a missing cell must be expressed explicitly. A group such as `(serial "id")` keeps its two description fields together; it is an anonymous group, not an implicit call.

Mix adds annotations to the same data:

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

Marks can overlap: `{end: blue}` closes the active mark with closing value `blue` without discarding other active marks. A renderer can show the latest value while retaining the full chain. Marks inside a string have their own context and leave the string text intact. The [Mix chapter](#mix) explains their placement and closing rules.

## Contents

1. [Structures, fields, and Frames](#structure)
2. [Names, numbers, and text](#atoms)
3. [Comments and disabled source](#comments)
4. [Levels, boundaries, and completion](#levels)
5. [Expressions and operator arguments](#operators)
6. [Addresses, paths, and receiving roles](#paths)
7. [Array types, values, and shape](#array-rank-and-values)
8. [Conditionals, slices, and operation depth](#conditional-slice-grammar)
9. [Mix and overlapping markup](#mix)
10. [C, Python, and execution profiles](#foreign)
11. [Source positions and the parser model](#automaton)
12. [Formal reference](#ebnf)

<a id="scope"></a>
<a id="structure"></a>
## 1. Structures, fields, and Frames

### 1.1 An ordered collection of fields

A **Structure** is an ordered collection of fields. A field can hold an atom, another Structure, or a form that describes an operation. An **atom** is an indivisible token, such as a name, number, or string.

A **Frame** has a head and one body Structure. The head identifies the method; the body holds its argument fields. A **method** is an operation that consumes the Frame's fields according to its contract.

```lmx
print: "Hello"
```

Here `print` is the head, `:` separates the head from the body, and the body contains one string. The colon does not itself mean assignment, a key/value pair, or a type annotation. Those meanings depend on the method and its context.

The same structural rules apply to `print:`, `int:`, `[]:`, and user-defined heads. The parser does not need a special grammar for each name.

<a id="frames"></a>
### 1.2 Three ways to write a Frame

```lmx
f(a, b, c)
f: a b c
f:
    a b c
```

These forms give `f` an ordered body containing `a`, `b`, and `c`. Parentheses make the body's end explicit. A colon starts a short body on the same line, a vertical body on following lines, or both.

The head and the event that finishes a Frame are separate from its argument fields. A closing parenthesis, an admitted closing line, or the end of a source block is not another argument.

Use a bounded form when a local boundary should be obvious:

```lmx
outer(inner(a, b), c)
```

The parentheses show that `a` and `b` belong to `inner`, while `c` belongs to `outer`.

<a id="anonymous"></a>
### 1.3 Anonymous groups and empty bodies

A Structure need not have a head. Parentheses can preserve a group as one field:

| Source | Written body of `f` |
| --- | --- |
| `f()` | No fields |
| `f: ()` | One field: an empty Structure |
| `f(())` | One field: an empty Structure |
| `f(a b)` | Two fields |
| `f((a b))` | One field: a Structure containing two fields |

A group does not disappear merely because it is the only argument. This matters when passing a row, a record, or a group of operands as a unit.

<a id="empty-colon"></a>
An empty `f:` has the same empty Frame body as `f()`. An explicitly closed empty vertical body is also empty:

```lmx
f:
---
```

Bare `f` is different: it is an atom, not a Frame invented by the parser. Whether a Frame declares data or invokes a method is determined later by its receiving context; the spelling with parentheses or a colon does not select that role.

<a id="no-inference"></a>
### 1.4 Write the boundaries you mean

Names do not capture their neighbours according to a presumed function signature.

```lmx
print: getTypedValue values[i]
b: merge A C
```

The first body contains the name `getTypedValue` and the indexed occurrence `values[i]`; it does not silently become `getTypedValue(values[i])`. The second body contains the three written atoms `merge`, `A`, and `C`.

When a nested Frame is intended, write it:

```lmx
b: merge(A, C)
```

The same rule applies to generated source. An argument list is not reconstructed from a function's arity, the capitalisation of a name, or a trial execution.

At execution time, a reached value of type **`lmx`**, a link to a Structure, has its own sequence-processing rule. If it is not an operator, its target's ordered fields are inserted into the current sequence. Processing resumes at the first inserted field. A computed lmx follows the same rule after it has been obtained; its producer is not run again. Anonymous groups, ordinary Arrays, and arbitrary Array pointers do not expand this way.

To pass a whole named Structure as a pointer, write `@S`. The distinction between a link, a group, and a pointer is developed in [addresses and roles](#paths) and [semantics](LMX_semantics.en.md#expression-structural-grouping).

<a id="graph-records-and-execution"></a>
### 1.5 Source remains a graph

The structural parser, called **P0**, preserves the written heads, bodies, groups, operators, modifiers, comments, and Mix regions. Parsing describes the program; it does not run it.

A terminal primitive value has a `{type value}` record. An uninitialised primitive retains its type reference and has no value payload bytes; it is not a stored numeric zero. A nonterminal expression, such as a call on the right of a declaration, remains a Structure until its consumer requires a value.

This separation lets the language retain and inspect its own source. Explicit graph assignment can replace a fragment, and ordinary graph paths and indexing remain available. The graph does not lose its methods merely because their execution has an effect.

Two roles will recur throughout the chapter. **DATA** describes the fields of a Structure; **CODE** describes execution. Methods are ordinary Structures declared in DATA. When a callable Structure `C` executes, its DATA is its actual lexical parent, `parent(C)`. Finding `C` through a different reference does not substitute that reference's container as its parent. CODE does not introduce nested lexical function declarations or captured environments.

Passing a declaration such as `int: item next()` as DATA does not by itself run the declaration and its initializer. Its internal name `item` is not a name for a receiving formal parameter. If a contract admits a named actual, an outer form such as `formal := declaration` identifies that formal. Conversely, an explicit `Producer()` remains a call under its contract even inside a composition written in DATA. A group neither quotes away explicit calls nor forces every initializer to run.

<a id="atoms"></a>
## 2. Names, numbers, and text

<a id="identifiers"></a>
### 2.1 Ordinary and exact names

Portable bare identifiers have the form:

```text
[A-Za-z_][A-Za-z0-9_]*
```

Examples are `item`, `_next`, and `value2`. Exact identifiers use backticks and can contain spaces, punctuation, brackets, operators, line breaks, and other source characters.

**An exact name includes its complete written token.** Both outside backticks belong to its key. A doubled internal backtick contributes both bytes. The bare name `x` and the exact name `` `x` `` are therefore different names. The two-backtick empty token has a two-byte name; it is not an empty string key.

Backslashes do not escape characters inside an exact identifier. Case, Unicode byte spelling, embedded indentation, and punctuation are preserved without reparsing. An unfinished exact token or a NUL in it is an error. The reserved bare name `node` and the exact name `` `node` `` are also different keys.

Some methods admit a string in a **NAME** position. That contract uses the string's value bytes and length, without its string delimiters. A separator inside that string remains part of one name rather than becoming a path. NUL is rejected in such a name. Where an empty string is admitted, it is a present zero-length name, distinct from an absent name.

A name need not be unique in the graph. System methods retrieve names by address and work with graph fields; searching by name uses a scope and, where names repeat, an occurrence. [Names and addresses](LMX_semantics.en.md#field-name-keys).

<a id="numbers"></a>
### 2.2 Numeric literals

LMX accepts the C99 forms of integer and floating-point literals:

| Kind | Examples |
| --- | --- |
| Decimal, octal, and hexadecimal integers | `0`, `123`, `0123`, `0x7B` |
| Integer suffixes | `123u`, `123UL`, `123ll`, `0xffULL` |
| Decimal floating point | `1.0`, `.5`, `1.`, `1e9`, `1.25e-3` |
| Floating-point suffixes | `1.0f`, `1.0L` |
| Hexadecimal floating point | `0x1.8p+2`, `0x1p-4` |

One boundary deserves attention: outside protected text, the immediately adjacent pair `.(` begins an operation-depth modifier before the dot can be absorbed by a number or layout.

```lmx
1.(2)+3
```

This contains the number `1`, a depth expression `2`, the operation `+`, and the number `3`. By contrast, `1.+2` contains the floating literal `1.` followed by `+` and `2`. [Depth](#operation-depth) explains the modifier's meaning.

<a id="c-strings"></a>
### 2.3 Ordinary quoted literals

Double quotes delimit ordinary strings, and single quotes delimit C99 character constants. The wide `L` prefix is also recognised. Escape sequences follow C99: octal escapes use at most three digits, hexadecimal escapes consume the applicable hexadecimal run, and `\u`/`\U` use four/eight hexadecimal digits. Character constants have numeric meaning; multicharacter and wide forms follow the selected C profile.

An unescaped physical newline before the closing quote is an error. A backslash immediately followed by a physical newline splices the two source lines: neither the backslash nor the newline contributes a character, but indentation after the newline remains literal content.

A closing quote must meet an admitted boundary: whitespace, a newline, a comma, a semicolon, a parenthesis, or the end of the item. Otherwise the source is missing a separator. Adjacent strings are separate fields; they do not acquire C's automatic string concatenation.

<a id="raw-quotes"></a>
### 2.4 Triple-quoted text

Three matching single or double quotes open a raw quoted literal. It ends with a run of exactly three matching quotes. A run of four or more matching quotes stays inside the payload and contributes one fewer quote to the decoded value. One or two matching quotes are ordinary content.

````lmx
f("""a
) # part of the text
"""" stays data
b""", '''c
( # part of the text
'''' stays data
d''', tail)
````

The parentheses and `#` signs inside the literals are text. The four-quote runs are also content, while each final three-quote run closes its literal. Backslashes have no escape or line-splicing role, and the other kind of quote is ordinary content.

Raw quoted values may contain line breaks, NUL, colons, and characters that would otherwise be delimiters. They are length-bearing strings. Decoding may shorten the quote runs and normalise value line endings; the source graph retains the actual delimiters, spelling, and positions.

After the closing delimiter, ordinary boundaries apply, with `[` and `]` also admitted. A multiline literal is still one atom. Its use as a vertical child must obey the same level rules as any other atom.

<a id="block-text"></a>
### 2.5 Fence-delimited block text

For longer text, use a fence of 3–80 equals signs at column zero:

```lmx
doc:
====
alpha
=== literal content
beta
====
end: doc
```

The opening and closing fences must have exactly the same number of `=` characters. Only trailing horizontal whitespace is allowed on a fence; indentation, a title, or a comment would make it a different line. A fence with a different length is content. Block text does not nest, and a missing closing fence is an error.

The fences are not part of the value. The payload is raw, may contain NUL, and does not perform backslash decoding or triple-quote shortening. Value line endings are normalised. The fence does not change the source level: the resulting atom belongs to the currently open body, including an innermost short Frame.

Names such as `utf8`, `utf16`, and `utf32`, or other width markers, are ordinary method/data names. They are not extra lexical modes; their consumers validate encoding where required.

<a id="comments"></a>
## 3. Comments and disabled source

There are three different ways to keep nonexecuting material in source:

| Form | What it covers | Is its body parsed as LMX? |
| --- | --- | --- |
| `# text` | The rest of the physical line, or the current Mix document's end | No |
| `% item` | One item and its vertical body | Yes, for syntax |
| A column-zero `***` fence | Raw text through a matching fence | No |

A `#` outside a protected literal starts a line comment. Comments remain in the source representation. In a Mix document, its closing `}` also ends the comment; this is why `{#)}` is valid even though the comment contains `)`.

A `%` at the start of an item, after indentation, disables that item and its vertical body. A following space is optional. The disabled item retains its position and does not change the level. It does not execute or register ordinary definitions, but its syntax must still be valid: indentation, delimiters, literals, and closers are checked.

A raw comment fence contains 3–80 stars at column zero. Its closing fence has the same length; only trailing horizontal whitespace is allowed. Different-length fences are content, and the region does not nest. The payload is retained without parsing, so it may contain otherwise malformed LMX. A missing closing fence is a file error.

A comment-only line is **not a blank line**. That distinction matters because a real blank line completes a source block.

<a id="levels"></a>
## 4. Levels, boundaries, and completion

### 4.1 Source level is tree depth

A source level tells the parser where a field belongs in the tree. It is unrelated to execution levels such as L2 and L3.

The canonical notation uses leading dots:

```lmx
root:
. child:
. . value
```

The dot count gives the absolute level. Horizontal spaces within the canonical leading zone do not add levels.

The relaxed notation uses indentation:

```lmx
root:
    child:
        value
```

Its indentation stack remembers columns already introduced. A new deeper column opens one level, regardless of how many spaces it adds; dedenting returns to a known earlier column. Dotted closing markers can still be used.

Choose a consistent notation for an example. In relaxed source, a dot after indentation spaces can be an atom rather than a canonical leading-level dot. For example, the leading dots in an indented bounded body such as `call(` followed by `    . int: a b` are fields of that body, not an instruction to reinterpret the line as canonical notation.

An ordinary source step can increase by one level. It cannot jump two levels because the preceding physical line happened to contain two colon heads. A scalar item does not become a head merely because the next line is deeper.

### 4.2 Short tails and line breaks

A colon at level `N` opens a short tail at implicit level `N + 1`. Spaces and commas add fields while that tail remains open. A semicolon completes the short form at its current scan depth.

A single newline resets the level counter to the physical line just completed, not to its deepest inline head. The next visible level and the open contexts determine what follows. The newline alone is not a universal “close every colon” rule.

```lmx
r:
. twice:
. . 3
```

Here `3` belongs to `twice`. Compare the explicit boundary:

```lmx
r: twice:
. ---
. . 3
```

The marker is at its own written level. It closes the empty `twice` form, and the deeper continuation opens an anonymous sibling containing `3` within `r`. It is not attached to the deepest inline colon simply because that colon appeared last.

When an inline tail transitions into a new vertical child Structure, that Structure remains a separate field. It is not flattened into the earlier tail.

<a id="separators"></a>
### 4.3 Commas, semicolons, and positional skips

A comma separates fields and keeps an open short tail. A semicolon completes the current segment at its own depth, first finishing an open short form there.

In a headless bounded group, semicolon-separated segments become child Structures:

```lmx
(a bc d; efgh sdf; ddg g)
```

The result contains three anonymous groups with three, two, and two fields. The same segment rule applies in an indented colon body; a segment can span several nonblank lines at the same level. A compact call retains its argument-list contract. A typed rank initializer uses its own consumer contract to read semicolons as row boundaries.

Nested bounded regions own their separators. A semicolon inside a nested call or quoted literal does not split the outer region.

Repeated separators can express a skipped position where the consumer admits it: `a,,c`, `a;;c`, `a,;c`, and `a;,c`. A leading separator can skip the first position. A skip requires an allowed default; it is not a present empty group. One trailing separator is allowed, including at the document root.

<a id="bounded"></a>
### 4.4 Parentheses and square regions

Round groups, square regions, and Mix all use the common structural parser. Their contents retain nested heads, groups, source levels, comments, and literals.

A multiline bounded continuation stays deeper than its opening line; the matching closer can return to the opener's level. A deeper structural level inside a bounded body opens a nested anonymous Structure. A physical newline by itself does not make an Array row: the following level and explicit separators still matter.

A bounded group can also be a complete head:

```lmx
(): value
(Model): p
```

The first has an empty-group head; the second has the full group `(Model)` as its head. The parser does not discard that group. Whether the head is an admissible method or type belongs to its consumer.

A closing delimiter must match its own region. An inner `)` cannot close an outer pair across a Mix boundary. Quotes and comments protect their payload delimiters, but an actual unmatched pair is an error.

Square regions have several receiving roles: an Array type axis, an Array value, an index or slice, a named occurrence selector, or a square operation. The role is established before evaluating the region; there is no trial execution followed by a fallback to another reading.

<a id="markers"></a>
### 4.5 Visible boundaries and anonymous siblings

A line containing only one or more leading dots, with an optional admitted comment, is a structural marker. At level `K`, it completes or separates the current form. If the following line is at `K + 1`, it can open an anonymous Structure at `K`. One marker can therefore close the preceding form and introduce the next anonymous sibling.

A dash fence contains 3–80 hyphens after the leading zone, followed only by optional whitespace or a comment. It has no arguments and does not call a method. It cannot be used as a prefix before `else:`, `return:`, or another head. On a decrease it can complete several open levels down to its own written level.

An anonymous vertical form ends at a marker on its opening level, an ordinary item one level above, an admitted closer, a blank line, or EOF. Anonymous sibling sections at the same level need a visible boundary between them.

<a id="close"></a>
### 4.6 Named and terminal closers

An ordinary one-level dedent completes the current form. A larger decrease requires an admitted tail cutter, a blank full boundary, or EOF.

`end: target` is a named closer. Its target is a literal atom, not an expression. A method commonly admits its head name or a canonical declaration name as the target:

```lmx
[]: matrix
    1 2 3
end: matrix
```

Matching uses exact atom equality. If the same target is visible at different levels, the closing line's level selects its owner. An ambiguous, invisible, or invalid target is rejected. A signature declared with `::` does not thereby become a colon Frame that can be closed with `end: SignatureName`.

Bare `end` and `end target` are not ordinary source forms. A valid `end:` is structural completion, not a runtime instruction added to the body's fields, except where an explicit nonruntime profile provides its own contract.

A terminal `return:` written at the opening level of an executable Structure appends that return and completes the form. A return inside the body is an ordinary runtime instruction. Completion does not insert an implicit return.

An admitted `until:` can complete a postcondition loop. An anonymous inline loop belongs to its enclosing activation. A named Frame in DATA declares a Structure with a loop body and does not execute it merely by declaring it; a Frame in CODE invokes its head under the ordinary contract.

None of these closers can replace a missing `)`, `]`, or inner `}`.

### 4.7 A blank line completes the current block

A **blank physical line** contains nothing, or only spaces and tabs. It is recognised before comments are removed and only outside protected literal/comment payloads.

At such a boundary, all open short and vertical forms complete back to the current document's root. The parser uses a completion event below level zero, then resumes at root level zero. It retains the root and all existing fields. It does not add a field, a call, a return, or an anonymous Structure.

```lmx
first:
    item

second:
    other
```

`second` starts from the root. An indented continuation after the blank line cannot resume `first`; it must satisfy the ordinary rules from the new root context.

Leading and repeated blank lines are harmless. A line containing a comment or a dot marker is not blank. A blank line inside a raw string, exact identifier, block-text payload, or raw comment is payload, not an outer completion event. Disabled `%` bodies use the same syntax-validation rule.

An unmatched internal parenthesis, square bracket, or inner brace makes the blank boundary an error that identifies the opener. The parser does not skip the boundary or invent a closing delimiter. The outer wrapper of the current Mix document is exempt: a blank line completes its local block but does not replace the required closing `}`.

A single final newline is not an extra blank line. EOF completes the ordinary forms that admit EOF whether or not that newline is present; unfinished literals and bounded regions remain errors.

Printers must preserve these boundaries. Adding a decorative blank line inside an open form can change its tree. The useful round-trip condition is that parsing the printed source reconstructs the same Structures and groups.

<a id="operators"></a>
## 5. Expressions and operator arguments

### 5.1 Grouping comes before consumption

An expression keeps the same written graph as other source. A common semantic grouper selects **occurrences**: the particular fields that an operator will consume. Selection does not execute those fields.

An operator's shape determines its inputs:

| Shape | Inputs in order |
| --- | --- |
| Infix, between two sides | `left`, `depth`, `right` |
| Prefix, before its side | `depth`, `right` |
| Suffix, after its side | `left`, `depth` |

The bilateral template is checked before unilateral templates. Each side is one occurrence, which can itself be a group or an Array. Thus `(a b c) op (d e f)` supplies one group on each side after the internal operations have been handled. The method decides how to consume each group.

An absent side is absent; it is not represented by an invented empty argument vector. `depth` is a separate optional input, described [below](#operation-depth).

The compact spelling `a+b*c` is tokenised into names and operator tokens. A protected exact identifier stays one token. An operator can also be invoked through a method's published exact name, such as `` `+`(a; b) ``. Because exact names include backticks, this is a call to that exact key, not a general rule that removes quotes from names.

Attached updates have complete prefix or suffix forms: `++var`, `var++`, `--var`, and `var--`. Prefix/infix/suffix describe semantic shapes, not separate parsers.

### 5.2 Precedence and associativity

The following table runs from stronger to weaker binding:

| Level | Operations | Association |
| --- | --- | --- |
| Access | Call, index, field, suffix updates | Left to right |
| Power | `**`, priority 131 | Right to left |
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

Power and unary operations have a deliberate asymmetry:

```lmx
-2 ** 2       # -(2 ** 2)
2 ** -2       # 2 ** (-2)
a ** b ** c   # a ** (b ** c)
```

The minimum right priority for power is 131, retaining right association. Calls, indices, and field paths bind earlier.

Grouping does not turn lazy operations into eager ones. `0 && touch()` does not call `touch`. A writable destination, called a **PLACE**, is resolved once; a selected value is obtained when the consuming operation needs it.

<a id="expression-notation"></a>
### 5.3 Explicit left-to-right evaluation with `linear`

```lmx
int: normal 2 + 3 * 4
int: sequential linear(2 + 3 * 4)
```

The first result is `14`. The second is `20`: `linear` groups the expression from left to right without comparing priorities at its own level. Explicit nested groups keep their boundaries. Argument roles and short-circuit behaviour remain the method's ordinary contracts.

`linear` is an ordinary method, not a global source mode. Likewise, `sys\priority` reads an available operator's ready priority; it does not run the implementation to discover one. `sys\name` consumes a written name through a NAME contract. These operations do not invent missing template fields.

### 5.4 Assignment and declaration are different forms

`:=` assigns, while `=` compares. `.:` is a distinct slice-assignment operation. These and compound assignments are whole operator tokens; their punctuation is not split into a head/body colon.

```lmx
i := 5
```

This assigns to a place. `i: 5` is a structural Frame whose meaning depends on `i`'s method contract; it is not a second spelling for assignment. Declaring a second variable of the same name at one level is an error, while executing the same source declaration again is permitted.

<a id="receiver-library-syntax"></a>
### 5.5 Callable type descriptions

`::` is one token recognised before a single colon. It takes a raw name on the left and **one complete DATA description** on the right:

```lmx
SumSignature :: (int: a; int: b; return: int)
```

The group is a description, not a body being executed to extract its signature. Signature identity retains the requirements of every frame variable, including a computed declaration represented by a Structure. It ignores variable names and initializers; nested ordinary Structure definitions do not add positional inputs. Extraction does not run initializers.

`Name :: A B` does not place `A B` into one right description automatically. Write `Name :: (A B)` when one group is intended.

The `->` constructor provides a type-oriented description of the same kind of callable signature. Here **TYPE** means a complete type requirement. Inputs come first; the last TYPE is the result:

```lmx
int -> (int int)
f :: int -> (int int)
```

`->` has addition priority and `::` has assignment priority, so the second form groups as `f :: (int -> (int int))`. A nested result such as `int -> (int -> int)` remains one callable result type; its internal fields do not expand into the outer signature. The explicit method form `` `->`(int; int; int) `` keeps its own ordinary call contract.

The two signature-description forms can be used interchangeably under the shared signature contract. The named `Name :: DATA` form retains its own declaration and `call` relationship; parameter labels do not change positional type compatibility.

<a id="postfix-pattern-grammar"></a>
### 5.6 Library names remain ordinary expressions

Names such as `satisfies`, sequence methods, and Pattern operations resolve in the ordinary namespace. They do not introduce a new source grammar or an argument parser.

A **Pattern** describes a rule for matching a sequence. In Pattern expressions, `then` has addition priority; `times`, `atLeast`, `atMost`, and `optional` have multiplication priority. The existing `|` keeps its priority and can select a Pattern operation. Arity is checked after grouping. These rules add method behaviour to the common expression mechanism, rather than a new syntax for lists or patterns.

<a id="paths"></a>
## 6. Addresses, paths, and receiving roles

### 6.1 Establish the role first

A consumer can require different things from a written occurrence:

| Role | What the consumer receives |
| --- | --- |
| NAME | The written declaration or lookup name |
| TYPE | A complete type requirement |
| VALUE | A value obtained from an expression |
| PLACE | The identity of a writable destination |
| DATA | A retained Structure to inspect or use as data |
| RAW | A retained expression under the method's own evaluation contract |

This explains why the same symbol can have related but distinct uses. In TYPE, `@Model` constructs a reference type. In VALUE, `@model` obtains an address. The parser preserves the written form, and the receiving role is established before lookup or execution; it is not chosen by trying alternatives until one succeeds.

```lmx
@: ptr @myModel
@Model: checkedPtr @myModel
@int: p @value
```

The first declares a void pointer. The second requires a target satisfying `Model`. The third requires an `int` target. In each case the declared name is NAME and the initializer is VALUE.

The bare `myModel` is an lmx link, not an ordinary pointer initializer. `@link` yields an ordinary pointer to the linked target with the same address value; it is not the address of a separate link cell and does not add a pointer level. An ordinary pointer and an lmx link retain their different sequence behaviour.

### 6.2 Following a path

| Source | Role |
| --- | --- |
| `@x` | Obtain the address of `x` in VALUE |
| `\x` | Dereference without invoking code |
| `x\field` | Follow a Structure field path |
| `S[i]` | Select a physical Structure slot as a reference `@` |
| `s\[N]field` | Select occurrence `N` of the name `field` |

Field and index chains bind more tightly than prefix operations. LMX field paths use `\`, not C's `.` or `->`.

The bare `node` denotes the lexical node and stays fixed in nested bodies. It is not an alias for a dynamically selected namespace, the current DATA method, or the current stream.

A named occurrence number is zero-based and selects among same-name fields at the Structure's root level. Bare `s\field` is valid only when exactly one such occurrence exists. Ordinary same-name Structures, including those obtained from streams, can retain several occurrences; the prohibition on duplicate variable declarations at one level is a separate rule.

A graph path is different from a dense multidimensional Array index:

| Named path | Corresponding path through Structure slots |
| --- | --- |
| `struct\struct2\field` | `struct[i]\[j]` |
| `struct\struct2\field[k]` | `struct[i]\[j]\[k]` |

The backslashes keep the graph steps distinct. They do not create adjacent logical axes of one flat Array.

### 6.3 Index bounds and pointers

A scalar Array index is nonnegative and must be in range. A known negative index is diagnosed during preparation. L3 and interpreted L2 check a reached computed index. Native L2 does not add automatic bounds checks, but an out-of-range access is still invalid.

Backward movement from an existing address is expressed as pointer arithmetic within its valid storage:

```lmx
@int: p @values[1]
\(p - 1)
```

Negative slice bounds have a different, explicitly defined meaning: they count from the end. They do not make a negative scalar index valid.

Pointers transparently support admitted operations of their Array, Structure, or callable target. An Array right-hand side assigned through an Array pointer copies into the target's existing storage with the required shape. Ordinary pointer or numeric address candidates follow pointer admission; address zero uses that same contract. Grouping does not pre-execute the right-hand side.

<a id="array-rank-and-values"></a>
## 7. Array types, values, and shape

### 7.1 Read a type from the outside towards its base

A type requirement can be built with prefixes. `[]` adds an Array axis whose extent is unspecified; `[N]` adds an axis of extent `N`; `@` adds a pointer level. The complete order is retained:

| TYPE | Reading |
| --- | --- |
| `[]int` | One Array axis, with `int` elements |
| `[]@int` | An Array of pointers to `int` |
| `@[]int` | A pointer to an Array of `int` |
| `[][]int` | Two Array axes with unspecified extents |
| `[][3]int` | Two axes; the inner extent is 3 |
| `[2][5]int` | Two axes with shape `[2, 5]`, ten elements |

**Rank** is the number of logical Array axes. **Extent** is the size of one axis. **Length** is the number of elements in flat storage. An Array with several axes is still one flat value; the prefixes do not allocate a chain of row objects.

A complete TYPE returns a canonical **TypeRef**, a reference to the shared type description, without needing a colon. Adding `: NAME` uses that type as the head of a declaration. Suffixes such as `T[]` and `T@` are not alternate type spellings.

The following forms have different roles:

| Source | Meaning in the stated context |
| --- | --- |
| `[5]type` | TYPE of an Array with extent 5 |
| `type[5]` | Index 5 of an existing value |
| `struct\[5]type` | Occurrence 5 of the field named `type` |
| `[5]type: args` | A typed declaration |
| `type[5]: args` | Invocation of the selected target under its contract |
| `type[5] := value` | Assignment to the selected PLACE |

The colon does not force every compound head to become a type. A fully specified context selects its contract before effects; unresolved competing contracts are diagnosed before execution.

<a id="dynamic-type-postfix"></a>
### 7.2 Calculated ranks, pointer depths, and extent vectors

A group attached to a TYPE prefix parameterises that prefix:

| Form | Requirement |
| --- | --- |
| `[](N)T` | `N` unspecified Array axes before `T` |
| `@(N)T` | `N` pointer levels before `T` |
| `[](sizes)T` | Exact extents supplied by a nonempty one-dimensional integer Array |

```lmx
[](3)int: volume
@(2)int: ptr_to_ptr
[](R)@(P)int: pointers
@(P)[](R)int: arrayPtr
[]([2 3])int: rectangle
```

`[](3)int` is the same requirement as `[][][]int`. `@(2)int` is `@@int`. The fourth example is a pointer chain to an Array, while the third is an Array whose elements have pointer depth `P`. `[]([2 3])int` is `[2][3]int`.

An integer count is an ordinary expression, evaluated once when its TYPE is consumed in the original context. It must be positive, finite, and supported by available resources. Zero and negative counts do not create rank-zero Arrays or erase a type. Counts are not capacity or element length.

An extent vector is also obtained once, then normalised into the common TypeRef from outer to inner axis. For example, after `[]int: sizes [2 2 3 3]`, `[](sizes)T` has the same type requirement as `[2][2][3][3]T`.

A base element type is optional. For an untyped Array `[]`, the implied element size is `sizeof(unsigned char)`: one C byte. Arbitrary flat data can be copied into this byte storage byte by byte, without requiring a particular source element type. This does not make `[]` an Array of references: `[]@` and `[]lmx` explicitly describe their own element types.

In TYPE, `[](3)` is a complete void-Array requirement with three unspecified axes and the same implied byte-sized element storage. `[](2)@(3)` and `[][]@@@` instead describe the same Array type with an explicit three-level address requirement for each element. Omitting the base of `[]([2 3])` retains those two fixed extents and the untyped byte-sized storage. Rank, bounds, and the fixed or dynamic storage rules still follow the written axes.

A group attached to a TYPE prefix is always a count or extent vector, not a parenthesised base type. Write `[]Model` for an Array of `Model`; `[](R)Model` means `R` axes with that base requirement.

Receiving role still matters. In a completed compact declaration, `@(name)` and `[](name)` keep the NAME contract of `@: name` and `[]: name`. In TYPE, the same attached group is the prefix parameter even when no following base type is written. A following base is not what makes the parser recognise a count.

<a id="sized-array-postfix"></a>
### 7.3 Exact extents are full expressions

The expression inside `[E]T` supplies one extent. It can contain names, calls, nested groups, indices, slices, and conditional expressions:

```lmx
[][sizes[axis]]int: matrix
[][length(row)]int: rows
[rows()][cols + 1]int: table
```

The names in these examples stand for ordinary available values and methods. The inner `sizes[axis]` is an index expression, not another type axis. Each written extent expression is obtained once, left to right, before initializer elements are admitted.

An extent must produce one finite nonnegative integer. Unlike a prefix count, it may be zero. Missing, multiple, fractional, or negative results are errors. Size arithmetic must not overflow into an apparently valid smaller element count.

This distinction is worth keeping visible:

| Form | Meaning of `N` | May `N` be zero? |
| --- | --- | --- |
| `[N]T` | One axis's extent | Yes |
| `[](N)T` | Number of unspecified axes | No |
| `@(N)T` | Pointer depth | No |

### 7.4 Square values and typed initializers

In VALUE, a standalone square region constructs one anonymous Array:

```lmx
[1 2 3]
[arr2]
[]
```

The first contains three supplied elements. `[arr2]` contains the supplied Array as one whole element rather than flattening it. `[]` is a present empty value. An unconstrained square value has the anonymous construction contract of `[]@: data`; a typed initializer uses its receiving element requirement directly, without first constructing a universal intermediate Array for conversion.

For a typed multidimensional initializer, semicolons at the current level end rows. Explicit row groups express the same input shape:

```lmx
[][]int: [1 2; 3 4; 5 6]
[][]int: [[1 2] [3 4] [5 6]]
```

Each supplies six elements through three rows of length two. The method checks rectangularity and obtains elements once in source order, then flattens the rows into storage. Different row lengths are rejected by the translator/interpreter's shape checks, not by a separate P0 grammar or a new class of catchable language exceptions.

Ordinary DATA fields do not have a universal rectangularity requirement:

```lmx
Struct: [a b c] [a b d] [a b c d]
Struct: (a b c) (a b d) (a b c d)
```

These forms preserve three equivalent anonymous fields of lengths 3, 3, and 4. That equivalence belongs to their DATA contract. It does not make square VALUE construction, round grouping, TYPE axes, and INDEX suffixes interchangeable everywhere.

### 7.5 What shape is retained

Initializer rows validate the input; they do **not** silently become persistent axis metadata.

```lmx
[][3]int: a [1 2 3 4 5 6]
[][]int: b [1 2 3; 4 5 6]
[2][3]int: c [1 2 3; 4 5 6]
```

The data order is the same. The requirements differ:

- `a` retains an inner extent of 3. Its one unknown extent can be derived as `6 / 3`.
- `b` retains two unknown extents. The input rows do not choose a runtime shape of `[2, 3]` over another factorisation.
- `c` retains the complete shape `[2, 3]` in its TYPE.

A flat initializer with several unknown axes is valid. Only an operation that needs those undetermined axes diagnoses the missing shape; flat operations remain available. One unknown axis can be inferred when length divides exactly by the positive product of known extents.

`[][3]int: [1 2 3 4 5]` is invalid. The system does not pad with zeros or truncate elements to repair the shape. `[0][]int: []` and `[][0]int: []` are valid incomplete zero shapes; the other axis is not guessed. `[2][0]int: []` is fully specified.

A normal newline in a bounded initializer is whitespace, not a row delimiter or declaration boundary. The common level rules still apply: a genuine deeper level introduces a nested Structure. Use semicolons or explicit groups when row boundaries matter.

### 7.6 Storage, type identity, and indexing

Consuming an Array declaration creates a real descriptor even without an initializer. There is no uninitialised-Array state analogous to an uninitialised primitive.

If all extents are explicit, including zero, the Array immediately gets fixed-size storage with no capacity field. If any extent is unspecified, it gets dynamic storage with reserve proportional to the declared axes; no numeric reserve multiplier is prescribed. A separate reserve entry may be absent when dynamic capacity equals length. Allocating storage does not automatically initialise its primitive elements.

Mentioning an Array TYPE interns its description, including behind a pointer. Declaring a pointer alone does not allocate its target Array or a chain of target objects.

Type identity includes the complete ordered requirement. Thus `[][]int` and `[](2)int` share a TypeRef, while `[2][3]int` and `[3][2]int` differ despite both allowing six elements. Names, initializer rows, current length, and reserve do not enter that identity. Admission of a more specific value by a more general requirement does not change either type; the reverse direction is not thereby allowed. Array assignment copies data into existing storage with the required exact shape.

`arr[k]` accesses one flat element at any rank. A complete adjacent scalar chain such as `arr[i][j][k]` addresses coordinates of one flat Array; L3 combines it into one linear index and one length check. A chain containing slices uses the retained axes. A single index/slice suffix provides flat one-dimensional access by length without changing the source Array's rank or creating a reshape.

`sys\descriptor(sys\typeof(obj))` is an ordinary nested call. The TypeRef obtained by `typeof` already points to the canonical system TYPE Structure, and the applicable descriptor contract returns it. Passing an ordinary Array or Structure to `descriptor` retains its contract returning the three addresses of its actual header fields. No per-instance type description or raw-address cast is implied by the syntax.

<a id="conditional-slice-grammar"></a>
## 8. Conditionals, slices, and operation depth

### 8.1 A conditional keeps its branches unevaluated

```lmx
a ? b : c
```

This is one conditional operation `?:`. At each structural level, a colon first closes the nearest pending `?`; only an unclaimed colon can act as a slice separator or a head/body separator. Nested groups, Frames, Mix regions, and protected literals have their own contexts.

The parser retains both branches. The common grouping provides one condition and the two branch occurrences under the conditional's contract; the ordinary form leaves depth absent. Only the selected branch is consumed. The method form `` `?:`(a; b; c) `` uses the same lazy body.

Conditional priority lies below `||` and above assignment, with right association.

### 8.2 Slices have their own colon context

Within an INDEX suffix, one or two current-level colons not claimed by a conditional separate `start`, `stop`, and `step`:

```lmx
values[lo():hi():step()]
values[::2]
values[::-1]
values[flag ? 1 : 2:6]
values[(flag ? 1 : 2):6]
```

Each present bound is a complete expression. A missing field is absent, not numeric zero, an empty group, or a request to fill in an argument dynamically. Negative slice bounds count from the end; a negative scalar Array index remains invalid.

`a[::2]` contains two slice separators. This local rule does not change the `::` signature operator in a nested ordinary group or outside INDEX. Likewise, `:=` and `.:` remain whole tokens.

<a id="operation-depth"></a>
### 8.3 Supplying an operation depth

The attached modifier has the form `.(expression)op`:

| Source | Base operation | Supplied depth |
| --- | --- | --- |
| `a + b` | `+` | Absent: the method's normal policy |
| `a .(0)+ b` | `+` | Integer 0 |
| `a .(d + 1)+ b` | `+` | Result of `d + 1` |
| `a .(2)[*] b` | `[*]` | Integer 2 |
| `.(d)myFunc(A; B)` | `myFunc` | Result of `d` |

The modifier is a complete common expression region. Its value is obtained once when the operation is demanded. If an enclosing lazy branch is not selected, the depth expression has no effects.

For standard Array traversal over rank `K`, zero means maximum depth: all `K` logical axes are traversed. A positive `d` traverses the first `d` axes and supplies cells of rank `K − d`. A depth greater than `K` is rejected rather than clipped. Standard traversal rejects negative depths; the general integer transport does not. A custom method can assign an explicit meaning to `-1`, such as a mode or count.

Applying a base operation to each selected cell is called **Map**. The base operation receives that cell without a second automatic traversal. On a matrix, depth 1 supplies rows; a scalar-only `+` therefore does not automatically descend into each row again. Depth 2, or 0, supplies scalar elements. A method that accepts a whole row can explicitly perform further operations in its own body.

Absent depth retains the selected method's policy. Ordinary elementwise arithmetic normally traverses to scalar cells, so its default agrees with explicit zero. Whole-Array square operations, reductions, and DATA/TYPE/RAW consumers keep their own defaults. `A [*] B` can consume whole Arrays, while `A .(0)[*] B` selects scalar cells first and must satisfy the selected base method's admission rules.

The input order remains `left, depth, right`. An absent left side is not filled from `right`, and depth is not taken from a right-hand argument. An admitting method can accept a named argument such as `` `+`(a; b; depth := 1) ``. A wrapped function's own parameter named `depth` and an outer operator modifier have different owners.

The accepted attached spelling is `.(expression)op`; `.op`, `..op`, and `...op` are not substitutes. The modifier does not alter the operator's exact name, number of sides, or source grouping.

### 8.4 Assignment of Arrays and slices

`:=` performs the ordinary elementwise assignment contract, including admitted scalar filling. An Array right-hand side must match the destination shape exactly. `.:` performs slice assignment with **broadcasting**: right-hand axes align with destination axes starting from the last axis, and each aligned extent must match or be 1. This allows a length-3 row to fill a matrix of shape `[2, 3]` without changing the destination's shape. `.:` is a separate operation, not `:=` with depth 1.

```lmx
(a b c) := (b c a)
values[::-1] := values
values[:] := 0
matrix[:][:] .: row
```

The first form has one group on each side. The required right-hand values are preserved before writes, allowing the permutation without overwriting values that are still needed. The same preservation matters for overlapping Array assignments. Ordinary comparison remains `=`.

### 8.5 Square operation forms

Compact `[op …]` is recognised from its complete designator and configuration. A space immediately after the opening bracket, as in `[ op]`, preserves the ordinary group grammar. Once recognised, a square operation must be legal in that position: `A [*1:0] B` is an operation form, while `[*1:0]int: a` cannot use that operation as a TYPE prefix.

| Form | Axis-rule list | Declared operation |
| --- | --- | --- |
| `A [*] B` | Absent | Default matrix product |
| `A [* -> 1 0] B` | Absent | Default product with output permutation |
| `A [* ()] B` | Present and empty | Explicit indexed outer product |
| `A [* 1:0] B` | Present | Indexed product with default summation |
| `A [+ 1:0; reduce := min] B` | Present | Indexed addition with an explicit `min` reducer |
| `A [/] B` | Absent | Whole right solve |
| `A [/ 0=0] B` | Present | Declared indexed division |
| `[+ 1:] A` / `[* 1:] A` | Present | Unary sum / product |

An option or an output `->` does not manufacture an axis-rule list. In particular, an absent list and an explicitly empty list have different contracts. Unary `[* -> ...] A` follows its declared geometric contract rather than selecting an algorithm by trial execution.

Ordinary `*` on Arrays is elementwise; matrix multiplication uses `[*]`. A Structure represented as `[]@` participates under the actual types of its elements. A returned Array is one actual value, not an extra sequence of right arguments.

The square notation and an explicit call to the exact method `` `[]` `` share one contract for argument preparation. That exact key contains bytes `60 5B 5D 60`, including the backticks. Its configuration consists of ordinary Structures and method references.

The square parser owns only its current-level separators and closing `]`. Nested expressions, parentheses, squares, Mix, and literals are delegated to the common parser, which returns the precise continuation position. It does not scan ahead independently for a nested `}`.

`fuse(expression)` is an ordinary RAW method. Syntax alone does not establish whether fusion is admitted. Its initial executor profile is Scalar/Map with a fresh result; reductions, contractions, and merged stores require their own supported profiles.

<a id="mix"></a>
## 9. Mix and overlapping markup

### 9.1 A local document inside braces

`{...}` is a bounded **Mix** form. Its contents are parsed as a local document with root level zero, regardless of the column of its opening brace. It uses the same names, literals, comments, levels, and nested forms as ordinary source.

```lmx
item: {color: red} value
item: value {color: red}
```

Each Mix tree is retained as a Structure with a Mix flag and its source span. Its internal newlines do not generate outer level events. A blank line completes the current local block without closing the surrounding document or replacing its required `}`.

Mix is parsed content, not a comment. These examples have unmatched delimiters and are errors:

```lmx
x: a {)} b
x: a {(} b
f(a {)} b)
```

A quoted `}` is payload. A line comment within Mix ends at the physical newline or the document's closing `}`, so `{#)}` is valid.

### 9.2 Placement and attachment

An inline or trailing Mix is part of the current field sequence. A leading Mix before an ordinary item is placed before it at that item's level:

```lmx
{color: red}    item: value
```

In relaxed notation, the width of a leading Mix can occupy part of the indentation. Canonical dotted notation still takes its level from the dots.

Column-zero lines consisting only of Mix forms are queued in order and attached to the next ordinary item. At a blank full boundary or EOF, the queue is resolved into the current context or document end. It is never carried into the next blank-separated block. Other standalone Mix lines follow the normal level rules.

An ordinary program consumer can skip Mix nodes. A document consumer can turn them into intervals. Merely parsing a Mix does not execute it or substitute its value into text.

<a id="mix-overlay"></a>
### 9.3 Intervals can overlap

In the document-overlay profile, `{color: red}` opens a record with head `color` and closing value `red`. `{end}` closes the latest active explicit record. `{end: name}` closes the latest active record with that closing value, independently of its head.

```lmx
{color: red}
{color: green}
text
{end: red}
{end: green}
```

Closing `red` leaves the later `green` interval active. This permits overlaps rather than forcing every annotation into one nested tree. If several records share a closing value, the latest matching one is selected.

The full set or chain of active records is preserved. A renderer can choose the most recent visible value without erasing the other records. At the document/profile boundary, an unclosed record remains accounted for; the profile decides whether it is diagnosed or extends to the end.

`{end}` is a form of this explicit Mix profile. Its validity does not make bare `end` a valid ordinary LMX item.

### 9.4 Mix inside strings

After the outer string payload has been delimited, the same Mix scanner can identify embedded marks. They do not shorten the string value, change its literal boundary, or enter the outer document's active annotation context.

```lmx
x: "text{)}text{mix}"
```

The malformed `{)}` produces no Mix tree and does not invalidate the string. The valid `{mix}` produces its own tree linked to the string atom and a displayed-character position. This tolerance is specific to scanning inside an already established string payload; ordinary source Mix must be syntactically valid.

Positions in displayed string text count a non-BMP character such as 🙂 as one character, not two UTF-16 code units. String-local marks have an isolated active-record context.

<a id="foreign"></a>
## 10. C, Python, and execution profiles

### 10.1 Explicit Python names

In L2 and L3, `py.` directs an access to the selected Python session:

```lmx
py.math.sqrt(9)
```

The structural parser keeps the full head `py.math.sqrt` and an ordinary LMX argument group. A dot within the foreign target stays part of that target; whitespace ends the compact token. The exact identifier `` `py.abs` `` is a literal LMX name instead.

Name lookup, attribute access, and invocation occur when execution reaches the Python operation. An available Python name need not have existed when the LMX source was translated. Preparation retains the arguments until that reached operation. `installPython` and `openPython` are ordinary methods; the prefix does not introduce a second argument grammar.

### 10.2 Explicit C names

`c.name` is an explicit C surface form. Its compact token continues until an LMX boundary: horizontal whitespace, newline, `,`, `;`, `(`, `)`, `:`, a comment start, or the item's end. Further dots stay on the C surface, while calls and indices use the common bounded forms.

C names do not require individual parser registration. In an evaluated call, C functions and macros receive evaluated L2 values rather than snippets of L2 expression text. Literal `c.sizeof` has its C-operator contract; an arbitrary macro that expands into `sizeof` does not inherit that special role.

Heads such as `int`, `char`, and `size_t` do not require `c.`. An unresolved ordinary name does not automatically become a C name. The prefix is not a general grammar for C declarators, labels, or tags.

`C:` separately consumes explicitly supplied string text under its contract. A string is not code merely because it appears inside `L1:`, `L2:`, or `L3:`.

### 10.3 Profiles use the same source model

A file is itself a Structure, and its extension supplies its outer profile. `L2` is a method: an `L2:` Frame remains in the graph while its consumer selects the code level. A `.lm2` file is treated as wrapped in that method. The words `L1` and `L3` do not select a profile merely by being written; they resolve as ordinary names.

Method libraries and execution profiles add consuming contracts, not extra kinds of source node.

<a id="automaton"></a>
## 11. Source positions and the parser model

<a id="positions"></a>
### 11.1 Three kinds of position

A byte offset in source, a character index within a token, and a position in displayed text answer different questions. Code that navigates or edits source must preserve the distinction.

| Source break | Source bytes | Physical line breaks |
| --- | --- | --- |
| LF | 1 | 1 |
| CR | 1 | 1 |
| CRLF | 2 | 1 |

For the source bytes `a CR LF b`, `b` has byte offset 3 and is at line 2, column 1. The LF inside CRLF follows the CR in source coordinates even though the pair is one physical break. Ranges have an exclusive end: if a range ends between CR and LF, its contained CR counts as one break within that range.

The input buffer is not rewritten to normalise its source bytes. A decoded string value can normalise line breaks independently, and generated text uses LF. Protected literal line breaks do not create outer source-level events.

### 11.2 One parser with local contexts

P0 can be described by a state, incoming events, transition rules, and an output graph. Its state retains:

- the source position and span base;
- the lexical mode;
- the normalised level;
- the stack of open forms;
- the output insertion cursor.

The lexical modes are ordinary source, C-style quoted text, exact identifier, raw triple-quoted text, block text, raw comment, and line comment. Delimiters, colons, level dots, and closer words inside a protected mode are payload until that mode ends.

The form stack distinguishes a document root, a vertical form at level `K`, a short head at `N` with body level `N + 1`, a round/index region with its opening base, and a Mix document with local root zero. Mix itself is a bounded context, not a lexical comment mode.

Events include a source level, an atom or head, a colon, a conditional question mark, ordinary newline, blank-line completion, separators, opening/closing delimiters, an admitted tail cutter, and EOF. The earlier chapters define their transitions.

Every structural `[` enters the same delegated square component. That component recognises its own role and separators, then delegates complete expressions and nested regions back to P0. It resumes from the returned position rather than independently guessing the end of a nested region. All expression consumers subsequently use the same semantic grouper over the retained graph.

Full parsing and resumption from a saved state use this same model. Source spans, nested-document boundaries, token state, and the complete graph of a Mix region survive resumption. Live source bindings belong to their document owner.

The result contains Structures, Frames, atoms, Mix flags, and source spans. P0 does not resolve functions, intern semantic types, allocate runtime Arrays, or execute initializers.

<a id="fixtures"></a>
### 11.3 Useful boundary checks when reading source

| Situation | Result |
| --- | --- |
| `)` or `#` inside raw quoted text | Literal payload |
| A different-length `===` fence inside block text | Literal payload |
| A `%` body with an unmatched bracket | Syntax error despite disabled execution |
| A star-fenced raw comment with unmatched brackets inside | Retained unparsed comment payload |
| A real blank line in an open short/vertical block | Completion to the local document root |
| A blank line inside a literal | Literal payload |
| A blank line with an unmatched internal bounded opener | Error at the boundary, retaining the opener's location |
| A malformed ordinary Mix | Syntax error |
| A malformed Mix candidate inside an already delimited string | No Mix tree for that candidate; string retained |
| EOF without a final LF | Normal completion if all required delimiters are present |

These checks also guide source printers and editors: preserve the structure, not just a visually similar arrangement of words.

<a id="ebnf"></a>
## 12. Formal reference

### 12.1 Surface forms

The following EBNF is a compact reference to the rules above. Names in uppercase describe parser events or receiving contexts; they are not extra source keywords. The level rules, literal shielding, conditional-colon ownership, and blank-line completion remain part of the definition. They cannot be replaced by treating every newline as generic whitespace.

```ebnf
program              = { blank_line | physical_item } ;
physical_item        = raw_comment_block | block_text | logical_line ;
logical_line         = source_level, line_content, (newline | EOF) ;
blank_line           = horizontal_space, newline, BLANK_LINE ;
horizontal_space     = { " " | TAB } ;

line_content         = dot_marker, [line_comment]
                     | line_comment
                     | disabled_item, [line_comment]
                     | item_sequence, [line_comment] ;
line_comment         = "#", text_to_newline_or_document_end ;
disabled_item        = "%", item_sequence ;
item_sequence        = source_item, { ";", source_item }, [";"] ;
source_item          = colon_frame | structural_value | bare_name_atom ;

colon_frame          = head, ":", [short_tail] ;
short_tail           = short_field, {field_separator, short_field}, [","] ;
field_separator      = nonempty_horizontal_space | "," ;
short_field          = colon_frame | structural_value ;
compact_frame        = head, "(", [argument_list], ")" ;

head                 = {type_prefix}, head_base
                     | type_prefix, {type_prefix}
                     | retained_composed_head ;
head_base            = bare_identifier | exact_identifier | foreign_head
                     | symbolic_head | square_declaration_head
                     | round_structure ;
foreign_head         = ("c." | "py."), compact_foreign_tail ;

type_prefix          = array_axis | array_axes_parameter
                     | pointer_prefix | pointer_count ;
array_axis           = "[", [expression], "]" ;
array_axes_parameter = "[]", "(", expression, ")" ;
pointer_prefix       = "@" ;
pointer_count        = "@", "(", expression, ")" ;

argument_list        = bounded_item, {bounded_separator, bounded_item},
                       [bounded_separator] ;
bounded_item         = colon_frame | structural_value | bare_name_atom ;
bounded_separator    = nonempty_horizontal_space | "," | ";"
                     | NEWLINE_WITH_SOURCE_LEVEL ;
round_structure      = "(", [argument_list | vertical_body], ")" ;
vertical_body        = newline, source_line, {source_line} ;

structural_value     = compact_frame | round_structure | square_form
                     | accessed_target | mix_structure | atom ;
accessed_target      = admitted_target, access_suffix, {access_suffix} ;
access_suffix        = index_suffix | path_step ;
index_suffix         = "[", index_body, "]" ;
path_step            = "\", name
                     | "\", index_suffix
                     | "\", "[", expression, "]", name ;
index_body           = expression
                     | [expression], ":", [expression], [":", [expression]] ;

square_form          = "[", square_body(receiving_context), "]" ;
square_body(TYPE)    = [expression] ;
square_body(DATA)    = [argument_list | vertical_body] ;
square_body(VALUE)   = [argument_list | vertical_body] ;
square_body(INDEX)   = index_body ;
square_body(OCCURRENCE) = expression ;
square_body(OPERATION) = operation_designator, [axis_rules],
                         [output_permutation], {ordinary_option} ;

mix_structure        = "{", local_document_at_level_zero, "}" ;
expression           = retained_expression_region ;
depth_modifier       = ".(", expression, ")", operation ;

atom                 = bare_identifier | exact_identifier | numeric_literal
                     | quoted_literal | raw_quoted_literal | block_text
                     | admitted_symbolic_atom ;
```

The productions are read with these contextual rules:

1. A colon Frame assembles its inline tail and admitted following vertical children into one body. A physical newline leaves completion to the next level event; a blank line completes all open short/vertical forms to the local root.
2. Semicolons finish an open short form at the current scan depth. Commas remain field separators. Positional skips are admitted only by a consumer with the necessary defaults.
3. Inline colon forms remain available inside bounded groups. A bounded continuation obeys the common source levels; its matching closer may return to the opener's level.
4. The complete compact square-operation production is recognised before other square categories, then checked against its enclosing position. A leading operator character alone is insufficient. Whitespace before the designator keeps the ordinary group grammar.
5. A pending conditional consumes its own colon first. At an INDEX region's own level, `::` can supply two slice separators; nested ordinary `::` remains a signature operator. `:=` and `.:` are never split.
6. A TYPE group attached after `[]` supplies a rank or extent vector; after `@` it supplies pointer depth. A following base is optional. Compact declaration NAME consumption remains a distinct contract outside TYPE.
7. Protected literals and comments shield their payload. Each raw block fence has an exact matching length from 3 through 80 and starts at column zero.
8. A bare name stays an atom. P0 does not ask whether it is a registered nullary method or silently turn it into a call.

For raw regions, the matching-fence rule can be written separately:

```ebnf
block_text           = equals_fence(N), horizontal_space, newline,
                       raw_payload,
                       equals_fence(N), horizontal_space, line_end ;
raw_comment_block    = star_fence(N), horizontal_space, newline,
                       unparsed_payload,
                       star_fence(N), horizontal_space, line_end ;
line_end             = newline | EOF ;
```

Here each fence consists of exactly `N` matching characters at column zero, with `3 ≤ N ≤ 80`. Fence detection is line-based; a different-length fence belongs to the payload.

<a id="normal-form"></a>
### 12.2 The structural result

This schema describes the result of parsing, not another source language. `Frame(...)` and `Structure(...)` are explanatory constructors:

```text
SourceFile
    = RootBlock

RootBlock
    = Structure(ordered BlockElements at level 0)

BlockElement
    = FrameElement
    | ValueElement
    | ExpressionStructure
    | AnonymousStructure
    | MixStructure

FrameElement
    = Frame(CompleteHead, BodyStructure, Completion)

CompleteHead
    = BareIdentifier
    | ExactIdentifier
    | SymbolicHead
    | ProfileHeadPath
    | RetainedComposedHead

BodyStructure
    = Structure(ordered Fields)

Field
    = FrameElement
    | ValueElement
    | ExpressionStructure
    | BoundedStructure
    | AnonymousStructure
    | MixStructure

ValueElement
    = NumericLiteral
    | StringLiteral
    | BareIdentifier
    | ExactIdentifier
    | AdmittedSymbolicAtom

BoundedStructure
    = Structure(ordered BoundedElements, MatchingCompletion)

AnonymousStructure at level K
    = Structure(ordered BlockElements at level K + 1)

MixStructure
    = Structure(local RootBlock, MixFlag, SourceSpan)
```

`Completion` records the appropriate structural boundary separately from fields. A matching bracket, an ordinary dedent, a blank full boundary, EOF, and a method-admitted closer keep their distinct roles. An ordinary lower-level item remains an ordinary item after it completes the preceding form; its text does not become a closing method.

The complete written head survives parsing. Type normalisation, canonical TypeRef interning, actual-sequence processing, and execution belong to consumers of this model.

### Reading further

[Language semantics](LMX_semantics.en.md) develops the meaning of Structures, calls, types, and storage. The [practical guide](LMX_semantics_guide.en.md) connects these rules through examples. The original references are the [source grammar](https://github.com/michael0xf/LMX/blob/main/docs/spec/LMX_grammar.en.md), [source semantics](https://github.com/michael0xf/LMX/blob/main/docs/spec/LMX_semantics.en.md), and [source guide](https://github.com/michael0xf/LMX/blob/main/docs/spec/LMX_semantics_guide.en.md).
