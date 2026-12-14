# H23: the former P0-to-graph builder and the stage-2 graph

Report for Opus (H23), from Haiku. Report only: no source, draft or document was changed. In prose the language is written as Lingvamyxa (LMX) in full on first use; the short form LMX stands alone afterwards.

**Read at:** HEAD `d58042274` (equal to `origin/main`). Between `96925e937` and this HEAD only two draft kernel modules changed in the read set (`lmx-dev/kernel-draft/kernel/calls.lm2`, `thread.lm2`). The builder, runtime, tool and parser files did not change. The draft counts below were re-run on `d58042274`.

**Labels.** [checked] = re-read or re-searched in this session. [read] = read earlier in this session, not re-verified after the context was compacted. [pass] = from a read-only pass whose output is in the companion files; not re-read line by line.

**Companion files (this folder):**
- [GRAPH-builder-map.md](GRAPH-builder-map.md): the 101 former builder units with line ranges, entries, reads of P0 records, and 277 rows of name and semantic sites [pass].
- [GRAPH-tolmx-map.md](GRAPH-tolmx-map.md): the print side, the read side, 62 runtime name and semantic sites, and 19 address-keyed side tables [pass].

## 1. Answers

1. **Where the conversion is.** The P0-to-graph conversion is `selfbuild/src/l2src/l2_graph_build.lm2` (1671 lines, 58 units). The entry is `lm_graph_build_file` (1646): it parses the file with `lm_p0_parse_file` (1658) and calls `lm_graph_build_root` (defined at 1594, called at 1668). The node dispatcher is `lm_graph_build_node` (1286). The root build ends by calling `lmx_graph_construct` (`lmx_graph_run.lm2:4525`) and `lmx_graph_preflight` (`lmx_graph_run.lm2:4718`). [checked]
2. **Names.** The builder does not call the resolver, but it does call the name table. It looks names up (`lmx_graph_name_of` at lines 176, 179, 717, 720, 1497; `lmx_graph_slot_name` at 1495) and binds names to cells (`lmx_graph_name_address` at 563, 762, 771, 778, 786, 793, 968, 1137, 1260, 1280, 1393, 1417, 1620). Its header says the builder "resolves no names" (`l2_graph_build.lm2:7–9`). Both facts hold: there is no resolution by search, but there are lookups and bindings. [checked]
3. **Semantics.** The builder makes decisions beyond grammar: frame admission, reserved-word and receiver queries, lowering of `until`, `end` and `return` trailers, declaration forms, type computation, and range refusals (section 6). [pass; several sites checked]
4. **Draft.** The draft kernel has no print, no read, and no span or diagnostic record. Its graph modules hold no record for a source Frame or boundary (`frame` occurs zero times in `graph.lm2`, `records.lm2`, `names.lm2` and `tables.lm2`; `boundary` is a local variable in `thread.lm2`). It has address-keyed tables that could hold spans or diagnostics; none is used for them. [checked]
5. **Print and read.** The former code has a print (`lmx_graph_dump`, `lmx_graph.lm2:3572–3576`). No `fromLmx` exists in any source. The only reader of text into a graph is the builder, from P0 text. The acceptance test "printed and re-read graph equals the original" is not implemented in the former code or in the draft. [checked]
6. **Marks.** `LmP0Node` has `marks` and `atom_char` in the seed header (`seed/base/src/l1src/p0.h.lm1:174–175`), and the parser writes them (`selfbuild/src/l2src/p0_parser.lm2:2534–2536`). The root header (`l1src/p0.h.lm1:124–129`) does not declare them. Which header the build reads is not checked. [checked]

## 2. Stage-2 acceptance and the former code

