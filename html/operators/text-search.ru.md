# Поиск в тексте

Поиск в тексте — библиотеки Apache APR-util и libdivsufsort.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `text\search`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3) | Дополнительные службы APR: кодирование, контейнеры, XML и доступ к данным. |
| libdivsufsort | [Справка](../../docs/core_catalog/bindings/text_hash_extra_libdivsufsort.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/text_hash_extra_libdivsufsort.lm3) | Построение суффиксных массивов и поиск по точным массивам индексов для строк байтов. |

## Содержание

- [Подготовка поискового шаблона](#purpose-patterns)
- [Поиск совпадений](#purpose-search)
- [Результаты и ресурсы](#purpose-resources)

<a id="purpose-patterns"></a>
## Подготовка поискового шаблона

Повторный поиск можно ускорить предварительной подготовкой шаблона. APR сохраняет подготовленное представление в переданном пуле и затем применяет его к разным входным диапазонам.

| Аргументы | Назначение и использование |
| --- | --- |
| `p`, `s`, `case_sensitive` | Пул памяти APR, искомый строковый шаблон и признак сравнения с учётом регистра. Подготовленный шаблон живёт в переданном пуле. |

- [`text\search\apr_strmatch_precompile`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L6532) — Подготовить шаблон для поиска алгоритмом Boyer–Moore–Horspool.

<a id="purpose-search"></a>
## Поиск совпадений

Поиск по суффиксному массиву использует заранее построенный индекс исходной строки. Результат сообщает диапазон совпадений в этом индексе; простое сопоставление APR работает непосредственно с диапазоном текста.

| Аргументы | Назначение и использование |
| --- | --- |
| `T`, `Tsize`, `SA`, `SAsize`, `left`, `P`, `Psize`, `c` | Исходный текст и suffix array с их размерами, шаблон P с длиной или один символ c. Left получает начало диапазона совпадений в индексе. |

- [`text\search\apr_strmatch`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L6518) — Найти в строке заранее подготовленный шаблон.
- [`text\search\sa_search`](../../docs/core_catalog/bindings/text_hash_extra_libdivsufsort.lm3#L297) — Найти шаблон `P` в строке `T`.
- [`text\search\sa_search64`](../../docs/core_catalog/bindings/text_hash_extra_libdivsufsort.lm3#L315) — Найти шаблон `P` в строке `T`.
- [`text\search\sa_simplesearch`](../../docs/core_catalog/bindings/text_hash_extra_libdivsufsort.lm3#L333) — Найти символ `c` в строке `T`.
- [`text\search\sa_simplesearch64`](../../docs/core_catalog/bindings/text_hash_extra_libdivsufsort.lm3#L350) — Найти символ `c` в строке `T`.

<a id="example-capi_c8c7c525f1a33517"></a>
### Пример: `text\search\sa_search`

Поиск ana в banana через суффиксный массив: два вхождения.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_text_hash_extra_libdivsufsort\capi_c8c7c525f1a33517(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `arg_T` | Доступный для чтения шестибайтовый текстовый буфер `banana`. |
| `arg_Tsize` | `6` — Число байтов текста. |
| `arg_P` | Доступный для чтения трёхбайтовый шаблон `ana`. |
| `arg_Psize` | `3` — Число байтов шаблона. |
| `arg_SA` | Доступный для чтения нативный массив `saidx_t` `[5,3,1,0,4,2]` — суффиксный массив `banana`. |
| `arg_SAsize` | `6` — Число элементов суффиксного массива. |
| `arg_left` | Доступная для записи выходная ячейка нативного `saidx_t` для левой границы поиска. |

Условия примера:

- Используйте 32-битный API индексов и тот же порядок байтов, что при построении этого суффиксного массива. Длины не включают завершающие символы.
- Текст, шаблон и суффиксный массив заимствуются; выход левой границы остаётся во владении вызывающего.

В проверке примера ожидается: `2`.

[Пример на LMX](../../docs/core_catalog/bindings/text_hash_extra_libdivsufsort.help.lmx#L71) · [Тест на LMX](../../docs/core_catalog/bindings/text_hash_extra_libdivsufsort.help.lmx#L93)

<a id="purpose-resources"></a>
## Результаты и ресурсы

Суффиксный массив упорядочивает начала суффиксов. Преобразование Барроуза — Уилера и обратное преобразование используют связанные индексы; варианты 64 рассчитаны на 64-битные позиции.

| Аргументы | Назначение и использование |
| --- | --- |
| `T`, `n`, `U`, `SA`, `A`, `idx`, `verbose` | Исходная строка T, результат U и рабочий индекс SA/A. N задаёт длину; idx хранит первичную позицию BWT, нужную для обратного преобразования. |

- [`text\search\bw_transform`](../../docs/core_catalog/bindings/text_hash_extra_libdivsufsort.lm3#L153) — Построить преобразование Барроуза–Уилера для строки и её суффиксного массива.
- [`text\search\bw_transform64`](../../docs/core_catalog/bindings/text_hash_extra_libdivsufsort.lm3#L169) — Построить преобразование Барроуза–Уилера для строки и её суффиксного массива.
- [`text\search\divbwt`](../../docs/core_catalog/bindings/text_hash_extra_libdivsufsort.lm3#L185) — Построить преобразование Барроуза–Уилера для строки.
- [`text\search\divbwt64`](../../docs/core_catalog/bindings/text_hash_extra_libdivsufsort.lm3#L200) — Построить преобразование Барроуза–Уилера для строки.
- [`text\search\divsufsort`](../../docs/core_catalog/bindings/text_hash_extra_libdivsufsort.lm3#L215) — Построить суффиксный массив строки.
- [`text\search\divsufsort64`](../../docs/core_catalog/bindings/text_hash_extra_libdivsufsort.lm3#L229) — Построить суффиксный массив строки.
- [`text\search\divsufsort64_version`](../../docs/core_catalog/bindings/text_hash_extra_libdivsufsort.lm3#L243)
- [`text\search\divsufsort_version`](../../docs/core_catalog/bindings/text_hash_extra_libdivsufsort.lm3#L254)
- [`text\search\inverse_bw_transform`](../../docs/core_catalog/bindings/text_hash_extra_libdivsufsort.lm3#L265) — Выполнить обратное преобразование Burrows–Wheeler над строкой.
- [`text\search\inverse_bw_transform64`](../../docs/core_catalog/bindings/text_hash_extra_libdivsufsort.lm3#L281) — Выполнить обратное преобразование Burrows–Wheeler над строкой.
- [`text\search\sufcheck`](../../docs/core_catalog/bindings/text_hash_extra_libdivsufsort.lm3#L367) — Проверить корректность указанного суффиксного массива.
- [`text\search\sufcheck64`](../../docs/core_catalog/bindings/text_hash_extra_libdivsufsort.lm3#L382) — Проверить корректность указанного суффиксного массива.

[Все группы операторов](../operators.ru.md)
