# cspell: print-time C spelling of platform words (helper, 23 December 2026)

The 104 platform macro words (the names of the Windows and C library headers' macros, the four groups in `l1_text.lm2`) and every name beginning `lmwm_` get the prefix `lmwm_` where the L1 printer writes them. Graph names and searches do not change; the spelling is made at print time. One method answers the spelling: `L1Text\words\spelled_prefix`, with two switches, `platform_rule` and `c99_rule`.

## Call flags

| writer | platform_rule | c99_rule | why |
| --- | --- | --- | --- |
| `ident_put:write` (declarations), `ident:write` (sink), `ident_operand` (references) | 1 | 1 | identifiers of the source, as the base's C99 rule already applied |
| `word:write` (TYPE words), statement heads, callees, subscripts, casts, `type_text`, TLS places, constant tables | 1 | 0 | names the base printed raw: the C99 spelling stays as it is (first commit) |
| `write_function` (function names) | 0 | 1 | an exported method keeps its written name (decision (d)) |
| labels (`lm_l1_label_` + name) | none | none | the spelling begins `lm_`; one comment line (decision (c)) |

A backquoted name takes the platform rule on the name without its backquotes; its C99 rule reads the name as the base does.

## Files

- `cspell.patch`: the five kernel files (`l1_text`, `l1_emit_decl`, `l1_emit_expr`, `l1_emit_stmt`, `l1_unit`) and `tests/platform_names_linux.lm2`. It applies to the base commit `2716ce893` (checked on a clean archive) and to the copy of the tree below.
- `lmx-dev/kernel-3/kernel/`: the five changed files, the same text as the patch gives.
- `probes/platform_names_windows.lm2`: the Windows variant, with `include: "<windows.h>"`; its body is the Linux probe's. It is not in `tests/` because the acceptance loads every `tests/*.lm2`. For haiku's Windows compile.

## Decisions applied (Opus, 23 December 2026)

- (a) One method with the switches: yes.
- (b) TLS registry fields go through the method in the declaration and in the access; the access tells them by the registry lookup (`tls_field`), so there is no exception. A door name that C or a header declares is printed as it is.
- (c) Labels: no rule; one comment line.
- (d) An exported method keeps its written name: its function writer applies no platform rule. A program cannot yet export one (see below), so the case is not in the tests; one line goes on the page.

## Checks made

- Generations of the copy of Opus's j167 tree with the patch (`/tmp/k3-helper-j167cs`): products 2 and 3 equal; the tool's sha256 begins `02aa064f01a0b53e`.
- Names probe, Linux, C text of the final tool: `int lmwm_interface`, `lmwm_interface = (lmwm_interface + 1)`, `int lmwm_max`, `lmwm_max = (lmwm_max + 1)`, `if ((lmwm_max != 5) || (lmwm_interface != 3))`; no bare `max` or `interface` in the program part; the method `near` of a Structure that no group exports is written under its `l_` path name.
- Layout records named `max` and `far` (`immutable: layout:`, the kernel's own form): `typedef struct lmwm_max lmwm_max;`, `struct lmwm_max { int n; };`, `struct lmwm_far { lmwm_max * link; };`, and the references `lmwm_max * m;`, `lmwm_far * x;`. Definitions and every reference agree.
- Review by seven independent readers and two verifiers (read-only). Applied: backquoted platform words; the door rule for `c.` names as the base (a C99 `lmw_` name behind `c.` keeps the base's spelling); comments that described only C99 words; the Linux probe's header; the probes out of `tests/`. Not applied, with reasons: see the open points.
- Full translation of the 455 cases with the final tool, against the base products of Opus's j167 run, the program part of each product: see the note at the end.

## Not proven here

- The Windows variant: haiku compiles it (the macros of `<windows.h>`, `max` may be function-like there).
- An exported method in a program: an external group in a program is accepted but its method is not written into the program's C, and a call to it is refused by the tool (`a method that the unit calls is not written in it`). The rule for it is checked by reading the function writer only.
- Structure values (`x :far` by value): the tool answers exit 15 (`a form is not written yet`). Scalar layout records as local types: exit 11. Only pointer locals to layout records show the struct names in C.

## Open points (for Opus)

1. A method exported with a C99 word (`register`) keeps the base's `lmw_` spelling, because `write_function` applies the C99 rule (decision C2: the first commit changes no C99 spelling). So "printed as written" holds for platform words, not for C99 words.
2. A TLS registry field named as a C99 word is declared `lmw_` and accessed as it is (the base; unchanged here).
3. A door name beginning `lmw_` (`c.lmw_x`) keeps the base's `lmw_lmw_x`. No kernel or test uses one.
4. The probes are not rows of `tools/lmx_dev/acceptance_cases.tsv` (the lead's table). Rows would make the acceptance run them; the Linux probe then needs the C-text check above, since on Linux the probe returns 0 with or without the rename.
5. Walk (the place-name helper, `walk165`): the helper does not unwrap a one-element group as the node loop does; its comment says "not left in state\wanted" while it assigns it; the 16-line loop is copied in the helper and in the node method. Follow-ups with their own run.
6. Decision C4 on tests: test programs that use platform words as names change their C (they are in the comparison's list); whether C4 covers tests is for the lead.

## One line for the page (text proposed, not put in any `html/` page)

"A method of a group named `external` at the top of a file is exported under its written name, so a platform word as such a name is printed as written, and on Windows the header's macro of that name is the compiler's word; no program of the test suite exports a method, so this rule is checked by reading."

## Full translation, note

The 455 cases of the table, translated by the final tool and compared with the base products of Opus's j167 run; the program part of each product (the prototypes and the definitions of the case's own unit).

- One product on each side: 426; none on either side (refused or n/a in both): 29; one side only: 0. The refusals are the same.
- The program part is the same in 422 cases.
- It differs in 4 cases:
  - `physical`, `graph_tool_types`, `absent_places`: the same once `lmwm_` is taken out of both texts. Only names changed (`near` becomes `lmwm_near`).
  - `l1_text`: 114 lines differ once `lmwm_` is taken out of both texts (76 added, 16 removed, 20 hunks). This case is the test of the kernel's own writer module (`L1TextCheck`, `kernel/l1_text.lm2`). The test calls that module's methods, so the translator emits the module's definitions that the test reaches after the test's first definition (in the base product, the `L1Text` definitions run from line 66551 to the end of the program part); they are part of the program part. The patch changed those methods: the new platform-word lists and the new calls of `spelled_prefix`. It is not a name in a user program. Its expected texts are checked by the acceptance run, not by translation alone.
- So: after `lmwm_` is taken out of both texts, one case is left (`l1_text`), and what is left is the module's code, not names.
- The cases that differ: `physical`, `graph_tool_types`, `absent_places`, `l1_text`. The per-case run folder was removed after the comparison; the names above are the whole list.
