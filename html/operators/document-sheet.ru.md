# Электронные таблицы

Электронные таблицы — библиотеки libxls и XLSX I/O.

[Все группы операторов](../operators.ru.md)

Группа: `document\sheet`.

| Библиотека | Справка | Адаптеры | Каталог |
| --- | --- | --- | --- |
| libxls | [Справка](../../docs/core_catalog/bindings/knowledge_extra_libxls.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/knowledge_extra_libxls.lm3) | [Каталог](../../docs/core_catalog/catalog/knowledge_extra_libxls.lmx) |
| XLSX I/O | [Справка](../../docs/core_catalog/bindings/xlsxio_xlsxio.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/xlsxio_xlsxio.lm3) | [Каталог](../../docs/core_catalog/catalog/xlsxio_xlsxio.lmx) |

## Содержание

- [Ячейки и строки](#purpose-cells)
- [Листы и книги](#purpose-sheets)
- [Чтение, запись и параметры](#purpose-files)

<a id="purpose-cells"></a>
## Ячейки и строки

- [`document\sheet\xls_cell`](../../docs/core_catalog/catalog/knowledge_extra_libxls.lmx#L49)
- [`document\sheet\xls_getColor`](../../docs/core_catalog/catalog/knowledge_extra_libxls.lmx#L55)
- [`document\sheet\xls_getfcell`](../../docs/core_catalog/catalog/knowledge_extra_libxls.lmx#L59)
- [`document\sheet\xls_row`](../../docs/core_catalog/catalog/knowledge_extra_libxls.lmx#L65)
- [`document\sheet\xls_showCell`](../../docs/core_catalog/catalog/knowledge_extra_libxls.lmx#L69)
- [`document\sheet\xls_showColinfo`](../../docs/core_catalog/catalog/knowledge_extra_libxls.lmx#L70)
- [`document\sheet\xls_showROW`](../../docs/core_catalog/catalog/knowledge_extra_libxls.lmx#L73)
- [`document\sheet\xlsxioread_sheet_last_column_index`](../../docs/core_catalog/catalog/xlsxio_xlsxio.lmx#L61) — Получить индекс последнего прочитанного столбца текущей строки; 0, если столбцы ещё не читались.
- [`document\sheet\xlsxioread_sheet_last_row_index`](../../docs/core_catalog/catalog/xlsxio_xlsxio.lmx#L62) — Получить индекс последней прочитанной строки листа; 0, если строки ещё не читались.
- [`document\sheet\xlsxioread_sheet_next_cell`](../../docs/core_catalog/catalog/xlsxio_xlsxio.lmx#L63) — Получить следующую ячейку листа.
- [`document\sheet\xlsxioread_sheet_next_cell_datetime`](../../docs/core_catalog/catalog/xlsxio_xlsxio.lmx#L64) — Получить следующую ячейку листа как дату и время.
- [`document\sheet\xlsxioread_sheet_next_cell_float`](../../docs/core_catalog/catalog/xlsxio_xlsxio.lmx#L65) — Получить следующую ячейку листа как число с плавающей точкой.
- [`document\sheet\xlsxioread_sheet_next_cell_int`](../../docs/core_catalog/catalog/xlsxio_xlsxio.lmx#L66) — Получить следующую ячейку листа как целое число.
- [`document\sheet\xlsxioread_sheet_next_cell_string`](../../docs/core_catalog/catalog/xlsxio_xlsxio.lmx#L67) — Получить следующую ячейку листа как строку.
- [`document\sheet\xlsxioread_sheet_next_row`](../../docs/core_catalog/catalog/xlsxio_xlsxio.lmx#L68) — Перейти к следующей строке листа; вызывается перед чтением каждой строки.
- [`document\sheet\xlsxiowrite_add_cell_datetime`](../../docs/core_catalog/catalog/xlsxio_xlsxio.lmx#L73) — Добавить ячейку с датой и временем.
- [`document\sheet\xlsxiowrite_add_cell_float`](../../docs/core_catalog/catalog/xlsxio_xlsxio.lmx#L74) — Добавить ячейку с числом с плавающей точкой.
- [`document\sheet\xlsxiowrite_add_cell_int`](../../docs/core_catalog/catalog/xlsxio_xlsxio.lmx#L75) — Добавить ячейку с целым числом.
- [`document\sheet\xlsxiowrite_add_cell_string`](../../docs/core_catalog/catalog/xlsxio_xlsxio.lmx#L76) — Добавить ячейку со строкой.
- [`document\sheet\xlsxiowrite_add_column`](../../docs/core_catalog/catalog/xlsxio_xlsxio.lmx#L77) — Добавить ячейку столбца.
- [`document\sheet\xlsxiowrite_next_row`](../../docs/core_catalog/catalog/xlsxio_xlsxio.lmx#L81) — Завершить строку; следующая ячейка начнёт новую строку.
- [`document\sheet\xlsxiowrite_set_detection_rows`](../../docs/core_catalog/catalog/xlsxio_xlsxio.lmx#L83) — Задать число начальных строк, сохраняемых в памяти для определения ширины столбцов.
- [`document\sheet\xlsxiowrite_set_row_height`](../../docs/core_catalog/catalog/xlsxio_xlsxio.lmx#L84) — Задать высоту текущей и последующих строк.

<a id="example-capi_ae34785fdcd44863"></a>
### Пример: `document\sheet\xls_getColor`

Преобразование индекса палитры 8 в чёрный RGB со значением 0.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_knowledge_extra_libxls\capi_ae34785fdcd44863(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `color` | `8` — Индекс чёрного цвета BIFF в используемой таблице по умолчанию. |
| `def` | `0` — Корректная ячейка резервной таблицы; для этого индекса не используется. |

В проверке примера ожидается: `0`.

[Пример и проверка результата](../../docs/core_catalog/bindings/knowledge_extra_libxls.help.lmx)

<a id="example-capi_85ce5360743d7f46"></a>
### Пример: `document\sheet\xlsxioread_sheet_last_column_index`

Чтение присутствующих ячеек A1 и B1 первой строки небольшой книги и получение текущего столбца 2.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_xlsxio_xlsxio\capi_85ce5360743d7f46(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `arg_sheethandle` | Живой `xlsxioreadersheet`, открытый с `flags = 0` для книги примера, первая строка которой содержит `A1 = 7` и `B1 = LMX`, после успешного перехода к строке и двух успешных чтений ячеек. |

Условия примера:

- Перед этим запросом пример проверяет reader, лист и результаты чтения ячеек. Обе ячейки присутствуют, поэтому дополнение пустыми ячейками и пропуск лишних ячеек не задействованы.
- Используйте закреплённый стек MiniZip/Expat и соответствующий символьный профиль XLSXIO.
- Пример освобождает возвращённые строки ячеек через `xlsxioread_free`, сохраняет лист и reader открытыми до завершения запроса, затем закрывает лист раньше reader.

В проверке примера ожидается: `2`.

[Пример и проверка результата](../../docs/core_catalog/bindings/xlsxio_xlsxio.help.lmx)

<a id="purpose-sheets"></a>
## Листы и книги

- [`document\sheet\xls_getWorkSheet`](../../docs/core_catalog/catalog/knowledge_extra_libxls.lmx#L58)
- [`document\sheet\xls_parseWorkSheet`](../../docs/core_catalog/catalog/knowledge_extra_libxls.lmx#L64)
- [`document\sheet\xlsxioread_list_sheets`](../../docs/core_catalog/catalog/xlsxio_xlsxio.lmx#L51) — Перечислить листы файла .xlsx.
- [`document\sheet\xlsxioread_sheet_close`](../../docs/core_catalog/catalog/xlsxio_xlsxio.lmx#L59)
- [`document\sheet\xlsxioread_sheet_flags`](../../docs/core_catalog/catalog/xlsxio_xlsxio.lmx#L60) — Получить флаги открытия листа.
- [`document\sheet\xlsxioread_sheet_open`](../../docs/core_catalog/catalog/xlsxio_xlsxio.lmx#L69)
- [`document\sheet\xlsxioread_sheetlist_close`](../../docs/core_catalog/catalog/xlsxio_xlsxio.lmx#L70)
- [`document\sheet\xlsxioread_sheetlist_next`](../../docs/core_catalog/catalog/xlsxio_xlsxio.lmx#L71) — Получить имя следующего листа.
- [`document\sheet\xlsxioread_sheetlist_open`](../../docs/core_catalog/catalog/xlsxio_xlsxio.lmx#L72) — Открыть список имён листов.

<a id="purpose-files"></a>
## Чтение, запись и параметры

- [`document\sheet\codepage_decode`](../../docs/core_catalog/catalog/knowledge_extra_libxls.lmx#L42)
- [`document\sheet\get_string`](../../docs/core_catalog/catalog/knowledge_extra_libxls.lmx#L43)
- [`document\sheet\transcode_utf16_to_utf8`](../../docs/core_catalog/catalog/knowledge_extra_libxls.lmx#L44)
- [`document\sheet\unicode_decode`](../../docs/core_catalog/catalog/knowledge_extra_libxls.lmx#L45)
- [`document\sheet\verbose`](../../docs/core_catalog/catalog/knowledge_extra_libxls.lmx#L46)
- [`document\sheet\xls`](../../docs/core_catalog/catalog/knowledge_extra_libxls.lmx#L47)
- [`document\sheet\xls_close_WB`](../../docs/core_catalog/catalog/knowledge_extra_libxls.lmx#L50)
- [`document\sheet\xls_close_WS`](../../docs/core_catalog/catalog/knowledge_extra_libxls.lmx#L51)
- [`document\sheet\xls_close_summaryInfo`](../../docs/core_catalog/catalog/knowledge_extra_libxls.lmx#L52)
- [`document\sheet\xls_getCSS`](../../docs/core_catalog/catalog/knowledge_extra_libxls.lmx#L54)
- [`document\sheet\xls_getError`](../../docs/core_catalog/catalog/knowledge_extra_libxls.lmx#L56)
- [`document\sheet\xls_getVersion`](../../docs/core_catalog/catalog/knowledge_extra_libxls.lmx#L57)
- [`document\sheet\xls_open`](../../docs/core_catalog/catalog/knowledge_extra_libxls.lmx#L60)
- [`document\sheet\xls_open_buffer`](../../docs/core_catalog/catalog/knowledge_extra_libxls.lmx#L61)
- [`document\sheet\xls_open_file`](../../docs/core_catalog/catalog/knowledge_extra_libxls.lmx#L62)
- [`document\sheet\xls_parseWorkBook`](../../docs/core_catalog/catalog/knowledge_extra_libxls.lmx#L63)
- [`document\sheet\xls_set_formula_hander`](../../docs/core_catalog/catalog/knowledge_extra_libxls.lmx#L66)
- [`document\sheet\xls_showBOF`](../../docs/core_catalog/catalog/knowledge_extra_libxls.lmx#L67)
- [`document\sheet\xls_showBookInfo`](../../docs/core_catalog/catalog/knowledge_extra_libxls.lmx#L68)
- [`document\sheet\xls_showFont`](../../docs/core_catalog/catalog/knowledge_extra_libxls.lmx#L71)
- [`document\sheet\xls_showFormat`](../../docs/core_catalog/catalog/knowledge_extra_libxls.lmx#L72)
- [`document\sheet\xls_showXF`](../../docs/core_catalog/catalog/knowledge_extra_libxls.lmx#L74)
- [`document\sheet\xls_summaryInfo`](../../docs/core_catalog/catalog/knowledge_extra_libxls.lmx#L75)
- [`document\sheet\xlsxioread_close`](../../docs/core_catalog/catalog/xlsxio_xlsxio.lmx#L47)
- [`document\sheet\xlsxioread_free`](../../docs/core_catalog/catalog/xlsxio_xlsxio.lmx#L48) — Освободить память, выделенную библиотекой.
- [`document\sheet\xlsxioread_get_version`](../../docs/core_catalog/catalog/xlsxio_xlsxio.lmx#L49)
- [`document\sheet\xlsxioread_get_version_string`](../../docs/core_catalog/catalog/xlsxio_xlsxio.lmx#L50) — Получить строку версии xlsxio_write.
- [`document\sheet\xlsxioread_open`](../../docs/core_catalog/catalog/xlsxio_xlsxio.lmx#L53)
- [`document\sheet\xlsxioread_open_filehandle`](../../docs/core_catalog/catalog/xlsxio_xlsxio.lmx#L54)
- [`document\sheet\xlsxioread_open_memory`](../../docs/core_catalog/catalog/xlsxio_xlsxio.lmx#L55) — Открыть .xlsx из буфера памяти.
- [`document\sheet\xlsxioread_process`](../../docs/core_catalog/catalog/xlsxio_xlsxio.lmx#L56) — Обработать все строки и столбцы листа файла .xlsx.
- [`document\sheet\xlsxiowrite_close`](../../docs/core_catalog/catalog/xlsxio_xlsxio.lmx#L78)
- [`document\sheet\xlsxiowrite_get_version`](../../docs/core_catalog/catalog/xlsxio_xlsxio.lmx#L79)
- [`document\sheet\xlsxiowrite_get_version_string`](../../docs/core_catalog/catalog/xlsxio_xlsxio.lmx#L80) — Получить строку версии xlsxio_write.
- [`document\sheet\xlsxiowrite_open`](../../docs/core_catalog/catalog/xlsxio_xlsxio.lmx#L82) — Создать и открыть файл .xlsx.

[Все группы операторов](../operators.ru.md)
