# Электронные таблицы

Электронные таблицы — библиотеки libxls и XLSX I/O.

[Все группы операторов](../operators.ru.md)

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

- `document\sheet\xls_cell`
- `document\sheet\xls_getColor`
- `document\sheet\xls_getfcell`
- `document\sheet\xls_row`
- `document\sheet\xls_showCell`
- `document\sheet\xls_showColinfo`
- `document\sheet\xls_showROW`
- `document\sheet\xlsxioread_sheet_last_column_index` — Получить индекс последнего прочитанного столбца текущей строки; 0, если столбцы ещё не читались.
- `document\sheet\xlsxioread_sheet_last_row_index` — Получить индекс последней прочитанной строки листа; 0, если строки ещё не читались.
- `document\sheet\xlsxioread_sheet_next_cell` — Получить следующую ячейку листа.
- `document\sheet\xlsxioread_sheet_next_cell_datetime` — Получить следующую ячейку листа как дату и время.
- `document\sheet\xlsxioread_sheet_next_cell_float` — Получить следующую ячейку листа как число с плавающей точкой.
- `document\sheet\xlsxioread_sheet_next_cell_int` — Получить следующую ячейку листа как целое число.
- `document\sheet\xlsxioread_sheet_next_cell_string` — Получить следующую ячейку листа как строку.
- `document\sheet\xlsxioread_sheet_next_row` — Перейти к следующей строке листа; вызывается перед чтением каждой строки.
- `document\sheet\xlsxiowrite_add_cell_datetime` — Добавить ячейку с датой и временем.
- `document\sheet\xlsxiowrite_add_cell_float` — Добавить ячейку с числом с плавающей точкой.
- `document\sheet\xlsxiowrite_add_cell_int` — Добавить ячейку с целым числом.
- `document\sheet\xlsxiowrite_add_cell_string` — Добавить ячейку со строкой.
- `document\sheet\xlsxiowrite_add_column` — Добавить ячейку столбца.
- `document\sheet\xlsxiowrite_next_row` — Завершить строку; следующая ячейка начнёт новую строку.
- `document\sheet\xlsxiowrite_set_detection_rows` — Задать число начальных строк, сохраняемых в памяти для определения ширины столбцов.
- `document\sheet\xlsxiowrite_set_row_height` — Задать высоту текущей и последующих строк.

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

- `document\sheet\xls_getWorkSheet`
- `document\sheet\xls_parseWorkSheet`
- `document\sheet\xlsxioread_list_sheets` — Перечислить листы файла .xlsx.
- `document\sheet\xlsxioread_sheet_close`
- `document\sheet\xlsxioread_sheet_flags` — Получить флаги открытия листа.
- `document\sheet\xlsxioread_sheet_open`
- `document\sheet\xlsxioread_sheetlist_close`
- `document\sheet\xlsxioread_sheetlist_next` — Получить имя следующего листа.
- `document\sheet\xlsxioread_sheetlist_open` — Открыть список имён листов.

<a id="purpose-files"></a>
## Чтение, запись и параметры

Открытие книги создаёт контекст чтения или записи. XLS и XLSX используют разные библиотеки; текстовые помощники преобразуют кодировки ячеек и имена в нужное представление.

- `document\sheet\codepage_decode`
- `document\sheet\get_string`
- `document\sheet\transcode_utf16_to_utf8`
- `document\sheet\unicode_decode`
- `document\sheet\verbose`
- `document\sheet\xls`
- `document\sheet\xls_close_WB`
- `document\sheet\xls_close_WS`
- `document\sheet\xls_close_summaryInfo`
- `document\sheet\xls_getCSS`
- `document\sheet\xls_getError`
- `document\sheet\xls_getVersion`
- `document\sheet\xls_open`
- `document\sheet\xls_open_buffer`
- `document\sheet\xls_open_file`
- `document\sheet\xls_parseWorkBook`
- `document\sheet\xls_set_formula_hander`
- `document\sheet\xls_showBOF`
- `document\sheet\xls_showBookInfo`
- `document\sheet\xls_showFont`
- `document\sheet\xls_showFormat`
- `document\sheet\xls_showXF`
- `document\sheet\xls_summaryInfo`
- `document\sheet\xlsxioread_close`
- `document\sheet\xlsxioread_free` — Освободить память, выделенную библиотекой.
- `document\sheet\xlsxioread_get_version`
- `document\sheet\xlsxioread_get_version_string` — Получить строку версии xlsxio_write.
- `document\sheet\xlsxioread_open`
- `document\sheet\xlsxioread_open_filehandle`
- `document\sheet\xlsxioread_open_memory` — Открыть .xlsx из буфера памяти.
- `document\sheet\xlsxioread_process` — Обработать все строки и столбцы листа файла .xlsx.
- `document\sheet\xlsxiowrite_close`
- `document\sheet\xlsxiowrite_get_version`
- `document\sheet\xlsxiowrite_get_version_string` — Получить строку версии xlsxio_write.
- `document\sheet\xlsxiowrite_open` — Создать и открыть файл .xlsx.

[Все группы операторов](../operators.ru.md)
