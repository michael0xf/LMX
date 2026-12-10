# LMX grammar

<a id="graph-records-and-execution"></a>
Building the pure graph is a grammatical operation. All written Structures and literals retain every occurrence. Semantic checks apply to the data used when calls are compiled or executed. Written methods, operators, modifiers and expressions, including square-bracket contents, remain ordinary LMX graph Structures. They acquire their effects in the executing CODE/frame context under the selected method contract. Raw graph `\`/`[]` reads and writes use the ordinary Structure/Array rules without restrictions inferred merely from those semantic roles. Uninitialized and terminal primitive declarations instead refer directly to arena `{type value}` records; an uninitialized payload has zero bytes, not a numeric-zero value. All of that information remains reachable from the graph. [Representation and execution](LMX_semantics.en.md#pure-graph-and-execution).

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
- [23. C and Python gateways and profile boundaries](#foreign)
- [24. The single P0 automaton](#automaton)
- [25. Original literal-boundary examples](#fixtures)
- [26. Method library syntax, 22 November 2026](#receiver-library-syntax)
- [27. Prefix types and Pattern operands](#postfix-pattern-grammar)
- [28. Conditional expressions, slices, depth and square operations](#conditional-slice-grammar)
- [29. Flat Array rank and square VALUE constructors](#array-rank-and-values)
- [30. Dynamic type-prefix counts](#dynamic-type-postfix)
- [31. Array axis sizes in TYPE prefixes](#sized-array-postfix)
- [32. Surface-form EBNF](#ebnf)
- [33. Structural-result EBNF](#normal-form)

<a id="parser-semantic-boundary"></a>
## Source levels and semantic roles

P0 builds the source tree from indentation and the common structural boundaries. A decrease to any established level completes the intervening vertical blocks and selects the next field's parent. This rule applies equally to DATA and CODE, including decreases through several levels. Indentation is sufficient to complete a block; an explicit closing word or fence is optional.

`return`, `end` and `until` use ordinary atom and Frame forms. Every occurrence stays at its written level. In DATA, `return` describes the result contract. In CODE, it performs the return from the enclosing callable. A written `end` receives its optional completion meaning from the semantic handler for its context.

In this method-body fragment, `if`, `else` and the last `return` are siblings:

```lmx
@size_t: place reserve_query\find(arena item)
if: place = 0
    \result := item\length
else:
    \result := \place
return: 0
```

Both branches continue to `return: 0` in the enclosing method. A headed Structure in CODE calls its target; the following sibling return belongs to that enclosing CODE. [Return and end](#close).

The same indentation rule applies to stored data. The following root has three fields: Document, end and return. The end and return fields keep their written data:

```lmx
Document:
    section:
        leaf: 1
