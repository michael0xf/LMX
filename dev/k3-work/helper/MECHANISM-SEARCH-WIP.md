# The mechanism search (the author's strike, via opus) — WIP, candidates so far
The struck sentence kind: «Мы реализуем простейшую оптимальную архитектуру … Кому нужен этот порядок?» — an order of evaluation of actuals that C does not give. The sweep below: every sentence that requires of compiled L2 something C99 does not give and costs a mechanism at run time or in the generated C. COLUMNS SO FAR (file:line; the sentence; the cost; the author's words in LMX_blog or NONE — the blog sweep is NOT DONE yet).

## html/LMX_semantics.en.md (the author's document pair; docs/spec is the rendered twin)
- LMX_semantics.en.md:1174 — "Each operation occurrence executes once in one dynamic evaluation. The consumer receives its retained result, not a later reread of a mutable place." — a guaranteed single evaluation beyond C's + retained results: an evaluation-records mechanism (the interpreter's demand machinery); in generated C, a call's result must be held, not re-called. NONE (blog sweep pending).
- LMX_semantics.en.md:1176 — "The order of evaluation of actual arguments remains as the LMX rules establish; carrying over the C precedence table does not carry over the peculiarities or the unspecified order of evaluation of C." — an actual-evaluation ORDER that C leaves unspecified: the generated C must evaluate actuals in a fixed order (sequenced temporaries). NONE.
- LMX_semantics.en.md:1420 — "All demanded right values are obtained and retained before the first store." — an order (all reads before all writes) + retention: sequenced temporaries for every assignment's right side. NONE.
- LMX_semantics.en.md:664 — "Effect order, conditional evaluation and argument group boundaries are preserved." — preserved effect order at graph construction and in code: a mechanism to sequence effects C would reorder. NONE.
- LMX_semantics.en.md:2451 — "Evaluation of the selected source for an omitted DATA input preserves demand and effect order." — order preservation for omitted inputs: conditional evaluation machinery. NONE.
- LMX_semantics.en.md:2449 — "The interpreter follows the same evaluation order." — the same order across the interpreter and the compiled C: a shared sequencing definition. NONE.
- LMX_semantics.en.md:1174 — "No result cache is installed in the source graph." (the SAME paragraph) — this one is a REFUSAL of a mechanism (states what is NOT done) — the author's own style; keep as the contrast row.

## The sweep still to do
- docs/spec/LMX_semantics.en.md (the rendered twin — same lines), docs/spec/L2_spec_en.md, docs/spec/kernel-implementation.en.md, docs/spec/CORE.md — NOT swept yet.
- LMX_blog: the author's own words for each row — NOT swept yet (file:line per row or NONE).
