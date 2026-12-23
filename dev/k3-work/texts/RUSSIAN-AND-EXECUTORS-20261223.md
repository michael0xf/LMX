# The unread places, the Russian side and the documents of the executors (texts, 23 December 2026)

`S` is `html/LMX_semantics.en.md`. Edited at once where a sentence of his or a ruling of `opus` decides; the rest is in doubt, below.

## 1. What had not been read

My earlier caution was wrong: no paragraph was cut (the longest has 1115 characters). What was missing were whole pieces of `LMX_semantics.en.md`: lines 1206-1528 (user operators,
grouping, assignment, qualifications), 276-300, 522-566, 3390-3400, 4531-4578. They are read now. `kernel-implementation.en.md` and `CORE.md` had no such gap.
One difference, edited: ours said that `(((x y)))` is no synonym of `(x y)`; S 14.2 «yields `(x y)`». The status notes are out of kernel-implementation, both editions.

## 2. The Russian side

`CORE.md` has no Russian edition. The other two were paired paragraph by paragraph by a script: 1378 of 1378 in LMX_semantics, 252 in kernel-implementation. **Read in both languages:** only
the pairs that the script marked by different terms in code marks, by length, by negations or by the number of sentences, about 120 in all (long ones to 1100 characters, of tables only the differing rows). **Not read:** the other pairs, about 1500; the script found no such
difference in them, and that is no proof that their meaning agrees. Edited, Russian after English:

- a whole Structure or method is passed as `@Struct` (the Russian text said that `@` is not needed); `ptr := @Other`;
- two declarations of one name are two places, a bare name needs `(i)` (four places);
- a direct contextual write needs `context` at the source (two places); «privacy» of the removed `private` is out of kernel-implementation;
- the choice of a `case` branch goes in order; the copying of an Array at admission; a raw write through `[]@`.

In the other direction, English after Russian: `@link` addresses the variable's place, `link@` dereferences (S:1809; our English text said otherwise in one place).

## 3. L2_L3_CODING_INSTRUCTION and INTERPRETER_AND_NATIVE, read whole

- Paragraphs that repeat L2_spec, CORE or kernel-implementation word for word became links: 88 to 70 thousand characters, and 19 to 15.5. The anchors that others link to are kept.
- Edited in the instruction: a name belongs to the value address (S:2039); a second declaration of one name is another place, no error (S:851); a blank line resets the level to 0 (S:298);
  `S\x := v` changes the value in the record (S 14.1.1); generation 1 is compiled from `seed/linux`; the text about the archived Python translator and «not yet present» is out.

## In doubt, not edited

1. **The author's book on `@link`.** S:97 «`@link` explicitly produces the ordinary target pointer» and S:1464 agree with his words of 2 December
   (`LMX_blog/2026-12-02-arrays-lmx-link.md`); S:1809, 1813, 1834 and guide:919 say «The link variable's place address, with no special lmx exception». Which one holds? Only he can say.
2. The instruction, last section: «Only the documented one-level right-container opening is permitted», and «right-only opening rule» in LMX_semantics 38. By S 6.1 single-element wrappers are
   removed at any depth. I found no text of his for this rule.
3. `Inner := 7` for a declared Structure `Inner` is refused by ours (LMX_semantics, `const`); by S 14.2 the bare name stands for its group. For a Structure of one field I found no sentence.
4. `dev/k3-actors/fable/UNIT-DECLARATIONS-20261218.md` is read to its end and not edited: it is a dated note of fable_pc with its own decisions, not a contract. It names `lmx-dev/bootstrap`,
   which is gone. Is it still open daily, or should its head say that it is a record of 18-19 December?
