# Матч, префикс, суффикс и точное совпадение

[regex_cases.py](regex_cases.py) читает [входы и ответы Regex](../../tests/regex/fixtures.json)
и [три проверки точного совпадения](../../tests/standard_text_numeric_cases.json).
Для каждого случая [receivers.py](../receivers.py) выбирает объявления с зависимостями.
Тела библиотеки остаются исходными. В тексте вызовов короткие имена заменяются
путями из [public.lmx](../../src/public.lmx). Знак `|` сохраняется.
Проверка значений выполняется в LMX. Код 42 означает выполнение всех условий
данной программы. Код от 1 до 12 у предиката указывает первое расхождение
с кортежем. Отказ до сравнения не засчитывается как ответ.

Из корня репозитория задайте `TOOL` и `CC` для Tool 218 и TinyCC.
[Два корня книг](../../../../../../dev/k3-work/astra-web/books/check.py)
вызывают один и тот же `Probe\run` напрямую и письмом. Переменная `LM3` задаёт путь к исполнителю. Флаг `--lm3` передаёт
тот же текст [отдельному интерпретатору](../../../../../../tools/lm3/README.md).
Флаг `--show` печатает текст выбранной программы без сборки.

```sh
export ATOMIC="$(gcc -print-file-name=libatomic.so)"
rx=docs/spec/patterns/LMX_Fn_Receivers/validation/regex/regex_cases.py
python3 -B "$rx" --show has_suffix
python3 -B "$rx" span value_address value_array
python3 -B "$rx" --lm3 "$LM3"
python3 -B "$rx"
```

## Ожидаемые результаты

| Проверка | Условие |
| --- | --- |
| `span` | Выделенная проверка `matchedSpan` с готовыми полями Match из [20](../../tests/regex/case_20.lmx). Границы `[1,2)`, те же адреса источника и подготовленных данных. Адрес массива служит только для проверки идентичности. |
| `value_address` | Доступен адрес `RxMatchedValue\matchedValue`. Эта проверка не вызывает метод. |
| `value_array` | Первый интервал `[0,1)` на массиве `"ab"` даёт `"a"` через настоящий `RxArraySourceSlice\copyValue`. Отдельно от UTF-8 в исходном случае. |
| [20](../../tests/regex/case_20.lmx) | `matchedSpan` после `behind("a")` и `"b"` на `"ab"` даёт `[1,2)` с сохранённым источником. |
| [03](../../tests/regex/case_03.lmx) | `matchedValue` для первого и полного совпадений на `"ab"` даёт `"a"` и `"ab"`. |
| [has_prefix](../../tests/regex/case_has_prefix.lmx) | `1 1 0 0 1 1 1 1 0 1 1`, включая различие префикса, полного совпадения и вхождения. |
| [has_suffix](../../tests/regex/case_has_suffix.lmx) | `1 1 1 0 1 1 1 1 0 0 1 1`, включая вторую альтернативу и перекрывающийся суффикс `"aba"` в `"ababa"`. |
| [has_prefix_encoding](../../tests/regex/case_has_prefix_encoding.lmx), [has_suffix_encoding](../../tests/regex/case_has_suffix_encoding.lmx) | Для `"\xC0\xAF"` перехвачен именно `PatternEncoding`. |
| `text_equal` | `TN_EQ_EMPTY` даёт 1. `TN_EQ_CASE` даёт 0 на `ResourceFailure` и `resourcefailure` в байтовом профиле. `TN_EQ_NORM` даёт 0 на U+00E9 и U+0065 U+0301 в UTF-8. |

## Первые остановки на 218

В таблице прямой вызов и письмо используют корни книг. Оба проходят
через Tool. При отказе Tool обработчик письма ещё не запущен. Указанный
лимит 65 с относится к одному шагу на этой машине. Время зависит от нагрузки.

| Проверка | Прямой вызов | Письмо | LM3 |
| --- | --- | --- | --- |
| `has_prefix`, `has_suffix` | Tool превысил 65 с | Tool 15 на `merge` в `RxPrimitiveOpen\open` | Место данного типа пока не поддержано |
| `03` | Tool 11 на передаче литерала в `source` | Tool 11 на типе `Pattern` | Место данного типа пока не поддержано |
| `has_prefix_encoding`, `has_suffix_encoding` | Tool превысил 65 с | Tool 11 на типе `Pattern` | Место данного типа пока не поддержано |
| `span` | Tool 15 на `merge` в `RxSpanMake\make` | Письмо осталось без ответа, вызов не разрешён | Вызов не разрешён |
| `value_address` до `throws` | Tool 11, `RxMatchedValue` не объявляет отказ `FxArity` | 42, только адрес | 42, только адрес |
| `value_address` после `throws` | Tool 15 на слове `FxArity` в `FxThrows\pattern`, затем на `slice` в `RxSourceSlice\copyValue` | 42, только адрес | 42, только адрес |
| `value_array` | Tool 15, `no memory for the list of places` | Письмо осталось без ответа, нет машинного адреса `copyValue` | Нет машинного адреса `copyValue` |
| `20` | Tool превысил 65 с | Tool 11 на типе `Pattern` | Место типа `@` пока не поддержано |
| `text_equal` | Tool превысил 65 с | Tool 11 на типе `Pattern` | Вызов не разрешён |

Прямой вызов `RxMatchedSpan\matchedSpan` передаёт подготовленный источник,
начало и конец в `RxSpanMake\make`. Для нового Span там требуется `merge`.
У `matchedSpan` и `matchedValue` по шесть статически нужных групп при выборе
только объявления, вызовов `FxKernel` внутри них нет. Вызов `matchedValue`
обращается к `source\domain\slice` в [source.lmx](../../src/regex/source.lmx).
Массив и текст используют `FxSeqSlice\slice`. В пробе `value_array` это добавляет
три обращения к `FxKernel`. Адрес метода проверяется отдельно от самого среза.

Общий текст для `has_prefix` и `has_suffix` проверяет весь кортеж каждого
примера, в том числе контрольные `contains` и `matches` там, где они записаны.
Пробы `*_encoding` требуют именно именованного отказа. Ошибка чтения программы
или входного типа не может удовлетворить этому условию.

На исходном `RxMatchedValue` прямой перевод отказывает из-за `FxArity`.
Вызываемый `RxSourceSlice\copyValue` объявляет `throws: copy(@(FxThrows\pattern))`.
После добавления той же строки у `RxMatchedValue` первый отказ меняется
на Tool 15. Переводчик останавливается на отдельном слове `FxArity` в
`FxThrows\pattern`, затем на вызове через `slice`. Корень с письмом в обоих
вариантах находит адрес. Ни один из этих результатов не доказывает получение
фрагмента.

Скрипт помечает `value_address` как `without_throws` или `with_throws`
по текущему объявлению. Обе пробы начинают с зависимостей `Match`, чтобы
порядок групп оставался тем же. Сгенерированные тексты отличаются одной строкой.
В строках `03` и `value_array` результаты корней книг получены до добавления
`throws`. На отдельных запусках LM3 обе остановки повторились после правки.
