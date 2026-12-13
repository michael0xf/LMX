> Этот текст фиксирует историю исходного [черновика](../../../../kernel-draft/tests/parser_random-coverage.md). Изменения Astra, проверки и ограничения этой копии описаны [отдельно](../../06-kernel-copy.ru.md).

# parser_random coverage of grammar chapters 1, 2 and 7

Scope: every rule sentence of chapters 1, 2 and 7 of `html/LMX_grammar.en.md`, against the generator at commit c433a86d3. Each row names the family and kind of `parser_random.lm2` that write the construct, or says that it is not covered.

Families (`parser_random.lm2`, one family per source): 1 vertical bodies, dotted notation, level markers and fences, anonymous Structure after a scalar, a number after the level dots (..5, . 5); 2 comments, disabled heads and groups; 3 multiline quoted text and block text; 4 exact identifiers; 5 numbers, a point before a digit at a line start and after indentation (.5, .25, .5e3); 6 round groups, comma separators, skipped positions and segments; 7 paths, depth fields, squares glued to words, comma segments with a sign; 8 sources the grammar refuses (one error after the root); 9 source forms (templates: line endings, tabs, raw comments, Mix, blank lines); 10 boundaries (fences of 3, 80 and 81 dashes, fifty levels, a word of 4000 bytes, a body of 500 fields, a quote run of 80).

Kinds (`field\run`): 0-3 words; 4 quoted strings (multiline in family 3); 5 numbers; 6 round group; 7 head with a round body; 8 square group; 9 word with a square body; 10 short colon frame; 11 vertical colon frame; 12 fence or level marker; 13 anonymous Structure after a scalar; 14 block text; 15 path sign; 16 comma segment starting with a sign.

Status: **covered**; **partial** (the missing part is named in the row); **not covered**; **not a parser rule** (a semantic or translator statement, outside the parser test).

Totals over 289 rule rows: covered 240, partial 36, not covered 4, not a parser rule 9.

## 1. Structures and elementary values

