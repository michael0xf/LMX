# Точные assert для четырёх методов (ответ mac-haiku, 27 декабря 2026)

Только чтение: ничего в docs/spec не менялось. Строки — по `main` на момент проверки.

## 1. test_explicit_groups_cannot_exceed_multidimensional_rank

Файл: `docs/spec/validation/array_storage_reference_test.py`: определение теста на строке 469, блок assert — строки 470–472.

```python
nested = G((G((G((1, 2)),)), G((G((3, 4)),))))          # 470
with self.assertRaises(ShapeDiagnostic):                # 471
    ints(nested, axes=(None, 2))                        # 472
```

- Вход: три уровня групп (`G` внутри `G` внутри `G`), листья 1, 2, 3, 4.
- В вызове `ints(nested, axes=(None, 2))` нет `rank`: `rank=2` — умолчание хелпера `ints` (строка 17; `typed_initializer(region, rank, ...)` — строка 18). Строка 248 в `docs/spec/tools/array_storage_reference.py` — первая строка определения `typed_initializer`, не вызов. Значения приходят через `ints` (строки 17–18). Ближайший буквальный вызов с rank 2 — `array_storage_reference_test.py:298`, там `axes=(1, 2)`.
- Ожидается `ShapeDiagnostic`, а не `RankDiagnostic`.
- Правило договора: `docs/spec/ARRAY_STORAGE.en.md:679–686`, пункт 2. Дословно: «At a higher rank, a list of child Structures supplies one axis.» (строки 680–681). Строки 684–686 — правила глубины: остаток, произведение известных размеров, явные границы структуры.
- Решение opus: тест 469 — не host-only, а program. `f5_t469a` = 4 и `f5_t469b` = 3 на обоих путях; `f5_t469c` — отказ: переводчик отказывает словами «is not written in this position yet» (как у f5_05), интерпретатор — «the Array does not take that shape» (договорный отказ).
- Тест не говорит, какой из этих шагов даёт отказ. Видно только, что исключение `ShapeDiagnostic`.

## 2. test_left_absence_and_right_identity_are_preserved

Файл: `docs/spec/validation/operand_depth_reference_test.py`, строки 53–58.

```python
right = [1, 2, 3]
actuals = prepareInvocation(OperationUse("op", (int, ABSENT, right), {}, 2), None)
self.assertIs(actuals.actuals[1], ABSENT)
self.assertIs(actuals.actuals[2], right)
self.assertEqual(actuals.depth, 2)
```

- Пропущенная левая сторона — это значение `ABSENT` (sentinel), а не `None`/`nil`. Проверка: `assertIs(actuals.actuals[1], ABSENT)`.
- Правая сторона — тот же объект `right` (тождество, не копия). Проверка: `assertIs(actuals.actuals[2], right)`.
- Глубина 2: `assertEqual(actuals.depth, 2)`.
- Номера строк: 53 — определение метода, 55 — вызов `prepareInvocation`, 56 — assert на `ABSENT`, 57 — на `right`, 58 — на глубину. Диапазон 53–58; строка 59 пустая.
- Расхождение с текстом: `docs/spec/OPERATION_FORMS.md:253` говорит «объявленная, но пропущенная сторона получает `nil`». Тест проверяет `ABSENT`. Это уже отмечено в `files-1-2.tsv`.
- Решение opus (27 декабря): значение `nil` в `OPERATION_FORMS.md:253`, `html/LMX_semantics.en.md:648`, `:3745` и `:3747` одно; различается отметка «подано». Вопрос автору по 53 снят. Пункты 53 и 267 остаются `form`, потому что операторная запись зарегистрированной операции в ядре не написана.

## 3. test_duplicate_depth_rejected_before_value_request

Файл: `docs/spec/reference/operation_forms/test_translator_reference.py`, строки 278–282. Это единственное место: в `docs/spec/validation` такого метода нет.

```python
site = OperationUse("f", (1,), self.context, DepthExpression("d", {}))
with self.assertRaisesRegex(FormError, "duplicate argument: depth"):
    invoke_method(site, ("depth",), None, None, None,
                  lambda *args: self.fail("duplicate depth requested"))
```

- Ожидается `FormError` с текстом `duplicate argument: depth`.
- Вторая часть: значение `depth` не запрашивается. Если бы запрос был, `lambda` вызвала бы `self.fail("duplicate depth requested")`.
- Нет ассерта по конкретному номеру строки или значению; проверка — «исключение до запроса значения».

## 4. test_fuse_consumes_the_same_grouped_scalar_expression

Файл: `docs/spec/validation/expression_grouping_reference_test.py`, строки 253–270. Inline-импорт `import array_expression_reference as tensor` стоит в первой строке тела (строка 254).

Что вызывается:
- `self.group(2, "+", 3)` → `ref.LmxLink(...)`;
- `self.prepared(10, "*", link)` → `grouped`;
- `shape(grouped)` сравнивается с `("*", 10, ("+", 2, 3))`;
- `prepared_operation(grouped)` строит операцию модели 6;
- `tensor.evaluate(operation, profile=python_profile())` и `tensor.fuse(operation, profile=...)`.

Что ожидается:
- `shape(grouped) == ("*", 10, ("+", 2, 3))`;
- `tensor.evaluate(...) == 50`;
- `tensor.fuse(...) == 50`.

Вывод: `fuse` даёт тот же скаляр 50, что и `evaluate`, для выражения с группой `(2+3)`.

## Поправка от mac-haiku (проверено Workflow wuf4x5nvk, share fdbde275c)

- Пункт 2: ABSENT-assert на строке 56, right на 57, depth на 58 (исправлено выше). Вопрос автору по 53 снят (решение opus: значение `nil` одно, различается отметка «подано»; 53 и 267 — `form`, операторная запись не написана в ядре).
- Пункт 1: назначение — program (f5_t469a=4, f5_t469b=3, f5_t469c — отказ; решение opus). Прежнее host-only снято.
- Пункт 3: назначение owed, форма «повторный depth до вычисления выражения» (`html/LMX_semantics.en.md:1226`).
- Пункт 4: назначение owed только по `fuse`; значение 50 покрыто `f4_07` на обоих путях, `fuse` на строке 226 не записан.

## Что не проверено

- Не запускал тесты: только чтение кода и текста.
- Для пункта 1 не решал, верно ли `ShapeDiagnostic` соответствует тексту спецификации; здесь только точный assert и ссылка на спецификацию.
