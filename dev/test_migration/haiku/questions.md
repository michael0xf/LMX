# Вопросы партии 01 (tests/l2)

Исполнитель: haiku. Правила: `dev/test_migration/sonnet/RULES.md` at коммит `53025520a` (правила 1–24).
Нумерация общая: колонка `question` в [cards.tsv](cards.tsv). Прогонов не было.

## Закрытые ответами

- Q1. Область в корне программы R0 (правило 9): обычным `const:` в достигнутом коде; вход и колонка входа не меняются.
  Ответ Codex, коммит `4aa4dc814`.
- Q2. Запись `p := value` в объявленное место (правило 11): для простого имени, указателя и элемента `q[0]`.
  Ответ Соннета (вариант а): да, для объявленных мест, в том числе указателя и элемента.
- Q3. `sendMessage` → `send`: да, `send` — переименованный `sendMessage` (аудит Codex, Message transport), смысл тот же.
- Q4. Библиотеки `lib/lib_a`, `lib/lib_b`, `lib/lib_c`, `lib/lib_m`, `lib/lib_owner`: остаются класс B (вариант б).
- Q5. `os/os_walk_values.lm2`: база переноса — текущие байты (вариант а).
- Q6. Незарегистрированные `timing/values.lm2` и `sha/sha256_million.lm2`: класс E, не переписываются. Нативные
  переводятся по правилу 9; вызовы `c.*` не меняются (правило 8).
- Q7. `tests/l2/suite.tsv:16`: входит в текущий набор (решение Codex). Обход: [reach-predef-summary.txt](reach-predef-summary.txt).
- Q8. Две копии `replay.lm2`: живая — `selfbuild/tools/replay.lm2` (`selfbuild/inputs.sha256:183`); `tools/l2/replay.lm2`
  — старый путь, учитывается в прежних проверках.
- Q9. `tools/l2_s2_migrate_main.py`: по корпусу не запускать.

## Открытые

- Q10. `const:` внутри ветви `os:` (`os/os_select_only.lm2`, `os/os_walk_values.lm2`). Правило 9 описывает `const:`
  в достигнутом коде; ветви `os:` — выбор до исполнения. Применено по аналогии: одна область под одним `const:` в каждой
  ветви, имена областей совпадают между ветвями (`os_common_case`, `mix_case`, `twice_case`), чтобы корневой вызов
  выбирал ветвь. Вопрос: допустим ли `const:` внутри ветви. Если нет — класс B для обоих файлов.
- Q11. Правило 22: корневые именованные Structure (`Integer:`, `Extra:`, `a: independent:` и др.) в
  `rr2/unit_rr2_qualified_merge_root.lm2` объявлены без `const:`. Текст принят как подготовка, но по правилу 22
  такие объявления переводятся через `const:`. Исправление — в следующей партии. Также `State:` в
  `os/os_walk_values.lm2` уже переведён через `const:`.
- Q12. Пара `os/os_walk_values.lm2` ↔ `selfbuild/tests/os/os_walk_values.lm2` не сводится: копия `selfbuild` описывает
  другой код (`os_mix\code\last`, без `State`, с формалом `os_mix (int: a; int: b)`). Тексты разные; перевод копии
  `selfbuild` — отдельная задача. Различие записано в [pairs-06.md](pairs-06.md).
- Q13. Пара `bits/bit_values.lm2` ↔ `selfbuild/tests/bits/bit_values.lm2`: код сходится, комментарий о `--walk-methods`
  различается (`stays native … OPEN` и `walked since slice 259`). Текст копии сохраняет свой комментарий (правило 15).
