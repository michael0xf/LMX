# instdecl rows: book readings (mac-haiku, 2 January 2027)

The rule: an ordinary user Structure declares no variable of its own type (`docs/DECISIONS.md:899`, `docs/spec/LMX_grammar.en.md:110`).

Three readers (workflow wf_de5fd7aa-c62, one per group) gave the expectations below. Every quote was checked against its file and line: all 68 were found within three lines of the cited line. Codes: **11** = refused at translation by a rule, **0** = value. The codes 11, 15 and 126 are the team's convention; the book does not define them.

| case | run road | letter road | book anchors |
|---|---|---|---|
| blk_if | 11 | 11 | LMX_semantics.en.md:800, 1557; :2745 (if body is part of run) |
| blk_while | 11 | 11 | as blk_if; :2638 (the body may never run; that limits execution only) |
| blk_for | 11 | 11 | as blk_if; LMX_grammar.en.md:453 |
| catch_body | 11 | 11 | :2743, :2760 (handler body is part of run's block code) |
| field_const | 11 | 11 | html/LMX_semantics.en.md:989 (a modifier keeps the root declaration meaning) |
| field_required | 11 | 11 | as field_const; html/LMX_semantics.en.md:1239 (a call that omits a required input is another rule) |
| field_context | 11 | 11 | LMX_semantics.en.md:2179; TYPE_DECLARATION_FORMS.md:47 |
| nested_struct | 11 | 11 | html/LMX_semantics.en.md:487 (a nested Model: declares no variable of its type) |
| method_input_letter | 11 | 11 | LMX_semantics.en.md:874, 546 (a by-value formal is a requirement) |
| never_run | 0 | 0 | LMX_grammar.en.md:217 (translation follows calls only) |
| root_decl | 11 | 11 | LMX_semantics.en.md:767, 1557, 2044 |

## Open points (the readers' own; decide before the report is final)

1. **Letter road, 11 or 126.** The readers chose 11: the whole program is translated before any letter is posted (`LMX_semantics.en.md:2568`, `:3448`). If the refusal comes back through `undelivered`, it is 126 (`:3498`). The rows carry 11; this is the first decision for mac-numbers and opus.
2. **Unreached bodies.** blk_while and blk_for have a body that never runs; blk_if's body runs. The readers read each body as part of the translated method, so it is refused whether or not it runs. No sentence says so in words; `LMX_semantics.en.md:813` speaks of execution ("takes effect when reached").
3. **never_run.** Never is not called, so it is not translated (`LMX_grammar.en.md:217`). The general sentences `LMX_semantics.en.md:56` and `:2933` would reach it if read as general; then it is 11.
4. **root_decl.** Refused (11) by the readers. A silent no-op reading gives 0 (`LMX_semantics.en.md:1557`, `:149`: "It neither skips it silently"). `:2751` and `:235` support the refusal reading.
5. **method_input_letter.** `h :Model` as a by-value formal is read as a requirement, refused. If the author meant the pointer formal `h :@Model`, it is a value (`LMX_semantics.en.md:1137`).
6. **catch_body.** A handler that no call in the block can deliver: translation follows calls only (`LMX_grammar.en.md:217`), so it may not be translated. The readers' least certain item.
7. **Codes.** The readers' references to `refused:15` (an unwritten form) were rejected: the book excludes the form rather than leaving it unwritten (`LMX_grammar.en.md:110`).

The window run with today's tool (copy of `build/texts/r234in/gen`, third generation) gives the measured codes; they go to RESULTS.md, next to these readings, and are not written into the expectations.
