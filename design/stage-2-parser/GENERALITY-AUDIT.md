# Generality audit of the P0 parser against the data grammar

Status: audit only. No code is changed by this document. Read on the working tree at HEAD `ea410d13f`
(the uncommitted P1 files do not touch the parser). Rule basis: the author's square-meaning decision of 8 December 2026
(`LMX_blog/2026-12-08-square-meaning-at-compile.md`): the parser needs only the name `[`; what a square means is decided
by semantic analysis at compilation or interpretation, from the graph. Task basis: Opus, 8 December 2026, after the
author's order that the parser be written for any data, without crutches "so the language is expected".

Scope read in full: `kernel/parser.lm2` (2025 lines), `kernel/fields.lm2` (1295), the character and scan functions the
parser calls in `kernel/scan.lm2`, `kernel/text.lm2`, `kernel/literal.lm2`. Other modules the parser calls are listed in
section 5 with the call lines; their bodies are not audited here.

**Current boundary, 14 Dec.** A leading `\` denotes the lexical scope, for example `\field`; `@\`
addresses that scope. A complete path is one Structure with head `\`, and its parts adjoin without spaces.
An occurrence is written `S\(i)field` and preserves the full written form and expression. Prefix `@` takes an
address; postfix `@` dereferences. The previous `node\` and `up.` spellings no longer denote lexical scope.
Families are written `sys.*`, `math.*`, `c.*` and `py.*`; a trailing dot alone does not name a family, while
complete service names such as `sys.operators` retain their spelling. The dated evidence below describes its
original snapshots, not acceptance of the current rule. See [the current rules](../../lmx-dev/redesign/astra/01-LMX-rules.ru.md)
and [SIGNS](SIGNS.md#c9-точка).

## 1. Criteria

- **Data grammar (K, keep).** Reads text into structure without knowing what a word or sign means: whitespace and line
  levels, separators, fences, comments, marks, quoted forms, number spelling, the structural signs `: # { } ( ) [ ] , ;`,
  and the form of a Frame or a Structure.
- **PL expectation (C, candidate to remove).** The parser knows a meaning: an operator set, operator arity or depth, a
  system TYPE or C spelling, a gateway (`c.`, `py.`), a conditional's pairing, the index, slice, prefix or extent of a
  square, an attachment that depends on operations, or it resolves any of these while reading. The destination is named
  per item: semantic analysis at compilation or interpretation (author, 8 December), the expression grouper (grammar 21),
  the C profile (grammar 6, 23) or the TYPE and admission stage.
- **Doc (D).** A stale comment or a citation that does not match the grammar.

The minimal input column names the smallest source whose reading changes if the rule is removed or moved.

## 2. Findings

Paths in the tables are relative to `lmx-dev/kernel-draft/` (`kernel/`, `tests/`), except paths that start with
`lmx-dev/`, `provenance/` or `design/`.

### A. Squares and brackets (the 8 December rule)

