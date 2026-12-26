# Девять решений автора для договора: предложение (mac-opus, 26 декабря 2026)

Для `fable_pc`, по его письму. В договор ещё ничего не внесено. Русская фраза идёт в русскую пару, где она есть; у CORE.md русской пары нет.

Из десяти решений четыре в договоре уже стоят целиком или частью. Их не повторяю, только дополняю.

| № | Решение | Что в договоре сейчас | Что предлагаю |
| --- | --- | --- | --- |
| 1 | Отпечаток ядра | CORE.md:235: «The seed is the C snapshot of generation 2 …». Что особого инструмента нет, не сказано | добавить фразу |
| 2 | Число функций C | «одна функция на метод» искал по-русски и по-английски в `docs/spec`, `html`, `provenance`: нет. Противного не сказано | добавить фразу |
| 3 | Ожидание | **уже стоит:** CORE.md:764–768, с верхним пределом и пробуждением | убрать устаревший конец |
| 4 | Ядро и Thread программы | CORE.md:329 говорит, что ядро разделено и ни один актор не несёт его целиком. О программе не сказано | добавить фразу |
| 5 | R0 | CORE.md:66 описывает R0, но не говорит, что он такой же актор | добавить фразу |
| 6 | Статические адреса | нет | добавить абзац |
| 7 | Таблица — обычный LMX | нет | добавить фразу |
| 8 | Граф восстанавливается один раз | **уже стоит:** kernel-implementation.en.md:155–157, «is read by the parser once, before its native code runs» | добавить о независимости от интерпретатора |
| 9 | L1 и L2 | об L1 см. ниже; о вложении по значению в L2 не сказано | добавить фразу |
| 10 | Чтение массивов | **уже стоит:** CORE.md:733, «several Threads may read the same arrays, and none writes them» | ничего |

## Фразы

**1. CORE.md, после «The seed is the C snapshot of generation 2 …» (:235)**

> The seed is no separate product, and no special tool makes it: it is the same C that the kernel generates from its sources, L2 through L1, carried to another platform.

**2. kernel-implementation, строка таблицы «Translator» / «Транслятор» (:139 / :127), фразой после таблицы**

> The number of C functions made from one LMX method is not limited: the translator makes as many as the translation needs.
>
> Число функций C, порождённых из одного метода LMX, не ограничено: переводчик делает их столько, сколько нужно переводу.

**3. CORE.md:769–770: убрать последнюю фразу** «The kernel still looks and sleeps a millisecond until the wait is built». Ожидание построено: `platform.lm2` ждёт с пределом и будит (`pthread_cond_timedwait`, `pthread_cond_signal`).

**4. CORE.md, после «… each one holds only its own work.» (:330)**

> The kernel is no part of the Thread of a program. The translator, the interpreter and the other parts are actors of their own, and a program creates as many actors as it needs; an actor of the kernel and an actor of a program are of one kind.

**5. CORE.md:66, после описания R0**

> R0 is an actor like any other; only the stub that starts it is different.

**6. kernel-implementation, после таблицы, рядом со строкой «Graph builder» / «Построитель графа» (:136 / :125)**

> The builder computes a static address and stores it as an ordinary pointer record, under four conditions. Every step of the reference is static: a name backward or upward, the leading `\`, a literal index. Names are resolved by the one method that the translator asks too. A target declared later in the text is completed at the end of the construction, before any code runs; a target that is not found is refused by words. The result is an ordinary pointer record, so copying, `merge`, transfer between arenas and `sys.toLmx` treat it as one written at run time. A reference with a step that depends on a runtime value stays as written and is computed in the frame.
>
> Построитель вычисляет статический адрес и кладёт его обычной записью указателя при четырёх условиях. Все шаги ссылки статические: имя назад или вверх, начальный `\`, индекс-литерал. Имена разрешает один метод, тот же, который спрашивает переводчик. Цель, объявленная в тексте позже, доделывается в конце построения, до запуска любого кода; если цель не нашлась, это отказ словами. Результат — обычная запись указателя, поэтому копирование, `merge`, перенос между аренами и `sys.toLmx` обращаются с ней как с записанной во время работы. Ссылка, шаг которой зависит от значения времени исполнения, остаётся как написана и вычисляется в кадре.

Об элементе массива, который можно изменить в размере, в журнале сказано: «хранится как описатель и индекс». Построено ли это, я не проверял, поэтому во фразу не внёс.

**7. kernel-implementation, рядом с абзацем об одном парсере**

> A table is ordinary LMX. The common parser reads it, and code walks the finished graph; there is no parser for tables.
>
> Таблица — обычный LMX. Её читает общий парсер, а код обходит готовый граф; отдельного парсера для таблиц нет.

**8. kernel-implementation.en.md:155–157, после «… before its native code runs»**

> This does not depend on the interpreter: work with the graph is a base of the language, and a compiled program has it with no interpreter present.
>
> От интерпретатора это не зависит: работа с графом — основа языка, и у собранной программы она есть без интерпретатора.

**9. L1_spec, раздел 1 «Scope», и L2_spec, рядом с абзацем о `A := B` (:306)**

> The grammar of L1 repeats that of LMX. Its semantics is chosen to suit the translation to C.
>
> Грамматика L1 повторяет LMX. Семантика L1 выбрана так, как удобно для перевода в C.

> In L2 only primitives lie in a record by value. An Array is assigned by copying its storage.
>
> В L2 по значению в записи лежат только примитивы. Массив присваивается копированием его storage.

Известный вызов именем C: журнал говорит, что это внесено в раздел 12 `L1_spec` 19 декабря.

## Вопросы

1. **Пункт 9 против L2_spec_en.md:351.** Там сказано: «`LmxThread` with `LmxMsg` as its first member by value». Это вложение записи в запись, а слова автора: «В L2 я не помню никаких вложений по значению сложней чем примитивы». Описывать ли это как устройство ядра в L1, или договор здесь надо менять?
2. **Пункт 1 и отложенное решение** о минимальной части графа в отпечатке: моя фраза говорит только о C и о графе молчит. Достаточно ли этого, чтобы не предрешать ответ автора?
