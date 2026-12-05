# Поиск в тексте

Поиск в тексте — библиотеки Apache APR-util и libdivsufsort.

[Все группы операторов](../operators.ru.md)

Группа: `text\search`.

| Библиотека | Справка | Адаптеры | Каталог |
| --- | --- | --- | --- |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3) | [Каталог](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx) |
| libdivsufsort | [Справка](../../docs/core_catalog/bindings/text_hash_extra_libdivsufsort.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/text_hash_extra_libdivsufsort.lm3) | [Каталог](../../docs/core_catalog/catalog/text_hash_extra_libdivsufsort.lmx) |

## Содержание

- [Подготовка поискового шаблона](#purpose-patterns)
- [Поиск совпадений](#purpose-search)
- [Результаты и ресурсы](#purpose-resources)

<a id="purpose-patterns"></a>
## Подготовка поискового шаблона

- [`text\search\apr_strmatch_precompile`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L424) — Подготовить шаблон для поиска алгоритмом Boyer–Moore–Horspool.

<a id="purpose-search"></a>
## Поиск совпадений

- [`text\search\apr_strmatch`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L422) — Найти в строке заранее подготовленный шаблон.
- [`text\search\sa_search`](../../docs/core_catalog/catalog/text_hash_extra_libdivsufsort.lmx#L51) — Найти шаблон `P` в строке `T`.
- [`text\search\sa_search64`](../../docs/core_catalog/catalog/text_hash_extra_libdivsufsort.lmx#L52) — Найти шаблон `P` в строке `T`.
- [`text\search\sa_simplesearch`](../../docs/core_catalog/catalog/text_hash_extra_libdivsufsort.lmx#L53) — Найти символ `c` в строке `T`.
- [`text\search\sa_simplesearch64`](../../docs/core_catalog/catalog/text_hash_extra_libdivsufsort.lmx#L54) — Найти символ `c` в строке `T`.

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

[Пример и проверка результата](../../docs/core_catalog/bindings/text_hash_extra_libdivsufsort.help.lmx)

<a id="purpose-resources"></a>
## Результаты и ресурсы

- [`text\search\bw_transform`](../../docs/core_catalog/catalog/text_hash_extra_libdivsufsort.lmx#L41) — Построить преобразование Барроуза–Уилера для строки и её суффиксного массива.
- [`text\search\bw_transform64`](../../docs/core_catalog/catalog/text_hash_extra_libdivsufsort.lmx#L42) — Построить преобразование Барроуза–Уилера для строки и её суффиксного массива.
- [`text\search\divbwt`](../../docs/core_catalog/catalog/text_hash_extra_libdivsufsort.lmx#L43) — Построить преобразование Барроуза–Уилера для строки.
- [`text\search\divbwt64`](../../docs/core_catalog/catalog/text_hash_extra_libdivsufsort.lmx#L44) — Построить преобразование Барроуза–Уилера для строки.
- [`text\search\divsufsort`](../../docs/core_catalog/catalog/text_hash_extra_libdivsufsort.lmx#L45) — Построить суффиксный массив строки.
- [`text\search\divsufsort64`](../../docs/core_catalog/catalog/text_hash_extra_libdivsufsort.lmx#L46) — Построить суффиксный массив строки.
- [`text\search\divsufsort64_version`](../../docs/core_catalog/catalog/text_hash_extra_libdivsufsort.lmx#L47)
- [`text\search\divsufsort_version`](../../docs/core_catalog/catalog/text_hash_extra_libdivsufsort.lmx#L48)
- [`text\search\inverse_bw_transform`](../../docs/core_catalog/catalog/text_hash_extra_libdivsufsort.lmx#L49) — Выполнить обратное преобразование Burrows–Wheeler над строкой.
- [`text\search\inverse_bw_transform64`](../../docs/core_catalog/catalog/text_hash_extra_libdivsufsort.lmx#L50) — Выполнить обратное преобразование Burrows–Wheeler над строкой.
- [`text\search\sufcheck`](../../docs/core_catalog/catalog/text_hash_extra_libdivsufsort.lmx#L55) — Проверить корректность указанного суффиксного массива.
- [`text\search\sufcheck64`](../../docs/core_catalog/catalog/text_hash_extra_libdivsufsort.lmx#L56) — Проверить корректность указанного суффиксного массива.

[Все группы операторов](../operators.ru.md)
