# Контрольные входы sys\ и адреса — SOL-HAIKU-SYS-FIXTURES-20261203-07

Только поиск и запись в эту папку. Канон, Git и сборка не менялись, компилятор не запускался.
Ожидания ниже — из канона или из уже наблюдённой строки witness; где ожидание выведено арифметикой, это отмечено.

## Покрытие входов

| Вход | Статус | Существующий исходник | Новая фикстура |
| --- | --- | --- | --- |
| `T: S` как группа, `10 * S` при `S: 2 + 3` | **не покрыт исполняемо** | Только текст: `docs/spec/EXPRESSION_ALGORITHM.md:46, 56–59`; `docs/spec/EXPRESSION_GROUPING.md:40, 49`; `docs/spec/CORE.md:401`. Проверка `docs/spec/validation/expression_grouping_reference_test.py` — «host contract checks, these do not execute LMX source». В `expression_grouping_cases_20261124.json` строки `10 * S` нет. | `group_t_s.lm3` |
| `f :: int -> (int int)` | **покрыт** (только объявление) | `tests/doc_examples/src/ARROW_EXAMPLES.b18.lm3:1`; также `docs/spec/ARROW_EXAMPLES.md:52` | не добавлена |
| `SumSignature :: @SumData` | **не покрыт** | Текст: `docs/spec/LMX_semantics.ru.md:1316`, `docs/spec/LMX_semantics.en.md:1400`. В `tests/spec_revision_examples/src/CORE.b01.lm3:1` — `SumSignature :: (int: first; …)`, не `@SumData`. | `sum_signature_data.lm3` |
| указатель `p` на `Case\keep`, `f(p)` | **не покрыт** (есть только прямой адрес) | Прямой адрес: `dev/pointer_forms/codex/p2911/compile_address_operand.lm3`, вызов `probe(@Case\keep)`; witness: `steps/witnesses/opus-2911-shallow-copy-20261203/compile-address-operands.tsv`, строка 2 | `pointer_case_keep.lm3` |
| `sys\compile(p)` | **не покрыт** (есть только `sys\compile(@Case\keep)`) | `compile_address_operand.lm3`, блок `Trial`; witness строка 3, фаза `run-3` | `pointer_case_keep.lm3` |

Формы объявления указателя взяты из существующего покрытого примера `CORE.b01.lm3:10` — `@SumSignature: sumPtr SumContext\sum`. Для структурного указателя там значение без `@` (путь к полю). Поэтому в `pointer_case_keep.lm3` стоит `@Case: p Case\keep`.

## Ожидаемые значения, адрес, эффекты

### 1. `group_t_s.lm3` — `10 * S`

- Значение: `result` = **50**. Источник: канон (`docs/spec/CORE.md:401`: «`10 * S` means `10 * (2 + 3)` and yields 50»).
- Адрес: не релевантен.
- Эффекты: нет побочных; `S` — данные, операторы внутри S не захватывают внешние вхождения.
- Проверка: `result == 50`. Host-модель (`expression_grouping_reference_test.py`) это не проверяет, нужен прогон LMX.
- Не добавлял: `10 * T` при `T: S`. Канон говорит только, что ссылка-атом `S` в объявлении `T: S` даёт группу, значение `10 * T` не записано. Если нужно — отдельный вопрос автору.

### 2. `sum_signature_data.lm3` — `SumSignature :: @SumData`

- Значение: `answer` = **5** (2 + 3). Выведено арифметикой из тела `sum` и правила позиционных входов `first`, `second`. Наблюдения нет.
- Адрес: `@SumSignature` сообщает адрес именованного шаблона `SumData`; `sumPtr` указывает на `SumData\sum`.
- Эффекты: `::` не исполняет defaults и не сканирует тело (`LMX_semantics.en.md:1400`).
- Проверка: `answer == 5`; отдельно — объявление принято без ошибки.

### 3. `pointer_case_keep.lm3` — `f(p)` и `sys\compile(p)`

Блок `Probe` (`probe(p)`):
- Значение `seen` = **117** (17 + 100). Совпадает с witness-строкой 2 для прямого адреса (`seen 117, entered 1, keep_marker 117`).
- Адрес: `p` хранит адрес `Case\keep`, а не копию. Доказательство: `marker` меняется через `p` и виден как `Case\keep` (117).
- Эффекты: `entered` = 1; `called` = 0, потому что `Observed\called := 1` стоит внутри `keep` и выполняется только при запуске `keep`, а `probe` его не запускает (так же в witness-строке 2); `plain_marker` = 23.

Блок `Trial` (`sys\compile(p)`):
- Норма (`docs/spec/LMX_semantics.ru.md:191`: компиляция «не запускает точку входа S»): `keep` не исполняется, `entered` и `called` остаются 0 в отдельном прогоне; `marker` = 17.
- Если компиляция возвращается штатно, `after` = **91**.
- Наблюдение только для прямого адреса: witness-строка 3 — фаза `run-3`, `after` = 0. Для `p` наблюдения **нет**, прогон не делался (сборку не запускал).
- Причина `run-3` в материалах не установлена (см. `build2/sol-scope-haiku-compile.md`, раздел 4).

## Открытые вопросы (не решаю сам)

1. **Арочная сигнатура и `add(2 3)`.** `tests/doc_examples/src/ARROW_EXAMPLES.b19.lm3`: `Binary :: int -> (int int)` и `Addition` с двумя `int`-входами и `return: int`, вызов `add(2 3)`. По тексту `docs/spec/LMX_grammar.en.md:804` входы идут слева, результат — последний TYPE; `int -> (int int)` читается как один вход `int` и групповой результат из двух `int`. Тогда пара `Binary`/`Addition` не сходится по числу входов и результату. Похоже на противоречие в примере; решение за автором или Opus. Фикстуру b19 не менял.
2. **Форма указателя на структуру**: `@Case: p Case\keep` (как в `CORE.b01`) или `@Case: p @Case\keep`. Канон значения адреса даёт `@S` в вызовах, в объявлении CORE.b01 — путь без `@`. Выбрал форму CORE.b01; если автор уточнит иначе, исправлю одну строку.
3. **`run-3`** — метка не определена в прочитанных материалах; для `p` тот же статус ожидаю, но не наблюдал.

## Что не трогал

- Канонические документы, `tests/`, `dev/pointer_forms/`, Git — не менял.
- Новые фикстуры только в `build2/sol-sys-operand-haiku/`: `group_t_s.lm3`, `sum_signature_data.lm3`, `pointer_case_keep.lm3`. Не покрытые входы добавлены, покрытые (`f :: int -> (int int)`, `probe(@Case\keep)`, `sys\compile(@Case\keep)`) только описаны.
