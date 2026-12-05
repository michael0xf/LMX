# TEXT-CYCLE D — the P0 «tree → text» print (`lm_p0_dump*`), its canonical formatting rules

Helper (A/B/D worker), 4 December 2026. Request ID: **CODER-HELPER-S5-TEXTCYCLE-20261204-S5**.
Norm: plan #source-roundtrip-after-parser-20261129 (:483–496); `projects/graph-input.md:45` (the P0 document
owns source, tree, diagnostics); `steps/tolmx-receivers-20261117.md` (the tree print as the builder's input
record). Companions: TEXT-CYCLE-A.md (graph printers), TEXT-CYCLE-B.md (tree keeps/lacks).

## Sources read (ACTIVE COPY)

| file | role | checked by |
|---|---|---|
| `dev/pointer_forms/sonnet/src/l2src/p0_parser.lm2` | all `lm_p0_dump*` functions | shadow_check SHADOWED == tree-win == tree-linux (byte-equal, `cmp`) |
| `seed/linux/base/src/l1src/p0.h.lm1` | `LmP0Dump`, `LmP0DumpFrame`, the `LM_P0_DUMP_*` phases | shadow_check «from base»; `cmp` == `build2/opus-lw/stage-coder-ptrfix01/src/l1src/p0.h.lm1` |
| `dev/pointer_forms/sonnet/s5/src/l2src/l2_graph_tool.lm2` | the consumer (`p0` mode 0 prints the dump byte for byte; modes 1/2 re-render with tails) | SHADOWED == both trees |

Probes: `dev/pointer_forms/helper/p2911/probes/textcycle-ad/*.log` (binary
`build2/opus-lw/stage-coder-ptrfix01/opus-coder-ptrfix01-graph02/graph_trans-prod.exe`, `-- p0 FILE [flags|nodes]`).
Line numbers below are the ACTIVE copy of `p0_parser.lm2` (8812 lines); the file carries the original
`parser.lm1` line in a comment above each function.

## 1. The function inventory

| function | file:line | original | role |
|---|---|---|---|
| `lm_p0_node_kind_class_name` | `p0_parser.lm2:85–95` | — | the class names: `structure`, `frame`, `atom`, `disabled`, else `unknown` |
| `lm_p0_dump_append_size` | `:965–978` | parser.lm1:801 | decimal size into the buffer (reversed digits, `0` for zero) |
| `lm_p0_dump_append_field_count_line` | `:981–985` | parser.lm1:818 | ` fields=<N>\n` |
| `lm_p0_dump_reserve` | `:8493–8515` | parser.lm1:4521 | grow `LmP0Dump` (data/length/capacity/failed, `p0.h.lm1:403–408`) |
| `lm_p0_dump_append` / `lm_p0_dump_append_cstr` | `:8518–8529` | parser.lm1:4543/4551 | append bytes / NUL-terminated |
| `lm_p0_dump_indent` | `:8532–8539` | parser.lm1:4555 | **2 spaces per indent level** |
| `lm_p0_dump_text` | `:8542–8548` | parser.lm1:4564 | a text in double quotes, **raw bytes, no escaping** |
| `lm_p0_dump_frame_new` | `:8551–8559` | parser.lm1:4571 | a walk frame (`LmP0DumpFrame`, phase+indent, `p0.h.lm1:410–417`) |
| `lm_p0_dump_push_frame` / `push_node` / `push_structure` / `push_trailer` | `:8562–8607` | parser.lm1:4580–4611 | the explicit stack (`LM_P0_DUMP_NODE 1, STRUCTURE 2, TRAILER 3`, `p0.h.lm1:97–99`) |
| `lm_p0_dump_stack_new` / `stack_delete` | `:8610–8626` | parser.lm1:4621/4629 | the `LmOwnPtrStack` of the walk |
| `lm_p0_dump_run` | `:8629–8749` | parser.lm1:4637 | the walker — all the formatting lives here (§2) |
| `lm_p0_dump_node` | `:8752–8766` | parser.lm1:4736 | walk one node at an indent |
| `lm_p0_dump_new` / `take_data` / `delete` | `:8769–8791` | parser.lm1:4751–4766 | buffer lifecycle |
| `lm_p0_dump_alloc(document)` | `:8794–8812` | parser.lm1:4774 | the entry: an empty string for a document without a root; otherwise the whole tree as one owned NUL-terminated string; 0 when the walk failed |

## 2. The canonical formatting rules (all in `lm_p0_dump_run` unless noted)