| Rule | Section | Sentence | Family | Kind | Status |
|---|---|---|---|---|---|
| 1.1.1 | 1.1 | A Structure retains field order and nesting; the enclosing Structure is the parent of a nested one. | base | 6, 7, 8, 9, 10, 11 | covered |
| 1.1.2 | 1.1 | Each field position is a separate occurrence, even when its name or value is repeated. | 12 | 12 (which 7: a repeated name or value is a separate field) | covered |
| 1.1.3 | 1.1 | Anonymous fields also have their own positions. | base | 6, 8 | covered |
| 1.1.4 | 1.1 | A primitive value, such as a number, ends the nesting: it does not itself consist of fields. | base | 0-5 | covered |
| 1.1.5 | 1.1 | A Frame is a form with a head and a body, which is a Structure of fields. | base | 7, 9, 10, 11 | covered |
| 1.1.6 | 1.1 | In print(1 2 3), print is the head and the body contains three fields. | base | 7 | covered |
| 1.1.7 | 1.1 | The head is stored separately from the body fields. | base | 7, 9, 10, 11 (dump form) | covered |
| 1.1.8 | 1.1 | Models, expressions, queries and configurations follow these same rules. | - | - | not a parser rule |
| 1.2.1 | 1.2 | An atom is one indivisible source item: an identifier or a literal, a value written directly in the source. | base | 0-5 | covered |
| 1.2.2 | 1.2 | An unquoted name is a bare identifier; its portable form is ASCII letters, underscore and digits. | base | 0-3 | covered (the parser takes any word bytes; the portable form is for compiled trees) |
| 1.2.3 | 1.2 | Backticks delimit an exact identifier when a name needs spaces, punctuation or another spelling. | 4 | exact heads (7, 10, 11) and atoms | covered |
| 1.2.4 | 1.2 | The name includes the entire token, including its enclosing backticks. | 4 | exact heads and atoms | covered (dump slice holds the backticks) |
| 1.2.5 | 1.2 | Bare x and exact `x` are different names; two backticks alone form a two-byte name. | 4 | empty exact name | covered |
| 1.2.6 | 1.2 | A doubled internal backtick also retains both characters. | 4 | content | covered |
| 1.2.7 | 1.2 | Example: x, `x`, `x y` are three different Frame heads. | 4 | exact heads | covered |
| 1.2.8 | 1.2 | Case, Unicode, spaces and line breaks remain as written. | base, 4 | words, exact content | partial (no line break inside an exact name) |
| 1.2.9 | 1.2 | A backslash inside the name is an ordinary character. | 4 | content | covered |
| 1.2.10 | 1.2 | The closing backtick is required. | 8 | 8 (which 10: the closing backtick is missing) | covered (refusal) |
| 1.2.11 | 1.2 | The character with code 0 is not allowed in a name. | 8 | 8 (which 11: code 0 inside an exact name) | covered (refusal) |
| 1.2.12 | 1.2 | The structural grammar has no reserved names: node is parsed in the same way as field. | 12 | 12 (which 8: node and field are parsed alike) | covered |
| 1.2.13 | 1.2 | The parser takes as a bare name whatever the data grammar does not use for its own structure. | base | 0-3 | covered |
| 1.2.14 | 1.2 | The forbidden set: space, tab, line breaks, , ; ( ) [ ] { } #, backtick, both quotes, and the signs = : . \ ? + - * / % ! < > \& \| ^ ~. | base | 0-3 (forbidden set) | covered (the dot is handled by 7.3) |
| 1.2.15 | 1.2 | Every other byte belongs to a word: @, $, _ and every non-ASCII byte too. | base | 0-3; @ runs in 7 | covered |
| 1.2.16 | 1.2 | A dot inside a word is a byte of the word, and a word does not start with a digit. | base | 0-3 | covered |
| 1.2.17 | 1.2 | @x is one word and @ x is two words, @ and x. | base, 7 | 0-3; @ runs in 7 | covered |
| 1.2.18 | 1.2 | The parser takes as a name or a head whatever its syntax does not forbid. | base | 7, 10, 11 | covered |
| 1.2.19 | 1.2 | The parser knows no unary operators: a sign is an atom of its own, and 1 +2 is 1, +, 2. | base, 5 | 17 (sign_atom), glued to the field before or after by sign_next; == is two glued = atoms (family 5, sign_again) | covered |
| 1.2.20 | 1.2 | The language narrows names only inside the tree of compiled methods. | - | - | not a parser rule |
| 1.2.21 | 1.2 | data\field\[getHrenIndex()]name selects an occurrence of the field: an access into described data takes any name. | 7 | 0-3, 6, 15 | partial (path and call inside a square are not generated together) |
| 1.2.22 | 1.2 | A typed data declaration takes any name as well. | - | - | not a parser rule |
| 1.2.23 | 1.2 | data\field\name[index] is an array element; data\field\[index]name is an occurrence of the name. | 7 | - | not covered (waiting for the printer task: the canonical print of a path with a square name) |
| 1.3.1 | 1.3 | Numeric literals use the ANSI C/C99 model: decimal, octal and hexadecimal integers, floating constants, suffixes and exponents. | 5 | forms 0-7 | covered |
| 1.3.2 | 1.3 | Example: 0 123 0123 0x7B 123u 123UL 123ll 0xffULL. | 5 | forms 0-3 | partial (a hexadecimal constant with a suffix is not generated) |
| 1.3.3 | 1.3 | Example: 1.0 .5 1. 1e9 1.25e-3 1.0f 1.0L 0x1.8p+2 0x1p-4. | 5 | forms 4-7, suffixes | covered |
| 1.3.4 | 1.3 | Whitespace separates neighboring numeric fields. | 5 | separators | covered |
| 1.3.5 | 1.3 | Operator characters remain part of the token stream: 1+2 contains two numbers and +. | base, 5 | 17; 5 (family 5 sources); glued by sign_next | covered (words; numbers in family 5 sources) |
| 1.3.6 | 1.3 | Numeric-looking text enclosed in backticks is an exact name. | 12 | 12 (which 9: a numeric-looking exact name) | covered |
| 1.3.7 | 1.3 | The pair .( starts a depth modifier: its dot is not part of the preceding number. | 7 | depth field | partial (only after a word or a closing bracket, not after a number) |
| 1.3.8 | 1.3 | Thus 1.(2)+3 begins with number 1, while 1.+2 begins with number 1. | 5, base | 5 (form 13: 1.+2); 17 (sign after the number); 7 not for 1.(2)+3 | partial (1.+2 is covered; 1.(2)+3 is not: a depth field after a number needs the family 5 source to take the depth construct) |
| 1.3.9 | 1.3 | The ordinary decimals 1.5, .5 and 1. are valid. | 5 | forms 4, 5; at a line start and after indentation (dotnumber); after the level dots of family 1 | covered |
| 1.3.10 | 1.3 | A number runs as a C preprocessing number does, through the bytes of a word, with + or - right after e, E, p or P. | 5 | forms 6, 7, 12 | partial (a number directly followed by word bytes is not generated) |
| 1.3.11 | 1.3 | A spelling that names no number, such as 08, 0x or 1e, is still one field. | 5 | forms 10-12 | covered |
| 1.3.12 | 1.3 | A point directly before a digit starts a number wherever it stands; the leading zone of dots stops before it (NS-46, the author's rule of 9 Dec). | 5, 1 | family 5 at a line start and after indentation (.5, .25, .5e3); family 1 after the level dots (..5, . 5); a mid-line .5 after a word is not generated | partial (mid-line .5 after a word) |
| 1.4.1 | 1.4 | Ordinary quotes support escapes; raw forms retain contents without escaping. | 4, 3, 9 | kind 4: quoted_escape (simple, octal, hexadecimal, universal), L prefix; multiline; raw comment | covered |
| 1.4.2 | 1.4 | Every literal occupies one field. | base | 3, 4 | covered |
| 1.4.3 | 1.4 | Internal lines of a literal neither create levels nor close an outer Structure. | 3 | multiline in bodies | covered |
| 1.4.1.1 | 1.4.1 | Double-quoted strings and single-quoted character constants follow C99, including L-prefixed forms, escapes and physical-line splicing. | 4, 3 | kind 4: L prefix, quoted_escape, char_constant | partial (physical-line splicing is not generated, see 1.4.1.7; multicharacter constants, see 1.4.1.6) |
| 1.4.1.2 | 1.4.1 | The empty string "" is one field, like any other literal. | 4 | count 0 | covered |
| 1.4.1.3 | 1.4.1 | Examples: "hello", "line one\nline two", "quote: \" and backslash: \\" are ordinary strings. | 4 | count 1-6 | covered |
| 1.4.1.4 | 1.4.1 | Examples: "octal A: \101; hex A: \x41; lambda: λ", "grinning face: \U0001F600", L"wide text", 'a'. | 4 | kind 4: quoted_escape, L prefix, char_constant | covered |
| 1.4.1.5 | 1.4.1 | An octal escape consumes at most three digits; \x takes the hexadecimal digits that follow; \uXXXX and \UXXXXXXXX are universal names. | 4 | kind 4: quoted_escape forms 0-3 | covered |
| 1.4.1.6 | 1.4.1 | A character constant has a numeric value; multicharacter and wide constants follow the selected C profile. | 4 | kind 4: char_constant | partial (single ASCII letters only; multicharacter and wide constants are not generated) |
| 1.4.1.7 | 1.4.1 | A backslash immediately followed by a physical line ending splices that ending out of the value. | 12 | 12 (which 10: a spliced line ending in a quoted string) | covered |
| 1.4.1.8 | 1.4.1 | An unescaped physical newline before the closing quote is an error. | 8 | which 4 | covered (refusal) |
| 1.4.1.9 | 1.4.1 | A closing ordinary quote must be followed by a field boundary. | 8 | 8 (which 12: a closing quote followed by a non-boundary) | covered (refusal) |
| 1.4.1.10 | 1.4.1 | Adjacent ordinary string literals are separated by a space and remain distinct fields. | 4 | separators | covered |
| 1.4.1.11 | 1.4.1 | Combining string values is an operation on already parsed data. | - | - | not a parser rule |
| 1.4.1.12 | 1.4.1 | Example: str := "должен" "стоять" "пробел", with the operator :=. | 12 | 12 (which 11: quoted strings after := separated by spaces) | covered |
| 1.4.2.1 | 1.4.2 | Text is enclosed by runs of N identical quotes, where 3 <= N <= 80. | 3, 10 | N = 3..5 (family 3); N = 80 (family 10) | partial (N from 6 to 79 is not generated) |
| 1.4.2.2 | 1.4.2 | The entire opening run sets N; exactly N matching quotes close the text. | 3, 10 | multiline | covered |
| 1.4.2.3 | 1.4.2 | The literal begins in the usual position of a field. | 3, 10 | body positions, root | covered |
| 1.4.2.4 | 1.4.2 | Inside, any characters, including the character with code 0, are written as they are. | 3 | content (multiline: a byte 0 in the value, dumped as \0) | covered |
| 1.4.2.5 | 1.4.2 | A backslash is an ordinary character; indentation and line breaks belong to the text. | 3 | content | covered |
| 1.4.2.6 | 1.4.2 | An interior run of M > N quotes loses one quote: M - 1 remain. | 3, 10 | M = N+1, N+2; 81 of 80 | covered |
| 1.4.2.7 | 1.4.2 | Shorter runs are kept in full. | 3 | 1 to N-1 | covered |
| 1.4.2.8 | 1.4.2 | Example: text: """"hello"""" with N = 4 has the value hello. | 3 | N = 4 | covered |
| 1.4.2.9 | 1.4.2 | Example: text: """"a"""""b"""" with N = 4 has the value a""""b. | 3 | M = N+1 | covered |
| 1.4.2.10 | 1.4.2 | Examples of the single-quoted form: text: ''''a'''''b'''' has the value a''''b. | 3 | mark 39 | covered |
| 1.4.2.11 | 1.4.2 | To begin the text with quotes of the same kind, choose a different delimiter. | 3 | - | partial (content never starts with the delimiter) |
| 1.4.2.12 | 1.4.2 | Both forms allow quotes of the other kind to be written freely. | 3 | content | covered |
| 1.4.2.13 | 1.4.2 | Example with N = 3 spanning lines: line two # not a comment, line three: not a Frame. | 3 | multiline | covered |
| 1.4.3.1 | 1.4.3 | A larger raw passage is enclosed by two pure lines containing the same number N of = characters, where 3 <= N <= 80. | 14 | N = 3..6 | partial (N from 7 to 80 is not generated) |
| 1.4.3.2 | 1.4.3 | Both fences start at column zero; only spaces or tabs may follow the characters. | 14 | fences at column zero | partial (no spaces or tabs after a fence) |
| 1.4.3.3 | 1.4.3 | The fence lines are excluded from the value, and so is the line break before the closing fence. | 14 | - | covered |
| 1.4.3.4 | 1.4.3 | Example: === / line one / line two / === has the value line one, a line break and line two. | 14 | root block | covered |
| 1.4.3.5 | 1.4.3 | A value that ends with a line break has an empty line before the closing fence; adjacent fences give an empty value. | 14 | 0 lines; empty lines | covered |
| 1.4.3.6 | 1.4.3 | The text may contain any characters, including the character with code 0. | 3 | 14 (block text: a byte 0 in the text, dumped as \0) | covered |
| 1.4.3.7 | 1.4.3 | A word of M delimiter characters, where M > N, loses one character, leaving M - 1. | 14 | M = N+1, N+2 | covered |
| 1.4.3.8 | 1.4.3 | Example with N = 3: lines ===, ====, =====, === give the value lines === and ====. | 14 | M = N+1, N+2 | covered |
| 1.4.3.9 | 1.4.3 | A closing fence is required; fences do not nest. | 8 | 8 (which 13: an unclosed block text) | covered (refusal) |
| 1.4.3.10 | 1.4.3 | The fences stand at column zero and give a block text no level of its own: one level below the innermost open head, after a short Frame as an anonymous Structure, or a root field. | 14 | 10, 11, root (family 3) | covered |
| 1.4.3.11 | 1.4.3 | Example: x: / === / text / === / y: text is the body of x, y is a root field. | 14 | block body of a head | covered |

## 2. Writing structures

| Rule | Section | Sentence | Family | Kind | Status |
|---|---|---|---|---|---|
| 2.0.1 | 2 | A Structure has four written forms: parentheses, short form, block form and square brackets. | base | 6, 10, 11, 8 | covered |
| 2.0.2 | 2 | The same nesting rules apply to every head. | base | 7, 9, 10, 11 | covered |
| 2.1.1 | 2.1 | A compact Frame bounds its body with parentheses. | 7 | kind 7 | covered |
| 2.1.2 | 2.1 | A short Frame puts the body after a colon. | 10 | kind 10 | covered |
| 2.1.3 | 2.1 | The block, or vertical, form places its fields one level deeper, using indentation or leading dots. | 1, 11 | kind 11 | covered |
| 2.1.4 | 2.1 | Examples f(a b c), f: a b c and the vertical f: with three fields are the same Frame. | 7, 10, 11 | - | covered |
| 2.1.5 | 2.1 | Commas can separate them explicitly: f(a, b, c). | base | separators | covered |
| 2.1.6 | 2.1 | The colon creates a head-and-body form; if:, int:, []: and outerLoop: use the same rule. | 10, 11 | - | partial (the symbolic head []: is not generated) |
| 2.1.7 | 2.1 | The head is retained in full: int: i 5 has two fields; @Model: ptr @myModel has the complete head @Model. | 10, 11, 7 | words with @ | covered |
| 2.1.8 | 2.1 | In @: ptr Model: Other the first Frame's head is only @, and its tail contains a second Frame. | 10 | tail with frames | covered |
| 2.1.9 | 2.1 | The fields after the head and colon are called its tail. | 10 | - | covered |
| 2.1.10 | 2.1 | A colon form at source level N opens a body at N + 1; a newline alone does not close it. | 11 | - | covered |
| 2.1.11 | 2.1 | When vertical children follow an inline tail, entering and leaving their level creates a separate Structure field. | 10, 1, 3 | vertical children after a tail | covered |
| 2.2.1 | 2.2 | Parentheses mark the boundaries of an anonymous group, a Structure of fields. | 6 | kind 6 | covered (the Array meaning is semantic) |
| 2.2.2 | 2.2 | A group stays one field even when it is the only field supplied to a Frame. | 7, 6 | kind 7 with a group child | covered |
| 2.2.3 | 2.2 | Table: f() has no fields. | 7 | fields 0 | covered |
| 2.2.4 | 2.2 | Table: f(()) has one empty Structure. | 7, 6 | - | covered |
| 2.2.5 | 2.2 | Table: f(a b) has two fields; f((a b)) has one Structure of two fields; f(a (1 2 3) b) has three fields. | 7, 6 | - | covered |
| 2.2.6 | 2.2 | An empty f: and an explicitly empty vertical body have the same empty Frame as f(). | 11, 7 | head_fields 0 | covered |
| 2.2.7 | 2.2 | A body containing () has one field and remains different from the empty body. | 10, 11, 6 | - | covered |
| 2.2.8 | 2.2 | An empty opening-line tail can receive a nonempty vertical body. | 11 | - | covered |
| 2.2.9 | 2.2 | Bare f, without a colon or attached body, remains one atom. | base | 0-3 | covered |
| 2.2.10 | 2.2 | Parentheses, colons and source levels determine nesting. | base | - | covered |
| 2.2.11 | 2.2 | Headless atoms, sequences of operator tokens and empty groups can all be fields of a body. | base | 17 (sign atoms in sequences), 0-3, 6 | covered (sign atoms in sequences) |
| 2.2.12 | 2.2 | An empty group occupies one field; a missing field and a field containing an empty group produce different Structures. | 6 | fields 0; skipped positions | covered |
| 2.3.1 | 2.3 | A comma separates fields within the current form. | base | separators | covered |
| 2.3.2 | 2.3 | If a short Frame is open at the current depth, a semicolon closes it. | 10 | 10 (a short Frame inline followed by ;) | covered |
| 2.3.3 | 2.3 | In a bounded body with no open short form, a semicolon divides the contents into segments, each an anonymous Structure. | 6 | segmented | partial (vertical bodies and the root are not generated) |
| 2.3.4 | 2.3 | Example: head: arg0, arg1 gives head two fields. | 10 | comma in a short form | covered |
| 2.3.5 | 2.3 | Example: head: arg0; arg1 ends the short form before arg1. | 10 | 10 (head: arg0; arg1) | covered |
| 2.3.6 | 2.3 | Example: (a bc d; efgh sdf; ddg g) has three anonymous child Structures. | 6 | segmented | covered |
| 2.3.7 | 2.3 | A segment may span several nonblank lines at its level. | 12 | 12 (which 5: a segment spans its lines at its level) | covered |
| 2.3.8 | 2.3 | Example: (1; 2) and f(1; 2): the region holds two anonymous Structures. | 6 | (1; 2) | partial (f(1; 2), with a Frame body, is not generated) |
| 2.3.9 | 2.3 | The same rule applies in vertical bodies, square brackets, the document root and a local Mix document. | 12 | 12 (which 4 and 13: a semicolon in a vertical body and at the root) | partial (square brackets and a local Mix document are not generated) |
| 2.3.10 | 2.3 | A sequence of fields can be written with spaces or commas: f(a b) and f(a, b). | base | separators | covered |
| 2.3.11 | 2.3 | Ordinary actuals: subtract(right + 1, left) makes the boundary after a computed value clear. | 12 | 12 (which 0: a computed actual between commas) | covered |
| 2.3.12 | 2.3 | The operator := does not open a short form: f(a := 1 b := 2) and f(a := 1, b := 2). | 12 | 12 (which 1 and 12: named actuals with and without commas) | covered |
| 2.3.13 | 2.3 | A semicolon retains its structural role; it is not an ordinary actual separator. | 12 | 12 (which 2: a semicolon in a head body) | covered |
| 2.3.14 | 2.3 | Separators inside a nested region belong to that region. | 6 | nested groups | covered |
| 2.3.15 | 2.3 | One trailing separator is allowed, including at file root. | 12 | 12 (which 3 and 13: one trailing separator in bounded bodies and at the root) | covered |
| 2.3.16 | 2.3 | Repeated separators a,,c and a;;c preserve a skipped position. | 6 | ,, (family 6); ;; (segmented) | covered |
| 2.3.17 | 2.3 | Repeated separators a,;c and a;,c preserve a skipped position. | 6 | 6 (segmented: ;; and ;, with a skipped position; a comma before ; is flat) | covered |
| 2.3.18 | 2.3 | A leading separator can skip the first position. | 6 | 6 (leading comma skips the first position) | covered |
| 2.3.19 | 2.3 | Positions are retained: a later field does not move into the skipped position. | 6 | PositionalSkip | covered |
| 2.4.1 | 2.4 | A level is depth in the tree, specified by leading dots or indentation. | 1 | dotted and indented | covered |
| 2.4.2 | 2.4 | In dotted notation, leading dots set the level; spaces and tabs between them do not change it. | 1 | spaces between dots; a number after the dots, glued (..5) or spaced (. 5) | partial (no tab between dots) |
| 2.4.3 | 2.4 | In indented notation, each deeper indentation opens one level regardless of the number of spaces. | 1, 9 | widths; tabs | covered |
| 2.4.4 | 2.4 | A dedent returns to one of the established levels. | 1 | - | covered |
| 2.4.5 | 2.4 | Dotted delimiters can also be used with indented notation. | 1 | 1 (dotted delimiter lines in dotted notation) | partial (the indented-notation use of dotted delimiters is not generated) |
| 2.4.6 | 2.4 | A dot after indentation spaces is an ordinary . atom. | 11 | 11 (which 4: a dot after indentation is an atom) | covered |
| 2.4.7 | 2.4 | The adjacent pair .( starts a modifier. | 7 | depth field | covered (after a word or a closing bracket) |
| 2.4.8 | 2.4 | Examples: Point with dotted and indented fields put two fields in the body of Point. | 1 | - | covered |
| 2.4.9 | 2.4 | One physical line can contain several nested Frames, and one Frame can occupy several lines. | 10, 11 | - | covered |
| 2.4.10 | 2.4 | Table: K to K+1 opens a Structure field under the current parent. | 1 | - | covered |
| 2.4.11 | 2.4 | Table: K to K continues with a sibling. | 1 | - | covered |
| 2.4.12 | 2.4 | Table: K to K-1 completes the current vertical Structure. | 1 | - | covered |
| 2.4.13 | 2.4 | Table: an increase by more than one level is an invalid jump. | 8 | 8 (which 5: a marker two levels below, the dotted jump) | covered (refusal) |
| 2.4.14 | 2.4 | Table: a decrease through several levels completes the intervening blocks. | 1 | - | covered |
| 2.4.15 | 2.4 | Table: a blank physical line completes all open forms to the root. | 9 | template 4 | covered |
| 2.4.16 | 2.4 | A deeper line after a scalar opens an anonymous Structure field. | 1 | kind 13 | covered |
| 2.4.17 | 2.4 | A decrease to any established level closes the intervening blocks. | 1 | - | covered |
| 2.4.18 | 2.4 | Nested forms within a line do not change that line's own level. | 10, 1 | nested tails | covered |
| 2.4.19 | 2.4 | Extra colons do not allow a nesting level to be skipped. | 8 | 8 (which 19: a dotted line two levels below a line with colons) | covered (refusal) |
| 2.4.20 | 2.4 | Examples: r: / . twice: / . . 3 / --- with the same ownership as r: twice: 3. | 1 | dotted markers | covered |
| 2.4.21 | 2.4 | Example: r: twice: with a marker at level 1 completes the empty twice Frame. | 1 | fence inside a frame | covered |
| 2.5.1 | 2.5 | Round, square and Mix regions use the same source-level rules. | 6, 8, 9 | round, square; Mix in template 3 | partial (Mix only in one template) |
| 2.5.2 | 2.5 | Inside a bounded form, a continued physical line must be deeper than the line that opened it. | 8 | 8 (which 17: a continued line not deeper than its opener) | covered (refusal) |
| 2.5.3 | 2.5 | Only a line beginning with the matching closer may return to the opener's level. | 8 | 8 (which 17: only the closer returns to the opener's level) | covered (refusal) |
| 2.5.4 | 2.5 | A matching ) or ] closes its own region and any short forms open within it. | 6, 8, 10 | - | covered |
| 2.5.5 | 2.5 | A different closing device cannot supply a missing bracket. | 8 | which 7 | covered (refusal) |
| 2.5.6 | 2.5 | Example D: ( with vertical lines a, b, c nested, d and ) has four fields. | 12 | 12 (which 6: vertical lines inside parentheses, a nested line) | covered |
| 2.5.7 | 2.5 | Empty () is a bounded Structure. | 6 | fields 0 | covered |
| 2.5.8 | 2.5 | (): value has the distinct head () and a body containing value; []: value has a symbolic head. | 13 | 13 (which 6 to 8: (): value, [], () and x: ()) | covered |
| 2.5.9 | 2.5 | A nonempty bounded group can be a complete head before a colon, as in (Model): p. | 13 | 13 (which 6: (Model): p, printed by head_text) | covered |
| 2.5.10 | 2.5 | A closing bracket without an opener is an error. | 8 | which 6 | covered (refusal) |
| 2.5.11 | 2.5 | A bracket inside Mix cannot close an outer pair: x: a {)} b is invalid. | 8 | 8 (which 8: a bracket inside Mix closes no outer pair) | covered |
| 2.5.12 | 2.5 | Protected literal and raw-comment contents do not supply structural brackets. | 3, 4, 9 | quotes with brackets; template 2 | covered |
| 2.5.13 | 2.5 | The blank-line rule applies inside a bounded form and reports a missing internal closer. | 8 | 8 (which 18: a blank line inside a bounded form) | covered (refusal) |
| 2.5.14 | 2.5 | A square region can stand alone, precede a head or follow another item. | 8, 9 | alone; after a word | partial (a square as a head before a colon is not generated) |
| 2.5.15 | 2.5 | arr[index] is the Structure named arr[; a square glued to a word belongs to that word. | 9 | kind 9 | covered |
| 2.5.16 | 2.5 | arr [index] is the atom arr followed by a free [ Structure. | 8 | kind 8 after a word | covered |
| 2.5.17 | 2.5 | After ) or ] a square is a free [, with or without a space: m[i][j] and f(a)[i]. | 7, 8, 9 | closed-square glue | covered |
| 2.5.18 | 2.5 | Whether such a square indexes the item before it is decided by the translator. | - | - | not a parser rule |
| 2.6.1 | 2.6 | A structural boundary determines where a body ends; a decrease to an established level is sufficient in DATA and CODE. | 1 | - | covered |
| 2.6.2 | 2.6 | The parser retains written end and return forms as fields. | 13 | 13 (which 0 and 3: end and return as ordinary fields) | covered |
| 2.6.3 | 2.6 | Table: ; with an open short form completes that short form. | 10 | 10 (; completes the open short form) | covered |
| 2.6.4 | 2.6 | Table: a matching ) or ] completes its bounded region. | 6, 8 | - | covered |
| 2.6.5 | 2.6 | Table: a decrease to an established source level completes the intervening vertical blocks. | 1 | - | covered |
| 2.6.6 | 2.6 | Table: a level marker or --- fence completes the open tail down to the marker's level. | 1, 10 | kind 12 | covered |
| 2.6.7 | 2.6 | Table: a blank physical line completes all blocks down to the root. | 9 | template 4 | covered |
| 2.6.8 | 2.6 | Table: end of input completes remaining forms that need no matching closing bracket. | 1, 8 | open tails at the end; refusal of unclosed brackets | covered |
| 2.6.9 | 2.6 | After an ordinary newline, nesting depends on the next line's level and the open forms. | 1 | - | covered |
| 2.6.1.1 | 2.6.1 | A line containing only level dots, optionally followed by a comment, marks its own level K. | 1 | 1 (a line of level dots, with or without a comment) | covered |
| 2.6.1.2 | 2.6.1 | If children at K + 1 follow, a marker opens an anonymous Structure at K. | 1 | kind 12 with children | covered |
| 2.6.1.3 | 2.6.1 | Otherwise a marker separates or closes a section. | 1 | 1 (a dots-only line separates the section and adds no field) | covered |
| 2.6.1.4 | 2.6.1 | One marker can complete the preceding anonymous section and begin the next. | 1 | consecutive fences | covered |
| 2.6.1.5 | 2.6.1 | A marker one level below the deepest open level opens the anonymous Structure field itself, written after a scalar. | 1 | kind 13 with a marker | covered |
| 2.6.1.6 | 2.6.1 | A level is open when a Frame left open on a line above holds it, or an earlier item line at that level opened it. | 1, 10, 11 | - | covered |
| 2.6.1.7 | 2.6.1 | A marker two or more levels below the deepest open level is refused. | 8 | which 5 | covered (refusal) |
| 2.6.1.8 | 2.6.1 | Example: a / . / . . b / c gives a, an anonymous Structure holding b, and c. | 1 | dotted markers | covered |
| 2.6.1.9 | 2.6.1 | After a: x, the marker stands at the open level of a. | 1, 10 | - | covered |
| 2.6.1.10 | 2.6.1 | A fence of 3 to 80 dashes after the leading zone serves the same purpose as a marker. | 1, 10 | 3 and 80 dashes | covered |
| 2.6.1.11 | 2.6.1 | A fence can be followed by horizontal whitespace, a # comment and separately attached Mix markup. | 1 | 1 (a comment after the fence; Mix markup after the fence is not generated) | partial (a comment after a fence is covered; attached Mix markup after a fence is not) |
| 2.6.1.12 | 2.6.1 | An ordinary item such as else: or return: is written separately from the fence. | 1 | 1 (a fence followed by an item on its own line) | covered |
| 2.6.1.13 | 2.6.1 | Example: match: value with indented fences delimits two anonymous child sections. | 1 | - | covered |
| 2.6.1.14 | 2.6.1 | The final fence at level 0 completes match as a whole. | 1 | - | covered |
| 2.6.1.15 | 2.6.1 | An anonymous section ends at the applicable lower level, another marker, a bounded delimiter, a blank line or EOF. | 1, 6, 9 | - | covered |
| 2.6.1.16 | 2.6.1 | A blank line closes blocks to the document root without opening a new anonymous sibling. | 9 | template 4 | covered |
| 2.6.2.1 | 2.6.2 | In end: head, the parser retains an ordinary Frame at the level of that line. | 13 | 13 (which 3: end: head as an ordinary Frame at its line) | covered |
| 2.6.2.2 | 2.6.2 | The handler matches head against the target Frame's complete written head. | - | - | not a parser rule |
| 2.6.2.3 | 2.6.2 | Example: the head of dataset: harvest is dataset, and the head of []: matrix is []. | 13 | 13 (which 7: [] and dataset heads) | covered |
| 2.6.2.4 | 2.6.2 | An exact identifier is matched by its full spelling, including backticks. | 4 | exact heads; dump with backticks | covered (the matching itself is semantic) |
| 2.6.2.5 | 2.6.2 | Example: D with Point, end: Point and int: y 2 keeps every field's original parent. | 13 | 13 (which 0: D with Point, end and int) | covered |
| 2.6.2.6 | 2.6.2 | The nesting is also valid without the end field; in stored data, end can simply name a field. | 13 | 13 (which 0: with and without end) | covered |
| 2.6.2.7 | 2.6.2 | Name :: description remains an ordinary expression with the :: token. | 13 | 13 (which 9: Name :: description and Name::description, :: a composite operator token) | covered |
| 2.6.2.8 | 2.6.2 | The parser requires the matching ) or ] to complete a round or square form. | 6, 8 | - | covered |
| 2.6.2.9 | 2.6.2 | In Mix, the marks {end: value} and {end} close markup ranges under the Mix rules. | 9 | {end: blue} in template 3 | partial ({end} is not generated) |
| 2.6.3.1 | 2.6.3 | return in DATA describes a method's result; in CODE it returns from the method. | 13 | 13 (which 1: return as an ordinary field) | partial (the parser part; the method meaning is semantic) |
| 2.6.3.2 | 2.6.3 | Example: SquareData with return: int and square: return: x * x. | 13 | 13 (which 1: SquareData with return and square) | covered |
| 2.6.3.3 | 2.6.3 | A return after a call, if or else at the same body level executes in the method containing them. | - | - | not a parser rule (outside the parser: the semantics of a return after a call) |
| 2.6.3.4 | 2.6.3 | until: condition remains at its written level. | 13 | 13 (which 2: until at its written level) | covered |
| 2.6.3.5 | 2.6.3 | Completion by indentation, a fence, a blank line or EOF only bounds the body and supplies no return value. | 1, 9 | - | covered |
| 2.6.4.1 | 2.6.4 | A blank physical line closes all open blocks to the document root and resets the level to 0. | 9 | template 4 | covered |
| 2.6.4.2 | 2.6.4 | For block completion a blank line is equivalent to a --- fence at level 0. | 13 | 13 (which 4: a blank line as a fence at level 0) | covered |
| 2.6.4.3 | 2.6.4 | A physical line is blank when nothing, or only spaces and tabs, occurs between one line ending and the next. | 9 | blank kinds 0-3 | covered |
| 2.6.4.4 | 2.6.4 | Example: Root, Child, Leaf, a blank line, then Next: Root and Next are separate root fields. | 9 | template 4 | covered |
| 2.6.4.5 | 2.6.4 | A separate, unindented --- line can replace the blank line with the same boundary. | 13 | 13 (which 4: an unindented --- line) | covered |
| 2.6.4.6 | 2.6.4 | A blank line adds no graph field. | 9 | template 4 | covered |
| 2.6.4.7 | 2.6.4 | Leading and repeated blank lines leave the level at 0. | 13 | 13 (which 5: leading and repeated blank lines) | covered |
| 2.6.4.8 | 2.6.4 | A later line with the old indentation is read relative to the new root. | 9 | template 4, variant 0 | covered |
| 2.6.4.9 | 2.6.4 | A single newline between two nonempty lines, or a single final newline, does not form a blank line. | base | every source | covered |
| 2.6.4.10 | 2.6.4 | A line containing #, level dots or other text is not blank. | 2, 1 | comment-only lines, markers | partial (not tested as a dedicated case) |
| 2.6.4.11 | 2.6.4 | Inside an exact identifier, raw text or a raw comment, blank lines remain contents. | 9, 14 | raw comment; block text with empty lines | partial (no blank line inside an exact identifier) |
| 2.6.4.12 | 2.6.4 | The string literal "" is contents: one field with empty text. | 4 | count 0 | covered |
| 2.6.4.13 | 2.6.4 | An unmatched bracket pair at a block boundary is an error. | 8 | 8 (which 16: an unmatched pair at a blank-line boundary) | covered (refusal) |
| 2.6.4.14 | 2.6.4 | Inside Mix, a blank line closes blocks to the local Mix root; the outer wrapper still needs its }. | 13 | 13 (which 11: a blank line inside Mix; the wrapper stays) | covered |
| 2.6.4.15 | 2.6.4 | Pending markup is attached to the current document before the reset. | 9 | - | not covered (pending Mix markup before a blank line is not generated) |
| 2.7.1 | 2.7 | # followed by a space, a tab or the line end starts a comment through the physical line end. | 2 | # then space | partial (tab and line end after # are not generated) |
| 2.7.2 | 2.7 | The preceding source is parsed normally; comments remain in the retained graph for source printing. | 2 | printer check | covered |
| 2.7.3 | 2.7 | Example: print: count # current count. | 2 | trailing comments | covered |
| 2.7.4 | 2.7 | A comment-only line is not a blank line. | 2 | comment-only lines in vertical bodies | covered |
| 2.7.5 | 2.7 | A # written immediately before a structure disables it, together with its vertical body. | 2 | headword style 0; hashed groups | covered |
| 2.7.6 | 2.7 | The # precedes a Frame head (#Draft:, #block: a b) or the opening bracket of an anonymous Structure (#(a b)). | 2 | 6 hashed, 7, 10, 11 | covered |
| 2.7.7 | 2.7 | The # becomes part of the name: #Draft, or # for an anonymous structure. | 2 | dump head | covered |
| 2.7.8 | 2.7 | A comment # is followed by whitespace or the line end, so # Draft: is a comment. | 2 | comment words only | partial (no colon inside a comment) |
| 2.7.9 | 2.7 | A # followed by anything else, such as #abc or #), is an error. | 8 | 8 (which 14: #abc) | covered (refusal) |
| 2.7.10 | 2.7 | The disabled fragment must remain grammatically valid. | 2 | - | covered |
| 2.7.11 | 2.7 | Example: #Draft: with its two nested lines, then Published at the same level. | 2 | - | covered |
| 2.7.12 | 2.7 | A pure column-zero line of N asterisks, where 3 <= N <= 80, opens a raw file comment; an equally long pure line closes it. | 9 | template 2, N = 3..80 | covered |
| 2.7.13 | 2.7 | Only trailing spaces or tabs are allowed on those fences. | 9 | space on the opening, tab on the closing | covered |
| 2.7.14 | 2.7 | Inside, any characters are allowed, including the character with code 0; brackets and indentation remain text. | 9 | 9 (raw file comment: a byte 0 inside; not in the dump) | covered |
| 2.7.15 | 2.7 | A word of M asterisks, where M > N, loses one character; the word stays content. | 9 | N+1..N+3 | covered (structure only: the content is not in the dump) |
| 2.7.16 | 2.7 | Shorter runs are kept in full. | 9 | N-1 line | covered (structure only) |
| 2.7.17 | 2.7 | Fences do not nest; a closing fence is required. | 8 | 8 (which 15: an unclosed raw comment) | covered (refusal) |
| 2.7.18 | 2.7 | Within a Mix document, the closing } ends a line comment: {# )} is valid. | 9 | template 3 | covered |
| 2.8.1.1 | 2.8.1 | Mix adds marks alongside ordinary fields. | 9 | template 3 | covered |
| 2.8.1.2 | 2.8.1 | Levels inside braces begin at zero regardless of the opening brace's position. | 13 | 13 (which 11 and 12: levels inside braces are measured from column zero) | covered |
| 2.8.1.3 | 2.8.1 | Quotes, comments and nested forms follow the common rules. | 9 | nested frame; comment | partial (no quotes inside Mix) |
| 2.8.1.4 | 2.8.1 | Each {...} form is parsed as a separate document. | 9 | template 3 | covered |
| 2.8.1.5 | 2.8.1 | In {end: blue}, the parser retains a Frame headed by end with the field blue. | 9 | template 3 | covered |
| 2.8.1.6 | 2.8.1 | The Mix handler reads the document as a mark that closes the latest active range. | - | - | not a parser rule |
| 2.8.1.7 | 2.8.1 | Example: item: {color: red} value. | 9 | 9 (template 3, variant 2: inline mark with head color) | covered |
| 2.8.1.8 | 2.8.1 | Example: item: value {color: red}, a trailing mark. | 9 | 9 (template 3, variant 3: trailing mark) | covered |
| 2.8.1.9 | 2.8.1 | Example: {color: red}    item: value, a leading mark. | 9 | 9 (template 3, variant 4: leading mark) | covered |
| 2.8.1.10 | 2.8.1 | Inline and trailing marks belong to the current field sequence. | 9 | 9 (template 3, variants 1-3: inline and trailing marks) | covered |
| 2.8.1.11 | 2.8.1 | A leading mark is placed before the ordinary item at that item's level. | 9 | 9 (template 3, variant 4: leading mark before the item) | covered |
| 2.8.1.12 | 2.8.1 | In relaxed notation the prefix width may occupy part of the indentation; in dotted notation the dots determine the level. | 9 | 9 (template 3, variant 4: the leading mark's width is part of the item's column) | partial (relaxed notation covered; the dotted notation, where the dots set the level, is not generated) |
| 2.8.1.13 | 2.8.1 | Marks on separate, unindented lines belong to the next ordinary item. | 9 | 9 (template 3, variant 5: standalone mark line before the item) | covered |
| 2.8.1.14 | 2.8.1 | If a blank line or the document end comes first, they remain in the current block. | 9 | 9 (template 3, variant 6: the document end) | partial (the document end is covered; a blank line before the mark is not generated) |
| 2.8.1.15 | 2.8.1 | Indented standalone Mix lines follow the ordinary levels. | 9 | 9 (template 3, variant 7: indented standalone line) | covered |
| 2.8.1.16 | 2.8.1 | A grammar error inside Mix outside a string makes the source invalid. | 8 | 8 (which 9: an unclosed bracket inside a mark) | covered (refusal) |
| 2.8.1.17 | 2.8.1 | A bracket inside Mix cannot close an outer bracket; internal line endings do not change outer nesting. | 8 | 8 (which 8: a bracket closes no outer pair) | partial (internal line endings inside a mark are not generated) |
| 2.8.1.18 | 2.8.1 | A blank line closes blocks to the local Mix root while retaining the Mix wrapper and the outer form. | 13 | 13 (which 11: a blank line inside Mix; the wrapper stays) | covered |
| 2.8.1.19 | 2.8.1 | A } inside a literal remains text. | 4 | quotes with braces | covered |
| 2.8.2.1 | 2.8.2 | {color: red} opens a mark with head color and value red. | 9 | 9 (template 3, variant 2: a mark is a document of its own) | covered |
| 2.8.2.2 | 2.8.2 | {end: red} closes the latest active mark with value red, regardless of its head; {end} closes the latest explicit mark. | 9 | 9 (template 3, variants 5 and 6: {end} and {end: blue} as structure) | covered (structure; the closing is semantic) |
| 2.8.2.3 | 2.8.2 | Example of intersecting intervals: {color: red}, {color: green}, text, {end: red}, {end: green}. | 9 | 9 (template 3: each mark is structure) | partial (each mark is a structure; the intersection is semantic) |
| 2.8.2.4 | 2.8.2 | Marks with the same value close latest-first; all intervals are retained in the markup. | 9 | 9 (template 3: the marks are retained as structure) | partial (the retention is structural; the latest-first closing is semantic) |
| 2.8.2.5 | 2.8.2 | The braces bound the source of one mark; the opening and closing marks set the range's boundaries. | 9 | 9 (template 3: each brace pair is one document) | covered |
| 2.8.3.1 | 2.8.3 | Mix marks inside a string belong to that string and remain in its text. | 4 | quotes with braces | covered |
| 2.8.3.2 | 2.8.3 | Positions are counted in characters: 🙂 occupies one position. | 4 | - | not covered (positions counted in characters are seen only in refusal columns, which the check does not compare) |
| 2.8.3.3 | 2.8.3 | A malformed candidate inside a string is ignored as a mark without invalidating the string. | 4 | quotes with {)} | covered |
| 2.8.3.4 | 2.8.3 | The string keeps one Mix tree for {mix}; its marks do not join the outer active chain. | 4, 9 | - | not covered (one Mix tree per {mix} with marks outside the outer chain: not yet written) |
| 2.8.3.5 | 2.8.3 | Source-level Mix outside strings keeps the ordinary error rules. | 8 | 8 (which 9: a grammar error inside a mark outside a string) | covered (refusal) |

