# TEXT-CYCLE B — what the P0 tree keeps for printing, and what it does not have

Helper (A/B/D worker), 4 December 2026. Request ID: **CODER-HELPER-S5-TEXTCYCLE-20261204-S5**.
Norm: plan #source-roundtrip-after-parser-20261129 (:483–496; the criterion :481);
`docs/spec/LMX_semantics.ru.md` #source-codec (:2672); `docs/spec/LMX_grammar.ru.md` #mix (:785–803);
`projects/graph-input.md:45` (the P0 document owns the source copy, the tree and the diagnostics).
Sibling: TEXT-CYCLE-A.md (the graph printers), TEXT-CYCLE-D.md (the tree print).

## Sources read (ACTIVE COPY)

| file | role | checked by |
|---|---|---|
| `seed/linux/base/src/l1src/p0.h.lm1` | the P0 structures (from base) | shadow_check «from base» on `tree-win`; `cmp` == `build2/opus-lw/stage-coder-ptrfix01/src/l1src/p0.h.lm1` (485 lines) |
| `seed/base/src/l1src/p0.h.lm1` | the Windows seed copy (477 lines) | `diff` against the linux copy: only `LM_P0_TYPE_*` (:31–34), `LM_P0_NODE_BLANK_AFTER` (:38–39) and two prototypes (:458–459) extra in the linux copy — no structure difference for B below except BLANK_AFTER |
| `dev/pointer_forms/sonnet/src/l2src/p0_parser.lm2` | the parser that fills the tree | shadow_check SHADOWED == tree-win == tree-linux |
| `dev/pointer_forms/sonnet/s5/src/l2src/l2_graph_tool.lm2` | the tool's `flags`/`nodes` views of the tree | SHADOWED == both trees |

Probes: `dev/pointer_forms/helper/p2911/probes/textcycle-ad/` (`tc_ad_print*`, `tc_ad_dash*`, `tc_ad_slice*`,
`tc_ad_quoted*`), binary `build2/opus-lw/stage-coder-ptrfix01/opus-coder-ptrfix01-graph02/graph_trans-prod.exe`.

## 1. The structures (the document and its nodes)

`seed/linux/base/src/l1src/p0.h.lm1`, cited as `p0.h.lm1:N`.