| rule | file:line | checked by |
|---|---|---|
| **Order**: one line per node in field order; a Structure prints its line first, then its fields indented, then its trailer indented (pushed before the structure, so the trailer prints after the body) | `:8670–8675` (push order `:8673`) | probe `tc_ad_print-p0.log` (`Tail cutter trailer` after `Case`'s fields) |
| **Indent** = 2 spaces per level; the root at 0, its fields at 1 (the tool's renderer uses the same 2 spaces, `l2_graph_tool.lm2:409–415`) | `:8532–8539`, indent increments `:8673`, `:8684`, `:8693`, `:8743` | every p0 probe |
| **Prefix words before the class name**, in this order: `Inactive `, `MIX ` (and, for a string mark, `at <atom_char> `), `PositionalSkip `, `Square `, `Postfix ` — **no `SliceSeparator` word in the parser's own print** | `:8648–8669` | probe `tc_ad_print-p0flags.log`; the tool's renderer adds `SliceSeparator ` (`l2_graph_tool.lm2:439–440`) — a difference between the two prints |
| **Structure line**: `<prefix>structure fields=<N>` | `:8670–8672` | every probe |
| **Frame line**: `<prefix>frame head="<raw head bytes>" body=structure fields=<N>` — the head in quotes, raw; `body=structure` is the fixed class name, not a pointer | `:8677–8683` | probe `tc_ad_quoted-p0.log` (`head="data\`x`"`) |
| **Atom line**: `<prefix>atom "<raw atom bytes>"` — **no escaping**: a quote inside the text is printed as itself, so the output is unambiguous only because the reader knows the rule | `:8688–8692` (`lm_p0_dump_text` `:8542–8548`) | probe: atom `""""a""""b""""` for the written `"""a""""b"""` |
| **Disabled line**: `disabled "<raw text>"` (no marks structure) | `:8697–8701` | read |
| **Unknown kind**: `<class> kind=<number>` | `:8702–8706` | read |
| **Atom's string marks**: after the atom line, its `marks` Structure at indent+1 (one `MIX at N` line per mark, in the order of the text) | `:8693–8695` | read; the marks scanner `:2645` |
| **Trailer line**: `Tail cutter trailer spelling="<text>" fields=<N>` when `TAIL_CUTTER`, else `Trailer spelling="<text>" fields=<N>`; its body fields at indent+1. The trailer prints **only when it exists**; a 0 trailer prints nothing | `:8724–8746` (`:8733–8734`) | probe `tc_ad_print-p0.log` (`Tail cutter trailer spelling="end" fields=1`) |
| **Fields with a 0 value node are skipped silently** (`while field != 0 && field\value = 0: next`) — an empty slot leaves no trace | `:8711–8717` | read |
| **Empty document**: `lm_p0_dump_alloc` of a rootless document gives the empty string, not an error | `:8794–8802` | read |
| **Failure**: any push/allocation failure sets `dump\failed`, and `lm_p0_dump_alloc` answers 0 | `:8638–8640`, `:8761–8764`, `:8803–8806` | read |

## 3. What the print shows and what it hides

| fact | file:line | checked by |
|---|---|---|
| The ordinary print (tool mode 0) is this dump **byte for byte** («Without flags and nodes the print is the parser's own, byte for byte») | `l2_graph_tool.lm2:504–505`, `:543–546` | read + probe `tc_ad_print.log` |
| Hidden in every mode: comments, blank lines, `---`, the `,`/`;` byte, indent/dot numbers, trailer offsets — the tree has none of them (TEXT-CYCLE-B §3) | — | TEXT-CYCLE-B |
| The `flags` mode adds, after the text ` ##`, the node flags in `[]` and the Frame/trailer flags in `{}` — names from the three tables (`lm_graph_flag_name`); `nodes` adds the span `@offset+length line:column` before them; everything before ` ##` is the ordinary line — except the added `SliceSeparator ` prefix word | `l2_graph_tool.lm2:309–314`, `:318–369`, `:398–441` | probes `tc_ad_print-p0flags.log`, `tc_ad_print-p0nodes.log` |
| The P0 tree print is the builder's INPUT record: the builder reads the tree, not this text; the text is for the record of a slice and the parser suite | `l2_graph_tool.lm2:284–286` | norm (`projects/graph-input.md:45–47`) |

## 4. Roundtrip reading of this print

The print is **not** a language text and is not meant to re-read: it is the parser's own view (`head="…"`
quoted forms, `fields=N` counts, prefix words). The roundtrip «исходник → P0 → печать → P0» of the criterion
(:481) therefore cannot run through `lm_p0_dump*`; its receipt format is the `nodes`/`boundaries` views
(spans and boundary rows) plus structure comparison (`lm_graph_p0_same_*` in the tool, `:985–1140`), not a
re-parse of the dump. «Норма молчит» on a canonical text form of the P0 tree; the only canonical text of the
cycle is the graph print (TEXT-CYCLE-A), which is the `toLmx` stand-in.
