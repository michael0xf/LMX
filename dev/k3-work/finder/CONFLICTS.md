# Пары «Видимое противоречие» и «Конфликт» в AUTHOR-WORDS.md

Составил finder (Windows). По поручению Opus, без собственных суждений: каждая пара — два предложения автора дословно (с датой и файлом:строкой), затем предложение `html/*.en.md` по той же теме, если оно есть. Указано, решает ли книга спорный пункт. Сама книга не переписывалась.

Всего пар: 3. Полностью решённых книгой: 0. Решённых частично: 2 (A и C). Решённых полностью: 1 (B). Не решённых книгой вовсе: 0.

## A. `prefix` / `infix` (2026-12-03)

- **Автор, 2026-12-03:** «да, prefix и infix отменяются, postfix и не было» — `LMX_blog/2026-12-03-expression-grouping.md:45`.
- **Автор, 2026-12-03:** «Осталась только инфиксная с аргументами left right (и depth но это не относится к обсуждаемому).» — `LMX_blog/2026-12-03-expression-grouping.md:23`.
- **Книга, `html/LMX_semantics.en.md:590`:** «Template fields `left :int` and `right :int` describe the sides: 0/1 is prefix, 1/0 suffix, and 1/1 two-sided; 0/0 is not an operator.»
- **Решает ли книга:** частично. Книга сохраняет `prefix` и `suffix` как формы (0/1, 1/0) и двустороннюю форму 1/1. Слова `infix` как переключателя в `html/` нет; в `html/` нет и фразы «переключатели отменены» (она есть только в `docs/spec/LMX_semantics.en.md:1253`, не в `html/`, поэтому здесь не учитывается).

## B. Унарные операторы (2026-12-04)

- **Автор, 2026-12-04:** «мы в текущей редакции убрали все не-infix формы операторов» — `LMX_blog/2026-12-04-structural-close-and-expression.md:80`.
- **Автор, 2026-12-04:** «унарные операторы тоже  не снимались. Речь идет только о префиксных \_автоматически\_ потребляющих аргументы выражения формах типа» — `LMX_blog/2026-12-04-structural-close-and-expression.md:92`.
- **Книга, `html/LMX_semantics.en.md:588`:** «Registration describes a unary or two-sided form, including the attachment side for a unary form.»
- **Книга, `html/LMX_semantics.en.md:525`:** «| Prefix | Unary `+`, `-`, `!`, `~`, updates and address operations | Right; power has the directional rule below |»
- **Решает ли книга:** полностью по существу спора — да: унарные и префиксные формы зарегистрированы и остаются. Слова «автоматически потребляющих» и «все не-infix» в книге не встречаются.

## C. `required` и лексическое связывание (2026-12-05)

- **Автор, 2026-12-05:** «"required" требует чтобы аргумент передавался _явно_  _в любом_ случае.» — `LMX_blog/2026-12-05-required-explicit-actual.md:15`.
- **Автор, 2026-12-05:** «И нет ли утверждения что аргументы обязательно надо передавать явно если они не инициализированы в data вызываемого. Лексическое связывание отменяет обязательность этого требование:» — `LMX_blog/2026-12-05-required-explicit-actual.md:27`.
- **Книга, `html/LMX_semantics.en.md:1506`:** «`required` demands explicit input supply on every call. If no permitted source supplies a value, a primitive input remains uninitialized.»
- **Книга, `html/LMX_semantics.en.md:388`:** «A formal without its own default is written `arg :int`; the call contract determines actual data and ordinary filling sources.»
- **Решает ли книга:** частично. Для `required` книга решает прямо (1506, и 1171: «refuses a call that does not supply a `required` input»). Для обычного входа без `required` книга говорит о «ordinary filling sources» (388), но не пишет «лексическое связывание отменяет обязательность» — формулировки автора в книге нет.
