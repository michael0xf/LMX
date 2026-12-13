# Электронные таблицы

Электронные таблицы — библиотеки libxls и XLSX I/O.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\sheet`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| libxls | [Справка](../../docs/core_catalog/bindings/knowledge_extra_libxls.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L105034) | Чтение книг XLS и интерпретация их форматирования и ячеек. |
| XLSX I/O | [Справка](../../docs/core_catalog/bindings/xlsxio_xlsxio.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L105653) | Чтение и запись таблиц XLSX по листам, строкам и ячейкам. |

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

- [`document\sheet\xls_cell`](../../docs/core_catalog/bindings/document.lm2#L105267)

  **Форма вызова [`xls_cell`](../../docs/core_catalog/bindings/document.lm2#L105267):**

  ```lm2
  document\sheet\libxls\xls_cell(input_pWS input_cellRow input_cellCol)
  ```

  **Реализация C:** [xls.c:1616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxls.c&lang=ru#line-1616)

  Источник: [xls.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Fxls.h&lang=ru#line-94) · [Адаптер LMX: document.lm2:105259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105259)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.ru.md#method-capi_1f58092a9bb2c740).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Microsoft Excel](https://ru.wikipedia.org/wiki/Microsoft_Excel) · [Репозиторий: libxls](https://github.com/libxls/libxls)

- [`document\sheet\xls_getColor`](../../docs/core_catalog/bindings/document.lm2#L105126)

  **Форма вызова [`xls_getColor`](../../docs/core_catalog/bindings/document.lm2#L105126):**

  ```lm2
  document\sheet\libxls\xls_getColor(input_color input_def)
  ```

  **Реализация C:** [xlstool.c:465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=ru#line-465)

  Источник: [xlstool.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Flibxls%2Fxlstool.h&lang=ru#line-46) · [Адаптер LMX: document.lm2:105119](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105119)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.ru.md#method-capi_ae34785fdcd44863).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Microsoft Excel](https://ru.wikipedia.org/wiki/Microsoft_Excel) · [Репозиторий: libxls](https://github.com/libxls/libxls)

- [`document\sheet\xls_getfcell`](../../docs/core_catalog/bindings/document.lm2#L105241)

  **Форма вызова [`xls_getfcell`](../../docs/core_catalog/bindings/document.lm2#L105241):**

  ```lm2
  document\sheet\libxls\xls_getfcell(input_pWB input_cell input_label)
  ```

  **Реализация C:** [xlstool.c:650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=ru#line-650)

  Источник: [xlstool.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Flibxls%2Fxlstool.h&lang=ru#line-55) · [Адаптер LMX: document.lm2:105231](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105231)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.ru.md#method-capi_6cfd47a35de98340).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Microsoft Excel](https://ru.wikipedia.org/wiki/Microsoft_Excel) · [Репозиторий: libxls](https://github.com/libxls/libxls)

- [`document\sheet\xls_row`](../../docs/core_catalog/bindings/document.lm2#L105254)

  function полезности

  **Форма вызова [`xls_row`](../../docs/core_catalog/bindings/document.lm2#L105254):**

  ```lm2
  document\sheet\libxls\xls_row(input_pWS input_cellRow)
  ```

  **Реализация C:** [xls.c:1605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxls.c&lang=ru#line-1605)

  Источник: [xls.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Fxls.h&lang=ru#line-92) · [Адаптер LMX: document.lm2:105246](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105246) · [xls.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Fxls.h&lang=ru#line-93) · [Адаптер LMX: document.lm2:105246](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105246)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.ru.md#method-capi_57b635c37b2d674b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Microsoft Excel](https://ru.wikipedia.org/wiki/Microsoft_Excel) · [Репозиторий: libxls](https://github.com/libxls/libxls)

- [`document\sheet\xls_showCell`](../../docs/core_catalog/bindings/document.lm2#L105313)

  **Форма вызова [`xls_showCell`](../../docs/core_catalog/bindings/document.lm2#L105313):**

  ```lm2
  document\sheet\libxls\xls_showCell(input_cell)
  ```

  **Реализация C:** [xlstool.c:581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=ru#line-581)

  Источник: [xlstool.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Flibxls%2Fxlstool.h&lang=ru#line-51) · [Адаптер LMX: document.lm2:105309](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105309)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.ru.md#method-capi_c7c4829f272a522e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Microsoft Excel](https://ru.wikipedia.org/wiki/Microsoft_Excel) · [Репозиторий: libxls](https://github.com/libxls/libxls)

- [`document\sheet\xls_showColinfo`](../../docs/core_catalog/bindings/document.lm2#L105322)

  **Форма вызова [`xls_showColinfo`](../../docs/core_catalog/bindings/document.lm2#L105322):**

  ```lm2
  document\sheet\libxls\xls_showColinfo(input_col)
  ```

  **Реализация C:** [xlstool.c:563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=ru#line-563)

  Источник: [xlstool.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Flibxls%2Fxlstool.h&lang=ru#line-50) · [Адаптер LMX: document.lm2:105318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105318)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.ru.md#method-capi_51680f100faddefa).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Microsoft Excel](https://ru.wikipedia.org/wiki/Microsoft_Excel) · [Репозиторий: libxls](https://github.com/libxls/libxls)

- [`document\sheet\xls_showROW`](../../docs/core_catalog/bindings/document.lm2#L105349)

  **Форма вызова [`xls_showROW`](../../docs/core_catalog/bindings/document.lm2#L105349):**

  ```lm2
  document\sheet\libxls\xls_showROW(input_row)
  ```

  **Реализация C:** [xlstool.c:551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=ru#line-551)

  Источник: [xlstool.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Flibxls%2Fxlstool.h&lang=ru#line-49) · [Адаптер LMX: document.lm2:105345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105345)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.ru.md#method-capi_b1c61a26b91b3cbd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Microsoft Excel](https://ru.wikipedia.org/wiki/Microsoft_Excel) · [Репозиторий: libxls](https://github.com/libxls/libxls)

- [`document\sheet\xlsxioread_sheet_last_column_index`](../../docs/core_catalog/bindings/document.lm2#L106189)

  получить index последнего прочитанного столбца из текущей строки на листе (возвращает 0, если столбец еще не был прочитан)

  **Форма вызова [`xlsxioread_sheet_last_column_index`](../../docs/core_catalog/bindings/document.lm2#L106189):**

  ```lm2
  document\sheet\xlsxio\xlsxioread_sheet_last_column_index(input_sheethandle)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  са: xlsxioread_sheet_open()

  </details>

  **Реализация C:** [xlsxio_read.c:1311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=ru#line-1311)

  Источник: [xlsxio_read.h:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=ru#line-235) · [Адаптер LMX: document.lm2:106183](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-106183) · [xlsxio_read.h:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=ru#line-239) · [Адаптер LMX: document.lm2:106183](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-106183)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.ru.md#method-capi_85ce5360743d7f46).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Office Open XML](https://ru.wikipedia.org/wiki/Office_Open_XML) · [Репозиторий: xlsxio](https://github.com/brechtsanders/xlsxio)

- [`document\sheet\xlsxioread_sheet_last_row_index`](../../docs/core_catalog/bindings/document.lm2#L106195)

  получить index последней строки, прочитанной из листа (возвращает 0, если строка еще не была прочитана)

  **Форма вызова [`xlsxioread_sheet_last_row_index`](../../docs/core_catalog/bindings/document.lm2#L106195):**

  ```lm2
  document\sheet\xlsxio\xlsxioread_sheet_last_row_index(input_sheethandle)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  са: xlsxioread_sheet_open()

  </details>

  **Реализация C:** [xlsxio_read.c:1306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=ru#line-1306)

  Источник: [xlsxio_read.h:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=ru#line-229) · [Адаптер LMX: document.lm2:106183](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-106183) · [xlsxio_read.h:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=ru#line-233) · [Адаптер LMX: document.lm2:106183](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-106183)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.ru.md#method-capi_cf1e0de7a69dedbd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Office Open XML](https://ru.wikipedia.org/wiki/Office_Open_XML) · [Репозиторий: xlsxio](https://github.com/brechtsanders/xlsxio)

- [`document\sheet\xlsxioread_sheet_next_cell`](../../docs/core_catalog/bindings/document.lm2#L106227)

  получить следующую ячейку из листа

  **Результат:** значение (вызывающий должен освободить результат с помощью xlsxioread_free()) или NULL, если в текущей строке больше нет доступных ячеек

  **Форма вызова [`xlsxioread_sheet_next_cell`](../../docs/core_catalog/bindings/document.lm2#L106227):**

  ```lm2
  document\sheet\xlsxio\xlsxioread_sheet_next_cell(input_sheethandle)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  са: xlsxioread_sheet_open()
  са: xlsxioread_free()

  </details>

  **Реализация C:** [xlsxio_read.c:1525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=ru#line-1525)

  Источник: [xlsxio_read.h:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=ru#line-270) · [Адаптер LMX: document.lm2:106219](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-106219) · [xlsxio_read.h:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=ru#line-276) · [Адаптер LMX: document.lm2:106219](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-106219)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.ru.md#method-capi_c33f072b8320031d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Office Open XML](https://ru.wikipedia.org/wiki/Office_Open_XML) · [Репозиторий: xlsxio](https://github.com/brechtsanders/xlsxio)

- [`document\sheet\xlsxioread_sheet_next_cell_datetime`](../../docs/core_catalog/bindings/document.lm2#L105958)

  получить следующую ячейку из листа как данные даты и времени

  **Результат:** ненулевое значение, если в текущей строке была доступна новая ячейка

  **Форма вызова [`xlsxioread_sheet_next_cell_datetime`](../../docs/core_catalog/bindings/document.lm2#L105958):**

  ```lm2
  document\sheet\xlsxio\xlsxioread_sheet_next_cell_datetime(input_sheethandle input_pvalue)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  са: xlsxioread_sheet_open()
  са: xlsxioread_sheet_next_cell()

  </details>

  **Реализация C:** [xlsxio_read.c:1634](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=ru#line-1634)

  Источник: [xlsxio_read.h:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=ru#line-306) · [Адаптер LMX: document.lm2:105949](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105949) · [xlsxio_read.h:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=ru#line-313) · [Адаптер LMX: document.lm2:105949](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105949)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.ru.md#method-capi_78083f17b8e27f2e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Office Open XML](https://ru.wikipedia.org/wiki/Office_Open_XML) · [Репозиторий: xlsxio](https://github.com/brechtsanders/xlsxio)

- [`document\sheet\xlsxioread_sheet_next_cell_float`](../../docs/core_catalog/bindings/document.lm2#L105915)

  получить следующую ячейку из листа как значение с плавающей запятой

  **Результат:** ненулевое значение, если в текущей строке была доступна новая ячейка

  **Форма вызова [`xlsxioread_sheet_next_cell_float`](../../docs/core_catalog/bindings/document.lm2#L105915):**

  ```lm2
  document\sheet\xlsxio\xlsxioread_sheet_next_cell_float(input_sheethandle input_pvalue)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  са: xlsxioread_sheet_open()
  са: xlsxioread_sheet_next_cell()

  </details>

  **Реализация C:** [xlsxio_read.c:1623](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=ru#line-1623)

  Источник: [xlsxio_read.h:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=ru#line-297) · [Адаптер LMX: document.lm2:105906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105906) · [xlsxio_read.h:304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=ru#line-304) · [Адаптер LMX: document.lm2:105906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105906)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.ru.md#method-capi_f6720120dacee81d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Office Open XML](https://ru.wikipedia.org/wiki/Office_Open_XML) · [Репозиторий: xlsxio](https://github.com/brechtsanders/xlsxio)

- [`document\sheet\xlsxioread_sheet_next_cell_int`](../../docs/core_catalog/bindings/document.lm2#L105929)

  получить следующую ячейку из листа как integer

  **Результат:** ненулевое значение, если в текущей строке была доступна новая ячейка

  **Форма вызова [`xlsxioread_sheet_next_cell_int`](../../docs/core_catalog/bindings/document.lm2#L105929):**

  ```lm2
  document\sheet\xlsxio\xlsxioread_sheet_next_cell_int(input_sheethandle input_pvalue)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  са: xlsxioread_sheet_open()
  са: xlsxioread_sheet_next_cell()

  </details>

  **Реализация C:** [xlsxio_read.c:1607](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=ru#line-1607)

  Источник: [xlsxio_read.h:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=ru#line-288) · [Адаптер LMX: document.lm2:105920](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105920) · [xlsxio_read.h:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=ru#line-295) · [Адаптер LMX: document.lm2:105920](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105920)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.ru.md#method-capi_c91a313c73523c8a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Office Open XML](https://ru.wikipedia.org/wiki/Office_Open_XML) · [Репозиторий: xlsxio](https://github.com/brechtsanders/xlsxio)

- [`document\sheet\xlsxioread_sheet_next_cell_string`](../../docs/core_catalog/bindings/document.lm2#L105944)

  получить следующую ячейку из листа в виде string

  **Результат:** ненулевое значение, если в текущей строке была доступна новая ячейка

  **Форма вызова [`xlsxioread_sheet_next_cell_string`](../../docs/core_catalog/bindings/document.lm2#L105944):**

  ```lm2
  document\sheet\xlsxio\xlsxioread_sheet_next_cell_string(input_sheethandle input_pvalue)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  са: xlsxioread_sheet_open()
  са: xlsxioread_sheet_next_cell()
  са: xlsxioread_free()

  </details>

  **Реализация C:** [xlsxio_read.c:1595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=ru#line-1595)

  Источник: [xlsxio_read.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=ru#line-278) · [Адаптер LMX: document.lm2:105934](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105934) · [xlsxio_read.h:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=ru#line-286) · [Адаптер LMX: document.lm2:105934](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105934)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.ru.md#method-capi_47be77d0787c74b8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Office Open XML](https://ru.wikipedia.org/wiki/Office_Open_XML) · [Репозиторий: xlsxio](https://github.com/brechtsanders/xlsxio)

- [`document\sheet\xlsxioread_sheet_next_row`](../../docs/core_catalog/bindings/document.lm2#L106179)

  получить следующую строку из листа (будет вызываться перед каждой строкой)

  **Результат:** ненулевое значение, если доступна новая строка

  **Форма вызова [`xlsxioread_sheet_next_row`](../../docs/core_catalog/bindings/document.lm2#L106179):**

  ```lm2
  document\sheet\xlsxio\xlsxioread_sheet_next_row(input_sheethandle)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  са: xlsxioread_sheet_open()

  </details>

  **Реализация C:** [xlsxio_read.c:1502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=ru#line-1502)

  Источник: [xlsxio_read.h:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=ru#line-263) · [Адаптер LMX: document.lm2:106172](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-106172) · [xlsxio_read.h:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=ru#line-268) · [Адаптер LMX: document.lm2:106172](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-106172)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.ru.md#method-capi_93109e54cdf2bc27).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Office Open XML](https://ru.wikipedia.org/wiki/Office_Open_XML) · [Репозиторий: xlsxio](https://github.com/brechtsanders/xlsxio)

- [`document\sheet\xlsxiowrite_add_cell_datetime`](../../docs/core_catalog/bindings/document.lm2#L106054)

  добавить ячейку с данными даты и времени

  **Форма вызова [`xlsxiowrite_add_cell_datetime`](../../docs/core_catalog/bindings/document.lm2#L106054):**

  ```lm2
  document\sheet\xlsxio\xlsxiowrite_add_cell_datetime(input_handle input_value)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  са: xlsxiowrite_next_row()

  </details>

  **Реализация C:** [xlsxio_write.c:1054](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_write.c&lang=ru#line-1054)

  Источник: [xlsxio_write.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_write.h&lang=ru#line-147) · [Адаптер LMX: document.lm2:106046](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-106046) · [xlsxio_write.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_write.h&lang=ru#line-152) · [Адаптер LMX: document.lm2:106046](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-106046)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.ru.md#method-capi_a4b155b0a97fc12b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Office Open XML](https://ru.wikipedia.org/wiki/Office_Open_XML) · [Репозиторий: xlsxio](https://github.com/brechtsanders/xlsxio)

- [`document\sheet\xlsxiowrite_add_cell_float`](../../docs/core_catalog/bindings/document.lm2#L106001)

  добавить ячейку с данными с плавающей запятой

  **Форма вызова [`xlsxiowrite_add_cell_float`](../../docs/core_catalog/bindings/document.lm2#L106001):**

  ```lm2
  document\sheet\xlsxio\xlsxiowrite_add_cell_float(input_handle input_value)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  са: xlsxiowrite_next_row()

  </details>

  **Реализация C:** [xlsxio_write.c:1049](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_write.c&lang=ru#line-1049)

  Источник: [xlsxio_write.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_write.h&lang=ru#line-140) · [Адаптер LMX: document.lm2:105993](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105993) · [xlsxio_write.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_write.h&lang=ru#line-145) · [Адаптер LMX: document.lm2:105993](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105993)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.ru.md#method-capi_a01ed746aff697cb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Office Open XML](https://ru.wikipedia.org/wiki/Office_Open_XML) · [Репозиторий: xlsxio](https://github.com/brechtsanders/xlsxio)

- [`document\sheet\xlsxiowrite_add_cell_int`](../../docs/core_catalog/bindings/document.lm2#L106014)

  добавить ячейку с integer данными

  **Форма вызова [`xlsxiowrite_add_cell_int`](../../docs/core_catalog/bindings/document.lm2#L106014):**

  ```lm2
  document\sheet\xlsxio\xlsxiowrite_add_cell_int(input_handle input_value)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  са: xlsxiowrite_next_row()

  </details>

  **Реализация C:** [xlsxio_write.c:1044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_write.c&lang=ru#line-1044)

  Источник: [xlsxio_write.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_write.h&lang=ru#line-133) · [Адаптер LMX: document.lm2:106006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-106006) · [xlsxio_write.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_write.h&lang=ru#line-138) · [Адаптер LMX: document.lm2:106006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-106006)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.ru.md#method-capi_941cc99e6c74759c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Office Open XML](https://ru.wikipedia.org/wiki/Office_Open_XML) · [Репозиторий: xlsxio](https://github.com/brechtsanders/xlsxio)

  <a id="scenario-more_data_xlsxio_cells"></a>
  **Сохранить и прочитать числовую строку XLSX**

  Создадим лист Measures с двумя целыми числами в первой строке. Завершение строки и закрытие писателя дописывают структуру книги перед её чтением.

  ```lm3
  include: "../bindings/document.lm2"
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/xlsxio_xlsxio.lm2"

  XlsxioCells:
      return: int
      run:
          document\sheet\xlsxio\xlsxiowriter: writer := document\sheet\xlsxiowrite_open("values.xlsx", "Measures")
          int64_t: first second
          Standard\assert(writer != 0)
          document\sheet\xlsxiowrite_add_cell_int(writer, 12)
          document\sheet\xlsxiowrite_add_cell_int(writer, 30)
          document\sheet\xlsxiowrite_next_row(writer)
          Standard\assert(document\sheet\xlsxiowrite_close(writer) = 0)
          document\sheet\xlsxio\xlsxioreader: reader := document\sheet\xlsxioread_open("values.xlsx")
          Standard\assert(reader != 0)
          document\sheet\xlsxio\xlsxioreadersheet: worksheet := document\sheet\xlsxioread_sheet_open(reader, "Measures", XlsxioNative\XLSXIOREAD_SKIP_EMPTY_ROWS())
          Standard\assert(worksheet != 0 && document\sheet\xlsxioread_sheet_next_row(worksheet))
          Standard\assert(document\sheet\xlsxioread_sheet_next_cell_int(worksheet, @first) && first = 12)
          Standard\assert(document\sheet\xlsxioread_sheet_next_cell_int(worksheet, @second) && second = 30)
          Standard\assert(first + second = 42)
          document\sheet\xlsxioread_sheet_close(worksheet)
          document\sheet\xlsxioread_close(reader)
          Standard\assert(Standard\remove("values.xlsx") = 0)
          Standard\puts("XLSX Measures: 12 + 30 = 42")
          return: 0
  ```

  Последовательный читатель возвращает числа 12 и 30, сумма равна 42. Закроем лист и книгу и удалим временный XLSX.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_xlsxio_cells.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_xlsxio_cells.lm3&lang=ru&ref=main#line-1)

- [`document\sheet\xlsxiowrite_add_cell_string`](../../docs/core_catalog/bindings/document.lm2#L105971)

  добавить ячейку со строковыми данными

  **Форма вызова [`xlsxiowrite_add_cell_string`](../../docs/core_catalog/bindings/document.lm2#L105971):**

  ```lm2
  document\sheet\xlsxio\xlsxiowrite_add_cell_string(input_handle input_value)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  са: xlsxiowrite_next_row()

  </details>

  **Реализация C:** [xlsxio_write.c:1032](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_write.c&lang=ru#line-1032)

  Источник: [xlsxio_write.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_write.h&lang=ru#line-126) · [Адаптер LMX: document.lm2:105963](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105963) · [xlsxio_write.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_write.h&lang=ru#line-131) · [Адаптер LMX: document.lm2:105963](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105963)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.ru.md#method-capi_b8cc93078719cbc4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Office Open XML](https://ru.wikipedia.org/wiki/Office_Open_XML) · [Репозиторий: xlsxio](https://github.com/brechtsanders/xlsxio)

- [`document\sheet\xlsxiowrite_add_column`](../../docs/core_catalog/bindings/document.lm2#L105988)

  добавить ячейку столбца

  **Форма вызова [`xlsxiowrite_add_column`](../../docs/core_catalog/bindings/document.lm2#L105988):**

  ```lm2
  document\sheet\xlsxio\xlsxiowrite_add_column(input_handle input_name input_width)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  са: xlsxiowrite_next_row()
  са: xlsxiowrite_set_detection_rows()

  </details>

  **Реализация C:** [xlsxio_write.c:1015](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_write.c&lang=ru#line-1015)

  Источник: [xlsxio_write.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_write.h&lang=ru#line-114) · [Адаптер LMX: document.lm2:105976](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105976) · [xlsxio_write.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_write.h&lang=ru#line-124) · [Адаптер LMX: document.lm2:105976](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105976)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.ru.md#method-capi_ab90d0aeee5f2d07).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Office Open XML](https://ru.wikipedia.org/wiki/Office_Open_XML) · [Репозиторий: xlsxio](https://github.com/brechtsanders/xlsxio)

- [`document\sheet\xlsxiowrite_next_row`](../../docs/core_catalog/bindings/document.lm2#L106295)

  отметить конец строки (следующая ячейка начнется с новой строки)

  **Форма вызова [`xlsxiowrite_next_row`](../../docs/core_catalog/bindings/document.lm2#L106295):**

  ```lm2
  document\sheet\xlsxio\xlsxiowrite_next_row(input_handle)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Windows (и Mac Office 2011+):

  timestamp Unix = (timestamp Excel — 25569) * 86400
  timestamp Excel = (timestamp Unix / 86400) + 25569

  MAC OS X (до Office 2011):

  timestamp Unix = (timestamp Excel - 24107) * 86400
  timestamp Excel = (timestamp Unix / 86400) + 24107

  са: xlsxiowrite_add_cell_string()

  </details>

  **Реализация C:** [xlsxio_write.c:1071](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_write.c&lang=ru#line-1071)

  Источник: [xlsxio_write.c:1059](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_write.c&lang=ru#line-1059) · [xlsxio_write.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_write.h&lang=ru#line-154) · [Адаптер LMX: document.lm2:106289](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-106289)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.ru.md#method-capi_08dda6b982f5c8e4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Office Open XML](https://ru.wikipedia.org/wiki/Office_Open_XML) · [Репозиторий: xlsxio](https://github.com/brechtsanders/xlsxio)

- [`document\sheet\xlsxiowrite_set_detection_rows`](../../docs/core_catalog/bindings/document.lm2#L106041)

  укажите, сколько начальных строк будет буферизовано в memory, чтобы определить ширину столбцов

  **Форма вызова [`xlsxiowrite_set_detection_rows`](../../docs/core_catalog/bindings/document.lm2#L106041):**

  ```lm2
  document\sheet\xlsxio\xlsxiowrite_set_detection_rows(input_handle input_rows)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  са: xlsxiowrite_add_column()
  са: xlsxiowrite_next_row()

  </details>

  **Реализация C:** [xlsxio_write.c:998](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_write.c&lang=ru#line-998)

  Источник: [xlsxio_write.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_write.h&lang=ru#line-97) · [Адаптер LMX: document.lm2:106032](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-106032) · [xlsxio_write.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_write.h&lang=ru#line-104) · [Адаптер LMX: document.lm2:106032](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-106032)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.ru.md#method-capi_9607109599d02be9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Office Open XML](https://ru.wikipedia.org/wiki/Office_Open_XML) · [Репозиторий: xlsxio](https://github.com/brechtsanders/xlsxio)

- [`document\sheet\xlsxiowrite_set_row_height`](../../docs/core_catalog/bindings/document.lm2#L106028)

  укажите высоту строки, которая будет использоваться для текущей и следующей строк

  **Форма вызова [`xlsxiowrite_set_row_height`](../../docs/core_catalog/bindings/document.lm2#L106028):**

  ```lm2
  document\sheet\xlsxio\xlsxiowrite_set_row_height(input_handle input_height)
  ```

  <a id="worked-capi_4157a6593ace0f67"></a>
  **Пример на LMX · `xlsxiowrite_set_row_height`**

  Вызовем `xlsxiowrite_set_row_height` только при изменении настроек.

  ```lm2
  if: settingsChanged
      document\sheet\xlsxio\xlsxiowrite_set_row_height(handle height)
      settingsChanged := 0
  ```

  При следующем проходе вызов будет пропущен. После новой правки нужно снова установить флаг.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  са: xlsxiowrite_next_row()

  </details>

  **Реализация C:** [xlsxio_write.c:1010](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_write.c&lang=ru#line-1010)

  Источник: [xlsxio_write.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_write.h&lang=ru#line-106) · [Адаптер LMX: document.lm2:106019](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-106019) · [xlsxio_write.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_write.h&lang=ru#line-112) · [Адаптер LMX: document.lm2:106019](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-106019)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.ru.md#method-capi_4157a6593ace0f67).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Office Open XML](https://ru.wikipedia.org/wiki/Office_Open_XML) · [Репозиторий: xlsxio](https://github.com/brechtsanders/xlsxio)

<a id="example-capi_ae34785fdcd44863"></a>
### Пример на LMX · `xls_getColor`

Прочитаем цвет ячейки XLS по индексу 8. Если индекс неизвестен, допустим запасное значение 0.

```lm2
PaletteColour:
    return: document\sheet\libxls\DWORD
    run:
        const: document\sheet\libxls\WORD: index := 8
        document\sheet\libxls\WORD: fallback := 0
        return: document\sheet\libxls\xls_getColor(index fallback)
```

В стандартной палитре индекс 8 даёт чёрный, то есть нулевые значения красной, зелёной и синей составляющих.

[`xls_getColor`](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.ru.md#method-capi_ae34785fdcd44863) · [Исходные данные](../../docs/core_catalog/bindings/knowledge_extra_libxls.help.lm2#L59) · [Проверка вызова](../../docs/core_catalog/bindings/knowledge_extra_libxls.help.lm2#L74)

**Практические примеры**

- [Прочитать ячейки старого XLS](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.ru.md#scenario-more_data_xls_cells)

<a id="example-capi_85ce5360743d7f46"></a>
### Пример на LMX · `xlsxioread_sheet_last_column_index`

Откроем лист XLSX и прочитаем первые две заполненные ячейки строки, A1 и B1. Проверим позицию до перехода к следующей строке.

```lm2
CurrentColumn:
    document\sheet\xlsxio\xlsxioreadersheet: sheet
    return: document\sheet\xlsxio\DLL_EXPORT_XLSXIO_size_t
    run:
        return: document\sheet\xlsxio\xlsxioread_sheet_last_column_index(sheet)
```

Нумерация столбцов начинается с единицы. Для B1 функция возвращает 2.

[`xlsxioread_sheet_last_column_index`](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.ru.md#method-capi_85ce5360743d7f46) · [Исходные данные](../../docs/core_catalog/bindings/xlsxio_xlsxio.help.lm2#L55) · [Проверка вызова](../../docs/core_catalog/bindings/xlsxio_xlsxio.help.lm2#L69)

**Практические примеры**

- [Сохранить и прочитать числовую строку XLSX](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.ru.md#scenario-more_data_xlsxio_cells)

<a id="purpose-sheets"></a>
## Листы и книги

Книга содержит листы, которые можно перечислить и открыть по имени. Потоковое чтение продвигается по строкам и ячейкам; лист закрывают до освобождения владеющей книги.

| Аргументы | Назначение и использование |
| --- | --- |
| `handle`, `sheethandle`, `sheetlisthandle`, `pWB`, `pWS`, `sheetname` | Открытая книга, лист или список листов; имя выбирает лист/файл. Каждый дескриптор используется с операциями своей библиотеки. |
| `callback`, `callbackdata`, `flags` | Callbacks строк/ячеек с пользовательским состоянием, источник в памяти и его длина/кодировка. OutError принимает ошибку открытия/разбора, freedata выбирает владение буфером. |

- [`document\sheet\xls_getWorkSheet`](../../docs/core_catalog/bindings/document.lm2#L105226)

  **Форма вызова [`xls_getWorkSheet`](../../docs/core_catalog/bindings/document.lm2#L105226):**

  ```lm2
  document\sheet\libxls\xls_getWorkSheet(input_pWB input_num)
  ```

  **Реализация C:** [xls.c:1445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxls.c&lang=ru#line-1445)

  Источник: [xls.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Fxls.h&lang=ru#line-86) · [Адаптер LMX: document.lm2:105218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105218)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.ru.md#method-capi_ebc55cf8cb3dc39b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Microsoft Excel](https://ru.wikipedia.org/wiki/Microsoft_Excel) · [Репозиторий: libxls](https://github.com/libxls/libxls)

- [`document\sheet\xls_parseWorkSheet`](../../docs/core_catalog/bindings/document.lm2#L105425)

  **Форма вызова [`xls_parseWorkSheet`](../../docs/core_catalog/bindings/document.lm2#L105425):**

  ```lm2
  document\sheet\libxls\xls_parseWorkSheet(input_pWS)
  ```

  **Реализация C:** [xls.c:1268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxls.c&lang=ru#line-1268)

  Источник: [xls.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Fxls.h&lang=ru#line-73) · [Адаптер LMX: document.lm2:105420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105420)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.ru.md#method-capi_3dc46c6009dda7cf).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Microsoft Excel](https://ru.wikipedia.org/wiki/Microsoft_Excel) · [Репозиторий: libxls](https://github.com/libxls/libxls)

- [`document\sheet\xlsxioread_list_sheets`](../../docs/core_catalog/bindings/document.lm2#L105901)

  список листов в файле .xlsx

  **Форма вызова [`xlsxioread_list_sheets`](../../docs/core_catalog/bindings/document.lm2#L105901):**

  ```lm2
  document\sheet\xlsxio\xlsxioread_list_sheets(input_handle input_callback input_callbackdata)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  перечислить все рабочие листы

  са: xlsxioread_list_sheets_callback_fn

  </details>

  **Реализация C:** [xlsxio_read.c:804](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=ru#line-804)

  Источник: [xlsxio_read.c:803](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=ru#line-803) · [xlsxio_read.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=ru#line-136) · [Адаптер LMX: document.lm2:105891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105891)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.ru.md#method-capi_e87ef7dcf5091c48).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Office Open XML](https://ru.wikipedia.org/wiki/Office_Open_XML) · [Репозиторий: xlsxio](https://github.com/brechtsanders/xlsxio)

- [`document\sheet\xlsxioread_sheet_close`](../../docs/core_catalog/bindings/document.lm2#L106215)

  закрыть лист

  **Форма вызова [`xlsxioread_sheet_close`](../../docs/core_catalog/bindings/document.lm2#L106215):**

  ```lm2
  document\sheet\xlsxio\xlsxioread_sheet_close(input_sheethandle)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  са: xlsxioread_sheet_open()

  </details>

  **Реализация C:** [xlsxio_read.c:1486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=ru#line-1486)

  Источник: [xlsxio_read.h:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=ru#line-257) · [Адаптер LMX: document.lm2:106209](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-106209) · [xlsxio_read.h:261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=ru#line-261) · [Адаптер LMX: document.lm2:106209](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-106209)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.ru.md#method-capi_d8589d412f9b74a6).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Office Open XML](https://ru.wikipedia.org/wiki/Office_Open_XML) · [Репозиторий: xlsxio](https://github.com/brechtsanders/xlsxio)

- [`document\sheet\xlsxioread_sheet_flags`](../../docs/core_catalog/bindings/document.lm2#L106205)

  получить flag, используемые для открытия рабочего листа

  **Форма вызова [`xlsxioread_sheet_flags`](../../docs/core_catalog/bindings/document.lm2#L106205):**

  ```lm2
  document\sheet\xlsxio\xlsxioread_sheet_flags(input_sheethandle)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  са: xlsxioread_sheet_open()

  </details>

  **Реализация C:** [xlsxio_read.c:1316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=ru#line-1316)

  Источник: [xlsxio_read.h:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=ru#line-241) · [Адаптер LMX: document.lm2:106199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-106199) · [xlsxio_read.h:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=ru#line-245) · [Адаптер LMX: document.lm2:106199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-106199)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.ru.md#method-capi_df3a4842457b8333).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Office Open XML](https://ru.wikipedia.org/wiki/Office_Open_XML) · [Репозиторий: xlsxio](https://github.com/brechtsanders/xlsxio)

- [`document\sheet\xlsxioread_sheet_open`](../../docs/core_catalog/bindings/document.lm2#L105864)

  открыть рабочий лист

  **Результат:** прочитать handle object рабочего листа или NULL в случае ошибки

  **Форма вызова [`xlsxioread_sheet_open`](../../docs/core_catalog/bindings/document.lm2#L105864):**

  ```lm2
  document\sheet\xlsxio\xlsxioread_sheet_open(input_handle input_sheetname input_flags)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  са: xlsxioread_sheet_close()
  са: xlsxioread_open()

  </details>

  **Реализация C:** [xlsxio_read.c:1471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=ru#line-1471)

  Источник: [xlsxio_read.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=ru#line-247) · [Адаптер LMX: document.lm2:105853](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105853) · [xlsxio_read.h:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=ru#line-255) · [Адаптер LMX: document.lm2:105853](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105853)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.ru.md#method-capi_dba8273eb57c1e31).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Office Open XML](https://ru.wikipedia.org/wiki/Office_Open_XML) · [Репозиторий: xlsxio](https://github.com/brechtsanders/xlsxio)

- [`document\sheet\xlsxioread_sheetlist_close`](../../docs/core_catalog/bindings/document.lm2#L106250)

  закрыть лист

  **Форма вызова [`xlsxioread_sheetlist_close`](../../docs/core_catalog/bindings/document.lm2#L106250):**

  ```lm2
  document\sheet\xlsxio\xlsxioread_sheetlist_close(input_sheetlisthandle)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  са: xlsxioread_sheetlist_open()

  </details>

  **Реализация C:** [xlsxio_read.c:1439](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=ru#line-1439)

  Источник: [xlsxio_read.h:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=ru#line-211) · [Адаптер LMX: document.lm2:106244](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-106244) · [xlsxio_read.h:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=ru#line-215) · [Адаптер LMX: document.lm2:106244](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-106244)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.ru.md#method-capi_9d6dda828b04ad51).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Office Open XML](https://ru.wikipedia.org/wiki/Office_Open_XML) · [Репозиторий: xlsxio](https://github.com/brechtsanders/xlsxio)

- [`document\sheet\xlsxioread_sheetlist_next`](../../docs/core_catalog/bindings/document.lm2#L106261)

  получить имя следующего листа

  **Результат:** имя рабочего листа или NULL, если рабочих листов больше нет

  **Форма вызова [`xlsxioread_sheetlist_next`](../../docs/core_catalog/bindings/document.lm2#L106261):**

  ```lm2
  document\sheet\xlsxio\xlsxioread_sheetlist_next(input_sheetlisthandle)
  ```

  <a id="worked-capi_a10b1e417d45444b"></a>
  **Пример на LMX · `xlsxioread_sheetlist_next`**

  Сохраним адрес, возвращённый `xlsxioread_sheetlist_next`, и проверим его перед обращением к данным.

  ```lm2
  @document\sheet\xlsxio\DLL_EXPORT_XLSXIO_const_XLSXIOCHAR: address := document\sheet\xlsxio\xlsxioread_sheetlist_next(sheetlisthandle)
  int: hasAddress := address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  са: xlsxioread_sheetlist_open()

  </details>

  **Реализация C:** [xlsxio_read.c:1456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=ru#line-1456)

  Источник: [xlsxio_read.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=ru#line-217) · [Адаптер LMX: document.lm2:106254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-106254) · [xlsxio_read.h:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=ru#line-222) · [Адаптер LMX: document.lm2:106254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-106254)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.ru.md#method-capi_a10b1e417d45444b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Office Open XML](https://ru.wikipedia.org/wiki/Office_Open_XML) · [Репозиторий: xlsxio](https://github.com/brechtsanders/xlsxio)

- [`document\sheet\xlsxioread_sheetlist_open`](../../docs/core_catalog/bindings/document.lm2#L106155)

  открыть список имен рабочих листов

  **Форма вызова [`xlsxioread_sheetlist_open`](../../docs/core_catalog/bindings/document.lm2#L106155):**

  ```lm2
  document\sheet\xlsxio\xlsxioread_sheetlist_open(input_handle)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  са: xlsxioread_sheetlist_close()
  са: xlsxioread_open()

  </details>

  **Реализация C:** [xlsxio_read.c:1408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=ru#line-1408)

  Источник: [xlsxio_read.h:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=ru#line-204) · [Адаптер LMX: document.lm2:106149](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-106149) · [xlsxio_read.h:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=ru#line-209) · [Адаптер LMX: document.lm2:106149](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-106149)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.ru.md#method-capi_18754a1dc848a110).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Office Open XML](https://ru.wikipedia.org/wiki/Office_Open_XML) · [Репозиторий: xlsxio](https://github.com/brechtsanders/xlsxio)

<a id="purpose-files"></a>
## Чтение, запись и параметры

Открытие книги создаёт контекст чтения или записи. XLS и XLSX используют разные библиотеки; текстовые помощники преобразуют кодировки ячеек и имена в нужное представление.

| Аргументы | Назначение и использование |
| --- | --- |
| `pWB`, `handle`, `sheetname`, `filename`, `pWS`, `filehandle` | Открытая книга, лист или список листов; имя выбирает лист/файл. Каждый дескриптор используется с операциями своей библиотеки. |
| `len`, `data`, `charset`, `outError`, `callbackdata`, `cell_callback`, `row_callback`, `handler` | Callbacks строк/ячеек с пользовательским состоянием, источник в памяти и его длина/кодировка. OutError принимает ошибку открытия/разбора, freedata выбирает владение буфером. |

- [`document\sheet\codepage_decode`](../../docs/core_catalog/bindings/document.lm2#L105188)

  Преобразуйте string BIFF5 или сжатую string BIFF8 в кодировку, необходимую для книги. Возвращает string, завершающуюся NUL.

  **Форма вызова [`codepage_decode`](../../docs/core_catalog/bindings/document.lm2#L105188):**

  ```lm2
  document\sheet\libxls\codepage_decode(input_s input_len input_pWB)
  ```

  **Реализация C:** [xlstool.c:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=ru#line-327)

  Источник: [xlstool.c:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=ru#line-325) · [xlstool.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Flibxls%2Fxlstool.h&lang=ru#line-42) · [Адаптер LMX: document.lm2:105176](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105176)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.ru.md#method-capi_f91225f3e3679465).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Microsoft Excel](https://ru.wikipedia.org/wiki/Microsoft_Excel) · [Репозиторий: libxls](https://github.com/libxls/libxls)

- [`document\sheet\get_string`](../../docs/core_catalog/bindings/document.lm2#L105171)

  Чтение и декодирование string

  **Форма вызова [`get_string`](../../docs/core_catalog/bindings/document.lm2#L105171):**

  ```lm2
  document\sheet\libxls\get_string(input_s input_len input_is2 input_pWB)
  ```

  **Реализация C:** [xlstool.c:392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=ru#line-392)

  Источник: [xlstool.c:391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=ru#line-391) · [xlstool.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Flibxls%2Fxlstool.h&lang=ru#line-45) · [Адаптер LMX: document.lm2:105158](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105158)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.ru.md#method-capi_4d6e3214891075f1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Microsoft Excel](https://ru.wikipedia.org/wiki/Microsoft_Excel) · [Репозиторий: libxls](https://github.com/libxls/libxls)

- [`document\sheet\transcode_utf16_to_utf8`](../../docs/core_catalog/bindings/document.lm2#L105153)

  Преобразование string Юникода в UTF-8

  **Форма вызова [`transcode_utf16_to_utf8`](../../docs/core_catalog/bindings/document.lm2#L105153):**

  ```lm2
  document\sheet\libxls\transcode_utf16_to_utf8(input_s input_len)
  ```

  **Реализация C:** [xlstool.c:353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=ru#line-353)

  Источник: [xlstool.c:352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=ru#line-352) · [xlstool.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Flibxls%2Fxlstool.h&lang=ru#line-44) · [Адаптер LMX: document.lm2:105145](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105145)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.ru.md#method-capi_01b131cd2962fa7a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Microsoft Excel](https://ru.wikipedia.org/wiki/Microsoft_Excel) · [Репозиторий: libxls](https://github.com/libxls/libxls)

- [`document\sheet\unicode_decode`](../../docs/core_catalog/bindings/document.lm2#L105197)

  Преобразование string Юникода в кодировку, необходимую для книги.

  **Форма вызова [`unicode_decode`](../../docs/core_catalog/bindings/document.lm2#L105197):**

  ```lm2
  document\sheet\libxls\unicode_decode(input_s input_len input_pWB)
  ```

  **Реализация C:** [xlstool.c:361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=ru#line-361)

  Источник: [xlstool.c:360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=ru#line-360) · [xlstool.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Flibxls%2Fxlstool.h&lang=ru#line-43) · [Адаптер LMX: document.lm2:105176](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105176)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.ru.md#method-capi_be2c6a85a71d6ef9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Microsoft Excel](https://ru.wikipedia.org/wiki/Microsoft_Excel) · [Репозиторий: libxls](https://github.com/libxls/libxls)

- [`document\sheet\verbose`](../../docs/core_catalog/bindings/document.lm2#L105304)

  Отображение string в режиме отладки

  **Форма вызова [`verbose`](../../docs/core_catalog/bindings/document.lm2#L105304):**

  ```lm2
  document\sheet\libxls\verbose(input_str)
  ```

  **Реализация C:** [xlstool.c:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=ru#line-141)

  Источник: [xlstool.c:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=ru#line-140) · [xlstool.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Flibxls%2Fxlstool.h&lang=ru#line-40) · [Адаптер LMX: document.lm2:105299](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105299)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.ru.md#method-capi_7c4fafdf5f185b00).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Microsoft Excel](https://ru.wikipedia.org/wiki/Microsoft_Excel) · [Репозиторий: libxls](https://github.com/libxls/libxls)

- [`document\sheet\xls`](../../docs/core_catalog/bindings/document.lm2#L105114)

  **Форма вызова [`xls`](../../docs/core_catalog/bindings/document.lm2#L105114):**

  ```lm2
  document\sheet\libxls\xls(input_debug)
  ```

  **Реализация C:** [xls.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxls.c&lang=ru#line-121)

  Источник: [xls.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Fxls.h&lang=ru#line-69) · [Адаптер LMX: document.lm2:105109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105109)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.ru.md#method-capi_98e5bc973eafaddd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Microsoft Excel](https://ru.wikipedia.org/wiki/Microsoft_Excel) · [Репозиторий: libxls](https://github.com/libxls/libxls)

- [`document\sheet\xls_close_WB`](../../docs/core_catalog/bindings/document.lm2#L105391)

  **Форма вызова [`xls_close_WB`](../../docs/core_catalog/bindings/document.lm2#L105391):**

  ```lm2
  document\sheet\libxls\xls_close_WB(input_pWB)
  ```

  **Реализация C:** [xls.c:1629](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxls.c&lang=ru#line-1629)

  Источник: [xls.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Fxls.h&lang=ru#line-80) · [Адаптер LMX: document.lm2:105386](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105386)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.ru.md#method-capi_d67d553341954d94).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Microsoft Excel](https://ru.wikipedia.org/wiki/Microsoft_Excel) · [Репозиторий: libxls](https://github.com/libxls/libxls)

- [`document\sheet\xls_close_WS`](../../docs/core_catalog/bindings/document.lm2#L105416)

  **Форма вызова [`xls_close_WS`](../../docs/core_catalog/bindings/document.lm2#L105416):**

  ```lm2
  document\sheet\libxls\xls_close_WS(input_pWS)
  ```

  **Реализация C:** [xls.c:1708](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxls.c&lang=ru#line-1708)

  Источник: [xls.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Fxls.h&lang=ru#line-87) · [Адаптер LMX: document.lm2:105412](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105412)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.ru.md#method-capi_1821ddb66162cc4a).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Microsoft Excel](https://ru.wikipedia.org/wiki/Microsoft_Excel) · [Репозиторий: libxls](https://github.com/libxls/libxls)

- [`document\sheet\xls_close_summaryInfo`](../../docs/core_catalog/bindings/document.lm2#L105359)

  **Форма вызова [`xls_close_summaryInfo`](../../docs/core_catalog/bindings/document.lm2#L105359):**

  ```lm2
  document\sheet\libxls\xls_close_summaryInfo(input_pSI)
  ```

  **Реализация C:** [xls.c:1775](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxls.c&lang=ru#line-1775)

  Источник: [xls.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Fxls.h&lang=ru#line-90) · [Адаптер LMX: document.lm2:105354](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105354)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.ru.md#method-capi_bea9aa3ea4ae67f0).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Microsoft Excel](https://ru.wikipedia.org/wiki/Microsoft_Excel) · [Репозиторий: libxls](https://github.com/libxls/libxls)

- [`document\sheet\xls_getCSS`](../../docs/core_catalog/bindings/document.lm2#L105370)

  **Форма вызова [`xls_getCSS`](../../docs/core_catalog/bindings/document.lm2#L105370):**

  ```lm2
  document\sheet\libxls\xls_getCSS(input_pWB)
  ```

  **Реализация C:** [xlstool.c:737](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=ru#line-737)

  Источник: [xlstool.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Flibxls%2Fxlstool.h&lang=ru#line-56) · [Адаптер LMX: document.lm2:105364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105364)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.ru.md#method-capi_d84bf9d1ce5965e3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Microsoft Excel](https://ru.wikipedia.org/wiki/Microsoft_Excel) · [Репозиторий: libxls](https://github.com/libxls/libxls)

- [`document\sheet\xls_getError`](../../docs/core_catalog/bindings/document.lm2#L105567)

  **Форма вызова [`xls_getError`](../../docs/core_catalog/bindings/document.lm2#L105567):**

  ```lm2
  document\sheet\libxls\xls_getError(input_code)
  ```

  **Реализация C:** [xls.c:1738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxls.c&lang=ru#line-1738)

  Источник: [xls.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Fxls.h&lang=ru#line-67) · [Адаптер LMX: document.lm2:105562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105562)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.ru.md#method-capi_2cacd2a0f64e557d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Microsoft Excel](https://ru.wikipedia.org/wiki/Microsoft_Excel) · [Репозиторий: libxls](https://github.com/libxls/libxls)

- [`document\sheet\xls_getVersion`](../../docs/core_catalog/bindings/document.lm2#L105276)

  **Форма вызова [`xls_getVersion`](../../docs/core_catalog/bindings/document.lm2#L105276):**

  ```lm2
  document\sheet\libxls\xls_getVersion()
  ```

  <a id="worked-capi_30011475b41714eb"></a>
  **Пример на LMX · `xls_getVersion`**

  Сохраним адрес, возвращённый `xls_getVersion`, и проверим его перед обращением к данным.

  ```lm2
  const: @char: address := document\sheet\libxls\xls_getVersion()
  int: hasAddress := address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация C:** [xls.c:1733](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxls.c&lang=ru#line-1733)

  Источник: [xls.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Fxls.h&lang=ru#line-66) · [Адаптер LMX: document.lm2:105271](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105271)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.ru.md#method-capi_30011475b41714eb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Microsoft Excel](https://ru.wikipedia.org/wiki/Microsoft_Excel) · [Репозиторий: libxls](https://github.com/libxls/libxls)

- [`document\sheet\xls_open`](../../docs/core_catalog/bindings/document.lm2#L105104)

  Исторический API

  **Форма вызова [`xls_open`](../../docs/core_catalog/bindings/document.lm2#L105104):**

  ```lm2
  document\sheet\libxls\xls_open(input_file input_charset)
  ```

  **Реализация C:** [xls.c:1574](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxls.c&lang=ru#line-1574)

  Источник: [xls.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Fxls.h&lang=ru#line-82) · [Адаптер LMX: document.lm2:105097](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105097) · [xls.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Fxls.h&lang=ru#line-83) · [Адаптер LMX: document.lm2:105097](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105097)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.ru.md#method-capi_522df0bb30c79432).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Microsoft Excel](https://ru.wikipedia.org/wiki/Microsoft_Excel) · [Репозиторий: libxls](https://github.com/libxls/libxls)

- [`document\sheet\xls_open_buffer`](../../docs/core_catalog/bindings/document.lm2#L105213)

  **Форма вызова [`xls_open_buffer`](../../docs/core_catalog/bindings/document.lm2#L105213):**

  ```lm2
  document\sheet\libxls\xls_open_buffer(input_data input_data_len input_charset input_outError)
  ```

  **Реализация C:** [xls.c:1592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxls.c&lang=ru#line-1592)

  Источник: [xls.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Fxls.h&lang=ru#line-78) · [Адаптер LMX: document.lm2:105202](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105202)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.ru.md#method-capi_fd9de24b3fa4b246).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Microsoft Excel](https://ru.wikipedia.org/wiki/Microsoft_Excel) · [Репозиторий: libxls](https://github.com/libxls/libxls)

  <a id="scenario-more_data_xls_cells"></a>
  **Прочитать ячейки старого XLS**

  Откроем небольшой встроенный XLS из сохранённого тестового набора библиотеки и разберём первый лист. Номера строки и столбца в xls_cell начинаются с нуля.

  ```lm3
  include: "../bindings/document.lm2"
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/knowledge_extra_libxls.lm2"
  include: "fixtures/more_data_xls_cells.lm3"

  XlsCells:
      return: int
      run:
          document\sheet\libxls\xls_error_t: error := XlsNative\LIBXLS_OK()
          @document\sheet\libxls\xlsWorkBook: book := document\sheet\xls_open_buffer(@XlsCellsFixture\bytes[0], 35840, "UTF-8", @error)
          Standard\assert(book != 0 && error = XlsNative\LIBXLS_OK() && book\sheets\count > 0)
          @document\sheet\libxls\xlsWorkSheet: worksheet := document\sheet\xls_getWorkSheet(book, 0)
          Standard\assert(worksheet != 0 && document\sheet\xls_parseWorkSheet(worksheet) = XlsNative\LIBXLS_OK())
          @document\sheet\libxls\xlsCell:
              first := document\sheet\xls_cell(worksheet, 0, 0)
              eighth := document\sheet\xls_cell(worksheet, 0, 7)
          Standard\assert(first != 0 && first\str != 0 && Standard\strcmp(first\str, "a") = 0)
          Standard\assert(eighth != 0 && eighth\str != 0 && Standard\strcmp(eighth\str, "h") = 0)
          document\sheet\xls_close_WS(worksheet)
          document\sheet\xls_close_WB(book)
          Standard\puts("XLS cells: A1=a, H1=h")
          return: 0
  ```

  Проверим значения a в A1 и h в H1. Указатели ячеек принадлежат листу: сначала завершим их чтение, затем закроем лист и книгу.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_xls_cells.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_xls_cells.lm3&lang=ru&ref=main#line-1)

- [`document\sheet\xls_open_file`](../../docs/core_catalog/bindings/document.lm2#L105140)

  Предпочитаемая кодировка API — преобразуйте 16-битные string в электронной таблице в эту битовую кодировку 8 (UTF-8 по умолчанию).

  **Форма вызова [`xls_open_file`](../../docs/core_catalog/bindings/document.lm2#L105140):**

  ```lm2
  document\sheet\libxls\xls_open_file(input_file input_charset input_outError)
  ```

  **Реализация C:** [xls.c:1579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxls.c&lang=ru#line-1579)

  Источник: [xls.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Fxls.h&lang=ru#line-75) · [Адаптер LMX: document.lm2:105131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105131) · [xls.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Fxls.h&lang=ru#line-77) · [Адаптер LMX: document.lm2:105131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105131)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.ru.md#method-capi_c3173d4f986fb965).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Microsoft Excel](https://ru.wikipedia.org/wiki/Microsoft_Excel) · [Репозиторий: libxls](https://github.com/libxls/libxls)

- [`document\sheet\xls_parseWorkBook`](../../docs/core_catalog/bindings/document.lm2#L105407)

  **Форма вызова [`xls_parseWorkBook`](../../docs/core_catalog/bindings/document.lm2#L105407):**

  ```lm2
  document\sheet\libxls\xls_parseWorkBook(input_pWB)
  ```

  **Реализация C:** [xls.c:863](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxls.c&lang=ru#line-863)

  Источник: [xls.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Fxls.h&lang=ru#line-72) · [Адаптер LMX: document.lm2:105401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105401)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.ru.md#method-capi_cb8934b986ec8584).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Microsoft Excel](https://ru.wikipedia.org/wiki/Microsoft_Excel) · [Репозиторий: libxls](https://github.com/libxls/libxls)

- [`document\sheet\xls_set_formula_hander`](../../docs/core_catalog/bindings/document.lm2#L105588)

  **Форма вызова [`xls_set_formula_hander`](../../docs/core_catalog/bindings/document.lm2#L105588):**

  ```lm2
  document\sheet\libxls\xls_set_formula_hander(input_handler)
  ```

  **Реализация C:** [xls.c:1912](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxls.c&lang=ru#line-1912)

  Источник: [xls.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Fxls.h&lang=ru#line-70) · [Адаптер LMX: document.lm2:105584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105584)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.ru.md#method-capi_4a03f59f5356a653).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Microsoft Excel](https://ru.wikipedia.org/wiki/Microsoft_Excel) · [Репозиторий: libxls](https://github.com/libxls/libxls)

- [`document\sheet\xls_showBOF`](../../docs/core_catalog/bindings/document.lm2#L105285)

  **Форма вызова [`xls_showBOF`](../../docs/core_catalog/bindings/document.lm2#L105285):**

  ```lm2
  document\sheet\libxls\xls_showBOF(input_bof)
  ```

  **Реализация C:** [xlstool.c:513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=ru#line-513)

  Источник: [xlstool.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Flibxls%2Fxlstool.h&lang=ru#line-57) · [Адаптер LMX: document.lm2:105281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105281)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.ru.md#method-capi_8a0df3afbdacee4a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Microsoft Excel](https://ru.wikipedia.org/wiki/Microsoft_Excel) · [Репозиторий: libxls](https://github.com/libxls/libxls)

- [`document\sheet\xls_showBookInfo`](../../docs/core_catalog/bindings/document.lm2#L105397)

  **Форма вызова [`xls_showBookInfo`](../../docs/core_catalog/bindings/document.lm2#L105397):**

  ```lm2
  document\sheet\libxls\xls_showBookInfo(input_pWB)
  ```

  **Реализация C:** [xlstool.c:482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=ru#line-482)

  Источник: [xlstool.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Flibxls%2Fxlstool.h&lang=ru#line-48) · [Адаптер LMX: document.lm2:105386](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105386)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.ru.md#method-capi_b918a3a435f86934).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Microsoft Excel](https://ru.wikipedia.org/wiki/Microsoft_Excel) · [Репозиторий: libxls](https://github.com/libxls/libxls)

- [`document\sheet\xls_showFont`](../../docs/core_catalog/bindings/document.lm2#L105331)

  **Форма вызова [`xls_showFont`](../../docs/core_catalog/bindings/document.lm2#L105331):**

  ```lm2
  document\sheet\libxls\xls_showFont(input_font)
  ```

  **Реализация C:** [xlstool.c:599](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=ru#line-599)

  Источник: [xlstool.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Flibxls%2Fxlstool.h&lang=ru#line-52) · [Адаптер LMX: document.lm2:105327](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105327)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.ru.md#method-capi_350c63804c7d8663).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Microsoft Excel](https://ru.wikipedia.org/wiki/Microsoft_Excel) · [Репозиторий: libxls](https://github.com/libxls/libxls)

- [`document\sheet\xls_showFormat`](../../docs/core_catalog/bindings/document.lm2#L105340)

  **Форма вызова [`xls_showFormat`](../../docs/core_catalog/bindings/document.lm2#L105340):**

  ```lm2
  document\sheet\libxls\xls_showFormat(input_format)
  ```

  **Реализация C:** [xlstool.c:627](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=ru#line-627)

  Источник: [xlstool.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Flibxls%2Fxlstool.h&lang=ru#line-54) · [Адаптер LMX: document.lm2:105336](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105336)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.ru.md#method-capi_61d28ee1b1af92fa).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Microsoft Excel](https://ru.wikipedia.org/wiki/Microsoft_Excel) · [Репозиторий: libxls](https://github.com/libxls/libxls)

- [`document\sheet\xls_showXF`](../../docs/core_catalog/bindings/document.lm2#L105294)

  **Форма вызова [`xls_showXF`](../../docs/core_catalog/bindings/document.lm2#L105294):**

  ```lm2
  document\sheet\libxls\xls_showXF(input_xf)
  ```

  **Реализация C:** [xlstool.c:633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=ru#line-633)

  Источник: [xlstool.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Flibxls%2Fxlstool.h&lang=ru#line-53) · [Адаптер LMX: document.lm2:105290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105290)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.ru.md#method-capi_dedeebe76c3fb80a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Microsoft Excel](https://ru.wikipedia.org/wiki/Microsoft_Excel) · [Репозиторий: libxls](https://github.com/libxls/libxls)

- [`document\sheet\xls_summaryInfo`](../../docs/core_catalog/bindings/document.lm2#L105382)

  http://poi.apache.org/hpsf/internals.html или Google "DocumentSummaryInformation and UserDefined Property Sets" и найдите хиты MSDN.

  **Форма вызова [`xls_summaryInfo`](../../docs/core_catalog/bindings/document.lm2#L105382):**

  ```lm2
  document\sheet\libxls\xls_summaryInfo(input_pWB)
  ```

  **Реализация C:** [xls.c:1762](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxls.c&lang=ru#line-1762)

  Источник: [xls.c:1757](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxls.c&lang=ru#line-1757) · [xls.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Fxls.h&lang=ru#line-89) · [Адаптер LMX: document.lm2:105374](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105374)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.ru.md#method-capi_530214781561285b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Microsoft Excel](https://ru.wikipedia.org/wiki/Microsoft_Excel) · [Репозиторий: libxls](https://github.com/libxls/libxls)

- [`document\sheet\xlsxioread_close`](../../docs/core_catalog/bindings/document.lm2#L106145)

  закрыть файл .xlsx

  **Форма вызова [`xlsxioread_close`](../../docs/core_catalog/bindings/document.lm2#L106145):**

  ```lm2
  document\sheet\xlsxio\xlsxioread_close(input_handle)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  са: xlsxioread_open()

  </details>

  **Реализация C:** [xlsxio_read.c:646](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=ru#line-646)

  Источник: [xlsxio_read.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=ru#line-120) · [Адаптер LMX: document.lm2:106139](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-106139) · [xlsxio_read.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=ru#line-124) · [Адаптер LMX: document.lm2:106139](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-106139)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.ru.md#method-capi_11a525c6caed3e82).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Office Open XML](https://ru.wikipedia.org/wiki/Office_Open_XML) · [Репозиторий: xlsxio](https://github.com/brechtsanders/xlsxio)

- [`document\sheet\xlsxioread_free`](../../docs/core_catalog/bindings/document.lm2#L106065)

  свободная memory, выделенная библиотекой

  **Форма вызова [`xlsxioread_free`](../../docs/core_catalog/bindings/document.lm2#L106065):**

  ```lm2
  document\sheet\xlsxio\xlsxioread_free(input_data)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  са: xlsxioread_sheet_next_cell()
  са: xlsxioread_sheet_next_cell_string()

  </details>

  **Реализация C:** [xlsxio_read.c:1650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=ru#line-1650)

  Источник: [xlsxio_read.h:315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=ru#line-315) · [Адаптер LMX: document.lm2:106059](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-106059) · [xlsxio_read.h:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=ru#line-320) · [Адаптер LMX: document.lm2:106059](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-106059)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.ru.md#method-capi_2eb5cd088f181547).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Office Open XML](https://ru.wikipedia.org/wiki/Office_Open_XML) · [Репозиторий: xlsxio](https://github.com/brechtsanders/xlsxio)

- [`document\sheet\xlsxioread_get_version`](../../docs/core_catalog/bindings/document.lm2#L106078)

  получить версию xlsxio_write

  **Форма вызова [`xlsxioread_get_version`](../../docs/core_catalog/bindings/document.lm2#L106078):**

  ```lm2
  document\sheet\xlsxio\xlsxioread_get_version(input_pmajor input_pminor input_pmicro)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  са: xlsxiowrite_get_version_string()

  </details>

  **Реализация C:** [xlsxio_read.c:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=ru#line-140)

  Источник: [xlsxio_read.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=ru#line-80) · [Адаптер LMX: document.lm2:106070](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-106070) · [xlsxio_read.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=ru#line-86) · [Адаптер LMX: document.lm2:106070](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-106070)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.ru.md#method-capi_0e69d1224d59f5f8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Office Open XML](https://ru.wikipedia.org/wiki/Office_Open_XML) · [Репозиторий: xlsxio](https://github.com/brechtsanders/xlsxio)

- [`document\sheet\xlsxioread_get_version_string`](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.md#method-capi_1c4ef32bf739d583)

  получить string версии xlsxio_write

  **Результат:** string версии

  **Форма вызова `xlsxioread_get_version_string`:** Объявление f() в C99 не задаёт требования к argument

  <details>
  <summary>Подробности из документации библиотеки</summary>

  са: xlsxiowrite_get_version()

  </details>

  **Реализация C:** [xlsxio_read.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=ru#line-150)

  Источник: [xlsxio_read.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=ru#line-88) · [Описание LMX: xlsxio_xlsxio.lmx:50](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fxlsxio_xlsxio.lmx&lang=ru#line-50) · [xlsxio_read.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=ru#line-92) · [Описание LMX: xlsxio_xlsxio.lmx:50](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fxlsxio_xlsxio.lmx&lang=ru#line-50)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.ru.md#method-capi_1c4ef32bf739d583).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Office Open XML](https://ru.wikipedia.org/wiki/Office_Open_XML) · [Репозиторий: xlsxio](https://github.com/brechtsanders/xlsxio)

- [`document\sheet\xlsxioread_open`](../../docs/core_catalog/bindings/document.lm2#L105819)

  открыть файл .xlsx

  **Результат:** прочитать handle object .xlsx или NULL при ошибке

  **Форма вызова [`xlsxioread_open`](../../docs/core_catalog/bindings/document.lm2#L105819):**

  ```lm2
  document\sheet\xlsxio\xlsxioread_open(input_filename)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  са: xlsxioread_close()

  </details>

  **Реализация C:** [xlsxio_read.c:379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=ru#line-379)

  Источник: [xlsxio_read.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=ru#line-97) · [Адаптер LMX: document.lm2:105812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105812) · [xlsxio_read.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=ru#line-102) · [Адаптер LMX: document.lm2:105812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105812)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.ru.md#method-capi_210bdec5f25235a8).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Office Open XML](https://ru.wikipedia.org/wiki/Office_Open_XML) · [Репозиторий: xlsxio](https://github.com/brechtsanders/xlsxio)

- [`document\sheet\xlsxioread_open_filehandle`](../../docs/core_catalog/bindings/document.lm2#L105831)

  открыть файл .xlsx

  **Результат:** прочитать handle object .xlsx или NULL при ошибке

  **Форма вызова [`xlsxioread_open_filehandle`](../../docs/core_catalog/bindings/document.lm2#L105831):**

  ```lm2
  document\sheet\xlsxio\xlsxioread_open_filehandle(input_filehandle)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  са: xlsxioread_close()

  </details>

  **Реализация C:** [xlsxio_read.c:464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=ru#line-464)

  Источник: [xlsxio_read.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=ru#line-104) · [Адаптер LMX: document.lm2:105824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105824) · [xlsxio_read.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=ru#line-109) · [Адаптер LMX: document.lm2:105824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105824)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.ru.md#method-capi_c8d6d5641837eaad).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Office Open XML](https://ru.wikipedia.org/wiki/Office_Open_XML) · [Репозиторий: xlsxio](https://github.com/brechtsanders/xlsxio)

- [`document\sheet\xlsxioread_open_memory`](../../docs/core_catalog/bindings/document.lm2#L105848)

  открыть .xlsx из buffer memory

  **Результат:** прочитать handle object .xlsx или NULL при ошибке

  **Форма вызова [`xlsxioread_open_memory`](../../docs/core_catalog/bindings/document.lm2#L105848):**

  ```lm2
  document\sheet\xlsxio\xlsxioread_open_memory(input_data input_datalen input_freedata)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  са: xlsxioread_close()

  </details>

  **Реализация C:** [xlsxio_read.c:605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=ru#line-605)

  Источник: [xlsxio_read.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=ru#line-111) · [Адаптер LMX: document.lm2:105836](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105836) · [xlsxio_read.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=ru#line-118) · [Адаптер LMX: document.lm2:105836](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105836)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.ru.md#method-capi_107dec41e596c56e).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Office Open XML](https://ru.wikipedia.org/wiki/Office_Open_XML) · [Репозиторий: xlsxio](https://github.com/brechtsanders/xlsxio)

- [`document\sheet\xlsxioread_process`](../../docs/core_catalog/bindings/document.lm2#L105886)

  обрабатывать все строки и столбцы листа в файле .xlsx

  **Результат:** ноль в случае успеха, ненулевое значение в случае ошибки

  **Форма вызова [`xlsxioread_process`](../../docs/core_catalog/bindings/document.lm2#L105886):**

  ```lm2
  document\sheet\xlsxio\xlsxioread_process(input_handle input_sheetname input_flags input_cell_callback input_row_callback input_callbackdata)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  са: xlsxioread_process_row_callback_fn
  са: xlsxioread_process_cell_callback_fn

  </details>

  **Реализация C:** [xlsxio_read.c:1321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=ru#line-1321)

  Источник: [xlsxio_read.h:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=ru#line-186) · [Адаптер LMX: document.lm2:105869](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105869) · [xlsxio_read.h:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=ru#line-197) · [Адаптер LMX: document.lm2:105869](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105869)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.ru.md#method-capi_849fdb384d78db55).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Office Open XML](https://ru.wikipedia.org/wiki/Office_Open_XML) · [Репозиторий: xlsxio](https://github.com/brechtsanders/xlsxio)

- [`document\sheet\xlsxiowrite_close`](../../docs/core_catalog/bindings/document.lm2#L106285)

  закрыть файл .xlsx

  **Результат:** ноль в случае успеха, ненулевое значение в случае ошибки

  **Форма вызова [`xlsxiowrite_close`](../../docs/core_catalog/bindings/document.lm2#L106285):**

  ```lm2
  document\sheet\xlsxio\xlsxiowrite_close(input_handle)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  са: xlsxiowrite_open()

  </details>

  **Реализация C:** [xlsxio_write.c:790](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_write.c&lang=ru#line-790)

  Источник: [xlsxio_write.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_write.h&lang=ru#line-90) · [Адаптер LMX: document.lm2:106278](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-106278) · [xlsxio_write.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_write.h&lang=ru#line-95) · [Адаптер LMX: document.lm2:106278](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-106278)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.ru.md#method-capi_c7dab37e1f0e013c).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Office Open XML](https://ru.wikipedia.org/wiki/Office_Open_XML) · [Репозиторий: xlsxio](https://github.com/brechtsanders/xlsxio)

- [`document\sheet\xlsxiowrite_get_version`](../../docs/core_catalog/bindings/document.lm2#L106086)

  получить версию xlsxio_write

  **Форма вызова [`xlsxiowrite_get_version`](../../docs/core_catalog/bindings/document.lm2#L106086):**

  ```lm2
  document\sheet\xlsxio\xlsxiowrite_get_version(input_pmajor input_pminor input_pmicro)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  #define CALCULATE_COLUMN_WIDTH(characters) ((double)characters + .75)

  са: xlsxiowrite_get_version_string()

  </details>

  **Реализация C:** [xlsxio_write.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_write.c&lang=ru#line-74)

  Источник: [xlsxio_write.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_write.c&lang=ru#line-70) · [xlsxio_write.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_write.h&lang=ru#line-65) · [Адаптер LMX: document.lm2:106070](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-106070)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.ru.md#method-capi_7532dd7e7737976d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Office Open XML](https://ru.wikipedia.org/wiki/Office_Open_XML) · [Репозиторий: xlsxio](https://github.com/brechtsanders/xlsxio)

- [`document\sheet\xlsxiowrite_get_version_string`](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.md#method-capi_17dde5691e77b755)

  получить string версии xlsxio_write

  **Результат:** string версии

  **Форма вызова `xlsxiowrite_get_version_string`:** Объявление f() в C99 не задаёт требования к argument

  <details>
  <summary>Подробности из документации библиотеки</summary>

  са: xlsxiowrite_get_version()

  </details>

  **Реализация C:** [xlsxio_write.c:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_write.c&lang=ru#line-84)

  Источник: [xlsxio_write.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_write.h&lang=ru#line-73) · [Описание LMX: xlsxio_xlsxio.lmx:80](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fxlsxio_xlsxio.lmx&lang=ru#line-80) · [xlsxio_write.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_write.h&lang=ru#line-77) · [Описание LMX: xlsxio_xlsxio.lmx:80](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fxlsxio_xlsxio.lmx&lang=ru#line-80)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.ru.md#method-capi_17dde5691e77b755).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Office Open XML](https://ru.wikipedia.org/wiki/Office_Open_XML) · [Репозиторий: xlsxio](https://github.com/brechtsanders/xlsxio)

- [`document\sheet\xlsxiowrite_open`](../../docs/core_catalog/bindings/document.lm2#L105808)

  создать и открыть файл .xlsx

  **Результат:** записать handle object .xlsx или NULL в случае ошибки

  **Форма вызова [`xlsxiowrite_open`](../../docs/core_catalog/bindings/document.lm2#L105808):**

  ```lm2
  document\sheet\xlsxio\xlsxiowrite_open(input_filename input_sheetname)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  са: xlsxiowrite_close()

  </details>

  **Реализация C:** [xlsxio_write.c:713](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_write.c&lang=ru#line-713)

  Источник: [xlsxio_write.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_write.h&lang=ru#line-82) · [Адаптер LMX: document.lm2:105800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105800) · [xlsxio_write.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_write.h&lang=ru#line-88) · [Адаптер LMX: document.lm2:105800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105800)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.ru.md#method-capi_1dadf87a7cf6a4cc).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Office Open XML](https://ru.wikipedia.org/wiki/Office_Open_XML) · [Репозиторий: xlsxio](https://github.com/brechtsanders/xlsxio)

[Все группы операторов](../operators.ru.md)
