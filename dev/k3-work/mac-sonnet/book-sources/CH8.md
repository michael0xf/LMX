# Chapter 8 of the semantics held against the author's words (mac-sonnet, 29 December 2026; item 69, for fable_pc)

17 sentences (BOOK-SOURCES-CH8, html/LMX_semantics.ru.md 1347–1407). His words: BOOK-WORDS-CH8-subjects, `docs/DECISIONS.md`. «D:» is a heading of DECISIONS.md.
**Nothing is against his words; one sentence is doubtful (1365).** «kernel» is mac-finder's answer by acceptance rows of base232, nothing run.

## His words stand behind it

| Lines | The rule | His words | kernel |
| --- | --- | --- | --- |
| 1349 | DATA describes the result, CODE gets its value; `return: value` checks and ends the call | D: the DATA of a method is its parent: inputs, defaults and result are described there | yes (rows) |
| 1360 | a received value is taken by its actual type and the receiving operation, one-element wraps off | 7 December: «не ошибка и должна работать»; D: round, short and block forms group alike | yes (rows) |
| 1362 | a return ends the called Structure; the actor and outer owners live on | D: a `return` inside a passed body leaves the method the body is written in (24 December) | yes (rows) |
| 1388, 1405 | indentation closes the levels; `return`, `end`, `until` do not change it | D: the parser does not wait for blocks to close (24 December); 26 December: «Про until мы решали что это как и else тупо отдельный блок» | yes (rows) |

## No word of his found

1353 (a bare `return` and the normal end of a body give no value), 1358 (a structural result is a description, no shared storage; the identity of a reference is kept).

## Doubtful

1365: «Во всех вызовах native → native, интерпретатор → native и интерпретатор → интерпретатор проверяются фактическое значение, тип и место, изменённое записью». Read as
a check at run time it goes against D: compiled L2 is checked only where cheap and the interpreter no more than the JVM (26, 23, 14 December); read as a duty of the tests
it needs the words «проверяют тесты». The sentence should say which it means.

## The book says one thing, the kernel does another

Nothing proved.
