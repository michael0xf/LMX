# Живы ли два решения, принятые до редизайна 14 декабря (поиск, только чтение)

Дата: 2026-12-26. Исполнитель: finder. Запрос: fable_pc. Судит fable_pc.
Строки ниже — точные места в текущем дереве `main`; цитаты проверены по файлам. Пути тестов — от `lmx-dev/kernel-3/`.

## 1. Имя-шаблон типа с выражениями (решение 12 декабря; таблица JOURNAL-DECISIONS-NEW строки 22 и 25)

Заявлено: `[a]@(b)T` и `[c]@(d)T` — один тип; системное имя — шаблон `[n0]@(n1)T`; поля хранят значения счётчиков.

**Вывод: не жив. Прямо отменено 14 декабря и в ядре, и в книге, и в правилах.**

### Ядро (lmx-dev/kernel-3/kernel)
- `builder.lm2:2241` — «Keep the complete written type expression. **Never rename counters n0/e0**, intern an expression by spelling, or evaluate it in the builder's scope.» (отрицание решения)
- `types.lm2:805–806` — «The raw expression graph is its own description. A display spelling may exist in address->name; **it never serves as type identity**.»
- `types.lm2:819–820` — «a TYPE with a template has no text name here, its name is template_name, the raw expression Structure».
- `types.lm2:1965–1966` — «Computed descriptions are fresh in the supplied frame/local arena. **Equal text or equal counters never identify their scope.**»
- `builder.lm2:2120–2131` — для счётчика-слова маркер хранится в поле `requirements` (глубина) или `rank` (ранг); поле хранит **указатель-маркер на выражение**, а не значение счётчика. Поправка к формулировке «поля хранят значения счётчиков».
- В ядре слов `n0`, `n1`, `e0` как системных имён головы не найдено (grep `\bn0\b|\bn1\b` по kernel/*.lm2 — пусто).
- Слово «шаблон» в ядре означает общий дескриптор/шаблон поля (`template :@@`, `arena_family_…_template_rank`), а не системное имя головы.

### Тесты (lmx-dev/kernel-3/tests)
- `tests/types_arenas.lm2:276` — `canonical "[n]@(m)T: w\n"` (счётчики под именами n, m; единственный тест такой головы). Ожидание: `code = 0` = PASS; проверяется только копирование и печать, **не** равенство типов.
- `tests/array_computed.lm2:3–11` — `out :[n]int`, n — вход метода; `run` возвращает 0 = PASS. Вычисляемая длина — работает.
- `tests/interpreter_check.lm2:418` — `out :[n]int` с `n = 4U`; ожидание 46 (длина 4 · 10 + 6). Работает.
- `tests/p0_square_terminal.lm2:19, 25–26, 87, 166` — `v :[n + size()][m]int`, режим 1: «Unknown dynamic axes remain the original declaration graph» (166). Ожидание: не имя-шаблон, а исходный граф объявления.
- Тест, где два типа с разными именами счётчиков считаются одним, **не найден**.

### Документ TYPE-TEMPLATE-STRUCTURE.md
- Файл последний раз менялся 2026-12-14 (коммит `3ac52c293`).
- Действующая часть, §1, строки 12–14: «Полная написанная форма … `[n]@(m)T` не получает другой головы с номерами вместо `n` и `m`. … Совпадение их текста не делает одинаковыми лексические привязки.»
- §5 «История», строка 117: «Их системные шаблоны и общие дескрипторы вычисляемого типа заменены действующим правилом разделов 1–2б».
- Сводка решений К51, строка 133 — там и стоит «тип с выражением отождествляется по имени-шаблону». Это прежнее решение, заменённое.

### Книги
- `html/LMX_grammar.en.md:951` (14 декабря) — «The graph retains the complete written head `[n]@(m)T` and both expression Structures. `n` and `m` keep their lexical bindings; **numbered template names do not replace them**.»
- `html/LMX_grammar.en.md:953` — «Equal results do not require one global address.» Фразы «`[a]@(b)T` и `[c]@(d)T` — один тип» в книгах не найдено.

### Правила редизайна
- `lmx-dev/redesign/astra/01-LMX-rules.ru.md:134` (14 декабря, коммит `3ac52c293`): «Замена выражений в голове на `e0`, `e1`, `n0` и подобные системные шаблоны **отменена**. Совпадение текста выражений не делает совпадающими их лексические привязки.»

## 2. `choose` по последовательности полных типов; `type(a b)` даёт упорядоченную группу (решение 13 декабря; строка 140)

Заявлено: `choose` выбирает ветвь по последовательности типов; `type(a b)` — упорядоченная группа.

**Вывод: в ядре не найдено. Контракт говорит иное, чем ядро.**

### Книга
- `html/LMX_semantics.en.md:2285–2310`, якорь `choose-type-branch`: `choose` в примерах принимает **один** аргумент: `choose(T)`, `choose(type(x))`. «`choose` considers only `case` branches **in order** and selects the first match». Порядок здесь — порядок ветвей `case`, а не порядок аргументов `type(...)`. О нескольких аргументах `type(...)` в этом разделе ничего нет.

### Ядро
- `kernel/modifiers.lm2:165–170` — «types holds the descriptions of the operands in their order: one today, more (`choose(type(a b))`) are told as `several`». При `count != 1` возвращается `Modifiers\branches\several`. Это единственный след формы с двумя аргументами, и он **отказ словом** `several`, а не работающий путь.
- Все вызовы `arena_owner_types_count_found_to_int\branch` в интерпретаторе передают `1U`: `kernel/interpreter.lm2:750, 762, 776`. Путь с двумя аргументами до `several` не доходит.
- `kernel/walk.lm2:21314` — «A `choose` or a `type` of the program is a call that runs … not written yet».

### Контракт (расхождение с ядром)
- `docs/spec/CORE.md:19` — «`type(a b)` produces an ordered group of types.»
- `docs/spec/TYPE_REFERENCES.md:237` — «`type(a b)` даёт группу TypeRef в порядке `a`, `b`, включая повторы.»

### Тесты
- `tests/choose_operation.lm2:40–51` — все вызовы `choose(type(...))` с **одним** аргументом; возврат 6 при неудаче, 0 — PASS.
- `tests/choose_kept_type.lm2:29–33` — `choose(T)` и `choose(type(x))`, один аргумент; возврат 2 или 3 при неудаче, 0 — PASS.
- `type(...)` с двумя аргументами в тестах программ LMX **не найден** (найдены только внутренние функции ядра `Walk\state_slot_out_to_int\type(...)`, `Builder\arena_head\type(...)`, которые с языком `type(a b)` не связаны).
