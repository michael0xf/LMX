# divergences-17 (mac-haiku, 29 December 2026): the seventeen silently wrong rows of mac's three-way check

`TABLE.tsv` — one row for each row of `rules-rows/VERDICTS-a3.tsv` marked «МОЛЧА НЕВЕРНО»: the book phrase, the smallest text
(`texts/<id>.lm2`), the book expectation, writer, deriver and kernel values, the blind book value (from `BLIND-20261229.tsv`),
the tag (`per-call places` | `shallow copy` | `both` | `unexplained`), the reason and a note. `rows.json` holds the input rows.

- Texts: 17 files, all pass check_file (syntax). Nothing is run; the runs come after mac's table 232.
- Origin: the first ten texts came from workflow `w0a40m685` (the agents read the originals in `rules-rows/{A,B,C,D1,D2}`).
  The seven rows s14_b_letter, s56_b, s91, s93, s94, s96, s97 came from workflow `wub4apl6x` (rerun with absolute paths; the first
  run could not read them).
- The tags and the book expectations are the agents' readings of the sentences, not checked by a second reader. The kernel values
  of the reduced texts for s91, s93, s94, s96, s97 are predicted, not run. s14_b_letter and s56_b are the originals unchanged.
- The tags give three per-call places (s91, s93, s94), six shallow copy (s72_a, s72_a_letter, s96, s97, s113_a, s113_a_letter) and
  eight unexplained (the rest). Nothing is tagged `both`.
