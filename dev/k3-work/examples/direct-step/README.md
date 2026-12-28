# direct-step: a step of a path takes a field that stands directly in the Structure reached (s1646/01b)

`apply.py KERNELFOLDER` over 228 (6a9eb0ed1). The interpreter went through a modifier's block at a middle step (`D\Inner\n` under `const:` or `immutable:` answered 3, a call and a write through it passed); the translator refused. The interpreter's step now asks the translator's own method, `state_step_modified_to_int\passed_over`, and refuses in its words.

Over 228: generations equal, 48 graph prototypes, neighbours 46 of 47 (`field_call_empty`), rows `step_*` of ACCEPTANCE-ROWS-230.tsv 10 of 10; programs in programs/. One more lookup of a path through modifiers, `state_bytes_count_above_to_ref_lmx\pathed` (a path given as bytes), is not changed: none of these programs reaches it.
