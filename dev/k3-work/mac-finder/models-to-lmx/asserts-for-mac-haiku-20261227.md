# Точные assert для четырёх методов (ответ mac-haiku, 27 декабря 2026)

Только чтение: ничего в docs/spec не менялось. Строки — по `main` на момент проверки.

## 1. test_explicit_groups_cannot_exceed_multidimensional_rank

Файл: `docs/spec/validation/array_storage_reference_test.py`, строки 469–472.

```python
nested = G((G((G((1, 2)),)), G((G((3, 4)),))))
with self.assertRaises(ShapeDiagnostic):
    ints(nested, axes=(None, 2))
```

- Вход: три уровня групп (`G` внутри `G` внутри `G`), листья 1, 2, 3, 4.
- `ints(region, rank=2, axes=(None, 2))` идёт в `typed_initializer(..., rank=2, axes=(None, 2))` (`docs/spec/tools/array_storage_reference.py:248`).
- Ожидается `ShapeDiagnostic`, а не `RankDiagnostic`.
- Текст спецификации: `docs/spec/ARRAY_STORAGE.en.md:679–683`. Пункт 2 начинается строкой 679: на ранге один открываются анонимные структуры в один поток; на большем ранге список дочерних структур даёт одну ось; остаток проверяется по произведению известных размеров.
- Тест не говорит, какой из этих шагов даёт отказ. Видно только, что исключение `ShapeDiagnostic`.

## 2. test_left_absence_and_right_identity_are_preserved

Файл: `docs/spec/validation/operand_depth_reference_test.py`, строки 53–59.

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
- Номер строки проверки: 53 — определение метода, 55 — assert на `ABSENT`, 56 — на `right`, 57 — на глубину.
- Расхождение с текстом: `docs/spec/OPERATION_FORMS.md:253` говорит «объявленная, но пропущенная сторона получает `nil`». Тест проверяет `ABSENT`. Это уже отмечено в `files-1-2.tsv`.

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

## Что не проверено

- Не запускал тесты: только чтение кода и текста.
- Для пункта 1 не решал, верно ли `ShapeDiagnostic` соответствует тексту спецификации; здесь только точный assert и ссылка на спецификацию.