The acceptance text is [work_plan.md, stage 2, lines 480–486](../../../../work_plan.md#stage-2). Verbatim, with an English gloss:

- «Граф хранит всё написанное: каждый Frame, группу и границу. Конечные объявления примитивов лежат записями `{type value}`, остальное — Structure. Имена уходят в таблицу. Построитель проверяет только грамматику и имён не разрешает.»
  *The graph keeps everything written: each Frame, group and boundary. Final primitive declarations are `{type value}` records; the rest is Structure. Names go to a table. The builder checks only grammar and resolves no names.*
- «`sys\toLmx` и `sys\fromLmx` согласованы: напечатанный и снова прочитанный граф равен исходному.»
  *`sys\toLmx` and `sys\fromLmx` agree: a printed and re-read graph equals the original.*
- «`if/else/return` одного уровня остаются соседями; аналогичное нейтральное поведение действует для произвольных имён. `end` может быть обычными данными; его явное использование как инструкции проверяет семантика соответствующего контекста. Многоуровневый dedent принимается без дополнительных маркеров.»
  *Sibling `if/else/return` of one level stay siblings, with the same neutral behaviour for arbitrary names. `end` may be ordinary data; its explicit use as an instruction is checked by the semantics of its context. A multi-level dedent is accepted without extra markers.*

The first bullet's claim "resolves no names" does not describe the former builder (section 6).

## 3. The former code

### 3.1 Module map

Full table with every unit: [GRAPH-builder-map.md](GRAPH-builder-map.md), section 1. Summary:

| file | lines | units | role |
|---|---|---|---|
| `selfbuild/src/l2src/l2_graph_build.lm2` | 1671 | 58 fn | P0 tree to graph: the builder [checked] |
| `selfbuild/src/l2src/lmx_graph.lm2` | 4355 | 187 fn | graph primitives: spellings, words, ints, Lmx, name table, numbers, declarations, print (`lmx_graph_dump` 3572) [pass] |
| `selfbuild/src/l2src/lmx_graph_run.lm2` | 11970 | 355 fn | construction (4525), preflight (3816–4757), execution [pass; 4525 and 4718 checked] |
| `selfbuild/src/l2src/l2_frontend_graph.lm2` | 1507 | 39 fn, 4 sub | graph to C writer; calls the builder at 1423 [checked]. It reads no P0 node (its header, lines 6–8) |
| `selfbuild/src/l2src/l2_graph_tool.lm2` | 5227 | 109 fn, 30 sub | drivers: source build (2735), run FILE (2914), dump text (4477), parts check (4544) [pass] |
| `selfbuild/src/l2src/lmx_graph_copy_owned.lm2` | 4637 | 106 fn | copy and merge of graphs [pass] |
| `selfbuild/src/l2src/convert.lm2` | 126 | table | primitive conversion table, no functions; not read by the builder [pass] |
| `selfbuild/src/l2src/lmx_gc_graph.lm2` | 626 | 18 fn | graph collection [pass] |
| `selfbuild/src/l2src/l2_graph_retype.lm2` | 648 | 20 fn | retype tool [pass] |

The P0-to-graph conversion is therefore three layers: the builder (`l2_graph_build.lm2`), the graph primitives it calls (`lmx_graph.lm2`), and the construction and preflight that close the graph (`lmx_graph_run.lm2`, 4525–4757).

### 3.2 Entry points and callers

| entry | line | takes → produces | calls inside |
|---|---|---|---|
| `lm_graph_build_file` | `l2_graph_build.lm2:1646` | path → root Lmx | `lm_p0_parse_file` (1658); `lm_graph_build_root` (1668) [checked] |
| `lm_graph_build_root` | `:1594` | P0 document → root Lmx | `lm_p0_document_root` (1597); root fields (1604–1621); `lmx_graph_construct` (1634); `lmx_graph_preflight` (1636) [pass] |
| `lm_graph_build_node` | `:1286` | one P0 node → one Lmx or cell | dispatch on the node kind (1304, 1336, 1430) [pass] |
| `lm_graph_build_indexed` | `:627` | selector text → expression | `lm_p0_parse_bytes` (634) [pass] |
| `lm_graph_build_typed_composition` | `:1191` | type text → type reference | `lm_p0_parse_bytes` (1199) [pass] |

Callers: `lm_compiler_graph_translate` in `l2_frontend_graph.lm2:1423` [checked]; `lm_graph_build_sources` in `l2_graph_tool.lm2:2757` and `:2841`, and `lm_graph_check_parts_build` at `:4535` [pass].

The builder re-enters the P0 parser at two points (`lm_graph_build_indexed` and `lm_graph_build_typed_composition`), so it is not a pure consumer of a finished tree.

### 3.3 Reads of P0 records

The builder reads all ten P0 record kinds of `seed/base/src/l1src/p0.h.lm1`: Document, Node, NodeAs, Structure, Field, Frame, Trailer, Text, Span and Diagnostic. It never reads `marks` (grep) [pass]. The per-kind read table with lines is in [GRAPH-builder-map.md](GRAPH-builder-map.md), section 2.

## 4. The draft's representation of each P0 output type

The draft is `lmx-dev/kernel-draft/kernel`. The graph module (`graph.lm2`, 72 lines, group `Graph`) holds the parent, owner-index and copy writes (`arena_parent_count` 4, `arena_owner_index_value` 28, `arena_source_source_index_destination_destination_index_count` 45) [checked]. It holds no P0 kind and no source record. The representation is spread over `records.lm2`, `names.lm2`, `types.lm2`, `tables.lm2` and `layout.lm2`.

| P0 type | fields in the former tree | where the draft holds it | status |
|---|---|---|---|
| `LmP0Document` | root, diagnostics, source, token and tree arenas, probe | `layout.lm2`, `KernelRootFields` (15–45): root tables `names`, `slot_names`, `declarations`, `native`, `comments`, `reserves`, `absents`, `canonical`, `owner`, `thread`, and others [read] | partial: no document record; source and diagnostics are not kept |
| `LmP0Node` | kind, flags, span, as, marks, atom_char | one `{type value}` record. No kind field: the type comes from the record's prefix (`records.lm2`, group `value`, 74–82) [read for the prefix] | partial: flags, span, marks and atom_char are missing |
| `LmP0NodeAs` | structure, frame or atom | the payload: a Structure (`records.lm2`, `arena_description_parent_count`, 83–120); a number or characters, from the family table (`types.lm2`, `arena_to_ref_lmx`, 317–371) [checked]; or a named Structure in a slot (`names.lm2`, `arena_structure_slot`, 147–198) [checked] | partial |
| `LmP0Structure` | first_field, last_field, field_count (a linked list) | a Structure with parent, length and storage (`records.lm2`, 83–120) [checked]. Storage is an array, not a list [read] | partial: no linked list |
| `LmP0Field` | value, next | an element of storage by index (`records.lm2`, `owner_index_to_ref`, 129–136) [checked] | partial: no `next` link |
| `LmP0Frame` | head, body, via | the head name is a slot in `slot_names` (`names.lm2`, `arena_slot`, 58–127) and a declaration in `declarations` (`names.lm2`, 128–146) [checked]; the body is a Structure | partial: `via` is missing |
| `LmP0Trailer` | spelling, body, flags | none. `end`, `until` and `return` are ordinary nodes under the 6 December clarification ([work_plan.md](../../../../work_plan.md#parser-semantic-closure-20261206)) | missing by rule |
| `LmP0Text` | data, length | the canonical spelling in the names table (`names.lm2`, `arena_bytes_count`, 4–57) [checked]; characters family in `types.lm2` | partial |
| `LmP0Span` | line, column, offset, length | none | missing |
| `LmP0Diagnostic` | code, line, column, message | none | missing |

The name table interns each spelling once (`names.lm2:4–57`) [read]. The family table (`types.lm2`, `arena_to_ref_lmx`, 317–371) gives each primitive type its root row. Whether every final primitive declaration of the acceptance becomes a `{type value}` record is not checked.

## 5. Spans, diagnostics and address-keyed tables

**Former code.**
- Span: `LmP0Node.span` (`@: LmP0Span span` in the seed header). It is written in `lm_p0_group_segments` (`p0_parser.lm2:2203–2206`: line, column, offset, length) [checked].
- The builder reads spans in two ways. Type adjacency uses `offset` and `length` (`l2_graph_build.lm2:974`) [checked]. Messages use `line` and `column`: the char-range message at `:1175` [checked], and the slice, conditional, bare-assignment and operand-depth messages at `:1302`, `:1307`, `:1316` and `:1339` [pass].
- Diagnostics: `LmP0Document` keeps them. `lm_p0_set_diagnostic` (`p0_parser.lm2:1062`, a `sub:`) writes one [checked]. The builder prints the first one as `graph: PATH:LINE:COL: MESSAGE` (`l2_graph_build.lm2:1660–1662`) and prints `graph: PATH: cannot read or parse` when there is none (`:1665`) [checked]. The tool reads diagnostics at `l2_graph_tool.lm2:2833–2836` and `:2986–2996` [pass].
- The frontend has no span or diagnostic field. Its header says that no P0 tree is read after the construction (`l2_frontend_graph.lm2:6–8`) [checked].

**Draft.**
- No span or diagnostic record. A search for `span`, `diagnostic`, `column` and `offset` in `kernel` and `tests` finds six lines, all allocation arithmetic (`arena.lm2:144–145`, `records.lm2:25–31`) [checked].
- Address-keyed tables exist:
  - `Tables\head_key\find` (`tables.lm2:104–118`): a list of head, record, key, value and next. The key is compared by address [checked].
  - `native` (`tables.lm2:38–47`) and `comment` (`:48–52`), both inside `Tables\arena_key` (34–63) [checked]. `native` also has `native_row`; `comment` returns `roots\comments` by lookup.
  - Root `reserves` (`layout.lm2:53–56`, `KernelReserveFields`) [checked].
  - `declarations` (`names.lm2:128–146`) and `slot_names` (`names.lm2:58–127`) [checked].
- Use counts on the current tree, outside each table's own module: `Tables\arena_key` 20, `Names\arena_slot` 24, `Names\arena_structure` 13, `Records\value\type_of` 47 [checked].
- `comments` is written and read by the checkpoint and collection paths (`checkpoint.lm2:27`, `:73`; `collection.lm2:251`) and written by `tests/graph_tables.lm2:56` [checked]. It associates an address with a value. It holds no spans.

**Answer for stage 2.** The draft has a side table keyed by address, and `head_key` gives a list of such entries that could carry spans or diagnostics. Neither the draft nor the former code stores spans or diagnostics that way. Whether spans and diagnostics live on the node, in a side table, or nowhere in the clean graph is Opus's decision (section 9, question 1).

## 6. Where the builder resolves names or decides semantics

Each group gives the sites; the full row list (277 rows, with what each site does) is in [GRAPH-builder-map.md](GRAPH-builder-map.md), section 3.

- **(a) Name table: lookups and bindings** [checked for the call lines in section 1.2]. The lookup `lmx_graph_name_of` (`lmx_graph.lm2:844–854`) returns the spelling of an address. `lmx_graph_slot_name` (`:872–886`) returns the name a slot answers to. Bindings go through `lmx_graph_name_address` (`:819–841`).
- **(b) Frame admission** [pass]. `lm_graph_frame_admitted` (`l2_graph_build.lm2:867–909`): refuses a Frame headed by `node` (882–883); refuses heads `end` and `until` as not attached to a Frame (886–888); refuses a colon Frame whose first atom is `node` for some heads (890–893); requires the end trailer to hold one active field (895–899); checks the end target against the head or the first name (900–908).
- **(c) Trailer lowering** [pass]. `lm_graph_until_tail` (423–428) and `lm_graph_build_post` (430–444) wrap a condition and body into an `until` Lmx. `lm_graph_return_tail` (449–453) and `lm_graph_build_return` (457–467) handle `return`. `lm_graph_block_item` (1438–1455) decides which Frames are named blocks; `lm_graph_build_fields` lowers `until` (1532–1559). Under the 6 December rule (no trailer role; `until` behaves like `end`; semantics attaches the preceding block), these are the sites whose meaning changes.
- **(d) Reserved words and receivers** [pass]. Operator precedence compares reserved-word identity (`:200–217`). Receivers are decided by `lmx_graph_declaration_receiver` (`:181`, `:1466`), `lmx_graph_language_receiver` (`:184`, `:1570`) and `lmx_graph_primitive_receiver` (`:949`). The reserved words are set at `lmx_graph.lm2:227–303` [checked for line 227].
- **(e) Declaration forms and typed places** [pass]. `lm_graph_build_place` (735–796), `lm_graph_build_typed_place` (938–971), and typed composition (1191–1284). Declared names are bound at 762–795, 968 and 1280.
- **(f) Type computation** [pass]. `lm_graph_build_type_reference` (1003–1132) computes dimensions, pointer depth and base type; `lm_graph_make_type` (1134–1155) composes and normalises the recipe, through `lmx_graph_normalize_array_type` (`lmx_graph_run.lm2:6361`).
- **(g) Range refusals** [pass]. An int literal must fit INT_MAX (`lm_graph_int_literal`, 111–136). Char literals are checked against the char row (1162–1189; message at 1175 [checked]). Other numbers go through `lmx_graph_number` (1324–1331), where a status code can refuse them.
- **(h) Operator grouping** [pass]. `lm_graph_build_power` (200–217) and `lm_graph_build_expression` (311–419) build the operator tree by precedence. This is grammar in form; whether it stays in the builder is Opus's question.
- **(i) Build-time parser calls** [pass]. `lm_graph_build_indexed` (627–649) and `lm_graph_build_typed_composition` (1191–1204) call `lm_p0_parse_bytes`.
- **(j) Whole-graph checks** [pass]. `lmx_graph_construct` (`lmx_graph_run.lm2:4525–4714`) and `lmx_graph_preflight` (4718–4757), with helpers at 3816–4110 (`lmx_graph_preflight_written`, `_places`, `_scope`, and others). The builder calls both at 1634 and 1636.
- **(k) The writer resolves names as well** [checked for the header; pass for the rows]. `l2_frontend_graph.lm2:6–8` says names are "resolved here, by the addresses of their spellings, in tables of this translation only". The functions that do it include `lm_compiler_graph_callee` (832–845, decides the call form), `lm_compiler_graph_declaration` (268–325, classifies block fields) and `lm_compiler_graph_import` (443–528, fills door roles).

**Finding.** The stage-2 sentence "the builder checks only grammar and resolves no names" (`work_plan.md` lines 480–482) does not describe the former builder. It checks grammar, makes the decisions in (b) to (g), looks names up and binds them (a), and hands the result to construction and preflight (j). The writer resolves names too (k), as its own header says.

## 7. Print and read

**Print** [checked unless marked].
- `lmx_graph_dump` (`lmx_graph.lm2:3572–3576`) prints the text of the root's fields. Its marked form (3579–3588) prints between `GRAPH-<mark>-BEGIN` and `GRAPH-<mark>-END` lines.
- The tool driver `lm_graph_dump_text` (`l2_graph_tool.lm2:4477–4510`) prints into a scratch file and returns the bytes. `lm_graph_run_file` (2914–2952) prints the graph before and after a run [pass].

**Read.**
- No `fromLmx` in any source. Only three comments name it: `lmx_graph.lm2:3`, `lmx_ids.lm2:7` and `lmx_ids.lm2:204` [checked by `git grep`].
- The printed form is meant to be read again as L2: the comment at `lmx_graph.lm2:3041` says "read again, the text makes the same record" [checked].
- The one print and read pair in code is the `sys\descriptor(` form: printed at `lmx_graph.lm2:2920`, read by the builder at `l2_graph_build.lm2:1352–1353` [pass].

**Examples and documents.** `sys\fromLmx` appears on 21 lines: `tests/draft_examples` 2, `tests/doc_examples` 17, `tests/history` 2 [checked by `git grep`]. No tool runs them: `draft_examples` appears in `tools`, `selfbuild` and `lmx-dev` only in redesign documents [checked].

**Tests.** No test prints a graph and reads it back. The nearest is `lm_graph_check_parts_file` (`l2_graph_tool.lm2:4544–4688`), which compares two prints with `strcmp` (4642) [checked]. The `tests/parser` expectations compare printed files [pass].

**Draft.** No print and no read: a search for `toLmx`, `fromLmx`, `to_lmx`, `from_lmx`, `serializ` and `printed` in `kernel` and `tests` finds nothing [checked]. `graph_transfer.lm2` (424 lines, `GraphTransfer`) copies graphs between arenas by their roots [checked]. It moves memory; it does not print text.

## 8. Marks and atom_char

- The seed header `seed/base/src/l1src/p0.h.lm1` declares `marks` (`@: LmP0Structure marks`, line 174) and `atom_char` (`size_t: atom_char`, line 175) on `LmP0Node`. Their comment says the marks are the correct marks inside a string atom, kept as MIX nodes with the flag `LM_P0_NODE_STRING_MARK` [checked].
- The root header `l1src/p0.h.lm1` declares `LmP0Node` with kind, flags, span and as only (lines 124–129) [checked].
- The parser writes `atom_node\marks` (`p0_parser.lm2:2534–2536`) [checked]. The tool reads `item\marks` at `l2_graph_tool.lm2:3195` and `:3462` [checked]; at `:3515`, `:4027` and `:4142` [pass]. The builder never reads `marks` [pass].
- `INVENTORY.md:56` lists `marks` on `LmP0Node` [pass]. The two headers disagree; which one the build reads is not checked.

## 9. Open questions for Opus

These are decisions. This report does not answer them.

1. **Spans and diagnostics.** Are they fields of the node, or entries of an address-keyed table (`Tables\head_key` exists)? A table would need a key that survives a transfer; the transfer code (`graph_transfer.lm2`) copies by root. Which key?
2. **Semantic sites.** Which of the sites in section 6 (b) to (j) move out of the builder into the semantic stage? In particular: the `until` and `end` lowering (6c) under the 6 December rule, and frame admission (6b). Sites (h) and (f) are grammar or type meaning, and need a decision too.
3. **Read side of `sys\fromLmx`.** Either the printed text is parsed by P0 and built by the builder (the printed form is meant to be read as L2), or a separate reader is written. The stage-2 test needs one of them; neither exists.
4. **Marks and atom_char.** Are string marks written content that the clean graph must keep? First settle which header the build reads (section 8).
5. **Still open from before.** The merges with the draft's `Arena` and `Memory` groups, and the old C type names inside group names (the questions you noted earlier).

## 10. Verification and limits

- **Checked in this session:** the entry, dispatch and construct lines; the frontend header; the print entry; the absence of `fromLmx`; the example counts; the draft's line ranges, headers and use counts on `d58042274`; the span and diagnostic search; the builder's name-table call lines; the two `LmP0Node` headers and the parser's marks writes.
- **From the passes, not re-read:** the 101-unit table, the 277 builder rows, the 62 runtime rows, the 19 side-table rows, the per-file unit counts, `tests/parser/current/expectations.json:3296–3334`, and `selfbuild/tools/build.lm2:3968–4027`.
- **Not done:** no build, no run of the builder or the printer, no compile, and no change to any source or document.

## 11. Files

New in this folder: `GRAPH.md` (this report), `GRAPH-builder-map.md` (the builder pass, section by section), `GRAPH-tolmx-map.md` (the print, read and runtime pass).
