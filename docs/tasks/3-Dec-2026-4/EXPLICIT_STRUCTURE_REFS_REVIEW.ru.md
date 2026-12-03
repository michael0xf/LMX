# Явная передача структуры в аргументе

[Патч](LMX-html-explicit-structure-refs-2026-12-03.patch) исправляет примеры в книгах HTML. Haiku проиндексировал вызовы и правые части `::` в документации, дизайнах и тестовых источниках. При сверке примеров учитывались объявление имени и роль аргумента.

| Форма | Что обозначает вхождение | Где проверять |
| --- | --- | --- |
| `f(@S)`, `sys\\compile(@S)` | Адрес именованной структуры. P0 и Expression обрабатывают аргумент одинаково при обеих головах. | [Грамматика](../../spec/LMX_grammar.ru.md#frames) |
| `sys\\compile(p)`, `sys\\descriptor(obj)` | `p` уже содержит указатель. В примере рефлексии `obj` объявлен как `[]int`, и запрос принимает значение массива. | [Грамматика](../../spec/LMX_grammar.ru.md#frames) и [описатели](../../spec/LMX_semantics.ru.md#get-descriptor) |
| `T: S`, `10 * S` при `S: 2 + 3` | Ссылка-атом в объявлении представляет группу. В выражении та же группа даёт 5, операция умножения — 50. | [Границы Expression](../../spec/EXPRESSION_ALGORITHM.md#expression-data-group) |
| `SumSignature :: @SumData`, `f :: int -> (int int)` | Первый пример передаёт адрес готового DATA-шаблона. Во втором `int` обозначает примитивный тип, `->` служит оператором. | [Сигнатуры](../../spec/LMX_semantics.ru.md#fn-signature) |
| `copy(@IndexDefaults)`, `merge(@RecordModel; @RecordPatch)` | Вызовы получают явно выбранные именованные источники. | [Профили тензорных операций](../../spec/TENSOR_EXPRESSIONS.md) и [пример композиции](../../spec/patterns/examples/library_comparisons/r01_derive_comparision.md) |

Критерий проверки компилятора с пользовательской и системной головой записан в [плане Expression](../../../next_core_tasks_v3.md#expression-composition-20261203).
