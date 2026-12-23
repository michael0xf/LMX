# OPERATOR-BY-TYPE-20261223 against the author's sentences: I found none that says in which TYPE a two-operand operation with a non-C type is done (mac-sonnet, 23 December 2026)

**B** = his words in `LMX_blog/`. **H** = `html/LMX_semantics.en.md` (not verbatim speech of his).
**O** = `docs/spec/`, our contract, not his text. Searched: the current journal, the journal removed on 2 December, H, the grammar.

## The point you need most: the TYPE of the operation

Not answered. What stands nearest:
- H:607 «The common type is determined from available operands by the ordinary rules, including contextual literal conversion.» (H nowhere lists these rules for `decimal`, `real`, `bigint`.)
- B 2026-12-17-author-numbers-table-overflow.md:38 «То есть тут нет диллемы выбора типа так как тип определяется выражением.»
- B same line «Для голых чисел я уже просил записывать правило в документации -- просто используем весь ассортимент максимальноточныхтипов которые есть в языке (там куча либ подключается). Делайте общие реения и не сводите все к какому-то одному типу.» (bare numbers)
- B 2026-12-14-native-l2-checks-nothing.md:27 «Последний вопрос я кому то уже предложил просто брать самое большое и точное чтобы вычислять»
- B 2026-12-17-author-numbers-table-overflow.md:8 «есть таблица конвертации -- почитай в доках про нее» (a number beside a pointer)
- O GENERIC_OPERATIONS.md:153 and EXPRESSION_ALGORITHM.md:171: «`int` с `double` даёт `double` в обоих порядках» (two C types only).

**Not on your page:** selection by TWO types has a written form of his, B 2026-12-13-choose-ordered-types.md:6-8:
`struct\choose(type(a))\choose(type(b))\field`, `struct\choose(type(a) type(b))\field`, `struct\choose(type(a b))\field`.
He does not tie it to operators there.

## The other two «could not find»

1. A program's own implementation of a sign the kernel has: partly answered. B 2026-12-08-square-operation-first.md:30 «все операторы мы будем делать расширяемыми» (said while asked about matrix operations); H:590 «One method may have several registrations.»; O GENERIC_OPERATIONS.md:109 (a helper adds the record). No quote of his shows how a branch joins the kernel's rows.
2. The written form of a registration: no quote of his. H:590 gives the record's fields only.

## Verdicts

| Sentence of the page | Verdict |
| --- | --- |
| Text 1 (23 December) | B. Verbatim but for one typo of his: he wrote «выбор ареализации» |
| Texts 2-9 | grounded in H. Lines now: :209→211, :227→229, :547→554, :629→626 |
| «the same approach as in computing expressions» is sentence 7 with 14 and 17 December | the identification is mine, unmarked; what it says is grounded (B above) |
| Step 1: T is the common type; a bare number is converted (D) | grounded H:607, H:181. «to what the other side requires» is mine |
| Step 2: a `case` branch for T of the Structure the sign's record names (D) | mine. H:590 gives the record «`operation :@`, the ordinary method's address»: an address of a method, no Structure of branches |
| «This is `choose(T)`, done at translation» (D) | mine. «before execution» in H:590 is said of registration addresses, not of `choose` |
| Step 3: operands converted to inputs, result converted to the receiver | grounded H:229 |
| Key (sign, form, T) | mine; see the two-type `choose` above |
| The result TYPE is said by the branch, not by the sign | half grounded: B 2026-12-23 «не привязан возвращаемым типом к чему-то одному». That the BRANCH says it is mine |
| Machine TYPE and C sign: the C operation, not a method (D) | mine; result as C99: grounded H:181. B 2026-12-12-type-counts-template-structure.md:105 «все встроенные математические операторы имеют привелегию которую не имеют кастомные операторы» |
| TYPE that C lacks: a library method | grounded: B 2026-12-23 «мы используем библиотечные методы для операций с ними» |
| A SIGN that C lacks (`**`): a library method | mine: his sentence speaks of types |
| Fold, interpreter, translator give one answer | grounded H:181, H:179; B 2026-12-17 above. ONE method with that signature is mine |
| Bare fractions are the `decimal` branch of `+` (D) | mine |
| `**` integer and `double` rows; `0 ** -1` handled as `/` (D) | mine. «Nothing is ruled for `**`»: grounded by B 2026-12-23 «почему ты спрашиваешь только про степень? А все остальные операторы?»; H:554 leaves negative powers to the operation's contract |

Not checked: the section «What the kernel has today and what it lacks» (facts of the code, not rules).
