# Открытые вопросы автору

Открытых вопросов нет.

12 декабря 2026: T07 («Stable symbolic type bindings» корпуса примеров типизации) не делать — слово автора; в плане её
нет. Типы пока — примитивы, массивы, указатели; дальнейшая часть — в проектировании у автора, ведущий её не начинает.
[Запись](../t07-symbolic-type-bindings-20261212.md).

Уведомления автору (решения по общему правилу, которые меняют файлы пакета; блокировки нет — слово автора перекрывает):

5 декабря 2026, [К40](../coder-self-answers-20261205.md). В пакете (`tests/required_actual`) наблюдение `explicit_copy` написано
`CopiedMethods: copy: RequiredCode` — с голым именем источника. По [L1, Copy and merge](../../../docs/spec/L1_spec_en.md#copy-merge)
целая запись подаётся как `@Source` (`copy(@A)`), а голое имя поток аргументов разворачивает в поля — на этом стоят тесты
`declare_merge` (`@: R merge(A; B)` даёт `R` поля x и y). С исправлением D-114 ядро отвечает на `copy(@RequiredCode)` ожиданием
пакета (43, `entered` 1), а на голое имя — отказом. Фикстура исправлена на `copy(@RequiredCode)`, ожидание то же
([D-114](../../../steps/defects.md#copied-method-call-answers-3-d114-20261205)). Если для `copy:` имелось в виду иное правило
(голое имя в DATA-записи — целая запись), оно перекроет это решение.

Закрыто:

Вопрос о числе указателей по выражению (`@(n)T`, `@(n)struct`) снят ответом автора 12 декабря 2026: противоречия нет —
`@(N)type` и `[N]type` — вычисляемые runtime типы, неопределённым бывает только размер динамического массива `[]type` —
[pointer-depth-expression-20261212.md](../pointer-depth-expression-20261212.md).

Переход рукописных заголовков L1 на L2 закрыт ответом автора 5 декабря 2026: объявления C генерируются из фактов на LMX
ресиверами (архитектура старой рабочей версии; ресиверы только с C-действием — в блоке вида `sys\c\include`) —
[l1-headers-transition-order-20261205.md](../l1-headers-transition-order-20261205.md).

Вопрос о месте с требованием модели без значения снят 2026-12-02: ответ есть в книге (`#colon-declares`),
форма поставлена неверно — [model-requirement-without-value-found-in-norm-20261202.md](../model-requirement-without-value-found-in-norm-20261202.md).

Вопрос о печати указателя на место завершившегося кадра решён Opus по общему правилу 2026-12-02 (ответ автора от
1 декабря об отслеживании ошибок): [pointer-to-ended-frame-place-print-ruled-20261202.md](../pointer-to-ended-frame-place-print-ruled-20261202.md).

Вопрос о печати указателя на примитив вне всех слотов закрыт ответом автора 2026-12-01:
[pointer-to-primitive-outside-slots-answered-20261201.md](../pointer-to-primitive-outside-slots-answered-20261201.md).

Вопрос A3 закрыт ответом автора 2026-11-23: [answered-A3-root-own-reference-20261123.md](https://github.com/michael0xf/LMX/blob/4a196d8c8b77/LMX_blog/q/answered-A3-root-own-reference-20261123.md).
