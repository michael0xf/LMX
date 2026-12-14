# H24: how the clean graph represents each written form, from the norms

Report for Opus (H24), from Haiku. Report only: no source, draft or document was changed. Read at HEAD `c5b246c29` (origin/main). The representation is stated for Lingvamyxa (LMX) as the norm defines it; the design documents are an addition and are marked as such.

## 0. Method, conventions and limits

**Norm** = the rules quoted from the sections listed in section 8. **Representation** = what the clean graph holds, as the norm implies it. **silent** = the norm does not say; no guess is made here. **Design** = what one of the seven grammar-stage design documents specifies where it is more exact than the norm. **CONFLICT** = a design contradicts the norm or the 6 December rule. Line numbers are from this HEAD.

**Decisions in force** (from your H23 reply, not norm; used as constraints only): spans go in an address-keyed side table; the semantic sites of the former builder move to stage 3; `fromLmx` is P0 plus the builder; `marks` and `atom_char` are kept; the port defines its own records; P0 builds the clean graph directly.

Sections 1–2 give the base rules and the 6 December rule. Section 3 gives each written form. Section 4 lists the places where a design contradicts the norm. Section 5 lists what the norm is silent about. Section 6 lists what was not read.

## 1. Base rules of the graph (norm)

1.1 **Value record.** Every graph value record is `{TypeRef value}`. TypeRef is the direct reference to the canonical, immutable system Structure that describes the complete type; arena intervals establish ownership, not type. [L2 §3, `docs/spec/L2_spec_en.md` l.244–300; CORE §2.2 l.354–384; semantics §2.1 l.95–101.] In a Structure field the address of an initialized record points to the start of `value`, with the TypeRef immediately before it. A primitive leaf is not itself a Structure. [semantics §2.1 l.97–100.]

1.2 **Absence.** An uninitialized primitive is a record of the absence type containing only its TypeRef and zero value bytes. An initialized 0, an initialized null pointer and an absence are three different cases. [semantics §2.2 l.103–121; CORE §2.2 l.354–362.]

1.3 **Structures.** A Structure keeps its fields in order. Its common descriptor holds `parent`, `length` and `storage`. [CORE §2.3 l.385–419.] Lexical parent links form a forest; stored references can add sharing and cycles without reparenting their target. [CORE §2.1 l.321–348; semantics §3 l.191–193.]

1.4 **Names are outside the value.** Names belong to the address-to-name representation; they are not extra fields inserted into every value. [CORE §2.1 l.321–348; kernel §5.1 l.876–920.]

1.5 **Source graph.** Every receiver remains in the source graph as written. Computation and transformation take place in the namespace. Terminal primitive declarations are also in the graph, represented directly as `{type value}`. Constructing the graph does not execute anything. [CORE §2.1 l.321–348; coding instruction §2 l.434–446; semantics §4.1 l.246–249.]

1.6 **One parser.** One main LMX parser contains the square subparser; every expression and every `{...}` region calls that same parser. After parsing, one shared grouper serves every Expression consumer. [coding instruction §2 l.434–446.] P0 keeps every Frame and group as written; indentation determines nesting; `return` and `end` are ordinary names. [CORE component table, parser row, l.146.]

## 2. The 6 December rule (applies to every form below)

The author's clarification ([work_plan.md, parser-semantic-closure-20261206, l.207–240](../../../../work_plan.md#parser-semantic-closure-20261206)): explicit closing of a block is optional in every context, including CODE; a dedent closes nesting over any number of levels; a `---` line of 3–80 dashes keeps the role of an explicit structural boundary; `return` has no trailer role and acts only at its written place (in CODE it returns, in DATA it describes the result); P0 keeps `end` as an ordinary node, and the semantic consumer of its context handles it, including Mix. The grammar agrees: the parser retains written `end` and `return` as fields [grammar §2.6 l.432–447]; `end:` is an ordinary Frame whose handler matches the head [grammar §2.6.2 l.470–486].

## 3. Written forms

### 3.1 A Frame and its head

- **Norm.** A Frame is a way of writing a head and a body. The head is stored separately from the body fields. [grammar §1.1 l.124–134; semantics §3.2 l.203–211.] The head is retained in full: `int: i 5` has head `int`; `@Model: ptr @myModel` has head `@Model`; in `@: ptr Model: Other` the first head is `@` and its tail holds a second Frame. [grammar §2.1 l.284–302.] A Frame is not marked as call or declaration; its role decides. [semantics §3.2.] A bare atom reads a value or reference and does not invoke a method; an explicit Frame invokes its resolved head in CODE, and the corresponding structural form declares in DATA. [CORE §4.1 l.538–546.]
- **Representation.** A Frame is a Structure whose head is kept apart from its body fields. A head word stays a word occurrence in the source graph; a composed head keeps its complete written structure. [kernel §3.5 l.834–835; grammar §4.1 l.737–752.]
- **silent** on the descriptor slot that holds a head: CORE §2.3 names `parent`, `length` and `storage` only, and no head field is named.
- **Design.** The cast and signature designs keep the head as the written word and let the consumer decide roles (cast: [design/cast-form](../../../../design/cast-form/DESIGN-CAST-FORM.md), Правило; signatures: [design/signature-constructors](../../../../design/signature-constructors/DESIGN-SIGNATURE-CONSTRUCTORS.md), Правило). No conflict.

### 3.2 A bounded group (parentheses)

- **Norm.** Parentheses mark the boundaries of an anonymous LMX group: it is an Array and a Structure of the same language, and it stays one field even when it is the only field. [grammar §2.2 l.304–329.] `f()` has no fields; `f(())` has one empty Structure; `f((a b))` has one Structure with two fields. [grammar §2.2 table; semantics §2.2 l.107–113.] Inside a bounded form a continued line must be deeper than the opener, and only the matching closer returns to its level. [grammar §2.5 l.410–431.] `()` is a bounded Structure; `(): value` has head `()`. [grammar §2.5.]
- **Representation.** A bounded group is an anonymous Structure occupying one field of its owner. An empty group and an absent field are different Structures. [grammar §2.2.]
- **silent** on whether a group and a segment are stored differently.
- **Design.** A parenthesized type is the same type as the bare type under the general group rule. [design/cast-form, Решения 1.] An unfinished group stays data and is refused at use. [design/grouping-rest, Правило.] Both agree with the norm. The spelling conflict in section 4 (C2) concerns the cast form only.

### 3.3 An anonymous Structure

