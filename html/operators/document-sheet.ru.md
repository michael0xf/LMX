# Электронные таблицы

Электронные таблицы — библиотеки libxls и XLSX I/O.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\sheet`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| libxls | [Справка](../../docs/core_catalog/bindings/knowledge_extra_libxls.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L105313) | Чтение книг XLS и интерпретация их форматирования и ячеек. |
| XLSX I/O | [Справка](../../docs/core_catalog/bindings/xlsxio_xlsxio.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L105910) | Чтение и запись таблиц XLSX по листам, строкам и ячейкам. |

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

- [`document\sheet\xls_cell`](../../docs/core_catalog/bindings/document.lm2#L105403)
- [`document\sheet\xls_getColor`](../../docs/core_catalog/bindings/document.lm2#L105618)
- [`document\sheet\xls_getfcell`](../../docs/core_catalog/bindings/document.lm2#L105561)
- [`document\sheet\xls_row`](../../docs/core_catalog/bindings/document.lm2#L105390)
- [`document\sheet\xls_showCell`](../../docs/core_catalog/bindings/document.lm2#L105456)
- [`document\sheet\xls_showColinfo`](../../docs/core_catalog/bindings/document.lm2#L105466)
- [`document\sheet\xls_showROW`](../../docs/core_catalog/bindings/document.lm2#L105586)
- [`document\sheet\xlsxioread_sheet_last_column_index`](../../docs/core_catalog/bindings/document.lm2#L106141) — Получить индекс последнего прочитанного столбца текущей строки; 0, если столбцы ещё не читались.
- [`document\sheet\xlsxioread_sheet_last_row_index`](../../docs/core_catalog/bindings/document.lm2#L106146) — Получить индекс последней прочитанной строки листа; 0, если строки ещё не читались.
- [`document\sheet\xlsxioread_sheet_next_cell`](../../docs/core_catalog/bindings/document.lm2#L106151) — Получить следующую ячейку листа.
- [`document\sheet\xlsxioread_sheet_next_cell_datetime`](../../docs/core_catalog/bindings/document.lm2#L105964) — Получить следующую ячейку листа как дату и время.
- [`document\sheet\xlsxioread_sheet_next_cell_float`](../../docs/core_catalog/bindings/document.lm2#L105969) — Получить следующую ячейку листа как число с плавающей точкой.
- [`document\sheet\xlsxioread_sheet_next_cell_int`](../../docs/core_catalog/bindings/document.lm2#L105974) — Получить следующую ячейку листа как целое число.
- [`document\sheet\xlsxioread_sheet_next_cell_string`](../../docs/core_catalog/bindings/document.lm2#L105979) — Получить следующую ячейку листа как строку.
- [`document\sheet\xlsxioread_sheet_next_row`](../../docs/core_catalog/bindings/document.lm2#L106156) — Перейти к следующей строке листа; вызывается перед чтением каждой строки.
- [`document\sheet\xlsxiowrite_add_cell_datetime`](../../docs/core_catalog/bindings/document.lm2#L106033) — Добавить ячейку с датой и временем.
- [`document\sheet\xlsxiowrite_add_cell_float`](../../docs/core_catalog/bindings/document.lm2#L105928) — Добавить ячейку с числом с плавающей точкой.
- [`document\sheet\xlsxiowrite_add_cell_int`](../../docs/core_catalog/bindings/document.lm2#L106121) — Добавить ячейку с целым числом.
- [`document\sheet\xlsxiowrite_add_cell_string`](../../docs/core_catalog/bindings/document.lm2#L105953) — Добавить ячейку со строкой.
- [`document\sheet\xlsxiowrite_add_column`](../../docs/core_catalog/bindings/document.lm2#L105992) — Добавить ячейку столбца.
- [`document\sheet\xlsxiowrite_next_row`](../../docs/core_catalog/bindings/document.lm2#L106110) — Завершить строку; следующая ячейка начнёт новую строку.
- [`document\sheet\xlsxiowrite_set_detection_rows`](../../docs/core_catalog/bindings/document.lm2#L106056) — Задать число начальных строк, сохраняемых в памяти для определения ширины столбцов.
- [`document\sheet\xlsxiowrite_set_row_height`](../../docs/core_catalog/bindings/document.lm2#L106045) — Задать высоту текущей и последующих строк.

<a id="example-capi_ae34785fdcd44863"></a>
### Пример: `document\sheet\xls_getColor`

Преобразование индекса палитры 8 в чёрный RGB со значением 0.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: document\sheet\libxls\prepared\xls_getColor(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `color` | `8` — Индекс чёрного цвета BIFF в используемой таблице по умолчанию. |
| `def` | `0` — Корректная ячейка резервной таблицы; для этого индекса не используется. |

В проверке примера ожидается: `0`.

[Пример на LMX](../../docs/core_catalog/bindings/knowledge_extra_libxls.help.lmx#L50) · [Тест на LMX](../../docs/core_catalog/bindings/knowledge_extra_libxls.help.lmx#L66)

<a id="example-capi_85ce5360743d7f46"></a>
### Пример: `document\sheet\xlsxioread_sheet_last_column_index`

Чтение присутствующих ячеек A1 и B1 первой строки небольшой книги и получение текущего столбца 2.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: document\sheet\xlsxio\prepared\xlsxioread_sheet_last_column_index(request := activeRequest)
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

[Пример на LMX](../../docs/core_catalog/bindings/xlsxio_xlsxio.help.lmx#L53) · [Тест на LMX](../../docs/core_catalog/bindings/xlsxio_xlsxio.help.lmx#L74)

<a id="purpose-sheets"></a>
## Листы и книги

Книга содержит листы, которые можно перечислить и открыть по имени. Потоковое чтение продвигается по строкам и ячейкам; лист закрывают до освобождения владеющей книги.

| Аргументы | Назначение и использование |
| --- | --- |
| `handle`, `sheethandle`, `sheetlisthandle`, `pWB`, `pWS`, `sheetname` | Открытая книга, лист или список листов; имя выбирает лист/файл. Каждый дескриптор используется с операциями своей библиотеки. |
| `callback`, `callbackdata`, `flags` | Callbacks строк/ячеек с пользовательским состоянием, источник в памяти и его длина/кодировка. OutError принимает ошибку открытия/разбора, freedata выбирает владение буфером. |

- [`document\sheet\xls_getWorkSheet`](../../docs/core_catalog/bindings/document.lm2#L105320)
- [`document\sheet\xls_parseWorkSheet`](../../docs/core_catalog/bindings/document.lm2#L105576)
- [`document\sheet\xlsxioread_list_sheets`](../../docs/core_catalog/bindings/document.lm2#L105941) — Перечислить листы файла .xlsx.
- [`document\sheet\xlsxioread_sheet_close`](../../docs/core_catalog/bindings/document.lm2#L106131)
- [`document\sheet\xlsxioread_sheet_flags`](../../docs/core_catalog/bindings/document.lm2#L106136) — Получить флаги открытия листа.
- [`document\sheet\xlsxioread_sheet_open`](../../docs/core_catalog/bindings/document.lm2#L106021)
- [`document\sheet\xlsxioread_sheetlist_close`](../../docs/core_catalog/bindings/document.lm2#L106166)
- [`document\sheet\xlsxioread_sheetlist_next`](../../docs/core_catalog/bindings/document.lm2#L106171) — Получить имя следующего листа.
- [`document\sheet\xlsxioread_sheetlist_open`](../../docs/core_catalog/bindings/document.lm2#L106100) — Открыть список имён листов.

<a id="purpose-files"></a>
## Чтение, запись и параметры

Открытие книги создаёт контекст чтения или записи. XLS и XLSX используют разные библиотеки; текстовые помощники преобразуют кодировки ячеек и имена в нужное представление.

| Аргументы | Назначение и использование |
| --- | --- |
| `pWB`, `handle`, `sheetname`, `filename`, `pWS`, `filehandle` | Открытая книга, лист или список листов; имя выбирает лист/файл. Каждый дескриптор используется с операциями своей библиотеки. |
| `len`, `data`, `charset`, `outError`, `callbackdata`, `cell_callback`, `row_callback`, `handler` | Callbacks строк/ячеек с пользовательским состоянием, источник в памяти и его длина/кодировка. OutError принимает ошибку открытия/разбора, freedata выбирает владение буфером. |

- [`document\sheet\codepage_decode`](../../docs/core_catalog/bindings/document.lm2#L105345)
- [`document\sheet\get_string`](../../docs/core_catalog/bindings/document.lm2#L105378)
- [`document\sheet\transcode_utf16_to_utf8`](../../docs/core_catalog/bindings/document.lm2#L105332)
- [`document\sheet\unicode_decode`](../../docs/core_catalog/bindings/document.lm2#L105350)
- [`document\sheet\verbose`](../../docs/core_catalog/bindings/document.lm2#L105596)
- [`document\sheet\xls`](../../docs/core_catalog/bindings/document.lm2#L105628)
- [`document\sheet\xls_close_WB`](../../docs/core_catalog/bindings/document.lm2#L105529)
- [`document\sheet\xls_close_WS`](../../docs/core_catalog/bindings/document.lm2#L105571)
- [`document\sheet\xls_close_summaryInfo`](../../docs/core_catalog/bindings/document.lm2#L105519)
- [`document\sheet\xls_getCSS`](../../docs/core_catalog/bindings/document.lm2#L105534)
- [`document\sheet\xls_getError`](../../docs/core_catalog/bindings/document.lm2#L105435)
- [`document\sheet\xls_getVersion`](../../docs/core_catalog/bindings/document.lm2#L105413)
- [`document\sheet\xls_open`](../../docs/core_catalog/bindings/document.lm2#L105477)
- [`document\sheet\xls_open_buffer`](../../docs/core_catalog/bindings/document.lm2#L105364)
- [`document\sheet\xls_open_file`](../../docs/core_catalog/bindings/document.lm2#L105489)
- [`document\sheet\xls_parseWorkBook`](../../docs/core_catalog/bindings/document.lm2#L105539)
- [`document\sheet\xls_set_formula_hander`](../../docs/core_catalog/bindings/document.lm2#L105424)
- [`document\sheet\xls_showBOF`](../../docs/core_catalog/bindings/document.lm2#L105446)
- [`document\sheet\xls_showBookInfo`](../../docs/core_catalog/bindings/document.lm2#L105544)
- [`document\sheet\xls_showFont`](../../docs/core_catalog/bindings/document.lm2#L105499)
- [`document\sheet\xls_showFormat`](../../docs/core_catalog/bindings/document.lm2#L105509)
- [`document\sheet\xls_showXF`](../../docs/core_catalog/bindings/document.lm2#L105606)
- [`document\sheet\xls_summaryInfo`](../../docs/core_catalog/bindings/document.lm2#L105549)
- [`document\sheet\xlsxioread_close`](../../docs/core_catalog/bindings/document.lm2#L106095)
- [`document\sheet\xlsxioread_free`](../../docs/core_catalog/bindings/document.lm2#L106182) — Освободить память, выделенную библиотекой.
- [`document\sheet\xlsxioread_get_version`](../../docs/core_catalog/bindings/document.lm2#L106215)
- [`document\sheet\xlsxioread_get_version_string`](../../docs/core_catalog/bindings/document.lm2#L106079) — Получить строку версии xlsxio_write.
- [`document\sheet\xlsxioread_open`](../../docs/core_catalog/bindings/document.lm2#L106192)
- [`document\sheet\xlsxioread_open_filehandle`](../../docs/core_catalog/bindings/document.lm2#L105916)
- [`document\sheet\xlsxioread_open_memory`](../../docs/core_catalog/bindings/document.lm2#L106069) — Открыть .xlsx из буфера памяти.
- [`document\sheet\xlsxioread_process`](../../docs/core_catalog/bindings/document.lm2#L106008) — Обработать все строки и столбцы листа файла .xlsx.
- [`document\sheet\xlsxiowrite_close`](../../docs/core_catalog/bindings/document.lm2#L106105)
- [`document\sheet\xlsxiowrite_get_version`](../../docs/core_catalog/bindings/document.lm2#L106220)
- [`document\sheet\xlsxiowrite_get_version_string`](../../docs/core_catalog/bindings/document.lm2#L106084) — Получить строку версии xlsxio_write.
- [`document\sheet\xlsxiowrite_open`](../../docs/core_catalog/bindings/document.lm2#L106203) — Создать и открыть файл .xlsx.

[Все группы операторов](../operators.ru.md)
