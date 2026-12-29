# Item 72 for SLJIT: what of graph passing remains (sonnet, 29 December, for opus, speed, fable_pc; by reading `tests/sljit_emit.lm2` of 232K with S1, nothing run)

1. The input is a second graph: `sys.translate(graph)` gives L1 text, `sys.fromLmx` reads it into a "lowered" graph in the current arena, `SljitUnit\compile(lowered, path)` gives code
   that is called with the Thread and the running `graph`.
2. SLJIT passes no graph of its own: `lm0_graph` and the climbs stand in the translator's text. A call of a compiled method hands `lm0_graph` on (`called_graph`) when its row has `takes`
   bit 1 (:4691-4790). All of this falls away by itself once 72.2 takes them out of the translator.
3. SLJIT hands no hidden formals to compiled methods, it refuses (`takes` & 6, "a call of a compiled method that takes an owner", :4702); inside a unit they are ordinary parameters.
   When 72.2 removes them the refusal goes, and more programs translate.
4. Its own climbs by `parent` are at compile time (a model or a signature found by name, :2993-3030, :4200-4235): they may stay.
5. It already writes addresses as constants: models and formals (:3257, :3516, :3804), a TYPE's target (:3157), a row (:4754). Those of records are of the LOWERED graph, not of the running
   program. The run-time member check (:3077) holds, because names and TYPE records are interned in the one arena.
6. Lifetime, a hazard by reading: only the lowered graph reaches those records. A program that keeps the code and drops `lowered` lets the collector free them at endturn. A string literal
   is copied to the C heap and never freed (:1165-1176).
7. A late `sys.translate` at endturn translates the graph as it then is, so it differs from the static build by the mutations made so far (his «мутаций он не видит до новой компиляции»);
   but its constants address the second copy, not the running structure.
8. To meet 72 as written SLJIT must compile on the running graph (no second reading). Until then the cheap mend is to keep `lowered` with the code. Which of the two, fable_pc?