- **Norm.** An anonymous Structure appears when a deeper line follows a scalar field, when a level marker has children one level deeper, or when a semicolon separates a segment. [grammar §2.4 l.356–409; §2.6.1 l.448–469; §2.3 l.330–355.] `A: ()` is one empty anonymous Structure; `A: (int: x 1)` is one anonymous Structure containing `x`. [semantics §5.5 l.358–362.] Each field position is a separate occurrence, and anonymous fields have their own positions. [grammar §1.1 l.124–134.]
- **Representation.** An anonymous Structure is an unnamed field of its owner. An anonymous field has no name string: its entry in `names` is an uninitialized pointer that keeps the type. [semantics §15.1.3, Reflection table, l.2215.]
- **silent** on any other marking of an anonymous Structure beyond being unnamed.

### 3.4 A segment

- **Norm.** In a bounded or vertical body with no open short form, a semicolon divides the contents into segments, and each segment becomes an anonymous Structure. `(a bc d; efgh sdf; ddg g)` gives three anonymous children of lengths 3, 2 and 2. [grammar §2.3 l.330–355.] `(1; 2)` and `f(1; 2)` each contain two anonymous Structures. [grammar §2.3; semantics §4 l.238–245.] A semicolon closes an open short form at the current depth. Repeated separators preserve a skipped position, and a later field does not move into it. [grammar §2.3.] A square region without an open short form is divided in the same way, and "the grammar retains these lengths". [grammar §5.4 l.826–861.]
- **Representation.** One anonymous Structure per segment, with its length kept; a skipped position is kept as a position.
- **silent** on the record shape of a skipped position (the norm says only that it is retained).
- **Design.** A slice field ends at a colon that no open conditional takes, so `a[flag ? 1 : 2:6]` has three fields. [design/square-subparser, Решения 5 D3.] This agrees with grammar §5.5.1 l.875–891.

### 3.5 The `---` boundary

- **Norm.** A line of 3–80 dashes after the leading zone is an explicit structural boundary. It completes the open tail down to the marker's level. [grammar §2.6.1 l.448–469; §2.6 table l.432–447; work_plan 6 December, item 2.] A blank physical line closes all open blocks to the document root and resets the level counter to 0. For block completion it is equivalent to a `---` fence at level 0. A blank line adds no graph field. [grammar §2.6.4 l.506–530; semantics §4.1 l.254–257.]
- **Representation.** A blank line creates no field, call or return. [kernel, closing paragraph, l.136–146.] A fence keeps its structural action, and the norm states no record for it.
- **silent** on whether a fence leaves any record in the clean graph.
- **Numbering note.** The grammar resets the level counter to 0 (§2.6.4); the kernel closes "to the root, at virtual level −1" (l.136–146). Both describe the same closure; the numbering differs.
- **Design.** The text-cycle design prints `---` only "at the boundaries the graph marks itself" and compares "separator marks" in its dump. [design/text-cycle, Решения 2 and 5.] The norm defines no such mark. This is recorded as C4 in section 4.

### 3.6 Atoms

**3.6a Names (bare and exact).**

- **Norm.** A bare identifier is `[A-Za-z_][A-Za-z0-9_]*`. An exact identifier is delimited by backticks, and the name includes the entire token, backticks included: `x` and `` `x` `` differ; two backticks alone form a two-byte name; a doubled internal backtick keeps both characters. Case, Unicode and spaces remain as written; NUL is not allowed. [grammar §1.2 l.136–167.] The key of a name is its length and every token byte, with case kept, and equal spellings are interned as one shared string. [semantics §3.3 l.213–220.] The key of a string that a consumer takes as a name is the length and bytes of the `[]char` value. [semantics §3.4 l.222–227.] The structural grammar has no reserved names: `node` is parsed like `field`. [grammar §1.2.]
- **Representation.** A name is a canonical string in the common table, one address per spelling per process. A source identifier is interned from every byte of its token; bare `x` and `` `x` `` get distinct canonical addresses. Words in heads, paths, expressions and labels remain words in the source graph. [kernel §4 l.857–873; kernel §3.5 l.834–835.]
- **Design.** The names-identity design passes the raw token bytes to the intern once, with no stripping and no collapsing; `a``b` is six bytes; `` `` `` is a two-byte name; printers return the written bytes; `end: `foo`` does not match `foo`. [design/names-identity, Правило; Решения 1–3.] This agrees with the norm. The current builder contradicts the norm: according to that design it strips the outer pair, so `x` and `` `x` `` share one key. The design corrects the code to the norm; it is not a design-norm conflict (C5).
- **silent** on a name that a string supplies from outside (the design defers it: Решения 3).

**3.6b Operator tokens.**

- **Norm.** Spaces around operator symbols can be omitted: `print: 1+2*3` has five fields, and the exact identifier `` `1+2*3` `` is one name. `+` and `` `+` `` are different tokens. [grammar §3.2 l.637–653.] The composite symbols `:=`, `.:`, `**`, `::`, `->` and the compound assignments are read whole. [grammar §3.2.] Prefix and suffix positions are retained in the source form (`++counter`, `counter++`). [grammar §3.2.] In LMX `=` is equality, matching C `==`; `:=` is assignment, matching C `=`. [semantics §6.1 l.406.] The graph stores an arbitrary sequence of operator tokens, and operand requirements arise only when the Structure is consumed as an expression. [grammar §3.1 l.612–636.]
- **Representation.** Operator and receiver words use the same canonical strings and ordinary word records as names. [kernel §4, last paragraph.] A binary operator is written between one left and one right operand. [semantics §6.1 l.404.]
- **silent** on the record shape of an operator token inside an expression (one word field per token, or a grouped node).
- **Design.** The grouping design keeps `S1: 3 +` as written and refuses it only at numeric use, which agrees with grammar §3.1; the current builder refuses the whole graph, a code difference the design corrects. [design/grouping-rest, Решения 1.] The same design maps the LMX `=` to C `==` by a correspondence table, which agrees with semantics §6.1. The signature design adds `->` and `::` to the one operator table, which agrees with semantics §7.4 (the priority of `::` is weaker than that of `->`). [design/signature-constructors, Решения 1.]
- **Design rule not in the norm.** The grouping design refuses `==` because P0 reads two `=` signs in a row. The norm does not define `==` (C6).

**3.6c Literals.**

