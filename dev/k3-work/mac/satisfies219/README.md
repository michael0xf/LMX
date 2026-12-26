# `satisfies`, the static part (mac, 26 December 2026, over 219 with ../words219; asked by opus)

`apply.py KERNELFOLDER` (walk, interpreter), after `../words219/apply.py`. Tests in `kernel-3/tests`, rows in `ACCEPTANCE-ROWS.tsv`; `refused_name_words.lm2` here REPLACES the one of words219 (it asked for `satisfies` as a word not written; it asks for `partial` now).

`satisfies(@Candidate, @Model)` — 1 where the candidate has every field of the model by its name and TYPE, in any order, extra ones allowed; `satisfies(@Candidate, @Model, @(Use\m))` — only the fields `m` uses through a place `:@Model` of `Use` (LMX_semantics 7.5, 9.1; fable's STRUCTURE-AND-MODEL, point 5). The translator writes the constant; the interpreter asks the same method (`Walk\state_holder_to_int_satisfies`), so there is no second set of rules. A program's own method or Structure of the name `satisfies` is stronger than the word.

NOT written (refused by words): a Consumer with `test:` (8 of the 14 book programs), a method field in the model, a place of the model handed on whole by the Consumer. The three-argument form needs a Consumer that the translator takes: with `x :int` without a value in the Model, `item\x` is refused before satisfies is asked («a field with no value behind a pointer»: Structure-and-Model, slice 1a), so the tests give the Model's fields values.

Tests by mac-haiku (the two-argument pair) and from the book programs s1414, s1419 with values in the Model.

PROOF (macOS): generations equal; the C and text of main the same; 258 neighbouring cases (the words test mended for `partial`), all pass; own_judge: own not PASS 0.
