# TEXT-CYCLE H — what the kernel codec requires beyond the grammar's text cycle

Helper (C/G/H worker), 4 December 2026. Request ID: **CODER-HELPER-S5-TEXTCYCLE-20261204-S5**.
Norm: `docs/spec/kernel-implementation.ru.md` #codec (§8 «Сериализация и восстановление графа», :1121–1143) plus its
acceptance rows (:1218, :1227); complementary `docs/spec/LMX_semantics.ru.md` #source-codec (:2667–2675) and
#from-lmx-contract (:2676–2680). Purpose: separate «the grammar's text cycle» (plan
#source-roundtrip-after-parser-20261129, :483–501) from «the kernel state codec» — what §8 demands that the grammar
stage does not and cannot check.

## 1. The grammar's text cycle covers (for contrast; NOT re-enumerated below)

One process, sources → the production parser, Expression parser and common builder → `toLmx` prints a source of the
same meaning with standard formatting (skipping `{#MIX}`) → `fromLmx` rebuilds → compare nodes, field order and roles,
expressions and nesting, types, values, names, `parent` links, shared-target identity, comments; allocation addresses
may differ; positions per standard formatting (plan :483–496). The criterion adds: source ranges at the first parse
and separator return positions (plan :481), consumer trees of the common grouper, and the negative Expression cases.

## 2. The kernel §8 requirement lines BEYOND that cycle

| # | requirement | file:line |
|---|---|---|
| H1 | `sys\toLmx(@S)` saves the CURRENT graph of S: field order, EMPTY elements, shared links, CYCLES, names, parent links, typed content and absence, written receivers and written groups | kernel-implementation.ru.md:1124–1125 |
| H2 | a terminal primitive record serializes as its ordinary declaration | :1126 |
| H3 | computed receiver results are NOT silently substituted for the written record; the earlier source is not restored after explicit graph mutations; a receiver path is not a request to execute it before saving | :1126–1128 |
| H4 | saving a Thread also includes the LEGAL TABLES OF ITS ARENA, including call and native descriptors; the arena owns them, not R0's fields; they are not auto-added to an arbitrary S | :1130–1131 |
| H5 | namespace and walk maps, native stack addresses, cached expression results are NOT portable values of the source graph | :1132 |
| H6 | `sys\fromLmx` uses the common parser and builder, canonical strings and link restoration | :1133 |
| H7 | module and entry identifiers and source paths are saved INSTEAD of the previous process's machine addresses | :1134 |
| H8 | ABI-compatible ready binaries may be relinked without translation only with a MATCHING TypeRef ABI | :1135 |
| H9 | type descriptions serialize as FULL REQUIREMENTS, not old-process addresses; restore interns them, re-threads prefixes and saved TYPE refs; equal full requirements get ONE canonical address of the new context | :1136–1138 |
| H10 | native modules must match TypeRef width and alignment; the old four-byte integer-prefix ABI requires migration | :1139–1140 |
| H11 | capacity may be restored equal to length without changing the normalized type | :1140–1141 |
| H12 | a diagnostic dump that loses empty elements or unnamed cycles is NOT this codec merely because its text is readable | :1142–1143 |

Acceptance rows attached to the same contract:

| requirement | file:line |
|---|---|
| «Замыкание парсера»: empty and blank-only physical strings close on the local root; comments/literals/Mix/pairs/EOF/source coordinates keep their contracts (the grammar-side half of the boundary) | kernel-implementation.ru.md:1218 |
| «Кодек и явная компиляция»: round-trip source forms and graph identity; process-local rebinding; no automatic native invalidation; the compile/endturn and cleanup boundary | :1227 |
| The audit table's standing replacements the codec must not regress: canonical string pointers instead of numeric id codes (§4), names by actual record addresses with per-operation namespace maps (§5), one stream of arena records with type from the record's TypeRef (§2), flat Array header with existing capacity and call tables (§3.1) | :1145–1171 (§9, table from :1154), rows as cited |

## 3. The same contract in the semantics spec (complementary lines)

| requirement | file:line |
|---|---|
| `toLmx` picks the name record that restores the ORIGINAL NAME BYTES in `fromLmx`; an external `a+b` needs an explicit string name; valid empty name, two-quote name and unnamed place are kept apart | LMX_semantics.ru.md:2670 |
| The output is the WHOLE current clean graph of any Structure and any L3Thread: all written methods, Expression with square-bracket content, canonical names, comments, grouping boundaries; P0 places existing `{#MIX}` marks by anchors; without marks the output ends after the graph print; on re-read the full meaning survives, including literal contents, comments and Mix bindings; only formatting whitespace may differ; `import`/`copy`/`merge` records survive; terminal primitives restore from type+value+name; blank lines only at intended full-root document boundaries | :2672 |
| For a Thread: all arena tables incl. call tables and native descriptors (arena-owned, not R0); order and empty slots, shared links, cycles, names and typed values — a restorable CURRENT graph, not a print of a similar source; no hidden data: everything in the Structure's `void*` storage, `length`/`parent` printed from the formed text; the NAME TABLE is restored by `fromLmx` from the text; the kernel's own tables are themselves Structures of the clean graph; portable C comes via L3/L2 → L1 → C with no hidden static mirror | :2674 |
| `fromLmx(text)` — one input for the text of any Message, including an ordinary source file, and for `toLmx` output; file and memory text through the SAME P0 and builder; result names bound to the receiving process's canonical strings; restart restore on the same platform without retranslating the whole program; the result is an ordinary value (read/compose/edit/interpret at runtime, no `sys\compile`, no separate check, no endturn); the interpreter checks only reached operations; saved native descriptors bind to a ready binary module + ABI entry names, old machine addresses are not copied; L1/C paths survive as data; restore keeps value and the FULL normalized type requirement, interning equivalent descriptions and re-threading TypeRefs; a restored fixed Array has NO capacity; dynamic may take capacity=length without a reserve entry; written sizes are kept, unset ones are not guessed; attach in the same context keeps existing links per the ownership/lifetime contract | :2679 |

## 4. The separation, stated once

| side | what it proves | what it does NOT touch |
|---|---|---|
| The grammar's text cycle (plan :483–496) | the parser + builder + a graph printer round-trip in one process: structure, roles, expressions, types, values, names, parent, shared targets, comments, source ranges and separator returns | H4–H11: arena tables and call/native descriptors, native rebinding by ABI, TypeRef interning with re-threading, ABI width/alignment, capacity restore, module/entry id persistence, mutated-graph state (H1's empty slots and cycles of a graph that has been edited at runtime), H3's no-silent-substitution after explicit mutations |
| The kernel state codec (§8 #codec) | the FULL current state of a graph/thread — including what only the kernel owns — restored into a possibly new process | the grammar-stage receipts: it presumes the text cycle already holds and adds the state dimension; its failure modes (H12) are exactly the dumps that look readable but drop empty elements or unnamed cycles |

Practical consequence for the current slice: the roundtrip receipt of the criterion (plan :481) is a GRAMMAR-stage
receipt; §8's H4–H11 lines belong to the kernel stage (plan «Критерий перехода к ядру» :481 hands over to
#kernel-complete-20261127) and are not satisfied or refuted by any `p0`/`toLmx` print comparison run today.