- **Numbers.** The ANSI C/C99 model applies: decimal, octal and hexadecimal integers; decimal and hexadecimal floating constants; suffixes and exponents. Whitespace separates numbers; a number in backticks is an exact name; `.(` begins an operation modifier. [grammar §1.3 l.169–180.]
- **Representation.** A terminal primitive declaration (`int: value 5`) is the record `{int 5}`. [semantics §3.5 l.229–236; grammar §7.2.1 l.1002–1018.] A bare number in an expression is an atom in its Structure: `f(1)` records a Structure `f` containing one atom, `1`. [semantics §3.2 l.203–207.]
- **silent** on whether a bare number that is not a declaration is stored as a `{type value}` record or as its written bytes.
- **Characters and strings.** Ordinary quotes follow C99, including `L"..."`, escapes and physical-line splicing. `""` is one field. Adjacent ordinary strings separated by a space remain distinct fields. A closing quote must be followed by a field boundary. [grammar §1.4.1 l.187–216.]
- **Multiline and block text.** The opening run of N identical quotes (or `=` for block text) sets N, with 3 ≤ N ≤ 80. Exactly N matching characters close the text. An inner run of M > N characters loses one and stays content; a run of M ≤ N is kept whole. Indentation and line breaks are text and set no levels. [grammar §1.4.2 l.217–255; §1.4.3 l.256–278.] A raw file comment is opened and closed by equal column-zero asterisk lines, with the same rule for M > N. [grammar §2.7 l.531–556.]
- **silent** on how a literal atom stores its delimiters and the decoded value. The norm says only that the graph retains the written form, so the source can be reconstructed. [grammar §7.2.1.]
- **Design.** The strings-delimiters design has one reader for all three raw forms; N is read from the atom's start, so the opening run is part of the atom's text; atoms keep raw bytes; the builder does not decode; decoding into a value belongs to the kernel's value layer. [design/strings-delimiters, Правило; Решения 1–2; История приёмки, вторая часть.] This agrees with grammar §7.2.1, which requires the written form to be reconstructable. The design's refusal of runs longer than 80 is not stated by the norm (C8).

### 3.7 A declaration as a record or a tree

- **Norm.** `int: value 5` is a terminal primitive record; it is stored compactly as `{int 5}`, the path `S\value` reaches it directly, and the name belongs to the field's storage cell, which holds the address of the record in the arena. [semantics §3.5 l.229–236.] `int: value other` remains a full Structure, because it is not a terminal primitive. `int: x f()` keeps an int Structure with fields `x` and `f()`, and `S\int\x` reads the record without calling `f`. [semantics §3.5; §4.1 l.249 (the `int: x calculate()` example) and l.251–252.] An uninitialized primitive contains only its TypeRef. [semantics §2.2.] In `int: x 10` the record is "TypeRef for int, value 10", with `x` in the address-to-name table. [L2 §3, the paragraph on the terminal declaration.] Compact storage does not mark the record as an executable declaration. [semantics §3.5.]
- **Representation.** A terminal primitive declaration is one `{type value}` record plus the name in the table. Any other declaration is a Structure tree.
- **silent** on the internal shape of a declaration whose initializer is a computed form such as `f()`; the norm keeps it as a Structure and says nothing about its fields.
- **Design.** A `Name :: description` record has exactly three cells: the left name, the operator and one description. The description is data and is not evaluated; the record creates no place. [design/signature-constructors, Решения 3; semantics §7.4 "The right side supplies one description, read as data".] No conflict.

### 3.8 A comment

- **Norm.** `#` starts a comment through the end of the physical line, or through the end of the document. The preceding source is parsed normally. Comments remain in the retained graph for source printing. [grammar §2.7 l.531–536.] The source graph keeps the written Structures, their fields and their retained comments. [semantics §4.1 l.249.] A `%` after indentation disables an item and its vertical body while keeping them in the graph. [grammar §2.7.] Inside a Mix document a `}` ends a line comment. [grammar §2.7.] The kernel's parser-closure row requires that comments, literals, Mix, pairs, EOF and source coordinates retain their contracts. [kernel, table row l.1321.]
- **Representation.** A comment is retained in the graph. Its carrier is not named by the norm.
- **silent** on the carrier of a comment (field, table or record) and on its position relative to the fields.
- **Design.** The text-cycle design keeps each comment as a source record attached to a graph cell, not as a field. Each record holds the bytes, the range, the line and column, the kind (`#` line or raw fence), and the position (before a field, in the tail of a field line, or inside an empty owner). The builder moves the records into the address-to-name table along the route it uses for field separators. Inactive cells in the body were rejected. [design/text-cycle, Решения 1.]
- **CONFLICT (C3).** The CORE components table defines `names` as the canonical identifier strings with the table `{slot address → name}` [CORE l.145], and the kernel defines the rows as `{address, name}`, where the name is a canonical string pointer [kernel §5.1]. A comment record is not a name. Putting comments in that table is a conflict with the norm's definition of the table.

### 3.9 A Mix document and its marks

- **Norm.** Each `{...}` region is parsed as a separate LMX document with a local root. [grammar §2.8.1 l.557–577; semantics §15.12 l.2757–2778; kernel l.143–145.] Marks sit alongside ordinary fields. An inline or trailing mark belongs to the current field sequence; a leading mark is placed before the item at its level; a mark on a separate unindented line belongs to the next item. [grammar §2.8.1.] A `{end: value}` closes the latest active mark with that value regardless of its head; `{end}` closes the latest explicit mark. Intersecting intervals are allowed, and all intervals are retained. [grammar §2.8.2 l.578–591.] A mark inside a string belongs to that string and stays in its text; positions are counted in characters. [grammar §2.8.3 l.592–604.] The parser retains the marks and a document method reads them. [semantics §0.2 l.39–41.] One source traversal builds the ordinary Structures and attaches the marks, without a second nested parse tree. [semantics §15.12, first paragraph.]
- **Representation.** A Mix document is an overlay of active marks on document positions, built during the one traversal, with the marks retained.
- **silent** on the record shape of a mark and on how a document position is represented.
- **Design.** The text-cycle design skips `{#MIX}` marks at this stage and leaves them out of the equality test. [design/text-cycle, Правило; Решения 5.] This is a scope choice of the design, not a rule of the norm, since the norm defines no equality test. The H23 decision keeps the marks.

### 3.10 Square forms

