# Электронные таблицы

Электронные таблицы — библиотеки libxls и XLSX I/O.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\sheet`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| libxls | [Справка](../../docs/core_catalog/bindings/knowledge_extra_libxls.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L105108) | Чтение книг XLS и интерпретация их форматирования и ячеек. |
| XLSX I/O | [Справка](../../docs/core_catalog/bindings/xlsxio_xlsxio.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L105695) | Чтение и запись таблиц XLSX по листам, строкам и ячейкам. |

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

- [`document\sheet\xls_cell`](../../docs/core_catalog/bindings/document.lm2#L105339)

  **Форма вызова [`xls_cell`](../../docs/core_catalog/bindings/document.lm2#L105339):**

  ```lm2
  document\sheet\libxls\xls_cell(input_pWS input_cellRow input_cellCol)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xls.c:1616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxls.c&lang=ru#line-1616)

  Источник: [xls.h:94](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/xls.h#L94)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.ru.md#method-capi_1f58092a9bb2c740).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Microsoft Excel](https://ru.wikipedia.org/wiki/Microsoft_Excel) · [Репозиторий: libxls](https://github.com/libxls/libxls)

- [`document\sheet\xls_getColor`](../../docs/core_catalog/bindings/document.lm2#L105201)

  **Форма вызова [`xls_getColor`](../../docs/core_catalog/bindings/document.lm2#L105201):**

  ```lm2
  document\sheet\libxls\xls_getColor(input_color input_def)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xlstool.c:465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=ru#line-465)

  Источник: [xlstool.h:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/libxls/xlstool.h#L46)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.ru.md#method-capi_ae34785fdcd44863).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Microsoft Excel](https://ru.wikipedia.org/wiki/Microsoft_Excel) · [Репозиторий: libxls](https://github.com/libxls/libxls)

- [`document\sheet\xls_getfcell`](../../docs/core_catalog/bindings/document.lm2#L105312)

  **Форма вызова [`xls_getfcell`](../../docs/core_catalog/bindings/document.lm2#L105312):**

  ```lm2
  document\sheet\libxls\xls_getfcell(input_pWB input_cell input_label)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xlstool.c:650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=ru#line-650)

  Источник: [xlstool.h:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/libxls/xlstool.h#L55)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.ru.md#method-capi_6cfd47a35de98340).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Microsoft Excel](https://ru.wikipedia.org/wiki/Microsoft_Excel) · [Репозиторий: libxls](https://github.com/libxls/libxls)

- [`document\sheet\xls_row`](../../docs/core_catalog/bindings/document.lm2#L105325)

  function полезности

  **Форма вызова [`xls_row`](../../docs/core_catalog/bindings/document.lm2#L105325):**

  ```lm2
  document\sheet\libxls\xls_row(input_pWS input_cellRow)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xls.c:1605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxls.c&lang=ru#line-1605)

  Источник: [xls.h:92](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/xls.h#L92) · [xls.h:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/xls.h#L93)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.ru.md#method-capi_57b635c37b2d674b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Microsoft Excel](https://ru.wikipedia.org/wiki/Microsoft_Excel) · [Репозиторий: libxls](https://github.com/libxls/libxls)

- [`document\sheet\xls_showCell`](../../docs/core_catalog/bindings/document.lm2#L105385)

  **Форма вызова [`xls_showCell`](../../docs/core_catalog/bindings/document.lm2#L105385):**

  ```lm2
  document\sheet\libxls\xls_showCell(input_cell)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xlstool.c:581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=ru#line-581)

  Источник: [xlstool.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/libxls/xlstool.h#L51)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.ru.md#method-capi_c7c4829f272a522e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Microsoft Excel](https://ru.wikipedia.org/wiki/Microsoft_Excel) · [Репозиторий: libxls](https://github.com/libxls/libxls)

- [`document\sheet\xls_showColinfo`](../../docs/core_catalog/bindings/document.lm2#L105394)

  **Форма вызова [`xls_showColinfo`](../../docs/core_catalog/bindings/document.lm2#L105394):**

  ```lm2
  document\sheet\libxls\xls_showColinfo(input_col)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xlstool.c:563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=ru#line-563)

  Источник: [xlstool.h:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/libxls/xlstool.h#L50)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.ru.md#method-capi_51680f100faddefa).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Microsoft Excel](https://ru.wikipedia.org/wiki/Microsoft_Excel) · [Репозиторий: libxls](https://github.com/libxls/libxls)

- [`document\sheet\xls_showROW`](../../docs/core_catalog/bindings/document.lm2#L105421)

  **Форма вызова [`xls_showROW`](../../docs/core_catalog/bindings/document.lm2#L105421):**

  ```lm2
  document\sheet\libxls\xls_showROW(input_row)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xlstool.c:551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=ru#line-551)

  Источник: [xlstool.h:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/libxls/xlstool.h#L49)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.ru.md#method-capi_b1c61a26b91b3cbd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Microsoft Excel](https://ru.wikipedia.org/wiki/Microsoft_Excel) · [Репозиторий: libxls](https://github.com/libxls/libxls)

- [`document\sheet\xlsxioread_sheet_last_column_index`](../../docs/core_catalog/bindings/document.lm2#L106210)

  получить index последнего прочитанного столбца из текущей строки на листе (возвращает 0, если столбец еще не был прочитан)

  **Форма вызова [`xlsxioread_sheet_last_column_index`](../../docs/core_catalog/bindings/document.lm2#L106210):**

  ```lm2
  document\sheet\xlsxio\xlsxioread_sheet_last_column_index(input_sheethandle)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xlsxio_read.c:1311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=ru#line-1311)

  Источник: [xlsxio_read.h:235](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L235) · [xlsxio_read.h:239](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L239)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.ru.md#method-capi_85ce5360743d7f46).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Office Open XML](https://ru.wikipedia.org/wiki/Office_Open_XML) · [Репозиторий: xlsxio](https://github.com/brechtsanders/xlsxio)

- [`document\sheet\xlsxioread_sheet_last_row_index`](../../docs/core_catalog/bindings/document.lm2#L106216)

  получить index последней строки, прочитанной из листа (возвращает 0, если строка еще не была прочитана)

  **Форма вызова [`xlsxioread_sheet_last_row_index`](../../docs/core_catalog/bindings/document.lm2#L106216):**

  ```lm2
  document\sheet\xlsxio\xlsxioread_sheet_last_row_index(input_sheethandle)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xlsxio_read.c:1306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=ru#line-1306)

  Источник: [xlsxio_read.h:229](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L229) · [xlsxio_read.h:233](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L233)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.ru.md#method-capi_cf1e0de7a69dedbd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Office Open XML](https://ru.wikipedia.org/wiki/Office_Open_XML) · [Репозиторий: xlsxio](https://github.com/brechtsanders/xlsxio)

- [`document\sheet\xlsxioread_sheet_next_cell`](../../docs/core_catalog/bindings/document.lm2#L106248)

  получить следующую ячейку из листа

  **Результат:** значение (вызывающий должен освободить результат с помощью xlsxioread_free()) или NULL, если в текущей строке больше нет доступных ячеек

  **Форма вызова [`xlsxioread_sheet_next_cell`](../../docs/core_catalog/bindings/document.lm2#L106248):**

  ```lm2
  document\sheet\xlsxio\xlsxioread_sheet_next_cell(input_sheethandle)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xlsxio_read.c:1525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=ru#line-1525)

  Источник: [xlsxio_read.h:270](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L270) · [xlsxio_read.h:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L276)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.ru.md#method-capi_c33f072b8320031d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Office Open XML](https://ru.wikipedia.org/wiki/Office_Open_XML) · [Репозиторий: xlsxio](https://github.com/brechtsanders/xlsxio)

- [`document\sheet\xlsxioread_sheet_next_cell_datetime`](../../docs/core_catalog/bindings/document.lm2#L105987)

  получить следующую ячейку из листа как данные даты и времени

  **Результат:** ненулевое значение, если в текущей строке была доступна новая ячейка

  **Форма вызова [`xlsxioread_sheet_next_cell_datetime`](../../docs/core_catalog/bindings/document.lm2#L105987):**

  ```lm2
  document\sheet\xlsxio\xlsxioread_sheet_next_cell_datetime(input_sheethandle input_pvalue)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xlsxio_read.c:1634](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=ru#line-1634)

  Источник: [xlsxio_read.h:306](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L306) · [xlsxio_read.h:313](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L313)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.ru.md#method-capi_78083f17b8e27f2e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Office Open XML](https://ru.wikipedia.org/wiki/Office_Open_XML) · [Репозиторий: xlsxio](https://github.com/brechtsanders/xlsxio)

- [`document\sheet\xlsxioread_sheet_next_cell_float`](../../docs/core_catalog/bindings/document.lm2#L105944)

  получить следующую ячейку из листа как значение с плавающей запятой

  **Результат:** ненулевое значение, если в текущей строке была доступна новая ячейка

  **Форма вызова [`xlsxioread_sheet_next_cell_float`](../../docs/core_catalog/bindings/document.lm2#L105944):**

  ```lm2
  document\sheet\xlsxio\xlsxioread_sheet_next_cell_float(input_sheethandle input_pvalue)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xlsxio_read.c:1623](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=ru#line-1623)

  Источник: [xlsxio_read.h:297](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L297) · [xlsxio_read.h:304](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L304)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.ru.md#method-capi_f6720120dacee81d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Office Open XML](https://ru.wikipedia.org/wiki/Office_Open_XML) · [Репозиторий: xlsxio](https://github.com/brechtsanders/xlsxio)

- [`document\sheet\xlsxioread_sheet_next_cell_int`](../../docs/core_catalog/bindings/document.lm2#L105958)

  получить следующую ячейку из листа как integer

  **Результат:** ненулевое значение, если в текущей строке была доступна новая ячейка

  **Форма вызова [`xlsxioread_sheet_next_cell_int`](../../docs/core_catalog/bindings/document.lm2#L105958):**

  ```lm2
  document\sheet\xlsxio\xlsxioread_sheet_next_cell_int(input_sheethandle input_pvalue)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xlsxio_read.c:1607](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=ru#line-1607)

  Источник: [xlsxio_read.h:288](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L288) · [xlsxio_read.h:295](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L295)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.ru.md#method-capi_c91a313c73523c8a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Office Open XML](https://ru.wikipedia.org/wiki/Office_Open_XML) · [Репозиторий: xlsxio](https://github.com/brechtsanders/xlsxio)

- [`document\sheet\xlsxioread_sheet_next_cell_string`](../../docs/core_catalog/bindings/document.lm2#L105973)

  получить следующую ячейку из листа в виде string

  **Результат:** ненулевое значение, если в текущей строке была доступна новая ячейка

  **Форма вызова [`xlsxioread_sheet_next_cell_string`](../../docs/core_catalog/bindings/document.lm2#L105973):**

  ```lm2
  document\sheet\xlsxio\xlsxioread_sheet_next_cell_string(input_sheethandle input_pvalue)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xlsxio_read.c:1595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=ru#line-1595)

  Источник: [xlsxio_read.h:278](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L278) · [xlsxio_read.h:286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L286)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.ru.md#method-capi_47be77d0787c74b8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Office Open XML](https://ru.wikipedia.org/wiki/Office_Open_XML) · [Репозиторий: xlsxio](https://github.com/brechtsanders/xlsxio)

- [`document\sheet\xlsxioread_sheet_next_row`](../../docs/core_catalog/bindings/document.lm2#L106200)

  получить следующую строку из листа (будет вызываться перед каждой строкой)

  **Результат:** ненулевое значение, если доступна новая строка

  **Форма вызова [`xlsxioread_sheet_next_row`](../../docs/core_catalog/bindings/document.lm2#L106200):**

  ```lm2
  document\sheet\xlsxio\xlsxioread_sheet_next_row(input_sheethandle)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xlsxio_read.c:1502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=ru#line-1502)

  Источник: [xlsxio_read.h:263](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L263) · [xlsxio_read.h:268](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L268)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.ru.md#method-capi_93109e54cdf2bc27).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Office Open XML](https://ru.wikipedia.org/wiki/Office_Open_XML) · [Репозиторий: xlsxio](https://github.com/brechtsanders/xlsxio)

- [`document\sheet\xlsxiowrite_add_cell_datetime`](../../docs/core_catalog/bindings/document.lm2#L106083)

  добавить ячейку с данными даты и времени

  **Форма вызова [`xlsxiowrite_add_cell_datetime`](../../docs/core_catalog/bindings/document.lm2#L106083):**

  ```lm2
  document\sheet\xlsxio\xlsxiowrite_add_cell_datetime(input_handle input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xlsxio_write.c:1054](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_write.c&lang=ru#line-1054)

  Источник: [xlsxio_write.h:147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_write.h#L147) · [xlsxio_write.h:152](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_write.h#L152)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.ru.md#method-capi_a4b155b0a97fc12b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Office Open XML](https://ru.wikipedia.org/wiki/Office_Open_XML) · [Репозиторий: xlsxio](https://github.com/brechtsanders/xlsxio)

- [`document\sheet\xlsxiowrite_add_cell_float`](../../docs/core_catalog/bindings/document.lm2#L106030)

  добавить ячейку с данными с плавающей запятой

  **Форма вызова [`xlsxiowrite_add_cell_float`](../../docs/core_catalog/bindings/document.lm2#L106030):**

  ```lm2
  document\sheet\xlsxio\xlsxiowrite_add_cell_float(input_handle input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xlsxio_write.c:1049](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_write.c&lang=ru#line-1049)

  Источник: [xlsxio_write.h:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_write.h#L140) · [xlsxio_write.h:145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_write.h#L145)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.ru.md#method-capi_a01ed746aff697cb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Office Open XML](https://ru.wikipedia.org/wiki/Office_Open_XML) · [Репозиторий: xlsxio](https://github.com/brechtsanders/xlsxio)

- [`document\sheet\xlsxiowrite_add_cell_int`](../../docs/core_catalog/bindings/document.lm2#L106043)

  добавить ячейку с integer данными

  **Форма вызова [`xlsxiowrite_add_cell_int`](../../docs/core_catalog/bindings/document.lm2#L106043):**

  ```lm2
  document\sheet\xlsxio\xlsxiowrite_add_cell_int(input_handle input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xlsxio_write.c:1044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_write.c&lang=ru#line-1044)

  Источник: [xlsxio_write.h:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_write.h#L133) · [xlsxio_write.h:138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_write.h#L138)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.ru.md#method-capi_941cc99e6c74759c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Office Open XML](https://ru.wikipedia.org/wiki/Office_Open_XML) · [Репозиторий: xlsxio](https://github.com/brechtsanders/xlsxio)

- [`document\sheet\xlsxiowrite_add_cell_string`](../../docs/core_catalog/bindings/document.lm2#L106000)

  добавить ячейку со строковыми данными

  **Форма вызова [`xlsxiowrite_add_cell_string`](../../docs/core_catalog/bindings/document.lm2#L106000):**

  ```lm2
  document\sheet\xlsxio\xlsxiowrite_add_cell_string(input_handle input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xlsxio_write.c:1032](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_write.c&lang=ru#line-1032)

  Источник: [xlsxio_write.h:126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_write.h#L126) · [xlsxio_write.h:131](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_write.h#L131)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.ru.md#method-capi_b8cc93078719cbc4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Office Open XML](https://ru.wikipedia.org/wiki/Office_Open_XML) · [Репозиторий: xlsxio](https://github.com/brechtsanders/xlsxio)

- [`document\sheet\xlsxiowrite_add_column`](../../docs/core_catalog/bindings/document.lm2#L106017)

  добавить ячейку столбца

  **Форма вызова [`xlsxiowrite_add_column`](../../docs/core_catalog/bindings/document.lm2#L106017):**

  ```lm2
  document\sheet\xlsxio\xlsxiowrite_add_column(input_handle input_name input_width)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xlsxio_write.c:1015](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_write.c&lang=ru#line-1015)

  Источник: [xlsxio_write.h:114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_write.h#L114) · [xlsxio_write.h:124](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_write.h#L124)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.ru.md#method-capi_ab90d0aeee5f2d07).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Office Open XML](https://ru.wikipedia.org/wiki/Office_Open_XML) · [Репозиторий: xlsxio](https://github.com/brechtsanders/xlsxio)

- [`document\sheet\xlsxiowrite_next_row`](../../docs/core_catalog/bindings/document.lm2#L106312)

  отметить конец строки (следующая ячейка начнется с новой строки)

  **Форма вызова [`xlsxiowrite_next_row`](../../docs/core_catalog/bindings/document.lm2#L106312):**

  ```lm2
  document\sheet\xlsxio\xlsxiowrite_next_row(input_handle)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xlsxio_write.c:1071](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_write.c&lang=ru#line-1071)

  Источник: [xlsxio_write.c:1059](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/lib/xlsxio_write.c#L1059) · [xlsxio_write.h:154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_write.h#L154)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.ru.md#method-capi_08dda6b982f5c8e4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Office Open XML](https://ru.wikipedia.org/wiki/Office_Open_XML) · [Репозиторий: xlsxio](https://github.com/brechtsanders/xlsxio)

- [`document\sheet\xlsxiowrite_set_detection_rows`](../../docs/core_catalog/bindings/document.lm2#L106070)

  укажите, сколько начальных строк будет буферизовано в memory, чтобы определить ширину столбцов

  **Форма вызова [`xlsxiowrite_set_detection_rows`](../../docs/core_catalog/bindings/document.lm2#L106070):**

  ```lm2
  document\sheet\xlsxio\xlsxiowrite_set_detection_rows(input_handle input_rows)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xlsxio_write.c:998](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_write.c&lang=ru#line-998)

  Источник: [xlsxio_write.h:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_write.h#L97) · [xlsxio_write.h:104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_write.h#L104)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.ru.md#method-capi_9607109599d02be9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Office Open XML](https://ru.wikipedia.org/wiki/Office_Open_XML) · [Репозиторий: xlsxio](https://github.com/brechtsanders/xlsxio)

- [`document\sheet\xlsxiowrite_set_row_height`](../../docs/core_catalog/bindings/document.lm2#L106057)

  укажите высоту строки, которая будет использоваться для текущей и следующей строк

  **Форма вызова [`xlsxiowrite_set_row_height`](../../docs/core_catalog/bindings/document.lm2#L106057):**

  ```lm2
  document\sheet\xlsxio\xlsxiowrite_set_row_height(input_handle input_height)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xlsxio_write.c:1010](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_write.c&lang=ru#line-1010)

  Источник: [xlsxio_write.h:106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_write.h#L106) · [xlsxio_write.h:112](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_write.h#L112)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.ru.md#method-capi_4157a6593ace0f67).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Office Open XML](https://ru.wikipedia.org/wiki/Office_Open_XML) · [Репозиторий: xlsxio](https://github.com/brechtsanders/xlsxio)

<a id="example-capi_ae34785fdcd44863"></a>
### Шаблон вызова: `document\sheet\xls_getColor`

Преобразование индекса палитры 8 в чёрный RGB со значением 0.

Для этого вызова вызывающий код подготавливает значения DATA, описанные ниже. Шаблон использует уже созданные нативные ресурсы и буферы; их время жизни охватывает вызов.

```lm2
Examples:
    usage:
        document\sheet\libxls\const_WORD: color
        document\sheet\libxls\WORD: def
        return: document\sheet\libxls\DWORD
        run:
            return: document\sheet\xls_getColor(color def)
```

Нативные входы этого примера:

| Аргумент | Значение и смысл |
| --- | --- |
| `color` | `8` — BIFF palette index of black in this retained default table. |
| `def` | `0` — Valid fallback table slot, unused for this index. |

Проверка ожидает нативный результат: `0`.

[Пример LMX](../../docs/core_catalog/bindings/knowledge_extra_libxls.help.lm2#L52) · [Проверка LMX](../../docs/core_catalog/bindings/knowledge_extra_libxls.help.lm2#L66)

Статус исполнения проверок: `NOT_RUN`.

<a id="example-capi_85ce5360743d7f46"></a>
### Шаблон вызова: `document\sheet\xlsxioread_sheet_last_column_index`

Чтение присутствующих ячеек A1 и B1 первой строки небольшой книги и получение текущего столбца 2.

Для этого вызова вызывающий код подготавливает значения DATA, описанные ниже. Шаблон использует уже созданные нативные ресурсы и буферы; их время жизни охватывает вызов.

```lm2
Examples:
    usage:
        document\sheet\xlsxio\xlsxioreadersheet: sheethandle
        return: document\sheet\xlsxio\DLL_EXPORT_XLSXIO_size_t
        run:
            return: document\sheet\xlsxioread_sheet_last_column_index(sheethandle)
```

Нативные входы этого примера:

| Аргумент | Значение и смысл |
| --- | --- |
| `sheethandle` | A live xlsxioreadersheet opened with flags=0 on a fixture workbook whose first row contains A1=7 and B1=LMX, after a successful next-row operation and two successful next-cell reads. |

Условия этого примера:

- The fixture checks the reader, sheet and cell-read results before this accessor. Both cells are present, so no padding or skip-extra-cell behavior is involved.
- Use the retained MiniZip/Expat stack and matching XLSXIO character profile.
- The fixture frees returned cell strings with xlsxioread_free, keeps the sheet and reader open through the query, then closes the sheet before its reader.

Проверка ожидает нативный результат: `2`.

[Пример LMX](../../docs/core_catalog/bindings/xlsxio_xlsxio.help.lm2#L49) · [Проверка LMX](../../docs/core_catalog/bindings/xlsxio_xlsxio.help.lm2#L62)

Статус исполнения проверок: `NOT_RUN`.

<a id="purpose-sheets"></a>
## Листы и книги

Книга содержит листы, которые можно перечислить и открыть по имени. Потоковое чтение продвигается по строкам и ячейкам; лист закрывают до освобождения владеющей книги.

| Аргументы | Назначение и использование |
| --- | --- |
| `handle`, `sheethandle`, `sheetlisthandle`, `pWB`, `pWS`, `sheetname` | Открытая книга, лист или список листов; имя выбирает лист/файл. Каждый дескриптор используется с операциями своей библиотеки. |
| `callback`, `callbackdata`, `flags` | Callbacks строк/ячеек с пользовательским состоянием, источник в памяти и его длина/кодировка. OutError принимает ошибку открытия/разбора, freedata выбирает владение буфером. |

- [`document\sheet\xls_getWorkSheet`](../../docs/core_catalog/bindings/document.lm2#L105298)

  **Форма вызова [`xls_getWorkSheet`](../../docs/core_catalog/bindings/document.lm2#L105298):**

  ```lm2
  document\sheet\libxls\xls_getWorkSheet(input_pWB input_num)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xls.c:1445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxls.c&lang=ru#line-1445)

  Источник: [xls.h:86](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/xls.h#L86)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.ru.md#method-capi_ebc55cf8cb3dc39b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Microsoft Excel](https://ru.wikipedia.org/wiki/Microsoft_Excel) · [Репозиторий: libxls](https://github.com/libxls/libxls)

- [`document\sheet\xls_parseWorkSheet`](../../docs/core_catalog/bindings/document.lm2#L105491)

  **Форма вызова [`xls_parseWorkSheet`](../../docs/core_catalog/bindings/document.lm2#L105491):**

  ```lm2
  document\sheet\libxls\xls_parseWorkSheet(input_pWS)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xls.c:1268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxls.c&lang=ru#line-1268)

  Источник: [xls.h:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/xls.h#L73)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.ru.md#method-capi_3dc46c6009dda7cf).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Microsoft Excel](https://ru.wikipedia.org/wiki/Microsoft_Excel) · [Репозиторий: libxls](https://github.com/libxls/libxls)

- [`document\sheet\xlsxioread_list_sheets`](../../docs/core_catalog/bindings/document.lm2#L105930)

  список листов в файле .xlsx

  **Форма вызова [`xlsxioread_list_sheets`](../../docs/core_catalog/bindings/document.lm2#L105930):**

  ```lm2
  document\sheet\xlsxio\xlsxioread_list_sheets(input_handle input_callback input_callbackdata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xlsxio_read.c:804](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=ru#line-804)

  Источник: [xlsxio_read.c:803](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/lib/xlsxio_read.c#L803) · [xlsxio_read.h:136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L136)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.ru.md#method-capi_e87ef7dcf5091c48).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Office Open XML](https://ru.wikipedia.org/wiki/Office_Open_XML) · [Репозиторий: xlsxio](https://github.com/brechtsanders/xlsxio)

- [`document\sheet\xlsxioread_sheet_close`](../../docs/core_catalog/bindings/document.lm2#L106236)

  закрыть лист

  **Форма вызова [`xlsxioread_sheet_close`](../../docs/core_catalog/bindings/document.lm2#L106236):**

  ```lm2
  document\sheet\xlsxio\xlsxioread_sheet_close(input_sheethandle)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xlsxio_read.c:1486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=ru#line-1486)

  Источник: [xlsxio_read.h:257](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L257) · [xlsxio_read.h:261](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L261)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.ru.md#method-capi_d8589d412f9b74a6).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Office Open XML](https://ru.wikipedia.org/wiki/Office_Open_XML) · [Репозиторий: xlsxio](https://github.com/brechtsanders/xlsxio)

- [`document\sheet\xlsxioread_sheet_flags`](../../docs/core_catalog/bindings/document.lm2#L106226)

  получить flag, используемые для открытия рабочего листа

  **Форма вызова [`xlsxioread_sheet_flags`](../../docs/core_catalog/bindings/document.lm2#L106226):**

  ```lm2
  document\sheet\xlsxio\xlsxioread_sheet_flags(input_sheethandle)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xlsxio_read.c:1316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=ru#line-1316)

  Источник: [xlsxio_read.h:241](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L241) · [xlsxio_read.h:245](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L245)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.ru.md#method-capi_df3a4842457b8333).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Office Open XML](https://ru.wikipedia.org/wiki/Office_Open_XML) · [Репозиторий: xlsxio](https://github.com/brechtsanders/xlsxio)

- [`document\sheet\xlsxioread_sheet_open`](../../docs/core_catalog/bindings/document.lm2#L105893)

  открыть рабочий лист

  **Результат:** прочитать handle object рабочего листа или NULL в случае ошибки

  **Форма вызова [`xlsxioread_sheet_open`](../../docs/core_catalog/bindings/document.lm2#L105893):**

  ```lm2
  document\sheet\xlsxio\xlsxioread_sheet_open(input_handle input_sheetname input_flags)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xlsxio_read.c:1471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=ru#line-1471)

  Источник: [xlsxio_read.h:247](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L247) · [xlsxio_read.h:255](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L255)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.ru.md#method-capi_dba8273eb57c1e31).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Office Open XML](https://ru.wikipedia.org/wiki/Office_Open_XML) · [Репозиторий: xlsxio](https://github.com/brechtsanders/xlsxio)

- [`document\sheet\xlsxioread_sheetlist_close`](../../docs/core_catalog/bindings/document.lm2#L106269)

  закрыть лист

  **Форма вызова [`xlsxioread_sheetlist_close`](../../docs/core_catalog/bindings/document.lm2#L106269):**

  ```lm2
  document\sheet\xlsxio\xlsxioread_sheetlist_close(input_sheetlisthandle)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xlsxio_read.c:1439](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=ru#line-1439)

  Источник: [xlsxio_read.h:211](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L211) · [xlsxio_read.h:215](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L215)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.ru.md#method-capi_9d6dda828b04ad51).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Office Open XML](https://ru.wikipedia.org/wiki/Office_Open_XML) · [Репозиторий: xlsxio](https://github.com/brechtsanders/xlsxio)

- [`document\sheet\xlsxioread_sheetlist_next`](../../docs/core_catalog/bindings/document.lm2#L106280)

  получить имя следующего листа

  **Результат:** имя рабочего листа или NULL, если рабочих листов больше нет

  **Форма вызова [`xlsxioread_sheetlist_next`](../../docs/core_catalog/bindings/document.lm2#L106280):**

  ```lm2
  document\sheet\xlsxio\xlsxioread_sheetlist_next(input_sheetlisthandle)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xlsxio_read.c:1456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=ru#line-1456)

  Источник: [xlsxio_read.h:217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L217) · [xlsxio_read.h:222](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L222)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.ru.md#method-capi_a10b1e417d45444b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Office Open XML](https://ru.wikipedia.org/wiki/Office_Open_XML) · [Репозиторий: xlsxio](https://github.com/brechtsanders/xlsxio)

- [`document\sheet\xlsxioread_sheetlist_open`](../../docs/core_catalog/bindings/document.lm2#L106178)

  открыть список имен рабочих листов

  **Форма вызова [`xlsxioread_sheetlist_open`](../../docs/core_catalog/bindings/document.lm2#L106178):**

  ```lm2
  document\sheet\xlsxio\xlsxioread_sheetlist_open(input_handle)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xlsxio_read.c:1408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=ru#line-1408)

  Источник: [xlsxio_read.h:204](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L204) · [xlsxio_read.h:209](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L209)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.ru.md#method-capi_18754a1dc848a110).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Office Open XML](https://ru.wikipedia.org/wiki/Office_Open_XML) · [Репозиторий: xlsxio](https://github.com/brechtsanders/xlsxio)

<a id="purpose-files"></a>
## Чтение, запись и параметры

Открытие книги создаёт контекст чтения или записи. XLS и XLSX используют разные библиотеки; текстовые помощники преобразуют кодировки ячеек и имена в нужное представление.

| Аргументы | Назначение и использование |
| --- | --- |
| `pWB`, `handle`, `sheetname`, `filename`, `pWS`, `filehandle` | Открытая книга, лист или список листов; имя выбирает лист/файл. Каждый дескриптор используется с операциями своей библиотеки. |
| `len`, `data`, `charset`, `outError`, `callbackdata`, `cell_callback`, `row_callback`, `handler` | Callbacks строк/ячеек с пользовательским состоянием, источник в памяти и его длина/кодировка. OutError принимает ошибку открытия/разбора, freedata выбирает владение буфером. |

- [`document\sheet\codepage_decode`](../../docs/core_catalog/bindings/document.lm2#L105262)

  Преобразуйте string BIFF5 или сжатую string BIFF8 в кодировку, необходимую для книги. Возвращает string, завершающуюся NUL.

  **Форма вызова [`codepage_decode`](../../docs/core_catalog/bindings/document.lm2#L105262):**

  ```lm2
  document\sheet\libxls\codepage_decode(input_s input_len input_pWB)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xlstool.c:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=ru#line-327)

  Источник: [xlstool.c:325](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/src/xlstool.c#L325) · [xlstool.h:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/libxls/xlstool.h#L42)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.ru.md#method-capi_f91225f3e3679465).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Microsoft Excel](https://ru.wikipedia.org/wiki/Microsoft_Excel) · [Репозиторий: libxls](https://github.com/libxls/libxls)

- [`document\sheet\get_string`](../../docs/core_catalog/bindings/document.lm2#L105246)

  Чтение и декодирование string

  **Форма вызова [`get_string`](../../docs/core_catalog/bindings/document.lm2#L105246):**

  ```lm2
  document\sheet\libxls\get_string(input_s input_len input_is2 input_pWB)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xlstool.c:392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=ru#line-392)

  Источник: [xlstool.c:391](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/src/xlstool.c#L391) · [xlstool.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/libxls/xlstool.h#L45)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.ru.md#method-capi_4d6e3214891075f1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Microsoft Excel](https://ru.wikipedia.org/wiki/Microsoft_Excel) · [Репозиторий: libxls](https://github.com/libxls/libxls)

- [`document\sheet\transcode_utf16_to_utf8`](../../docs/core_catalog/bindings/document.lm2#L105229)

  Преобразование string Юникода в UTF-8

  **Форма вызова [`transcode_utf16_to_utf8`](../../docs/core_catalog/bindings/document.lm2#L105229):**

  ```lm2
  document\sheet\libxls\transcode_utf16_to_utf8(input_s input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xlstool.c:353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=ru#line-353)

  Источник: [xlstool.c:352](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/src/xlstool.c#L352) · [xlstool.h:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/libxls/xlstool.h#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.ru.md#method-capi_01b131cd2962fa7a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Microsoft Excel](https://ru.wikipedia.org/wiki/Microsoft_Excel) · [Репозиторий: libxls](https://github.com/libxls/libxls)

- [`document\sheet\unicode_decode`](../../docs/core_catalog/bindings/document.lm2#L105270)

  Преобразование string Юникода в кодировку, необходимую для книги.

  **Форма вызова [`unicode_decode`](../../docs/core_catalog/bindings/document.lm2#L105270):**

  ```lm2
  document\sheet\libxls\unicode_decode(input_s input_len input_pWB)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xlstool.c:361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=ru#line-361)

  Источник: [xlstool.c:360](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/src/xlstool.c#L360) · [xlstool.h:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/libxls/xlstool.h#L43)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.ru.md#method-capi_be2c6a85a71d6ef9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Microsoft Excel](https://ru.wikipedia.org/wiki/Microsoft_Excel) · [Репозиторий: libxls](https://github.com/libxls/libxls)

- [`document\sheet\verbose`](../../docs/core_catalog/bindings/document.lm2#L105376)

  Отображение string в режиме отладки

  **Форма вызова [`verbose`](../../docs/core_catalog/bindings/document.lm2#L105376):**

  ```lm2
  document\sheet\libxls\verbose(input_str)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xlstool.c:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=ru#line-141)

  Источник: [xlstool.c:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/src/xlstool.c#L140) · [xlstool.h:40](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/libxls/xlstool.h#L40)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.ru.md#method-capi_7c4fafdf5f185b00).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Microsoft Excel](https://ru.wikipedia.org/wiki/Microsoft_Excel) · [Репозиторий: libxls](https://github.com/libxls/libxls)

- [`document\sheet\xls`](../../docs/core_catalog/bindings/document.lm2#L105189)

  **Форма вызова [`xls`](../../docs/core_catalog/bindings/document.lm2#L105189):**

  ```lm2
  document\sheet\libxls\xls(input_debug)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xls.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxls.c&lang=ru#line-121)

  Источник: [xls.h:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/xls.h#L69)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.ru.md#method-capi_98e5bc973eafaddd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Microsoft Excel](https://ru.wikipedia.org/wiki/Microsoft_Excel) · [Репозиторий: libxls](https://github.com/libxls/libxls)

- [`document\sheet\xls_close_WB`](../../docs/core_catalog/bindings/document.lm2#L105459)

  **Форма вызова [`xls_close_WB`](../../docs/core_catalog/bindings/document.lm2#L105459):**

  ```lm2
  document\sheet\libxls\xls_close_WB(input_pWB)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xls.c:1629](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxls.c&lang=ru#line-1629)

  Источник: [xls.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/xls.h#L80)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.ru.md#method-capi_d67d553341954d94).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Microsoft Excel](https://ru.wikipedia.org/wiki/Microsoft_Excel) · [Репозиторий: libxls](https://github.com/libxls/libxls)

- [`document\sheet\xls_close_WS`](../../docs/core_catalog/bindings/document.lm2#L105482)

  **Форма вызова [`xls_close_WS`](../../docs/core_catalog/bindings/document.lm2#L105482):**

  ```lm2
  document\sheet\libxls\xls_close_WS(input_pWS)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xls.c:1708](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxls.c&lang=ru#line-1708)

  Источник: [xls.h:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/xls.h#L87)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.ru.md#method-capi_1821ddb66162cc4a).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Microsoft Excel](https://ru.wikipedia.org/wiki/Microsoft_Excel) · [Репозиторий: libxls](https://github.com/libxls/libxls)

- [`document\sheet\xls_close_summaryInfo`](../../docs/core_catalog/bindings/document.lm2#L105430)

  **Форма вызова [`xls_close_summaryInfo`](../../docs/core_catalog/bindings/document.lm2#L105430):**

  ```lm2
  document\sheet\libxls\xls_close_summaryInfo(input_pSI)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xls.c:1775](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxls.c&lang=ru#line-1775)

  Источник: [xls.h:90](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/xls.h#L90)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.ru.md#method-capi_bea9aa3ea4ae67f0).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Microsoft Excel](https://ru.wikipedia.org/wiki/Microsoft_Excel) · [Репозиторий: libxls](https://github.com/libxls/libxls)

- [`document\sheet\xls_getCSS`](../../docs/core_catalog/bindings/document.lm2#L105440)

  **Форма вызова [`xls_getCSS`](../../docs/core_catalog/bindings/document.lm2#L105440):**

  ```lm2
  document\sheet\libxls\xls_getCSS(input_pWB)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xlstool.c:737](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=ru#line-737)

  Источник: [xlstool.h:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/libxls/xlstool.h#L56)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.ru.md#method-capi_d84bf9d1ce5965e3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Microsoft Excel](https://ru.wikipedia.org/wiki/Microsoft_Excel) · [Репозиторий: libxls](https://github.com/libxls/libxls)

- [`document\sheet\xls_getError`](../../docs/core_catalog/bindings/document.lm2#L105611)

  **Форма вызова [`xls_getError`](../../docs/core_catalog/bindings/document.lm2#L105611):**

  ```lm2
  document\sheet\libxls\xls_getError(input_code)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xls.c:1738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxls.c&lang=ru#line-1738)

  Источник: [xls.h:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/xls.h#L67)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.ru.md#method-capi_2cacd2a0f64e557d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Microsoft Excel](https://ru.wikipedia.org/wiki/Microsoft_Excel) · [Репозиторий: libxls](https://github.com/libxls/libxls)

- [`document\sheet\xls_getVersion`](../../docs/core_catalog/bindings/document.lm2#L105348)

  **Форма вызова [`xls_getVersion`](../../docs/core_catalog/bindings/document.lm2#L105348):**

  ```lm2
  document\sheet\libxls\xls_getVersion()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [xls.c:1733](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxls.c&lang=ru#line-1733)

  Источник: [xls.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/xls.h#L66)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.ru.md#method-capi_30011475b41714eb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Microsoft Excel](https://ru.wikipedia.org/wiki/Microsoft_Excel) · [Репозиторий: libxls](https://github.com/libxls/libxls)

- [`document\sheet\xls_open`](../../docs/core_catalog/bindings/document.lm2#L105179)

  Исторический API

  **Форма вызова [`xls_open`](../../docs/core_catalog/bindings/document.lm2#L105179):**

  ```lm2
  document\sheet\libxls\xls_open(input_file input_charset)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xls.c:1574](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxls.c&lang=ru#line-1574)

  Источник: [xls.h:82](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/xls.h#L82) · [xls.h:83](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/xls.h#L83)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.ru.md#method-capi_522df0bb30c79432).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Microsoft Excel](https://ru.wikipedia.org/wiki/Microsoft_Excel) · [Репозиторий: libxls](https://github.com/libxls/libxls)

- [`document\sheet\xls_open_buffer`](../../docs/core_catalog/bindings/document.lm2#L105286)

  **Форма вызова [`xls_open_buffer`](../../docs/core_catalog/bindings/document.lm2#L105286):**

  ```lm2
  document\sheet\libxls\xls_open_buffer(input_data input_data_len input_charset input_outError)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xls.c:1592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxls.c&lang=ru#line-1592)

  Источник: [xls.h:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/xls.h#L78)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.ru.md#method-capi_fd9de24b3fa4b246).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Microsoft Excel](https://ru.wikipedia.org/wiki/Microsoft_Excel) · [Репозиторий: libxls](https://github.com/libxls/libxls)

- [`document\sheet\xls_open_file`](../../docs/core_catalog/bindings/document.lm2#L105216)

  Предпочитаемая кодировка API — преобразуйте 16-битные string в электронной таблице в эту битовую кодировку 8 (UTF-8 по умолчанию).

  **Форма вызова [`xls_open_file`](../../docs/core_catalog/bindings/document.lm2#L105216):**

  ```lm2
  document\sheet\libxls\xls_open_file(input_file input_charset input_outError)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xls.c:1579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxls.c&lang=ru#line-1579)

  Источник: [xls.h:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/xls.h#L75) · [xls.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/xls.h#L77)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.ru.md#method-capi_c3173d4f986fb965).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Microsoft Excel](https://ru.wikipedia.org/wiki/Microsoft_Excel) · [Репозиторий: libxls](https://github.com/libxls/libxls)

- [`document\sheet\xls_parseWorkBook`](../../docs/core_catalog/bindings/document.lm2#L105473)

  **Форма вызова [`xls_parseWorkBook`](../../docs/core_catalog/bindings/document.lm2#L105473):**

  ```lm2
  document\sheet\libxls\xls_parseWorkBook(input_pWB)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xls.c:863](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxls.c&lang=ru#line-863)

  Источник: [xls.h:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/xls.h#L72)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.ru.md#method-capi_cb8934b986ec8584).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Microsoft Excel](https://ru.wikipedia.org/wiki/Microsoft_Excel) · [Репозиторий: libxls](https://github.com/libxls/libxls)

- [`document\sheet\xls_set_formula_hander`](../../docs/core_catalog/bindings/document.lm2#L105630)

  **Форма вызова [`xls_set_formula_hander`](../../docs/core_catalog/bindings/document.lm2#L105630):**

  ```lm2
  document\sheet\libxls\xls_set_formula_hander(input_handler)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xls.c:1912](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxls.c&lang=ru#line-1912)

  Источник: [xls.h:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/xls.h#L70)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.ru.md#method-capi_4a03f59f5356a653).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Microsoft Excel](https://ru.wikipedia.org/wiki/Microsoft_Excel) · [Репозиторий: libxls](https://github.com/libxls/libxls)

- [`document\sheet\xls_showBOF`](../../docs/core_catalog/bindings/document.lm2#L105357)

  **Форма вызова [`xls_showBOF`](../../docs/core_catalog/bindings/document.lm2#L105357):**

  ```lm2
  document\sheet\libxls\xls_showBOF(input_bof)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xlstool.c:513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=ru#line-513)

  Источник: [xlstool.h:57](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/libxls/xlstool.h#L57)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.ru.md#method-capi_8a0df3afbdacee4a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Microsoft Excel](https://ru.wikipedia.org/wiki/Microsoft_Excel) · [Репозиторий: libxls](https://github.com/libxls/libxls)

- [`document\sheet\xls_showBookInfo`](../../docs/core_catalog/bindings/document.lm2#L105464)

  **Форма вызова [`xls_showBookInfo`](../../docs/core_catalog/bindings/document.lm2#L105464):**

  ```lm2
  document\sheet\libxls\xls_showBookInfo(input_pWB)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xlstool.c:482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=ru#line-482)

  Источник: [xlstool.h:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/libxls/xlstool.h#L48)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.ru.md#method-capi_b918a3a435f86934).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Microsoft Excel](https://ru.wikipedia.org/wiki/Microsoft_Excel) · [Репозиторий: libxls](https://github.com/libxls/libxls)

- [`document\sheet\xls_showFont`](../../docs/core_catalog/bindings/document.lm2#L105403)

  **Форма вызова [`xls_showFont`](../../docs/core_catalog/bindings/document.lm2#L105403):**

  ```lm2
  document\sheet\libxls\xls_showFont(input_font)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xlstool.c:599](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=ru#line-599)

  Источник: [xlstool.h:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/libxls/xlstool.h#L52)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.ru.md#method-capi_350c63804c7d8663).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Microsoft Excel](https://ru.wikipedia.org/wiki/Microsoft_Excel) · [Репозиторий: libxls](https://github.com/libxls/libxls)

- [`document\sheet\xls_showFormat`](../../docs/core_catalog/bindings/document.lm2#L105412)

  **Форма вызова [`xls_showFormat`](../../docs/core_catalog/bindings/document.lm2#L105412):**

  ```lm2
  document\sheet\libxls\xls_showFormat(input_format)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xlstool.c:627](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=ru#line-627)

  Источник: [xlstool.h:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/libxls/xlstool.h#L54)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.ru.md#method-capi_61d28ee1b1af92fa).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Microsoft Excel](https://ru.wikipedia.org/wiki/Microsoft_Excel) · [Репозиторий: libxls](https://github.com/libxls/libxls)

- [`document\sheet\xls_showXF`](../../docs/core_catalog/bindings/document.lm2#L105366)

  **Форма вызова [`xls_showXF`](../../docs/core_catalog/bindings/document.lm2#L105366):**

  ```lm2
  document\sheet\libxls\xls_showXF(input_xf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xlstool.c:633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=ru#line-633)

  Источник: [xlstool.h:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/libxls/xlstool.h#L53)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.ru.md#method-capi_dedeebe76c3fb80a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Microsoft Excel](https://ru.wikipedia.org/wiki/Microsoft_Excel) · [Репозиторий: libxls](https://github.com/libxls/libxls)

- [`document\sheet\xls_summaryInfo`](../../docs/core_catalog/bindings/document.lm2#L105451)

  http://poi.apache.org/hpsf/internals.html или Google "DocumentSummaryInformation and UserDefined Property Sets" и найдите хиты MSDN.

  **Форма вызова [`xls_summaryInfo`](../../docs/core_catalog/bindings/document.lm2#L105451):**

  ```lm2
  document\sheet\libxls\xls_summaryInfo(input_pWB)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xls.c:1762](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxls.c&lang=ru#line-1762)

  Источник: [xls.c:1757](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/src/xls.c#L1757) · [xls.h:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/xls.h#L89)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libxls.ru.md#method-capi_530214781561285b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Microsoft Excel](https://ru.wikipedia.org/wiki/Microsoft_Excel) · [Репозиторий: libxls](https://github.com/libxls/libxls)

- [`document\sheet\xlsxioread_close`](../../docs/core_catalog/bindings/document.lm2#L106168)

  закрыть файл .xlsx

  **Форма вызова [`xlsxioread_close`](../../docs/core_catalog/bindings/document.lm2#L106168):**

  ```lm2
  document\sheet\xlsxio\xlsxioread_close(input_handle)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xlsxio_read.c:646](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=ru#line-646)

  Источник: [xlsxio_read.h:120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L120) · [xlsxio_read.h:124](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L124)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.ru.md#method-capi_11a525c6caed3e82).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Office Open XML](https://ru.wikipedia.org/wiki/Office_Open_XML) · [Репозиторий: xlsxio](https://github.com/brechtsanders/xlsxio)

- [`document\sheet\xlsxioread_free`](../../docs/core_catalog/bindings/document.lm2#L106094)

  свободная memory, выделенная библиотекой

  **Форма вызова [`xlsxioread_free`](../../docs/core_catalog/bindings/document.lm2#L106094):**

  ```lm2
  document\sheet\xlsxio\xlsxioread_free(input_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xlsxio_read.c:1650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=ru#line-1650)

  Источник: [xlsxio_read.h:315](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L315) · [xlsxio_read.h:320](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L320)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.ru.md#method-capi_2eb5cd088f181547).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Office Open XML](https://ru.wikipedia.org/wiki/Office_Open_XML) · [Репозиторий: xlsxio](https://github.com/brechtsanders/xlsxio)

- [`document\sheet\xlsxioread_get_version`](../../docs/core_catalog/bindings/document.lm2#L106109)

  получить версию xlsxio_write

  **Форма вызова [`xlsxioread_get_version`](../../docs/core_catalog/bindings/document.lm2#L106109):**

  ```lm2
  document\sheet\xlsxio\xlsxioread_get_version(input_pmajor input_pminor input_pmicro)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xlsxio_read.c:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=ru#line-140)

  Источник: [xlsxio_read.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L80) · [xlsxio_read.h:86](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L86)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.ru.md#method-capi_0e69d1224d59f5f8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Office Open XML](https://ru.wikipedia.org/wiki/Office_Open_XML) · [Репозиторий: xlsxio](https://github.com/brechtsanders/xlsxio)

- [`document\sheet\xlsxioread_get_version_string`](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.md#method-capi_1c4ef32bf739d583)

  получить string версии xlsxio_write

  **Результат:** string версии

  **Форма вызова `xlsxioread_get_version_string`:** Объявление f() в C99 не задаёт требования к argument

  **Реализация C:** [xlsxio_read.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=ru#line-150)

  Источник: [xlsxio_read.h:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L88) · [xlsxio_read.h:92](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L92)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.ru.md#method-capi_1c4ef32bf739d583).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Office Open XML](https://ru.wikipedia.org/wiki/Office_Open_XML) · [Репозиторий: xlsxio](https://github.com/brechtsanders/xlsxio)

- [`document\sheet\xlsxioread_open`](../../docs/core_catalog/bindings/document.lm2#L105848)

  открыть файл .xlsx

  **Результат:** прочитать handle object .xlsx или NULL при ошибке

  **Форма вызова [`xlsxioread_open`](../../docs/core_catalog/bindings/document.lm2#L105848):**

  ```lm2
  document\sheet\xlsxio\xlsxioread_open(input_filename)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xlsxio_read.c:379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=ru#line-379)

  Источник: [xlsxio_read.h:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L97) · [xlsxio_read.h:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L102)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.ru.md#method-capi_210bdec5f25235a8).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Office Open XML](https://ru.wikipedia.org/wiki/Office_Open_XML) · [Репозиторий: xlsxio](https://github.com/brechtsanders/xlsxio)

- [`document\sheet\xlsxioread_open_filehandle`](../../docs/core_catalog/bindings/document.lm2#L105860)

  открыть файл .xlsx

  **Результат:** прочитать handle object .xlsx или NULL при ошибке

  **Форма вызова [`xlsxioread_open_filehandle`](../../docs/core_catalog/bindings/document.lm2#L105860):**

  ```lm2
  document\sheet\xlsxio\xlsxioread_open_filehandle(input_filehandle)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xlsxio_read.c:464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=ru#line-464)

  Источник: [xlsxio_read.h:104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L104) · [xlsxio_read.h:109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L109)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.ru.md#method-capi_c8d6d5641837eaad).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Office Open XML](https://ru.wikipedia.org/wiki/Office_Open_XML) · [Репозиторий: xlsxio](https://github.com/brechtsanders/xlsxio)

- [`document\sheet\xlsxioread_open_memory`](../../docs/core_catalog/bindings/document.lm2#L105877)

  открыть .xlsx из buffer memory

  **Результат:** прочитать handle object .xlsx или NULL при ошибке

  **Форма вызова [`xlsxioread_open_memory`](../../docs/core_catalog/bindings/document.lm2#L105877):**

  ```lm2
  document\sheet\xlsxio\xlsxioread_open_memory(input_data input_datalen input_freedata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xlsxio_read.c:605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=ru#line-605)

  Источник: [xlsxio_read.h:111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L111) · [xlsxio_read.h:118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L118)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.ru.md#method-capi_107dec41e596c56e).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Office Open XML](https://ru.wikipedia.org/wiki/Office_Open_XML) · [Репозиторий: xlsxio](https://github.com/brechtsanders/xlsxio)

- [`document\sheet\xlsxioread_process`](../../docs/core_catalog/bindings/document.lm2#L105915)

  обрабатывать все строки и столбцы листа в файле .xlsx

  **Результат:** ноль в случае успеха, ненулевое значение в случае ошибки

  **Форма вызова [`xlsxioread_process`](../../docs/core_catalog/bindings/document.lm2#L105915):**

  ```lm2
  document\sheet\xlsxio\xlsxioread_process(input_handle input_sheetname input_flags input_cell_callback input_row_callback input_callbackdata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xlsxio_read.c:1321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=ru#line-1321)

  Источник: [xlsxio_read.h:186](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L186) · [xlsxio_read.h:197](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L197)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.ru.md#method-capi_849fdb384d78db55).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Office Open XML](https://ru.wikipedia.org/wiki/Office_Open_XML) · [Репозиторий: xlsxio](https://github.com/brechtsanders/xlsxio)

- [`document\sheet\xlsxiowrite_close`](../../docs/core_catalog/bindings/document.lm2#L106302)

  закрыть файл .xlsx

  **Результат:** ноль в случае успеха, ненулевое значение в случае ошибки

  **Форма вызова [`xlsxiowrite_close`](../../docs/core_catalog/bindings/document.lm2#L106302):**

  ```lm2
  document\sheet\xlsxio\xlsxiowrite_close(input_handle)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xlsxio_write.c:790](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_write.c&lang=ru#line-790)

  Источник: [xlsxio_write.h:90](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_write.h#L90) · [xlsxio_write.h:95](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_write.h#L95)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.ru.md#method-capi_c7dab37e1f0e013c).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Office Open XML](https://ru.wikipedia.org/wiki/Office_Open_XML) · [Репозиторий: xlsxio](https://github.com/brechtsanders/xlsxio)

- [`document\sheet\xlsxiowrite_get_version`](../../docs/core_catalog/bindings/document.lm2#L106117)

  получить версию xlsxio_write

  **Форма вызова [`xlsxiowrite_get_version`](../../docs/core_catalog/bindings/document.lm2#L106117):**

  ```lm2
  document\sheet\xlsxio\xlsxiowrite_get_version(input_pmajor input_pminor input_pmicro)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xlsxio_write.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_write.c&lang=ru#line-74)

  Источник: [xlsxio_write.c:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/lib/xlsxio_write.c#L70) · [xlsxio_write.h:65](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_write.h#L65)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.ru.md#method-capi_7532dd7e7737976d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Office Open XML](https://ru.wikipedia.org/wiki/Office_Open_XML) · [Репозиторий: xlsxio](https://github.com/brechtsanders/xlsxio)

- [`document\sheet\xlsxiowrite_get_version_string`](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.md#method-capi_17dde5691e77b755)

  получить string версии xlsxio_write

  **Результат:** string версии

  **Форма вызова `xlsxiowrite_get_version_string`:** Объявление f() в C99 не задаёт требования к argument

  **Реализация C:** [xlsxio_write.c:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_write.c&lang=ru#line-84)

  Источник: [xlsxio_write.h:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_write.h#L73) · [xlsxio_write.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_write.h#L77)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.ru.md#method-capi_17dde5691e77b755).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Office Open XML](https://ru.wikipedia.org/wiki/Office_Open_XML) · [Репозиторий: xlsxio](https://github.com/brechtsanders/xlsxio)

- [`document\sheet\xlsxiowrite_open`](../../docs/core_catalog/bindings/document.lm2#L105837)

  создать и открыть файл .xlsx

  **Результат:** записать handle object .xlsx или NULL в случае ошибки

  **Форма вызова [`xlsxiowrite_open`](../../docs/core_catalog/bindings/document.lm2#L105837):**

  ```lm2
  document\sheet\xlsxio\xlsxiowrite_open(input_filename input_sheetname)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xlsxio_write.c:713](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_write.c&lang=ru#line-713)

  Источник: [xlsxio_write.h:82](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_write.h#L82) · [xlsxio_write.h:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_write.h#L88)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_xlsxio.ru.md#method-capi_1dadf87a7cf6a4cc).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Office Open XML](https://ru.wikipedia.org/wiki/Office_Open_XML) · [Репозиторий: xlsxio](https://github.com/brechtsanders/xlsxio)

[Все группы операторов](../operators.ru.md)
