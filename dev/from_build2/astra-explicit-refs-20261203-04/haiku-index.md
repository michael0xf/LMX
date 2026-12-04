# Индекс: голые именованные структуры вместо `@` — ASTRA-EXPLICIT-REFS-20261203-04

Только поиск. Отслеживаемые файлы, сборка, git не менялись.

## Поправка автора (учтена)

- Примитивные типы в `::` — не структуры, `@` там не нужен.
- Операторы в выражении не требуют `@`.
- В примерах выражений `@` обычно не нужен: там структура подразумевается группой, а не ссылкой.
- Ссылка-атом в объявлении структуры — правильная форма: это группа, а не указатель.

Из этого следует: кандидаты из примеров выражений ниже **не считаются нарушениями**. Единственное, что остаётся вопросом, — текст §6.4 (`copy(@A)`) как норма для вызова методов; применять ли его к примерам, решает автор.

## Охват и метод

- Область: `docs/spec`, `docs/short`, `docs/core_catalog` (без сгенерированных `bindings`, `adapter_plans`, `signatures`, `signature_adapters`), `design`, `dev` (md и код). Исключены `html/`, `docs/tasks/`, `build2/`.
- Просмотрено 16927 файлов, 854 сгенерированных каталога пропущено.
- Сканер: `scratchpad/coder/astra_scan2.py` (только чтение). Полные таблицы: `scan-full.tsv`, `scan-templates.tsv` в этой папке.
- Учитываются кодовые блоки и обратные кавычки в Markdown и все строки `.lm1/.lm2/.lm3/.lmx`.
- Вызовы: `sys\compile|check|checkL3|translate|native|toLmx|changeParent`, `copy`, `merge`, `import`, `call`, `signature`, `checker`. Класс аргумента — по объявлениям того же файла.

## Канонические правила

1. `copy`/`merge`/`import`: целый источник передаётся как `@Source` — `copy(@A)`, `merge(@A @B)`. Источник: `docs/spec/kernel-implementation.ru.md`, §6.4, строки 973–1034.
2. Голое упоминание структуры — тип `lmx` (ссылка-значение), `@link` — обычный указатель на всю структуру. Источник: `docs/spec/REVISION_2026-12-02_ARRAYS.md`, §5, строки 105–125.
3. Таблица вызовов: `call(@A @C)` (`docs/spec/LMX_semantics.ru.md`, строка 1207).
4. `sys\…`: явного правила про `@` в lmx-dev не найдено. В прозе стоит `sys\compile(S)` (`docs/short/KERNEL.md` строка 119; `docs/spec/CORE.md` строка 471), в пробе — `sys\compile(@Case\keep)` (`dev/pointer_forms/codex/p2911/compile_address_operand.lm3`). Неоднозначно.

## Вопросы автору (нужна норма)

- Применять ли §6.4 (`copy(@A)`, `merge(@A @B)`) к примерам выражений и к примерам вызова методов или только к тексту правила. Примеры без `@` в текущих документах: `docs/spec/TENSOR_EXPRESSIONS.md:293, 301, 309, 317` (`copy(IndexDefaults)`); `docs/spec/patterns/LMX_regression_examples.to_fable.en.md:2762` (`sys\compile(RevisionUnit)`), `:2779` (`copy(Source)`), `:2872` (`merge(Source)`).
- Форма `call` в прозе: `docs/spec/LMX_semantics.en.md:2048` и `…ru.md:1964` пишут `call(D, C)`, таблица в той же спецификации (`ru.md:1207`) — `call(@A @C)`. Какая форма каноническая.
- Форма `sys\native(C)`, `signature(C)` — `C` плейсхолдер роли или обычный аргумент. Строки: `LMX_semantics.en.md:1637`, `…ru.md:1553`, `…en.md:3489`, `…ru.md:3314`.
- Тестовые программы `dev/` (`merge(Model)`, `merge(Wide)`, `merge(Integer)`, `merge(Extra)` в `dev/l2src_sandbox/tests/unit_*.lm2`; `call(Self)` в `dev/leaf_writer/opus/l1/tree-a4d|a4e/tests/graph/*.lm3`; `copy(One)`, `merge(Both)` в `dev/pointer_forms/codex/p2911/composition_*.lm3`): владелец теста решает, норма это или намеренный отказ (`unit_k03_prefix_merge_stmt_refused.lm2:5`).

## Не нарушения (по поправке автора)

- Примеры выражений с вызовом по имени: `copy(Query\run(items; 1))` (`docs/spec/patterns/examples/SBCL_comparison/S05_comparision.md:99`, `…/source/lmx/procedural/S05.lm3:17`); `merge(FxOwnPolicy\make(@Operand); …)` (`docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:8062`).
- Шаблоны `lhs :: rhs`: `PrioritySignature :: PrioritiesTemplate` (`LMX_semantics.*:1454, 2735`), `PairSignature :: PairData` (`LMX_semantics_guide.*:612, 615`), `Cell :: BridgeCallbackCellMake` (`core_catalog/bridge/callback_slots.lmx:37`), `FrameTarget :: FrameTargetData` (`signature_adapters.lmx:48`). Примитивный rhs `::` — не структура, `@` не нужен. Структурный rhs — группа в объявлении; нарушение только если автор скажет иначе. Строки с `->` и `IO` — аналогии с Haskell, их не трогать.
- Ссылка-атом в объявлении структуры — правильная группа, не указатель.

## Корректные случаи (не трогать)

- Уже с `@`: `copy` 2377, `merge` 246, `call` 61, `sys\compile` 1.
- Уже указатель (объявлен `@…: name`): 754 (в основном `call`/`copy`/`merge`).
- Массив: 18. Обычный аргумент (`int`): 4. Литералы: 61.

## Неразобранное

- 4945 аргументов `UNKNOWN` — в основном плейсхолдеры в прозе и имена без объявления в том же файле. Список в `scan-full.tsv`, фильтр по `class=UNKNOWN`.
- `sys\…` с `UNKNOWN` — плейсхолдеры `S`, `Struct`, `Parent` в прозе.