| structure | fields | file:line |
|---|---|---|
| `LmP0Document` | `source`, `source_length` (**the document owns a copy of the source**), `root`, `diagnostic`, four own arenas (source/token/tree/diagnostic), `frozen`, the nested-document group fields, the boundary probe, and the parts-stream state | `p0.h.lm1:371–401` (source copy `:372–373`) |
| `LmP0Node` | `kind`, `flags`, `span`, `as` (structure/frame/atom), `marks` (the Mix marks of a string atom), `atom_char` | `p0.h.lm1:172–182` (`marks` + comment `:177–181`) |
| `LmP0Structure` | `first_field`, `last_field`, `field_count`, `trailer` | `p0.h.lm1:146–151` |
| `LmP0Field` | `value` (a node), `next` — **the field order of the source is the list order** | `p0.h.lm1:184–187` |
| `LmP0Frame` | `head` (text), `flags`, `body`, `trailer` | `p0.h.lm1:159–164` |
| `LmP0Trailer` | `spelling` (text), `flags`, `body` — «a trailer is no node» | `p0.h.lm1:153–157`; the no-offset fact `l2_graph_tool.lm2:601–603` |
| `LmP0Text` | `data` (into the document's own source/token memory), `length` — **raw written bytes** | `p0.h.lm1:127–130` |
| `LmP0Span` | `line`, `column`, `offset`, `length` | `p0.h.lm1:132–137` |
| `LmP0Diagnostic` | `code`, `line`, `column`, `message[256]` | `p0.h.lm1:139–144` |
| `LmP0BoundaryRow`/`LmP0BoundaryProbe` | kind/route/how, `open_at close_at next_at token_at anchor_at` in ROOT-document bytes — only when the parse was asked to observe (`lm_p0_parse_file_observed`); «An ordinary document holds 0 there and keeps no row» | `p0.h.lm1:200–229` (`:223–224`), `:390–393` |
| node kinds | `STRUCTURE 1, FRAME 2, ATOM 3, DISABLED 4` | `p0.h.lm1:5–8` |

## 2. What the tree KEEPS for printing

| fact | where | file:line | checked by |
|---|---|---|---|
| **Raw written bytes of every atom**, outer quotes included: atom `` `x` `` and atom `x` are two different texts; `"""a""""b"""` keeps all its quote bytes | `LmP0Text.data/length`; the print shows them raw (`lm_p0_dump_text`) | `p0.h.lm1:127–130`; `dev/pointer_forms/sonnet/src/l2src/p0_parser.lm2:8542–8548` | probe `tc_ad_quoted-p0.log` (`atom "`x`"` vs `atom "x"`), `tc_ad_quotes3-p0.log:12` (atom `""""a""""b""""` for the written `"""a""""b"""`) |
| **Frame head text** as written, path tokens whole: `head="data\`x`"`, `head="m[1]"`, `head="k[0][1]"` | `LmP0Frame.head` | `p0.h.lm1:160` | probes `tc_ad_quoted-p0.log`, `tc_ad_slice-p0.log` |
| **Node flags** (table 0): `INACTIVE MIX POSITIONAL_SKIP SEPARATOR_AFTER DOCUMENT STRING_MARK SQUARE POSTFIX SLICE_SEPARATOR SEMICOLON_AFTER` and the private `BLANK_AFTER` | `LmP0Node.flags` | `p0.h.lm1:18–39` | probe `tc_ad_print-p0flags.log` (`[MIX]`, `[DOCUMENT]`, `[SEP]`, `[SEMICOLON]`, `[SQUARE]`) |
| **Frame flags** (table 1): `COLON COMPACT INLINE_BODY SEPARATOR_CLOSED DELIMITER_CLOSED ASSIGN SOLE_GROUP DEPTH` | `LmP0Frame.flags` | `p0.h.lm1:9–17` | probe `tc_ad_print-p0flags.log` (`{COLON INLINE}`, `{COMPACT}`, `{INLINE ASSIGN}`, `{COLON}`) |
| **Trailer flags** (table 2): `TAIL_CUTTER COLON DELIMITER_CLOSED SOLE_GROUP`; the trailer spelling text (`end`, `return`, `until`, `---`) and its body fields | `LmP0Trailer` | `p0.h.lm1:40–43`, `:153–157` | probe `tc_ad_print-p0flags.log` (`Tail cutter trailer spelling="end" fields=1 ## {CUTTER COLON}`) |
| **Separators as field marks, not nodes**: a `,` or `;` sets `SEPARATOR_AFTER` on the field before it; a `;` additionally sets `SEMICOLON_AFTER` («a semicolon closes a segment at this level»); «spacing is style, a separator is a boundary» — the separator byte itself is NOT stored | flags set in the field loop | `p0.h.lm1:21–22`, `:36–37`; `p0_parser.lm2:4341–4343`, `:4360–4364` | probe `tc_ad_print-p0flags.log` (`structure fields=1 ## [SEMICOLON]` + `atom "1" ## [SEP]`) |
| **Mix marks as real nodes in field order** (a mark between two declarations stands between them in the Structure); a mark inside a string atom is kept in the atom's `marks` Structure, one node per correct mark, with `STRING_MARK` and `atom_char` = the number of the atom's CHARACTERS before the mark | `LmP0Node.flags`, `marks`, `atom_char` | `p0.h.lm1:26–28`, `:177–181`; `p0_parser.lm2:2645` (`lm_p0_scan_string_marks`), `:8652–8659` (the print) | probe `tc_ad_print-p0flags.log` (`MIX structure fields=1` between the two `int` frames); the flags view names it in `l2_graph_tool.lm2:428–432` |
| **Nested-document membership**: a root field of a nested document (a bracket group's own items, a Mix mark's content) carries `DOCUMENT` and is passed by the outer passes; the nested document keeps its group indent/dots in the document record | `DOCUMENT`, `LmP0Document.group*` | `p0.h.lm1:23–25`, `:382–389` | probe `tc_ad_print-p0flags.log` (`frame head="color" … ## [DOCUMENT]`) |
| **Spans of every node**: offset+length in bytes and line:column (`@22+27 2:1`) — printed only by the tool's `nodes` mode; the ordinary print and the parser's own print do NOT show them | `LmP0Span` | `p0.h.lm1:132–137`; tool `l2_graph_tool.lm2:312–313`, `:399–407` | probe `tc_ad_print-p0nodes.log` |
| **Slices**: the `[...]` after a head is its own bounded level; a colon with no open question is `SLICE_SEPARATOR` (`::` is two), a third is refused; an index with neither is spliced flat | node flags | `p0.h.lm1:35`; `p0_parser.lm2:2949–2953` | read |
| **Square/postfix marks**: `SQUARE` on the `[...]` group node, `POSTFIX` on a postfix mark | node flags | `p0.h.lm1:29–30` | probe `tc_ad_slice-p0flags.log` (`Square structure … [SQUARE]`) |
| **Trailers with roles** (for the bounds mode): `end` / `return` / `until` / dash cutter, `LM_P0_TRAILER_ROLE_*` | role helpers in the parser | `p0.h.lm1:50–54`; `p0_parser.lm2:390–400` | read |
| **Boundary rows** (observation on request): one row per round/square/Mix form with `open_at close_at next_at token_at anchor_at` in root bytes — this is where «positions of return at separators» live, but only when the parse is observed; an ordinary document keeps none | `LmP0BoundaryRow/Probe` | `p0.h.lm1:200–229` (`:223–224`) | read; printed by `p0 … boundaries` (`l2_graph_tool.lm2:582–599`) |
| The **source copy itself** stays in the document (`source`, `source_length`) while the document lives — a printer can re-read the bytes of any span from it | `LmP0Document` | `p0.h.lm1:372–373` | read; the `.lm2` build releases the document after the build (`l2_graph_tool.lm2:1741–1744`) |

## 3. What the tree does NOT have

| absence | evidence | file:line | checked by |
|---|---|---|---|
| **Comments**: no node, no flag, no record anywhere in the tree; a comment exists only as a layout token during the scan (`LM_P0_LAYOUT_TOKEN_COMMENT`) and is dropped | probe `tc_ad_print.lmx` (a full-line and a tail comment) → `tc_ad_print-p0flags.log` shows exactly 4 fields, no trace; the parser's print never emits a comment line | `p0.h.lm1:78`; the whole `LmP0Node`/`LmP0Structure` have no comment field (`:146–187`) | probe + structures |
| **Blank lines and `---` separators**: no node and no surviving flag. `BLANK_AFTER` (1024U) is set on a field and then consumed while assembling the block at this level — the flag is removed from the tree (header: «Private stream boundary consumed while assembling the block at this level») | probe `tc_ad_dash.lmx` (`---` and a blank line) → `tc_ad_dash-p0flags.log`: three plain frames, no flag; `p0_parser.lm2:6480` sets it, `:2907–2939` strips it | `p0.h.lm1:38–39`; `p0_parser.lm2:2907–2939`, `:6480` | probe + code |
| **The written indent and dot level of a line**: the level is expressed by the tree shape only; no per-node level field. The indent/dot stacks are stream state (`LmP0IndentStack`, `LmP0LayoutScan`), not tree data | structures | `p0.h.lm1:242–246`, `:287–328` | read |
| **Which written form a body had** beyond the frame flags: `INLINE` vs indented lines, `COMPACT` vs block, the colon's presence — kept as flags; the exact whitespace and line breaks between fields are not kept (only spans let a printer recover them from the source copy) | flag list + spans | `p0.h.lm1:9–17`, `:132–137` | read |
| **The `,` vs `;` byte**: only the two flags distinguish them; the byte itself is not stored (a printer that lost the source cannot tell which was written when both flags are set) | the setting code stores no byte | `p0_parser.lm2:4341–4364` | read |
| **Trailer positions**: «a trailer is no node: its spelling is a copy in the document, so the tree keeps no offset for it, and its target is no node either» | the tool comment | `l2_graph_tool.lm2:601–603` | read |
| **The number/spelling normalizations**: nothing is normalized — atoms keep the written bytes (`0U`, `1.5`, quoted names); normalization happens later, in the builder | probes (`atom "0U"` in fixtures) | `p0.h.lm1:127–130` | read |
| **Mix mark binding** (which item a leading mark continues in): only the observed boundary row carries `anchor_at`, and only with the probe on; the ordinary tree has no anchor | `LmP0BoundaryRow.anchor_at` | `p0.h.lm1:210–219` | read |

## 4. Consequence for the text cycle (A + D)

The tree can give a printer: field order, raw token bytes, frame/trailer shapes, separator and Mix marks,
spans (from which line breaks and indentation can be recovered, with the source copy for exact bytes).
It cannot give: comments, blank-line and `---` boundaries, the `,`/`;` byte, the indent numbers.
So «исходник → P0 → печать» cannot restore the source's layout from the tree alone; the criterion's
«совпадение структуры, диапазонов исходных вхождений при первом разборе и позиций возврата у разделителей»
(:481) is reachable only with spans (the `nodes` view) and the boundary observation (`boundaries`),
and the comments fail already at the tree (they never reach any printer) — the same gap TEXT-CYCLE-A.md §4
records on the graph side.
