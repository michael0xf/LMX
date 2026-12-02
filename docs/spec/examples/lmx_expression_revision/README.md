# lmx и три шаблона оператора — редакция 1 декабря 2026

Это нормативные исходники с ожидаемыми результатами. Production parser, translator и LMX runtime: **NOT_RUN**. Python host-проверки графового механизма находятся в [expression_grouping_reference_test.py](../../validation/expression_grouping_reference_test.py).

| Источник | Проверяемый договор | Ожидаемый результат Example\run |
| --- | --- | ---: |
| [001_static_expansion.lm3](001_static_expansion.lm3) | Values раскрывается в середине actual; @Values передаёт целую структуру | 102 |
| [002_computed_expansion.lm3](002_computed_expansion.lm3) | Вычисленный lmx раскрывается после получения; Producer\make вызывается один раз | 101 |
| [003_operator_sides.lm3](003_operator_sides.lm3) | Infix left/depth/right, prefix depth/right, suffix left/depth; right всегда один | 8 |

В первых двух примерах SumFour имеет заранее определённые четыре DATA-места. Массив actual после раскрытия — 1, 2, 3, 4. В первом примере отдельный вызов с @Values получает один целый структурный указатель и возвращает длину 2. Во втором сумма 10 и счётчик 1 кодируются как 101; это ожидаемое наблюдение, не сохранённый runtime-вывод.

Шаблоны не содержат PASS_ARGS_AS_IS. Depth объявлен, но без модификатора actual остаётся отсутствующим. Ни одна безымянная группа не объявляется lmx по своему представлению.
