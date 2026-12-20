# Writers of C: where text is lost or made up without a note (haiku, 20 December 2026)

Scope: the four writer files of kernel-3, `kernel/l1_emit_expr.lm2`, `l1_emit_stmt.lm2`, `l1_emit_decl.lm2`, `l1_emit_header.lm2`.
Line numbers are those of commit `995e288f2` (the writer commit, local; not yet published). fable_pc's list gives
`l1_emit_expr.lm2:936-941` for X1; the same branch is at 974-981 in 995e288f2.

Rule used (fable_pc, SILENT-LOSSES-20261220.md): what the source writes is written out, or refused with a note;
nothing third. A text that is written but not in the source is listed in (c); a loop that passes a cell over is
listed in (a); a lookup that answers 0 that the caller takes as a value is listed in (b).

## 1. X1 to X5

| # | Place | Verdict | Evidence and action |
| --- | --- | --- | --- |
| X1 | `l1_emit_expr.lm2:974-981` (`sys\bindNatives`) | defect, by the rule | Writes `((void)0)` and drops its actual. Callers in kernel-3: `kernel/types.lm2:302` and `:1270` (`sys.bindNatives(arena)`); no test calls it. Action: write the evaluation of the one actual, `((void)(arena))`; refuse any other actual with a rule. Not yet in code (held until the generation failure of 995e288f2 is explained, because it changes the C of types.lm2). |
| X2 | `l1_emit_expr.lm2` (the `disabled` skip in the operand writer) | right | `L1Graph\disabled` marks a Structure disabled by `#`: `kernel/l1_graph.lm2:4-5` ("a name that begins with # marks a disabled Structure, which the translator ignores"), `kernel/reader.lm2:954`, `kernel/binding.lm2:1588` ("no field of an expression"). The writer passes such a cell over: this is the comment's meaning. Nothing else sets the name. |
| X3 | `l1_emit_decl.lm2:340-353` (`fields:`) | defect, premise checked | `fields:` writes each active field by `declaration\write` and never its value (the header text at lines 7-8 says so). Premise: `kernel/layout.lm2` has no record line with a literal value (scan: 0 lines). Decision of the lead: refuse a field with a value with its own rule. Not yet in code (same hold as X1). |
| X4 | `l1_emit_fn.lm2:343`, `:355-362` | right | Agreed with the lead's ruling; I did not re-read that file. |
| X5 | `l1_path.lm2:35-41` (`refuse`) | right, confirmed by reading | The rule is kept only where `refused_rule` is given (`if: refused_rule != 0 ...`); the text functions answer 0 with the refusal. Calls in the four files read by me pass `refused_rule`. A grep for text-writer calls without it on the same line found none, but the pattern was narrow: not an exhaustive proof. |

## 2. (a) cells passed over by a loop

| Place | What is passed over | Note |
| --- | --- | --- |
| `l1_emit_expr.lm2:1460-1466` (`while: going ... L1Graph\slots\count(current) = 1U`) | a one-child wrapper whose child is not a Structure: the unwrap stops silently and the wrapper is the value | silent; a refusal or a note is wanted here |
| `l1_emit_stmt.lm2:690-694` (`if: control_kinds[at] = 0`) | a control slot of kind 0 (an unused slot) | by design |
| `l1_emit_decl.lm2:340-353` (`fields:`, through `first_active`) | a disabled field | by design (X2) |

Coverage: the four files have 60 `while:` loops; the seven whose first lines test a kind were read (the others
run on counts, not kinds). This is a pattern search, not a line-by-line reading.

## 3. (b) a lookup answers 0 and the caller goes on with 0

| Place | Lookup | Caller | Verdict |
| --- | --- | --- | --- |
| `l1_emit_expr.lm2:1403` (`call_at :size_t path_call\of(...)`) | `path_call\of` answers 0U for "not a call path" (`:1438`) | `if: call_at != 0U`, else the address branch | checked: not lost |

Coverage: only the lookups in the path writer were read; the other lookups of the four files were not traced.

## 4. (c) text written that is not in the source

| Place | Text | What the source has | Note |
| --- | --- | --- | --- |
| `l1_emit_expr.lm2:605-607` | `.0` | an integer spelling of a float | a C float spelling chosen by the writer |
| `l1_emit_expr.lm2:664-668` | `0` | a pointer-typed literal whose bytes are all 0 | the null pointer written as the digit 0 |
| `l1_emit_expr.lm2:742-744` | `U` | a literal without `U` when its TYPE is unsigned | the suffix follows the TYPE |
| `l1_emit_expr.lm2:822-828` and `:846-852` | `[0]` | `x@` behind an operand (L1_spec section 19) | the postfix dereference written as an index; the postfix form of a word now goes through the `var@` branch, these are the other shapes |
| `l1_emit_expr.lm2:399` | `LMX_TLS_PLACE(` ... `)` | a name | the TLS place spelling, a writer rule |
| `l1_emit_decl.lm2:334-336` | `void` | a missing return type | a default text, by the writer |
| `l1_emit_decl.lm2:362` | `Lmx` | `lmx` | the spelling rule of the record (H4b) |

Coverage: the literal writes of the four files were listed by grep (quoted text that is not plain punctuation);
the statement spellings of `l1_emit_stmt.lm2` (`goto`, `break;`, `return;`, `if (`) are the C keywords of the
LMX keywords and are not listed.

## 5. Not verified here

- The line numbers of fable_pc's copy differ from 995e288f2 for X1 (936-941 there, 974-981 here).
- No loop or lookup of `l1_emit_header.lm2` was read; its scan gave no kind test in its loops.
