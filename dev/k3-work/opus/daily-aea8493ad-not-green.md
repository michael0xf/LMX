# The daily cycle, 22.12.2026 12:10

Commit aea8493ade531140075e6fc6fe71d97d6e8ddd55 (22.12 12:10): src/ and seed/linux/lmx.c refreshed from the accepted kernel ce995472a

- the clean clone reproduces the seed, twice (99 s)
- the generations are equal (141 s); C of generation 2 sha256 9763799b7d2f63d0, 2010569 bytes
- the acceptance: 100 of 101 PASS; 0 ran with another exit; 0 not built by TinyCC; 0 refused by the tool; 0 known red; 1 not applicable (383 s)
- not written yet (exit 15): type_word_input shape_local pointer_other
- not applicable: executor_watchdog, needs GNU ld
- reader_check, set: 1081 cases, 881 equal, 193 refused as expected, 7 not written yet, 0 not compared, 0 wrong
- reader_check, stream: 149 cases, 121 equal, 27 refused as expected, 1 not written yet, 0 not compared, 0 wrong
- reader_check, own: 270 cases, 224 equal, 46 refused as expected, 0 not written yet, 0 not compared, 0 wrong
- reader_check, own numbers: 139 cases, 139 equal, 0 refused as expected, 0 not written yet, 0 not compared, 0 wrong
- reader_check, not written yet by form: 1 "a question mark or a colon glued to what is next to it"; 5 "a depth dot before what is no operation or call"; 1 "a word with an @ or a Mix mark inside it"; 1 "an @ glued on both sides"
- parser_random: 17 families, 16 seeds of 84 sources, mismatches: 0
    - refused (every code but 99) 0; graph dump differs 0; printer gives no text 0; printed text refused 0; printed text reads back differently 0; comment lost by the printer 0; a printed literal reads back with another TYPE 0; a construct of another family is in the source 0; a source the grammar refuses is accepted 0; refused as expected (family 8; not a mismatch) 104; not yet written, code 99 (counted apart; not a mismatch) 3; a Mix mark outside a string, printer gives no text (counted apart; not a mismatch) 28
    - the forms behind its 99s, counted in its printed examples: 4 "an @ glued on both sides"
- doc_examples: blocks of html/LMX_grammar.en.md 63; blocks of html/LMX_semantics.en.md 61; accepted 124; not written yet, listed in tests/not-written.lm2 0; not written yet, NOT listed in tests/not-written.lm2 (red) 0; refused (red) 0

| call case | product 1 | product 2 |
| --- | --- | --- |
| places | PASS | PASS |
| places_graph | PASS | PASS |
| places_context | PASS | PASS |
| running | PASS | PASS |

- the self-build of the layout of src/ has its fixed point; its C sha256 430e083a1d520051
- the C of the flat tree and of the layout differ in 75 lines by the order of the files: includes, typedefs, slot numbers of the root
- src/ of the commit and the layout of its sources: 0 entries differ (README.md, which the layout does not write, apart)
- **RED** the form gate over src/: exit 1, clean 251, not read 0, samples that prove nothing 2, findings 30, wrong 0, crashed 0; of 141 test files, 1 with findings (tests.txt) (245 s)
    - UNPROVED refused/row2_type_forms: the Reader refuses the sample, it proves nothing of its row; reader-refused code 99 reader-refused line 4
    - UNPROVED probes/p2_charat: the Reader refuses the sample, it proves nothing of its row; reader-refused code 99 reader-refused line 4
    - tests with findings: parser_random 
- examples of the site: 461 blocks, accepted 461, not written yet 0, refused 0

**NOT GREEN.** Nothing is made ready; /home/mtk/lmx-daily/ready/ stays of commit 79051d2d2b3b2eb4cfb2f3b060659a087df652af.
