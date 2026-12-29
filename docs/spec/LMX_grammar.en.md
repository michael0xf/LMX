# LMX grammar

<a id="graph-records-and-execution"></a>
Lingvamyxa (LMX) uses one notation for data and programs. Its basic unit is a structure: an ordered collection of fields that can contain values and other structures. Their connections form a graph.

The program that reads the notation, the **parser**, recovers field order and nesting from the text. The builder preserves ready primitive values, arrays and written operation forms in the clean graph. [Structures and values](#structure) and [semantics](LMX_semantics.en.md#pure-graph-and-execution) explain the distinction between a retained form and its execution.

Start with the indentation examples below, then use the contents to find a particular form. The final sections collect the formal details.

- [1. Scope and sources](#scope)
- [2. Structures, fields, and Frames](#structure)
- [3. Source bytes, lines, and coordinates](#positions)
- [4. Numeric literals](#numbers)
- [5. Bare and exact identifiers](#identifiers)
- [6. Ordinary strings and character constants](#c-strings)
- [7. Multiline quoted text](#raw-quotes)
- [8. Block text and encodings](#block-text)
- [9. Comments and disabled blocks](#comments)
- [10. Compact, short, and vertical forms](#frames)
- [11. Comma, semicolon, and positional skips](#separators)
- [12. Anonymous Structures](#anonymous)
- [13. No hidden signature-based grouping](#no-inference)
- [14. Bounded forms: brackets](#bounded)
- [15. Source levels and indentation](#levels)
- [16. Dotted delimiters and dash fences](#markers)
- [17. Return and optional end](#close)
- [18. Missing arguments and an empty vertical body](#empty-colon)
- [19. Braces and Mix anchoring](#mix)
- [20. Spelling intersecting marks](#mix-overlay)
- [21. Expression notation and boundaries](#operators)
- [22. Address, index, and path forms](#paths)
- [23. Doors to C and Python](#foreign)
- [24. Common parsing rules](#automaton)
- [25. Original literal-boundary examples](#fixtures)
- [26. Common methods and signature descriptions](#receiver-library-syntax)
- [27. Prefix types and Pattern operands](#postfix-pattern-grammar)
- [28. Conditional expressions, slices, depth and square operations](#conditional-slice-grammar)
- [29. Flat Array rank and square VALUE constructors](#array-rank-and-values)
- [30. Dynamic type-prefix counts](#dynamic-type-postfix)
- [31. Array axis sizes in TYPE prefixes](#sized-array-postfix)
- [32. Surface-form EBNF](#ebnf)
- [33. Structural-result EBNF](#normal-form)

<a id="parser-semantic-boundary"></a>
## Source levels and semantic roles

In vertical notation, indentation tells you where a field belongs. Returning to the indentation of a parent closes the intervening blocks, even if there are several. This rule works for both data and code.

Indentation also places `return`, `end` and `until`. In a data description (DATA), `return` describes the method result; in an executable body (CODE), it returns that result. A [later section](#close) explains how `end` refers to a particular Structure or Mix mark.

In this method-body fragment, `if`, `else` and the last `return` are siblings:

```lmx
place :@size_t reserve_query\find(arena item)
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

Besides indentation, a fence of 3–80 dashes can explicitly mark a boundary. Detailed boundary rules are given in the sections on [blank lines](#levels), [brackets](#bounded) and [literals](#c-strings).

<a id="scope"></a>

## 1. Scope and sources

Lingvamyxa (LMX) uses one notation for data, programs, type descriptions and markup. The grammar explains how to read that notation: identify fields, establish their nesting and preserve the boundaries of names, values and operations.

The program that reads the notation is a **parser**, called P0 in the documentation. It produces structures with heads and fields. The graph builder connects them into the **clean graph**, a representation of the written data and code. The [next section](#structure) introduces these basic concepts.

The meaning of a form depends on its use. A data description is called **DATA**, and an executable method body is called **CODE**. The same `f(1)` can be stored as a description in data or call `f` in a method body. [L3 semantics](LMX_semantics.en.md#data-code-roles) explains these roles; they share one grammar.

Further reading covers [types, sequences and patterns](CORE_SEQUENCES_REGEX.en.md), [program representation](LMX_semantics.en.md#program-representation) and [graph changes](LMX_semantics.en.md#graph-fragment-assignment). These topics connect the notation to the way a program works.

### Where the examples come from

The [source comparison](source-comparison.en.md) describes the document's origins. Excerpts from the earlier `Lingvamyxa_spec.txt` illustrate lexical rules. Historical forms are marked separately; the main text states the current rules.

<a id="structure"></a>

## 2. Structures, fields, and Frames

A **Structure** is an ordered collection of fields. A field may be a name, a primitive value or a nested Structure. The surrounding Structure is the nested Structure's **parent**. Every field position is a separate **occurrence**, even when names or values repeat.

A **Frame** has a head and a body of fields. In `f(1 2)` its head is `f` and its body contains `1` and `2`. A colon writes the same form as `f: 1 2`. It separates the head from its body. The consumer determines the form's role as data or as an operation.

The field stream is LMX `storage`, an array of pointers. It may contain several values and expressions; the whole stream is not implicitly one expression. A unary operation is stored as a Structure headed by its operator with one operand; a binary operation has two operands. Operands retain their groups and order. Language operators have defined roles even when their spelling resembles a user Structure.

The parser recognizes complete signs including `:=`, `**` and `<=`. Grouping associates operations with operands using adjacency, spaces and priority. The operation's contract determines whether to obtain values, places or unevaluated forms. See [expressions](#operators).

### Primitive values and declarations

The single declaration `value :int 5` creates a directly named `{int 5}` record. The arena's `address → name` table holds `value`; the parent's `storage` contains a pointer to the value. For `S: value :int 5` the path is `S\value`.

The grouped form `int: a := 1, b := 2` retains the field `int` and defines a dense `[2]int` with named elements. Their paths are `S\int\a` and `S\int\b`; values are contiguous. After resolving a type variable `T`, the same rules apply to `T: a := 1, b := 2`.

An ordinary user Structure `Struct: ...` does not declare variables of its own type. Use `lmx` or typed pointers for structural values. Type branches immediately under `case` remain ordinary Structures; the modifier does not propagate further.

The builder evaluates closed values using built-in operations: `value :int (2 + 2)` stores `{int 4}`. An expression involving a variable, call or user operator remains structural for its frame. An actual argument suppresses the corresponding default when the variable is bound. The same declaration forms are available in CODE.

Numeric atoms also have names in the arena's `address → name` table. No separate literal-name table or positional substitute is introduced.

### From a Structure to its use

Groups and Frames describe data, pass arguments and express operations. For example, `Name :: (a :int; return: int)` describes a signature, and `(a b) := (b a)` assigns to a group of places. Their meaning follows the contracts for [signatures](LMX_semantics.en.md#fn-signature) and [group assignment](LMX_semantics.en.md#group-assign).

Methods are Structures too. Their DATA and CODE, including a shared parent of several methods, are covered by [structural calls](LMX_semantics.en.md#call-receivers). Nesting alone does not execute code. Order, groups, comments and Mix marks remain in the graph; visual alignment does not determine argument count. Boundaries come from [written forms](#frames), [separators](#separators) and [levels](#levels).

**Historical source excerpt; the section text states the current rule** — `Lingvamyxa_spec.txt`, 2148–2148.

````text
    f(a, b, c)
````

<a id="positions"></a>

## 3. Source bytes, lines, and coordinates

A line ends with LF; CR is ignored. Inside a protected literal, a line break is content and does not change the surrounding structure's nesting.

### Coordinate details

A source range is specified by byte offsets. Line and column coordinates are added for error messages. In the sequence `a`, LF, `b`, the letter `b` has byte offset 2 and coordinates 2:1 when lines and columns are counted from one.

The right endpoint of a range is excluded. Decoding a string value does not change source coordinates. Generated text files use LF.

Source: §15.0.

<a id="numbers"></a>

## 4. Numeric literals

A free number takes its spelling as its field name in the graph. After grouping, `2 + 2` yields one number `4`. See [values and names](LMX_semantics.en.md#primitive-graph-values).

Numeric literals are values written directly in the source. Their forms follow ANSI C/C99: decimal, octal and hexadecimal integers; decimal and hexadecimal floating-point numbers; and their respective suffixes and exponents.

Before admission to a required type, an unresolved literal retains its typed source spelling, including its suffix. For example, `x :ldouble 0.1` reads the spelling directly at `ldouble` precision, without an intermediate `double`. A ready numeric value retains its actual type and follows ordinary admission.

A space separates adjacent numeric fields. An operation sign follows the [expression rules](#operators): `1 + 2` is a binary operation, while `1+2` violates its required spacing. Number-like text enclosed in backticks is an [exact name](#identifiers).

A dot before a digit starts a number anywhere on a line: `.5` means one half. The forms `1.5` and `1.` are also valid. One significant boundary applies: `.(` starts a [depth modifier](#conditional-slice-grammar), so the first number in `1.(2)+3` is `1`, without the dot.

### More about numeric boundaries

The parser reads a number like a C preprocessing number. After the initial digit or dot followed by a digit, it collects word characters and dots other than `.(`. A `+` or `-` immediately after `e`, `E`, `p` or `P` also belongs to the spelling, which keeps `1e-3` in one field.

The field boundary is determined before its value is checked. The spellings `08`, `0x` and `1e` remain whole although they do not denote valid numbers. Compilation detects the error. The same rule applies to a number that fits no numeric type.

Source: §3.4.1.

**Historical source excerpt; the section text states the current rule** — `Lingvamyxa_spec.txt`, 2187–2194.

````text
    0
    123
    0123
    0x7B
    123u
    123UL
    123ll
    0xffULL
````

**Historical source excerpt; the section text states the current rule** — `Lingvamyxa_spec.txt`, 2198–2206.

````text
    1.0
    .5
    1.
    1e9
    1.25e-3
    1.0f
    1.0L
    0x1.8p+2
    0x1p-4
````

<a id="identifiers"></a>

## 5. Bare and exact identifiers

### Names in data

An unquoted name can contain any characters except those used by the grammar for its structure and expression signs. The parser keeps such a name whole. For example, `цена`, `$sum` and `file.txt` are each one name. Data descriptions can therefore use field names beyond the alphabet allowed in program code.

Spaces, tabs, newlines, commas, semicolons, brackets `( ) [ ] { }`, `#` and all three kinds of quote separate words. The signs `= : . \ ? + - * / % ! < > & | ^ ~` have their own rules: they form structural boundaries and [operators](#operators), including compound operators.

A dot inside a word remains part of its name. Attached `@x` and `x@` are prefix and postfix operations; `@ x` does not spell address-of. Backticks can retain such a spelling as an exact name. A digit starts a [number](#numbers). A zero byte is forbidden in names; all other characters not used by the grammar are allowed, including non-ASCII characters. In program code an unquoted name may contain, outside ASCII, only the Greek letters that have no Latin look-alike of the same case: the small `α β γ δ ε ζ η θ ι κ λ μ ν ξ π ρ ς σ τ υ φ χ ψ ω` and the capital `Γ Δ Θ Λ Ξ Π Σ Φ Ψ Ω`, written in UTF-8. A name with other characters outside ASCII is written in backquotes in code; in data it is admitted without them. The restriction applies to the names that code itself declares: of a method, an input, a local place. The name of a data field in a path is written as the field is named: `D\цена`. The backquotes are part of a name: `` `цена` `` and `цена` are different names. The parser and the graph take every name that the grammar allows; the translator and the interpreter check this list.

### Names in executable code

Ordinary variable and structure names **without backticks** in the tree of compiled methods use the portable form `[A-Za-z_][A-Za-z0-9_]*`: a Latin letter or underscore first, then digits are also allowed. The compiler checks this restriction.

Access to a data field uses its written name. [Paths](#paths) explains field selection; [doors to other languages](#foreign) covers `c.*` and `py.*` names.

### Exact names

**Backtick-quoted names may contain any characters except the zero byte (NUL), including in executable code.** Spaces, operation signs and line breaks inside the backticks belong to the name. The digit `0` is allowed: it differs from the character with code 0.

Such an **exact identifier** retains its entire spelling, including the outer backticks. Thus `x` and `` `x` `` are different names; `` `@name` `` and `` `++counter` `` also remain whole.

A backslash inside the name is an ordinary character; it does not introduce escaping. A doubled inner backtick retains both characters. The closing backtick is required. Two backticks with no content form a two-character name.

Names are compared exactly, preserving case and the original Unicode form. A name restriction applies concretely: only to a Structure compiled along the call tree — where the name hinders its compilation or holds characters outside ASCII that code does not admit (above). Translation follows calls only; a Structure that is not called keeps any name the grammar allows, and a path step `\` reaches it. The graph builder likewise refuses only what prevents it from grouping expressions and writing finished primitive values. A leading `\` denotes lexical scope. Kernel packages without continuation are written `math.*`, `sys.*`, and likewise for other packages; import a package with `import: math.*`. One dot separates the first field and backslashes separate later steps: `math.cephes\sqrt`, `sys.c\layout`. Concrete names such as `sys.operators` remain whole. Bare `up`, `math`, `sys` and `node` are ordinary names. Exact quoted names, including `` `node` ``, are resolved by the ordinary rules. One dot between an initial identifier and its first member is accepted for any identifier root: `library.member`, `library.member\child`, `import: library.*`. The known-package inventory does not restrict lexical parsing; name resolution determines whether the name exists and what it denotes.

### Passing a name as a string

Some methods explicitly accept a name as an `[]char` string. The key is then the string's value, without its outer double quotes. The entire content is passed as one key even when it contains a path separator. A permitted empty string denotes a zero-length name; an absent name is a separate state. A zero byte is forbidden in a key.

In an ordinary value position, a string remains data. Methods that specifically take it as a name are described under [field names, addresses and transfer](LMX_semantics.en.md#field-name-keys). The same comparison rules apply to fields, formal parameters, named call arguments, `end` targets and method references.

Source: §§3.4.2–3.4.3.

**Historical source excerpt; the section text states the current rule** — `Lingvamyxa_spec.txt`, 2224–2224.

````text
    [A-Za-z_][A-Za-z0-9_]*
````

**Historical source excerpt; the section text states the current rule** — `Lingvamyxa_spec.txt`, 2297–2297.

````text
    `exact name`
````

<a id="c-strings"></a>

## 6. Ordinary strings and character constants

Sources: §§3.4.4, 3.4.4.2.

Double-quoted strings and single-quoted character constants follow ANSI C/C99, including wide forms `L"..."`, `L'...'`, escapes, and splicing of a backslash immediately followed by a physical line ending. An unescaped physical newline before an ordinary string closes is an error. A spliced newline contributes no value character; spaces on the following physical line remain inside the literal rather than becoming outer indentation.

An octal escape consumes up to three digits, `\x` consumes following hexadecimal digits under the C rule, and `\uXXXX` and `\UXXXXXXXX` are universal character names. A character constant has a numeric value; multicharacter and wide constants follow the selected C profile.

A closing ordinary quote must be followed by a field boundary. Adjacent ordinary string literals are separated by a space and remain distinct fields. Only their consumer can combine them:

```lmx
str := "должен" "стоять" "пробел" ",не как в Си"
```

**Historical source excerpt; the section text states the current rule** — `Lingvamyxa_spec.txt`, 2365–2376.

````text
    "hello"
    "line one\nline two"
    "tab\tseparated"
    "quote: \""
    "backslash: \\"
    "question: \?"
    "alert\a backspace\b formfeed\f newline\n carriage\r tab\t vertical\v"
    "octal A: \101"
    "hex A: \x41"
    "lambda: \u03BB"
    "grinning face: \U0001F600"
    L"wide text"
````

**Historical source excerpt; the section text states the current rule** — `Lingvamyxa_spec.txt`, 2380–2381.

````text
"physical\
line break"
````

<a id="raw-quotes"></a>

## 7. Multiline quoted text

Source: §3.4.4.1.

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

**Historical source excerpt; the section text states the current rule** — `Lingvamyxa_spec.txt`, 2422–2423.

````text
    """text"""
    '''text'''
````

**Historical source excerpt; the section text states the current rule** — `Lingvamyxa_spec.txt`, 2450–2452.

````text
    text: """line one
    line two # not a comment
    line three: not a frame"""
````

<a id="block-text"></a>

## 8. Block text and encodings

Source: §3.4.4.3.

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

All three raw forms can carry bytes of a selected text representation. `utf8`, `utf16`, `utf32`, and width markers are ordinary data/methods, not special P0 rules. Encoding validation and transcoding belong to the consumer.

**Historical source excerpt; the section text states the current rule** — `Lingvamyxa_spec.txt`, 2495–2496.

````text
    ===
    ====
````

**Historical source excerpt; the section text states the current rule** — `Lingvamyxa_spec.txt`, 2549–2552.

````text
===
line one
line two
===
````

<a id="comments"></a>

## 9. Comments and disabled blocks

### A comment to the end of a line

Outside a literal, `#` followed by a space, tab or line end starts a comment. The preceding code is parsed normally; the comment text remains in the clean graph and is not executed. It can be retrieved when [writing LMX](LMX_semantics.en.md#source-codec).

A comment continues to the end of the physical line or the current document, whichever comes first. A Mix mark's document ends at its closing `}`. Thus in `x: a {# )} b`, `)` remains comment text while `}` closes the mark. A line containing `#` is not a [blank line](#levels), even when all its other characters are spaces.

### Disabling a structure

When `#` touches a Frame head or the opening bracket of an anonymous structure, it disables the entire form and its vertical body: `#Draft:`, `#block: a b`, `#(a b)`. The form remains in the graph. The sign belongs to the name — `#Draft` for a named structure and `#` for an anonymous one — so the translator skips it.

A disabled form must be grammatically valid: brackets, literals and levels follow the ordinary checks. Its definitions are not registered and its code is not executed. A space after `#` changes the form: `# Draft:` is a comment. Forms such as `#abc` without a structure body and `#)` are invalid.

### A multiline comment

A raw file fence is a line of N hash signs `#`, where 3 ≤ N ≤ 80, starting in column 0. Only spaces and tabs may follow them. The closing fence must have the same length; fences do not nest.

Between the fences, any character, including character code 0, is content. Brackets and indentation do not affect the surrounding structure. A run of M hash signs with M > N produces M − 1 hash signs in the text without closing the comment; a shorter run remains whole. The text stays in the graph, and the closing fence is required.

A line of one or two hash signs, of more than 80, an indented one, or one with text after the hash signs is no fence and is read by the general rules of the sign `#`.

Source: §4.10.

**Historical source excerpt; the section text states the current rule** — `Lingvamyxa_spec.txt`, 4016–4017.

````text
print: count # print the current value of count
# this whole physical line is a comment
````

**Historical source excerpt; the section text states the current rule** — `Lingvamyxa_spec.txt`, 4061–4063.

````text
    ***
    ****
    *****
````

<a id="frames"></a>

## 10. Compact, short, and vertical forms

### Three ways to write a Frame

`f(a, b, c)` is a compact Frame: parentheses bound its body of three fields. The short form `f: a b c` opens the body after the colon. The vertical form places fields on following, more deeply indented lines. The head may be ordinary, exact or symbolic; the body rules do not depend on it. In CODE such a head can name a loop, as in `outer: while: i < 3`; [transfers](LMX_semantics.en.md#transfer-labels) such as `continue: outer` then select it.

A short form opened at level N receives its fields at the implicit level N + 1. Spaces and commas separate fields in its tail. When the opening line has an empty tail, the body can continue vertically.

A line break alone does not close the Frame. The level of the next item determines whether to add fields or complete the form. Implicit levels of nested inline heads do not carry over to the following line. A [blank physical line](#levels) has a separate rule: it completes the block up to the root. The section on levels gives detailed examples.

### The head and argument boundaries

In `int: a b c := 1` all three names have type `int`. Only `c` gets the initial value `1`. A comma separates short initializers, as in `int: x := 4, y := 5`. In a vertical block each assignment goes on its own line under the common `int:` head.

In `i :int 5` the head is `int` and the body is `i := 5`. In `ptr :@Model @Other` the full head is `@Model`. Short and nested bodies yield the same Structure. During traversal an unknown atom takes the type of the current Structure, while a resolved name keeps its existing binding. `x :int` has no initializer.

`values :[]int [1 2 3]` gives a named Array and `[]int: [1 2 3]` gives an anonymous one. `values :[]int` also constructs an instance. See [declaration forms](TYPE_DECLARATION_FORMS.md).

The parser preserves every written group. `f()` has no arguments, `f(())` has one empty group, `f(a b)` has two occurrences, and `f((a b))` has one group of two fields. A separate nested body also retains its boundary rather than merging into the preceding line's flat tail.

### What the called method does

After parsing, the method processes its arguments according to its contract. For example, `copy` takes one source and `merge` combines several. A whole named structure is passed as `@S`:

```lmx
Struct:
    merge(@A @B)
    merge(@C @D)
    copy(@E)
```

Expression grouping, named argument selection and declarations passed as data are explained in the [argument contract](LMX_semantics.en.md#whole-arguments) and [declaration argument examples](LMX_semantics_guide.en.md#declaration-arguments). These rules describe what a method receives from the structure already built.

The head lines of `for` and `each` need no rule of their own. `for: (i :int 0) (i < 8) (i := i + 1)` and `each: (item :int) numbers` are ordinary short forms: a round group bounds a field of several atoms, and the body goes on one level deeper. What the fields mean is said in [the section on loops](LMX_semantics.en.md#each-form).

An ordinary call `C(args)`, an explicit `call(@A @C)` and `sys.compile([@S])` all use the same P0 body parser. Here `[@S]` is one Array actual containing entrypoint address `S`. The example illustrates only the parsed call form; the receiver's formal argument and its meaning come from its contract, not the grammar. The `context` modifier encloses a typed declaration. In `context: x :int` the type is fixed. In `context: x :T` it comes from an earlier `T :lmx`. See [binding](LMX_semantics.en.md#context-binding).

Source: §§4.0–4.3.

**Historical source excerpt; the section text states the current rule** — `Lingvamyxa_spec.txt`, 2606–2606.

````text
    head: tail
````

**Historical source excerpt; the section text states the current rule** — `Lingvamyxa_spec.txt`, 2770–2770.

````text
    f: a b c
````

**Historical source excerpt; the section text states the current rule** — `Lingvamyxa_spec.txt`, 2901–2904 (terminology of 2026-12-03).

````text
    method:
    . arg0
    . arg1
    . arg2
````

<a id="separators"></a>

## 11. Comma, semicolon, and positional skips

### Spaces, commas and semicolons

Spaces separate adjacent fields. A comma also separates fields and ends the current expression; an open short form continues. Ordinary arguments are therefore written as `subtract(right left)` or `subtract(right + 1, left)`.

A semicolon closes an open short Frame at its current depth. In `f(a: 1; b: 2)`, it closes `a: 1`, after which the sibling Frame `b: 2` begins. The operator `:=` does not open a short form: `f(a := 1, b := 2)` passes two named arguments.

When no short Frame is open, a semicolon collects the sections it separates into anonymous structures. Thus `f(1;2)` and `(1;2)` each contain two one-atom groups, while `(a b; c d)` contains two two-field groups. The rule applies inside round and square brackets, a vertical body and a local Mix root.

Such a section, or **segment**, may span several nonblank lines at the same level. A blank line closes forms up to the document root. In a typed multidimensional initializer, segment boundaries denote rows. A single trailing separator is allowed, including at the file root.

### An omitted position

Repeated separators `a,,c`, `a;;c`, `a,;c` and `a;,c` preserve an empty position when the context allows it. A leading separator can omit the first position. The remaining arguments do not shift.

The receiving method permits an omission only where a default value is allowed; otherwise it reports an error. The form `()` has a different meaning: it is a present empty structure.

Source: §§4.1, 4.2.1–4.2.1.1, 15.

**What a comma changes.** It ends the current expression (Expression). If that expression spans several fields, they form one anonymous Structure. A single field, including an entire Frame, stays as it is.

| Notation | What `f` receives |
| --- | --- |
| `f(a - b)` | One expression, the difference between `a` and `b` |
| `f(a -b)`, `f(a, -b)` | Two arguments, `a` and `(-b)`: a unary minus adjoins its operand |
| `f(a + 1, b)` | Two arguments, `(a + 1)` and `b` |
| `f(a b - c, d)` | Three arguments, `a`, `(b - c)` and `d` |
| `f(a b, c)` | Three separate values |

Why is `a` separate in the fourth row? Another value, `b`, follows it directly. That starts the next expression. The comma ends only `b - c`. A semicolon would group the entire segment.

Fields in a vertical body continue across lines. To keep the next field from continuing an expression, end the expression with a comma. The parser recognises operator signs. Name binding identifies words that also act as operators. See the [grouping rules](EXPRESSION_GROUPING.md).

**Historical source excerpt; the section text states the current rule** — `Lingvamyxa_spec.txt`, 2950–2950.

````text
    head: arg0, arg1
````

**Historical source excerpt; the section text states the current rule** — `Lingvamyxa_spec.txt`, 2958–2958.

````text
    head: arg0; arg1
````

<a id="anonymous"></a>

## 12. Anonymous Structures

An argument list is a Structure. An anonymous field keeps its boundary both among other fields and when it is the only one in the list: P0 does not unwrap a sole anonymous Structure ([empty bodies](#empty-colon)). Headless atoms, expressions, and empty Structures are also valid in a body. P0 preserves order and nesting but does not decide whether a field is executed, discarded, or accepted as a value. A semantic consumer cannot retroactively change tree boundaries.

**Historical source excerpt; the section text states the current rule** — `Lingvamyxa_spec.txt`, 2709–2714.

````text
    f: a b c
    f: (a b c)
    f:
        a
        b
        c
````

**Historical source excerpt; the section text states the current rule** — `Lingvamyxa_spec.txt`, 2729–2729.

````text
    f: a (1 2 3) b
````

<a id="no-inference"></a>

## 13. No hidden signature-based grouping

**A form determines its own written boundaries.** In `print: a b c`, the body contains three adjacent fields. Even if the program knows the method `print`, its signature does not change the parsing result.

The same rule applies to every name. In `b: merge A C`, the body of Frame `b` contains the atoms `merge`, `A` and `C`; there is no nested `merge` call. Such a call requires an explicit form, for example `merge(A C)`. A bare name does not capture neighbouring fields.

Binary operations use separators (a space, or a line break that continues the expression; see [expression notation](#operators)): `print: a + b c` contains expression `a + b` followed by separate value `c`. `a+b` is invalid. Grouping retains these boundaries.

Parsing is therefore the same for known and unknown names. The head's purpose, accepted arguments and their use are determined when the [form is resolved and consumed](LMX_semantics.en.md#resolved-head-consumption).

Source: §4.4.

**Historical source excerpt; the section text states the current rule** — `Lingvamyxa_spec.txt`, 3105–3105.

````text
    print: 1 + 2
````

**Historical source excerpt; the section text states the current rule** — `Lingvamyxa_spec.txt`, 3140–3140.

````text
    print: (a + b)
````

<a id="bounded"></a>

## 14. Bounded forms: brackets

### Brackets establish boundaries

Parentheses bound a structure: `(...)`. Empty `()` is also a structure. The form `f()` has the head `f` and an empty body. In `(): value`, the group `()` itself is the head, while `value` belongs to the body.

Round, square and curly brackets use the common rules for names, short forms, separators and levels. A matching closing bracket completes its region together with the short forms still open inside it. The word `end` does not replace a missing `)` or `]`.

After a line break, a bounded form's content must stay deeper than its opening line. A line beginning with the matching closing bracket may return to the opening level. Further indentation inside the region opens a nested anonymous structure, just as it does outside brackets.

### Nesting inside parentheses

In example A, the body of `y` contains the atom `a` and an anonymous structure containing `b`. The field `z` is a sibling of `y`:

```text
D: (
    y: a
        b
    z
)
```

In example B, the body contains the atoms `a` and `b`, an anonymous structure containing `c`, then the atom `d`:

```text
D: (
    a
    b
        c
    d
)
```

A dot after indentation spaces is an ordinary `.` atom. Thus `call` in example C has four fields: `.`, a Frame `int` containing `a b`, another `.`, then a Frame `ret` containing `int`:

```text
call(
    . int: a b
    . ret: int)
```

Dots in the canonical leading zone instead establish [levels](#levels). The pair `.(` starts a [modifier](#conditional-slice-grammar), and a dot followed by a digit starts a [number](#numbers). These lexical rules also apply inside brackets.

### A square region and its purpose

The parser reads every square region using the common rules. Position and content determine its purpose: `a[index]` selects an element, `[]T` and `[size]T` describe an array type, and `[data]` in a value position creates an array.

Empty round and square groups differ: `()` is an empty structure, while `[]` is an empty array. In `[arr2]`, one element holds the whole value of `arr2`. A square initializer can be passed to a declaration, for example `values :[]int [1 2 3]`. [Axis sizes](#sized-array-postfix) covers types and dimensions, and [arrays](#array-rank-and-values) covers values.

Evaluation does not change the region's role. For example, `a[()]` remains an index form although it contains an empty group. In `s\(myIndex())field`, the call computes a field occurrence number. [Semantic analysis of square brackets](BRACKET_SUBPARSER.en.md) distinguishes operations, indices and slices.

### Checking paired boundaries

A closing bracket without an opening bracket is an error. This applies to both the main document and a Mix document: `x: a ) b` and `x: a {)} b` are invalid. A bracket inside a mark cannot close an outer pair. Marks inside strings have separate [error handling rules](#mix).

A blank physical line completes the block up to the current document's root. If an inner bounded region remains unclosed, the error occurs at that boundary. The Mix document's outer wrapper is excluded from this check of inner pairs. Brackets inside protected literal text and raw comments remain content.

Source: §§4.4, 4.5.2.1, 15.

**`name[index]` always takes an element**, whatever the name stands for; square brackets after a name are no call. The author, 24 December 2026: «f[index] это взятие элемента index» (“f[index] is the taking of the element index”). `callable(one)` passes one ordinary value, `callable((a b c))` one group, `callable([a b c])` one square group ([what an actual is](LMX_semantics.en.md#one-expression-and-group)). `Struct[2]: args` takes an element and then calls it.

**Historical source excerpt; the section text states the current rule** — `Lingvamyxa_spec.txt`, 3227–3228.

````text
    (a b c)
    ()
````

**Historical source excerpt; the section text states the current rule** — `Lingvamyxa_spec.txt`, 3257–3260.

````text
    call(
    . int: a b
    . ret: int
    )
````

<a id="levels"></a>

## 15. Source levels and indentation

Sources: §§4.2–4.6, 15.0 of the former specification.

### One stream of structural events

A source level is a position in the tree being built, not the language level L1/L2/L3 or an indentation number detached from the rest of the syntax. P0 reads a stream of items and structural events. Colons, brackets, separators, newlines outside shielded literals, and visible markers participate in one model; they do not start independent grammars. A physical line is an input fragment, not a tree container. Several nested Frames can therefore occur on one line, and one Frame can continue over several lines.

In canonical dotted notation, leading dots give the line's absolute level. Spaces and tabs between them do not change depth. In relaxed notation, indentation establishes the level: the first deeper column creates one next level regardless of how many spaces are added.

Both notations describe one tree. Dotted separators are also allowed in relaxed notation. The resulting level is what matters when reading: it determines the parent of the next field.

The leading zone ends before `.(`, which opens a [modifier](#conditional-slice-grammar), and before a dot followed by a digit, which starts a number. Thus `..5` is the number `.5` at level 1. The dot in these forms does not increase the level.

### An increase opens; a cut completes

| Level event | Structural action |
| --- | --- |
| K → K + 1 | Open a Structure field under the current parent. |
| K → K | The next sibling, subject to the open short or bounded context. |
| K → K − 1 | Complete the current vertical Structure before reading the next item at its own level. |
| Increase exceeding one level | Invalid jump; inline nesting cannot replace a missing visible level on the next line. |
| Decrease through several levels | Complete the intervening blocks and return to the indicated established level; no explicit closing form is required in DATA or CODE. |
| Blank physical line outside shielded payload | Complete all open short/vertical forms to the current document root and reset the level to 0; retain that root and create no field. |

These are universal structural actions, not special rules for `if`, `match`, calls, or declarations. An increase explicitly requests a nested Structure field; a scalar item does not become its named head merely because deeper indentation follows. An ordinary cut completes the open field without turning the following item into a special closing method. For example, a sibling declaration closes the preceding Frame by its level, not by its declaration semantics. Naming a Frame does not require `end:`.

A Frame retains its head, body Structure and structural completion boundary. Written return/end/until occurrences remain ordinary fields at their own source levels. Their semantic roles follow the consuming context, as described in [§17](#close).

### Short forms and the next physical level

`f:` at level N opens an argument Structure at implicit level N + 1. Inline fields live inside it. Whitespace and comma separate fields without changing the level; semicolon completes the current short form at its scan depth. After an existing inline tail, the down/up transition to vertical children preserves a new Structure-field boundary instead of flattening all tokens into the tail ([§10](#frames)).

A newline in an open short form resets the counter to the level of **the physical line that just ended**, not to the deepest head written inside its tail. Inline nesting does not carry its implicit level across a newline. The next leading zone supplies the next visible level; an increase from the completed physical line's level can be only one step. The number of colons on the preceding line therefore does not permit skipping several levels on the next line.

A newline alone neither closes every Frame nor preserves the deepest inline body through arbitrary following indentation. The next level, visible marker and bounded context determine the next field's parent. The parser applies these structural events directly. The same indentation boundaries complete blocks in DATA and CODE.

The following two spellings have different structures:

```text
r:
. twice:
. . 3
---
```

Consecutive physical levels 0 → 1 → 2 explicitly place `3` in `twice`'s body and `twice` in `r`'s body. This describes syntactic ownership of fields, not a decision to execute the heads.

```text
r: twice:
. ---
. . 3
---
```

The marker is written at level 1, in `r`'s body. It completes the empty short form `twice` and, with the following level 2, opens **an anonymous sibling field under r**, not a continuation of `twice`'s body. The body of `r` has two fields: the empty Frame `twice` and a separate anonymous Structure containing `3`. P0 does not move a field into `twice` to satisfy a signature or an expected argument count. Only the first spelling agrees with `r: twice: 3` and `r: twice(3)` in the ownership of `3`.

### Visible markers and closing scope

**Closing blocks.** P0 follows the next established indentation level, including a decrease through several levels, without waiting for `end`, `return` or another completion word. This is sufficient to complete vertical blocks in DATA and CODE. Fences, blank-line full boundaries and EOF keep their structural effects. Paired delimiters remain mandatory; neither an indentation cut nor a semantic completion supplies a missing `)`, `]` or inner `}`.

One level — no closing is needed:

```text
Point:
    x :int 4
after :int 1
```

Several levels can be left without a closing word in either DATA or CODE. The following example includes an optional `end: Point` as an ordinary sibling Frame; its closing-head meaning is handled semantically. Omitting that end field preserves the nesting of Point and y:

```text
D:
    Point:
        Inner:
            x :int 4
    end: Point
    y :int 2
```

Anonymous sibling sections at the same level require a visible marker: without a smaller level between them, indentation does not show their boundary. A dotted line or `---` materializes **its own** level K, not the level of the last inline head. When children at K + 1 follow, the marker opens an anonymous Structure at K; the same marker may close the preceding section and open the next. It is not a call and carries no arguments ([§16](#markers)).

A body-level `return` acts in its written CODE context. A return in DATA describes the result contract there, as specified in [§17](#close). Paired delimiters retain their required matching boundaries.

### Brackets, literals, and empty lines

**Level reset:** a structural blank line completes every open level `K >= 1`
of the current document and sets the logical level to `K = 0`. The following
fragment starts from the root; a closed nested block never resumes across the
blank line. Ordinary indentation and marker reading starts from that root
state. This rule neither overrides protected string/comment content nor
supplies the missing closer of an unfinished bounded form.

Within a bounded form, a newline itself neither closes the brackets nor performs the short-form step outwards. Continuation stays inside the bounded context; returning to the opening line's level before the matching bracket is permitted only for the matching closer itself ([§14](#bounded)). Newlines inside shielded strings, exact identifiers, and other lexical payload do not produce outer level events ([§24](#automaton)).

A blank physical line outside protected text contains only spaces and tabs, or no characters. It completes every open short and vertical form in the current block. Subsequent items join the document root.

Structures already built remain intact. A blank line adds no field or action; several blank lines have the same effect as one. The next line's indentation is checked from the root and cannot reopen a completed form. The indentation is not dropped: a line indented by one level opens an anonymous Structure in the root, as a deeper line after a scalar does. The [P0 detail](#automaton) gives the formal description of this boundary.

```lmx
Doc:
    first: 1

    second: 2
```

Here `second: 2` does not belong to `Doc`. The root has two fields: `Doc` and an anonymous Structure that holds `second: 2`.

Blankness is determined from the source line before comments are removed. A line containing `#`, level dots or other text is not blank. Inside a multiline literal, exact name, block text or raw comment, blank lines remain content.

The syntax of a body disabled with `#` uses the same boundary checks. A single break between nonblank lines, or one trailing line break, does not form a blank line.

For example, the blank line below closes all three nested bodies before `Next`:

```lmx
Root:
    Child:
        Leaf:
            value :int 1

Next:
    value :int 2
```

The first block needs no additional completion. Without the blank line, the written dedent itself completes the intervening blocks, in DATA and CODE. Pretty-printers may insert blank lines only where their full-root boundary is intended, because that independent structural rule remains in effect.

Both declarations in this example occupy level zero. The blank line between
them suffices without `---` or `end`. A root-level fence immediately before
that blank line adds no boundary and is redundant.

### Required observations of blank-line closure

| № | Input or condition | Expected property |
| --- | --- | --- |
| 1 | The Factory of the [guide](LMX_semantics_guide.en.md#factory-result) | The root has exactly three declarations `Product`, `add1`, `Demo`; the last two do not get inside `Product`. |
| 2 | A blank line after three or more open vertical/short levels, then a new root declaration | All former forms are completed; there is no «an additional trailer is needed» error. |
| 3 | A line of only spaces/tabs instead of the blank line | The same tree and the same boundary. |
| 4 | Several blank lines in a row, at the start and at the end of the document | There are no superfluous fields and anonymous structures. |
| 5 | One newline between nonblank lines | The former rules of continuation and indentation work; one newline gives no full closure. |
| 6 | A blank line before a line with the former nested indentation | The closed form does not resume; the line passes the ordinary check of levels from the new root context. |
| 7 | A line `# comment` between lines of a block | It is not classified as blank; the former rules of comments act. |
| 8 | A blank line inside an admitted multiline literal or a raw comment | The outer tree is not closed; the content is kept. |
| 9 | A blank line with an open inner `(` or `[` | An error at the full boundary; the delimiter is not supplied and the blank line is not skipped. |
| 10 | Two blocks inside a Mix separated by a blank line, with a correct closing `}` | The first local block is closed; the second stays in the same Mix document; the outer form is not closed. |
| 11 | The last correct block ends with EOF, with a final LF and without it | Both variants are admissible and give the same tree. |
| 12 | LF with and without an ignored CR | The tree is the same. |
| 13 | Parse → output of the source → reparse | The structure of the tree is kept; formatting inserts no blank lines that break a block. |
| 14 | A deferred line with only Mix, then a blank line and a new declaration | The binding is completed before the full boundary and does not pass to the next declaration. |
| 15 | An empty `f:`, then a blank line and a new root declaration | `f` has an empty body equivalent to `f()`; the new declaration does not get into it. |
| 16 | A deep block, then a decrease through several established levels without a blank line or completion word | The dedent completes the intervening blocks and P0 builds the indicated tree. This is valid in DATA and CODE without a closing word or fence. |

Compare the Factory of the guide with the equivalent variant with `---` in which the two returns keep `merge(@Product (payload :int 10))` and `merge(@Product (payload :int 20))` from the guide: when only the ways of completion differ, the structure of the graph and the behavior must be kept. If the kernel is available, `Demo\run()` must return `32`; the products kept after `small` and `large` must read `10` and `20`. Behavioral tests complement the check of the tree and do not replace it.

**Current-syntax adaptation** of the level example from `Lingvamyxa_spec.txt`, 3428–3432.

````text
OuterData:
    a :int 1
    return: int
    inner:
        return: a + 1
    outer:
        return: inner(a)
````

**Historical source excerpt; the section text states the current rule** — `Lingvamyxa_spec.txt`, 3085–3088.

````text
ShortForm1: 1
. ShortForm2: 2
. . ShortForm2_arg2
. ShortForm1_arg3
````

**Historical source excerpt; the section text states the current rule** — `Lingvamyxa_spec.txt`, 3417–3421.

````text
    .                               # head: open anonymous positional Structure
    . . body1                       # body
    .                               # trailer of previous + head of next anonymous Structure
    . . body2                       # body
    .                               # trailer
````

<a id="markers"></a>

## 16. Dotted delimiters and dash fences

Sources: §§4.5.1–4.5.3.

A dotted line contains only a leading zone with at least one dot and an admitted comment. At level K it denotes an anonymous Structure when children at K + 1 follow; otherwise it separates or closes the section. One marker may close the preceding anonymous Structure and open the next. Anonymous sibling sections at the same level require a visible marker.

A marker one level below the deepest open level stands in that level's body: written after a scalar, it opens the anonymous Structure field itself, with no second Structure around it. A level is open when a Frame left open on a line above holds it (`b:`, or `b: x`, whose deeper lines form one continuation Structure in its body) or an earlier item line at that level opened it. A marker two or more levels below the deepest open level is refused: a level cannot be skipped.

```lmx
a
.
. . b
c
```

The tree is `a`, an anonymous Structure holding `b`, and `c`. After `a: x` instead of `a`, the marker stands at the open level of `a`, and the continuation Structure of `a` holds the marker's anonymous Structure with `b`.

A fence of 3–80 dashes after the leading zone has the same role. It can be followed by horizontal whitespace, a `#` comment and separately attached Mix markup. It calls no method, has no argument, and cannot prefix `else:`, `return:`, or another item. On a decrease, it admits closing several open levels down to its own level K; a following K + 1 item may open a new anonymous Structure.

An anonymous Structure is delimited by the common source levels, markers, paired delimiters, blank-line full boundary and EOF. Written end and return forms keep their ordinary positions and acquire their roles from the consuming context. A blank line closes the entire current block to its document root without opening a following anonymous sibling. Matrix rows and nested arrays use these same structural rules.

An explicitly formed empty vertical body preserves a Frame with an empty Structure-body. P0 normalizes it exactly like `f()` and `f:`: there is no extra anonymous empty field; `f: ()`, by contrast, is `f(())`. See [empty bodies](#empty-colon).

**Historical source excerpt; the section text states the current rule** — `Lingvamyxa_spec.txt`, 3496–3504.

````text
match: value
.
. . 1
. . print: World
.
. . 2
. . print: Hello
.
end: match
````

**Historical source excerpt; the section text states the current rule** — `Lingvamyxa_spec.txt`, 3623–3630.

````text
match: value
    ---
        1
        print: World
    ---
        2
        print: Hello
---
````

<a id="close"></a>

## 17. Return and optional end

A written `end: head` is an ordinary Frame at its source level. Its optional completion role belongs to the semantic handler of the consuming context. That handler matches the complete written head and source position of the corresponding Structure. For `dataset: harvest`, the head is dataset; for `matrix :[]`, it is []. Exact-identifier spelling is retained.

```lmx
D:
    Point:
        Inner:
            x :int 4
    end: Point
    y :int 2
```

P0 gives D the sibling fields Point, end and int. The semantic handler refers to the existing Point while every source parent stays unchanged. The same nesting is valid with the end field omitted: the dedent itself completes the intervening blocks, in DATA and in CODE. If end is written with a completion meaning, the handler checks its target and applicable context. In ordinary stored data, end may be an ordinary field.

A `Name :: description` form has the head and operands of its ordinary expression. An optional completion by head addresses an actual written Frame. Paired `)` and `]` retain their own required parser boundaries. Mix gives its end occurrences the completion meaning of the mark profile.

### Return in its written context

The role of return follows its written DATA or CODE context:

```lmx
SquareData:
    x :int
    return: int
    square:
        return: x * x
```

`return: int` belongs to SquareData and describes the result of methods using that DATA. `return: x * x` is inside square's CODE and performs square's return. The two occurrences have separate source positions and roles. A return written alongside square instead remains in SquareData; it does not supply square's final action. A return after a call, if or else at the same body level acts in the enclosing callable, as in the [indentation example](#parser-semantic-boundary).

`until: condition` is an ordinary form whose postcondition-loop meaning is supplied by its consuming semantic contract. Its written occurrence remains at its source level. Completion by indentation, a fence, a blank line or EOF creates no return value. [Return](LMX_semantics.en.md#return-in-data) · [control flow](LMX_semantics.en.md#branches).

<a id="empty-colon"></a>

## 18. Missing arguments and an empty vertical body

### An empty body and an empty group

`f()` and `f:` with no inline arguments or vertical continuation create the same Frame with an empty body. A colon alone does not perform assignment, and parentheses do not determine whether a form is called: that depends on its [role in data or code](LMX_semantics.en.md#data-code-roles).

An empty group inside the body is a separate field. Thus `f(())` has one argument, `f(a b)` has two occurrences, and `f((a b))` has one group of two fields. An empty inline tail can also receive a nonempty vertical continuation under the [level rules](#levels).

### Nested groups

The graph preserves the complete nesting of each written form:

```lmx
f(copy(@A))
f((copy(@A)))
f(arg0 := (copy(@A)))
```

In the first line, the body of `f` directly contains the Frame `copy`. In the second, an anonymous group lies between them. The third line explicitly selects the receiving argument `arg0`. All these boundaries remain in the graph.

During expression evaluation, single-element wrappers are removed: `(((1)))` yields `1`, while `(((1 2 3)))` yields the group `(1 2 3)`. An empty group remains. Thus, when argument evaluation is requested, each of the first two forms calls `copy(@A)` once. The call itself is not a removable wrapper. The [argument contract](LMX_semantics.en.md#whole-arguments) determines how its result is used.

### A bare name

Bare `f` remains an atom: the parser does not create a Frame around it. The [processing context](LMX_semantics.en.md#expression-structure-parent-guard) determines whether to use the resolved structure as a whole value, an expression group or a method. Explicit `call: f` and `f()` write call forms.

A Frame is processed according to its head and fields, rather than the choice between colon and compact notation. A method uses its actual `parent`; the path used to find the method does not substitute another parent. [Structural calls](LMX_semantics.en.md#call-receivers) gives the details. Optional completion and `end:` are described [separately](#close); bare `end` is not a valid completion form.

Source: §§4.0.1, 4.1, 15.

**Historical source excerpt; the section text states the current rule** — author, 2026-09-23.

````text
f()
````

**Historical source excerpt; the section text states the current rule** — author, 2026-09-19 (example name updated 2026-12-03).

````text
method:
---
````

**Historical source excerpt; the section text states the current rule** — author, 2026-09-19 (example name updated 2026-12-03).

````text
method: ()
````

<a id="mix"></a>

## 19. Braces and Mix anchoring

Sources: §§0.0.2, 3.4.4.4, 15.0.

`{...}` is a bounded Mix form. Outside shielded content, `{` enters the same P0 with its own local level-0 root; the opener's column does not become the indentation base. Quotes, comments, levels, and nested forms use the common rules. A `}` within a shielded literal does not close the mark. A `#` comment in the mark ends at newline or the document's closing `}`, so `{# )}` is valid. The parsed result is retained as a Mix-flagged Structure with its source span. Internal newlines do not produce outer level events. A blank line completes the current local block only; it neither closes the outer document nor replaces the Mix wrapper's required `}`.

**A mark inside a word** disappears and the two parts join. For example, `fo{# c}r` gives just the word `for`. The graph has no separate field for this mark. Adjacent marks count as one.

This only happens when word characters touch the mark on both sides. At a word boundary, after a space, before `(`, `[` or `:`, or after `.`, `\` or `@`, the mark remains among the fields.

Each `{...}` form is parsed as a separate document. In `{end: blue}`, the parser retains a separate Structure headed by `end` with the field `blue`. Mix semantics then connects such documents into markup and uses `blue` as the range's closing value.

Braces are not comments. Their content is parsed by the same automaton, so a malformed mark is an error and its internal delimiter cannot pair with an outer one. `x: a {)} b`, `x: a {(} b`, and `f(a {)} b)` are errors. The separately described string-mark exception below does not change ordinary Mix parsing.

Inline or tail Mix belongs to the current field sequence. Leading Mix before an ordinary item is placed before it at that item's level. In relaxed notation, prefix width may occupy part of indentation; in dotted notation, dots still determine the level. Column-0 lines containing only Mix forms are queued in order and anchored to the next ordinary item, or to the current/document-end context at a blank-line full boundary or EOF. A pending queue is resolved before a blank-line boundary and is never carried into the following block. Other standalone Mix lines use ordinary levels.

An ordinary consumer may skip Mix nodes; a document consumer may build intervals. This is not automatic execution or substitution.

Marks inside a string use the same Mix scanner after the outer string payload has been delimited. They do not change the string's bounds, remove text from its value, or join the outer active-mark context. A valid mark gives a separate mix-tree associated with its string atom and displayed-character position. Positions count a non-BMP character such as 🙂 as one character, not two UTF-16 code units. An invalid string mark gives no tree and does not fail the string: `x: "text{)}text{mix}"` remains one whole string with one mix-tree, for `{mix}`. These contracts retain the author's 2026-11-11, 2026-11-13, and 2026-11-15 clarifications as stated here without requiring external journal files.

Implementation status is separate from this normative grammar; consult the [implementation notes](implementation-notes.en.md) without treating earlier build records as acceptance of these requirements.

**Historical source excerpt; the section text states the current rule** — `Lingvamyxa_spec.txt`, 212–213.

````text
    item: {color: red} value
    item: value {color: red}
````

**Historical source excerpt; the section text states the current rule** — `Lingvamyxa_spec.txt`, 218–218.

````text
    {color: red}    item: value
````

<a id="mix-overlay"></a>

## 20. Spelling intersecting marks

Mix describes overlapping text regions. Each mark opens its own region; its end need not coincide with the boundaries of other regions.

`{color: red}` opens an entry with head `color` and close value `red`. `{end}` closes the latest active explicit mark; `{end: name}` closes the latest active mark with that close value regardless of head.

Closing one mark does not close later marks with other values, so intervals can intersect. Duplicate values are selected latest-first. Unclosed entries remain tracked until the document/profile boundary; diagnostics or an interval extending to the end are profile choices.

P0 does not reduce active entries to one flat table of winning values. A renderer may choose the latest value, but the full chain/set retains the others. Internal string marks have their own isolated context. `{end}` belongs to this Mix profile; the ban on bare `end` in ordinary LMX source must not be mechanically applied to it.

**Historical source excerpt; the section text states the current rule** — `Lingvamyxa_spec.txt`, 253–257.

````text
    {color: red}
    {color: green}
    text
    {end: red}
    {end: green}
````

<a id="operators"></a>

## 21. Expression notation and boundaries

<a id="expression"></a>

An atom stream is LMX `storage` and may contain several expressions and values. For example, `a + b * c` groups into a `+` Structure with operands `a` and a `*` Structure over `b` and `c`. Explicit groups retain boundaries; the whole sequence of fields is not implicitly one expression.

### Spaces and complete signs

A unary operation always touches its operand: `-x`, `++counter`, `counter++`, `@x`, `x@`; neither a space nor a line break may stand between them. A binary operation is separated from both operands by a separator that lets the expression continue: a space, or a line break after which the next line stays at the same level and continues the expression (the line-continuation rule): `x := 5`, `a - b`, `a ** b`. `x:=5` and `a-b` are invalid. A standalone `@` is the type `@` (`void *`), so `@ x` is that type followed by the value `x`, not the address of `x`. `1 +2` contains the value `1` and a separate unary `+2` form, not addition.

Compound signs `:=`, `**`, `<=`, `&&`, `.:`, `::` and `->` remain whole. Equality is `=`; `==` does not introduce another comparison. Structural `i: 5` differs from declaration `i :int 5` and assignment `i := 5`.

An ordinary sign and an exact name are distinct keys. Backticks allow an exact name for an attached user operator. Operator application requires registration in `sys.operators`; merely defining a method does not assign that form.

### Groups and evaluation

A binary operator receives one left and one right operand, each possibly an entire group: `(a b c) op (d e f)`. A subsequent separate value does not become an additional right operand. During evaluation `(((1)))` yields `1` and `(((1 2 3)))` yields `(1 2 3)`. The graph remains as written.

A reference to LMX data retains its own region. With `S: 2 + 3`, `10 * S` evaluates as `10 * (2 + 3)`. In `1 + 2 + S1 S2 + 4`, adjacent data values separate `1 + 2 + S1` from `S2 + 4`. For `S1: 3` and `S2: 5` the result is `(6 9)`. Computed references follow the same rule; `@Struct` passes an address to the entire Structure.

### Priority and action order

Registration defines a unary or binary user form; a unary form specifies its side of attachment. User operators have the highest expression-operator priority. Two-sided forms group from the left. A DATA field named `operatorPriority` no longer determines operator status, sides or priority.

A registration stores a method address `operation :@` and an ordinary template structure reference `template :lmx`. Its fields `left :int` and `right :int` are 0 or 1: `0/1` is prefix, `1/0` suffix, `1/1` binary; `0/0` is invalid. These count sides, excluding automatic `T` and `depth`, rather than naming formals. A method may have several registrations. The library example uses `FxOperatorTemplates\prefix`, `\suffix`, `\binary` and `FxRegisterOperator\register(operation template)`; these names are not new language keywords. [Registration contract](EXPRESSION_ALGORITHM.md#registered-operator-forms).

Structural operations retain attachment. An attached call or index binds before prefix `@`: `@encoded[i]` takes the address of the selected element, whereas `(@encoded)[i]` indexes the pointer. Pointer forms then obey `@x` → `x@` → path `\`: address-of binds tighter than dereference, which binds tighter than transition. Thus `@ptr@` is `(@ptr)@`. To take the address of an entire path result, write `@(S\field)`.

Other built-in operations retain the relative priorities and associativity of their C counterparts:

| Level | Operations | Associativity |
| --- | --- | --- |
| Access | calls, indices and explicit transitions | according to their form |
| Unary | attached signs | according to the operator form |
| Multiplicative | `*`, `/`, `%` | left |
| Additive | `+`, `-` | left |
| Shifts | `<<`, `>>` | left |
| Relations | `<`, `<=`, `>`, `>=` | left |
| Equality | `=`, `!=` | left |
| Bitwise | `&`, then `^`, then `\|` | left |
| Logical | `&&`, then `\|\|` | left |
| Conditional | `?:` | right |
| Assignment | `:=`, `.:` and compound assignments | right |

Power `**` binds tighter than multiplication and associates right. `-2 ** 2` means `-(2 ** 2)`; `2 ** -2` means `2 ** (-2)`. Calls and indices bind before power. A declaration `a :T b` is an expression operation; numerical priority encoding does not replace its stated boundaries.

Grouping does not execute anything. The operation demands values: `0 && touch()` does not call `touch`. Assignment resolves its destination once and consumes its right side under its contract. See [expression semantics](LMX_semantics.en.md#assignment-inside-expression).

### Signatures and ordinary calls

`Name :: DATA` receives one data description on the right; `int -> (int int)` describes inputs and a final result type. `->` retains the priority of `+`, and `::` that of `:=`. Both require spaces as binary operations.

An ordinary call of a generic method with `T :lmx` and `return: T` obtains its computed type argument by the same rules as operator notation. An explicit modifier adds `depth := value`; absence does not insert zero. These spellings do not require duplicate implementations.

<a id="expression-notation"></a>
### Left-to-right evaluation: `linear`

`linear` evaluates its region from left to right without comparing priorities. `linear(2 + 3 * 4)` yields 20, whereas ordinary notation yields 14. Inner groups, argument roles and short-circuit behaviour remain. The method receives the same graph and does not change whitespace rules.

<a id="paths"></a>

## 22. Address, index, and path forms

### Single and grouped declarations

The single form `ptr :@Model @myModel` declares a place `ptr`. The colon touches the complete type; spaces separate `:TYPE` from the name and value. `a :T b` uses the value of a type variable `T`. A formal input without a default is `a :T`; the ordinary call supplies its value.

`int: a := 1, b := 2` retains a named dense `[2]int`; after resolving `T` the same applies to `T: a := 1, b := 2`. Both forms are available in CODE. A user Structure `Model: ...` does not declare variables. `case` retains immediate child type heads as branch Structures.

Prefix order matters: `[]@int` is an array of pointers; `@[]int` is a pointer to an array. Bare `@` describes a void pointer. A group after `[]` supplies an axis count or array of sizes; after `@` it supplies pointer depth. `[](3)` describes a rank-three void array, and `@(N)Lib\T` a depth-N pointer to `Lib\T`. See [type forms](TYPE_DECLARATION_FORMS.md).

### Paths, computed steps and occurrences

The complete chain `item\price` or `S\field\child` is stored as **one** Structure headed by `\`. Its `storage` contains pointer steps in source order. A ready pointer performs a direct transition. A computation Structure in a slot evaluates in the current frame and must return the pointer for the next transition.

```lmx
light\(choose(type(pixel)))\white()
S\(makePointer())\field
```

The slot content's type determines its role, independently of its source notation. The name `choose` resolves in the current frame, with the current path Structure supplied implicitly. `choose` selects the first matching `case` branch: by `satisfies` for Structures, by base type for primitives. `switch` selects by name. `dispatch(methods, code, args)` invokes the selected implementation and returns its call result, not a path pointer by definition.

A leading `\` starts from lexical scope: `\field`, `\(2)int\phase`. It replaces `node\` and `up.`.

For a kernel package or a file named in `include`, put a single dot before the first field and a backslash (`\`) before each subsequent field. Examples include `math.cephes\sqrt`, `sys.c\layout`, `crypto.monocypher\crypto_aead_lock` and `parts.Parser\read`. Use `math.*` or `sys.*` to name the whole package, as in `import: math.*`.

Ordinary user Structures with the same names retain their structural paths: `net\layers` does not become a package access merely because its root is named `net`. In `f(math.* other)` actual `other` remains separate. One dot between an initial identifier and its first member is accepted for any identifier root: `library.member`, `library.member\child`, `import: library.*`. The known-package inventory does not restrict lexical parsing; name resolution determines whether the name exists and what it denotes.

`include` makes a file accessible in the namespace where the directive appears. The graph retains the `include` cell, so actors share the library without copying it. The file itself is a Structure named after the file, with the directory and extension removed. Each entry at the root is a field of that Structure. After `include: "parts.lm2"`, write `parts.Parser\read`, `parts.limit` or `parts.const\size`. After `include: "../math.lm2"`, write `math.transform\pffft\pffft_transform_t`. A kernel package uses the same syntax even when no `include` is present. An input, field or local variable named `parts` cannot hide `parts.limit`. A bare name does not search included files.

Suppose `parts.lm2` contains a variable and a block of constants.

```lm2
limit :int 64
const:
    size :int 8
```

A second file reads both values.

```lm2
include: "parts.lm2"
capacity :int parts.limit
blockSize :int parts.const\size
```

Here `capacity` is 64 and `blockSize` is 8. The file supplies the name `parts`. The variable `limit` is at the root, while reaching `size` takes an extra step through `const`.

Use [`import`](LMX_semantics.en.md#import-receiver) to make eligible declarations available by their short names. C headers keep their usual syntax. After `include: "<x.h>"`, write [`c.name`](#foreign) for an external symbol.

[How included files are resolved](LMX_semantics.en.md#system-receivers).

A repeated name is selected as `(i)field`, or `S\(i)field` in a path. `i` yields a `size_t` occurrence number, counting same-name fields from zero in field order. Repeated declarations are permitted; once a repeated declaration is reached at the same CODE level, selection requires its number. Type or arity do not replace the explicit occurrence number.

All path components touch: `S\(i)field` is valid; `S\ (i)field` is invalid. Element indices also attach: `a[i]`, `makeArray()[i]`, `a[i][j]`. `a [i]` is not another spelling for indexing. A separate Array actual `f(a, [i])` and a binary operation `A [*] B` retain their roles.

### Address, dereference and retained forms

Prefix `@` takes the address of a variable or Structure. Postfix `@` dereferences a pointer. Postfix `@` adjoins its operand like every unary operation: a word (`p@`), a group or a call (`(S\p)@`, `f(x)@`), an element (`a[i]@`), an exact name, or a postfix `++` or `--`. A separate `@` anywhere else is the type `@`; in a TYPE position `@` is always the type, also after a group: `x -> ((int -> int) @)`. `@\` takes the address of the lexical scope. A quoted text takes no postfix `@`, because a closing ordinary quote must be followed by a field boundary. An attached call or index binds before prefix `@`, followed by postfix `@` and path `\`. Thus `@encoded[i]` takes the address of the selected element, whereas `(@encoded)[i]` indexes the pointer already obtained. In `@make()[i()]` each call runs once and the result must denote an addressable place. `@ptr@` yields the value of `ptr`, and `@int_value@` that of `int_value`. Runs of backslashes do not encode dereference. `()@()` is not a binary operation.

A computed TYPE retains its complete source head: `[n]@(m)T` retains written `n` and `m` without numbered template names. On execution its concrete type appears in the frame's local descriptor. In `(exp)name` the head retains its full spelling and the fields contain `exp` and `name`; for a call the second field is `name(args)`. Depth, indices and slices use the same expression-retention principle.

### A square operation or a slice

First, the square region is checked for a named matrix operation. In `[-: 1:0]`, the colon immediately after the minus sign opens its arguments. In `[-1:1:0]`, a digit follows the minus sign: here `-1` gives the start of a slice.

Operators, methods and values share one namespace. The meaning of `[op: a : b]` therefore depends on what `op` denotes at that point:

| What `op` denotes | How to read `[op: a : b]` |
| --- | --- |
| Matrix operator | Apply `op` with arguments `a : b` |
| Method | Call `op(a : b)` and use its result |
| Value | Take a slice with start `op`, end `a` and step `b` |

`[f(x)]` and `[f: x]` contain the same Frame and receive the same reading. If `i` is a method, `a[i()]` uses the call result as an index. If `i` is a value, it denotes the slice `a[i:]`. The extra group in `a[(f(x))]` explicitly combines its contents into one expression.

Each slice part can be computed separately: in `values[lo():hi():step()]`, three methods provide the start, end and step. The common parser preserves these expression boundaries. The [square-bracket contract](BRACKET_SUBPARSER.en.md) explains their subsequent reading, while the [matrix operator template](TENSOR_EXPRESSIONS.md#matrix-operator-template) covers operation arguments.

A standalone leading `\` denotes lexical scope; `@\` takes its address. It is the same starting scope used by `\field`. For example, `currentCall(\)` passes it as an ordinary argument.

**Historical source excerpt; the section text states the current rule** — `Lingvamyxa_spec.txt`, 7458–7460.

````text
    @
    @@
    @@@
````

**Historical source excerpt; the section text states the current rule** — `Lingvamyxa_spec.txt`, 8215–8215.

````text
    result\harvest
````

<a id="foreign"></a>

## 23. Doors to C and Python

A **door** is a name through which a program accesses another language. `c.*` provides access to [C](../../html/LMX_semantics.en.md#c-boundary), and `py.*` provides access to [Python](../../html/LMX_semantics.en.md#python-gateway).

The common [name rules](#identifiers) allow a dot inside a word. Thus `c.sqrt` and `py.math.sqrt` are each one atom for the parser and graph builder. The door name remains whole; it identifies the language in which the target is sought.

Inside the parentheses, LMX applies again. The common parser reads the arguments and the ordinary LMX translator processes them. Both `c.sqrt(9)` and `py.math.sqrt(9)` have the same argument, the number `9`. A door therefore changes the destination of the call while keeping the common argument notation.

### Accessing the external language

A name after `py.` is resolved in the selected Python session when it is accessed. Attribute lookup and calls also happen at that point. The `py.` prefix suffices for an available name, even when that name was not known during translation. Preparation retains the arguments until execution. The [Python contract](../../include_languages/python/API.md) describes `installPython`, `openPython` and session use.

A name after `c.` is passed through the common C door without separate registration of each name. Functions and macros receive evaluated L2 values; `c.sizeof` follows the same rule. [L2](L2_spec_en.md#lowlevel-abi) explains the call boundary.

### Notation details

A compact C name continues to an LMX boundary: whitespace, a newline, `,`, `;`, `(`, `)`, `:`, a comment start or the end of the item. Dots within the name remain; calls and indices use the ordinary bounded forms.

Primitive type names such as `int`, `char` and `size_t` are written without `c.`. An unknown ordinary name does not automatically become a C name. The `c.` prefix denotes access, not an arbitrary C declarator or label. The form `C:` accepts explicitly supplied C text; a string on its own remains data.

The file profile and explicit methods determine the code level. An `.lm2` file is treated as wrapped in the `L2` method; a written `L2: (...)` remains in the graph. The names `L1` and `L3` alone do not switch the profile. This belongs to [program representation](LMX_semantics.en.md#scope), rather than a special door syntax.

Source: §§6.6.6, 20.2.2–20.3.

**Historical source excerpt; the section text states the current rule** — `Lingvamyxa_spec.txt`, 5150–5150.

````text
    c.name
````

**Historical source excerpt; the section text states the current rule** — `Lingvamyxa_spec.txt`, 5196–5198.

````text
L2:
    c.boxes[1].value: 7
    return: c.boxes[1].value != 7
````

<a id="automaton"></a>

## 24. Common parsing rules

One parser reads the entire LMX source, including round and square regions, the contents of Mix marks and nested expressions. The same forms therefore have the same boundaries in all these places. After parsing, semantic analysis determines the purpose of the resulting structures.

### Nested regions and protected text

An opening bracket starts a nested region, and its matching closing bracket completes it. Reading then continues in the surrounding structure. The common rules for atoms, separators and levels apply inside the region.

Literals and raw comments protect their text: brackets, colons and closing words inside them are content. A line comment ends at the line or document end; a Mix mark's document ends at its `}`. The mark's own curly brackets establish a structural region whose content follows the ordinary parsing rules.

Marks within a string have their own bounded region. Reading them does not change the string literal's boundaries; a mark error does not destroy the string. [Mix](#mix) gives the details, while [literals](#c-strings) and [comments](#comments) explain text protection.

### Completing the document

A blank physical line completes short and vertical forms up to the local root. It is recognised in the source before comments are removed. The boundary creates no field; repeated blank lines keep the same result. An unclosed inner bracketed region causes an error at the boundary. The current Mix document's outer wrapper is excluded from this check.

End of input completes forms that allow such completion. A final blank line or closing word is not required. One trailing line break is not itself a blank line. Open brackets, quotes and paired fences must be closed. [Levels](#levels) and [bounded forms](#bounded) cover the detailed cases.

### P0 implementation detail

The formal model is written `P0 = (S, E, delta, O)`: S is the current reading state, E the input events, delta the state transitions, and O the constructed result. This notation summarises the preceding sections; [EBNF](#ebnf) describes the same forms through grammar rules.

The state holds the source position, reading mode, level and stack of open forms. The mode distinguishes ordinary source from a string literal, exact name, raw text and comment. The stack contains the root, short and vertical forms, bounded regions and local Mix documents.

Events represent the atoms, heads, separators, level changes, blank lines and end of input that are read. A blank line resets the level to 0; it is not written to the graph. Source ranges preserve the actual boundary without inserting a fictitious delimiter.

The result retains structures, Frames, atoms, comments, markup and source ranges. Resumed reading follows the same rules as reading a full input. A source byte coordinate, Unicode character number within a token and displayed text position are distinct; the [Cursor and Mix contract](../com.mtk.map/p0/README.md#p0-mix-parser-contract) describes their relationship.

The [parsing architecture](EXPRESSION_ALGORITHM.md#single-parser-and-grouper) connects common expression construction to subsequent grouping. The parser itself preserves the notation; the graph builder's recognition of primitive types is explained [at the start of the grammar](#structure).

Source: §15.0.

<a id="fixtures"></a>

## 25. Original literal-boundary examples

These preserved lexical examples illustrate literal boundaries. They do not override the current automaton or establish implementation test results; validation expectations are specified in this grammar, in particular in the [observations of blank-line closure](#levels).

**Historical source excerpt; the section text states the current rule** — `Lingvamyxa_spec.txt`, 9297–9303.

````text
    f("""a
    ) # not syntax
    """" stays data
    b""", '''c
    ( # not syntax
    '''' stays data
    d''', tail)
````

**Historical source excerpt; the section text states the current rule** — `Lingvamyxa_spec.txt`, 9315–9321.

````text
    doc:
    ====
    alpha
    === literal content
    beta
    ====
    end: doc
````

<a id="receiver-library-syntax"></a>

## 26. Common methods and signature descriptions

Common methods use the same names, Frames and arguments as user methods. For example, `satisfies` checks data admission and `copy` copies a source; semantics determines their purpose while their notation remains common.

Signatures have two forms. `Name :: DATA` declares a named description from a data structure. The `->` constructor takes types: input types come first, and the final type describes the result. Both forms create the same kind of signature.

Outside the named declaration's own contract, these descriptions are interchangeable. Parameter labels do not change positional type compatibility; the types themselves and their order are preserved. [Signatures](LMX_semantics.en.md#fn-forms-equivalent) explains the details.

Expressions containing library methods retain written groups and use the [common grouping rules](LMX_semantics.en.md#expression-structural-grouping). A method's contract determines whether it receives a value, a writable place, a name, a type or a source structure. The full [common method reference](LMX_semantics.en.md#functional-receivers) explains these differences.

<a id="postfix-pattern-grammar"></a>

## 27. Prefix types and Pattern operands

One form can denote a name, type or value; the receiving method assigns its role. For example, `[N]T` in a type description adds an axis of size N, `value[N]` selects an element, and `struct\(N)name` selects a field occurrence. [Paths](#paths) and [array sizes](#sized-array-postfix) explain these distinctions.

The character `@` before a type description constructs a pointer type; before a value, it takes an address. For a link, the mention of a Structure by its name, this is the Structure's address; for a variable, it is the address of its place. The [type contract](CORE_SEQUENCES_REGEX.en.md#types) defines the common NAME, TYPE and VALUE roles.

`then`, `times`, `atLeast`, `atMost`, and `optional` are ordinary discovered Expression operands. Repetition has multiplication priority; then has addition priority; the existing | retains its priority and gains a Pattern branch. Arity is checked after grouping. Neither these words nor ordinary sequence method names create a new grammar or change the common structural grouping or the application adapter. All exact contracts and examples are in [the Expression and Pattern sections](CORE_SEQUENCES_REGEX.en.md#patterns).

<a id="conditional-slice-grammar"></a>

## 28. Conditional expressions, slices, depth and square operations

Square regions, the conditional form and modifiers use common LMX notation. The parser preserves their parts and boundaries. Semantic analysis then determines where an operation, index or slice is written. The [square-bracket contract](BRACKET_SUBPARSER.en.md) explains the common order, and [tensor expressions](TENSOR_EXPRESSIONS.md) covers computations over axes.

### The conditional form and slice boundaries

In `a ? b : c`, the condition `a` selects one branch, `b` or `c`. The signs `?` and `:` belong to one operation, `?:`. Only a separate `:` atom at the same structural level can pair with `?`. It pairs with the nearest waiting `?`.

A colon attached to a name opens a Frame under the ordinary rule. Thus the form `a: b` in `flag ? a: b` does not complete a conditional expression. Nested groups, complete Frames, Mix marks, literals and exact names retain their own boundaries.

The parser retains both branches, and execution selects just one. The conditional operation binds more weakly than `||`, more strongly than assignment, and groups to the right. The direct call `` `?:`(a b c) `` uses the same lazy contract: the unselected branch is not evaluated. See [conditional expressions](TERNARY_AND_SLICES.en.md#conditional).

In a slice, free colons separate start, stop and step. A colon paired with `?` belongs to the conditional form first. When a slice is interpreted, the compound atom `::` denotes two separators, as in `a[::2]`. The parser still preserves it whole. The atoms `:=` and `.:` do not become slice separators.

```lmx
values[lo():hi():step()]
values[::2]
values[::-1]
values[flag ? 1 : 2:6]
values[(flag ? 1 : 2):6]
```

Every present slice part is a complete expression. An omitted part is absent: it is not zero or an empty group. A negative slice bound counts from the end, while a negative scalar index is invalid. The [slice contract](TERNARY_AND_SLICES.en.md#slice-contract) collects the checks and default values.

### The depth modifier

The form `.(expression)op` supplies an operation or call with its named `depth` argument. Its graph is one Structure headed by `.`, containing the depth expression and operation `op`. The same principle applies before a compact square operation.

| Source | Base operation | Actual depth |
| --- | --- | --- |
| `a + b` | `+` | Absent; ordinary arithmetic uses scalar cells by its own default |
| `a .(0)+ b` | `+` | Present integer 0 |
| `a .(d + 1)+ b` | `+` | Value of the complete expression `d + 1` |
| `a .(2)[*] b` | `[*]` | Present 2, applied to this whole/default method |
| `1 + .(2) myFunc(a b)` | `myFunc` | Named argument of the call: `myFunc(a b, depth := 2)` |

A present `depth` is evaluated once when the operation requests it. If a branch is not executed, its depth expression is not evaluated either. An absent argument preserves the selected method's default, which is distinct from an explicitly supplied number.

**For standard array traversal, depth 0 means maximum depth.** With an array of K axes, a positive depth d traverses the first d axes and passes a cell with K − d remaining axes to the method. A value d > K is invalid. Depth counts array axes rather than pointer or parent transitions.

The method receives the selected cell whole. For a matrix at depth 1, that cell is a row. Scalar `+` cannot process it without a suitable contract; depth 2 or 0 selects individual elements. A method for a whole row can explicitly perform another array operation.

Ordinary elementwise arithmetic defaults to full traversal. Matrix operations `[op]`, reducers, and methods accepting a source structure or type retain their own defaults. Thus `A [*] B` and `A .(0)[*] B` can pass different cells to the base method. [Operator depth](OPERATOR_DEPTH.en.md) explains shape agreement and retained `$x` values.

A user method may give `depth` another meaning: a mode, count or setting. The ordinary argument contract accepts the declared integer type, including negative numbers. Standard traversal restrictions apply only to that traversal. Thus `a .(-1)myOp b` is valid for a method that accepts that setting.

Generic methods obtain the type argument automatically under the common call rules. Unary and binary forms are registered in `sys.operators`. Only explicit depth adds `depth := val`. The graph stores `.(exp)op` as a Structure headed by `.` with fields `exp` and `op`.

### Assignment and exact names

`:=` performs ordinary elementwise assignment, including permitted scalar filling. An array assigned to an array follows the [rule of lengths](ARRAY_STORAGE.en.md#array-lengths); a selected slice requires its exact shape. `.:` assigns to a slice with **broadcasting**, matching right-hand axes to the destination shape. Right-hand axes align from the right. Each right-hand axis length must match its corresponding destination axis or equal 1.

```lmx
(a b c) := (b c a)
values[::-1] := values
values[:] := 0
matrix[:][:] .: row
```

These are separate operations with their own contracts. A depth modifier does not turn one into the other. [Assignment semantics](LMX_semantics.en.md#pointer-assignment) explains obtaining the right-hand side and writing to the destination.

Backticks preserve one exact token: `` `[*: 1:0]` `` is a literal name rather than a square operation. A depth modifier is not appended inside the name. Quotes do not change how an argument is obtained either. See [operation forms](OPERATION_FORMS.md).

### Square operations

A square region can specify an operation over whole arrays or explicitly selected axes. The operation name is resolved first. If it does not denote such an operation, the region is read as an index or slice. This order determines the region's meaning; precedence subsequently determines its place in the surrounding expression.

| Form | Axis list | Meaning |
| --- | --- | --- |
| `A [*] B` | Absent | Declared default matrix multiplication |
| `A [*: -> 1 0] B` | Absent | Same default multiplication, output permutation |
| `A [*: ()] B` | Present empty | Explicit indexed outer product |
| `A [*: 1:0] B` | Present | Indexed product with default summation |
| `A [+: 1:0; reduce := min] B` | Present | Indexed addition with explicit reducer min |
| `A [/] B` | Absent | Whole right solve |
| `A [/: 0=0] B` | Present | Declared indexed division |
| `[+: 1:]A` / `[*: 1:]A` | Present | Unary sum / product |

A square operation has a binary form, separated from both operands, as in `A [*] B`, and a prefix form, which adjoins its operand, as in `[-]A`.

An absent axis list differs from a present empty list. An option or `->` does not itself create an axis list. Unary `[*: -> ...]A` follows its geometric contract. Ordinary `*` remains elementwise, while `[*]` denotes matrix multiplication. A returned array occupies one argument.

The forms `[f(x)]` and `[f: x]` produce the same Frame. Their meaning depends on what `f` denotes: a matrix operator, method or value. The [path section](#paths) explains the distinction. An explicit call to the exact method `` `[]` `` uses the same argument preparation for its [contract](BRACKET_SUBPARSER.en.md#square-receiver).

### Lexical boundary details

A bracket attached to a word belongs to the head: `a[i]` produces a structure named `a[`. The form `a [i]` retains the atom `a` and a separate square structure `[`. After `)` or `]`, the next square region is also headed by `[`. The parser preserves the written structure; when processing selects ordinary indexing, `[` must directly follow the complete expression on its left, including after `)` or `]`. In that role `a [i]`, `makeArray() [i]` and `a[i] [j]` diagnose missing glue rather than falling back to Array. An Array value in a separate actual position and a square operation keep their roles. The clean graph and printed round-trip preserve logical attachment; the P0 representation remains open.

The use position must suit the operation. For example, `A [*: 1:0] B` describes an operation between values, while `a :[*: 1:0]int` incorrectly uses it in a type position. [Square-region diagnostics](BRACKET_SUBPARSER.en.md#square-rejections) covers these cases.

Outside protected text, `.(` starts a modifier before the dot could become part of a number or indentation. Thus `1.(2)+3` contains the number `1`, a modifier with `2`, the sign `+` and the number `3`. In contrast, the first number in `1.+2` is `1.`. Decimal `1.5` and `.5` keep their numeric reading.

The type constructors `[](N)int` and `@(N)int`, square values and index suffixes have their own positions in the common structure. The same parser reads their contents. Methods such as `fuse(expression)` also receive an ordinary written form; their contracts describe how it is executed.

<a id="array-rank-and-values"></a>

## 29. Flat Array rank and square VALUE constructors

An array's type determines its axis count. The declaration `arr :[][][]int` has three unspecified axes; `[](3)int` describes the same type. The parser retains the complete head and initializer, and the graph builder uses the type description when constructing the array.

A declaration is filled by the common argument/default rules. A supplied argument skips the default; an unfilled required place is an error. A constructed Array value has its element-storage descriptor, including an explicit empty Array. When every axis length is specified, including zero lengths, the array has a fixed size. If any size is unspecified, the array is dynamic and can have reserved storage.

An array type differs from an array instance. Type descriptions are shared; declaring a pointer to the type does not create a target array. [Array storage](ARRAY_STORAGE.en.md#side-metadata) explains physical layout, reserve and writing through an existing descriptor.

Standalone `[items]` in VALUE position is an anonymous Array constructor.
Typed declaration initializers use the same parse, with element admission
supplied by their method; no intermediate universal Array is needed merely
for conversion. The resulting Array is one value, including `[arr2]` and `[]`.
The grouper consumes the constructor contract retained in the clean graph;
it does not decide whether to unwrap a VALUE by counting its elements.

```ebnf
square_value = "[", [element_stream], "]" ;
array_type_prefix = "[", [extent_expression], "]" ;
extent_expression = expression ;
```

These are applications of the common P0. Empty or sized attached TYPE prefixes,
index/slice suffixes, standalone VALUE constructors, and `.(expression)op`
regions are distinct by structure and receiving role. Newlines, shielded
literals, and nested forms retain their shared parsing rules.

### Initializer rows and ordinary DATA fields

Within a typed rank initializer, a current-level `;` ends a row; explicitly
separated row groups supply the same shape through common P0:

```lmx
[][]int: [a b c; a b d; a b c]
[][]int: [[a b c] [a b d] [a b c]]
[][]int: [1 2; 3 4; 5 6]
[][]int: [[1 2] [3 4] [5 6]]
```

The first pair has equal data and rectangular initializer rows `[3,3]`; the
latter pair has equal data and initializer rows `[3,2]`. These boundaries validate
and flatten the initializer; `[][]int` itself leaves both extents unspecified.
Persisting the respective dimensions requires `[3][3]int` or `[3][2]int` in TYPE.
Spaces between explicit groups are written separators.
These forms are **errors** because their row lengths differ:

```lmx
[][]int: [a b c; a b c d; a b c d e]
[][]int: [[a b c] [a b c d] [a b c d e]]
[][]int: [[a b c] [a b d] [a b c d]]
```

The first pair has lengths 3/4/5, the third form 3/3/4. These are
translator/interpreter shape diagnostics under the typed initializer contract,
not P0 refusals or a new category of catchable LMX exceptions.

An ordinary DATA Structure imposes no shared rectangular shape on its fields.
These valid forms both declare three equivalent anonymous Structure values:

```lmx
Struct: [a b c] [a b d] [a b c d]
Struct: (a b c) (a b d) (a b c d)
```

Field lengths 3/3/4 are valid; no separate array-of-arrays entity is introduced.
DATA retains the fields, the typed rank contract consumes row regions into
one flat storage, and the VALUE constructor `[arr2]` returns one whole Array.
The grouper sees the clean graph and receiving roles; original bracket choices
provide no flags or unwrapping branches.

Common P0 preserves semicolon boundaries under [§11](#separators). A comma separates fields within the current row. Nested calls, strings and bounded regions shield their semicolons from the outer level.
The common parser preserves the written graph. The TYPE consumer checks
rectangular row regions and explicit bounds, then obtains elements once in
source order. Rows flatten into storage; their boundaries are not retained as
implicit runtime extents. Shape needed later comes only from the canonical
left-hand type description and dimensions uniquely derivable from length.
[Algorithm and examples](ARRAY_STORAGE.en.md#constructors).

One index/slice suffix on a ready Array is flat one-dimensional access by
length. A complete adjacent scalar-coordinate chain is nD access; a chain
with slices selects retained axes. Backslash retains its ordinary Structure
path role:

| Named/mixed path | Indexed path for the corresponding i and j |
| --- | --- |
| `struct\struct2\field` | `struct[i]\[j]` |
| `struct\struct2\field[k]` | `struct[i]\[j]\[k]` |

Selecting a flat consumer neither changes the source rank/type nor performs
reshape. See the [access table](ARRAY_STORAGE.en.md#indexing) and
[positive declarations](TYPE_DECLARATION_FORMS.md#array-rank).
Operation depth uses retained logical axes: depth=0 selects maximum traversal,
and positive depth=3 on a rank-three Array reaches scalar elements. It does not
count separately allocated blocks or recursively followed references.

<a id="dynamic-type-postfix"></a>

## 30. Dynamic type-prefix counts

The forms `[](N)T` and `@(N)T` retain computations of axis count and pointer depth. In `[](sizes)T` an array supplies axis sizes. Prefix order and base matter: `[](R)@(P)int` and `@(P)[](R)int` are distinct requirements.

```lmx
volume :[](3)
intVolume :[](3)int
ptr_to_ptr :@(2)int
pointers :[](R)@(P)int
arrayPtr :@(P)[](R)int
```

A computed form remains **in its original structural form**, with its complete written head and expression graphs. `[n + 1]@(m + 2)T` retains both expressions. There is no `n0`/`n1` substitution, shared name template or unification of distinct lexical bindings. The same principle applies to `[e + 1]\(i + 2)@(j + 1)`, computed paths and `(exp)name` occurrence selection.

The builder evaluates closed parts made of constants and built-in operations. `i :int (2 * 3)` stores `{int 6}`. A variable, call or user operator keeps the expression for its frame. Numeric operands alone do not authorize execution of a user method during graph building.

Each execution resolves the computed type afresh in its actual frame. Its description belongs to the local type descriptor, an ordinary Structure subject to `satisfies`. It is not automatically added to the process-wide shared type table. Dense storage appears after resolving the concrete type and binding values under the ordinary rules; an actual suppresses its default.

`[]T` permits an unspecified axis size. `[0]T` specifies zero length and is distinct. Pointer depth must be determined when used. Compatibility follows requirements and resolved parameters, not equality of source head names.

[Full contract](TYPE_DECLARATION_FORMS.md#dynamic-postfix) · [Storage](ARRAY_STORAGE.en.md#dynamic-postfix).

The head `[2 + 2]int` also retains its written form: obtaining the ready extent 4 does not rename it to `[4]int`. The retained expression and the resulting concrete requirement remain distinct.

<a id="sized-array-postfix"></a>

## 31. Array axis sizes in TYPE prefixes

Each adjacent `[]` or `[extent_expression]` in a
complete TYPE requirement adds one logical Array axis, in outer-to-inner order.
`[]` leaves that axis size open; `[expression]` constrains its size to the obtained
nonnegative integer. Thus `[][3]int` has rank two with row width 3, and
`[2][5]int` has rank two, shape `[2,5]`, and ten elements. These are one flat
Array each, not separate kinds of nested containers.

The following independent declarations yield the same ordered payload; the written TYPE requirements remain distinct. The name may be omitted:

```lmx
var :[][3]int [1 2 3    4 5 6]
var :[][]int [1 2 3;    4 5 6]
var :[][]int [[1 2 3]  [4 5 6]]
var :[][3]int [1 2 3
              4 5 6]
```

The examples produce the same ordered elements but different shape requirements. In `[][3]int`, the type retains width 3, and the other size is derived as `6 / 3`. In `[][]int`, both sizes stay unspecified. To retain shape `[2,3]`, write `[2][3]int`.

Explicit initializer rows allow rectangularity to be checked before their elements are flattened into one sequence. The rows do not change the written type or become a hidden shape description. An ordinary line break inside a bounded initializer separates fields but does not create a row.

`[][]int` and `[](2)int` are the same normalized type. In contrast, `[2][3]int` and `[3][2]int` are different types despite equal total lengths. Omitting the name creates an anonymous value with the same requirement. An omitted written initializer leaves filling to the common argument rules; constructing a value does not imply zero-filled primitive elements.

A flat initializer is valid even when several axes are unspecified. `[][]int: [1 2 3 4 5 6]` stores six elements without guessing shape `[2,3]` or `[3,2]`. Flat operations are available immediately; an operation requiring axis sizes detects the missing shape.

A single unknown axis can be derived by dividing the length exactly by the positive product of specified sizes. Thus `[][3]int: [1 2 3 4 5]` is invalid: five elements cannot form a whole number of three-element rows. Contradictory rows, violated extents, and negative or noninteger sizes also cause errors. Zero padding and truncation do not repair the form.

When an axis size is zero, another unknown axis is not guessed. Thus `[0][]int: []` and `[][0]int: []` are valid incomplete zero shapes, while `[2][0]int: []` is fully specified. See [shape inference](ARRAY_STORAGE.en.md#shape-inference).

```lmx
[][N]int: [1 2 3    4 5 6]
[2][5]int: [[1 2 3 4 5] [1 2 3 4 5]]
[2][5]Struct: [[a b c d e] [e d c b a]]
[2]Struct: [a b]
var :[2]Struct [a b]
var :[]Struct [a b]
```

`Struct` is the complete element requirement in these declarations, and each
supplied element must satisfy it. `[2]Struct` means “Array of Struct with length
2”; the following `: [a b]` constructs an anonymous initialized value. With a
NAME before the initializer, the same requirement declares that named place.
No missing name or new user-visible type box is invented. With no own initializer,
`var :[2]Struct` receives its value under the ordinary argument rules. A supplied
actual suppresses the default. Without an actual, available lexical/contextual
source or permitted initializer, required filling fails. After the type and value
are obtained, the materialized fixed Array has a descriptor and storage for two
elements, without capacity; the type alone does not construct a value.

### Common parse and role handoff

An axis size is an ordinary expression. It can contain names, calls, nested groups, operations and a conditional form. The outer `[E]T` describes a type, while E is evaluated as a value and must yield one integer size.

This distinction survives nesting. In `[][sizes[axis]]int`, the expression `sizes[axis]` selects an element rather than adding another axis. In `[][length(row)]int`, a call computes the size. Semantic analysis obtains each size exactly once, from left to right, before checking initializer elements.

For example, `matrix :[rows()][cols + 1]int` retains two complete expression regions. The parser applies common nesting rules to them; colons and semicolons within nested forms remain in their own regions.

The receiving role is established before executing a head fragment. TYPE reads
the complete requirement; VALUE/PLACE reads the ordinary indexed value or place.
A declaration NAME is raw NAME and is not resolved as an initializer source.
The declaration delimiter `:` and the assignment operand `:=` are distinct:

```lmx
var :[2]Struct [a b] # sized typed declaration
[2]Struct: [a b]        # anonymous initialized value
Struct[2] := [a b]     # indexed write
Struct[2]: args        # indexed call
```

In the assignment, `Struct` is an existing indexed value. Index 2 selects its third element, and `:=` writes to that place. No array type is created by this expression: the examples show different uses of a form in different positions.

A composite head's contract determines its purpose. A failed index calculation cannot trigger another reading, and name capitalization does not select one. If the context leaves several valid contracts, ambiguity is detected before actions on data.

An extent must yield one finite nonnegative integer; 0 is a size, while negative,
noninteger, multiple or absent results are diagnostics. P0 only parses; the
translator diagnoses statically established violations, and the interpreter
checks dynamically obtained extents and shape at the reached operation. No new
catchable error family is introduced. Checked size arithmetic must not overflow
into a valid smaller count.

`[N]T` adds one axis of size N, `[](N)T` adds N unspecified axes, and `@(N)T` adds N pointer levels. Axis count and pointer depth are positive; an axis size may be zero.

A complete constant type requirement is stored in a shared immutable TYPE description; equal constant requirements use one type reference, **TypeRef**. A computed form retains its source expression and lexical bindings, and each evaluation creates its concrete description in the current frame’s local type descriptor. Matching obtained requirements do not imply identical addresses for those local descriptions. Variable names, initializer rows and lengths, and reserved storage do not form part of type identity. Specified sizes come from TYPE; a single missing size is derived from the current length only when the result is unambiguous.

A fixed-size array has no separate `capacity`. A dynamic array may have reserve: when capacity equals length, no separate record is needed; a larger reserve is described separately without changing TYPE. The original initializer is not retained as a hidden instance shape.

Admission as another type does not change the value's own type or remove its constraints. Resizing operations respect specified bounds and check the current size. [Canonical types](ARRAY_STORAGE.en.md#array-profiles) and [array representation](ARRAY_STORAGE.en.md#side-metadata) explain these storage rules.

`sys.descriptor(type(obj))` remains two ordinary nested method Frames.
The TypeRef returned by `type` already points to a TYPE-description Structure:
shared for a constant type or local for a computed type. The more specific
descriptor contract returns that same Structure.
An ordinary Array/Structure argument keeps the existing three-field-address
result. P0 introduces no integer-code lookup, raw-address cast or per-Array
description allocation. [Descriptor contract](ARRAY_STORAGE.en.md#type-descriptor).

[Full sized-prefix contract](TYPE_DECLARATION_FORMS.md#sized-postfix),
[shape inference and diagnostics](ARRAY_STORAGE.en.md#shape-inference).

<a id="ebnf"></a>

## 32. Surface-form EBNF

The EBNF records the forms described above. `::=` introduces a rule, `|` separates alternatives, unquoted square brackets mark an optional part, and braces mark repetition. The suffixes `*` and `+` mean zero or more and one or more repetitions. LMX characters appear in quotes; `? … ?` describes a condition in words.

Lexical classes follow the rules for [names](#identifiers), [literals](#c-strings), [raw blocks](#raw-quotes) and [comments](#comments). Line endings outside protected forms follow the common [level rules](#levels): a blank physical line completes blocks to the local root and resets the level to 0.

The graph retains every written group. Empty `f()`, `f:` and vertical forms have the same empty body; `f: ()` is `f(())`. Rule labels PREFIX, GROUP and INDEX identify source positions, not execution roles. A source region is an LMX field stream; it may contain multiple values and expressions. Each grouped unary or binary operation has a structural head and operands. Removing single-element wrappers during evaluation is described in [Expression semantics](LMX_semantics.en.md#expression-structural-grouping); this grammatical projection unwraps nothing.

```ebnf
    program             ::= { empty_line | physical_item }

    // Unicode is accepted. A line ends with LF; CR is ignored.
    newline             ::= LF
    // A protected literal's line endings are content.

    physical_item       ::= raw_file_comment_block
                          | block_string_literal
                          | logical_line

    raw_file_comment_block
                        ::= raw_comment_fence(N) trailing_horizontal_space newline
                              raw_block_content("#", N)
                            raw_comment_fence(N) trailing_horizontal_space
                              (newline | EOF)
                            where 3 <= N <= 80

    raw_comment_fence(N)
                        ::= exactly N "#" characters at column 0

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

    // These lexical classes do not reserve names or decide method roles.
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
    // Their semantic roles follow their written DATA/CODE context.
    // An optional end is handled semantically; return stays in its own context.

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
                            inside attached unary, call, type and path forms;
                            a binary operator requires surrounding separators
                            (a space or a line break that continues the expression) ?

    source_item         ::= [ disable_prefix ] colon_frame_body
                          | bare_atom_body
                          | [ disable_prefix ] structural_value
                          | single_declaration
                          | operator_expression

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
    // The compiler checks executable-code name restrictions (§5).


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
                            it, as `@` is; a complete path forms one
                            Structure with ordered pointer steps ?

    single_declaration  ::= name horizontal_space+ ":" type_head
                            [ horizontal_space+ expression ]
    type_head           ::= ? a complete attached primitive, pointer, array,
                            or computed type description; the colon touches it ?
    // A missing initializer is filled under the ordinary call rules.
    // In DATA/CODE a grouped type head retains a dense named array.
    // A user Structure head does not itself declare variables.
    // Direct children of case are branch Structures, including type names.

    operator_expression ::= unary_expression | binary_expression
    unary_expression    ::= prefix_operator operand
                          | operand postfix_operator
                            ? operator and operand touch: no space and no
                            line break between them ?
    binary_expression   ::= operand expression_separator binary_operator
                            expression_separator operand
    expression_separator ::= horizontal_space+
                          | ? a line break after which the next line stays
                            at the same level and continues the expression ?
    operand             ::= ? one retained operand, including a grouped
                            expression, value, place or unevaluated form ?
    prefix_operator     ::= ? built-in or registered prefix operator ?
    postfix_operator    ::= ? built-in or registered postfix operator,
                            including postfix "@" dereference ?
    binary_operator     ::= ? built-in or registered binary operator ?
    // Grouping obeys the registered form and priority, not DATA field names.
    // Prefix @ binds above postfix @, which binds above the path operator.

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
                          | single_declaration
                          | operator_expression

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
                          | single_declaration
                          | operator_expression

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

    access_suffix       ::= index_access_suffix | path_step | dereference_suffix
                            attached to the preceding source item
    index_access_suffix ::= square_form
    dereference_suffix  ::= "@"
    path_form           ::= lexical_start
                          | [ lexical_start ] path_base { path_step }
    lexical_start       ::= "\"
    path_base           ::= ? the initial value or lexical name ?
    path_step           ::= "\" name
                          | "\" occurrence_form
                          | "\" bounded_structure
                          | "\" square_form
    occurrence_form     ::= bounded_structure name
                            ? ')' touches the name; the expression is the
                            zero-based same-name occurrence number ?
    // All path components touch. One complete path is one Structure headed
    // by backslash, whose storage holds pointer steps in source order.
    // A computation Structure in a slot returns the next pointer.
    // The called operation name resolves in the current frame.
    // Occurrence (exp)name retains its full head and fields exp, name/call.

    square_form         ::= "[" [ field_list | vertical_field_list ] "]"
    // The general parser reads a square region like any bounded region;
    // there is no separate square parser. A colon right after a name or a
    // sign heads a Frame; a colon with no head on its left is an atom, and a
    // number is never a head. What the square Structure means, a head
    // prefix, a group, a call argument, an index, a slice or a matrix
    // operation, is decided by the semantic analysis when the clean graph
    // is built, with no translation (5.5.1, 5.7).

    depth_modifier      ::= "." bounded_structure operation_or_call
                            ? one Structure headed by ".", containing
                            the depth expression and operation/call ?
    operation_or_call   ::= ? the following operation or explicit call ?
    // The immediate .( opens the modifier. Its expression is preserved
    // and supplies named depth only when explicitly present.
    // No textual substitution or separate shadow expression is introduced.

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

    expression          ::= operator_expression | single_declaration
                          | structural_value
    // A source_region can contain multiple expressions and values.
    // Round, short, vertical and square forms retain all written fields
    // and nesting. Square regions recursively admit the other forms.
    // Runtime grouping and removal of single-element Expression wrappers
    // are evaluation semantics, not productions or graph rewrites here.
```

<a id="normal-form"></a>

## 33. Structural-result EBNF

In this projection, `Structure(...)` and `Frame(...)` describe the parse result. A Frame retains its head and its body. A comma separates fields; `;` closes a short form at its depth or, with no such form open, delimits anonymous Structures. How a body was completed — brackets, level changes, fences, blank lines or EOF — is a spelling and is not stored. This describes the stored Structure; semantics determines its later use.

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
         |  UnaryOperation
         |  BinaryOperation
         |  NamedPrimitiveRecord
         |  PathStructure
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


    UnaryOperation
        ::= Frame(OperatorName, Structure(Operand))

    BinaryOperation
        ::= Frame(OperatorName, Structure(LeftOperand, RightOperand))

    NamedPrimitiveRecord
        ::= NamedRecord(DeclaredType, ValueOrRetainedComputation)
        // address -> name stores the declared variable name.

    PathStructure
        ::= Frame("\\", Structure({ PointerStep | ComputationStructure }))
        // A computation step returns a pointer, not a new name lookup table.

    MixStructure
        ::= Structure(LocalRootBlock, MIX_BRACES)

    // Written end/return/until remain ordinary fields at their source levels.
    // Semantic interpretation uses their original occurrences at those levels.
    // All Structures and literal spellings remain as written; evaluating
    // an Expression later does not modify this grammatical result.
```