- **Norm.** A standalone square group contains its fields: `[1 2 3]` has three, `[]` is empty, and the graph retains both the contents and their written form. [grammar §5.1 l.780–792.] Square prefixes before a base belong to a composite head: `[][3]int: matrix [1 2 3 4 5 6]`. [grammar §5.2 l.793–812; §4.1 l.737–752.] A round group after `[]` or `@` is retained as part of that prefix, and the base is optional. [grammar §5.3 l.813–825.] A semicolon in a square region with no open short form divides it into anonymous Structures. [grammar §5.4 l.826–861.] A square region after an item is an attached suffix (`arr[k]`), and a backslash begins a path step. [grammar §5.5 l.862–874.] One or two colons separate the start, stop and step fields of a slice, and omitted fields are retained. [grammar §5.5.1 l.875–891.] A compact operation `[op …]` begins with the operator immediately after its opening bracket; a space in `[ op]` leaves an ordinary square group. An empty group and an absent group are retained separately. [grammar §5.7 l.906–924.] Rank and extents belong to the canonical type description. `a[i][j]` indexes a rectangular Array; `a[i]\[j]` follows Structure fields. [CORE §2.3 l.385–419.]
- **Representation.** A square group is an anonymous Structure, or an Array where it is used as one. A prefix or suffix is part of the head or item it attaches to.
- **silent** on the record for an absent slice field as against an empty one (the norm distinguishes them, but says nothing about the record), and on `A[*]B`: the attached-suffix rule (§5.5) and the compact-operation rule (§5.7) overlap there, and the norm does not decide between them.
- **Design.** The square-subparser design gives one entry for each structural `[`: it reads its own production, owns its separators and its `]`, and returns the position after the `]`. [design/square-subparser, Правило.] The compact production is read first, and a body starting with an operation designator is an operation setting. [Решения 5 D1.] A slice field ends at a colon not taken by an open conditional [Решения 5 D3], which agrees with grammar §5.5.1. The builder reads the selector from the P0 tree instead of parsing it again [Решения 7], which agrees with the one-parser rule of the coding instruction §2.
- **CONFLICT (C1).** The design's control table requires `A[*]B`, `A [*] B` and `A [ * ] B` to give the same operation-setting record. The norm says that a space after the opening bracket leaves an ordinary square group (§5.7). The design's rule that "`[ op …]` goes through the same entry" has the same effect.

### 3.11 The names table

- **Norm.** Each arena has rows `{address, name}`. The address is that of the named primitive or Lmx itself, and the name is the canonical string pointer. Copying a named record creates its row with the same canonical string; collection removes rows of dead records. [kernel §5.1 l.876–920.] The table answers which name a record has; the namespace answers which place a name denotes during traversal, and its results are not stored in the table. [semantics §3.3 l.219–220.] A node's name is not used during execution; the table serves printing the graph as text and the input boundaries. [kernel §5.1.] Equal names of different records share one string. [kernel §5.1.] Native descriptors live in a table of the same kind, `{Structure address → native implementation descriptor}`. [kernel §5.1; CORE §2.3.] The components table lists `names` as the canonical identifier strings with the tables `{slot address → name}` and `{Structure address → slot address}`. [CORE l.145.]
- **Representation.** The name table holds names and nothing else.
- **silent** on what else a table of this kind may hold: the norm defines the table for names and for native descriptors only. Spans and diagnostics are not defined in any table (see section 5).
- **Design.** The text-cycle design holds comment records in the same table (C3, section 4). The names-identity design keeps the table to canonical identifier strings, which agrees with the norm.

### 3.12 The `cast` form (design addition)

- **Norm.** `cast: (T) value` is a machine cast, not a checked conversion. [L2 §20, `docs/spec/L2_spec_en.md` l.1037–1041.] The coding instruction lists `cast: (T) value` as an ordinary Frame. [coding instruction l.297.] Roles are told apart by the consumer's role and the contract of the resolved head, not by the parser. [CORE l.303–313.]
- **Design.** `cast` is an ordinary receiver with two arguments, a TYPE and a value, written `cast: T value`. The first operand is read by the type reader from the operand cursor, and the value starts where the type ends. A one-element group around the type is the same type. [design/cast-form, Правило; Решения 1–2.] The design replaces the consumer branch that required a group around the type with a reader that starts from the operand cursor. Its rule matches CORE l.303–313.
- **CONFLICT in the written form (C2).** The design prints `cast: T value`; the norm writes `cast: (T) value` at L2 §20 l.1041 and in the coding instruction at l.297. The meaning is the same under the general group rule, but the spelling differs. Your decision is needed on the canonical spelling.

### 3.13 Signatures `::` and `->` (design addition)

- **Norm.** `Name :: description` declares a named signature. The left side supplies the new name in the NAME role; the right side supplies one description, read as data in the DATA role. [semantics §7.4 l.839–852.] The operand form of `->` takes one left TYPE and one right occurrence: `A0 -> (A1 R)` has inputs `A0` and `A1` and result `R`. [semantics §7.4 l.961–966.] The table row `int -> int int` says that only the first right TYPE belongs to the application and the trailing `int` is outside it. [semantics §7.4 l.968–990.] The assignment priority of `::` is weaker than the addition priority of `->`. [semantics §7.4 l.968–990.] Formal initializers in the description are not run. [semantics §7.4.]
- **Design.** Both are word operators of one table: `->` sits in the row of `+`, and `::` at the assignment level below `?:`. A declaration record has exactly three cells: a bare word on the left, the operator, and one DATA description on the right. The description is not evaluated, and the declared name has no value in this step. [design/signature-constructors, Правило; Решения 1–3.]
- **Consistency.** The one-description rule supports refusing `f :: int -> int int`, which the signature design expects (its control table). The refusal follows from that rule, not from the table row alone (C7).
- **Line ends.** A description may stand on the operator's line or in a block indented deeper than the operator's first node; a next line at the operator's column is another operator. [design/signature-constructors, Решения 3.] The norm defines continuation by levels (grammar §2.1 l.284–302; §2.4 l.356–409). It is **silent** on whether a graph records line ends; the design says the clean graph does not mark them.
- **Incomplete step (C9).** The design gives a declared name no value in this step, and a value use refuses with answer 3. The norm says that the description "can be referred to by name" [semantics §7.4 l.839–852]. This is a deferral the design states, not a contradiction.

### 3.14 Expression grouping (design addition)

- **Norm.** The parser keeps nested Structures as written: `(((1)))` and `(((1 2 3)))` both keep every level, and building the graph unwraps nothing. [grammar §3.1 l.612–636.] At evaluation the grouper removes single-element wrappers, and a multi-field group stays one occurrence. [semantics §6.1 l.402.] Each side of a binary operator is one group, Array or atom. [semantics §6.1 l.404.] Operations with a C counterpart keep its relative precedence and associativity, and the table of priorities follows in semantics §6.1. [semantics §6.1 l.406.]
- **Design.** One algorithm serves every operation and consumer. The graph keeps everything as written. Grouping runs by the priorities of one table in a temporary representation. An unfinished group stays data, and the refusal comes at use. A call, a path or an index is an operand where its contract allows, and the producer runs once. [design/grouping-rest, Правило; Решения 1–2.] This agrees with the norm, except for the current builder's refusal of `S1: 3 +`, which the design corrects.
- **Design rule not in the norm (C6).** The design refuses `==` because P0 reads two `=` signs in a row. The norm defines `=` as equality and mentions no `==` operator; it is **silent** on `==`.

## 4. Where designs contradict the norm or the 6 December rule

