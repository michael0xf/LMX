# Old-ABI architecture census (request CODER-HELPER-CORPUS-MIGRATION-20261204-13)

Target: `C:\Nyasha_Planet\lingvamyxa_old_worked_version\` (the old worked LMX
version; architecture reference only — current repo norms do not govern it).
Restructured per the coder's priority addendum: constants, records, fnptr +
prototypes, invocation, today's gap first, in that depth; the remaining
sections compressed behind them. Every claim carries file:line and a verbatim
quote.

The governing rule of the whole architecture —
`Lingvamyxa_lm1_to_lm2_inventory.txt:10-17`:

    The current rule is:

        L2 registry and predef modules hold ABI/data facts; retired registry-loader
        paths are compatibility fallbacks only.
        L2 sources explicitly import or predefine the needed ABI sources.
        L2 prelude receivers consume the active namespace and print ANSI C.
        `lm1/build/*.lm1.c` is the portable generated L1 snapshot kept in Git.
        Root `lm1/*.lm1.*` public headers are no longer a source dependency.

and `:70-72`:

    The receiver calls are ordinary source-level requests. They do not include a
    root `lm1/*.lm1.h` file. They inspect the active namespace/relation cache and
    emit the ANSI C prelude needed by the generated C unit.

---

## P1. HOW CONSTANTS PRINTED THERE

Two constant channels, two receivers.

### P1.1 `constant` — `constant.backend` + `constant.value` → `#define NAME VALUE`

Data shape, `lm2/own_abi.lm2:80-122` (DATA file; pure tables):

    table:
        source
        name: `constant.backend`
        columns: (class: class) (class: backend)
        rows:
                 LM_OWN_EDGE_BORROWED    c.define
                 LM_OWN_EDGE_OWNED       c.define
                 LM_OWN_EDGE_LAZY_OWNED  c.define
                 LM_OWN_EDGE_EXTERNAL    c.define
                 LM_MESSAGE_THREAD_NEW       c.define
                 ...
    end: `constant.backend`

    table:
        source
        name: `constant.value`
        columns: (class: class) (int: value)
        rows:
                 LM_OWN_EDGE_BORROWED    1
                 LM_OWN_EDGE_OWNED       2
                 LM_OWN_EDGE_LAZY_OWNED  3
                 LM_OWN_EDGE_EXTERNAL    4
                 LM_MESSAGE_THREAD_NEW       0
                 ...
    end: `constant.value`

(second copy with parser constants `LM_P0_NODE_STRUCTURE 1 … LM_P0_TRAILER_TAIL_CUTTER 1U`,
`lm2/parser_abi.lm2:31-67`).

Receiver invocation: the bare atom line `constant` at unit root (see P4) binds
through the registry table `receiver.atom.statement`
(`lm2/trans_registry.lm2:748-764`, DATA) to
`lm_trans_atom_statement_emit_constant_prelude`
(`lm2/trans_l1_statement.lm2:12492-12500`, CODE), which is a five-line shim:

    fn: lm_trans_atom_statement_emit_constant_prelude (
        FILE: file
        const: LmP0Node: node
        unsigned: indent
        LmTransNamespace: namespace_
    ) int
        c.LM_UNUSED(node)
        c.LM_UNUSED(indent)
    return: lm_trans_emit_l4_constant_defines(lm_trans_prelude_file(file), namespace_)

Implementation of the printer: `lm_trans_emit_l4_constant_defines`
(`lm2/trans_l1_l4_registry.lm2:1000-1053`, CODE), with name collection in
`lm_trans_registry_collect_constant_define_names` (`:930-998`). The exact
mechanism:

- Names: read the `constant.backend` table rows from the active registry view
  (`:949-952`: `row_count: lm_registry_view_table_row_count(view, "constant.backend")`;
  `view_row: lm_registry_view_table_row_at(view, "constant.backend", i)`);
  keep only rows whose backend payload is exactly `c.define`
  (`:959`: `c.strcmp(backend, "c.define") = 0`); the key must be a declared
  class, else refused (`:981`:
  `"trans L4 constant error: constant.backend key %s is not a class\n"`).
- Value per name: exact lookup in the same view
  (`:1027`: `value_view_row: lm_registry_view_lookup_exact(view, name, "constant.value")`);
  typed payload decode through
  `lm_trans_registry_source_path_n2_named_typed_value(namespace_, "constant.value", "class", "class", "value", "int", value_row)`
  (`:1032`). A missing value is a hard error (`:1040`:
  `"trans L4 constant error: %s requires constant.value\n"`).
- Print (`:1043`, the one line that makes C):

        if: lm_trans_put(file, "#define ") != 0 || lm_trans_emit_identifier(file, lm_trans_text_from_cstr(name)) != 0 || lm_trans_put(file, " ") != 0 || lm_trans_put(file, value) != 0 || lm_trans_put(file, "\n") != 0

Verbatim table → C: `LM_OWN_EDGE_BORROWED` (backend `c.define`, value `1`)
→ the line `#define LM_OWN_EDGE_BORROWED 1`. Order of the emitted block:
insertion order of the collected names; a trailing blank line after a
non-empty block (`:1048-1050`).

### P1.2 `define` — `define.value` → `#define KEY VALUE` (macro-parameterized keys allowed)

Data shape — `define.value` keys may carry a parameter list, values are the
replacement text. Fixture `tests/fixtures/l2_predef_registry.lm2:1-8`:

    table:
        source
        name: `define.value`
        columns: (class: class) (@: char value)
        rows:
                 `LmTestPredefFunction(value)`  "((value) + 1)"
                 `LmTestPredefCleanup(value)`   "((void)(value))"
    end: `define.value`

Registry declaration of the role: `lm2/core.lm2:51` (`define.value  relation`)
and `lm2/trans_registry.lm2:83`.

Receiver: bare atom `define` → `lm_trans_atom_statement_emit_define_prelude`
(`lm2/trans_l1_statement.lm2:12502-12510`) →
`lm_trans_emit_l4_define_table` (`lm2/trans_l1_l4_registry.lm2:1055-1089`):

- rows: `row_count: lm_registry_view_table_row_count(view, "define.value")`
  (`:1068`), `lm_registry_view_table_row_at(view, "define.value", i)` (`:1071`);
- value decode: `lm_trans_registry_source_path_n2_named_typed_value(namespace_, "define.value", "class", "class", "value", "char", row)`
  (`:1076`);
- print (`:1078-1083`):

        if: lm_trans_put(file, "#define ") != 0 || lm_trans_emit_identifier(file, lm_trans_text_from_cstr(view_row\key)) != 0
            return: 1
        if: value != 0 && value[0] != '\0' && (lm_trans_put(file, " ") != 0 || lm_trans_put(file, value) != 0)
            return: 1
        if: lm_trans_put(file, "\n") != 0
            return: 1

Verbatim table → C: key `LmTestPredefFunction(value)`, value `((value) + 1)`
→ `#define LmTestPredefFunction(value) ((value) + 1)`. An empty value prints a
bare object-like `#define KEY`.

Related conditional-constant test (constants visible to `ifdef:` conditions),
`tests/trans_l4_constant_source_rows.lm2:96-105`:

    ifdef:
        `defined(LM_TEST_CONSTANT_NONE)`:
            fn: lm_test_constant_none_defined () int
                return: 1
        default:
            ...
    end: ifdef

---

## P2. HOW RECORDS PRINTED (`layout`)

### P2.1 The five role tables per class

A record is expressed ONLY as data: five `(class: class)`-keyed tables plus a
backend tag. Verbatim, `lm2/parser_abi.lm2:113-145` (LmP0Text):

    table:
        source
        name: `LmP0Text.field.class`
        columns: (class: class) (class: field)
        rows:
                 data    char
                 length  size_t
    end: `LmP0Text.field.class`

    table:
        source
        name: `LmP0Text.field.index`
        columns: (class: class) (size_t: index)
        rows:
                 data    0
                 length  1
    end: `LmP0Text.field.index`

    table:
        source
        name: `LmP0Text.field.address-depth`
        columns: (class: class) (size_t: depth)
        rows:
                 data   1
    end: `LmP0Text.field.address-depth`

    table:
        source
        name: `LmP0Text.field.const`
        columns: (class: class) (int: value)
        rows:
                 data   1
    end: `LmP0Text.field.const`

Semantics: `.field.class` = the field's type; `.field.index` = the explicit
order (declaration order in the tables is NOT used); `.field.address-depth` =
pointer depth (one `*` per unit); `.field.const` = the `const` qualifier;
array bounds = `.field.array-count` — `lm2/parser_abi.lm2:191-197`:

    table:
        source
        name: `LmP0Diagnostic.field.array-count`
        columns: (class: class) (size_t: count)
        rows:
                 message  256
    end: `LmP0Diagnostic.field.array-count`

(second live example `lm2/registry_source_loader_abi.lm2:123-129`:
`descriptors  16`). A function-typed field is a field whose class names an
entry of the `functionPointerType` table — `lm2/own_abi.lm2:199-208`:

    table:
        source
        name: `LmOwnPtrStack.field.class`
        columns: (class: class) (class: field)
        rows:
                 items        void
                 count        size_t
                 capacity     size_t
                 delete_item  LmOwnDelete
    end: `LmOwnPtrStack.field.class`

with `LmOwnDelete` declared `fn: LmOwnDelete (@: void object) void`
(`lm2/own_abi.lm2:24`) and marked in `functionPointerType` (`:14`).

### P2.2 The backend tag: `layout.backend` (+ `forward.backend` consistency)

`lm2/own_abi.lm2:124-146` (excerpt):

    table:
        source
        name: `layout.backend`
        columns: (class: class) (class: backend)
        rows:
                 LmSlice                    c.struct
                 LmOwnPtrStack              c.struct
                 ...
                 LmOwnArena                 c.named-struct
                 LmHostThread               c.named-struct
                 ...
    end: `layout.backend`

`c.struct` = anonymous `typedef struct Name { … } Name;`; `c.named-struct` =
tag-only `struct Name { … };`; `c.union` / `c.named-union` likewise. A
`forward.backend` row (c.struct/c.union) for the same name makes the definition
keep the tag (`struct Name { … };`) instead of the typedef, and a tag conflict
is refused (`lm2/trans_l1_l4_registry.lm2:821-824`:
`"trans L4 layout error: layout %s conflicts with its forward tag backend\n"`).
`class.reference-base` (`lm2/own_abi.lm2:148-171`, row `LmOwnArena 1`) marks
which classes are reference bases.

### P2.3 The printing mechanism, step by step

Receiver: bare atom `layout` → shim
`lm_trans_atom_statement_emit_layout_prelude`
(`lm2/trans_l1_statement.lm2:12482-12490`) →
`lm_trans_emit_l4_layout_typedefs` (`lm2/trans_l1_l4_registry.lm2:900-928`):

- collects the layout names from the active namespace
  (`lm_trans_registry_collect_layout_names`, `:165`);
- prints `#include <stddef.h>\n\n` once, before the first definition
  (`:914`: `if: i = 0U && lm_trans_put(file, "#include <stddef.h>\n\n") != 0`);
- per name calls `lm_trans_emit_layout_definition` (`:770-898`).

`lm_trans_emit_layout_definition`:

1. backend: `lm_registry_view_lookup_exact(view, layout_name, "layout.backend")`
   (`:798`) or relation stack (`:801-804`); unsupported backend refused
   (`:806-809`: `"trans L4 layout error: layout %s has unsupported layout.backend\n"`).
2. forward/backend tag consistency (see P2.2).
3. prefix (`:826-844`): `c.struct` + forward → `"struct "`; `c.struct`
   without forward → `"typedef struct "`; `c.named-struct` → `"struct "`;
   `c.union`/`c.named-union` analogously.
4. head: `lm_trans_put(target_file, prefix)` + identifier + `" {\n"`
   (`:856-863`).
5. fields: `lm_trans_emit_layout_fields` (`:704-755`) — collect
   (`lm_trans_collect_layout_fields`, `:733`), sort by `.field.index`
   (`lm_trans_sort_layout_fields`, `:736`), emit each via
   `lm_trans_emit_layout_field` (`:749`); an empty struct prints
   `unsigned char lm_lmx_empty_structure;` (`:741`).
6. close (`:877-893`): with a forward → `};\n` (tag definition);
   `c.struct`/`c.union` without forward → `" } "` + name + `;\n` (anonymous
   typedef); else `};\n`.

Field printing (`lm_trans_emit_abi_typed_name`,
`lm2/trans_l1_l4_registry.lm2:1372-1404`): `const ` first if flagged (`:1380`);
type name from `class.c.projection` via `lm_trans_emit_type_name` (`:1386`);
pointer depth from `lm_trans_effective_address_depth`
(`lm2/trans_l1_expr.lm2:1584`) — one `*` per unit (`:1392-1397`); then the
field name.

Verbatim table → C (composed from the emitters above): the LmSlice tables
(`layout.backend` row `LmSlice c.struct`; fields `ptr` void depth 1 index 0,
`length` size_t index 1) print

    typedef struct LmSlice {
        void *ptr;
        size_t length;
    } LmSlice;

— exactly the shape of the retired hand-written `lm1/own.lm1.h:9-14`
(recovered from git, commit before `8c6c40b`):

    typedef struct LmOwnPtrStack {
        void **items;
        size_t count;
        size_t capacity;
        LmOwnDelete delete_item;
    } LmOwnPtrStack;

Alignment: no role expresses alignment, padding or offsetof anywhere in the
old codebase or the four rule documents — field order is the explicit
`.field.index` number and the C compiler's default alignment does the rest.

---

## P3. FNPTR AND EXTERNAL PROTOTYPES

### P3.1 `functionPointerType` + `fn:` → typedefs (the `fn` receiver)

Data: the marker table + the signature string. `lm2/registry_source_loader_abi.lm2:12-32`:

    table:
        source
        name: functionPointerType
        columns: (class: class) (int: value)
        rows:
                 LmRegistrySourcePushTableRow       1
                 LmRegistrySourcePushColumnMetadata 1
                 LmRegistrySourceJoinTable          1
                 LmRegistrySourceFrameIndexRule     1
    end: functionPointerType

    table:
        source
        name: `fn.thread-context.managed`
        columns: (class: class) (int: value)
        rows:
                 LmRegistrySourcePushTableRow       1
                 LmRegistrySourcePushColumnMetadata 1
                 LmRegistrySourceJoinTable          1
                 LmRegistrySourceFrameIndexRule     1
    end: `fn.thread-context.managed`

signatures `:34-47` (two shown):

    fn: LmRegistrySourceFrameIndexRule (
        const: LmRegistrySourceLoader: loader
        @: void context
        const: LmP0Frame: frame
        @: size_t out_index
    ) int

    fn: LmRegistrySourcePushTableRow (
        @: void context
        const: LmP0Text: table_name
        @: LmRegistrySourceColumn columns
        size_t: column_count
        const: @: LmP0Node cells
    ) int

(`fn.thread-context.none` is the opposite marker —
`tests/fixtures/l2_predef_registry.lm2:11-15`.)

Receiver: bare atom `fn` → shim
`lm_trans_atom_statement_emit_fn_prelude`
(`lm2/trans_l1_statement.lm2:12542-12550`) →
`lm_trans_emit_l4_fn_descriptors` (`lm2/trans_l1_l4_registry.lm2:2570-2571`):

    fn: lm_trans_emit_l4_fn_descriptors (FILE: file; const: (LmTransNamespace: namespace_)) int
    return: lm_trans_emit_l4_function_pointer_type_typedefs(file, namespace_)

which collects the names from BOTH `functionPointerType` payload forms
(`:2552`:
`lm_trans_registry_collect_source_relation_names(names, namespace_, "functionPointerType", "value", "functionPointerType", 1)`
and the `"row"` variant) and prints one typedef per name via
`lm_trans_emit_l4_function_pointer_type_name` (`:2559`). Membership test:
`lm_trans_l4_is_function_pointer_type` (`:1354-1370`) — a name is a fnptr iff
it has a `functionPointerType` `value` or `row` fact.

Note the division of labor: the `fn` receiver prints ONLY the function-pointer
typedefs; plain functions belong to `prototype`.

### P3.2 `fn:` descriptors → prototypes (the `prototype` receiver)

Receiver: bare atom `prototype` → shim
`lm_trans_atom_statement_emit_prototype_prelude`
(`lm2/trans_l1_statement.lm2:12532-12540`) →
`lm_trans_emit_l4_prototypes` (`lm2/trans_l1_l4_registry.lm2:2032-2058`):

- collect every `fn` descriptor fact
  (`:2040`:
  `lm_trans_registry_collect_source_relation_names(names, namespace_, "fn", "descriptor", "fn", 1)`);
- skip fnptr names (`:2047`: `if: lm_trans_l4_is_function_pointer_type(namespace_, name) = 0`);
- per name, `lm_trans_emit_l4_prototype_name` (`:1969-2030`), whose decisions
  are all table reads:
  - kind: `lm_trans_namespace_class_kind_value` — `procedure` ⇒ `void` return
    (`:1983`, `:2002`), otherwise the return type comes from the `fn:`'s
    return descriptor (`lm_trans_emit_abi_return_type`, `:2004`);
  - `fn.external` (`lm2/parser_abi.lm2:380-404`): external ⇒ NO `static`
    (`:2000`: `is_external = 0 && lm_trans_put_file_scope_static(file)`) and the
    name printed as a parenthesized declarator (`:2010-2015`:
    `is_external && lm_trans_put(file, "(")` … identifier …
    `is_external && lm_trans_put(file, ")")`);
  - `fn.thread-context.managed` ⇒ leading parameter
    `struct LmMessageThread *lm_lmx_message_thread` (`:2018-2023`);
  - params from `lm_trans_collect_abi_params` (`:1998`); close `");\n"`
    (`:2026`).

Verbatim data → C:

    lm2/parser_abi.lm2:432, 385:
        fn: lm_p0_parse_string (const: @(char source); @: LmP0Document out_document) int
        (… lm_p0_parse_string 1 in `fn.external` …)

prints the prototype line for `lm_p0_parse_string` from the same descriptor —
`static`-less (external), parameter list decoded from the signature (`const`
payloads, `@` = one pointer). A non-external fn would gain the `static`
prefix; a `procedure` (`sub`) returns `void`; a thread-context fn gains the
leading `struct LmMessageThread *lm_lmx_message_thread`.

---

## P4. HOW RECEIVERS WERE INVOKED FROM A UNIT

### P4.1 The exact prelude line forms

Form A — bare atom lines at unit root. Canonical request block, verbatim
`Lingvamyxa_lm1_to_lm2_inventory.txt:57-68`:

    For example, a source that needs the parser ABI loads the ABI tables and then
    calls the receivers:

        predef: "lm2/own_abi.lm2"
        predef: "lm2/parser_abi.lm2"
        include
        alias
        forward
        constant
        fn
        layout
        prototype

Live test copies (dozens of files open exactly this way), e.g.
`tests/trans_anonymous_structure.lm2:1-8`:

    predef: "lm2/own_abi.lm2"
    include
    alias
    forward
    constant
    fn
    layout
    prototype

One word per line, no arguments, no colon. The full set of atoms is the
`receiver.atom.statement` table (13 entries: the 11 + `guard`, `extern_c`),
with the canonical emission order recorded separately as data —
`lm2/trans_registry.lm2:766-782`:

    table:
        source
        name: `loadHeaders.item`
        columns: (class: class) (size_t: index)
        rows:
                 include    0
                 define     1
                 os         2
                 ifdef      3
                 forward    4
                 alias      5
                 constant   6
                 layout     7
                 fn         8
                 prototype  9
                 unit       10
    end: `loadHeaders.item`

Form B — a named sequence: a `prelude.sequence` table names a sequence, a
`<NAME>.item` table gives the index order. `tests/fixtures/l2_predef_registry.lm2:22-47`:

    table:
        source
        name: `predefHeaders.item`
        columns: (class: class) (size_t: index)
        rows:
                 "include"  0
                 "fn"       1
    end: `predefHeaders.item`

    table:
        source
        name: `prelude.sequence`
        columns: (class: class) (int: value)
        rows:
                 "predefHeaders"  1
    end: `prelude.sequence`

A sequence name is itself invocable as a bare atom
(`tests/trans_invalid_l2_load_headers_source_missing_index.lm2:6,18`:
`loadHeaders  lm_trans_atom_statement_emit_sequence_prelude` in the binding
table and the bare line `loadHeaders` at `:18`).

### P4.2 The translation flow that ran them

1. P0 builds the unit's Structures; the bare words are ordinary ATOM nodes —
   receivers are NOT lexical keywords (`Lingvamyxa_parser_P0_receiver_abi.txt:32-35`:
   "`fn` is a registered receiver. It is not a lexical keyword and it is not a
   special parser production.").
2. At emission the atom resolves through the registry, not code:
   `lm_trans_lower_atom_statement` (`lm2/trans_l1_statement.lm2:12843-12863`)
   calls `lm_trans_atom_statement_receiver_binding(atom)` → the
   `receiver.atom.statement` table (`lm2/trans_registry.lm2:748-764`) →
   `lm_trans_atom_statement_binding_handler` (`:12826-12841`) resolves the
   binding to a `LmTransAtomStatementHandler`. Unknown binding refused
   (`:12861`: `"trans registry error: unknown atom statement binding %s\n"`).
3. The handler is one of the 13 five-line shims
   (`lm2/trans_l1_statement.lm2:12452-12572`); each discards the node and
   writes to `lm_trans_prelude_file(file)` — the output unit's separate prelude
   FILE* (`lm1/build/trans.lm1.c:1561`: `FILE * prelude_file;`; accessor at
   `:5065`), i.e. the prelude lands before/above the body in the generated C
   unit.
4. Sequence form: `lm_trans_emit_atom_statement_sequence`
   (`lm2/trans_l1_statement.lm2:12723-12786`) reads the item count
   (`lm_trans_sequence_item_count`), then for each index
   `lm_trans_sequence_item_at_index` and re-dispatches through the same
   `receiver.atom.statement` binding with a synthetic ATOM node
   (`:12776-12781`); recursion into nested sequences is refused
   (`:12771`). Every sequence named in `prelude.sequence` also runs
   automatically via `lm_trans_emit_configured_prelude_sequences`
   (`:12798-12824`), invoked from `lm2/trans_l1_l4_registry.lm2:4254`.
5. os/ifdef take their branch bodies from registry tables named `os`/`ifdef`
   (key = branch name, payload node = body), read by
   `lm_trans_registry_condition_row_count`/`_row_at`
   (`lm2/trans_l1_top_level.lm2:3836-3999`) and wrapped into C preprocessor
   text by `lm_trans_emit_l2_registry_os_table` (`:4366-4455`) /
   `lm_trans_emit_l2_registry_ifdef_table` (`:4457-`): `#if`/`#elif`/`#else`/
   `#endif`, `default` must be last (`:4419`), duplicate default refused
   (`:4404`), unknown os branch refused (`:4415`). Branch name → condition:
   `lm_trans_os_condition` (`:3213-3220`): win → `defined(_WIN32)`,
   mac → `defined(__APPLE__)`, unix → `defined(__unix__)`.

Where implemented (CODE vs DATA), in one place:

- CODE: `lm2/trans_l1_statement.lm2:12452-12796` (shims + sequence driver),
  `lm2/trans_l1_l4_registry.lm2` (constant 1000, define 1055, layout 704/770/900,
  alias 1750, forward 1867, prototypes 1969/2032, fnptr 1354/2544/2570, unit
  2644), `lm2/trans_l1_top_level.lm2` (os 3213/4366, ifdef 3222/4457, include
  4718), `lm2/trans_l1_namespace.lm2:3558` (`lm_trans_emit_type_name`,
  consumer of `class.c.projection`), `lm2/trans_l1_expr.lm2:4415-4434`
  (`cast.target` gate), `lm2/trans_l1_expr.lm2:1584` (address depth).
- DATA: `lm2/trans_registry.lm2`, `lm2/parser_registry.lm2`,
  `lm2/registry_source_loader_abi.lm2`, `lm2/core.lm2`, `lm2/own_abi.lm2`,
  `lm2/parser_abi.lm2` — all pure `table:`/`fn:` declarations (no bodies).
- Generated snapshot: `lm1/build/trans.lm1.c` (2.8 MB) is the generated C of
  the CODE side — kept in Git as the portable bootstrap source.

---

## P5. WHAT TODAY'S LINE LACKS (per receiver, against the four named locations)

What exists today:

- table reading: `table:` sources are built before translation —
  `selfbuild/src/l2src/l2_frontend_emit.lm2:1449-1451`:

      # The program (steps/table-receiver.md §8, Q46): the source and the files named after it at the call.
      # Their source tables -- a `table:` with `source` first, wherever it stands in any of them -- are built
      # now, before anything is translated; a question of the translator asks them by name when it comes.

  (`c.lm_compiler_program_tables(root, in_path)` at `:1459`). Live tables:
  `selfbuild/src/l2src/primitive.lm2:12-52` (`primitive.description` — the
  descendant of the old `class.semantic`/`class.range`/`class.c.projection`
  family) and `selfbuild/src/l2src/convert.lm2:1-45` (`primitive.convert`).
  Where tables live is still an open question, recorded in the data:
  `primitive.lm2:10-11`:

      # Where the translator's tables live is open (Q46); until then this file is read beside the source, as
      # convert.lm2 is.

- `--header`: `selfbuild/tools/build.lm2:1167-1170` + `:1203-1206` —

      # ... With header != 0 the prototypes of
      # its exports go to l2src/STEM.h.lm1 (--header FILE); without, the module declares all its functions at its top (an
      # L1 header may declare them too).

      a[n] := "--header"
      a[n + 1] := txt_path(src, txt_cat3("l2src/", stem, ".h.lm1"))

  producing per-module header twins that other modules `predef:` —
  `selfbuild/src/l2src/l2_receiving_source.lm2:6-7`:

      predef: "l2src/l2_application.h.lm1"
      predef: "l2src/l2_receiving_source_abi.h.lm1"

  (twins exist: `l2_receiving_source_abi.h.lm1` = `predef:` + a `prototype:`
  block of 9 `fn:` lines; also `l2_consumer_uses_abi.h.lm1`,
  `l2_machine_types_abi.h.lm1`, `lmx_posix_abi.h.lm1`; 521 tracked
  `*.h.lm1`).

- `decl_write`/`decl_*`: `selfbuild/tools/build.lm2:1230-1279` `decl_lmx`
  (invoked `decl_write(source, 56)` at `:938`; siblings `decl_arena_blocks:1283`,
  `decl_arena:1294`, `decl_types:1384`, `decl_gc:1468`, `decl_implements:1487`,
  …) — each prints the module's `.h.lm1` by literal `c.fputs` of L1 text, and
  the text already exercises every L1 declaration receiver (`struct: Lmx`,
  `enum: LmxType`, `fnptr: LmxEntry () void`,
  `fnptr: LmxScalarInit (@: void cell) int`, `define: LMX_POOL_ROLE_PLAIN 0`,
  `prototype: … end: prototype`). This is the current analog of the old
  prelude — but authored as build-tool string literals, not table data.

- libc layer: generated `build2/application-script-sandbox/l3-io-e3429fedb/src/l1src/libc_abi.lm1` —
  `include: "<stdio.h>" "<stdlib.h>" "<string.h>"` + bodyless `fn:`
  declarations mapping onto libc symbols.

- sys receivers: `docs/core_catalog/core/system_receivers.lmx` (check,
  checkL3, translate, compile, …; status
  `NORMATIVE_SYSTEM_CONTRACT; IMPLEMENTATION_NOT_VERIFIED`) — graph services,
  not C-prelude emitters.

The per-receiver gap (old receiver → what today's four locations already
provide / what is missing):

| old receiver | exists today | missing to print it from L2 tables |
|---|---|---|
| `constant` | nothing reads a constant role | `constant.backend` + `constant.value` role tables + the `#define` emitter (`trans_l1_l4_registry.lm2:1000-1053` is the model); constants today are literals inside `decl_*` text |
| `define` | `define:` appears only as literal text in `decl_lmx` output | the `define.value` role (key may be macro-parameterized) + emitter (`:1055-1089`) |
| `layout` | `struct:` L1 receiver form exists (used in `decl_*` text); frontend has no field-role family | the five role tables (`.field.class/.index/.address-depth/.const/.array-count`), `layout.backend` (struct/named-struct/union/named-union), `class.reference-base`, forward-consistency check, and the emitter chain collect → sort by index → prefix by backend → `} NAME;` (`:704-928`) |
| `fn` (fnptr) | `fnptr:` L1 receiver form exists (used in `decl_lmx:1252-1254`) | the `functionPointerType` role + `fn.thread-context.managed/.none` markers + typedef emitter (`:2544-2571`) |
| `prototype` | `--header` emits prototypes of the module's OWN exports (`build.lm2:1167-1170`) | the cross-module prototype emitter consuming the active namespace: `fn` descriptor facts, skip fnptrs, `fn.external` (no `static`, `(name)` declarator), thread-context first parameter, `procedure` ⇒ `void` (`:1969-2058`) |
| `include` | includes are literal strings in `decl_*` text and `libc_abi.lm1` | the `include` role table (name → `"<stdio.h>"`) + emitter (`trans_l1_top_level.lm2:4718-4772`) |
| `os` | translation-time branch selection exists (`l2_frontend_emit.lm2:1453-1458`, `lm_compiler_os_target/os_branch_for`) — only the selected branch is read; no C conditional text | the `os` table → `#if defined(_WIN32)/#elif defined(__APPLE__)/#elif defined(__unix__)/#else/#endif` emitter (`:3213-3220, 4366-4455`) |
| `ifdef` | `ifdef:` exists as a translation-time selector | the table `ifdef` → `#if <token>` emitter (`:4457-`) |
| `forward` | nothing | `forward.backend` role + `typedef struct NAME NAME;` emitter (`:1867-1934`) + tag-consistency refusal |
| `alias` | literal `type: LmxArray struct Lmx` lines in `decl_lmx` text | `alias.backend`/`alias.target`(+`.address-depth`/`.const`) roles + typedef emitter (`:1750-1834`) |
| `unit` | nothing | `unit.backend`/`unit.payload` + emitter (`:2644-2709`) |

Cross-cutting gaps: (a) a prelude output stream distinct from the body (old
`lm_trans_prelude_file`); (b) a data-configured emission order
(`prelude.sequence` + `<NAME>.item`); (c) data-driven receiver binding (old
`receiver.atom.statement` — today atom names are resolved in code). The
plumbing direction is right already (`STEM.h.lm1` twins + `predef:`), so the
work is "turn the 11 emitters into consumers of role tables", not new
artifact plumbing.

---

## Compressed remainder

### Old table expression forms (beyond P1–P3)

- Alias: `alias.backend` (`c.typedef`) + `alias.target` + optional
  `alias.target.address-depth`/`.const` — `lm2/own_abi.lm2:39-55`:
  `LmOwnEdgeKind  c.typedef` / `LmOwnEdgeKind  int` → `typedef int LmOwnEdgeKind;`;
  missing target refused (`trans_l1_l4_registry.lm2:1795`).
- Forward: `forward.backend` with exactly `c.struct`/`c.union` —
  `lm2/own_abi.lm2:57-78` (16 rows); unsupported backend refused
  (`trans_l1_l4_registry.lm2:1919`).
- Enum: NO enum role. Enumerated values are `constant.backend`/`constant.value`
  rows (`LM_P0_NODE_STRUCTURE 1..4`, `lm2/parser_abi.lm2:31-67`);
  `c.enum` exists only as a class kind + statement receiver for source-level
  tagged declarations (`lm2/trans_registry.lm2:8,636,724` →
  `lm_trans_statement_emit_c_tagged_declaration`,
  `lm2/trans_l1_statement.lm2:5861-5898`).
- cast allow-list: `cast.target` (`lm2/trans_registry.lm2:854-993`), enforced
  by `lm_trans_cast_type_is_allowed` (`lm2/trans_l1_expr.lm2:4418-4434`) — a
  target is legal iff it has `class.range` or `cast.target` data.
- Class → C spelling: `class.c.projection` (`lm2/trans_registry.lm2:349-378`:
  `uchar "unsigned char"`, `Boolean int8_t`, `u64 uint64_t`, …) consumed by
  `lm_trans_emit_type_name` (`lm2/trans_l1_namespace.lm2:3578-3580`).
  Siblings: `class.spelling` (`:248-266`), `class.semantic` (`:184-214`),
  `class.range` (`:216-245`), `core.c.include` (`:380-391`), `printf.format`
  (`:268-280`).

### §3 The four rule documents (compressed to what bears on layout)

- `ansi_c_type_projection_instruction.lm1.txt` — §1 Main Rule: "the L1
  translator should prefer ordinary ANSI C structs and typed pointers for
  concrete normalized types" (`:48-49`); §2 ModelSpec/BehaviorSpec split
  (`:57-66`); §3 the `lm1_emit_struct_decl` projection method and the
  `typedef struct LmPlant { double height; int32_t age; } LmPlant;` example
  (`:87-124`); §4 the field matrix (`:128-158`) — `[] Plant` lowers to
  `LmPlant *plants; size_t plants_count;`; registry-query rule
  (`:23-33`): type checking "lives in Lingvamyxa registry tables … caches/
  materialized views of registry data, not a second source of semantic truth."
- `struct_refactoring.txt` — §0 (`:24-40`): chunk =
  `sizeof(descriptor-ref) + sum of slot sizes`; "C typedefs, C function symbols
  and `class` / `layout.backend` tables are backend artifacts, never source
  values."; §2 breaks (`:212-268`): per-name typedef as ontology, tables as
  ontology, extra address depth, N typedefs; §3.1.1 (`:336-353`): array = one
  descriptor + one rectangular `d0×d1×…` backing, "Index = offset", no
  per-element descriptor; §3.5: `u\foo` "is not `u->foo` in a named typedef".
- `memory_model_development_plan.txt` — §1 (`:20-42`): arena ownership,
  `return` publishes the exact reference, edges OWNED/BORROWED/LAZY_OWNED/
  EXTERNAL/TRANSFERRED, "L2 may expose raw addresses, unchecked index,
  allocators, atomics. L3 excludes those machine operations but is not a
  sandbox."; §2: pthread/Win32/single providers; G8 (`:166-172`) array views
  vs copies, `receiver.l3.exclude` incomplete; Phase F (`:395-403`): "Array
  views with shape/stride; checked L3 index … L2 unchecked index only on raw
  typed addresses."
- `Lingvamyxa_parser_P0_receiver_abi.txt` — §1 (`:14-28`): receiver = an L1/ANSI C
  function consuming the already-built Structure; §2 (`:31-64`): `fn` not a
  keyword, normalizes name/args/ret/body fields 0/1/2/3..end, "P0 only builds
  the Structure"; §3 (`:67-87`): bounded argument-Structure requirement,
  empty list written `()`; §4 (`:90-103`): `yield` receiver semantics.
- Alignment: NONE of the four documents or any table role expresses alignment,
  padding or offsetof. Only size rules: the chunk sum above and the array
  rectangle. A new layout mechanism needing explicit alignment has no old
  precedent to copy.

### §4 The multiplatform self-build (compressed)

Chain: authored `lm2` → `lm1/build/*.lm1.c` (generated snapshot in Git) →
`lm0` tools. `README.md:53-56`: "`buildCore.lm0` is the project build driver
compiled from `lm1/build/buildCore.lm1.c`; after bootstrap, that snapshot is
regenerated from `lm2/buildCore.lmx`. … `lm1/build/...` is the generated L1
mirror produced from `lm2/...`; this is the portable build snapshot kept in
Git." The lm2→lm1 step is the translator binary itself (`lm2/trans.lm2`:
`"usage: trans.lm0[.exe] <source.lm2> <output.lm1.c>"`). Snapshot = 11 files
in `lm1/build/` (buildCore 165 KB, finalize 47 KB, make 36 KB, own 203 KB,
parser 583 KB, printTree 36 KB, rest client/server 71/70 KB, trans 2.8 MB,
trans_library 2.8 MB, vcpkgFetch 84 KB).

Platform selection, three layers, all build-time host detection — never in
authored sources: `buildCore.lm0.sh:11-44` (`LM_THREAD_PROVIDER`
auto/pthread/win32/single; auto by `uname -s`; pthread adds `-pthread`;
compile flags `-std=c99 -Wall -Wextra -Wpedantic -D_POSIX_C_SOURCE=200809L`);
`buildCore.lm0.bat:7-34` (Qt/MinGW defaults, auto → win32);
`CMakeLists.txt:27,63-99` (same variable; `:84-87` "pthread requires a
Unix-like target" / "win32 requires a Windows target"). In the authored L2 the
platform appears only through the `os`/`ifdef` receivers (P4.2) — the C `#if
defined(_WIN32)` text is generated data. `lm2/trans_registry.lm2:674-679`
`receiver.l3.exclude` (`predef 1`, `c.array 1`) gates L3 visibility of machine
receivers.

### §6 The retired hand-written headers (compressed)

Four files, 1198 lines total, all recoverable from the old repo's git history:

| file | size | deleted in |
|---|---|---|
| `lm1/own.lm1.h` | 92 lines | `8c6c40b` "version 30" |
| `lm1/parser.lm1.h` | 113 lines | `8c6c40b` |
| `lm1/l4_loader.lm1.h` | 840 lines | `8c6c40b` |
| `lm1/trans_legacy.lm1.c` | 153 lines | `f0f26c0` "version 29" |

Replaced by (`Lingvamyxa_lm1_to_lm2_inventory.txt:30-40`): "Their ABI role is
now represented by registry source modules and receiver output: lm2/own_abi.lm2,
lm2/parser_abi.lm2, lm2/registry_source_loader_abi.lm2, lm2/core.lm2,
lm2/trans_registry.lm2, lm2/parser_registry.lm2. … `trans_legacy.lm1.c` was a
temporary compare-mode oracle and is not part of the current build path."
Mapping: own.lm1.h → own_abi.lm2 (1107 lines); parser.lm1.h → parser_abi.lm2
(450); l4_loader.lm1.h → registry_source_loader_abi.lm2 (210) + core.lm2
(193); trans_legacy.lm1.c → nothing. Their exact content survives as the
tables quoted in P1–P3 (e.g. `own.lm1.h:9-14` = the `LmOwnPtrStack.field.*`
tables + `layout.backend` row; `parser.lm1.h:18-22` = the
`LM_P0_NODE_*` `constant.value` rows).
