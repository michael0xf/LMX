# Chapter 2 of the semantics held against the author's words (mac-sonnet, 29 December 2026; item 69, for fable_pc)

76 sentences (BOOK-SOURCES-CH2, html/LMX_semantics.ru.md 99–249). His words: BOOK-WORDS-CH2-subjects, `docs/DECISIONS.md`, `quotes.tsv`. «D:» is a heading of
DECISIONS.md. **Nothing is against his words.** «kernel» is mac-finder's column by section (BOOK-KERNEL-CH2), nothing run.

## His words stand behind it

| Lines | The rule | His words | kernel |
| --- | --- | --- | --- |
| 103, 105 | a place, a type, `satisfies`, the Consumer, a signature; a link is a mention by name, `lmx` a typed pointer with its own place | D: `satisfies` checks the fields the receiver reads; D: `link` is a mention of a Structure by name, not a type and not a pointer | yes |
| 109, 140, 241 | `{type value}`: the type field is the address of a canonical description; a user Structure is its own type and is not in the shared table | 24 and 26 December: «так у нас тип и был просто адресом общего lmx описания типа, либо адресом конкретной структуры» | yes |
| 113 | an Array holds elements of its type; its descriptor is stable; an untyped `[]` is bytes | D: an Array with no element type; 30 November: «тип это просто адрес дескриптора» | yes |
| 126, 128 | the grouper takes off one-element wraps and changes nothing in the graph; a method reads its argument in its role | D: round, short and block forms group alike; 7 December: «не ошибка и должна работать» | yes |
| 130, 133, 135 | absence is its own, not zero; an uninitialised primitive keeps its type with no value bytes | 17 November: «мы вводили тип отсутствия»; «типизированный nil давай сделаем» | yes |
| 173, 182, 184, 213–215 | `double` as in C99; a number keeps its typed writing until the representation is chosen | 29 November: «посмотрите есть ли в документации тип double, внесите»; D: a number in an expression is stored in its typed writing, not as `double` | yes |
| 186, 193–195 | numbers without a suffix take the type that holds them exactly, operations on them are exact; a typed initialiser takes literals at once | D: one table gives a number its type, operations are exact (17 and 20 December) | yes |
| 191, 207, 209 | the builder computes known primitives at building, runs no user code | 26 December: «исходник уходит в граф, пусть и с предвычислениями»; D: the builder runs no operators | yes |
| 217, 219 | a free number atom's name is its whole writing; a computed one gets the canonical name; a named leaf is reached by its name | D: the table «address → name» is one for every kind of name, number atoms too; D: a named primitive leaf is reached by name | part |
| 223, 225, 247 | the conversion table gives compatibility and conversion; a converter is chosen by types and runs only at a conversion; an argument before the body, the result after | D: the table of conversions; 5 December: «результат satisfies кешируется» | yes |
| 227 | conversions between integers keep the low bits, as in the JVM; a lossy conversion needs an explicit rule | D: conversions are set by the table of conversions (30 November); D: an integer overflow keeps the low bits (17 December); D: our sentences he agreed to as a list (29 December: «Все остальное согласен»): `u16(256) → u8` gives 0 | yes |
| 231 | each executing L3 thread has its graph and its permissions | D: a new Thread gets its own copy of the structure in its own arena (23 December) | yes |
| 239 | the translator and the interpreter share the process's type tables; a new requirement finds or makes its description | D: a type field is the address of a description; «тип это просто адрес дескриптора» | part |
| 245 | `T :lmx` is an ordinary input whose value other inputs take as a type | D: `T :lmx`: the explicit passing always first; an unpassed type is put by the expression | part |

## No word of his found

130 (a type with no definition of `None` does not admit it), 151 (which places have a value address; dense elements and native locals carry no prefix), 153 (a restoration
in another context finds or makes the descriptions), 164 (the chain of numeric contracts: flag, non-negative, integer, rational, floating, complex; unit is `()`, `void` is
no content), 197 (the translator groups again with the requirements of variables).

## The book says one thing, the kernel does another

Nothing proved.

## Corrected the same day

Some quotations first given here as his words are sentences of the book that the notes of the agents quote; the automatic index of quotations had marked them as
his. They are not counted as his word. What stood on them alone is named here as without a word: 219 (a computed number gets the canonical name), 231 (each executing thread has its own permissions for conversions), 239 (the translator and the interpreter share the tables of types of the process).