- **C1 (square forms, CONFLICT).** The control `A [ * ] B` gives the same record as `A [*] B`. The norm says a space after the bracket leaves an ordinary square group (§5.7). Source: [design/square-subparser, Контроли]; norm: grammar §5.7 l.906–924.
- **C2 (cast, CONFLICT in written form).** The design prints `cast: T value`; the norm writes `cast: (T) value` (L2 §20 l.1041; coding instruction l.297). The meaning agrees under the group rule. Source: [design/cast-form, Решения 2]. A decision is needed on the canonical spelling.
- **C3 (comments in the names table, CONFLICT).** The text-cycle design stores comment records in the address-to-name table. The CORE components table and the kernel §5.1 define that table as names only. Source: [design/text-cycle, Решения 1]; norm: CORE l.145; kernel §5.1 l.876–920.
- **C4 (boundary marks, beyond the norm).** The text-cycle design prints blank lines and `---` only where "the graph marks itself" and compares separator marks in its dump. The norm says a blank line adds no graph field (grammar §2.6.4), and defines no separator mark. Source: [design/text-cycle, Решения 2 and 5]. This needs a norm decision before the dump can be defined.
- **C5 (names: the design corrects the code to the norm).** According to the design's findings, the current builder strips the outer quote pair, so `x` and `` `x` `` share one key. Grammar §1.2 and semantics §3.3 require them to differ. The names-identity design restores the norm. Not a conflict between the design and the norm. Source: [design/names-identity, Правило; Решения 1–2].
- **C6 (`==` and the two-operator rule, beyond the norm).** The grouping design refuses `==` because two `=` signs in a row are refused. The norm is silent on `==`. Source: [design/grouping-rest, Решения 1].
- **C7 (`f :: int -> int int`, consistent).** The refusal follows from the one-description rule (semantics §7.4). The design's expectation is listed with the book's table row, which only says the trailing `int` lies outside the application. The result is the same. Source: [design/signature-constructors, Контроли and Решения 8].
- **C8 (strings, beyond the norm).** The design refuses a run longer than 80 characters and stores N in the atom. The norm states the range 3 ≤ N ≤ 80 and is silent on both points. Source: [design/strings-delimiters, Правило; Решения 2].
- **C9 (declared names, incomplete step).** The design gives a `::`-declared name no value in this step. The norm says the description can be referred to by name. Source: [design/signature-constructors, Граница шага]. This is a stated deferral.
- **C10 (6 December rule: none found).** I searched all seven designs for `until`, trailers and `end:`. Only two mention `end:`: names-identity keeps `end: foo` and `end: `foo`` distinct, which agrees with grammar §2.6.2; text-cycle prints a block closed by dedent "without `end:`", which agrees with item 1 of the 6 December rule. No design makes `end`, `until` or `return` a trailer, and none attaches a `return` to the preceding Structure.
- **C11 (norm-internal numbering).** The blank-line closure is "to level 0" in the grammar (§2.6.4) and "at virtual level −1" in the kernel (l.136–146). Both describe one closure with the same effect. Not a design conflict; recorded so that the two numbers are not taken as two rules.

## 5. What the norm is silent about (no guess made here)

- The stored form of a literal atom (bare number, quoted string, multiline or block text) and of its delimiters.
- The record for a `---` fence, if any.
- The carrier of comments (field, table or record) and its position.
- The record shape of a Mix mark and of a document position.
- The record for a skipped position and for an absent slice field, as against an empty group.
- Whether the graph records line ends.
- Any record for spans and diagnostics. The kernel's parser-closure row says that "source coordinates retain their contracts" (l.1321), but no record or table is named. This is the gap the H23 decision (spans in an address-keyed side table) has to fill; the norm does not fill it.
- The canonical printed spelling. The norm says the graph must reconstruct the source form (grammar §7.2.1) but does not fix one spelling.
- The precedence between the attached suffix and the compact operation for `A[*]B` (grammar §5.5 and §5.7 overlap).
- `==` as an operator.

## 6. What was not read

- Semantics §5.5 (declaration forms, l.317–390), §6.4 (Array operations, l.577–700) and most of §7 (calls, l.712–1067) except §7.4.
- Kernel §3.1–3.4 (the flat descriptor and call tables, l.377–520) and §6–§8 (interpreter, native code, codec, l.955–1240).
- Coding instruction §2.1 (block boundaries, l.498–532) and §3 onwards.
- The documents the designs cite but this report did not open: `EXPRESSION_ALGORITHM.md`, `BRACKET_SUBPARSER.ru.md`, `TENSOR_EXPRESSIONS.md`, `TERNARY_AND_SLICES.ru.md`, `TYPE_DECLARATION_FORMS.md`. The design rules are quoted from the designs, not from those documents.
- The code claims inside the designs (for example the line numbers of the current builder). They were not re-checked here; the report uses only their rules and decisions.

## 7. Notes for the stage-2 design

- The norm fixes the value record, the name table and the one-parser rule. It fixes the representation of every written form at the level of structure (Frame, group, segment, anonymous Structure, declaration), and it fixes the reconstructability of the written form.
- The norm leaves open the carriers of comments, marks, spans and diagnostics, and the storage of literal atoms. These are the stage-2 decisions the representation must name.
- The design contradictions C1 and C3 must be resolved before the port: C1 changes what `[ op]` means, and C3 changes what the names table holds. C2 is a spelling decision. C4 to C8 are design rules beyond the norm and need a decision each.

## 8. Sources read (anchors)

