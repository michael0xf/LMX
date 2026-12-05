# Электронные таблицы

Электронные таблицы — библиотеки libxls и XLSX I/O.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\sheet`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| libxls | [Справка](../../docs/core_catalog/bindings/knowledge_extra_libxls.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/knowledge_extra_libxls.lm3) | Чтение книг XLS и интерпретация их форматирования и ячеек. |
| XLSX I/O | [Справка](../../docs/core_catalog/bindings/xlsxio_xlsxio.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/xlsxio_xlsxio.lm3) | Чтение и запись таблиц XLSX по листам, строкам и ячейкам. |

## Содержание

- [Ячейки и строки](#purpose-cells)
- [Листы и книги](#purpose-sheets)
- [Чтение, запись и параметры](#purpose-files)

<a id="purpose-cells"></a>
## Ячейки и строки

Ячейка содержит значение и формат, строка — последовательность ячеек. В XLSX I/O текущие позиции нумеруются от 1; представление цвета и форматирование XLS читаются отдельными функциями.

| Аргументы | Назначение и использование |
| --- | --- |
| `handle`, `sheethandle`, `pWS`, `pWB` | Открытая книга, лист или список листов; имя выбирает лист/файл. Каждый дескриптор используется с операциями своей библиотеки. |
| `value`, `pvalue`, `cellRow`, `cell`, `row`, `col`, `cellCol`, `label` | Координаты ячейки, её значение или метка; pvalue принимает результат чтения. Width/height задают размер столбца/строки в API записи. |

- [`document\sheet\xls_cell`](../../docs/core_catalog/bindings/knowledge_extra_libxls.lm3#L367)
- [`document\sheet\xls_getColor`](../../docs/core_catalog/bindings/knowledge_extra_libxls.lm3#L429)
- [`document\sheet\xls_getfcell`](../../docs/core_catalog/bindings/knowledge_extra_libxls.lm3#L478)
- [`document\sheet\xls_row`](../../docs/core_catalog/bindings/knowledge_extra_libxls.lm3#L558)
- [`document\sheet\xls_showCell`](../../docs/core_catalog/bindings/knowledge_extra_libxls.lm3#L607)
- [`document\sheet\xls_showColinfo`](../../docs/core_catalog/bindings/knowledge_extra_libxls.lm3#L619)
- [`document\sheet\xls_showROW`](../../docs/core_catalog/bindings/knowledge_extra_libxls.lm3#L655)
- [`document\sheet\xlsxioread_sheet_last_column_index`](../../docs/core_catalog/bindings/xlsxio_xlsxio.lm3#L466) — Получить индекс последнего прочитанного столбца текущей строки; 0, если столбцы ещё не читались.
- [`document\sheet\xlsxioread_sheet_last_row_index`](../../docs/core_catalog/bindings/xlsxio_xlsxio.lm3#L478) — Получить индекс последней прочитанной строки листа; 0, если строки ещё не читались.
- [`document\sheet\xlsxioread_sheet_next_cell`](../../docs/core_catalog/bindings/xlsxio_xlsxio.lm3#L490) — Получить следующую ячейку листа.
- [`document\sheet\xlsxioread_sheet_next_cell_datetime`](../../docs/core_catalog/bindings/xlsxio_xlsxio.lm3#L502) — Получить следующую ячейку листа как дату и время.
- [`document\sheet\xlsxioread_sheet_next_cell_float`](../../docs/core_catalog/bindings/xlsxio_xlsxio.lm3#L515) — Получить следующую ячейку листа как число с плавающей точкой.
- [`document\sheet\xlsxioread_sheet_next_cell_int`](../../docs/core_catalog/bindings/xlsxio_xlsxio.lm3#L528) — Получить следующую ячейку листа как целое число.
- [`document\sheet\xlsxioread_sheet_next_cell_string`](../../docs/core_catalog/bindings/xlsxio_xlsxio.lm3#L541) — Получить следующую ячейку листа как строку.
- [`document\sheet\xlsxioread_sheet_next_row`](../../docs/core_catalog/bindings/xlsxio_xlsxio.lm3#L554) — Перейти к следующей строке листа; вызывается перед чтением каждой строки.
- [`document\sheet\xlsxiowrite_add_cell_datetime`](../../docs/core_catalog/bindings/xlsxio_xlsxio.lm3#L616) — Добавить ячейку с датой и временем.
- [`document\sheet\xlsxiowrite_add_cell_float`](../../docs/core_catalog/bindings/xlsxio_xlsxio.lm3#L629) — Добавить ячейку с числом с плавающей точкой.
- [`document\sheet\xlsxiowrite_add_cell_int`](../../docs/core_catalog/bindings/xlsxio_xlsxio.lm3#L642) — Добавить ячейку с целым числом.
- [`document\sheet\xlsxiowrite_add_cell_string`](../../docs/core_catalog/bindings/xlsxio_xlsxio.lm3#L655) — Добавить ячейку со строкой.
- [`document\sheet\xlsxiowrite_add_column`](../../docs/core_catalog/bindings/xlsxio_xlsxio.lm3#L668) — Добавить ячейку столбца.
- [`document\sheet\xlsxiowrite_next_row`](../../docs/core_catalog/bindings/xlsxio_xlsxio.lm3#L719) — Завершить строку; следующая ячейка начнёт новую строку.
- [`document\sheet\xlsxiowrite_set_detection_rows`](../../docs/core_catalog/bindings/xlsxio_xlsxio.lm3#L744) — Задать число начальных строк, сохраняемых в памяти для определения ширины столбцов.
- [`document\sheet\xlsxiowrite_set_row_height`](../../docs/core_catalog/bindings/xlsxio_xlsxio.lm3#L757) — Задать высоту текущей и последующих строк.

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

[Пример на LMX](../../docs/core_catalog/bindings/knowledge_extra_libxls.help.lmx#L48) · [Тест на LMX](../../docs/core_catalog/bindings/knowledge_extra_libxls.help.lmx#L65)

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

[Пример на LMX](../../docs/core_catalog/bindings/xlsxio_xlsxio.help.lmx#L51) · [Тест на LMX](../../docs/core_catalog/bindings/xlsxio_xlsxio.help.lmx#L73)

<a id="purpose-sheets"></a>
## Листы и книги

Книга содержит листы, которые можно перечислить и открыть по имени. Потоковое чтение продвигается по строкам и ячейкам; лист закрывают до освобождения владеющей книги.

| Аргументы | Назначение и использование |
| --- | --- |
| `handle`, `sheethandle`, `sheetlisthandle`, `pWB`, `pWS`, `sheetname` | Открытая книга, лист или список листов; имя выбирает лист/файл. Каждый дескриптор используется с операциями своей библиотеки. |
| `callback`, `callbackdata`, `flags` | Callbacks строк/ячеек с пользовательским состоянием, источник в памяти и его длина/кодировка. OutError принимает ошибку открытия/разбора, freedata выбирает владение буфером. |

- [`document\sheet\xls_getWorkSheet`](../../docs/core_catalog/bindings/knowledge_extra_libxls.lm3#L465)
- [`document\sheet\xls_parseWorkSheet`](../../docs/core_catalog/bindings/knowledge_extra_libxls.lm3#L546)
- [`document\sheet\xlsxioread_list_sheets`](../../docs/core_catalog/bindings/xlsxio_xlsxio.lm3#L373) — Перечислить листы файла .xlsx.
- [`document\sheet\xlsxioread_sheet_close`](../../docs/core_catalog/bindings/xlsxio_xlsxio.lm3#L442)
- [`document\sheet\xlsxioread_sheet_flags`](../../docs/core_catalog/bindings/xlsxio_xlsxio.lm3#L454) — Получить флаги открытия листа.
- [`document\sheet\xlsxioread_sheet_open`](../../docs/core_catalog/bindings/xlsxio_xlsxio.lm3#L566)
- [`document\sheet\xlsxioread_sheetlist_close`](../../docs/core_catalog/bindings/xlsxio_xlsxio.lm3#L580)
- [`document\sheet\xlsxioread_sheetlist_next`](../../docs/core_catalog/bindings/xlsxio_xlsxio.lm3#L592) — Получить имя следующего листа.
- [`document\sheet\xlsxioread_sheetlist_open`](../../docs/core_catalog/bindings/xlsxio_xlsxio.lm3#L604) — Открыть список имён листов.

<a id="purpose-files"></a>
## Чтение, запись и параметры

Открытие книги создаёт контекст чтения или записи. XLS и XLSX используют разные библиотеки; текстовые помощники преобразуют кодировки ячеек и имена в нужное представление.

| Аргументы | Назначение и использование |
| --- | --- |
| `pWB`, `handle`, `sheetname`, `filename`, `pWS`, `filehandle` | Открытая книга, лист или список листов; имя выбирает лист/файл. Каждый дескриптор используется с операциями своей библиотеки. |
| `len`, `data`, `charset`, `outError`, `callbackdata`, `cell_callback`, `row_callback`, `handler` | Callbacks строк/ячеек с пользовательским состоянием, источник в памяти и его длина/кодировка. OutError принимает ошибку открытия/разбора, freedata выбирает владение буфером. |

- [`document\sheet\codepage_decode`](../../docs/core_catalog/bindings/knowledge_extra_libxls.lm3#L299)
- [`document\sheet\get_string`](../../docs/core_catalog/bindings/knowledge_extra_libxls.lm3#L313)
- [`document\sheet\transcode_utf16_to_utf8`](../../docs/core_catalog/bindings/knowledge_extra_libxls.lm3#L328)
- [`document\sheet\unicode_decode`](../../docs/core_catalog/bindings/knowledge_extra_libxls.lm3#L341)
- [`document\sheet\verbose`](../../docs/core_catalog/bindings/knowledge_extra_libxls.lm3#L355)
- [`document\sheet\xls`](../../docs/core_catalog/bindings/knowledge_extra_libxls.lm3#L289)
- [`document\sheet\xls_close_WB`](../../docs/core_catalog/bindings/knowledge_extra_libxls.lm3#L381)
- [`document\sheet\xls_close_WS`](../../docs/core_catalog/bindings/knowledge_extra_libxls.lm3#L393)
- [`document\sheet\xls_close_summaryInfo`](../../docs/core_catalog/bindings/knowledge_extra_libxls.lm3#L405)
- [`document\sheet\xls_getCSS`](../../docs/core_catalog/bindings/knowledge_extra_libxls.lm3#L417)
- [`document\sheet\xls_getError`](../../docs/core_catalog/bindings/knowledge_extra_libxls.lm3#L442)
- [`document\sheet\xls_getVersion`](../../docs/core_catalog/bindings/knowledge_extra_libxls.lm3#L454)
- [`document\sheet\xls_open`](../../docs/core_catalog/bindings/knowledge_extra_libxls.lm3#L492)
- [`document\sheet\xls_open_buffer`](../../docs/core_catalog/bindings/knowledge_extra_libxls.lm3#L505)
- [`document\sheet\xls_open_file`](../../docs/core_catalog/bindings/knowledge_extra_libxls.lm3#L520)
- [`document\sheet\xls_parseWorkBook`](../../docs/core_catalog/bindings/knowledge_extra_libxls.lm3#L534)
- [`document\sheet\xls_set_formula_hander`](../../docs/core_catalog/bindings/knowledge_extra_libxls.lm3#L571)
- [`document\sheet\xls_showBOF`](../../docs/core_catalog/bindings/knowledge_extra_libxls.lm3#L583)
- [`document\sheet\xls_showBookInfo`](../../docs/core_catalog/bindings/knowledge_extra_libxls.lm3#L595)
- [`document\sheet\xls_showFont`](../../docs/core_catalog/bindings/knowledge_extra_libxls.lm3#L631)
- [`document\sheet\xls_showFormat`](../../docs/core_catalog/bindings/knowledge_extra_libxls.lm3#L643)
- [`document\sheet\xls_showXF`](../../docs/core_catalog/bindings/knowledge_extra_libxls.lm3#L667)
- [`document\sheet\xls_summaryInfo`](../../docs/core_catalog/bindings/knowledge_extra_libxls.lm3#L679)
- [`document\sheet\xlsxioread_close`](../../docs/core_catalog/bindings/xlsxio_xlsxio.lm3#L324)
- [`document\sheet\xlsxioread_free`](../../docs/core_catalog/bindings/xlsxio_xlsxio.lm3#L336) — Освободить память, выделенную библиотекой.
- [`document\sheet\xlsxioread_get_version`](../../docs/core_catalog/bindings/xlsxio_xlsxio.lm3#L348)
- [`document\sheet\xlsxioread_get_version_string`](../../docs/core_catalog/bindings/xlsxio_xlsxio.lm3#L362) — Получить строку версии xlsxio_write.
- [`document\sheet\xlsxioread_open`](../../docs/core_catalog/bindings/xlsxio_xlsxio.lm3#L387)
- [`document\sheet\xlsxioread_open_filehandle`](../../docs/core_catalog/bindings/xlsxio_xlsxio.lm3#L399)
- [`document\sheet\xlsxioread_open_memory`](../../docs/core_catalog/bindings/xlsxio_xlsxio.lm3#L411) — Открыть .xlsx из буфера памяти.
- [`document\sheet\xlsxioread_process`](../../docs/core_catalog/bindings/xlsxio_xlsxio.lm3#L425) — Обработать все строки и столбцы листа файла .xlsx.
- [`document\sheet\xlsxiowrite_close`](../../docs/core_catalog/bindings/xlsxio_xlsxio.lm3#L682)
- [`document\sheet\xlsxiowrite_get_version`](../../docs/core_catalog/bindings/xlsxio_xlsxio.lm3#L694)
- [`document\sheet\xlsxiowrite_get_version_string`](../../docs/core_catalog/bindings/xlsxio_xlsxio.lm3#L708) — Получить строку версии xlsxio_write.
- [`document\sheet\xlsxiowrite_open`](../../docs/core_catalog/bindings/xlsxio_xlsxio.lm3#L731) — Создать и открыть файл .xlsx.

[Все группы операторов](../operators.ru.md)