end: heading
return: "label"
```

A fence of 3–80 dashes remains an explicit structural boundary. Blank physical lines, paired delimiters and protected literals follow their own structural rules. A local Mix document uses the same parser; the Mix consumer interprets its end occurrences.

<a id="scope"></a>

## 1. Scope and sources

**Current extension:** [types, universal sequences, generic patterns, and callable adapters](CORE_SEQUENCES_REGEX.en.md). The root specifications of this uploaded archive govern this edition; old contradictory spellings are superseded.

This grammar specifies P0 lexing and structural parsing: fields, Frames, levels, closers, and Mix. Value, call, and kernel semantics belong to [L3](LMX_semantics.en.md). The accepted author clarifications, including the parser/semantic boundary of 2026-12-06, govern this revision. The field-stream rule makes `import`, `copy`, and `merge` consume ordinary CODE arguments everywhere, including when a DATA context accepts their results ([composition](LMX_semantics.en.md#composition)). The full source representation, including terminal typed leaves with zero payload for uninit, and ordinary replacement of graph fragments are stated in [program representation](LMX_semantics.en.md#program-representation) and [graph assignment](LMX_semantics.en.md#graph-fragment-assignment). [Source comparison](source-comparison.en.md) records provenance. Extracts attributed to the former `Lingvamyxa_spec.txt` illustrate unchanged lexical rules or are explicitly historical; they do not establish an alternative current language.

The grammar introduces no nested-function declaration inside executing CODE. A headed Structure there is interpreted by its ordinary receiving/call contract; DATA describes method Structures. P0 preserves the written nesting without manufacturing captured CODE environments or runtime frames. Actual-parent DATA, including `parent = 0`, and retention of active outer DATA belong to [execution semantics](LMX_semantics.en.md#retained-data-frame), not to a second parser or a lexical-nesting syntax extension.

<a id="structure"></a>

## 2. Structures, fields, and Frames

Sources: §§0, 3.2–3.4, 4.0, 4.8–4.9, 5, 15.

A grammar rule is universal within its domain: a name, type, nesting level, or translator convenience creates no separate syntax branch. Apply the current requirements by their specific subject and revision, and correct superseded prose directly. Only an explicit contradiction that remains between current governing requirements is referred to the author with both provisions and a minimal differing example. Deriving a result from the common rules requires no separate permission and must not be replaced by special-case parsing.

P0 builds ordered Structures, Frames with their complete written heads, atoms, and Mix nodes with source spans. A Frame has a head and one argument Structure. Field order is preserved; an anonymous Structure is also a field. A physical line is not an abstract-tree container. The clean graph fully reflects the written source. All methods remain as written; terminal primitive leaves are included in their direct `{type value}` representation at the address held by the Lmx cell. An uninitialized leaf contains only its TypeRef and zero value bytes. Computations, transformations, and DATA acceptance of emitted fields occur in the namespace; they do not evaluate or expand methods away in the source graph. Explicit graph assignment can replace those written fragments under the [semantics](LMX_semantics.en.md#graph-fragment-assignment). The typed-leaf representation licenses no eager computation of a nonterminal RHS. A declaration containing a call or an Expression is represented by an LMX Structure. An Expression and its nested forms, including the contents of square brackets, likewise remain LMX Structures. Comments belong to the same graph. When the graph is printed, P0 places any `{#MIX}` marks at their anchors according to the [Mix rules](#mix). With no marks, this step is unnecessary.

The colon separates a head from its argument Structure. It does not by itself mean assignment, a key–value pair, or a type annotation. `if:`, `int:`, `[]:`, and user heads use the same form. Named signature declarations use the ordinary expression operand `::`, described below; it is not another colon-Frame form. A consuming profile determines the head's meaning and field roles after parsing. Nesting alone does not make a Structure executable.

`name :: data` uses the ordinary expression operand `::` to declare a signature. The left occurrence is the declaration identifier and the defined single-template form receives one complete DATA description on the right. The right side describes ordered input types and, when present, a `return` result. The left identifier is consumed as a name to declare, not resolved as an existing value. `::` is recognized as one operator token before the single colon. Whitespace is not required around that token: `Name::A`, `Name ::A`, `Name:: A`, and `Name :: A` have the same operator and operand boundaries. They are not two nested single-colon Frames. Common expression rules form its operands: `Name :: A B` does not provide the required single right description; `Name :: (A B)` has one Structure argument. The single-colon Frame rule is unchanged, and neither short-form nor compact-call argument interpretation is substituted for the expression contract. This is the only current named-signature spelling; the former named method is removed without an alias. For example, `SumSignature :: (int: a; int: b; return: int)` creates a named signature description, not executable code. A selected callable is an ordinary Structure `C`, and its actual `parent(C)` supplies DATA. Methods are ordinary Structures declared in DATA; CODE does not declare nested lexical functions. A structural `catch` contains immediate shared DATA fields followed by one or more named CODE children. Each has `catch` as its actual parent and admits an ordinary call. Failure delivery preserves the handler scope and its control-flow targets; see [structural handlers](LMX_semantics.en.md#catch-common-model). P0 preserves every written method and group; it does not resolve a signature, prepare a namespace, or execute initializers. Qualified helper heads such as `sys\check(@S)` and `sys\translate(@S)` use ordinary paths and Frames. See [named signatures](LMX_semantics.en.md#fn-signature) and [structural calls](LMX_semantics.en.md#call-receivers).

Positional fields retain their order. A nested Frame stays an ordinary Frame and does not by itself name a formal; a named argument of a callable is written with the operator `:=` ([§21](#operators)), whose meaning the semantics defines after P0. Parameter names, table meaning, column count, named-argument validation, and execution are not inferred by P0 from visual alignment. There is no separate anonymous-function or label grammar; `outerLoop:` with a body is an ordinary Frame.

The left side of `:=` may be an unnamed Structure of places: `(a b c) := (c, a, b)` and `(a b) := (copy(@Pair))`. The RHS must satisfy the one-argument group-assignment contract; grouping of a computed lmx preserves its own region under the common semantics. A nonempty bounded Structure followed by `:=` is the left side of the write; the right side is parsed by the common expression rules. That assignment case is separate from a group in a Frame head: the common head grammar admits a written bounded group, including a nonempty one, as a head before `:`. Thus `(Model): p` is retained as a Frame with the complete grouped head; the head consumer decides whether that description is admissible. A group after a type prefix is not the base of a head: it is the count of the prefix ([§30](#dynamic-type-postfix)). `(): value` retains its ordinary empty-head form ([§14](#bounded)). Group positional assignment written `(a b) := (copy(@Pair))` follows [semantics](LMX_semantics.en.md#group-assign): values are obtained before the first write, and the written RHS group is one argument. Removing that group is not a universal equivalence. `@Pair` supplies the whole named source to copy, and its computed lmx-link result retains its own region inside the RHS group. These consuming rules do not change P0. Ordinary `:=` assigns corresponding elements, including a group of places, and supports its declared scalar fill. `.:` is a separate slice assignment with broadcasting to the fixed destination shape; neither name is a rank decoration of the other.

**Source excerpt** — `Lingvamyxa_spec.txt`, 2148–2148.

````text
    f(a, b, c)
````

<a id="positions"></a>

## 3. Source bytes, lines, and coordinates

Source: §15.0.

P0 positions and spans refer to original bytes. For diagnostics, CRLF is one line break of width two bytes; LF and lone CR are breaks of width one byte. The buffer is not rewritten to normalize lines. In `a`, CR, LF, `b`, byte `b` has offset 3 and coordinates 2:1 with a 1:1 base. A position on the LF of a CRLF pair has the coordinates after its CR. Slice ends are exclusive: a CRLF cut between CR and LF counts as a lone CR within that slice.

String-value decoding is separate from source coordinates. Generated text files use LF; input may contain LF, CRLF, and lone CR. Line breaks within a shielded literal do not produce outer Structure level events.

<a id="numbers"></a>

## 4. Numeric literals

Source: §3.4.1.

Integer and floating literal forms follow ANSI C/C99: decimal, octal, and hexadecimal integers, integer suffixes, decimal and hexadecimal floating constants, exponents, and floating suffixes. Whitespace separates neighboring numeric fields; operator spelling remains in the common token stream according to lexer rules, rather than introducing a new naming form. Numeric-looking text in backticks is an exact identifier. Before consuming a dot into a number, lookahead reserves an immediate `.(` for an operator or function modifier: `1.(2)+3` therefore does not start with number `1.`. Decimal `1.5`, `.5`, and `1.` remain valid; the [discrimination algorithm](#conditional-slice-grammar) uses common P0. A number runs as a C preprocessing number does: from its digit, or from a dot and a digit, through the bytes of a word, a dot that `(` does not follow, and a `+` or `-` right after `e`, `E`, `p` or `P`. A spelling that names no number, such as `08`, `0x` or `1e`, is still one field: the builder keeps it as its spelling, like a number that fits no TYPE, and only compilation refuses it.

**Source excerpt** — `Lingvamyxa_spec.txt`, 2187–2194.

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

**Source excerpt** — `Lingvamyxa_spec.txt`, 2198–2206.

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

The graph name of a written identifier consists of every byte of its token. Both enclosing backticks and both bytes of every internal pair belong to an exact identifier's name. The tokens `x` and `` `x` `` denote distinct names. For `` `@name` `` and `` `++counter` `` the same one-token boundaries apply in Frames and Expression. The ordinary `@` method retains its bare spelling. [Names and paths](LMX_semantics.en.md#fields) · [Operation forms](OPERATION_FORMS.md).

Sources: §§3.4.2–3.4.3, November 28, 2026 revision.

A portable bare identifier has the form `[A-Za-z_][A-Za-z0-9_]*`. Backticks (U+0060) delimit an exact token. The scanner passes a doubled internal backtick as part of the token. Spaces, operator characters, brackets, punctuation, line breaks, indentation and backslashes inside it are preserved. A backslash introduces no additional escape and shielded contents are not parsed again. An unclosed token or NUL within it produces a source diagnostic. A token consisting of two backticks gives a two-byte name.

Names of the parser and of the clean graph are wider than names of the language. LMX is first a language for describing data, and the programming language is built on top of it. The parser therefore takes as a bare name whatever the data grammar does not use for its own structure, and the clean graph keeps that name as written; this is computed from the parser's own set of forbidden characters, not from a list of allowed ones: the structural characters and signs of the data grammar. The forbidden set is two lists: the structure — space, tab, line breaks, `,` `;` `(` `)` `[` `]` `{` `}` `#`, the backtick and both quotes — and the signs `= : . \ ? + - * / % ! < > & | ^ ~`. Every other byte belongs to a word: `@`, `$`, `_` and every non-ASCII byte too, except the byte with code 0, which no name holds; outside raw text, block text and comments that byte is refused. A dot inside a word is a byte of the word (7.3), and a word does not start with a digit, which starts a number. `@` is not among them: it plays no role in the parser and is an ordinary word character, so `@x` is one word and `@ x` is two words, `@` and `x`. The parser takes as a name or a head whatever its syntax, needed to build the tree, does not forbid. The translator's grammar is unchanged. The parser knows no unary operators: a sign is an atom of its own, and `1 +2` is `1`, `+`, `2`. The language narrows names only inside the tree of compiled methods (the call tree that `sys\compile` compiles): a variable and a Structure there take the portable form above, and the semantic analysis of compilation checks it, not the parser. Access into described data takes any name: `data\field\[getHrenIndex()]всякаяХрень` selects, inside `data\field`, the occurrence of the field `всякаяХрень` whose number `getHrenIndex()` computes. A typed data declaration takes any name as well: the builder of the clean graph already analyses primitive types and stores such a declaration as a value record, so `всякаяХрень` may just as well be an array of primitives, and `data\field\всякаяХрень[getHrenIndex()]` indexes it. `data\field\всякаяХрень[getHrenIndex()]` is an array element; `data\field\[getHrenIndex()]всякаяХрень` is not an array but an occurrence of the name. Both forms are possible outside the tree of compiled methods.

Where a consumer explicitly accepts a name as a string, the key is the length and bytes of the `[]char` value. Double quotes delimit a literal. The string contents are passed as one key even if they contain a path separator. NUL is rejected at the name boundary. An admitted empty string supplies a zero-length name. Name absence has a separate representation. In an ordinary value position the string remains data. System methods provide access to names and changes to the graph; name lookup uses a scope and, where names repeat, an occurrence. See [names, addresses and field moves](LMX_semantics.en.md#field-name-keys).

The reserved context meaning belongs to bare `node`. The token `` `node` `` gives a distinct key that resolves under the ordinary rules in a user-name position. Admitted names retain exact length-and-byte comparison, case, and their original Unicode form. Service names, fields, formals, named actuals, `end` targets and method references follow one rule.

**Source excerpt** — `Lingvamyxa_spec.txt`, 2224–2224.

````text
    [A-Za-z_][A-Za-z0-9_]*
````

**Source excerpt** — `Lingvamyxa_spec.txt`, 2297–2297.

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

**Source excerpt** — `Lingvamyxa_spec.txt`, 2365–2376.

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

**Source excerpt** — `Lingvamyxa_spec.txt`, 2380–2381.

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

**Source excerpt** — `Lingvamyxa_spec.txt`, 2422–2423.

````text
    """text"""
    '''text'''
````

**Source excerpt** — `Lingvamyxa_spec.txt`, 2450–2452.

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

**Source excerpt** — `Lingvamyxa_spec.txt`, 2495–2496.

````text
    ===
    ====
````

**Source excerpt** — `Lingvamyxa_spec.txt`, 2549–2552.

````text
===
line one
line two
===
````

<a id="comments"></a>

## 9. Comments and disabled blocks

Source: §4.10.

Outside a shielded literal, `#` followed by a space, a tab or the line end starts a comment through the end of the physical line or of the document; preceding code is parsed normally. A parsed comment is retained in the clean graph and is available when [emitting LMX text](LMX_semantics.en.md#source-codec). The comment text does not execute. `#` written immediately before a structure disables it, together with its vertical body, while retaining them in the graph: right before the head of a Frame (`#Draft:`, `#block: a b`) or right before the opening bracket of an anonymous Structure (`#(a b)`). The `#` becomes part of the structure's name: `#Draft` for a named structure, `#` for an anonymous one; the translator ignores such names. A comment `#` is followed by whitespace or the line end, so `# Draft:` is a comment. A `#` followed by anything else, such as `#abc` or `#)`, is an error. The marker does not affect the level. The disabled fragment must remain grammatically valid: levels, brackets and literals follow the ordinary rules. Indentation alone completes vertical blocks in the disabled source too. Execution completion contracts do not apply to the disabled data; ordinary semantic processing and definition registration are not performed for the disabled body.

A raw file-comment fence is a column-zero line of N `*` characters, where 3 ≤ N ≤ 80, with only optional trailing spaces and tabs. Its closing fence must have the same length. Inside, any characters are allowed, including the character with code 0; brackets and indentation remain text. A word of M asterisks, where M > N, loses one character: M − 1 remain, and the word stays content. Shorter runs are kept in full. The comment text is retained in the graph. Fences do not nest; a closing fence is required.

A comment `#` acts through the end of the physical line or of the current document, whichever comes first. The main document ends at input end; a Mix document ends at its closing `}` ([§19](#mix)). Thus `x: a {# )} b` ends the comment at `}` and closes the mark without a lost-parenthesis error. A physical line containing `#` is not a blank-line boundary, even if comment stripping would leave whitespace. Implementation status remains separate from this normative grammar; the [implementation notes](implementation-notes.en.md) are not evidence that every current requirement has been tested.

**Source excerpt** — `Lingvamyxa_spec.txt`, 4016–4017.

````text
print: count # print the current value of count
# this whole physical line is a comment
````

**Source excerpt** — `Lingvamyxa_spec.txt`, 4061–4063.

````text
    ***
    ****
    *****
````

<a id="frames"></a>

## 10. Compact, short, and vertical forms

Sources: §§4.0–4.3.

`f(a, b, c)` is a compact Frame with a bounded argument Structure. `f: a b c` opens a short form at level N; its tail is at implicit level N + 1. An empty opening-line tail may continue with vertical children. A colon admits a bare, exact, or symbolic head.

Horizontal whitespace and commas separate fields of the current tail. A single physical newline resets the counter to the completed physical line's level but does not by itself complete the Frame. A blank physical line is the separate full-block boundary defined in [§15](#levels). Implicit levels of nested inline heads do not persist across the newline. The next item or marker determines continuation or closure under the shared [level model in §15](#levels); this model distinguishes the physical line's level from the depth of its open inline tail.

The two-field `int: i 5` and typed-head `@Model: ptr Other` use ordinary Frames. P0 retains the complete head and tail without choosing field roles from the spelling. `@: ptr Model: Other` instead contains a nested Frame in its tail; it does not acquire a typed requirement/candidate meaning. The current method contract consumes NAME/TYPE/VALUE roles after the common parse. Composed typed heads use this same mechanism, not a dedicated []/@ parser.

The type requirement in a declaration is entirely before the colon: `@Model: p` and `@int: left` are typed reference declarations; `[]Model: arr` and `[]int: values` are typed array declarations. Array methods accept both a NAME followed by a square initializer and an anonymous square initializer: `[]Model: arr [Model Model]`, `[]Model: [Model Model]`, `[]int: values [1 2 3]`, and `[]int: [1 2 3]`. The square group supplies initializer elements under the method contract; it is not an index attached to an inferred declaration name. These [eight positive forms](TYPE_DECLARATION_FORMS.md#1-eight-author-approved-forms) use the same Frames and preserve the complete head, source group and ordinary element admission.

P0 preserves every written argument boundary: `f()` has no actuals, `f(())` one empty group, `f(a b)` two occurrences and `f((a b))` one group. The consumer processes one ordered actual sequence. The grouper preserves separate Expressions and processes a data link within its own group, including a computed result. When evaluating an Expression, the runtime removes nested single-element wrappers: `(((1)))` reduces to `1`, while `(((1 2 3)))` reduces to `(1 2 3)`. The second case retains one group containing three elements. An empty group is retained; the source graph remains as written. Whole named structural sources use `@S`; copy/merge/import check their source counts on the resulting sequence under their own contracts. The target is resolved explicitly and no alternative actual reading chooses it. [Current actual contract](LMX_semantics.en.md#whole-arguments).

```lmx
Struct:
    merge(@A @B)
    merge(@C @D)
    copy(@E)
```

A declaration actual such as `int: item next()` is read as a DATA Structure under the resolved declaration contract. It is supplied, not called, so passing it does not execute the declaration or its initializer. P0 preserves the complete written form. The consumer applies ordinary argument mapping: an unnamed declaration Structure goes to the current positional receiving variable with ordinary admission; an explicit outer `formal := declaration` selects that receiving name. The declaration's internal name is never searched among the receiving inputs, even if an input happens to have the same name. That internal name remains part of the supplied Structure and does not alter the positional counter. This DATA reading does not turn an ordinary `Producer()` into a nonexecuted declaration: it remains an explicit call in the CODE arguments of `import`, `copy`, or `merge`, including in DATA placement. Bare Structure references and anonymous Structures remain values, not implicit calls. Thus both `merge(@A @B)` and `merge((int: x 1) (int: y 2))` provide structural source values. An anonymous container is not itself an implicit call, but its contents may contain explicit calls or computed initializers processed by ordinary contracts. Grouping neither quotes away those operations nor requires eager evaluation of every initializer. See [declaration arguments](LMX_semantics_guide.en.md#declaration-arguments).

When an indented body follows existing inline arguments, the down/up level transition preserves a new Structure-field boundary. Vertical tokens must not simply be flattened into the inline tail. Ordinary P0 does not infer argument counts from head signatures.

The common parser reads the arguments of `f(@S)` and `sys\compile(@S)` by the same rule. In either call `@S` is an expression that yields the address of the named Structure `S`. If `p` already holds that address, `sys\compile(p)` passes its value. The grouper forms the expressions, then the selected method admits the arguments under its contract. In the declaration `T: S` the link atom `S` preserves a group. In `10 * S` the grouper uses that group as an operand and `*` as an operator. The primitive types in `f :: int -> (int int)` are written without `@`.

The forms of a structural call use the same Frame and ordinary argument parsing: `call(@C)`, `call(@A @C)` and the by-name records `C()` and `C(args)` (`C` is the executed Structure, `A` the Structure of actual arguments). The consumer binds positional and named parts after P0. `args` is the Structure of actual supplied values, as in an ordinary call; the input places and the result are described by the data `parent(C)`. This introduces neither special signature syntax nor a call parser branch. The forms and the common execution path are defined by [semantics](LMX_semantics.en.md#call-receivers); the six former forms of `call` and `fncall` are listed in [what is withdrawn](LMX_semantics.en.md#removed-builtins).

`dynamic:` is an ordinary P0 receiving declaration, not a special parser branch. `dynamic: int: x` composes the declaration with explicit int and receiving permission for dynamic binding. `dynamic: x` is a complete declaration whose type is computed from the admitted actual or selected source under the ordinary rules; the same form grants receiving dynamic permission. There is no separate non-dynamic form of that computed-type declaration. In the actual DATA/parent it contributes an ordinary formal position; in CODE it declares an own local. The caller needs no modifier for reading or own-place filling; a direct dynamic write to its selected place additionally requires source `dynamic` and the ordinary lexical write rules. These are consumer semantics; P0 retains the written graph, and signature/reflection/partial retain the declaration and its position rather than inventing `@` or deleting an input. Ordinary typed value initializers and general type expressions remain available. [Semantics](LMX_semantics.en.md#dynamic-binding).

**Source excerpt** — `Lingvamyxa_spec.txt`, 2606–2606.

````text
    head: tail
````

**Source excerpt** — `Lingvamyxa_spec.txt`, 2770–2770.

````text
    f: a b c
````

**Adapted example** — `Lingvamyxa_spec.txt`, 2901–2904 (terminology of 2026-12-03).

````text
    method:
    . arg0
    . arg1
    . arg2
````

<a id="separators"></a>

## 11. Comma, semicolon, and positional skips

Sources: §§4.1, 4.2.1–4.2.1.1, 15.

A comma separates fields within the current segment and keeps an open short tail. A semicolon ends the current segment at its scan depth. An open short form completes first under its existing rule, and its neighboring segment starts at the form’s level. An already open headless segment ends at its own level. A single trailing separator is allowed, including at file root.

Inside parentheses, in square-bracket regions read by the common parser, and in block bodies, `;` separates segments into anonymous child Structures. Both `f(1;2)` and `(1;2)` contain two Structures with one atom each. The head name has no effect on parsing the body. `(a b; c d)` contains two Structures of two fields each. Only an open short form uses `;` to close that form at its own depth: in `f(a: 1; b: 2)` the first short form ends before `b`. Ordinary actuals use whitespace or commas: `subtract(right left)` and `subtract(right + 1, left)`. The operator `:=` does not open a short form; `f(a := 1, b := 2)` supplies two named actuals. The file root and each local Mix root follow the same rule. A segment can span several nonblank lines at the same level. A blank line closes open forms back to the current document root. A rank initializer reads segment boundaries as row ends.

Repeated separators `a,,c`, `a;;c`, `a,;c`, `a;,c` denote a positional skip where the context admits empty positions; a leading separator may skip the first position. P0 preserves the skip without shifting the other arguments. A consumer admits it only for an argument with an allowed default, otherwise reporting an error. `()` is a present empty Structure, not a skip.

A comma ends an Expression ([grouping](EXPRESSION_GROUPING.md)), and an Expression is a Structure. So each expression that a comma separates, if it has several fields (it holds a sign at its own level), becomes an anonymous Structure of its fields: `f(a, -b)` holds `a` and a Structure with `-` and `b`, two actuals; `f(a + 1, b)` holds `(a + 1)` and `b`; `f(a b - c, d)` holds `a`, `(b - c)` and `d`. The parser finds where an expression begins by the signs and by adjacency: a value right after a value begins the next expression, so the comma never gathers earlier expressions or declarations into its Structure. A part of one field stays that field, and a list without commas stays as its fields: `f(a b, c)` holds `a`, `b` and `c`, and `f(a -b)` holds `a`, `-` and `b`, a subtraction. A Frame is one field whatever its head. The parser knows the signs; a word operator is found later by binding. A semicolon, unlike the comma, makes every segment an anonymous Structure. A line break adds no boundary: the lines of a vertical body are one sequence of fields, and an expression that must not continue onto the next line is ended by a comma.

**Source excerpt** — `Lingvamyxa_spec.txt`, 2950–2950.

````text
    head: arg0, arg1
````

**Source excerpt** — `Lingvamyxa_spec.txt`, 2958–2958.

````text
    head: arg0; arg1
````

<a id="anonymous"></a>

## 12. Anonymous Structures

An argument list is a Structure. An anonymous field keeps its boundary both among other fields and when it is the only one in the list: P0 does not unwrap a sole anonymous Structure ([empty bodies](#empty-colon)). Headless atoms, expressions, and empty Structures are also valid in a body. P0 preserves order and nesting but does not decide whether a field is executed, discarded, or accepted as a value. A semantic consumer cannot retroactively change tree boundaries.

**Source excerpt** — `Lingvamyxa_spec.txt`, 2709–2714.

````text
    f: a b c
    f: (a b c)
    f:
        a
        b
        c
````

**Source excerpt** — `Lingvamyxa_spec.txt`, 2729–2729.

````text
    f: a (1 2 3) b
````

<a id="no-inference"></a>

## 13. No hidden signature-based grouping

Sources: §§4.2.2–4.2.3, 4.4, 6.1–6.3.

Whitespace separates fields. `print: getTypedValue values[i]` does not turn into `getTypedValue(values[i])`. Nesting requires parentheses, a compact Frame, or a vertical Structure. `args: int(v, j)`, `args: (int: v j)`, and the vertical nested form express nesting explicitly.

Passing the named Structures `A` and `C` whole to a method requires a Frame of its own: short `merge: @A @C`, compact `merge(@A @C)`, or an equivalent vertical form. This rule applies to all heads without name-based exceptions. In `b: merge A C`, the body of Frame `b` contains neighboring atoms `merge`, `A`, `C`, not a nested `merge` Frame. P0 forms the complete written structural model without knowing the head's role or consulting its availability, signature, or category. A bare identifier remains an atom and captures no neighboring fields. Subsequent common resolution and consumption belong to [semantics](LMX_semantics.en.md#resolved-head-consumption), not additional P0 grouping rules.

Expression sequences consist of atoms, groups and operators. `print: a+b c` and `print: a + b c` preserve the same source fields. The following rules concern Expression evaluation semantics. The grouper binds a binary operation to one left and one right side: `a + b c` contains separate expressions `a + b` and `c`. A data link S retains its own group; its contents are not inserted into the surrounding sequence. When evaluating an Expression, the runtime removes nested single-element wrappers: `(((1)))` reduces to `1`, while `(((1 2 3)))` reduces to `(1 2 3)`. The second case retains one group containing three elements. The source graph stores everything as written. LMX precedence is a superset of C precedence: every corresponding C operation has identical relative precedence and associativity; additional operations extend the scale. LMX `:=` corresponds to C assignment `=`, and LMX `=` to C equality `==`; `==` itself is not an LMX operation, and the translator refuses it. Values are demanded according to the selected operation contract. See [common grouping](LMX_semantics.en.md#expression-structural-grouping).

**Source excerpt** — `Lingvamyxa_spec.txt`, 3105–3105.

````text
    print: 1 + 2
````

**Source excerpt** — `Lingvamyxa_spec.txt`, 3140–3140.

````text
    print: (a + b)
````

<a id="bounded"></a>

## 14. Bounded forms: brackets

Sources: §§4.4, 4.5.2.1, 15.

`(...)` bounds a Structure; empty `()` is allowed. `f()` is an empty compact Frame. `(): value` has the distinct head `()`, like `[]:`, rather than an empty Structure with an added value. The same P0, short forms, separators, level transitions, and closers apply inside round, square, and Mix contexts. A decrease to an established level completes the intervening vertical forms in DATA and CODE; no additional closing form is required. A matching `)` or `]` completes its bounded form and its open short forms. Completion words do not supply missing delimiters. In particular, a blank physical line closes to the current document root and reports an error if an internal paired form is still unmatched ([§15](#levels)); it cannot be ignored so that the form continues below the boundary. The outer `{...}` shell of the current Mix document is not such an internal unmatched form.

After a physical newline, a bounded continuation must remain deeper than the opening line: at the corresponding dotted level or a deeper indentation column. A line whose next token is the matching closer may return to the opener level. A written `end:` does not replace a missing `)` or `]`.

Deeper lines and dots inside brackets read as outside brackets. A deeper line opens a nested anonymous Structure instead of continuing a flat field list. A dot after indentation spaces/tabs is an ordinary atom `.`, while dots in the canonical leading zone provide levels ([§15](#levels)); an immediate `.(` is recognized first as an operator/function modifier. A dot directly before a digit starts a number (`.5` is 0.5), wherever it stands. The content is parsed like the same lines outside brackets. In form A below, `y` has atom `a` and an anonymous Structure containing `b`; `z` is a sibling.

```text
D: (
    y: a
        b
    z
)
```

Form B: the fields of the content are the atoms `a` and `b`, an anonymous Structure with the atom `c`, and the atom `d`.

```text
D: (
    a
    b
        c
    d
)
```

Form C: a dot after the indentation spaces is the atom `.`, so `call` has four fields: the atom `.`; the Frame `int` with the fields `a` and `b`; the atom `.`; and the Frame `ret` with the field `int` — as for `call:` with the same lines.

```text
call(
    . int: a b
    . ret: int)
```

A closing bracket without an opener is a parse error in the main document and in a Mix document. `x: a ) b` and `x: a {)} b` are errors; the Mix's unmatched `)` cannot close an outer pair. Marks embedded in strings have their separate non-fatal error contract ([§19](#mix)). Brackets inside shielded literal/comment content are not structural delimiters.

Implementation status is separate from this normative grammar; consult the [implementation notes](implementation-notes.en.md) without treating earlier build records as acceptance of these requirements.

`target[index]` in VALUE/PLACE role is a written nonempty square after its target; semantic analysis at compilation or interpretation reads it as an index ([§28](#conditional-slice-grammar)). In a complete TYPE requirement, `[]T` adds an axis with an unspecified extent and `[extent]T` adds an axis with an explicit extent ([§31](#sized-array-postfix)). Both use the same P0 delimiter machinery. In an index role `a[()]` remains an index occurrence; an empty result does not turn it into a TYPE prefix. The role is not inferred from whether evaluation succeeds. Square `[data]` retains its existing initializer role in `[]: [data]`, `[]T: [data]`, and named counterparts. Standalone `[data]` in VALUE position also constructs one anonymous Array of unrestricted element types, as `[]@: [data]` does; it is not a round group. `[]` gives a present empty Array; `[arr2]` gives one whole arr2 element, without flattening or implicit broadcasting. `[]:` remains a symbolic declaration head. In DATA, ordinary anonymous fields accept square and round bounded forms with the same structural meaning; typed rank-initializer rows may be separated by `;`. Their receiving contracts determine this use ([§29](#array-rank-and-values)). All square content uses the same P0 and can contain nested source forms. NAME/TYPE/VALUE roles are established by the ordinary consuming contract before name lookup, initializer evaluation, or attachment in that role.

A nonempty group followed by `:=` supplies the left side of an elementwise write ([§2](#structure)); P0 retains that group and the common Expression mechanism prepares it. `(): value` retains the separate empty-head form `()`.

Every structural `[`, including TYPE axes, symbolic heads, VALUE, DATA and field occurrences, is read by the general parser as an ordinary square structure. Semantic analysis at compilation or interpretation resolves it from the graph, by its position and content; a TYPE prefix is analysed by the builder pass `sys\fromLmx` (primitive-type analysis) ([bracket contract](BRACKET_SUBPARSER.en.md)). In `s\[myIndex()]field` the occurrence number is a full expression; the common P0 attaches the written NAME at the position returned after `]`.

**Source excerpt** — `Lingvamyxa_spec.txt`, 3227–3228.

````text
    (a b c)
    ()
````

**Source excerpt** — `Lingvamyxa_spec.txt`, 3257–3260.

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

The canonical leading zone contains dots, spaces, and tabs; the dot count gives the absolute level, while spaces and tabs do not affect depth. The zone stops before `.(` and before a dot followed by a digit, which starts a number: `..5` is the number `.5` at level 1. In relaxed notation, an indentation-column stack maps to the same integer levels. The first deeper column creates one next level regardless of the number of added spaces. Dotted delimiters remain valid in relaxed notation. Both spellings describe one tree, not two ways of deciding body ownership. In the ordinary lexical mode, the leading zone stops before an immediate `.(`: it starts an operator/function modifier and does not increase the level counter ([§28](#conditional-slice-grammar)).

### An increase opens; a cut completes

| Level event | Structural action |
| --- | --- |
| K → K + 1 | Open a Structure field under the current parent. |
| K → K | The next sibling, subject to the open short or bounded context. |
| K → K − 1 | Complete the current vertical Structure before reading the next item at its own level. |
| Increase exceeding one level | Invalid jump; inline nesting cannot replace a missing visible level on the next line. |
| Decrease through several levels | Complete the intervening blocks and return to the indicated established level; no explicit closing form is required in DATA or CODE. |
| Blank physical line outside shielded payload | Complete all open short/vertical forms to the current document root at virtual level −1; retain that root and create no field. |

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
    int: x 4
int: after 1
```

Several levels can be left without a closing word in either DATA or CODE. The following example includes an optional `end: Point` as an ordinary sibling Frame; its closing-head meaning is handled semantically. Omitting that end field preserves the nesting of Point and y:

```text
D:
    Point:
        Inner:
            int: x 4
    end: Point
    int: y 2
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

A blank physical line outside shielded payload contains zero characters or only spaces/tabs. It is equivalent to a closing `---` at virtual level −1, above the current document's level-0 root. It immediately completes every open short and vertical form of that block, independently of its indentation; the root itself remains and subsequent items join it normally. The virtual level is an internal parser event, not a writable source level, graph node, method or level of L1/L2/L3. Structures already built are neither deleted nor merged with one another. Consecutive, leading, and already-root blank lines are idempotent. The event creates no field, anonymous Structure, call, executable instruction, return, or value. The next line is checked from the reset root context; its indentation is not discarded and cannot reopen the closed form.

Blankness is determined from the original physical line and lexical mode, before whitespace or comment removal. A line containing `#`, level dots, or other source text is not blank. Blank lines inside allowed string/exact-identifier payloads, block text, or raw comments remain content; ordinary unterminated-literal errors still apply. Syntax validation of a `%`-disabled body uses this same blank-line rule. CRLF, LF, and lone CR all produce the same structural event while retaining their original byte spans ([§3](#positions)). A single newline between nonempty lines, or one final LF after the last item, does not itself create a blank line.

For example, the blank line below closes all three nested bodies before `Next`:

```lmx
Root:
    Child:
        Leaf:
            int: value 1

Next:
    int: value 2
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
| 12 | LF, CRLF and lone CR; different portions of the input in streaming reading | The tree is the same; the coordinates take into account the source width of the line break; the event does not depend on the buffer boundaries. |
| 13 | Parse → output of the source → reparse | The structure of the tree is kept; formatting inserts no blank lines that break a block. |
| 14 | A deferred line with only Mix, then a blank line and a new declaration | The binding is completed before the full boundary and does not pass to the next declaration. |
| 15 | An empty `f:`, then a blank line and a new root declaration | `f` has an empty body equivalent to `f()`; the new declaration does not get into it. |
| 16 | A deep block, then a decrease through several established levels without a blank line or completion word | The dedent completes the intervening blocks and P0 builds the indicated tree. This is valid in DATA and CODE without a closing word or fence. |

Compare the Factory of the guide with the equivalent variant with `---` in which the two returns keep `merge(@Product (int: payload 10))` and `merge(@Product (int: payload 20))` from the guide: when only the ways of completion differ, the structure of the graph and the behavior must be kept. If the kernel is available, `Demo\run()` must return `32`; the products kept after `small` and `large` must read `10` and `20`. Behavioral tests complement the check of the tree and do not replace it.

**Current-syntax adaptation** of the level example from `Lingvamyxa_spec.txt`, 3428–3432.

````text
OuterData:
    int: a 1
    return: int
    inner:
        return: a + 1
    outer:
        return: inner(a)
````

**Correct consecutive transitions** — `Lingvamyxa_spec.txt`, 3085–3088.

````text
ShortForm1: 1
. ShortForm2: 2
. . ShortForm2_arg2
. ShortForm1_arg3
````

**Source excerpt** — `Lingvamyxa_spec.txt`, 3417–3421.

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

A fence of 3–80 dashes after the leading zone has the same role. Only horizontal whitespace and a `#` comment may follow it. It calls no method, has no argument, and cannot prefix `else:`, `return:`, or another item. On a decrease, it admits closing several open levels down to its own level K; a following K + 1 item may open a new anonymous Structure.

An anonymous Structure is delimited by the common source levels, markers, paired delimiters, blank-line full boundary and EOF. Written end and return forms keep their ordinary positions and acquire their roles from the consuming context. A blank line closes the entire current block to its document root without opening a following anonymous sibling. Matrix rows and nested arrays use these same structural rules.

An explicitly formed empty vertical body preserves a Frame with an empty Structure-body. P0 normalizes it exactly like `f()` and `f:`: there is no extra anonymous empty field; `f: ()`, by contrast, is `f(())`. See [empty bodies](#empty-colon).

**Source excerpt** — `Lingvamyxa_spec.txt`, 3496–3504.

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

**Source excerpt** — `Lingvamyxa_spec.txt`, 3623–3630.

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

A written `end: head` is an ordinary Frame at its source level. Its optional completion role belongs to the semantic handler of the consuming context. That handler matches the complete written head and source position of the corresponding Structure. For `dataset: harvest`, the head is dataset; for `[]: matrix`, it is []. Exact-identifier spelling is retained.

```lmx
D:
    Point:
        Inner:
            int: x 4
    end: Point
    int: y 2
```

P0 gives D the sibling fields Point, end and int. The semantic handler refers to the existing Point while every source parent stays unchanged. The same nesting is valid with the end field omitted: the dedent itself completes the intervening blocks, in DATA and in CODE. If end is written with a completion meaning, the handler checks its target and applicable context. In ordinary stored data, end may be an ordinary field.

A `Name :: description` form has the head and operands of its ordinary expression. An optional completion by head addresses an actual written Frame. Paired `)` and `]` retain their own required parser boundaries. Mix gives its end occurrences the completion meaning of the mark profile.

### Return in its written context

The role of return follows its written DATA or CODE context:

```lmx
SquareData:
    int: x
    return: int
    square:
        return: x * x
```

`return: int` belongs to SquareData and describes the result of methods using that DATA. `return: x * x` is inside square's CODE and performs square's return. The two occurrences have separate source positions and roles. A return written alongside square instead remains in SquareData; it does not supply square's final action. A return after a call, if or else at the same body level acts in the enclosing callable, as in the [indentation example](#parser-semantic-boundary).

`until: condition` is an ordinary form whose postcondition-loop meaning is supplied by its consuming semantic contract. Its written occurrence remains at its source level. Completion by indentation, a fence, a blank line or EOF creates no return value. [Return](LMX_semantics.en.md#return-in-data) · [control flow](LMX_semantics.en.md#branches).

<a id="empty-colon"></a>

## 18. Missing arguments and an empty vertical body

Source: §§4.0.1, 4.1 and 15 of the previous specification; the author's direct correction of 2026-09-23; the author's decision of 2026-11-10.

P0 preserves every written argument boundary: `f()` has no actuals, `f(())` one empty group, `f(a b)` two occurrences and `f((a b))` one group. The consumer processes one ordered actual sequence. The grouper preserves separate Expressions and processes a data link within its own group, including a computed result. When evaluating an Expression, the runtime removes nested single-element wrappers: `(((1)))` reduces to `1`, while `(((1 2 3)))` reduces to `(1 2 3)`. The second case retains one group containing three elements. An empty group is retained; the source graph remains as written. Whole named structural sources use `@S`; copy/merge/import check their source counts on the resulting sequence under their own contracts. The target is resolved explicitly and no alternative actual reading chooses it. [Current actual contract](LMX_semantics.en.md#whole-arguments).

Parentheses are not a call marker. P0 gives `f()` and an empty `f:` the same Frame without checking whether `f` exists. Only an ordinary user structural form outside Expression takes the DATA declaration role. Expression is CODE; resolved system or special methods retain their own contracts, including declaration actions ([context invariance](LMX_semantics.en.md#receiver-context-invariance)). The callable `C` itself executes over its actual `parent(C)`; the path used to obtain it does not substitute another parent. A head with its own method contract follows that contract. These forms perform no assignment merely because a colon is present. See [construction](LMX_semantics.en.md#construction) and [structural calls](LMX_semantics.en.md#call-receivers).

The graph retains the full nesting of each written form:

```lmx
f(copy(@A))
f((copy(@A)))
f(arg0 := (copy(@A)))
```

In the first example, the body of `f` directly contains the `copy` Frame; the second records an anonymous group between them. The graph retains these Structures as written. **When evaluating an Expression**, the runtime removes single-element wrappers under the common rule: `(((1)))` → `1`, `(((1 2 3)))` → `(1 2 3)`. This is execution semantics, not a graph transformation. When the argument is demanded for evaluation, both of the first two forms call `copy(@A)` once; the call itself is not a removable wrapper. Values and group fields are consumed under the [argument contract](LMX_semantics.en.md#whole-arguments).

Bare `f:` without arguments and without a vertical body is the short form without arguments: a Frame with an empty body, like `f()`. Bare `f` is an ordinary admitted atomic expression; P0 retains it as an atom and does not create a call Frame. A whole-value consumer reads a reference under its own contract. In CODE/Expression, the [name/actual-parent guard](LMX_semantics.en.md#expression-structure-parent-guard) distinguishes a group from ordinary method/call handling; P0 itself makes neither decision. Explicit `call: f` and `f()` remain ordinary launch forms. The translator does not distinguish Frame forms by COLON/COMPACT or source spelling. An empty inline tail followed by a nonempty vertical body is valid. Bare `end` remains an ordinary atom; it is not the `end: head` semantic completion form.

**Valid: the same empty P0 Frame; parentheses do not select a call** — author, 2026-09-23.

````text
f()
````

**Valid: an empty container, zero arguments** — author, 2026-09-19 (example name updated 2026-12-03).

````text
method:
---
````

**Valid: the same as `method(())` (author's decision of 2026-11-10)** — author, 2026-09-19 (example name updated 2026-12-03).

````text
method: ()
````

<a id="mix"></a>

## 19. Braces and Mix anchoring

Sources: §§0.0.2, 3.4.4.4, 15.0.

`{...}` is a bounded Mix form. Outside shielded content, `{` enters the same P0 with its own local level-0 root; the opener's column does not become the indentation base. Quotes, comments, levels, and nested forms use the common rules. A `}` within a shielded literal does not close the mark. A `#` comment in the mark ends at newline or the document's closing `}`, so `{# )}` is valid. The parsed result is retained as a Mix-flagged Structure with its source span. Internal newlines do not produce outer level events. A blank line completes the current local block only; it neither closes the outer document nor replaces the Mix wrapper's required `}`.

A mark whose `{` directly follows a byte of a word, and whose closing `}` is directly followed by another byte of a word, is cut out of the word: `fo{# c}r` is the one word `for`, and the mark is in no field of the graph (the author, 10 Dec). Marks written one after another with no space between them count as one mark. A mark anywhere else stands among the fields as before: after a space, at the start or the end of a word, before `(`, `[` or `:`, after `.`, `\` or `@`.

Each `{...}` form is parsed as a separate document. In `{end: blue}`, the parser retains a separate Structure headed by `end` with the field `blue`. Mix semantics then connects such documents into markup and uses `blue` as the range's closing value.

Braces are not comments. Their content is parsed by the same automaton, so a malformed mark is an error and its internal delimiter cannot pair with an outer one. `x: a {)} b`, `x: a {(} b`, and `f(a {)} b)` are errors. The separately described string-mark exception below does not change ordinary Mix parsing.

Inline or tail Mix belongs to the current field sequence. Leading Mix before an ordinary item is placed before it at that item's level. In relaxed notation, prefix width may occupy part of indentation; in dotted notation, dots still determine the level. Column-0 lines containing only Mix forms are queued in order and anchored to the next ordinary item, or to the current/document-end context at a blank-line full boundary or EOF. A pending queue is resolved before a blank-line boundary and is never carried into the following block. Other standalone Mix lines use ordinary levels.

An ordinary consumer may skip Mix nodes; a document consumer may build intervals. This is not automatic execution or substitution.

Marks inside a string use the same Mix scanner after the outer string payload has been delimited. They do not change the string's bounds, remove text from its value, or join the outer active-mark context. A valid mark gives a separate mix-tree associated with its string atom and displayed-character position. Positions count a non-BMP character such as 🙂 as one character, not two UTF-16 code units. An invalid string mark gives no tree and does not fail the string: `x: "text{)}text{mix}"` remains one whole string with one mix-tree, for `{mix}`. These contracts retain the author's 2026-11-11, 2026-11-13, and 2026-11-15 clarifications as stated here without requiring external journal files.

Implementation status is separate from this normative grammar; consult the [implementation notes](implementation-notes.en.md) without treating earlier build records as acceptance of these requirements.

**Source excerpt** — `Lingvamyxa_spec.txt`, 212–213.

````text
    item: {color: red} value
    item: value {color: red}
````

**Source excerpt** — `Lingvamyxa_spec.txt`, 218–218.

````text
    {color: red}    item: value
````

<a id="mix-overlay"></a>

## 20. Spelling intersecting marks

Source: §0.0.2. This section retains the Mix document-profile rules needed to read the examples; it does not define the new executable kernel's semantics.

`{color: red}` opens an entry with head `color` and close value `red`. `{end}` closes the latest active explicit mark; `{end: name}` closes the latest active mark with that close value regardless of head. Closing one mark does not close later marks with other values, so intervals can intersect. Duplicate values are selected latest-first. Unclosed entries remain tracked until the document/profile boundary; diagnostics or an interval extending to the end are profile choices.

P0 does not reduce active entries to one flat table of winning values. A renderer may choose the latest value, but the full chain/set retains the others. Internal string marks have their own isolated context. `{end}` belongs to this Mix profile; the ban on bare `end` in ordinary LMX source must not be mechanically applied to it.

**Source excerpt** — `Lingvamyxa_spec.txt`, 253–257.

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

An **Expression** is an ordinary LMX Structure: ordered fields containing names, literals, operator symbols and nested Structures. This grammatical notation introduces the semantic section [“Expressions, assignment and demand”](LMX_semantics.en.md#assignment-inside-expression).

Within an expression, parenthesized, short and block forms are fully equivalent and establish grouping. Square brackets retain array operations in the same structural LMX form; the other forms are recursively allowed inside them. All four forms retain the common properties of a Structure, its nesting and its boundaries.

P0 preserves the written expression graph, groups and token boundaries. The semantic grouper selects occurrences without executing them. Binary infix applications have `left, depth, right`; prefix applications have `depth, right`; suffix applications have `left, depth`. The bilateral template is checked before unilateral templates. `right` is one occurrence, possibly a whole group or Array. `(a b c) op (d e f)` therefore supplies one group on each side after inner operations are resolved. When evaluating an Expression, the runtime removes nested single-element wrappers: `(((1)))` reduces to `1`, while `(((1 2 3)))` reduces to `(1 2 3)`. The second case retains one group containing three elements. An empty group is retained as well. This is evaluation semantics; the source graph retains every wrapper as written.

An operator symbol is not an ordinary bare identifier. Compact unquoted `a+b*c` is split into its ordinary fields and tokens; exact identifiers preserve their token. The method call uses its published exact key, for example `` `+`(a, b) ``. Colon stays a structural delimiter. Attached updates use the complete variants `++var`, `var++`, `--var`, `var--`; `var` denotes the one argument position. Prefix/suffix role is semantic information, not a second parser.

`::` is one token, recognized before `:`. It declares its left name and consumes one right DATA description. Names and initializers are ignored for signature identity, while every frame-variable requirement is retained, including a computed declaration written as a Structure. Ordinary nested Structure definitions add no input. No initializers execute during extraction.

`->` is one token, not `-` followed by `>`. It preserves the order **inputs first, final TYPE as result**. Multiple TYPE items on its right are one group: `int -> (int int)`. The explicitly named method receives its one tokens input: `` `->`(tokens := (int int int)) ``. The ordinary priority of `->` is that of `+`; `::` has that of `:=`, so `f :: int -> (int int)` and `f :: (int -> (int int))` describe the same signature. A nested `int -> (int -> int)` keeps one callable result TYPE; the constructor does not flatten the internals of that TYPE.

`:=`, `.:`, `**`, and compound assignments are single tokens. `=` remains comparison. Structural `i: 5` is not assignment; use `i := 5`. When CODE executes a second distinct variable declaration of the same name at the same level, it raises an error. Repeated execution of one original declaration remains valid.

The table shows the relative order of C counterparts. The additional power operation `**` is described separately because its relation to unary forms is directed.

| Level | Operations | Associativity |
| --- | --- | --- |
| Access | call, index, field access, suffix updates | left to right |
| Unary | prefix operations and addresses | right to left |
| Multiplication | `*`, `/`, `%` | left to right |
| Addition | `+`, `-` | left to right |
| Shifts | `<<`, `>>` | left to right |
| Relations | `<`, `<=`, `>`, `>=` | left to right |
| Equality | `=`, `!=` | left to right |
| Bitwise | `&`, then `^`, then `\|` | left to right |
| Logical | `&&`, then `\|\|` | left to right |
| Conditional | `?:` | right to left |
| Assignment | `:=`, `.:` and compound assignments | right to left |

Power `**` has priority 131: above multiplication 110 and the unary `+`/`-` argument threshold 130, but below the `!` argument threshold 140. Its directed unary boundary is retained: `-2 ** 2` is `-(2 ** 2)`, `2 ** -2` is `2 ** (-2)`, and `a ** b ** c` is `a ** (b ** c)`. Its RHS minimum is 131, not 132. Calls/index/field access bind first. Assignment still resolves its written PLACE once and obtains dependencies on demand. Grouping does not force eager execution: `0 && touch()` never calls touch.

`lmx` is a distinct link type referring to the Array representing an LMX Structure. A data link retains its own group: with `S: 2 + 3`, `10 * S` groups as `10 * (2 + 3)`. In `1 + 2 + S1 S2 + 4`, the space between S1 and S2 separates two Expressions: `1 + 2 + S1` and `S2 + 4`. Here S1 and S2 are data, not operators. Their evaluated results form an LMX group with two elements: with `S1: 3` and `S2: 5`, the result is `(6 9)`. Each result occupies one position, including a result that is itself an Array. A computed result retains the same boundary. Bare `link` and `@link` are different written forms: `@link` yields an ordinary pointer to the target Structure with the same address value, not to the link cell or a double pointer. Pointer assignment uses `p := @link` under its typed RHS contract. P0 retains the graph; later grouping does not rewrite source nodes. TYPE, DATA, WHOLE and explicit source contracts preserve the whole value. [Link lowering](LMX_semantics.en.md#lmx-link) and [pointer assignment](LMX_semantics.en.md#pointer-assignment).

`sys\name` consumes the written identifier under its NAME contract; `sys\priority` obtains an available operator's ready priority. Neither query supplies missing operator fields or executes an implementation. See [operator contracts](LMX_semantics.en.md#operand-receiver) and [the shared grouping algorithm](EXPRESSION_ALGORITHM.md).

<a id="expression-notation"></a>
### Ordinary expressions and `linear`

`linear` is an ordinary method using the common written expression graph. It evaluates its region from left to right without priority comparisons at that level; operations inside each group are processed within that region, and single-element wrappers are removed under the common Expression rule. `linear(2 + 3 * 4)` gives 20, while the ordinary expression gives 14. It changes neither argument roles nor short-circuit behavior. The `prefix` and `infix` notation switches have been removed; no special `linear` production, alternative parser or global mode is needed. Prefix/infix/suffix remain names of operator shapes.

<a id="paths"></a>

## 22. Address, index, and path forms

Heads `@:`, `@@:`, `@@@:` and further depths use one parameterized ordinary method mechanism. Prefix type heads include `[]Model:`, `@Model:`, `[](R)Model:`, and `@(P)Model:`; in TYPE the builder pass `sys\fromLmx` (primitive-type analysis) reads the group after `[]` as the rank or the array of axis sizes and after `@` as the depth; the parser keeps only the brackets, and the group never describes the base. A following base is optional and does not determine this reading: `[](3)` is a complete void-array TYPE with three unspecified axes, whereas `[](3)int` also requires int elements ([§30](#dynamic-type-postfix)). Their complete written type descriptions are preserved. A type constructor returns a canonical TypeRef even without a following colon; the colon begins an ordinary declaration Frame with that resolved head.

In `@: ptr @myModel`, the `@` head declares a void pointer. In `@Model: ptr @myModel`, the `@Model` head requires the target to satisfy `Model`. In both declarations `ptr` names the place and `@myModel` in VALUE position supplies the target pointer. Bare myModel is an lmx-link and is not implicitly the ordinary pointer. The old three-argument requirement/candidate shorthand is withdrawn. `@int: p @value` has a TYPE head, a raw declaration NAME, and an address VALUE initializer. `F(@T, @x)` has two actuals separated by ordinary syntax. Neither future signatures nor trial execution determine those boundaries. In a completed declaration Frame, `@(name)` and `[](name)` have the NAME contracts of `@: name` and `[]: name`; the TYPE reading does not replace this compact declaration contract. In `@(N)Lib\T`, N supplies the depth and the following qualified name supplies the base.

A bounded group used as a head may occupy several physical lines; P0 retains the complete group, its source positions and internal boundaries. A group before `:` with no prefix, as in `(Model): p`, is structurally a Frame with a group head; a group after a type prefix is the count of the prefix, not the base of a head. This is a parsing statement, not a promise that every arbitrary group normalizes to an admissible method or type. Parentheses are not silently discarded.

The same spelling `@type` has two roles. In TYPE, including a declaration head, it denotes the address type for `type`. In VALUE it takes the address of the existing `type`. A TYPE expression such as `[5]type` describes an Array of extent 5 without a declared name or a colon. `type[5]` selects a physical index, and `struct\[5]type` selects occurrence 5 of the field named `type`. The path component consumes the occurrence index and field name together. `type[5]: args` calls the indexed target under its ordinary contract. `[5]type: args` starts a typed declaration, and `type[5] := value` writes the selected place. The consuming role and written boundaries determine these readings before execution.

The full declaration head and constructor order are retained for `[]@int: pointers`, `@[]int: arrayPtr`, `[][]int: plane`, `[][][]int: arr`, `[][3]int: matrix`, `[2][5]int: fixed`, and arbitrary supported finite pointer depth. A square declaration initializer is an admitted array-construction form in addition to type prefixes and index suffixes; the name is optional only where that method contract explicitly permits the anonymous form. See the [positive forms and composition matrix](TYPE_DECLARATION_FORMS.md).

Prefix `@x` (a VALUE address), prefix `@T` (a TYPE constructor), and `\x` differ from declaration heads `@:` and paths `x\field`. `@x` explicitly obtains a numeric address; whole structural references in actuals use explicit `@Struct`. `\x` dereferences and does not execute code. Reserved `node` is lexical and stays fixed across nested bodies; it is not a synonym for the current DATA/stream recipient or a dynamically selected namespace. Field and index chains bind tighter than prefix operators. A scalar Array index must be nonnegative and within its allowed bounds. Diagnose a known negative index during preparation; L3 and interpreted L2 check reached computed indexes. Native L2 adds no automatic check, which does not make an invalid Array access valid. Express backward offsets from an existing address through a pointer, for example `@int: p @values[1]` and `\(p - 1)` within valid backing. Negative from-end slice bounds have their separate contract in [§28](#conditional-slice-grammar). L3 reduces adjacent indexes to one linear index with one length check; this is common index-path semantics, not a separate P0 parse. `arr[k]` is flat element access at any rank; the complete adjacent chain `arr[i][j][k]` uses coordinates of one flat Array. `struct[i]\[j]\[k]` is an ordinary indexed Structure path. When i selects struct2 and j selects field, `struct\struct2\field` corresponds to `struct[i]\[j]`, while `struct\struct2\field[k]` corresponds to `struct[i]\[j]\[k]`. No separate nested-container kind is introduced. P0 preserves every written Structure and literal, including repetitions. In `struct\[index]field`, the `size_t` result of the index expression selects the zero-based occurrence among fields named `field`. With multiple occurrences the name requires an index. `struct[i]` selects a physical slot by position. The restriction on declaring the same variable twice at one level applies when [compiling or executing a call](LMX_semantics.en.md#shadowing-levels). Fields do not use C `.` or `->`. Address and type semantics are in [L3](LMX_semantics.en.md) and [L2](L2_spec_en.md). The index suffix on a Structure, `S[i]`, is the same attached form; it reads a Structure's slot as an `@` reference ([semantics](LMX_semantics.en.md#structure-index)).

**Source excerpt** — `Lingvamyxa_spec.txt`, 7458–7460.

````text
    @
    @@
    @@@
````

**Source excerpt** — `Lingvamyxa_spec.txt`, 8215–8215.

````text
    result\harvest
````

<a id="foreign"></a>

## 23. C and Python gateways and profile boundaries

Sources: §§6.6.6, 20.2.2–20.3.

**Direct access to Python.** In L3 and L2 the `py.` prefix addresses Python in the selected session. The common P0 reads the compact spelling up to the same boundaries as `c.*`. In `py.math.sqrt(9)` it retains the head `py.math.sqrt`, its source span and an ordinary LMX argument group. A dot within the target stays in the head. Whitespace ends the token. Backticks in `` `py.abs` `` form a literal LMX identifier under §5. The rule for an arbitrary head such as `a.b` still applies.

After parsing, Python name and attribute lookup determine the target in the selected session. Any available name can be used through `py.`, including names introduced after translation. Preparation preserves the arguments until execution. Name lookup, attribute access and invocation take place when the program reaches the Python operation. Installation and session creation use the ordinary LMX methods `installPython` and `openPython`. [Boundary contract](../../include_languages/python/API.md).

`c.name` is an explicit C-surface form, not an ordinary LMX field. A compact token beginning with `c.` continues to an LMX boundary: horizontal space, newline, `,`, `;`, `(`, `)`, `:`, comment start, or item end. Dotted continuations remain C surface; calls and indices use bounded forms in the common stream. Names following `c.` pass through the common raw C door; particular C names have no separate registration or special parsing ([L2](L2_spec_en.md#lowlevel-abi)).

In an evaluated call, C functions and macros receive already evaluated L2 values, not L2 expression text for substitution. `c.sizeof` is a C door like any `c.name`; in the kernel the `c.*` doors serve only as the cores of LMX wrappers, `sizeof` among them (the author, 9 Dec).

Type heads such as `int`, `char`, and `size_t` do not require `c.`. An unresolved ordinary name does not automatically become a C name. `c.` is not universal declarator, label, or C-tag syntax. `C:` separately accepts explicitly supplied string text; a string does not become code merely by appearing within `L1:`, `L2:`, or `L3:`.

The file extension selects the outer profile, and a file is itself a Structure ([semantics](LMX_semantics.en.md#scope)). `L2` is a method: `L2: (...)` remains written in the graph, and the consumer uses its contract to determine the code level. An `.lm2` file is treated as wrapped in that method. `L1` and `L3` do not themselves select profiles and resolve as ordinary names. The former direct L1 profile accepted wrapperless `.lm1` input; that historical profile is outside this archive. A method catalog does not add grammar.

**Source excerpt** — `Lingvamyxa_spec.txt`, 5150–5150.

````text
    c.name
````

**Source excerpt** — `Lingvamyxa_spec.txt`, 5196–5198.

````text
L2:
    c.boxes[1].value: 7
    return: c.boxes[1].value != 7
````

<a id="automaton"></a>

## 24. The single P0 automaton

**Shared implementation requirement, 2026-11-27.** The target has one main LMX parser, which reads the square brackets as ordinary structure together with every expression and `{...}` region. Semantic analysis at compilation or interpretation resolves each square Structure from the graph, by its position and content, operation first ([bracket contract](BRACKET_SUBPARSER.en.md)). After parsing, every Expression consumer calls one shared implementation of semantic grouping. Duplicate parsers, independent binding algorithms and their tables are removed; independent scale adapters do not satisfy this requirement. Backend emission and actual preparation consume the common grouping result. [Architecture contract](EXPRESSION_ALGORITHM.md#single-parser-and-grouper).

**P0 source and continuation.** A complete read and resumption from saved state use the same automaton. For MIX, the consumer receives spans, child-document boundaries, and token state before resumption while retaining the complete clean graph of the nested region. A source-byte offset, a Unicode scalar index in the written token, and a character coordinate in the displayed text are distinct observations. Live bindings belong to the document owner. [Cursor and MIX contract](../com.mtk.map/p0/README.md#p0-mix-parser-contract).

Source: §15.0; this is the normative recognition model, and the EBNF below is its projection.

`P0 = (S, E, delta, O)`. State S contains source position/span base, lexical mode, normalized level, form stack, and output insertion cursor. Modes are `SOURCE`, `C_STRING`, `EXACT_IDENTIFIER`, `PYTHON_RAW_QUOTE`, `BLOCK_STRING`, `RAW_COMMENT`, and `LINE_COMMENT`. Stack forms are the level-0 root, vertical form K, short head N with body N + 1, parenthesized/index forms with base B, and Mix with local base 0.

Events E are `LEVEL(K)`, `BLANK_LINE`, `ATOM(value)`, `HEAD(value)`, `COLON`, `CONDITIONAL_QUESTION`, `NEWLINE`, `COMMA_SEPARATOR`, `SEMICOLON_SEPARATOR`, opening/closing parenthesis, index, and Mix delimiters, and `EOF`. Transitions follow the preceding sections. All bounded forms use the contexts and lexical rules of this automaton. Every structural `[` is read by P0 as an ordinary square structure; P0 consumes its own `]` and returns the exact continuation position. Semantic analysis at compilation or interpretation resolves such a structure later, from the graph, by its position and content. No independent line, brace, or expression parser is introduced.

In a shielded lexical mode, brackets, separators, colons, dots, and closer words are content until the mode closes. The line-comment mode (`LINE_COMMENT`, `#`) ends at the end of the line or of the document, and for the document of a Mix mark that end is its closing `}` ([§9](#comments), [§19](#mix)). Delimiter recognition belongs to this same parser and uses those same modes. P0 never pre-scans an expression or Mix region inside square brackets for its end; it continues from the position it returns. Braces are neither a comment nor a lexical mode: a mark is a bounded form, its content is parsed by the same automaton, and a closing bracket inside a mark with an error does not become the pair of an outer opening bracket (`f(a {)} b)` is an error). The content of an already delimited string payload passes the Mix scanner as a separate bounded context: it does not remove this shielding, does not alter the string's bounds, and an error in a mark does not fail the string ([§19](#mix)).

`BLANK_LINE` is recognized from the original physical line and lexical mode before whitespace/comment removal. It enters the common completion mechanism at virtual level −1, completes the current block immediately, resolves pending Mix-only anchors, and resets continuation to the local document root. It adds no output field or instruction. If an internal paired form is unmatched, it reports an error at the boundary with the opener location; it does not synthesize a delimiter. The current Mix document's own wrapper is excluded from this internal-pair check. Source spans record the actual boundary rather than an inserted textual `---`. Repeated boundaries are idempotent. The same event is used in disabled-body syntax validation.

EOF completes the root after all forms admitting EOF closure. No final blank line or completion marker is required, and one final LF need not be treated as a blank line. Unclosed bounded forms or lexical modes remain errors, as does a closing bracket without an opening one ([§14](#bounded)). Output O retains Structures, Frames, atoms, Mix flags, and spans; P0 does not execute code, resolve functions, or assign types.

Square forms are not a separate component: the same automaton reads them, and semantic analysis at compilation or interpretation resolves them from the graph, by position and content ([bracket contract](BRACKET_SUBPARSER.en.md)). The common parser consumes nested `{...}` regions.

<a id="fixtures"></a>

## 25. Original literal-boundary examples

These preserved lexical examples illustrate literal boundaries. They do not override the current automaton or establish implementation test results; validation expectations are specified in this grammar, in particular in the [observations of blank-line closure](#levels).

**Source excerpt** — `Lingvamyxa_spec.txt`, 9297–9303.

````text
    f("""a
    ) # not syntax
    """" stays data
    b""", '''c
    ( # not syntax
    '''' stays data
    d''', tail)
````

**Source excerpt** — `Lingvamyxa_spec.txt`, 9315–9321.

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

## 26. Method library syntax, 22 November 2026

The general method library adds no new delimiters, node kind, argument
parser or P0 unwrapping. Its direct names resolve through the existing namespace
from the single current kernel. The current spelling of the admission method is
`satisfies`; it has the existing method argument structure.

Both signature-description forms describe the same signature kind. The type-token operand is
consumed through the standard `OPERANDS_TEMPLATE`; the named declaration
`Name :: DATA` retains its existing DATA contract and its current relationship
with `call`. All other uses accept both descriptions interchangeably. Parameter
labels do not alter positional type compatibility. Dispatch on the resolved
method's contract follows structural parsing and does not change written
boundaries. The named declaration uses the ordinary expression operand `::`; it does not add a special signature delimiter or argument parser. The old named method is removed. The core type-token constructor `->` is another entry to the same signature kind.

P0 preserves every written argument boundary: `f()` has no actuals, `f(())` one empty group, `f(a b)` two occurrences and `f((a b))` one group. The consumer processes one ordered actual sequence. The grouper preserves separate Expressions and processes a data link within its own group, including a computed result. Atomic Expression wrappers are simplified; empty and multi-field groups are retained. Whole named structural sources use `@S`; copy/merge/import check their source counts on the resulting sequence under their own contracts. The target is resolved explicitly and no alternative actual reading chooses it. [Current actual contract](LMX_semantics.en.md#whole-arguments).

Generated LMX must preserve written anonymous groups, the current operand rule,
blank-line root termination and explicit structural boundaries. A reference sequence is
already a Structure; it needs no additional grammar for a List container.
See the complete [method contract](LMX_semantics.en.md#functional-receivers)
and the [signature interchangeability rule](LMX_semantics.en.md#fn-forms-equivalent).

<a id="postfix-pattern-grammar"></a>

## 27. Prefix types and Pattern operands

The [unified contract](CORE_SEQUENCES_REGEX.en.md#types) supplies NAME/TYPE/VALUE roles after the common structural parse. Empty and nonempty square regions remain distinguishable in the graph, including spans and roundtrip. A leading square region in TYPE can give an extent; a square suffix on a VALUE is an index or slice. An occurrence step `\[N]name` consumes the written name with its occurrence number ([§31](#sized-array-postfix)). Prefix @ before an lmx-link yields the target Structure address as an ordinary pointer with the same value; for ordinary variables @ addresses their logical cells; prefix @ before a complete TYPE requirement constructs a reference type. The symbolic TYPE atom @ in []@ is accepted by the common normalizer. Type interning, array creation, and initializer execution do not occur in P0.

`then`, `times`, `atLeast`, `atMost`, and `optional` are ordinary discovered Expression operands. Repetition has multiplication priority; then has addition priority; the existing | retains its priority and gains a Pattern branch. Arity is checked after grouping. Neither these words nor ordinary sequence method names create a new grammar or change the common structural grouping or the application adapter. All exact contracts and examples are in [the Expression and Pattern sections](CORE_SEQUENCES_REGEX.en.md#patterns).

<a id="conditional-slice-grammar"></a>

## 28. Conditional expressions, slices, depth and square operations

These are source forms of the existing Expression/method mechanism. The [bracket contract](BRACKET_SUBPARSER.en.md) describes how the semantic analysis at compilation or interpretation resolves a square structure that the general parser has already read. The [tensor contracts](TENSOR_EXPRESSIONS.md) determine arithmetic, assignment, axis rules and execution after parsing. Production support remains **NOT_RUN**.

### Paired conditional and slice boundaries

`a ? b : c` is one operation named `?:`. The parser keeps `?` and `:` as written: a spaced colon is an atom, and a colon directly after a name makes a Frame head, as everywhere. The semantic analysis reads the conditional by the same principle as a slice: at each current structural level, a colon (the atom `:` or the colon of a Frame written after `?`) closes the nearest pending question before it is read as a slice delimiter. Nested groups, complete Frames, Mix regions, protected literals and exact identifiers keep their own contexts. P0 retains both RAW arms without evaluating either. Ordinary grouping provides one left condition and two right arm occurrences; no field is added to `left, depth, right` and ordinary conditional use leaves depth absent.

The conditional precedence is below `||` and above assignments, with right association. Each chosen region retains its live context and ordinary demand rules. `` `?:`(a b c) `` uses the same lazy body, not eager argument evaluation. Examples and complete contracts: [conditional](TERNARY_AND_SLICES.en.md#conditional).

The general parser reads a suffix like any region: a colon with no head on its left is an atom, and a number is never a head. The semantic analysis at compilation or interpretation reads a square region that names no matrix operation as an index or a slice of the item before it, with or without a space between them; as a slice: one or two current-level colons not owned by a conditional divide start/stop/step, and `::` counts as two separators, so `a[::2]` has two slice separators. `:=` and `.:` remain complete tokens and never become slice separators.

```lmx
values[lo():hi():step()]
values[::2]
values[::-1]
values[flag ? 1 : 2:6]
values[(flag ? 1 : 2):6]
```

Every present field is a full ordinary expression. A missing field is absent, not zero, an empty group or a dynamic fallback request. Negative scalar indexes remain invalid; negative slice bounds have the explicit from-end contract. Interpreted L2 checks Array bounds; native L2's omitted check does not authorize invalid indexes. Backward address movement is expressed through a pointer. [Slice contract](TERNARY_AND_SLICES.en.md#slice-contract).

### Traversal depth modifier

The only depth modifier is `.(expression)`, written immediately before the operation or call it modifies, including a compact square operation `[op …]`. The parser stores it as a field of its own, a Frame headed by `.` whose body is the expression; the grouper gives the item immediately after it the named argument `depth`. Generic `.op`, `..op`, `...op`, and the old square modifier are not forms of this mechanism.

| Source | Base operation | Actual depth |
| --- | --- | --- |
| `a + b` | `+` | Absent; ordinary arithmetic uses scalar cells by its own default |
| `a .(0)+ b` | `+` | Present integer 0 |
| `a .(d + 1)+ b` | `+` | Value of the complete expression `d + 1` |
| `a .(2)[*] b` | `[*]` | Present 2, applied to this whole/default method |
| `1 + .(2) myFunc(a b)` | `myFunc` | Named argument of the call: `myFunc(a b, depth := 2)` |

The common parser consumes the complete `(...)` modifier region, including nested source, and returns its next position. The grouper sees its graph occurrence and ready base-operation priority, not source brackets. The normal executor obtains a present depth exactly once when the application is demanded. An unselected branch causes no depth-expression effects. The common transport admits the declared integer type, including negative integers. Its meaning is chosen by the resolved method/profile; the standard Array traversal separately rejects negative depth and unsupported cell/frame contracts as translator/interpreter diagnostics.

**In the standard Array traversal, depth 0 means maximum traversal.** For an iterated Array of rank K, explicit depth=0 visits all K logical axes. Positive depth=d visits exactly the first d axes and supplies a cell of rank K−d; d>K is a diagnostic, not clipping. Rank remains the number of Array axes. Depth does not count pointer indirections, parent edges or separately allocated row objects.

The base body receives each selected cell **without a second automatic Map**. Thus a scalar base + on a matrix receives row Arrays at depth=1 and rejects them unless an appropriate whole-cell body is declared; depth=2 or 0 supplies scalar elements. A custom method can accept an entire row and can explicitly call another Array operation in its body.

Absence retains the selected method's default. Ordinary elementwise arithmetic uses maximum traversal, so its default and explicit 0 agree. Whole `[op]`, DATA/TYPE/RAW consumers and reductions retain their own defaults: `A [*] B` can receive whole Arrays, whereas explicit `A .(0)[*] B` first selects their elements and must pass the base method's admission. Frame matching, scalar actuals and held `$x` actuals follow [OPERATOR_DEPTH](OPERATOR_DEPTH.en.md). The modifier changes no source grouping or left-argument count.

The public actual order is **left, depth, right**. There is at most one left actual or none. Depth is never taken from right, and right[0] is never promoted into missing left. A method uses its canonical name with an ordinary named depth argument, for example `` `+`(a, b, depth := 1) `` where the method admits it. A direct custom-operand call preserves its declared named actuals; a wrapped ordinary function's own argument named depth remains distinct from its outer operand's modifier.

The modifier and its middle input do not force a custom method to use Array traversal. A custom method may treat the integer as a mode, count or other setting, including a documented meaning for -1. Only a selected standard Map profile applies the nonnegative-depth and d<=K rules. For example, `a .(-1)myOp b` preserves the integer -1 for a custom method that admits it; syntax or transport must not reject it merely as a negative traversal depth.

### Assignment and exact names

`:=` is ordinary elementwise assignment, with scalar fill where its existing contract permits; an Array RHS requires exact target shape. `.:` is a distinct slice assignment with broadcasting to its fixed destination shape: RHS axes align on the right and their extents must match the target or be 1. Neither operation is encoded as “the other plus depth 1”. Ordinary comparison is `=`; no dotted `.=` family is needed.

```lmx
(a b c) := (b c a)
values[::-1] := values
values[:] := 0
matrix[:][:] .: row
```

Backticks preserve one exact token with all its bytes. The bare operation `+` has a one-byte name, and `` `+` `` gives a different name. Exact `` `[*: 1:0]` `` remains a literal name. The depth decoration is not added to the name. Backticks do not choose VALUE/TYPE/RAW/PLACE or make a Structure callable. [Operation forms](OPERATION_FORMS.md).

### Square whole and indexed operations

Every structural `[` is read by the general parser as an ordinary square structure, named `[`, or `arr[` when it is glued after the word `arr`; the bracket enters the name so that the consumer can tell this kind apart. After `)` or `]` a square is a free `[`; the translator reads it as an index where an index is wanted. The semantic analysis at compilation or interpretation resolves the operation first, from the graph; building the clean graph does not resolve it: a single atom `[op]`, or a Frame `[op: args]` whose head is a matrix operator; any other bracket is an index or a slice. A spaced `[ op]` gives the same structure with the same fields. Forms that give the same graph mean the same: `[f(x)]` and `[f: x]` mean the same by what `f` is in its one namespace: the operation `f` with the arguments `x` when `f` is a matrix operator, the call `f(x)` when `f` is a method, and the slice `f : x` when `f` is a value; `a[i()]` is an index by the call when `i` is a method and the slice `a[i:]` when `i` is a value; a group, as in `a[(f(x))]`, is always one expression; a square glued to a word behaves like `@`: `a[i]` is the Structure `a[`, while `a [i]` is the atom `a` followed by a free `[`, just as `@type` differs from `@ type`. The same analysis checks the position: for example, `A [*: 1:0] B` is admissible, while `[*: 1:0]int: a` is rejected as an operation in TYPE. This resolution order is distinct from the operand's priority in an Expression. The [rejection classes](BRACKET_SUBPARSER.en.md#square-rejections) cover position, body and delimiter errors.

Bracket notation and an [explicit call of the exact method `` `[]` ``](BRACKET_SUBPARSER.en.md#square-receiver) use ordinary resolution and the same argument preparation for the contract. The explicit name is one token with key `60 5B 5D 60`. Configuration is retained as ordinary Structures and method references.

| Form | Axis list | Meaning |
| --- | --- | --- |
| `A [*] B` | Absent | Declared default matrix multiplication |
| `A [*: -> 1 0] B` | Absent | Same default multiplication, output permutation |
| `A [*: ()] B` | Present empty | Explicit indexed outer product |
| `A [*: 1:0] B` | Present | Indexed product with default summation |
| `A [+: 1:0; reduce := min] B` | Present | Indexed addition with explicit reducer min |
| `A [/] B` | Absent | Whole right solve |
| `A [/: 0=0] B` | Present | Declared indexed division |
| `[+: 1:] A` / `[*: 1:] A` | Present | Unary sum / product |

An option or `->` alone does not create axisRules. A unary `[*: -> ...] A` uses its explicitly declared geometry contract. Source names and operand preparation do not select an algorithm by trial execution. Ordinary `*` remains elementwise for Arrays; matrix multiplication is `[*]`. Structure `[]@` participates in ordinary Array expressions with actual element types and is not an opaque-type exception. A returned Array remains one argument rather than becoming extra right actuals.

### Lexical boundary of `.(` and delegated regions

Outside protected lexical modes, the immediate pair `.(` always starts a modifier before the dot can be consumed by a number or layout. `1.(2)+3` means number 1, depth expression 2, base +, number 3. `1 .(3)+ 2 .(2)+ 3` has the same boundaries without spaces. These examples establish parsing, not admission of every selected cell contract.

Decimals `1.5`, `.5`, `1.` and `1.+2` retain their numeric reading; the last contains `1.` followed by +, not a dotted operation. Strings, comments and exact names are protected. Type prefixes `[](N)int`/`@(N)int`, square values and index/slice suffixes keep their distinct contexts.

Square brackets in an expression are read by the same parser; source parsing is finished before the pure-graph Expression grouper runs, and the semantic analysis receives the square structure already parsed ([bracket contract](BRACKET_SUBPARSER.en.md)).

`fuse(expression)` is an ordinary RAW method. The source parser does not decide eligibility. The required initial executor profile is Scalar/Map with a fresh result; reductions, contractions and merged stores require explicitly supported additional profiles.

<a id="array-rank-and-values"></a>

## 29. Flat Array rank and square VALUE constructors

`[][][]int: arr` retains its complete head with three unspecified Array axes, the same TYPE as `[](3)int`. P0 preserves that source without creating row/layer objects or executing its initializer. Consuming the declaration constructs a real Array instance descriptor in value even without an initializer; uninit:Array does not exist. Full explicit axis lengths, including zero, select immediately allocated fixed storage with immutable size and no capacity. Any unspecified length selects dynamic storage, with reserve proportional to the specified axes and no numerical multiplier prescribed. Only dynamic capacity=length may omit its optional reserve entry. Every Array TYPE is interned on mention, including behind a pointer TYPE; pointer-only declaration creates no target instance. [Storage](ARRAY_STORAGE.en.md#side-metadata). Type admission remains separate from exact-shape copying assignment into an existing Array.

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
Production P0/translator/runtime acceptance: **NOT_RUN**.

<a id="dynamic-type-postfix"></a>

## 30. Dynamic type-prefix counts

**DOC_SPEC_ADDITION: specification only.** The forms are `[](N)T`, with a count N before the base T, and `@(N)T`, with a count N of `@` prefixes. The count may also be an array of axis sizes, as in `[](sizes)T` and `[]([2 3])Model`. Repeated forms remain available, as in `[](3)int` and `@(3)int`. Their meaning, including the TYPE position of a count without a base, is stated in [Dynamic type-prefix counts](LMX_semantics.en.md#dynamic-type-prefix-counts) of the semantics.

Examples of declaration forms:

```lmx
[](3): volume
[](3)int: intVolume
```

Examples of count forms:

```lmx
[](1)int: [1 2 3 4]
@(2)int: ptr_to_ptr
[](1 + 2)int: volume
[](R)@(P)int: pointers
@(P)[](R)int: arrayPtr
```

[Complete contract](TYPE_DECLARATION_FORMS.md#dynamic-postfix),
[storage](ARRAY_STORAGE.en.md#dynamic-postfix).
These dynamic count forms are specified here; production implementation and
acceptance are not supplied by this documentation patch.
Production P0/translator/runtime: **NOT_RUN**. The previous 14 Array-storage
host checks do not validate dynamic prefixes.

<a id="sized-array-postfix"></a>

## 31. Array axis sizes in TYPE prefixes

**DOC_SPEC_ADDITION_ONLY.** Each adjacent `[]` or `[extent_expression]` in a
complete TYPE requirement adds one logical Array axis, in outer-to-inner order.
`[]` leaves that axis size open; `[expression]` constrains its size to the obtained
nonnegative integer. Thus `[][3]int` has rank two with row width 3, and
`[2][5]int` has rank two, shape `[2,5]`, and ten elements. These are one flat
Array each, not separate kinds of nested containers.

The following independent declarations yield the same ordered payload; the written TYPE requirements remain distinct. The name may be omitted:

```lmx
[][3]int: var [1 2 3    4 5 6]
[][]int: var [1 2 3;    4 5 6]
[][]int: var [[1 2 3]  [4 5 6]]
[][3]int: var [1 2 3
              4 5 6]
```

These examples produce the same ordered flat payload, but their complete
left requirements are different: `[][3]int` retains width 3 and derives the
other extent as `6 / 3`, whereas `[][]int` leaves both sizes unspecified.
Explicit row boundaries validate rectangular input and flatten it; they do not
become persistent shape metadata or specialize TYPE. To retain shape `[2,3]`
write `[2][3]int`. `[][]int` and `[](2)int` are the same normalized type, while
`[2][3]int` and `[3][2]int` are different types even at the same total length.
An ordinary newline within the bounded initializer is whitespace: it adds no
row or declaration boundary. Omitting the name yields an anonymous initialized
value of the same written requirement. An omitted initializer still creates the
instance descriptor: incomplete sizes select dynamic storage; fully specified
axis lengths allocate fixed storage immediately. Primitive elements need not
thereby receive initialized values.

A flat initializer is valid even when several axes remain unspecified:
`[][]int: [1 2 3 4 5 6]` stores six elements without guessing `[2,3]` or `[3,2]`.
Only an operation requiring undetermined axes diagnoses missing shape; flat
operations remain available. One unknown axis is derivable from length divided
exactly by the positive product of specified axes. `[][3]int: [1 2 3 4 5]`
is invalid, as are contradictory explicit rows, violated written extents and
negative or noninteger extent results. No zero padding or truncation repairs
such a mismatch. `[0][]int: []` and `[][0]int: []` are valid incomplete zero
shapes: the other extent is not guessed. `[2][0]int: []` is fully specified.
See [shape consumption](ARRAY_STORAGE.en.md#shape-inference).

```lmx
[][N]int: [1 2 3    4 5 6]
[2][5]int: [[1 2 3 4 5] [1 2 3 4 5]]
[2][5]Struct: [[a b c d e] [e d c b a]]
[2]Struct: [a b]
[2]Struct: var [a b]
[]Struct: var [a b]
```

`Struct` is the complete element requirement in these declarations, and each
supplied element must satisfy it. `[2]Struct` means “Array of Struct with length
2”; the following `: [a b]` constructs an anonymous initialized value. With a
NAME before the initializer, the same requirement declares that named place.
No missing name or new user-visible type box is invented. Without an initializer,
`[2]Struct: var` immediately creates a fixed descriptor and storage for two elements, without capacity; the element values need not yet be initialized.

### Common parse and role handoff

P0 retains the complete source head, every square region and its source context,
then uses the same bounded-form parser for their contents. `extent_expression`
is the ordinary Expression grammar: names, calls, nested groups, operators and
conditional expressions are permitted, not merely digits or a restricted
constant calculator. The outer `[E]T` is consumed as TYPE, while E has the ordinary VALUE-expression
role: in `[][sizes[axis]]int` the inner `sizes[axis]` is an index, not another
axis declaration. `[][length(row)]int` likewise uses an ordinary call. An inner
conditional or slice follows its existing grammar and must ultimately provide
one integer extent. The already selected TYPE consumer obtains each written
extent exactly once, left to right, before admitting initializer elements.
For example, `[rows()][cols + 1]int: matrix` retains both complete expression
regions; these illustrative names have their ordinary user-defined contracts.
A semicolon or colon inside a nested expression stays within its own region.

The receiving role is established before executing a head fragment. TYPE reads
the complete requirement; VALUE/PLACE reads the ordinary indexed value or place.
A declaration NAME is raw NAME and is not resolved as an initializer source.
The declaration delimiter `:` and the assignment operand `:=` are distinct:

```lmx
[2]Struct: var [a b]    # sized typed declaration
[2]Struct: [a b]        # anonymous initialized value
Struct[2] := [a b]     # indexed write
Struct[2]: args        # indexed call
```

In the assignment `Struct` is the existing indexed value, index 2 selects its
third element, and `:=` consumes that PLACE. It does not declare or construct an
Array type. The examples are alternative uses under their stated roles. The
colon is not a blanket instruction to reinterpret every ordinary composite
method head as a type. General head resolution keeps its established contract;
trial execution or falling back after a failed index is forbidden. If the complete
receiving context leaves genuinely competing contracts, its existing ambiguity
diagnostic applies before effects; this addition invents no selection by name
capitalization or numerical success.

An extent must yield one finite nonnegative integer; 0 is a size, while negative,
noninteger, multiple or absent results are diagnostics. P0 only parses; the
translator diagnoses statically established violations, and the interpreter
checks dynamically obtained extents and shape at the reached operation. No new
catchable error family is introduced. Checked size arithmetic must not overflow
into a valid smaller count.

`[N]T` contributes one axis of size N; `[](N)T` contributes N unspecified
axes; `@(N)T` contributes N pointer levels. Rank and pointer-depth counts remain
positive, while an extent may be zero. Canonical normalization stores the full
left requirement in a shared immutable system TYPE Structure. Equal requirements
reuse its TypeRef; initializer lengths/rows, variable names and reserve are not
part of type identity. Known extents come from that description; a single missing
extent can be derived from current length only when unique. There is no hidden
per-instance shape entry, and the original initializer is not runtime metadata.
A fixed Array has no capacity. A dynamic Array may omit its separate reserve
entry when capacity equals length; otherwise only that optional entry is needed.
Reserve never changes TYPE. Generic admission does not
retag a value or discard its full original requirement. Size-changing operations
respect written bounds, and a cached type pair cannot prove a mutable value's
current size. See [canonical types](ARRAY_STORAGE.en.md#array-profiles) and
[representation](ARRAY_STORAGE.en.md#side-metadata).

`sys\descriptor(sys\typeof(obj))` remains two ordinary nested method Frames.
The TypeRef returned by `typeof` already points to a canonical system TYPE
Structure, so the more specific descriptor contract returns that same Structure.
An ordinary Array/Structure argument keeps the existing three-field-address
result. P0 introduces no integer-code lookup, raw-address cast or per-Array
description allocation. [Descriptor contract](ARRAY_STORAGE.en.md#type-descriptor).

[Full sized-prefix contract](TYPE_DECLARATION_FORMS.md#sized-postfix),
[shape inference and diagnostics](ARRAY_STORAGE.en.md#shape-inference).
Production P0, translator and LMX runtime acceptance of these additions:
**NOT_RUN**. Documentation examples are not evidence of production execution.

<a id="ebnf"></a>

## 32. Surface-form EBNF

The EBNF records the forms described above. `::=` introduces a rule, `|` separates alternatives, unquoted square brackets mark an optional part, and braces mark repetition. The suffixes `*` and `+` mean zero or more and one or more repetitions. LMX characters appear in quotes; `? … ?` describes a condition in words.

Lexical classes follow the rules for [names](#identifiers), [literals](#c-strings), [raw blocks](#raw-quotes) and [comments](#comments). Line endings outside protected forms follow the common [level rules](#levels): a blank physical line completes blocks to the local root and resets the level to 0.

The graph retains every written group. Empty `f()`, `f:` and vertical forms have the same empty body; `f: ()` is `f(())`. Rule labels PREFIX, GROUP and INDEX identify source positions, not execution roles. The rule `expression ::= source_region` names the same LMX Structure. Removing single-element wrappers during evaluation is described in [Expression semantics](LMX_semantics.en.md#expression-structural-grouping); this grammatical projection unwraps nothing.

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