| ID | Where | What it does | Grammar claim | Judgement | Minimal input that changes |
| --- | --- | --- | --- | --- | --- |
| A1 | parser.lm2:43-45 `graph:` | Reads with `resolve = 1`: every square is resolved by the builder while the source is read. | 28 (semantic analysis resolves the operation, from the graph) | C: move to semantic analysis | `a[i]` read by `graph` and by `parse` give different trees |
| A2 | fields.lm2:911-921 | With `resolve`, each square calls `Builder\document_square_below\resolve`, and `call_count` is reset from the square's mark. | 28 | C | `f(a)[i]` in graph mode |
| A3 | fields.lm2:508-549 `squared` | Classifies `[...]` as a prefix (a base follows), an index of the piece before, or a path step after `\`, and gives it a Builder place: standalone, extent, suffix, head_suffix or step (533-546). | 14 (index suffix), 22 (prefix heads), 28 | C | `a[i]` (suffix) against `[3]int: x` (extent) against `p\[i]f` (step) |
| A4 | fields.lm2:225 | `[` right after `)` is attached, not a square field, so `f(x)[i]` and `f(x) [i]` read differently. | 28; 2026-12-08 (7220d6611, 842e2652a; Opus, 8 Dec): a square glued after a word is the Structure `word[`; a square glued after a closing bracket belongs to the item before it; the earlier claim that `a[i]` and `a [i]` are the same is withdrawn | C | `f(x)[i]` against `f(x) [i]` |
| A5 | fields.lm2:933-938, 951-952, 973 | Attachment of a run's first piece and of joined pieces is decided by `Builder\document_field_to_int\operation`, also outside graph mode. | 22, 28 | C | `f(x)[i]` read without `resolve` |
| A6 | scan.lm2:1535 | After a closed part, `@`, `[`, a backtick, a word start or `colon\ends_head` continue the same expression. | 22, 28 | C (with A4) | `(a)x` against `(a) x` |
| A7 | scan.lm2:1690-1712 `head_base` | Splits a head at its last depth-operator byte and at a square prefix (`[](2)int`). | 22, 27, 31 | C | `[](2)int: x` against `int: x` |
| A8 | parser.lm2:564-587 `type` | Adjacent squares become the axes of one Array; a run of `@` becomes pointers; the TYPE is built at read time. | 22, 29, 31 | C: TYPE shape at compile; keep the word reading (B2) | `[][]int: arr` against `[]int: arr` |
| A9 | parser.lm2:642-681 `array`, `extent` | An extent is empty (absent size) or one integer literal, not floating (679); the literal is converted by `Types\arena_type_record_negate\exact` (681) at read time. | 14, 29, 31 | C | `[1.5]int: x` is refused at read; `[3]int: x` is accepted |
| A10 | parser.lm2:594-600 `base` | A head word becomes a system TYPE at read time through `Types\arena_spelling\system` (600). | 27, 2 | C: TYPE names are semantic | `int: x 5` against `foo: x 5` |
| A11 | parser.lm2:707-737 `record` | A Frame whose head is a TYPE and whose body has 1 to 3 fields (name, literal, negative literal, extent) becomes a declaration record through Admission (726-737). | 2, 22 | C: declaration meaning at compile | `int: x -5` against `foo: x -5` |
| A12 | parser.lm2:634-640 `square` in head | `Admission\arena_value_name\square` detects a square part of a head; only the name `[` is needed, the rest is A3 and A8. | 2026-12-08 (name `[` is all the parser needs) | K for the name test; C for its use | (name test only) |

### B. Pointers and `void`

| ID | Where | What it does | Grammar claim | Judgement | Minimal input that changes |
| --- | --- | --- | --- | --- | --- |
| B1 | parser.lm2:622-632 `pointers` | Canonicalises `void` with a bare pointer count (`Literal\arena_spelled\system("void")`, 626). | 27, 30 | C: a C spelling in the parser | `@void: p` against `@int: p` |
| B2 | parser.lm2:602-615 `word_to_size_t.ats` | Counts the `@` of a word made of `@` alone. | 27, 30 | K (reading `@` as a word) | `@@int: p` |
| B3 | fields.lm2:474-484 | `@` runs keep a prefix chain over the atoms. | 27, 30 | C (the chain shape, with A3) | `@` then `(2)` then a base |

### C. Operators, expressions and their signs

| ID | Where | What it does | Grammar claim | Judgement | Minimal input that changes |
| --- | --- | --- | --- | --- | --- |
| C1 | fields.lm2:260-340 `separator`, `comma_part` | A part between commas that holds an operator sign becomes a group at read time. | 11 (a comma separates fields), 13 (no hidden grouping), 21 | C: the expression grouper | `f(a, -b)` (two actuals) against `f(a, b)` |
| C2 | fields.lm2:1204-1225 `operator_sign` | The operator-sign test: depth operator bytes plus `? . @ \ :`. | 21 | C | `f(a, +b)` |
| C3 | scan.lm2:27-28 `is_depth_operator_byte` | The byte set `+ - * / % = ! < > & \| ^ ~`; used at fields.lm2:419, 1225, scan.lm2:422, 1705, and in `head_base` (1706-1708). | 21 (depth, arity) | C (`-` and `*` are also fence or literal signs; those stay K) | `f+(x)` against `f(x)` |
| C4 | fields.lm2:377-392 `parenthesis`, 414-422 `head` | Colon head `(f): v` and `f: v` against call `f(x)`; no call is formed after a depth operator byte (419). | 10 (compact, short and vertical forms) | K for the call and colon forms; C for the operator exception at 419 | `f(x)` against `f: x` against `+(x)` |
| C5 | fields.lm2:390, 415, 424-425 | `:=` and `::` are tokens, so `:` followed by `=` or `:` is not a colon head. | 2 (`:=` meaning is defined after P0), 21 | K (token rule stated by the grammar) | `x := 1` (atom) against `x: 1` (Frame) |
| C6 | fields.lm2:409-413; scan.lm2:406-409 `dot_operator_at` | The sign `.:` is an atom whatever follows it. | 21 | C (operator sign in the parser) | `.: x` |
| C7 | fields.lm2:365-375 `dot`; scan.lm2:412-422 `dot_boundary_at` | `.(E)` is a depth Frame read to its `)` (kind depth); a dot before `(`, a name, a backtick, `::` or an operator ends a piece. | 4, 14, 15 (an immediate `.(` is an operator or function modifier) | C (the modifier is an operator form) | `x.(y)` against `x (y)` |
| C8 | fields.lm2:902-910 | `.(E)` is a Frame headed by `.` that attaches to nothing; the comment cites "grammar 5.6" (see D3). | 4, 14, 15 | C | `x .(y) z` |
| C9 | scan.lm2:17-18 `is_word_byte` | A `.` is a word byte, so `c.x` and `py.x` are one word, and `.` is also the level and modifier sign. | 23 (gateways), 16 (dotted delimiters) | C for the dot in words | `c.x` (one word) against `c .x` (dot boundary) |
| C10 | parser.lm2:848-853 | The stream interns `?`, `:`, `[`, `#`, `.` and `{` as names; `?` and `.` are expression signs. | 16, 28 | K for the structural signs; C for `?` and `.` | (structure) |
| C11 | fields.lm2:1085-1102 `pending` | Counts open `?` minus answering `:` in a level. | 28 | C | `a ? b` at the end of a level |
| C12 | fields.lm2:1104-1152 `conditionals` | Pair rule for `?` and `:` with five faults: empty else arm, question without condition, empty then arm, colon without else arm, question without its colon. | 28 | C | `a ? b` (fault) against `a ? b : c` |
| C13 | parser.lm2:1292-1294; 1106; fields.lm2:1155 | The first conditional fault waits until the whole source is read (`late_code`), and a string mark gives no tree where it stands. | 28, 2.8.3 | C | `a ? b` as the last line of the source |
| C14 | fields.lm2:270-271, 1139-1140 | A `;` after an open conditional question, or an empty else arm before a separator, is fault 6. | 28, 11 | C | `a ? b; c : d` |
| C15 | fields.lm2:314-315, 591-592 | The `?` fields are counted by name in groups and marks. | 28 | C (part of C11-C12) | as C12 |

### D. Words and names

| ID | Where | What it does | Grammar claim | Judgement | Minimal input that changes |
| --- | --- | --- | --- | --- | --- |
| D1 | parser.lm2 and fields.lm2 as a whole | No quoted comparison with `return`, `end`, `until`, `if`, `else`, `cast`, `sizeof`, `c.`, `py.` anywhere in `kernel/*.lm2` (grep). The P0 treats them as ordinary words. | 17 (a written `end: head` is an ordinary Frame) | K (negative finding; consistent with 17) | `end: x` and `return: x` read alike |
| D2 | parser.lm2:689-705 `declared_name` | An identifier: `Scan\character\is_bare_identifier_start` and `_rest` (698, 702); an exact token starting with a backtick is accepted without a check (696-697). | 5 | K | `` `a b` `` accepted; `a b` is two words |
| D3 | fields.lm2:1196-1203 `word` | An atom is a word when its first byte is a word-start byte or a backtick. | 5 | K | `x1` against `1x` |

### E. Numbers and literals

| ID | Where | What it does | Grammar claim | Judgement | Minimal input that changes |
| --- | --- | --- | --- | --- | --- |
| E1 | parser.lm2:418-426; scan.lm2:424-425 `number_at` | A word whose first byte is a digit, or `.` then a digit, is a number, never a head. | 4, 5.5.1 | K | `1x` |
| E2 | literal.lm2:4-23 | Spelling: decimal, octal and hex by `0x`; floating by `.`, `e`/`E`, or `p`/`P` for hex. | 4 (ANSI C/C99 spelling) | K (family and base) | `0x1p3` against `0x13` |
| E3 | literal.lm2:48-76, 92-125 | Integer suffixes `u`, `l`, `ll` choose one of `int uint long ulong longlong ulonglong` by radix and magnitude (table at 72); floating suffixes `f` and `l` choose `float` or `ldouble`. | 4 (C99 suffixes); the choice of C TYPE is the profile | C for the TYPE choice; K for the spelling | `5u` against `5`; `1.0f` |
| E4 | literal.lm2:141-174, 277-318; parser.lm2:152-154, 418-422 | `L'x'` and `L"..."` wide forms; `wchar_t` units with UTF-16 surrogate pairs when `sizeof(wchar_t) = 2`. | 6 ("wide forms follow the selected C profile") | C (profile) | `L"a"` against `"a"` |
| E5 | parser.lm2:126-158, 418-419; fields.lm2 quote rules | Quote marks `"`, `'` and `=` with fences of three or more (series); the block text rule. | 6, 7, 8 | K | `'''x'''` |
| E6 | parser.lm2:172-218, 268-291, 1002-1029 | Braces inside strings start marks; the mark field is named `{N}` by the number of characters before it (UTF-8 lead bytes, 235). | 8 | K | `"ab{x}"` |
| E7 | parser.lm2:986-999 `forgive` | A failure inside a string mark gives no tree and no diagnostic; the stream holding the string goes on. | 8 (2.8.3) | K if it is the author's rule; it hides errors, so verify the sentence | a fault inside `{...}` of a string |

### F. Forms, structure and layout (data grammar)

| ID | Where | What it does | Grammar claim | Judgement | Minimal input that changes |
| --- | --- | --- | --- | --- | --- |
| F1 | parser.lm2:1139-1144, 1152-1165, 1211, 1260-1268 | A line starting with `*` or `=` opens a raw comment or a block text fence; the fence length is 3 to 80. | 8, 9, 16 | K | `=== x ===` |
| F2 | parser.lm2:113-118; fields.lm2:203-206, 233-259; scan.lm2:395-398 | `#` comment and disable forms; the Mix-end test at parser.lm2:118. | 9 (2.7), 19 | K | `#name` against `# text` |
| F3 | fields.lm2:352-357; parser.lm2:1174-1181, 1614-1624 | `{...}` Mix marks become Structures named `{`; marks after `---` join the marks before it. | 19, 16 | K | `{a}` on its own line |
| F4 | fields.lm2:208-216, 358-364 | A headless group after a short form. | 10 | K | `f: a; b` |
| F5 | fields.lm2:1164-1190; parser.lm2:1273-1282 | `;` segments are grouped into Structures; a blank line closes every level and bounds the segments. | 11, 15 | K | `a; b` against `a` and a blank line |
| F6 | fields.lm2:278-288; parser.lm2:452-455 | Positional skip: an empty field between separators; `{uninit:@}` as an absent actual. | 11, 18 | K | `f(a,,b)` |
| F7 | parser.lm2:1472-1480 | UTF-8 BOM skipped at the start; spaces after an opening `(`, `[` or `{` are no indentation. | 3, 14 | K | a BOM; `( a` on a new line |
| F8 | parser.lm2:1511-1525, 1596-1609, 1611-1613, 1407-1441, 1438 | Level dots, dot-only delimiter lines, indent columns and unindent errors. | 15, 16 | K | `..` lines |
| F9 | parser.lm2:1786-1800, 1842-1860 | A Frame with a tail takes its later lines as one Structure; soft and hard levels. | 10, 15 | K | `f: a` then an indented line |
| F10 | fields.lm2:551-567 `ended`; 689-779 `bounded`, `returned`, `headed` | Unmatched `)`, `]`, `}` faults; bounded forms and their call and colon bodies; disabled heads. | 14, 10, 9 | K | `a)` |
| F11 | parser.lm2:779-798 | Stream constants `step`, `phase`, `event`, `form` (`source`, `group`, `mix`). | (internal) | K | (internal) |
| F12 | fields.lm2:452-507 | Compact pieces: counted `(N)` and `[` as compact parts. | 10, 27 | K for the form; C for the prefix shape (B3, A3) | `f(2)x` |

### G. Callers outside P0 (dependencies to note)

These calls make the parser depend on semantic and admission code during reading. They are part of the C items above.
parser.lm2:43-45 and fields.lm2:896, 907, 911-921, 952, 973 (`Builder`); parser.lm2:600, 626 (`Types`, `Literal`
system spellings); parser.lm2:640, 723-737 (`Admission`); parser.lm2:661, 681 (`Types` axes and `exact`);
fields.lm2:533-546 (`Builder` places); literal.lm2 (number and string records); scan.lm2 (every token rule).

### H. Documents and comments that are stale (D)

- D1 fields.lm2:3-8 (header): "what it means the builder of the clean graph decides" is superseded by 8 December
  (semantic analysis at compilation or interpretation).
- D2 fields.lm2:36, 1014, 1255: the comments say `%` (a `%` block, the `%` of a disabled Frame). The code and the
  grammar use `#` and the fences `===`, `***`.
- D3 fields.lm2:902: "grammar 5.6" does not exist in the grammar numbering (`provenance/grammar.json`). The `.(` rule is
  section 4, 14 and 15.
- D4 scan.lm2:3-4 and 91: "grammar 1.2-1.4 and 3.2" and "grammar, foreign_head" do not match the grammar sections (1 is
  the scope; tokens are 4 to 6; gateways are 23).
- D5 parser.lm2:43: "each square resolved (Builder)" is superseded by 8 December.
- D6 grammar section 14 (`bounded`) still says `target[index]` in VALUE or PLACE is an index suffix, and section 22
  describes `[](3)` as TYPE with the square read as rank. Both conflict with 8 December and are in the sweep.

## 3. Identifier characters: where they are decided today (Opus item)

Today's allowed sets, with the users of each.

| ID | Where | Set | Users |
| --- | --- | --- | --- |
| I1 | provenance/grammar.json section 5 | Spec: a portable bare identifier is `[A-Za-z_][A-Za-z0-9_]*`; exact tokens are delimited by backticks; admitted names keep their original Unicode form. | Specification only |
| I2 | kernel/scan.lm2:10-11 `is_bare_identifier_start` | `[A-Za-z_]` | parser.lm2:698; scan.lm2:146; tests/lexer.lm2:163 |
| I3 | kernel/scan.lm2:12-13 `is_bare_identifier_rest` | `[A-Za-z0-9_]` | parser.lm2:702; scan.lm2:148, 504; tests/lexer.lm2:164 |
| I4 | kernel/scan.lm2:17-18 `is_word_byte` | every byte `>= 128`, the `.`, and I3 | scan.lm2:21, 25 |
| I5 | kernel/scan.lm2:20-21 `is_word_start_byte` | I4 without `.` and without a digit | fields.lm2:1203 (atoms); scan.lm2:420, 432, 1535 |
| I6 | kernel/scan.lm2:24-25 `byte_ends_operand` | I4 without `.`, plus backtick, `)`, `]` | fields.lm2:613 (path step join) |
| I7 | kernel/scan.lm2:27-28 `is_depth_operator_byte` | `+ - * / % = ! < > & \| ^ ~` (operator bytes, not identifier bytes; they bound words) | fields.lm2:419, 1225; scan.lm2:422, 1705; `head_base` |
| I8 | kernel/parser.lm2:696 | backtick: an exact token starts a name without a check | parser.lm2:696; fields.lm2:1203 |
| I9 | kernel/text.lm2:9-19 | structural bytes: space, tab; `\n`, `\r`; `,`, `;`; quoted boundary adds `( ) #` | parser and fields in every separator and boundary test |
| I10 | lmx-dev/bootstrap/syntax.py:225, 241, 250-258 | Python translator: `isalnum`, `isalpha` (Unicode) and the door regex `(?:c\|py)\.[A-Za-z_][A-Za-z_0-9]*(?:(?:\.\|->)...)*` | the translator's lexer only |
| I11 | lmx-dev/bootstrap/model.py:489, 649, 662 | C names: `c\.[A-Za-z_][A-Za-z_0-9]*` for a C TYPE; C99 identifier and keyword check for C TLS and C names | the translator |
| I12 | lmx-dev/bootstrap/catalogue.py:62 | path words `[A-Za-z_][A-Za-z0-9_.\\]*` (dots and backslash) | the catalogue tools |
| I13 | tests/lexer.lm2:163-164 | checks the classes I2 and I3 as bit flags | LexerCheck |

Two differences need a decision: the kernel accepts every byte `>= 128` and the dot inside a word (I4), while the spec's
portable bare identifier is ASCII only (I1); and the Python translator uses Unicode `isalpha` and `isalnum` (I10), which
differs from the kernel's ASCII classes (I2, I3).

### What the parser would need to own a forbidden set

A forbidden set is the structural characters of the data grammar only. From the code, these are the bytes the parser
treats as structure, and a bare word must not contain them:

- space, tab, `\n`, `\r` (I9);
- `,` and `;` (separators, I9);
- `(` `)` `[` `]` `{` `}` (brackets and marks);
- `#` (comment and disable; not a word byte today);
- `` ` `` (opens an exact token);
- `"` `'` `=` (quotes and fences), `*` and `-` (raw fences and dash fences, and a literal minus);
- `:` (colon heads);
- `.` (level dots and the modifier `.(`), if it stays structural;
- `\` (path), `@` (pointer prefix), `?` (conditional), if the grammar keeps them structural.

Operator bytes (I7) are not structural and would leave the parser's set. The design choice for stage 6 is between an
allowed set (ASCII portable, as in I1) and a forbidden set (every byte not structural, which admits `>= 128` and makes
the portable form a separate rule). The forbidden set alone does not say which bare words are portable; that needs a
decision from the author.

## 4. Counts

The 52 finding rows of section 2 (A to F) come to: 27 candidates (C), 21 keep (K), and 4 split rows whose Judgement
cell gives K for one part and C for the other (A12, C4, C10, F12). The 6 doc items are in section 2.H.

The candidates are the squares (A1-A11, all of them), the operators and conditionals (C1-C3, C6-C9, C11-C15), the
pointer and void spellings (B1, B3), and the number and wide-form profile (E3, E4). The squares move wholesale to semantic
analysis, as the author's 8 December rule states. The parser then keeps only the name `[` (A12) and the form of the
bracket (F10).

## 5. Callers of other modules (not audited here)

- `kernel/builder.lm2`: `document_square_below\resolve` (27-32), `document_field_to_int\operation` (182), `document_value\call_made` (448).
- `kernel/admission.lm2`: `arena_value_name\square` (398), `minus` (393), `number` (33, 373), `arena_type_literal_negate\record`, `arena_type_square\elements`.
- `kernel/types.lm2`: `arena_spelling\system`, `arena_element_axes\intern`, `arena_type_record_negate\exact`, `arena_item\pointer`.
- `kernel/literal.lm2`: number, character and string records (`arena_text_count\number`, `string`, `character`).

## 6. Open points for the lead

1. The grammar sections 14 and 22 must be changed (D6) before the parser can be written without the square rules.
2. Decide the bare-word set (section 3, the choice between allowed and forbidden sets; ASCII or Unicode).
3. `.` inside words (C9) conflicts with the level dot and the modifier `.(` (C7); the door names `c.` and `py.` are a
   gateway matter (grammar 23) and could move out of the word rule.
4. Expression grouping (C1-C3, C6-C8) and conditionals (C11-C15) are candidates for the expression stage, not the parser.


## 7. Decisions of Opus, 8 December 2026 (the five open groups)

Recorded by Opus, 8 Dec, after the check of commit 268315b81 (the P1 table in `design/stage-2-parser/ACCEPTANCE.md`). Each group names the items it decides. The code changes are Sonnet's unless stated.

1. **Prefix role of squares and `@` runs (A3, B3, F12): kept.** The role is a grammar form: the composite-head glue of grammar 4.1 to 4.2 and the author's «[] повторяют поведение @ везде». `type_base_follows` is lexical (it checks only that `[`, `(`, a backtick or a word start follows); Sonnet renames it to `base_follows`, because the parser names no TYPE.
2. **Attachment (A4, A6).** A4's claim «a[i] and a [i] are the same» is outdated and withdrawn. The author reversed it on 8 Dec (7220d6611): a square glued after a word is the Structure `word[`. A square glued after a closing bracket belongs to the item before it (842e2652a, the author, 8 Dec): `m[i][j]` gives `m[` with `i`, then `][` with `j`; `f(a)[i]` gives the Frame `f`, then `)[` with `i`; `m[i] [j]` ends with a free `[`. A6 (`@(N)(Model): q`, a bounded base joining the head before a colon) is grammar 4.1, «a composite head can also have a bounded base»: kept.
3. **Operator bytes before heads and calls (A7, C3, C4, I7).** The behaviour is kept. Grammar 3.2 to 3.3: a group after a sign keeps its boundary (`SumSignature::(...)`, `(a b c) op (d e f)`), and a sign with the colon right after it is a head (`-:`). The separate sign list `is_depth_operator_byte` goes: before `(`, only a word (a bare or exact name, or a prefix chain) makes a call head, decided from the one forbidden set. Sonnet does it.
4. **Literal owner (E3, E4).** The spelling stays with the parser, and a malformed spelling is refused. The TYPE choice goes to the builder pass of sys\fromLmx, as value-or-tree did: by suffix and magnitude, the decimal, hex and octal family, and the `wchar_t` units. The author: «анализ на примитивные типы у нас делает уже построитель чистого графа». The parser then needs no TYPE descriptor. Sonnet writes a short design first.
5. **Spec wording and tools (H6, H7, I10 to I12).** H6: section 30 of the grammar (Dynamic type-prefix counts) states TYPE meaning (`@(2)T` is `@@T`); the meaning moves to the semantics book's TYPE section, and the grammar keeps the retained form and a link (a docs task, provenance first). H7: the two bare «grammar 2.5» citations (`fields.lm2:509`, `parser.lm2:522`) name `#bounded` (ab62980fc). I10 to I12: no change. The temporary bootstrap is a translator, so its name and door rules narrow the code it translates; the draft has no data-only wide names; the bootstrap goes away after B2/B3.
