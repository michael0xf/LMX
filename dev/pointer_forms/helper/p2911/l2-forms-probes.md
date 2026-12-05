# L2 forms probes — CODER-HELPER-CORPUS-MIGRATION-20261204-13

Question: per L1-header declaration kind (C records, constants, fnptrs, external
prototypes — the example class `lmx_arena_blocks.h.lm1`), does an L2 equivalent
exist (perhaps by another path), and what exactly does the translator do.

Stage: linux-s5-15, feh01 l2trans. Scratch: WSL /tmp/l2forms/p*/ (units, OUT.lm1,
OUT.h.lm1, run logs). No builds, no commits, nothing written in the tree except
this receipt.

## The launch form (route correction, verified)

`tools/l2/build.lm2` (bld_machine_module) passes NO driver prefix, but the stage
frontend is hosted by the runtime driver: its bundle declares
`opus-linux-s5-15-feh01/launch.txt` = `0 entry 0 --`
(selfbuild/tools/build.lm2 `bld_frontend_launch`, line 111: "the driver words
`0 entry 0 --` of the frontend hosted by the runtime, before the frontend's own
words"). Without the prefix the driver gives the translator an empty program
argv and every run dies in the usage refusal
("l2_eternal_driver: exit 1, expected 0"). The working form, cwd = stage src:

```
l2trans.exe 0 entry 0 -- --library --machine probe [--header OUT.h.lm1] \
    UNIT.lm2 l2src/convert.lm2 l2src/primitive.lm2 OUT.lm1
```

## Receipt table

| Probe | Unit form | Answer | Generated L1 / header lines (verbatim) | Conclusion |
|---|---|---|---|---|
| p0 baseline | `fn: probe () int` + `return: 0`, `--machine probe --header` | exit 0, `l2_eternal_driver: 42 checks, 0 roots` | OUT.lm1: `fn: probe () int` / `    return: 0` / `end: probe`; OUT.h.lm1: `prototype:` / `    fn: probe () int` / `end: prototype` | harness green; exports' prototypes go to the header, .lm1 predefs it (`predef: "OUT.h.lm1"`) |
| P1 record, L1 spelling `@:` fields | unit-level `LmxArenaBlock:` block, fields `@: void base` … , fn param `(@: LmxArenaBlock node)` | `UNIT.lm2:4:5: unknown type`, detail `frame=@` | none | in an L2 field line the bare `@` is read as the type word; the L1 field spelling `@: T name` is not L2 |
| P1 fields in L2 spelling | same head, fields `@void: base` / `size_t: n` / `unsigned: class`, `end: LmxArenaBlock` | fields + close parse; next refusal at the fn line | none | the L2 field spellings are accepted; `end: <Name>` is the accepted close for a `Name:` head |
| P1 param `(@: LmxArenaBlock node)` | same, param untyped-@ | `9:12: unknown type`, detail `frame=@LmxArenaBlock` — with typed-@ spelling `(@LmxArenaBlock: blk)` the type is ACCEPTED, then `9:28: node is a word of the language: a program cannot bind it` | none | the record head DOES register a type name usable in signatures; `node` is a reserved word in L2 (the call parameter) — renamed `blk` |
| P1 final gate | record + `fn: probe (@LmxArenaBlock: blk) size_t` / `return: blk\n` | `UNIT.lm2:1:1: a machine module declares a named Structure: it has no graph to hold it` | none — no OUT.lm1, no OUT.h.lm1 | THE ANSWER: a machine module cannot declare a named Structure record at all; the whole-unit gate refuses it |
| P1b self-pointer field | field `@LmxArenaBlock: next` (record unreferenced by the fn) | the SAME 1:1 machine-module gate (no per-field error) | none | the self-pointer field parses; the gate still refuses the record |
| P1c fnptr-typed field | predef lmx.h.lm1, field `c.LmxEntry: dispose` + `@LmxArenaBlock: next` | the SAME 1:1 gate | none | a field of fnptr type (via a predef'd L1 fnptr) parses; the gate still refuses the record |
| P1d record via predef, field read | predef `l2src/lmx.h.lm1`; `fn: probe (@c.VoidArray: arr) size_t` / `return: arr\size` | exit 0 | OUT.lm1: `fn: probe (@: VoidArray l2_p0_0_arr) size_t` / `    return: l2_p0_0_arr\size`; OUT.h.lm1: `predef: "l2src/lmx.h.lm1"` + prototype with the same param | the only live path: the record stays in an L1 header (predef), L2 reads fields by `\`; the generated header carries the predef, not the record |
| P2 `Model:` head | `Model: LmxArenaBlock` + fields, close tried `end: LmxArenaBlock` | `3:1: end target does not match close target`, detail `frame=Model` | none | the close of a `Model:` block names the HEAD word |
| P2 close `end: Model` | same block, then fn param `(@LmxArenaBlock: blk)` | `9:12: unknown type`, detail `frame=@LmxArenaBlock` | none | the `Model:` head registers NO type name (unlike the bare `Name:` head) |
| P2b Model unreferenced | Model block + `fn: probe () size_t` | `UNIT2.lm2:1:1: a machine module declares a named Structure: it has no graph to hold it` | none | same machine-module gate; `Model:` gives no L2 record either |
| P3 `int: NAME value` | two top-level `int: LMX_ARENA_BLOCKS_OK 0` / `int: LMX_ARENA_BLOCKS_INVALID 1`; `return: c.LMX_ARENA_BLOCKS_OK` | `3:1: a machine module's root runs a statement: it has no entry to run it`, detail `frame=int` | none | a top-level `type: name value` line is a root STATEMENT; a machine module refuses it — the catalog-constant form has no machine-module form |
| P3b bare read | same + `return: LMX_ARENA_BLOCKS_OK` | same root-statement refusal | none | as above |
| P3c `define:` + c. read | `define: LMX_ARENA_BLOCKS_OK 0` etc.; `return: c.LMX_ARENA_BLOCKS_OK` | exit 0 | OUT.lm1: `fn: probe () int` / `    return: c.LMX_ARENA_BLOCKS_OK`; OUT.h.lm1: `define: LMX_ARENA_BLOCKS_OK 0` / `define: LMX_ARENA_BLOCKS_INVALID 1` | the machine-module constant form is `define:`; with --header the defines land in the header (→ C `#define` via l1trans) and the read goes through the c. door |
| P3d `define:` + bare read | same defines; `return: LMX_ARENA_BLOCKS_OK`; no --header | exit 0 | OUT.lm1 carries the defines inline (`define: LMX_ARENA_BLOCKS_OK 0` …) before the fn; `    return: LMX_ARENA_BLOCKS_OK` | the bare read also resolves — the module's own defines are in scope without `c.` |
| P4a bodyless `fn:` | `fn: probe_external (int: v) int` (no body) + call `probe_external(7)` | `6:13: not callable`, detail `frame=probe_external` | none | a bodyless unit fn gives no callable; the call error fires before the unit gate |
| P4b unit `prototype:` block | `prototype:` / `    fn: probe_external (int: v) int` / `end: prototype`; call | `8:13: unknown method`, detail `frame=probe_external` | none | a unit-level `prototype:` block registers nothing callable in L2 — the L1 prototype block is not an L2 export form |
| P4c predef prototype + c. call | predef `l2src/lmx.h.lm1`; `return: c.lmx_msg_poll_abort()` | exit 0 | OUT.lm1: `    return: c.lmx_msg_poll_abort()`; OUT.h.lm1: `predef: "l2src/lmx.h.lm1"` + own prototype | the working external-prototype path: predef an L1 header, call through the c. door |
| P4d bodyless fn + record param | `fn: probe_external (@c.Lmx: blk) int` + `c.probe_external(blk)` | `3:1: a method of a machine module is not a function with a body at its root: it has no graph to hold it`, detail `frame=fn` | none | the bodyless unit fn itself is refused by the machine-module gate (P4a's call error had masked it) |
| P4e predef prototype, bare call | predef lmx.h.lm1; `return: lmx_msg_poll_abort()` (no c.) | exit 0 | OUT.lm1: `    return: lmx_msg_poll_abort()` | a prototype that comes from a predef'd header is callable bare; the generated L1 keeps the bare C name |
| P4f bodyless fn, int param | `fn: probe_external (int: v) int` + `c.probe_external(7)` | `3:1: a method of a machine module is not a function with a body at its root: it has no graph to hold it` | none | confirms P4d: no bodyless extern declarations in a machine module |
| P4g fn with body, NOT in --machine | `fn: probe_helper (int: v) int` with body + call; only `--machine probe` | exit 0 | OUT.lm1: `prototype:` / `    fn: probe_helper (int: l2_p0_0_v) int` / `end: prototype` then the body, and the call lowers to temps (`int: l2_t0 (7)` / `int: l2_t1` / `l2_t1: probe_helper(l2_t0)`); the module header exports only `probe` | a fn with a body outside the machine list is a module-internal L1 fn; only --machine exports reach the header |
| P5 task spelling | `LmxArenaBlockDisposer: :: (@: void base; size_t: n) void` | `3:28: unknown type`, detail `frame=@` | none | the L1 fnptr spelling is not L2 (the `@` type word again) |
| P5b L2 spelling | `LmxArenaBlockDisposer: :: (@void: base; size_t: n) void` | `3:24: unsupported body`, detail `atom=::` | none | the signature constructor `::` is refused: unsupported body — recorded AS-IS |
| P5c `fnptr:` head | `fnptr: LmxArenaBlockDisposer (@void: base; size_t: n) void` | `3:55: unsupported body`, detail `atom=void` | none | the L1 `fnptr:` head is refused in L2 as well |
| P6 --header and the record | P1/P2 runs all passed --header | no header produced — every record form is refused before output; nothing lands in OUT.h.lm1 | — | the record cannot reach the generated header from L2; it reaches C only through a predef'd L1 header (P1d, P4c) |

## The C view of constants — mechanism (P3 precedent)

- `l2src/lmx_list_owned.lm2:11-16`: `define: LMX_LIST_OK 0` … — the live
  machine-module constant form, read in the same module as `c.LMX_LIST_OK`.
  Its generated `l2src/lmx_list_owned.h.lm1:7-8` carries the same `define:`
  lines, and the C header `headers/l2src/lmx_list_owned.lm1.h:9-10` has
  `#define LMX_LIST_OK 0` ("generated by l1trans from
  l2src/lmx_list_owned.h.lm1").
- `l2src/lmx_walk.h.lm1:134` `define: LMX_WALK_OK 0` →
  `headers/l2src/lmx_walk.lm1.h:9` `#define LMX_WALK_OK 0`. There is no
  `lmx_walk.lm2`: the header is a maintained L1 input.
- `primitive.lm2` / `convert.lm2` emit no C: they are `table:` sources the
  translator reads at translation time (their rows name receivers such as
  `lm_stg_convert_i8_i16`, machine fns of `convert_impl.lm2`).

## Book findings

1. Structure-in-DATA record norm — `docs/spec/LMX_semantics.en.md:789`
   (html copy identical): "`Model: x` inside `Holder` declares a Structure
   named `Model` whose content is the atom `x`; it is neither a declaration of
   a variable `x` of type `Model` nor a place without a value." Same-named
   Structures are separate occurrences; a Structure requirement in a TYPE head
   is prefix-only (`@Model: p`). The machine-module restriction the probes hit
   is the translation contract of `docs/spec/L2_spec_en.md` §20 (line 1081):
   "a machine L2 function may be exported with a direct C-compatible entry…
   Maintained sources stay L2/L3 and their L1/C is generated" — a machine
   module has no graph, hence the gate "a machine module declares a named
   Structure: it has no graph to hold it".
2. Valueless field — admissible as typed absence.
   `docs/spec/LMX_semantics.en.md:764`: "Unary `int: x` describes place `x`
   with an `int` requirement and no invented initial value: it declares one
   place." … "An uninitialized graph place contains only the distinct TypeRef
   `uninit:int`, with `sizeof(value) = 0`". Line 381: "A non-Array declaration
   admitting absence and written without a value contains only the TypeRef
   `uninit:T`, with zero value bytes and no reserved T cell, and is recovered
   as `int: x` in the same way." Line 770: "`int: x`, `@: p`, and `@T: p`
   preserve uninitialized absence when no value is supplied." So a field
   `size_t: n` without a value is an `uninit:size_t` place, not an error.
3. Flat descriptor — `docs/spec/kernel-implementation.en.md:379`, §3.1
   "The flat descriptor": the header is `parent` (`@Lmx: parent`), `length`
   (`size_t: length`), `storage` (`@: storage`); "Structure storage holds
   `void *` addresses of arena-record values" and "Its name table maps names
   to **slot addresses**, not the addresses held there." The section describes
   the runtime Lmx layout in C types; the C `struct` spellings of concrete
   records (`struct: VoidArray`, `struct: Lmx` …) live in the maintained L1
   header `l2src/lmx.h.lm1` (written by `decl_lmx`, tools/l2/build.lm2), not in
   the book.

## Bottom line for the migration design

- Record (`struct:`): NO L2 form in a machine module (P1/P2 gate). The record
  stays in an L1 header, consumed by `predef:`; L2 then types params as
  `@c.Record: name` and reads fields by `\` (P1d) — the astra_port/abi-twin
  pattern already in use.
- Constants (`define:`): the L2 form exists — unit-level `define: NAME value`;
  readable bare or through `c.`; lands in the generated header → C `#define`
  (P3c/P3d). The catalog form `int: NAME value` is a root statement and is
  refused in a machine module (P3/P3b).
- External prototypes (`prototype:`): no L2 form — bodyless fns are refused
  (P4d/P4f), a unit `prototype:` block registers nothing (P4b). The path is
  predef + bare or `c.` call (P4c/P4e). A fn WITH a body outside --machine is
  a module-internal L1 fn (P4g).
- Fnptr (`fnptr:` / `NAME: ::`): no L2 form — "unsupported body" (P5b/P5c).
  Predef-only.
