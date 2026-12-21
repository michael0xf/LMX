# Reference changes of 21 December (haiku)

Base: origin/main bbd960e8a. The reference lines have no room for a comment, so the reasons are written here.

## The eight CR/CRLF samples are removed

The author: «эти восемь образцов уберём». Their CR bytes were dropped by commit 2787720cd («redisign 5»). The rule the author gave is grammar 7.1 (html/LMX_grammar.en.md, line 1157; commit 487323075): «A line ends with LF; CR is ignored.» The removed samples: blank_12a_crlf, blank_12b_cr, parts_crlf, resume_chunk_cr, resume_chunk_crlf, resume_empty_line_crlf, resume_escaped_crlf, resume_fence_crlf (tests/parser/current/).

## lexer-reference.txt

- 8 lines removed (the samples above).
- 305 lines updated: the source hash and the answers hash are recomputed by the check's own functions on origin/main. These fixtures were rewritten by 2787720cd («redisign 5»), e.g. `int: payload` became `payload :int`.
- 849 lines kept unchanged.

## parser-set-reference.txt

- 19 records removed, all of the eight samples: 152, 153, 434, 435, 481, 484, 485, 488, 489, 493, 494, 495, 504, 505, 506, 507, 508, 512, 513.
- 8 records moved to the tree the Reader gives for the same file (GraphDump form); the header byte counts are recounted:
  - 30 headless_codex_dotted, 31 headless_codex_fenced, 32 headless_forms: known operands fold, `2 * 2` and `2 + 2` give `4`. docs/spec/CORE.md 2.1 («folds every subexpression whose operands are known and whose built-in operations give a defined result»).
  - 127 imported/02-lingvamyxa/tests/l1/p0_mix_string_boundary.lmx: the candidate `{text: \"}\" tail}` inside the string is read in the value, and marks in a string are counted in characters. LMX_grammar 2.8.3 («Their positions are counted in characters») and the ruling that marks in strings are read in the value.
  - 243 t233_g02_address_group.lmx and 244 t233_g03_address_path.lmx: `@(D\field)` is a prefix `@` whose operand is the group `(D\field)`. LMX_grammar 152 («Attached prefix `@x` takes an address … Both are unary Structures»); the flat rendering `@D`, `\`, `field` was P0's.
  - 300 semicolon_vertical_tail.lmx: block 3 has the same text as block 2, so it reads the same. LMX_grammar 388 («a semicolon divides it into segments»).
  - 1017 levels_colon_compact_then_sign.lmx: `p@ := m` is an assignment expression. LMX_grammar 408 («The sign `:=` forms an assignment expression») and 152 (`p@` is a unary Structure).
- Not changed: 421 (open question of depth marks, kept on its P0 section); 429 and 430 (parts_tokens): the expectation stays `` `a``b` `` as one name, because LMX_grammar 175 says «A doubled internal backtick also retains both characters». The Reader is changed for that, not the expectation.