## 7. Structural grammar reference

| Rule | Section | Sentence | Family | Kind | Status |
|---|---|---|---|---|---|
| 7.1.1 | 7.1 | Source text accepts Unicode. | base | words, quotes | covered |
| 7.1.2 | 7.1 | LF, CRLF and CR line endings are retained as written; a CRLF pair counts as one line ending. | 9 | template 0 | covered |
| 7.2.1 | 7.2 | Parentheses, square brackets and braces use the same rules for atoms, separators and levels. | 6, 8, 9 | braces only in template 3 | partial |
| 7.2.2 | 7.2 | Each bracketed region ends with its matching bracket; the enclosing Structure then continues. | 6, 7, 8 | - | covered |
| 7.2.3 | 7.2 | Inside literals and raw comments, brackets and markup signs are contents. | 3, 4, 9 | - | covered |
| 7.2.4 | 7.2 | A blank line closes blocks only outside such contents. | 9 | template 2 (inside), template 4 (outside) | covered |
| 7.2.5 | 7.2 | The document end completes short and vertical forms. | 1, 10, 11 | - | covered |
| 7.2.6 | 7.2 | Open brackets, quotes, and paired text or comment fences must still be closed. | 8 | brackets and quotes | partial (no unclosed comment fence or block text) |
| 7.2.1.1 | 7.2.1 | Parsing retains field order, nesting, heads, comments and Mix markup as structure. | base, 9 | dump; printer check | covered |
| 7.2.1.2 | 7.2.1 | Spellings (indentation, fences, blank lines, separators and forms) leave no record of their own. | 9, base | round trip | covered |
| 7.2.1.3 | 7.2.1 | The terminal primitive field int: value 5 retains the name value and the pair {int 5}. | 13 | 13 (which 10: int: value 5 as a typed record, printed as the Frame of its type) | covered |
| 7.2.1.4 | 7.2.1 | int: value other retains its full structural form. | 13 | 13 (which 10: int: value other keeps its structural form) | covered |
| 7.2.1.5 | 7.2.1 | Examples Plain and Structured: the graph retains the complete structure and sys\toLmx prints it. | 13 | 13 (which 10: the Plain and Structured example) | covered |
| 7.3.1 | 7.3 | A dot inside a word is a byte of the word, like a letter; the word keeps the whole token. | base | words with dots | covered |
| 7.3.2 | 7.3 | c.sqrt(9) and py.math.sqrt(9) have one head each, with a body containing the atom 9. | 7 | random words with dots | covered |
| 7.3.3 | 7.3 | file.txt and a.b are single words. | base | - | covered |
| 7.3.4 | 7.3 | The meaning of a word with a dot, such as c. and py., is semantics. | - | - | not a parser rule |
| 7.3.5 | 7.3 | Exact `py.abs` is an ordinary exact identifier, including its backticks. | 4 | - | covered |
| 7.3.6 | 7.3 | The word ends at horizontal whitespace, newline, comma, semicolon, a bracket, colon, a sign, comment start or item end. | base | separators, brackets, sign, comment | covered |
| 7.3.7 | 7.3 | Brackets following a word use the ordinary Frame and suffix rules. | 7, 9 | - | covered |
| 7.4.1 | 7.4 | Here N = 3: parentheses and # inside raw text remain contents; a four-quote run contributes three quotes. | 3 | multiline | covered |
| 7.4.2 | 7.4 | A block fence closes only with its original length; a shorter === line is text. | 3 | 3 (block text: a line of fewer signs than the fence is text) | covered |
| 7.4.3 | 7.4 | All text between the fences forms one field of doc; the value remains inside doc. | 14 | block text under a head | covered |
