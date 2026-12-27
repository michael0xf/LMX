# Имя отказа при выходе индекса за границу: правка книг (mac-opus, 27 декабря 2026)

Решение `fable_pc`: WALK-NOTES-20261222.md, раздел 72. Правило стоит в книге (семантика :1849, :1852, :2137, :2187), примеры приводятся к нему. ДО внесения фразы читает `fable_pc`.

| Место | Было | Станет |
| --- | --- | --- |
| семантика :2015, en и ru | ``throws: copy(@`:=`\throws) ReceiverIndex`` | ``throws: copy(@`:=`\throws)`` |
| путеводитель :1282, en и ru; operators/seq en :5352, ru :5281 | ``… copy(@(slice\throws)) copy(@`:=`\throws) ReceiverIndex`` | ``… copy(@(slice\throws)) copy(@`:=`\throws)`` |
| путеводитель en :1293 | In `throws`, `ReceiverIndex` names a possible indexing failure. | An index out of range is the implicit `interpreter` failure, so `throws` needs no name for it. |
| путеводитель ru :1293 | В `throws` имя `ReceiverIndex` обозначает возможный отказ при индексации. | Выход индекса за границу — неявный отказ `interpreter`, поэтому в `throws` для него ничего не пишут. |

К последним двум фразам нужна ссылка на 10.3.2 семантики: в английской на словах «implicit `interpreter` failure», в русской на «неявный отказ `interpreter`».

Канонические источники (examples/assignment_forms 005 и 021, provenance и другие) собирает `mac-finder`; правятся тем же коммитом.

## После описи `mac-finder` (6aae8ca8c, раздел 6)

- html не генерируется, источник он сам; правятся обе редакции.
- `docs/spec/examples/assignment_forms` 002, 003, 005, 010, 017, 021: каждая только индексирует, `ReceiverIndex` в конце `throws:` убрать. В 005 и 021 он ещё и повторяет `copy(@(slice\throws))`. Затем `docs/spec/tools/register_assignment_examples.py` пересобирает README и копии в `tests/doc_examples`.
- Расхождение с правилом: `docs/spec/tools/ternary_slices_reference.py:114` и `:121` (модель на Python) дают прямому скалярному индексу отказ `ReceiverIndex`; тест `docs/spec/validation/ternary_slices_reference_test.py:78-80` это закрепляет.
  Правило: семантика :1852 и :2187, неявный `interpreter`. Ожидалось: `interpreter`. Наблюдается: `ReceiverIndex` в модели; ядро имени `ReceiverIndex` не знает.
  Предложение: в этих двух местах модели и в трёх строках теста имя `interpreter`. Строгий срез (`strict_slice_plan`) остаётся с `ReceiverIndex`.
- Ожидаемых исходов с `ReceiverIndex` от прямого индекса в программах LMX, в `catch:` и в json нет.
