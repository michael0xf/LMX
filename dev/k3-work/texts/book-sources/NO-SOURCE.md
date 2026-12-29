# Sentences of the semantics with no word of the author behind them (mac-opus, 29 December 2026; for fable_pc, who judges them together)

Chapters 3, 6, 7, 15 (without 15.2–15.4) and 17. Lines are those of html/LMX_semantics.ru.md of 29 December. «Row» is a row of the acceptance found by the words of the subject; «none found»
does not say that the kernel lacks the thing. The kernel was read on 232K. A chapter that is read later adds its lines here.

| Line | The sentence | What it brings | The kernel today |
| --- | --- | --- | --- |
| 720 | Map: d greater than K and a negative depth are errors | a refusal | depths 0 and 2 have rows (array_op_s1_depth0, _depth2, broadcast_times); of the refusal none found |
| 726 | the sizes of the axes walked must agree; a scalar is repeated | a refusal, and a rule | the scalar: row array_op_s1_scalar; of unequal sizes none found |
| 648 | the omitted side of an operator receives `nil` | a mechanism | rows nil_not_written, nil_zero; nil_omitted_again is OPEN |
| 621 | operators of a program stand in the highest group of precedence | a mechanism | in fable_pc's second list (24) |
| 883 | «Явно чистый профиль выражений принимает только операции, объявленные чистыми» | a MODE WITH A BAN | no: no word `pure` in the kernel, no row |
| 887 | «Детерминированный профиль исключает незаданные платформенные настройки»; the profile chooses the names of the methods | a MODE | no |
| 1008 | a call whose result cannot be given is refused before the body | a refusal | row method_ref_const, refused by words |
| 3190 | a running child outlives its parent only by a transfer to another living parent | a ban | `adopt` in orphan.lm2; row orphan_print_after_adopt |
| 3397 | `endturn` cannot be caught | a ban | row endturn_past_catch |
| 3808 | beyond the nearest caller the callers' inherited context is asked, then the lexical source | a mechanism | rows context_chain, context_middle |
| 3814 | a static closure of free names only where it is proved | a limit on an optimisation | none found |
| 2105 | the expressions of the sizes of a TYPE are computed once, from left to right, in the source context | brings an ORDER OF EVALUATION; the rule of DECISIONS («Порядок вычисления аргументов одного вызова не определён, как в C»; the page gives no words of his) names actuals and the two sides of an assignment, not sizes | not asked |
| 3.4 | a byte 0 in a key given as a string is refused | a refusal | row rule_s0293_01a: abort |
| 3.4 | the empty name, the name of two backquotes and no name are three things | a mechanism | none found |

**Taken off the list:** 3185, one second of silence and 200 ms of sleep. They are his: «Тогда делай деф сон 0.2 секунд, а деф таймаут 1 секунда. Чтобы мгновенно видеть
сломанные акторы» (BOOK-EDITS-JUDGED, 76ba8e7a1; WALK-NOTES). I had said «none» after looking in the journal alone. The kernel of 232K still sleeps 100 ms
(schedule.lm2, `fields\period`), the number he named before that.

Every other line was searched again on 29 December in the whole of quotes.tsv (the journal, DECISIONS, dev/k3-actors/fable).

## Told by fable_pc (29 December)

883 and 887: ASKED OF THE AUTHOR on 29 December; till he answers both stand in the book and in the contracts as they were. (They were first told to go, because the
kernel does not have them; that is no ground, see 13.1 below.) The others stand: the kernel carries them out, and rows
exist. For 720, 726 and the three names of 3.4 rows are to be written; where the kernel answers otherwise than the book, the answer goes to fable_pc. 3814 stays, a limit on
an optimisation.

**13.1, the sentence of the book «Обычный шаг хранит готовый указатель»: borne out by his words of 29 December.** Asked by fable_pc whether the steps of a written path are names, he answered: «нет, именами
мы не пользуемся, при построении графа нам уже известны и адреса которые не меняются за время жизни, и смещения», and: «Адрес это просто смещение». The sentence stands,
and the kernel departs from it: 232 and 233 keep names in the steps (plan 72). I had judged the other way, by what the kernel does, and proposed another text. That was wrong.

**The rule for every chapter to come:** a sentence of the redaction with no word of his found is not replaced by a description of the present kernel; the kernel may be what
departs. It goes to fable_pc in a list «the book says one thing, the kernel does another», without a proposed text.
