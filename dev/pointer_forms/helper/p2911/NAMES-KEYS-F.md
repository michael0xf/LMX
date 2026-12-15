# NAMES-KEYS — секция F: hosted-фронтенд (функции имён и ключей)

Запрос CODER-HELPER-S2-NAMES-KEYS-20261204-S2, секция F. helper, 4 декабря 2026.

Норма: docs/spec/LMX_grammar.ru.md #identifiers :121-131; docs/spec/LMX_semantics.ru.md #fields :321-346;
docs/spec/reference/field-name-keys.md; projects/graph-input.md #names-rollout шаг 3 (:13).

## Действующие копии

Проверка `python -I -B dev/pointer_forms/coder/p2911/shadow_check.py` по обоим деревьям
(build2/opus-lw/strings-check/tree-win и tree-linux, результаты совпадают):

| путь в selfbuild | действующая копия |
| --- | --- |
| src/l2src/l2_frontend_helpers.lm2 | dev/pointer_forms/sonnet/src/l2src/l2_frontend_helpers.lm2 (SHADOWED) |
| src/l2src/l2_frontend_core.lm2 | dev/pointer_forms/sonnet/s5/src/l2src/l2_frontend_core.lm2 (SHADOWED) |
| src/l2src/l2_frontend_lower.lm2 | dev/pointer_forms/sonnet/s5/src/l2src/l2_frontend_lower.lm2 == dev/linux_bootstrap/sonnet/astra_port/src/l2src/l2_frontend_lower.lm2 (SHADOWED, содержимое совпадает) |
| src/l2src/l1_backend_text.lm2 | содержимое дерева == selfbuild == носитель dev/leaf_writer/opus/l1/tree1c/src/l2src/l1_backend_text.lm2 (tree1c — единственный держатель в цепочке; все три копии побайтово равны, cmp проверил) |

В пяти функциях ниже l1_backend_text.lm2 не участвует: ни одна из них там не объявлена и не вызывается
(grep по файлу пуст).

## Пять функций

Важно: `lm_compiler_bind_admit` в запрошенных трёх файлах (core / helpers / l1_backend_text) НЕ объявлен —
он в l2_frontend_lower.lm2:584 (это и есть активная копия; сам вызов активен из core/emit).

| функция | объявление (файл:строка) | снимает ли обратные кавычки | сворачивает ли внутреннюю пару | чем проверено |
| --- | --- | --- | --- | --- |
| `lm_compiler_exact_ident` | dev/pointer_forms/sonnet/src/l2src/l2_frontend_helpers.lm2:852-858 | ДА — только внешнюю пару: требует length ≥ 3 и байты 96 с обоих концов, затем `out\data := t\data + 1U; out\length := t\length - 2U` (:855-856); внутренность отдаёт `lm_compiler_ident_word` | НЕТ — внутренность отдаётся в `lm_compiler_ident_word` (helpers.lm2:757-783), который отвергает байт 96 и любой не-словесный байт, поэтому `` `a``b` `` и `` `` `` дают 0 | чтение активной копии |
| `lm_compiler_bind_spelling` | helpers.lm2:860-865 | только внутри проверки: `ident_word(t)`, иначе `exact_ident(t, @v)`; сам токен `t` не изменяется — вызывающий код продолжает работать с байтами токена | НЕТ — `` `a``b` `` даёт 0 (ident_word отвергает 96) | чтение активной копии |
| `lm_compiler_bind_admit` | dev/pointer_forms/sonnet/s5/src/l2src/l2_frontend_lower.lm2:584-597 | через `exact_ident` на точной ветке (:592) | НЕТ | чтение активной копии |
| `lm_compiler_payload_same` | helpers.lm2:1895-1915 | ДА — по одной внешней паре с КАЖДОЙ стороны независимо (:1906-1911: `an >= 2U && ad[0] = 96 && ad[an - 1U] = 96` → сдвиг на 1 и минус 2) | НЕТ — байты внутренней пары сравниваются как данные; `` `x` `` и `x` сравниваются равными («старое равенство») | чтение активной копии |
| `lm_compiler_payload_eq` | helpers.lm2:2552-2567 | ДА — одну внешнюю пару только со стороны атома (:2560-2562); сторона `char@ s` не трогается | НЕТ | чтение активной копии |

Опорные проверки внутри: `lm_compiler_ident_word` (helpers.lm2:757-783) допускает `[A-Za-z_][A-Za-z0-9_]*`
и особую форму «слово, пробел, цифры» (:769-777); `lm_compiler_text_same` (helpers.lm2:793-799) — сырые
байты без снятия; `lm_compiler_text_eq` (helpers.lm2:7-15) — сырые байты против C-строки.

## Действующий отказ для имён в обратных кавычках

| факт | файл:строка | действующая копия | чем проверено |
| --- | --- | --- | --- |
| Главный отказ: точный идентификатор не может имя связывания — `"an exact identifier cannot name a binding yet"` | dev/pointer_forms/sonnet/s5/src/l2src/l2_frontend_lower.lm2:595 | sonnet/s5 == astra_port == копия дерева | чтение; отказ охватывает ВСЕ точные имена (даже `` `x` ``) — точная ветка (:592-595) всегда кончается ошибкой |
| Отказ для точного имени-слова языка: `lm_compiler_bind_reserved` — «is a word of the language: a program cannot bind it» | lower.lm2:594 (+ текст в lower.lm2:600-602) | та же | чтение (`` `if` `` и т.п.) |
| Косвенный отказ для непростой внутренности (`` `a+b` ``, `` `a b` ``, `` `a``b` ``): `bind_spelling` = 0 → ветка объявления отвечает «a named Structure field needs a name» | dev/pointer_forms/sonnet/s5/src/l2src/l2_frontend_core.lm2:9302-9303 (та же форма на :10021-10023) | sonnet/s5 == дерево | чтение |
| Вызывающие коды `bind_admit` (объём отказа): объявления полей, формалов, entry-сигнатура | core.lm2:1915, 8549, 8920, 9046, 9085, 9205, 9231, 9293, 9310, 9339, 9367, 9398, 9411; dev/pointer_forms/sonnet/s5/src/l2src/l2_frontend_emit.lm2:5154 | sonnet/s5 == дерево | grep по активным копиям |

Против нормы: grammar :123 («Токены `x` и `` `x` `` обозначают разные имена») и план
(projects/graph-input.md :13: «Заменить снятие кавычек в `lm_compiler_payload_same` и
`lm_compiler_payload_eq` с учётом роли их вызывающего кода») — снятие кавычек в payload_same/payload_eq и
полный отказ bind_admit — это прежнее поведение, которое шаг 3 плана назначает заменить.

## Проба через lmx-dev check:translate

`mcp__lmx-dev__service_status` вызван в начале работы: **«окно закрыто»** — "Compiler window is closed.
The lead must grant a permit from CLI after freeing the pipeline" (pipelineBusy=false, но разрешение
компилятора не выдано). Проба check:translate НЕ выполнялась; обходного пути нет и не делалось.

Фактические наблюдения отказов имён на графовом маршруте (интерпретатор, зонд coder-ptrfix01) — в
NAMES-KEYS-H.md (пробы nh_02, nh_04, nh_06): маршруты run/check этого зонда точные объявления
СТРОЯТ (без отказа), т.е. отказ bind_admit живёт в hosted-фронтенде, который на зонде недоступен
(emit отвечает 5 равномерно), а окно check:translate закрыто.