- [html/LMX_grammar.en.md](../../../../html/LMX_grammar.en.md): §1.1–1.4 (l.122–278), §2.1–2.8 (l.279–604), §3.1–3.7 (l.605–734), §4.1–4.2 (l.735–777), §5.1–5.7 (l.778–924), §6.1–6.3 (l.925–984), §7.1–7.4 (l.985–1062).
- [html/LMX_semantics.en.md](../../../../html/LMX_semantics.en.md): §0.2 and §0.4 (l.39–60), §2.1–2.2 (l.87–121), §3.1–3.5 (l.191–237), §4 and §4.1 (l.238–257), §5.5 example (l.358–362), §6.1 (l.398–412), §7.4 (l.839–990), §15.1.3 (l.2215), §15.12 (l.2757–2778).
- [docs/spec/L2_spec_en.md](../../../../docs/spec/L2_spec_en.md): §3 (l.244–300), §20 (l.1037–1041).
- [docs/spec/CORE.md](../../../../docs/spec/CORE.md): component table (l.144–148), §2.1 (l.321–348), §2.2 (l.354–384), §2.3 (l.385–419), §4.1 (l.538–546), walker paragraph (l.303–313).
- [docs/spec/kernel-implementation.en.md](../../../../docs/spec/kernel-implementation.en.md): §3.5 (l.832–856), §4 (l.857–873), §5.1 (l.876–920), closing paragraph (l.136–146), parser-closure row (l.1321).
- [docs/spec/L2_L3_CODING_INSTRUCTION.md](../../../../docs/spec/L2_L3_CODING_INSTRUCTION.md): §2 (l.434–446), line 297 (`cast`).
- [work_plan.md, 6 December clarification](../../../../work_plan.md#parser-semantic-closure-20261206) (l.207–240).
- Designs: [text-cycle](../../../../design/text-cycle/DESIGN-TEXT-CYCLE.md), [names-identity](../../../../design/names-identity/DESIGN-NAMES-IDENTITY.md), [square-subparser](../../../../design/square-subparser/DESIGN-SQUARE-SUBPARSER.md), [strings-delimiters](../../../../design/strings-delimiters/DESIGN-STRINGS-DELIMITERS.md), [grouping-rest](../../../../design/grouping-rest/DESIGN-GROUPING-REST.md), [cast-form](../../../../design/cast-form/DESIGN-CAST-FORM.md), [signature-constructors](../../../../design/signature-constructors/DESIGN-SIGNATURE-CONSTRUCTORS.md).

## 9. H24b: sections read now, the norm's answers, and the author's words on the silent points

Requested by the lead (Opus) after H24 was accepted. Read at HEAD `972f4dd13` (origin/main). Quotations are verbatim in the original language, with file and line or section. "Not found" means the search found no such statement. Nothing here decides a silent point; the lead decides from it.

### 9.1 What was read

- Semantics (`html/LMX_semantics.en.md`): §5.5 (l.317–366), §6.4 (l.577–700), §7 (l.712–1130, all of it, including 7.7.1), §15.3.3 (l.2538–2556).
- Kernel (`docs/spec/kernel-implementation.en.md`): §2.0 (l.153–183), §3.1–3.4 (l.377–831; l.761–781 not read), §3.5 (l.832–856), §6 (l.955–1172), §7 (l.1173–1216), §8 (l.1217–1238).
- Coding instruction (`docs/spec/L2_L3_CODING_INSTRUCTION.md`): §2.1 to the end (l.498–973). Several reads cut long lines at 300–600 characters; the quotations below come only from lines read in full.
- EXPRESSION_ALGORITHM (`docs/spec/EXPRESSION_ALGORITHM.md`): l.1–60, l.73–117 and l.182–189 (§1, §3–§4, §9). Not read: §5–§8 and §10 (l.118–181, l.190–197). The end of §2 (l.61–72) was seen only in truncated display; section 9 relies on none of it.
- BRACKET_SUBPARSER (`docs/spec/BRACKET_SUBPARSER.en.md`): §1–§7 (l.5–135). Not read: §8–§10 (l.142–218) and the Russian twin.
- TENSOR_EXPRESSIONS (`docs/spec/TENSOR_EXPRESSIONS.md`, Russian, 3211 lines): only §2.1 (l.78–100) and §5.1–5.2 (l.348–402). Not read: the rest, including §4 (operation profile) and §7 (matrix contracts).
- Also read: `docs/spec/TYPE_DECLARATION_FORMS.md` (l.110–117) and grammar §7.1 (`html/LMX_grammar.en.md` l.988–992).

### 9.2 Norm statements that answer or narrow the silent points

1. **Numbers in expressions.** Kernel §2.0, item 2 (l.173–178): "A value is stored directly in `value` for a variable initialized with a final primitive (`int: i 5`) and for a number." and "For a number in an expression the type tells how it is written in the text: `{typeDecimal value}` or `{typeHex value}`; it is not to be confused with a variable's type." TYPE_DECLARATION_FORMS.md l.114–115: "Its source descriptor records the spelling, such as typeDecimal or typeHex; the receiving place supplies its declared numeric type."
2. **Names.** Kernel §2.0, item 1 (l.168–172): "All names of the sources of an L3 Thread go into the «address -> name» table; brackets, commas and everything purely syntactic do not. Such a record needs a single TypeRef: `sizeof(value) = 0`; a variable without a value is written the same way."
3. **Printing.** Semantics §15.3.3 (l.2542): "The text preserves enough information to reconstruct the graph: field order, empty positions, shared references, cycles, names, typed values, every written method, Expressions and their square-bracket contents, comments, and group boundaries. Mix marks are placed at their defined source anchors. With no Mix marks, printing the graph completes the output. Formatting spaces and line breaks may differ, but literal/comment contents and mark attachments keep their meaning. Blank lines appear only at intended complete document-root boundaries." Kernel §8 (l.1219) gives a shorter list: "field order, null slots, shared links, cycles, names, parent relationships, typed contents/absence, written receiver records, and written groups." Comments, marks and spans are not named in that list.
4. **Names in the printed text.** Semantics §15.3.3 (l.2544): "Names are written so that `sys\fromLmx` restores their exact bytes."
5. **Read side.** Semantics §15.3.4 (l.2553): "`sys\fromLmx(text)` constructs a pure graph from LMX text. Ordinary source files, in-memory Message text and `toLmx` output use the same grammar rules." Kernel §8: "`sys\fromLmx` uses the common parser/builder, canonical strings, and link restoration."
6. **Comments.** Grammar §2.7 (l.533): "Comments remain in the retained graph for source printing." BRACKET_SUBPARSER §1 (l.20): "Nested calls, expressions and comments survive [serialization to LMX](LMX_semantics.en.md#source-codec)." No layout or carrier is stated.
7. **Spans.** BRACKET_SUBPARSER §1 (l.17): "The grouper receives the clean graph with spans and contexts." §3 (l.49): "Ordinary square-form graph, `nextPosition` after its closer and source span". Kernel closing row (l.1321): "source coordinates retain their contracts". No layout is stated anywhere.
8. **Mix.** Semantics §15.12 (l.2758–2760): "Mix attaches active marks and intervals to document positions. It is an overlay, so intervals can overlap without forming a second nested parse tree." Grammar §2.8.1 (l.563): "Each `{...}` form is parsed as a separate document." Kernel (l.144–145): "Mix is a separate document with a local root; a blank line there does not close the outer document or replace the Mix terminator." The word "anchor" is not defined in the grammar, the semantics, the kernel or the coding instruction (search found only uses). So "defined source anchors" (semantics l.2542) has no definition in these texts.
9. **Line ends.** Grammar §7.1 (l.990): "LF, CRLF and CR line endings are retained as written; a CRLF pair counts as one line ending and is not converted to LF." Kernel closing (l.142–143): "LF, CRLF, and standalone CR retain their original byte widths in diagnostics." The graph layout is not stated.
10. **Compact square forms.** BRACKET_SUBPARSER §2 (l.34): "The compact `[op …]` production takes recognition precedence." and "A spaced `[ op]` uses the same entry and retains ordinary group grammar." BRACKET_SUBPARSER §1 (l.9), the author's requirement, translated: "the compact form "[op", without spaces, must be a trigger for calling it." TENSOR_EXPRESSIONS §5.2: "Конфигурация — обычная структура. Различается отсутствие поля `axisRules` и наличие пустой структуры в этом поле." EXPRESSION_ALGORITHM §9: "Конфигурация `[op …]` — обычная Structure, а не строка для повторного разбора."
    This supports decision C1 (a space after `[` gives an ordinary group). It resolves the `A[*]B` overlap only in BRACKET §2 (compact takes precedence). The grammar html is not amended: §5.5 (l.864) still reads "A square region following an item forms an attached suffix."
11. **Declarations.** Semantics §5.5 (l.331): "Two distinct declarations of the same variable at one lexical level are an error when preparing DATA or processing CODE. Both records may be stored in the graph." Kernel §3.1.1 (l.443–445): "A computed declaration `int: x getValue()` is the Structure `int`: the path `@D\int` addresses the declaration record and does not execute getValue." Kernel §3.2 (l.509–530): "A terminal `int: x 10` inside S is an int record with value 10; S's slot points at the value and its address-to-name row names x. It is not a receiver Frame with an extra int child."
12. **Repeated content.** Semantics §7.1 (l.724): "The pure graph may retain any repeated Structures and literals, including named fields of different kinds." Kernel §6.4 (l.1081): "The pure graph retains all repeated Structures and literals."

### 9.3 The author's words, by silent point

Blog paths are relative to `LMX_blog/`. Section names are the headings above the quotation.

**(a) Literal atoms: numbers and quoted strings.**
- `2026-11-30-data-and-assignment.md:97` (section "## Типы листьев"): "вообще простое тупое правила: ВСЕ вообще имена и числа уходят в таблицу address->name, кроме скобок, запятых и всего чисто синтаксического. Значение прямо в value {type value} хрянится только для инициализированных конечным примитивом переменных. Третий вид {type value} это сами LMX структуры (всех видов в том числе кастомные и массивы), тут value -- указатель на эту структуру. БОЛЬШЕ НИЧЕГО НЕТ"
- Same file, `:93`: "То есть value записывать в случае константных атомов выражения аресом а не прямым значением и переиспользовать из той же таблицы address->name, а type это адрес общего дескриптор типа"
- Same file, `:133` (section "## Числа в выражениях"): "Сделайте так для чисел -- кладите их в {typeDecimal value} (или typeHex value)"
- Same file, `:135`: "только не путать с {int value} {long value} первое это КАК написано число втексте а второе -- какой тип переменной объявлен ресивером"
- Same file, `:137`: "хранить информацию о том как написали объявление типа _не надо_, мы не сохраняем форматирование. Для чисел в expression можно дешево сохранить -- там можно сделать"
- `2026-12-01-lmx-revision.md:52` (item "8."): "И числа надо как-то хранить потому что это просто цифры возможно {Decimal value} {Hex value} так как это форма записи числа и не факт что легко свести к примитивному типу , а expression это структура."
- Inside the author's words: `:97` puts numbers in the address→name table; `:133`, `:137` and `2026-12-01…:52` put them in `{typeDecimal value}` / `{typeHex value}` with the value inline. The norm (kernel §2.0, item 2) follows the second group; its item 1 names only names for the table.
- Quoted strings: `2026-12-04-structural-close-and-expression.md:47` (section "## Длина ограничителей и отдельные обычные строки"): "Нет никаких тройных кавычек, есть 3-80, соединение обычных одинарных строк происходит только потребителем то есть str := "должен" "стоять" "пробел" ",не как в Си"". `:51`: "Причем кроме двойны N = 3 ... 80 есть еще и одинарные N = 3 ... 80". `:57` (section "## Начало строки и произвольные символы"): "единственный способ написать цельную строку которая начинается с той же последовательности что один из ограничителей -- использовать другой ограничитель".
- Where the bytes of a quoted string atom are stored: **not found**.
- Scope of the "как есть" statement, `2026-12-04-structural-close-and-expression.md:41` (section "Позднейшее уточнение области сравнения"): "внутри строк все "как есть", остальное отнюдь не так, к примеру нет никакого экранирования обратного слэша и все действительно пишется "как есть" используя любой способ ввода". The text names Python only for indentation and does not say whether the statement covers ordinary quotes (which keep C99 escapes, grammar §1.4.1) or only the raw forms (grammar §1.4.2–1.4.3). **Scope not stated.**
- Constant atoms: `2026-11-30-data-and-assignment.md:93` (above). The norm: **not found** ("constant atom" and "константн" have no hit in the norms read).

**(b) Name atoms.**
- `2026-11-30-data-and-assignment.md:101` (after the plain-text label at l.99, "Уточнения автора к таблице имён, там же."): "address->name разумеется переиспользует один и тот же одинаковый name всегда". `:103`: "То есть address в данном случае _НЕ ЛЕЖИТ В TYPE_, address это адрес самого слота в storage! type -- адрес общего дескриптора типа (дескриптор на LMX)"
- `2026-11-29-lexical-name-visibility.md:9` (section "О разрешении ссылки-атома"): "чистый граф позволяет непосредственные ссылки-атомы только по лексическому дереву назад и вверх. То есть этим не парсер занимается, а транслятор- интерпретатор. Но проверяет."
- `2026-12-02-structures-are-data.md:50–51`: "То есть отсылка назад и вверх (область видимости) и логика переходов по узлам "\" это грамматика, но в грамматике не запрещены неизвестные атомы"
- `2026-12-01-lmx-revision.md:62` (item "5)"): "Lmx это атом в чистом графе, он может ссылаться назад и вверх (обычная видимость), ведет себя как и раньше "ссылка"." and "То есть у такой ссылки свой type "lmx" {lmx LMX_pointer}. Это _не считаем указателем_."
- `2026-12-03-expression-grouping.md:51` (section "## Ссылка-атом в объявлении…"): "Ссылка-атом \_в объявлении\_ структуры -- это правильно так как это и есть группа а не указатель"

**(c) Mix marks.**
- `2026-12-04-structural-close-and-expression.md:21` (section "О форме `{end: blue}`:"): "в данном случае это одиночный end, документ из "end: blue", парсер будет такие одиночные формы "end: blue" обрабатывать отдельно и они потом будут семантически соединяться уже в MIX"
- `2026-12-06-parser-and-semantic-completion.md:20`: "Для того чтобы парсер не выделял return и "end" в специальные слова (последнее нужно будет для MIX)."
- `2026-11-29-lexical-name-visibility.md:23` (section "## Чистый граф и вывод"): "Форматирование исходного текста не сохраняется однако смысл сохранется ПОЛНОСТЬЮ"
- The lead's quotation "при toLmx P0 расставляет свои {#MIX}… поэтому там якоря используются": **not found** (the strings "расставляет свои" and "якоря используются" have 0 hits in the blog). The nearest text is unmarked text of the blog entry (no '>' quote mark, so not an author quotation) at `2026-11-29-lexical-name-visibility.md:25`: "`toLmx` выводит полный граф. P0 накладывает разметку `{#MIX}` по якорям при наличии меток."

**(d) Comments.**
- Author words on how comments are stored or positioned: **not found**.
- The only comment the author wrote inside an example, `2026-11-30-data-and-assignment.md:63`: "#это в графе структура по полной программе, причем называется она не "i" а "int" и ведет до конца" — it is about a declaration with a computed initializer, which is a Structure named "int"; it is not about comments.
- Unmarked text of the blog entry (no '>' quote mark, so not an author quotation), `2026-11-29-lexical-name-visibility.md:21`: "Граф сохраняет написанные ресиверы, Expression, содержимое квадратных скобок и комментарии."
- Coder decisions on comments are in `q/coder-self-answers-20261204.md` (К10, l.245–259). They are the coder's, not the author's.

**(e) Line ends and blank lines.**
- `2026-12-03-grammar-graph-methods.md:19` (section "## Разделитель в примере harvest"): "1) я допустил ошибку, именно в этом месте нужен "---" а не пустая строка"
- `2026-12-03-expression-grouping.md:35` (section "## Корень документа и границы Expression"): "У нас нет никаких исключений ни для какого корня (кроме правила пустой строки)."
- `2026-12-06-parser-and-semantic-completion.md:20`: "парсер не должен ожидать закрытия блоков (то есть правила как в Pyhton), закрытия блоков по прежним правилам ожидает уже проверщик семантики."
- `2026-12-07-close-levels-with-blank-line.md:17–18`: "лучше всего в таких случаях закрывать уровни пустой строкой и только если это какой-то сложный внутренний" and "вариант -- закрывать "---" или "end:""
- `2026-12-07-close-levels-with-blank-line.md:20`: "отсутствие закрытия одного уровня старый парсер пропускает -- все подряд закрывать не надо"
- `2026-12-04-structural-close-and-expression.md:37` (section "## Содержимое текста в кавычках"): "Начинается такая строка как обычно, но внутри никаких уровней нет -- поведение как в Python, но в отличие от Python допустимы все символы (и >3 = N-1)"
- Physical line endings (CRLF, LF, CR) as author words: **not found**. Only coder notes: `q/coder-self-answers-20261205.md:627, 639–640`.

**(f) Spans.** Author words: **not found**. The searches for спан, смещени, offset, координат, позици, столбец and column returned only the writer's or the coder's text, or unrelated hits.

**(g) Overlap of 5.5 and 5.7 for `A[*]B`.** Author words: **not found**. The author's words on square forms: `2026-12-04-structural-close-and-expression.md:25` (section "## Четыре формы Expression"): "в семантике LMX первые три формы абсолютно равноценны в выражении -- задают группировку, квадратные скобки хранят операции над массивами, но в том же структурном LMX виде, фрактально с возможностью использовать все остальные формы прямо внутри квадратных скобок." and `2026-12-06-square-brackets-one-parse.md:12`: "Встречаете квадратные скобки -- разбор один, без контекста, только после полного разбора делается сверка с контекстом..." The coder's measurement, not the author's: `q/coder-self-answers-20261204.md:234`.

### 9.4 Points answered, and points still silent (norm only; the lead decides)

Answered or narrowed by the norm (section 9.2):
- Numbers in expressions: an inline value with `{typeDecimal value}` or `{typeHex value}` (kernel §2.0, item 2).
- The address→name table holds names (kernel §2.0, item 1); numbers are not named there.
- Printing: comments and Mix marks are printed; blank lines only at root boundaries (semantics §15.3.3).
- Spans exist in the clean graph (BRACKET §1, l.17); the layout is unstated.
- Compact square configuration: an ordinary Structure, with `axisRules` present or absent (BRACKET §6; TENSOR §5.2; EXPRESSION_ALGORITHM §9).
- `A [ * ] B`: an ordinary group (BRACKET §2, l.34). This supports C1.
- `A[*]B`: compact precedence in BRACKET §2. The grammar html is not amended.

Still silent in the norm:
- The layout of comments, Mix marks and spans (as records or in tables), and the meaning of "defined source anchors" (the word is defined in none of the texts searched).
- The storage of quoted string atoms; and the scope of the "как есть" statement in `2026-12-04…:41` against grammar §1.4.1 (escapes in ordinary quotes).
- Constant atoms (`2026-11-30…:93`): no norm statement found.
- Whether a `---` fence leaves a record, and whether line ends are in the graph (grammar §7.1 says "retained as written"; the kernel says "original byte widths in diagnostics").

### 9.5 Conflicts inside the norm and the author's words (for decision)

1. **Blank line level.** Grammar §2.6.4 (l.508): "For block completion, it is equivalent to a `---` fence at level 0." Coding instruction §2.1 (l.506–507): "corresponding to the conceptual `-1` boundary where a source `---` cannot itself be written." Kernel closing (l.139): "at virtual level −1." The author, 7 December (`2026-12-07-close-levels-with-blank-line.md:17–18`): levels are closed with an empty line, or with "---" or "end:".
2. **Serialization lists.** Kernel §8 (l.1219) does not name comments, marks or spans; semantics §15.3.3 (l.2542) names comments and Mix anchors.
3. **Numbers.** The author's `2026-11-30-data-and-assignment.md:97` (numbers in the table) against `:133`, `:137` and kernel §2.0, item 2 (numbers inline).
4. **Square forms.** Grammar §5.5 (l.864, suffix) and §5.7 (l.906–908) overlap for `A[*]B`. BRACKET §2 (l.34) decides for the compact form; the grammar is not amended.

### 9.6 The lead's wordings, checked

- "весь чистый граф это структуры кроме конечных листьев {type value}": the author's own words are "ВЕСЬ ЧИСТЫЙ ГРАФ ЭТО СТРУКТУРЫ КРОМЕ конечных ЛИСТЬЕВ {type <value>}" (`2026-11-30-data-and-assignment.md:65`, section "## Чистый граф: Structure и конечные листья"). The content is the same; the case and "<value>" differ.
- "при toLmx P0 расставляет свои {#MIX}… поэтому там якоря используются": **not found**. See 9.3(c).
