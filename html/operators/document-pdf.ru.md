# Документы PDF

Документы PDF — библиотеки PDFGen и PDFio.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\pdf`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| PDFGen | [Справка](../../docs/core_catalog/bindings/documents_pdfgen.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L99397) | Создание PDF-документов, страниц, текста и векторной графики. |
| PDFio | [Справка](../../docs/core_catalog/bindings/pdf_extra_pdfio.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L100085) | Чтение и запись PDF. |

## Содержание

- [Документы, метаданные и сохранение](#purpose-document)
- [Страницы и размеры](#purpose-pages)
- [Текст и шрифты](#purpose-text)
- [Графика и цвета](#purpose-drawing)
- [Изображения](#purpose-images)
- [Ссылки, аннотации и навигация](#purpose-links)

<a id="purpose-document"></a>
## Документы, метаданные и сохранение

Документ PDF владеет страницами, объектами и ресурсами. Словари и массивы описывают его структуру, потоки содержат байты; сохранение и освобождение документа выполняются отдельными операциями.

### Документ, файл и объекты

| Аргументы | Назначение и использование |
| --- | --- |
| `pdf`, `obj`, `dict` | Документ, страница, PDF-объект, словарь/массив, поток содержимого или шрифт. Эти объекты создаются в контексте соответствующего документа. |
| `filename`, `error_cb`, `error_data`, `fp`, `data`, `datalen`, `buffer`, `bufsize` | Файл или байтовое содержимое и callbacks ввода-вывода, ошибок/пароля. Пользовательское состояние передаётся вместе с каждым callback. |
| `version`, `media_box`, `crop_box`, `encryption`, `permissions`, `owner_password`, `user_password` | Версия PDF, размер страницы/область обрезки и параметры шифрования. Permissions задаёт разрешённые действия, пароли относятся к владельцу и читателю документа. |

- [`document\pdf\pdf_clear_err`](../../docs/core_catalog/bindings/document.lm2#L99992)

  Подтвердите выдающуюся ошибку PDF

  **Форма вызова [`pdf_clear_err`](../../docs/core_catalog/bindings/document.lm2#L99992):**

  ```lm2
  document\pdf\pdfgen\pdf_clear_err(input_pdf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfgen.c:574](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-574)

  Источник: [pdfgen.h:199](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L199) · [pdfgen.h:203](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L203)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_pdfgen.ru.md#method-capi_b1892ab295be00ea).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfgen: pdf_clear_err](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L203)

- [`document\pdf\pdf_create`](../../docs/core_catalog/bindings/document.lm2#L99431)

  Создайте новый object PDF с заданной шириной/высотой страницы.

  **Результат:** object документа PDF или NULL в случае сбоя.

  **Форма вызова [`pdf_create`](../../docs/core_catalog/bindings/document.lm2#L99431):**

  ```lm2
  document\pdf\pdfgen\pdf_create(input_width input_height input_info)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfgen.c:686](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-686)

  Источник: [pdfgen.h:174](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L174) · [pdfgen.h:182](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L182)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_pdfgen.ru.md#method-capi_500e16312f328667).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfgen: pdf_create](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L182)

- [`document\pdf\pdf_destroy`](../../docs/core_catalog/bindings/document.lm2#L99998)

  Уничтожить object PDF и всю связанную с ним memory.

  **Форма вызова [`pdf_destroy`](../../docs/core_catalog/bindings/document.lm2#L99998):**

  ```lm2
  document\pdf\pdfgen\pdf_destroy(input_pdf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfgen.c:763](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-763)

  Источник: [pdfgen.h:185](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L185) · [pdfgen.h:189](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L189)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_pdfgen.ru.md#method-capi_3c5cd83b84fc9838).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfgen: pdf_destroy](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L189)

- [`document\pdf\pdf_get_err`](../../docs/core_catalog/bindings/document.lm2#L99445)

  Получить сообщение об ошибке, если какая-либо операция завершилась неудачно

  **Результат:** NULL, если нет сообщения об ошибке, в противном случае строковое описание ошибки.

  **Форма вызова [`pdf_get_err`](../../docs/core_catalog/bindings/document.lm2#L99445):**

  ```lm2
  document\pdf\pdfgen\pdf_get_err(input_pdf input_errval)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfgen.c:563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-563)

  Источник: [pdfgen.h:191](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L191) · [pdfgen.h:197](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L197)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_pdfgen.ru.md#method-capi_fd5d2c46593ba029).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfgen: pdf_get_err](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L197)

- [`document\pdf\pdf_save`](../../docs/core_catalog/bindings/document.lm2#L99459)

  Сохраните данный PDF-документ с указанным именем файла.

  **Результат:** < 0 в случае неудачи, >= 0 в случае успеха.

  **Форма вызова [`pdf_save`](../../docs/core_catalog/bindings/document.lm2#L99459):**

  ```lm2
  document\pdf\pdfgen\pdf_save(input_pdf input_filename)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfgen.c:1130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-1130)

  Источник: [pdfgen.h:269](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L269) · [pdfgen.h:275](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L275)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_pdfgen.ru.md#method-capi_eb75225f4319609c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfgen: pdf_save](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L275)

- [`document\pdf\pdf_save_file`](../../docs/core_catalog/bindings/document.lm2#L99511)

  Сохраните данный PDF-документ в указанный вывод FILE.

  **Результат:** < 0 в случае неудачи, >= 0 в случае успеха.

  **Форма вызова [`pdf_save_file`](../../docs/core_catalog/bindings/document.lm2#L99511):**

  ```lm2
  document\pdf\pdfgen\pdf_save_file(input_pdf input_fp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfgen.c:1080](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-1080)

  Источник: [pdfgen.h:277](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L277) · [pdfgen.h:283](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L283)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_pdfgen.ru.md#method-capi_0d0fae05dbd2b55f).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfgen: pdf_save_file](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L283)

- [`document\pdf\pdfioFileAddOutputIntent`](../../docs/core_catalog/bindings/document.lm2#L100837)

  Ресурсные помощники...

  **Форма вызова [`pdfioFileAddOutputIntent`](../../docs/core_catalog/bindings/document.lm2#L100837):**

  ```lm2
  document\pdf\pdfio\pdfioFileAddOutputIntent(input_pdf input_subtype input_condition input_cond_id input_reg_name input_info input_profile)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-content.c:1606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1606)

  Источник: [pdfio-content.h:132](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L132) · [pdfio-content.h:133](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L133)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_7079aad292a6be4e).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioFileAddOutputIntent](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L133)

- [`document\pdf\pdfioFileClose`](../../docs/core_catalog/bindings/document.lm2#L102195)

  **Форма вызова [`pdfioFileClose`](../../docs/core_catalog/bindings/document.lm2#L102195):**

  ```lm2
  document\pdf\pdfio\pdfioFileClose(input_pdf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-file.c:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-113)

  Источник: [pdfio.h:186](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L186)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_8c7d83320cc8b4b1).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioFileClose](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L186)

- [`document\pdf\pdfioFileCreate`](../../docs/core_catalog/bindings/document.lm2#L100103)

  **Форма вызова [`pdfioFileCreate`](../../docs/core_catalog/bindings/document.lm2#L100103):**

  ```lm2
  document\pdf\pdfio\pdfioFileCreate(input_filename input_version input_media_box input_crop_box input_error_cb input_error_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-file.c:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-224)

  Источник: [pdfio.h:187](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L187) · [pdfio-file.c:228](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L228)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_9bd08d6935a5b5fe).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioFileCreate](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L187)

- [`document\pdf\pdfioFileCreateArrayObj`](../../docs/core_catalog/bindings/document.lm2#L100987)

  **Форма вызова [`pdfioFileCreateArrayObj`](../../docs/core_catalog/bindings/document.lm2#L100987):**

  ```lm2
  document\pdf\pdfio\pdfioFileCreateArrayObj(input_pdf input_array)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-file.c:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-273)

  Источник: [pdfio.h:188](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L188) · [pdfio-file.c:275](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L275)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_83678cc67e2bdbe3).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioFileCreateArrayObj](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L188)

- [`document\pdf\pdfioFileCreateICCObjFromData`](../../docs/core_catalog/bindings/document.lm2#L100894)

  **Форма вызова [`pdfioFileCreateICCObjFromData`](../../docs/core_catalog/bindings/document.lm2#L100894):**

  ```lm2
  document\pdf\pdfio\pdfioFileCreateICCObjFromData(input_pdf input_data input_datalen input_num_colors)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-content.c:1927](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1927)

  Источник: [pdfio-content.h:137](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L137) · [pdfio-content.c:1929](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1929)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_9660ffe5004b27a6).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioFileCreateICCObjFromData](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L137)

- [`document\pdf\pdfioFileCreateICCObjFromFile`](../../docs/core_catalog/bindings/document.lm2#L100878)

  **Форма вызова [`pdfioFileCreateICCObjFromFile`](../../docs/core_catalog/bindings/document.lm2#L100878):**

  ```lm2
  document\pdf\pdfio\pdfioFileCreateICCObjFromFile(input_pdf input_filename input_num_colors)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-content.c:1981](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1981)

  Источник: [pdfio-content.h:138](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L138) · [pdfio-content.c:1983](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1983)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_732da73ede054eeb).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioFileCreateICCObjFromFile](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L138)

- [`document\pdf\pdfioFileCreateNameObj`](../../docs/core_catalog/bindings/document.lm2#L100753)

  **Форма вызова [`pdfioFileCreateNameObj`](../../docs/core_catalog/bindings/document.lm2#L100753):**

  ```lm2
  document\pdf\pdfio\pdfioFileCreateNameObj(input_pdf input_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-file.c:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-301)

  Источник: [pdfio.h:189](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L189) · [pdfio-file.c:303](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L303)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_b0a89d4f8e4e2c25).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioFileCreateNameObj](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L189)

- [`document\pdf\pdfioFileCreateNumberObj`](../../docs/core_catalog/bindings/document.lm2#L100946)

  **Форма вызова [`pdfioFileCreateNumberObj`](../../docs/core_catalog/bindings/document.lm2#L100946):**

  ```lm2
  document\pdf\pdfio\pdfioFileCreateNumberObj(input_pdf input_number)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-file.c:332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-332)

  Источник: [pdfio.h:190](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L190) · [pdfio-file.c:334](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L334)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_537d048bcaa53a6a).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioFileCreateNumberObj](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L190)

- [`document\pdf\pdfioFileCreateObj`](../../docs/core_catalog/bindings/document.lm2#L101010)

  **Форма вызова [`pdfioFileCreateObj`](../../docs/core_catalog/bindings/document.lm2#L101010):**

  ```lm2
  document\pdf\pdfio\pdfioFileCreateObj(input_pdf input_dict)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-file.c:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-355)

  Источник: [pdfio.h:191](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L191) · [pdfio-file.c:357](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L357)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_2c92acc93ae015b4).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioFileCreateObj](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L191)

- [`document\pdf\pdfioFileCreateOutput`](../../docs/core_catalog/bindings/document.lm2#L100178)

  **Форма вызова [`pdfioFileCreateOutput`](../../docs/core_catalog/bindings/document.lm2#L100178):**

  ```lm2
  document\pdf\pdfio\pdfioFileCreateOutput(input_output_cb input_output_ctx input_version input_media_box input_crop_box input_error_cb input_error_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-file.c:493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-493)

  Источник: [pdfio.h:192](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L192) · [pdfio-file.c:498](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L498)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_8bccf6e25ad6ec03).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioFileCreateOutput](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L192)

- [`document\pdf\pdfioFileCreateTemporary`](../../docs/core_catalog/bindings/document.lm2#L100200)

  **Форма вызова [`pdfioFileCreateTemporary`](../../docs/core_catalog/bindings/document.lm2#L100200):**

  ```lm2
  document\pdf\pdfio\pdfioFileCreateTemporary(input_buffer input_bufsize input_version input_media_box input_crop_box input_error_cb input_error_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-file.c:645](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-645)

  Источник: [pdfio.h:196](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L196) · [pdfio-file.c:646](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L646)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_dca4b105afdc5e09).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioFileCreateTemporary](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L196)

- [`document\pdf\pdfioFileFindObj`](../../docs/core_catalog/bindings/document.lm2#L101098)

  **Форма вызова [`pdfioFileFindObj`](../../docs/core_catalog/bindings/document.lm2#L101098):**

  ```lm2
  document\pdf\pdfio\pdfioFileFindObj(input_pdf input_number)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-file.c:770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-770)

  Источник: [pdfio.h:197](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L197) · [pdfio-file.c:772](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L772)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_e47e272a28ab7f2e).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioFileFindObj](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L197)

- [`document\pdf\pdfioFileGetAuthor`](../../docs/core_catalog/bindings/document.lm2#L102146)

  **Форма вызова [`pdfioFileGetAuthor`](../../docs/core_catalog/bindings/document.lm2#L102146):**

  ```lm2
  document\pdf\pdfio\pdfioFileGetAuthor(input_pdf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-file.c:843](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-843)

  Источник: [pdfio.h:198](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L198)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_a617f56ae03191bc).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioFileGetAuthor](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L198)

- [`document\pdf\pdfioFileGetCatalog`](../../docs/core_catalog/bindings/document.lm2#L102223)

  **Форма вызова [`pdfioFileGetCatalog`](../../docs/core_catalog/bindings/document.lm2#L102223):**

  ```lm2
  document\pdf\pdfio\pdfioFileGetCatalog(input_pdf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-file.c:856](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-856)

  Источник: [pdfio.h:199](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L199)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_49b3974d4832d03a).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioFileGetCatalog](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L199)

- [`document\pdf\pdfioFileGetCreationDate`](../../docs/core_catalog/bindings/document.lm2#L102246)

  **Форма вызова [`pdfioFileGetCreationDate`](../../docs/core_catalog/bindings/document.lm2#L102246):**

  ```lm2
  document\pdf\pdfio\pdfioFileGetCreationDate(input_pdf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-file.c:867](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-867)

  Источник: [pdfio.h:200](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L200) · [pdfio-file.c:868](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L868)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_dda0ee773c21930c).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioFileGetCreationDate](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L200)

- [`document\pdf\pdfioFileGetCreator`](../../docs/core_catalog/bindings/document.lm2#L102151)

  **Форма вызова [`pdfioFileGetCreator`](../../docs/core_catalog/bindings/document.lm2#L102151):**

  ```lm2
  document\pdf\pdfio\pdfioFileGetCreator(input_pdf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-file.c:879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-879)

  Источник: [pdfio.h:201](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L201)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_0baacf83b9eef2e2).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioFileGetCreator](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L201)

- [`document\pdf\pdfioFileGetID`](../../docs/core_catalog/bindings/document.lm2#L102209)

  **Форма вызова [`pdfioFileGetID`](../../docs/core_catalog/bindings/document.lm2#L102209):**

  ```lm2
  document\pdf\pdfio\pdfioFileGetID(input_pdf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-file.c:890](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-890)

  Источник: [pdfio.h:202](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L202)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_81edc6144a9d8934).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioFileGetID](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L202)

- [`document\pdf\pdfioFileGetKeywords`](../../docs/core_catalog/bindings/document.lm2#L102156)

  **Форма вызова [`pdfioFileGetKeywords`](../../docs/core_catalog/bindings/document.lm2#L102156):**

  ```lm2
  document\pdf\pdfio\pdfioFileGetKeywords(input_pdf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-file.c:901](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-901)

  Источник: [pdfio.h:203](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L203)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_191cf252350cbe23).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioFileGetKeywords](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L203)

- [`document\pdf\pdfioFileGetLanguage`](../../docs/core_catalog/bindings/document.lm2#L102161)

  **Форма вызова [`pdfioFileGetLanguage`](../../docs/core_catalog/bindings/document.lm2#L102161):**

  ```lm2
  document\pdf\pdfio\pdfioFileGetLanguage(input_pdf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-file.c:919](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-919)

  Источник: [pdfio.h:204](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L204)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_2a3154217aa0ede6).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioFileGetLanguage](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L204)

- [`document\pdf\pdfioFileGetModificationDate`](../../docs/core_catalog/bindings/document.lm2#L102251)

  **Форма вызова [`pdfioFileGetModificationDate`](../../docs/core_catalog/bindings/document.lm2#L102251):**

  ```lm2
  document\pdf\pdfio\pdfioFileGetModificationDate(input_pdf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-file.c:930](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-930)

  Источник: [pdfio.h:205](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L205) · [pdfio-file.c:931](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L931)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_a2625f64189c0220).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioFileGetModificationDate](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L205)

- [`document\pdf\pdfioFileGetName`](../../docs/core_catalog/bindings/document.lm2#L102166)

  **Форма вызова [`pdfioFileGetName`](../../docs/core_catalog/bindings/document.lm2#L102166):**

  ```lm2
  document\pdf\pdfio\pdfioFileGetName(input_pdf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-file.c:942](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-942)

  Источник: [pdfio.h:206](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L206)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_d2d1e65c257cc68b).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioFileGetName](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L206)

- [`document\pdf\pdfioFileGetNumObjs`](../../docs/core_catalog/bindings/document.lm2#L102232)

  **Форма вызова [`pdfioFileGetNumObjs`](../../docs/core_catalog/bindings/document.lm2#L102232):**

  ```lm2
  document\pdf\pdfio\pdfioFileGetNumObjs(input_pdf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-file.c:953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-953)

  Источник: [pdfio.h:207](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L207) · [pdfio-file.c:954](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L954)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_322089d78a78cf0b).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioFileGetNumObjs](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L207)

- [`document\pdf\pdfioFileGetObj`](../../docs/core_catalog/bindings/document.lm2#L101081)

  **Форма вызова [`pdfioFileGetObj`](../../docs/core_catalog/bindings/document.lm2#L101081):**

  ```lm2
  document\pdf\pdfio\pdfioFileGetObj(input_pdf input_n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-file.c:976](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-976)

  Источник: [pdfio.h:209](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L209) · [pdfio-file.c:977](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L977)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_32042c636a7f8331).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioFileGetObj](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L209)

- [`document\pdf\pdfioFileGetPermissions`](../../docs/core_catalog/bindings/document.lm2#L101034)

  **Форма вызова [`pdfioFileGetPermissions`](../../docs/core_catalog/bindings/document.lm2#L101034):**

  ```lm2
  document\pdf\pdfio\pdfioFileGetPermissions(input_pdf input_encryption)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-file.c:1009](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-1009)

  Источник: [pdfio.h:211](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L211) · [pdfio-file.c:1011](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L1011)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_2cf55b91a7bd2ac7).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioFileGetPermissions](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L211)

- [`document\pdf\pdfioFileGetProducer`](../../docs/core_catalog/bindings/document.lm2#L102171)

  **Форма вызова [`pdfioFileGetProducer`](../../docs/core_catalog/bindings/document.lm2#L102171):**

  ```lm2
  document\pdf\pdfio\pdfioFileGetProducer(input_pdf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-file.c:1035](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-1035)

  Источник: [pdfio.h:212](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L212)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_f7dd830c197fdd13).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioFileGetProducer](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L212)

- [`document\pdf\pdfioFileGetSubject`](../../docs/core_catalog/bindings/document.lm2#L102176)

  **Форма вызова [`pdfioFileGetSubject`](../../docs/core_catalog/bindings/document.lm2#L102176):**

  ```lm2
  document\pdf\pdfio\pdfioFileGetSubject(input_pdf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-file.c:1046](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-1046)

  Источник: [pdfio.h:213](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L213)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_bc819fc664b890e8).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioFileGetSubject](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L213)

- [`document\pdf\pdfioFileGetTitle`](../../docs/core_catalog/bindings/document.lm2#L102181)

  **Форма вызова [`pdfioFileGetTitle`](../../docs/core_catalog/bindings/document.lm2#L102181):**

  ```lm2
  document\pdf\pdfio\pdfioFileGetTitle(input_pdf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-file.c:1057](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-1057)

  Источник: [pdfio.h:214](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L214)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_5a1d4e5bcf60b5e4).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioFileGetTitle](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L214)

- [`document\pdf\pdfioFileGetVersion`](../../docs/core_catalog/bindings/document.lm2#L102186)

  **Форма вызова [`pdfioFileGetVersion`](../../docs/core_catalog/bindings/document.lm2#L102186):**

  ```lm2
  document\pdf\pdfio\pdfioFileGetVersion(input_pdf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-file.c:1068](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-1068)

  Источник: [pdfio.h:215](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L215) · [pdfio-file.c:1069](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L1069)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_091a2bb6edade493).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioFileGetVersion](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L215)

- [`document\pdf\pdfioFileOpen`](../../docs/core_catalog/bindings/document.lm2#L100121)

  **Форма вызова [`pdfioFileOpen`](../../docs/core_catalog/bindings/document.lm2#L100121):**

  ```lm2
  document\pdf\pdfio\pdfioFileOpen(input_filename input_password_cb input_password_data input_error_cb input_error_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-file.c:1113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-1113)

  Источник: [pdfio.h:216](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L216) · [pdfio-file.c:1118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L1118)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_1c0b0a11ed43c41b).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioFileOpen](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L216)

- [`document\pdf\pdfioFileSetAuthor`](../../docs/core_catalog/bindings/document.lm2#L100785)

  **Форма вызова [`pdfioFileSetAuthor`](../../docs/core_catalog/bindings/document.lm2#L100785):**

  ```lm2
  document\pdf\pdfio\pdfioFileSetAuthor(input_pdf input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-file.c:1262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-1262)

  Источник: [pdfio.h:217](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L217) · [pdfio-file.c:1262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L1262)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_03fd6e027cc3f3d9).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioFileSetAuthor](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L217)

- [`document\pdf\pdfioFileSetCreationDate`](../../docs/core_catalog/bindings/document.lm2#L101185)

  **Форма вызова [`pdfioFileSetCreationDate`](../../docs/core_catalog/bindings/document.lm2#L101185):**

  ```lm2
  document\pdf\pdfio\pdfioFileSetCreationDate(input_pdf input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-file.c:1275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-1275)

  Источник: [pdfio.h:218](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L218) · [pdfio-file.c:1276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L1276)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_b5e47a2de78ce8d2).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioFileSetCreationDate](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L218)

- [`document\pdf\pdfioFileSetCreator`](../../docs/core_catalog/bindings/document.lm2#L100791)

  **Форма вызова [`pdfioFileSetCreator`](../../docs/core_catalog/bindings/document.lm2#L100791):**

  ```lm2
  document\pdf\pdfio\pdfioFileSetCreator(input_pdf input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-file.c:1289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-1289)

  Источник: [pdfio.h:219](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L219) · [pdfio-file.c:1289](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L1289)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_f9f77c374fa85ccd).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioFileSetCreator](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L219)

- [`document\pdf\pdfioFileSetKeywords`](../../docs/core_catalog/bindings/document.lm2#L100797)

  **Форма вызова [`pdfioFileSetKeywords`](../../docs/core_catalog/bindings/document.lm2#L100797):**

  ```lm2
  document\pdf\pdfio\pdfioFileSetKeywords(input_pdf input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-file.c:1302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-1302)

  Источник: [pdfio.h:220](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L220) · [pdfio-file.c:1303](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L1303)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_568f9aab629f302c).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioFileSetKeywords](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L220)

- [`document\pdf\pdfioFileSetLanguage`](../../docs/core_catalog/bindings/document.lm2#L100803)

  **Форма вызова [`pdfioFileSetLanguage`](../../docs/core_catalog/bindings/document.lm2#L100803):**

  ```lm2
  document\pdf\pdfio\pdfioFileSetLanguage(input_pdf input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-file.c:1323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-1323)

  Источник: [pdfio.h:221](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L221) · [pdfio-file.c:1324](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L1324)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_f3d58a5d9e760e7e).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioFileSetLanguage](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L221)

- [`document\pdf\pdfioFileSetModificationDate`](../../docs/core_catalog/bindings/document.lm2#L101191)

  **Форма вызова [`pdfioFileSetModificationDate`](../../docs/core_catalog/bindings/document.lm2#L101191):**

  ```lm2
  document\pdf\pdfio\pdfioFileSetModificationDate(input_pdf input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-file.c:1336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-1336)

  Источник: [pdfio.h:222](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L222) · [pdfio-file.c:1337](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L1337)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_e19fdbc3fba785f3).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioFileSetModificationDate](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L222)

- [`document\pdf\pdfioFileSetPermissions`](../../docs/core_catalog/bindings/document.lm2#L100964)

  **Форма вызова [`pdfioFileSetPermissions`](../../docs/core_catalog/bindings/document.lm2#L100964):**

  ```lm2
  document\pdf\pdfio\pdfioFileSetPermissions(input_pdf input_permissions input_encryption input_owner_password input_user_password)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-file.c:1358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-1358)

  Источник: [pdfio.h:223](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L223) · [pdfio-file.c:1361](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L1361)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_c8fa7890f1fc5060).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioFileSetPermissions](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L223)

- [`document\pdf\pdfioFileSetSubject`](../../docs/core_catalog/bindings/document.lm2#L100809)

  **Форма вызова [`pdfioFileSetSubject`](../../docs/core_catalog/bindings/document.lm2#L100809):**

  ```lm2
  document\pdf\pdfio\pdfioFileSetSubject(input_pdf input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-file.c:1393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-1393)

  Источник: [pdfio.h:224](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L224) · [pdfio-file.c:1394](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L1394)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_a83dc8964710e454).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioFileSetSubject](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L224)

- [`document\pdf\pdfioFileSetTitle`](../../docs/core_catalog/bindings/document.lm2#L100815)

  **Форма вызова [`pdfioFileSetTitle`](../../docs/core_catalog/bindings/document.lm2#L100815):**

  ```lm2
  document\pdf\pdfio\pdfioFileSetTitle(input_pdf input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-file.c:1407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-1407)

  Источник: [pdfio.h:225](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L225) · [pdfio-file.c:1407](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L1407)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_e0d9dd90df18127f).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioFileSetTitle](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L225)

- [`document\pdf\pdfioObjClose`](../../docs/core_catalog/bindings/document.lm2#L102294)

  **Форма вызова [`pdfioObjClose`](../../docs/core_catalog/bindings/document.lm2#L102294):**

  ```lm2
  document\pdf\pdfio\pdfioObjClose(input_obj)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-object.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=ru#line-19)

  Источник: [pdfio.h:227](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L227)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_34c9ef56968a2b02).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioObjClose](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L227)

- [`document\pdf\pdfioObjCopy`](../../docs/core_catalog/bindings/document.lm2#L101058)

  **Форма вызова [`pdfioObjCopy`](../../docs/core_catalog/bindings/document.lm2#L101058):**

  ```lm2
  document\pdf\pdfio\pdfioObjCopy(input_pdf input_srcobj)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-object.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=ru#line-62)

  Источник: [pdfio.h:228](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L228) · [pdfio-object.c:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-object.c#L62)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_e7def77c0216898d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioObjCopy](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L228)

- [`document\pdf\pdfioObjCreateStream`](../../docs/core_catalog/bindings/document.lm2#L101229)

  **Форма вызова [`pdfioObjCreateStream`](../../docs/core_catalog/bindings/document.lm2#L101229):**

  ```lm2
  document\pdf\pdfio\pdfioObjCreateStream(input_obj input_compression)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-object.c:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=ru#line-158)

  Источник: [pdfio.h:229](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L229) · [pdfio-object.c:160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-object.c#L160)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_7a06f2cece8653a8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioObjCreateStream](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L229)

- [`document\pdf\pdfioObjGetArray`](../../docs/core_catalog/bindings/document.lm2#L102303)

  **Форма вызова [`pdfioObjGetArray`](../../docs/core_catalog/bindings/document.lm2#L102303):**

  ```lm2
  document\pdf\pdfio\pdfioObjGetArray(input_obj)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-object.c:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=ru#line-252)

  Источник: [pdfio.h:230](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L230)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_b1d8f3725e17f6ff).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioObjGetArray](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L230)

- [`document\pdf\pdfioObjGetDict`](../../docs/core_catalog/bindings/document.lm2#L102312)

  **Форма вызова [`pdfioObjGetDict`](../../docs/core_catalog/bindings/document.lm2#L102312):**

  ```lm2
  document\pdf\pdfio\pdfioObjGetDict(input_obj)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-object.c:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=ru#line-272)

  Источник: [pdfio.h:231](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L231)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_58d42c4a492e5772).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioObjGetDict](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L231)

- [`document\pdf\pdfioObjGetGeneration`](../../docs/core_catalog/bindings/document.lm2#L102341)

  **Форма вызова [`pdfioObjGetGeneration`](../../docs/core_catalog/bindings/document.lm2#L102341):**

  ```lm2
  document\pdf\pdfio\pdfioObjGetGeneration(input_obj)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-object.c:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=ru#line-303)

  Источник: [pdfio.h:232](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L232)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_0181f98d2d295c21).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioObjGetGeneration](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L232)

- [`document\pdf\pdfioObjGetLength`](../../docs/core_catalog/bindings/document.lm2#L102327)

  **Форма вызова [`pdfioObjGetLength`](../../docs/core_catalog/bindings/document.lm2#L102327):**

  ```lm2
  document\pdf\pdfio\pdfioObjGetLength(input_obj)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-object.c:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=ru#line-314)

  Источник: [pdfio.h:233](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L233)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_b90ea813a21b7f01).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioObjGetLength](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L233)

- [`document\pdf\pdfioObjGetName`](../../docs/core_catalog/bindings/document.lm2#L102261)

  **Форма вызова [`pdfioObjGetName`](../../docs/core_catalog/bindings/document.lm2#L102261):**

  ```lm2
  document\pdf\pdfio\pdfioObjGetName(input_obj)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-object.c:359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=ru#line-359)

  Источник: [pdfio.h:234](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L234)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_53ab49c41b1c5ba9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioObjGetName](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L234)

- [`document\pdf\pdfioObjGetNumber`](../../docs/core_catalog/bindings/document.lm2#L102332)

  **Форма вызова [`pdfioObjGetNumber`](../../docs/core_catalog/bindings/document.lm2#L102332):**

  ```lm2
  document\pdf\pdfio\pdfioObjGetNumber(input_obj)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-object.c:379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=ru#line-379)

  Источник: [pdfio.h:235](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L235)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_6656f1208ec031d1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioObjGetNumber](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L235)

- [`document\pdf\pdfioObjGetSubtype`](../../docs/core_catalog/bindings/document.lm2#L102266)

  **Форма вызова [`pdfioObjGetSubtype`](../../docs/core_catalog/bindings/document.lm2#L102266):**

  ```lm2
  document\pdf\pdfio\pdfioObjGetSubtype(input_obj)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-object.c:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=ru#line-403)

  Источник: [pdfio.h:236](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L236)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_347c30898d7522d0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioObjGetSubtype](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L236)

- [`document\pdf\pdfioObjGetType`](../../docs/core_catalog/bindings/document.lm2#L102271)

  **Форма вызова [`pdfioObjGetType`](../../docs/core_catalog/bindings/document.lm2#L102271):**

  ```lm2
  document\pdf\pdfio\pdfioObjGetType(input_obj)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-object.c:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=ru#line-433)

  Источник: [pdfio.h:237](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L237)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_407e8f1f96cca2c1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioObjGetType](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L237)

- [`document\pdf\pdfioObjOpenStream`](../../docs/core_catalog/bindings/document.lm2#L101217)

  **Форма вызова [`pdfioObjOpenStream`](../../docs/core_catalog/bindings/document.lm2#L101217):**

  ```lm2
  document\pdf\pdfio\pdfioObjOpenStream(input_obj input_decode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-object.c:562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=ru#line-562)

  Источник: [pdfio.h:238](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L238) · [pdfio-object.c:563](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-object.c#L563)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_c66df76a41024d38).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioObjOpenStream](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L238)

### Словари и массивы PDF

| Аргументы | Назначение и использование |
| --- | --- |
| `dict`, `a`, `pdf` | Документ, страница, PDF-объект, словарь/массив, поток содержимого или шрифт. Эти объекты создаются в контексте соответствующего документа. |
| `key`, `value`, `n`, `valuelen`, `length`, `cb`, `cb_data` | Ключ словаря или индекс массива, устанавливаемое значение и его длина. Callback получает ключи при обходе словаря вместе с cb_data. |

- [`document\pdf\pdfioArrayAppendArray`](../../docs/core_catalog/bindings/document.lm2#L102126)

  function...

  **Форма вызова [`pdfioArrayAppendArray`](../../docs/core_catalog/bindings/document.lm2#L102126):**

  ```lm2
  document\pdf\pdfio\pdfioArrayAppendArray(input_a input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-array.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-25)

  Источник: [pdfio.h:128](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L128) · [pdfio.h:132](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L132)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_1b3155b96ef3418e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioArrayAppendArray](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L132)

- [`document\pdf\pdfioArrayAppendBinary`](../../docs/core_catalog/bindings/document.lm2#L100232)

  **Форма вызова [`pdfioArrayAppendBinary`](../../docs/core_catalog/bindings/document.lm2#L100232):**

  ```lm2
  document\pdf\pdfio\pdfioArrayAppendBinary(input_a input_value input_valuelen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-array.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-49)

  Источник: [pdfio.h:133](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L133) · [pdfio-array.c:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-array.c#L50)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_a3a65ca1df58d5a9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioArrayAppendBinary](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L133)

- [`document\pdf\pdfioArrayAppendBoolean`](../../docs/core_catalog/bindings/document.lm2#L100256)

  **Форма вызова [`pdfioArrayAppendBoolean`](../../docs/core_catalog/bindings/document.lm2#L100256):**

  ```lm2
  document\pdf\pdfio\pdfioArrayAppendBoolean(input_a input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-array.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-87)

  Источник: [pdfio.h:134](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L134) · [pdfio-array.c:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-array.c#L88)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_f12ec090c48c204c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioArrayAppendBoolean](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L134)

- [`document\pdf\pdfioArrayAppendDate`](../../docs/core_catalog/bindings/document.lm2#L100407)

  **Форма вызова [`pdfioArrayAppendDate`](../../docs/core_catalog/bindings/document.lm2#L100407):**

  ```lm2
  document\pdf\pdfio\pdfioArrayAppendDate(input_a input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-array.c:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-111)

  Источник: [pdfio.h:135](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L135) · [pdfio-array.c:112](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-array.c#L112)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_49584214d88253d8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioArrayAppendDate](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L135)

- [`document\pdf\pdfioArrayAppendDict`](../../docs/core_catalog/bindings/document.lm2#L100268)

  **Форма вызова [`pdfioArrayAppendDict`](../../docs/core_catalog/bindings/document.lm2#L100268):**

  ```lm2
  document\pdf\pdfio\pdfioArrayAppendDict(input_a input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-array.c:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-135)

  Источник: [pdfio.h:136](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L136) · [pdfio-array.c:136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-array.c#L136)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_e09a975179ac17a8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioArrayAppendDict](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L136)

- [`document\pdf\pdfioArrayAppendName`](../../docs/core_catalog/bindings/document.lm2#L100212)

  **Форма вызова [`pdfioArrayAppendName`](../../docs/core_catalog/bindings/document.lm2#L100212):**

  ```lm2
  document\pdf\pdfio\pdfioArrayAppendName(input_a input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-array.c:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-159)

  Источник: [pdfio.h:137](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L137) · [pdfio-array.c:160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-array.c#L160)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_13175d3256cdc4bb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioArrayAppendName](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L137)

- [`document\pdf\pdfioArrayAppendNumber`](../../docs/core_catalog/bindings/document.lm2#L100244)

  **Форма вызова [`pdfioArrayAppendNumber`](../../docs/core_catalog/bindings/document.lm2#L100244):**

  ```lm2
  document\pdf\pdfio\pdfioArrayAppendNumber(input_a input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-array.c:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-183)

  Источник: [pdfio.h:138](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L138) · [pdfio-array.c:184](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-array.c#L184)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_e52d5a6fcb4db201).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioArrayAppendNumber](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L138)

- [`document\pdf\pdfioArrayAppendObj`](../../docs/core_catalog/bindings/document.lm2#L100280)

  **Форма вызова [`pdfioArrayAppendObj`](../../docs/core_catalog/bindings/document.lm2#L100280):**

  ```lm2
  document\pdf\pdfio\pdfioArrayAppendObj(input_a input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-array.c:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-207)

  Источник: [pdfio.h:139](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L139) · [pdfio-array.c:208](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-array.c#L208)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_0659fad67cedef73).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioArrayAppendObj](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L139)

- [`document\pdf\pdfioArrayCopy`](../../docs/core_catalog/bindings/document.lm2#L100976)

  **Форма вызова [`pdfioArrayCopy`](../../docs/core_catalog/bindings/document.lm2#L100976):**

  ```lm2
  document\pdf\pdfio\pdfioArrayCopy(input_pdf input_a)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-array.c:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-256)

  Источник: [pdfio.h:141](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L141) · [pdfio-array.c:257](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-array.c#L257)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_9b6df76da86683ba).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioArrayCopy](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L141)

- [`document\pdf\pdfioArrayCreate`](../../docs/core_catalog/bindings/document.lm2#L102204)

  **Форма вызова [`pdfioArrayCreate`](../../docs/core_catalog/bindings/document.lm2#L102204):**

  ```lm2
  document\pdf\pdfio\pdfioArrayCreate(input_pdf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-array.c:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-301)

  Источник: [pdfio.h:142](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L142)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_0a9d87dfcc2ecb2b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioArrayCreate](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L142)

- [`document\pdf\pdfioArrayGetArray`](../../docs/core_catalog/bindings/document.lm2#L100292)

  **Форма вызова [`pdfioArrayGetArray`](../../docs/core_catalog/bindings/document.lm2#L100292):**

  ```lm2
  document\pdf\pdfio\pdfioArrayGetArray(input_a input_n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-array.c:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-406)

  Источник: [pdfio.h:143](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L143) · [pdfio-array.c:406](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-array.c#L406)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_ed3b6f95970ba498).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioArrayGetArray](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L143)

- [`document\pdf\pdfioArrayGetBinary`](../../docs/core_catalog/bindings/document.lm2#L100395)

  **Форма вызова [`pdfioArrayGetBinary`](../../docs/core_catalog/bindings/document.lm2#L100395):**

  ```lm2
  document\pdf\pdfio\pdfioArrayGetBinary(input_a input_n input_length)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-array.c:421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-421)

  Источник: [pdfio.h:144](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L144) · [pdfio-array.c:422](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-array.c#L422)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_d4c001a8b27eb874).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioArrayGetBinary](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L144)

- [`document\pdf\pdfioArrayGetBoolean`](../../docs/core_catalog/bindings/document.lm2#L100331)

  **Форма вызова [`pdfioArrayGetBoolean`](../../docs/core_catalog/bindings/document.lm2#L100331):**

  ```lm2
  document\pdf\pdfio\pdfioArrayGetBoolean(input_a input_n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-array.c:455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-455)

  Источник: [pdfio.h:145](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L145) · [pdfio-array.c:455](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-array.c#L455)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_855bfcc9408afd67).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioArrayGetBoolean](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L145)

- [`document\pdf\pdfioArrayGetDate`](../../docs/core_catalog/bindings/document.lm2#L100381)

  **Форма вызова [`pdfioArrayGetDate`](../../docs/core_catalog/bindings/document.lm2#L100381):**

  ```lm2
  document\pdf\pdfio\pdfioArrayGetDate(input_a input_n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-array.c:470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-470)

  Источник: [pdfio.h:146](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L146) · [pdfio-array.c:470](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-array.c#L470)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_ba3175cdd74c1cd2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioArrayGetDate](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L146)

- [`document\pdf\pdfioArrayGetDict`](../../docs/core_catalog/bindings/document.lm2#L100359)

  **Форма вызова [`pdfioArrayGetDict`](../../docs/core_catalog/bindings/document.lm2#L100359):**

  ```lm2
  document\pdf\pdfio\pdfioArrayGetDict(input_a input_n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-array.c:485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-485)

  Источник: [pdfio.h:147](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L147) · [pdfio-array.c:485](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-array.c#L485)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_0013afe182a653e5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioArrayGetDict](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L147)

- [`document\pdf\pdfioArrayGetName`](../../docs/core_catalog/bindings/document.lm2#L100303)

  **Форма вызова [`pdfioArrayGetName`](../../docs/core_catalog/bindings/document.lm2#L100303):**

  ```lm2
  document\pdf\pdfio\pdfioArrayGetName(input_a input_n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-array.c:500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-500)

  Источник: [pdfio.h:148](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L148) · [pdfio-array.c:500](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-array.c#L500)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_b42190da4c35685d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioArrayGetName](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L148)

- [`document\pdf\pdfioArrayGetNumber`](../../docs/core_catalog/bindings/document.lm2#L100320)

  **Форма вызова [`pdfioArrayGetNumber`](../../docs/core_catalog/bindings/document.lm2#L100320):**

  ```lm2
  document\pdf\pdfio\pdfioArrayGetNumber(input_a input_n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-array.c:515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-515)

  Источник: [pdfio.h:149](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L149) · [pdfio-array.c:515](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-array.c#L515)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_644109ee9227e8f5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioArrayGetNumber](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L149)

- [`document\pdf\pdfioArrayGetObj`](../../docs/core_catalog/bindings/document.lm2#L100370)

  **Форма вызова [`pdfioArrayGetObj`](../../docs/core_catalog/bindings/document.lm2#L100370):**

  ```lm2
  document\pdf\pdfio\pdfioArrayGetObj(input_a input_n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-array.c:530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-530)

  Источник: [pdfio.h:150](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L150) · [pdfio-array.c:530](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-array.c#L530)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_5a377cfc177162a5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioArrayGetObj](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L150)

- [`document\pdf\pdfioArrayGetType`](../../docs/core_catalog/bindings/document.lm2#L100348)

  **Форма вызова [`pdfioArrayGetType`](../../docs/core_catalog/bindings/document.lm2#L100348):**

  ```lm2
  document\pdf\pdfio\pdfioArrayGetType(input_a input_n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-array.c:595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-595)

  Источник: [pdfio.h:153](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L153) · [pdfio-array.c:595](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-array.c#L595)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_1a762650a2955b6b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioArrayGetType](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L153)

- [`document\pdf\pdfioArrayRemove`](../../docs/core_catalog/bindings/document.lm2#L100337)

  **Форма вызова [`pdfioArrayRemove`](../../docs/core_catalog/bindings/document.lm2#L100337):**

  ```lm2
  document\pdf\pdfio\pdfioArrayRemove(input_a input_n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-array.c:675](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-675)

  Источник: [pdfio.h:154](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L154) · [pdfio-array.c:675](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-array.c#L675)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_8d8fa98a07dbc8d8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioArrayRemove](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L154)

- [`document\pdf\pdfioDictClear`](../../docs/core_catalog/bindings/document.lm2#L100458)

  **Форма вызова [`pdfioDictClear`](../../docs/core_catalog/bindings/document.lm2#L100458):**

  ```lm2
  document\pdf\pdfio\pdfioDictClear(input_dict input_key)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-dict.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-28)

  Источник: [pdfio.h:156](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L156) · [pdfio-dict.c:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L28)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_dcea4bff082ebb68).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioDictClear](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L156)

- [`document\pdf\pdfioDictCopy`](../../docs/core_catalog/bindings/document.lm2#L100999)

  **Форма вызова [`pdfioDictCopy`](../../docs/core_catalog/bindings/document.lm2#L100999):**

  ```lm2
  document\pdf\pdfio\pdfioDictCopy(input_pdf input_dict)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-dict.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-71)

  Источник: [pdfio.h:157](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L157) · [pdfio-dict.c:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L72)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_28f401304fa125cf).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioDictCopy](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L157)

- [`document\pdf\pdfioDictCreate`](../../docs/core_catalog/bindings/document.lm2#L102218)

  **Форма вызова [`pdfioDictCreate`](../../docs/core_catalog/bindings/document.lm2#L102218):**

  ```lm2
  document\pdf\pdfio\pdfioDictCreate(input_pdf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-dict.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-157)

  Источник: [pdfio.h:158](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L158)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_e5966116ce8840a5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioDictCreate](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L158)

- [`document\pdf\pdfioDictGetArray`](../../docs/core_catalog/bindings/document.lm2#L100492)

  **Форма вызова [`pdfioDictGetArray`](../../docs/core_catalog/bindings/document.lm2#L100492):**

  ```lm2
  document\pdf\pdfio\pdfioDictGetArray(input_dict input_key)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-dict.c:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-267)

  Источник: [pdfio.h:159](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L159) · [pdfio-dict.c:267](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L267)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_5311a9a5e732262c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioDictGetArray](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L159)

- [`document\pdf\pdfioDictGetBinary`](../../docs/core_catalog/bindings/document.lm2#L100696)

  **Форма вызова [`pdfioDictGetBinary`](../../docs/core_catalog/bindings/document.lm2#L100696):**

  ```lm2
  document\pdf\pdfio\pdfioDictGetBinary(input_dict input_key input_length)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-dict.c:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-285)

  Источник: [pdfio.h:160](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L160) · [pdfio-dict.c:285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L285)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_ff0235f42d6affb6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioDictGetBinary](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L160)

- [`document\pdf\pdfioDictGetBoolean`](../../docs/core_catalog/bindings/document.lm2#L100464)

  **Форма вызова [`pdfioDictGetBoolean`](../../docs/core_catalog/bindings/document.lm2#L100464):**

  ```lm2
  document\pdf\pdfio\pdfioDictGetBoolean(input_dict input_key)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-dict.c:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-318)

  Источник: [pdfio.h:161](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L161) · [pdfio-dict.c:318](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L318)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_9e68e57ff023da41).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioDictGetBoolean](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L161)

- [`document\pdf\pdfioDictGetDate`](../../docs/core_catalog/bindings/document.lm2#L100514)

  **Форма вызова [`pdfioDictGetDate`](../../docs/core_catalog/bindings/document.lm2#L100514):**

  ```lm2
  document\pdf\pdfio\pdfioDictGetDate(input_dict input_key)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-dict.c:336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-336)

  Источник: [pdfio.h:162](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L162) · [pdfio-dict.c:336](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L336)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_a413c6aa81077318).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioDictGetDate](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L162)

- [`document\pdf\pdfioDictGetDict`](../../docs/core_catalog/bindings/document.lm2#L100419)

  **Форма вызова [`pdfioDictGetDict`](../../docs/core_catalog/bindings/document.lm2#L100419):**

  ```lm2
  document\pdf\pdfio\pdfioDictGetDict(input_dict input_key)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-dict.c:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-354)

  Источник: [pdfio.h:163](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L163) · [pdfio-dict.c:354](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L354)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_2e2523a00a02bf11).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioDictGetDict](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L163)

- [`document\pdf\pdfioDictGetKey`](../../docs/core_catalog/bindings/document.lm2#L100735)

  **Форма вызова [`pdfioDictGetKey`](../../docs/core_catalog/bindings/document.lm2#L100735):**

  ```lm2
  document\pdf\pdfio\pdfioDictGetKey(input_dict input_n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-dict.c:395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-395)

  Источник: [pdfio.h:164](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L164) · [pdfio-dict.c:395](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L395)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_7f28308c4830d8da).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioDictGetKey](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L164)

- [`document\pdf\pdfioDictGetName`](../../docs/core_catalog/bindings/document.lm2#L100430)

  **Форма вызова [`pdfioDictGetName`](../../docs/core_catalog/bindings/document.lm2#L100430):**

  ```lm2
  document\pdf\pdfio\pdfioDictGetName(input_dict input_key)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-dict.c:407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-407)

  Источник: [pdfio.h:165](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L165) · [pdfio-dict.c:407](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L407)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_33a23cff58521e3b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioDictGetName](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L165)

- [`document\pdf\pdfioDictGetNumPairs`](../../docs/core_catalog/bindings/document.lm2#L102136)

  **Форма вызова [`pdfioDictGetNumPairs`](../../docs/core_catalog/bindings/document.lm2#L102136):**

  ```lm2
  document\pdf\pdfio\pdfioDictGetNumPairs(input_dict)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-dict.c:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-427)

  Источник: [pdfio.h:166](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L166)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_2a874837a6573db7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioDictGetNumPairs](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L166)

- [`document\pdf\pdfioDictGetNumber`](../../docs/core_catalog/bindings/document.lm2#L100447)

  **Форма вызова [`pdfioDictGetNumber`](../../docs/core_catalog/bindings/document.lm2#L100447):**

  ```lm2
  document\pdf\pdfio\pdfioDictGetNumber(input_dict input_key)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-dict.c:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-438)

  Источник: [pdfio.h:167](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L167) · [pdfio-dict.c:438](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L438)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_e689e203ad953e3d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioDictGetNumber](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L167)

- [`document\pdf\pdfioDictGetObj`](../../docs/core_catalog/bindings/document.lm2#L100503)

  **Форма вызова [`pdfioDictGetObj`](../../docs/core_catalog/bindings/document.lm2#L100503):**

  ```lm2
  document\pdf\pdfio\pdfioDictGetObj(input_dict input_key)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-dict.c:456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-456)

  Источник: [pdfio.h:168](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L168) · [pdfio-dict.c:456](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L456)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_8d1da5fc2af4030c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioDictGetObj](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L168)

- [`document\pdf\pdfioDictGetType`](../../docs/core_catalog/bindings/document.lm2#L100481)

  **Форма вызова [`pdfioDictGetType`](../../docs/core_catalog/bindings/document.lm2#L100481):**

  ```lm2
  document\pdf\pdfio\pdfioDictGetType(input_dict input_key)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-dict.c:582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-582)

  Источник: [pdfio.h:171](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L171) · [pdfio-dict.c:582](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L582)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_9495b9dd0e11908c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioDictGetType](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L171)

- [`document\pdf\pdfioDictIterateKeys`](../../docs/core_catalog/bindings/document.lm2#L100723)

  **Форма вызова [`pdfioDictIterateKeys`](../../docs/core_catalog/bindings/document.lm2#L100723):**

  ```lm2
  document\pdf\pdfio\pdfioDictIterateKeys(input_dict input_cb input_cb_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-dict.c:651](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-651)

  Источник: [pdfio.h:172](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L172) · [pdfio-dict.c:653](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L653)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_a4de7bb3787b64e7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioDictIterateKeys](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L172)

- [`document\pdf\pdfioDictSetArray`](../../docs/core_catalog/bindings/document.lm2#L100593)

  **Форма вызова [`pdfioDictSetArray`](../../docs/core_catalog/bindings/document.lm2#L100593):**

  ```lm2
  document\pdf\pdfio\pdfioDictSetArray(input_dict input_key input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-dict.c:744](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-744)

  Источник: [pdfio.h:173](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L173) · [pdfio-dict.c:744](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L744)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_de0f585b6029b62d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioDictSetArray](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L173)

- [`document\pdf\pdfioDictSetBinary`](../../docs/core_catalog/bindings/document.lm2#L100551)

  **Форма вызова [`pdfioDictSetBinary`](../../docs/core_catalog/bindings/document.lm2#L100551):**

  ```lm2
  document\pdf\pdfio\pdfioDictSetBinary(input_dict input_key input_value input_valuelen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-dict.c:769](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-769)

  Источник: [pdfio.h:174](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L174) · [pdfio-dict.c:770](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L770)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_abd578f3f8cadc6d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioDictSetBinary](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L174)

- [`document\pdf\pdfioDictSetBoolean`](../../docs/core_catalog/bindings/document.lm2#L100579)

  **Форма вызова [`pdfioDictSetBoolean`](../../docs/core_catalog/bindings/document.lm2#L100579):**

  ```lm2
  document\pdf\pdfio\pdfioDictSetBoolean(input_dict input_key input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-dict.c:806](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-806)

  Источник: [pdfio.h:175](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L175) · [pdfio-dict.c:806](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L806)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_75c769e441c49f6c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioDictSetBoolean](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L175)

- [`document\pdf\pdfioDictSetDate`](../../docs/core_catalog/bindings/document.lm2#L100710)

  **Форма вызова [`pdfioDictSetDate`](../../docs/core_catalog/bindings/document.lm2#L100710):**

  ```lm2
  document\pdf\pdfio\pdfioDictSetDate(input_dict input_key input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-dict.c:830](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-830)

  Источник: [pdfio.h:176](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L176) · [pdfio-dict.c:830](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L830)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_e794d9a2ffe9cea6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioDictSetDate](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L176)

- [`document\pdf\pdfioDictSetDict`](../../docs/core_catalog/bindings/document.lm2#L100621)

  **Форма вызова [`pdfioDictSetDict`](../../docs/core_catalog/bindings/document.lm2#L100621):**

  ```lm2
  document\pdf\pdfio\pdfioDictSetDict(input_dict input_key input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-dict.c:854](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-854)

  Источник: [pdfio.h:177](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L177) · [pdfio-dict.c:854](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L854)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_dc5e5c51091c2976).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioDictSetDict](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L177)

- [`document\pdf\pdfioDictSetName`](../../docs/core_catalog/bindings/document.lm2#L100528)

  **Форма вызова [`pdfioDictSetName`](../../docs/core_catalog/bindings/document.lm2#L100528):**

  ```lm2
  document\pdf\pdfio\pdfioDictSetName(input_dict input_key input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-dict.c:878](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-878)

  Источник: [pdfio.h:178](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L178) · [pdfio-dict.c:878](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L878)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_d6c7b222bb8f3fab).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioDictSetName](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L178)

- [`document\pdf\pdfioDictSetNull`](../../docs/core_catalog/bindings/document.lm2#L100470)

  **Форма вызова [`pdfioDictSetNull`](../../docs/core_catalog/bindings/document.lm2#L100470):**

  ```lm2
  document\pdf\pdfio\pdfioDictSetNull(input_dict input_key)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-dict.c:902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-902)

  Источник: [pdfio.h:179](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L179) · [pdfio-dict.c:902](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L902)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_33fedf66778837c9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioDictSetNull](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L179)

- [`document\pdf\pdfioDictSetNumber`](../../docs/core_catalog/bindings/document.lm2#L100565)

  **Форма вызова [`pdfioDictSetNumber`](../../docs/core_catalog/bindings/document.lm2#L100565):**

  ```lm2
  document\pdf\pdfio\pdfioDictSetNumber(input_dict input_key input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-dict.c:924](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-924)

  Источник: [pdfio.h:180](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L180) · [pdfio-dict.c:924](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L924)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_a592f32ef6534d33).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioDictSetNumber](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L180)

- [`document\pdf\pdfioDictSetObj`](../../docs/core_catalog/bindings/document.lm2#L100635)

  **Форма вызова [`pdfioDictSetObj`](../../docs/core_catalog/bindings/document.lm2#L100635):**

  ```lm2
  document\pdf\pdfio\pdfioDictSetObj(input_dict input_key input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-dict.c:948](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-948)

  Источник: [pdfio.h:181](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L181) · [pdfio-dict.c:948](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L948)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_cebb6605eb8c13ba).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioDictSetObj](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L181)

### Потоки содержимого

| Аргументы | Назначение и использование |
| --- | --- |
| `st` | Документ, страница, PDF-объект, словарь/массив, поток содержимого или шрифт. Эти объекты создаются в контексте соответствующего документа. |
| `buffer`, `bytes`, `bufsize`, `s`, `format`, `varargs` | Читаемые/записываемые байты и длина, либо строка/формат вывода. Поток хранит текущую позицию между последовательными вызовами. |

- [`document\pdf\pdfioStreamClose`](../../docs/core_catalog/bindings/document.lm2#L102410)

  **Форма вызова [`pdfioStreamClose`](../../docs/core_catalog/bindings/document.lm2#L102410):**

  ```lm2
  document\pdf\pdfio\pdfioStreamClose(input_st)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-stream.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=ru#line-28)

  Источник: [pdfio.h:244](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L244)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_b25329a67df41f71).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioStreamClose](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L244)

- [`document\pdf\pdfioStreamConsume`](../../docs/core_catalog/bindings/document.lm2#L101862)

  **Форма вызова [`pdfioStreamConsume`](../../docs/core_catalog/bindings/document.lm2#L101862):**

  ```lm2
  document\pdf\pdfio\pdfioStreamConsume(input_st input_bytes)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-stream.c:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=ru#line-347)

  Источник: [pdfio.h:245](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L245) · [pdfio-stream.c:348](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-stream.c#L348)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_73b1d76620870f54).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioStreamConsume](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L245)

- [`document\pdf\pdfioStreamGetToken`](../../docs/core_catalog/bindings/document.lm2#L101850)

  **Форма вызова [`pdfioStreamGetToken`](../../docs/core_catalog/bindings/document.lm2#L101850):**

  ```lm2
  document\pdf\pdfio\pdfioStreamGetToken(input_st input_buffer input_bufsize)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-stream.c:395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=ru#line-395)

  Источник: [pdfio.h:246](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L246) · [pdfio-stream.c:397](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-stream.c#L397)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_a2721e1c2d10c5d6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioStreamGetToken](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L246)

- [`document\pdf\pdfioStreamPeek`](../../docs/core_catalog/bindings/document.lm2#L101829)

  **Форма вызова [`pdfioStreamPeek`](../../docs/core_catalog/bindings/document.lm2#L101829):**

  ```lm2
  document\pdf\pdfio\pdfioStreamPeek(input_st input_buffer input_bytes)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-stream.c:661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=ru#line-661)

  Источник: [pdfio.h:247](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L247) · [pdfio-stream.c:662](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-stream.c#L662)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_f1b50d6a0e77034a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioStreamPeek](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L247)

- [`document\pdf\pdfioStreamPrintf`](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_fe9c9099165e144e)

  **Форма вызова `pdfioStreamPrintf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [pdfio-stream.c:712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=ru#line-712)

  Источник: [pdfio.h:248](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L248) · [pdfio-stream.c:714](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-stream.c#L714)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_fe9c9099165e144e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioStreamPrintf](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L248)

- [`document\pdf\pdfioStreamPuts`](../../docs/core_catalog/bindings/document.lm2#L101272)

  **Форма вызова [`pdfioStreamPuts`](../../docs/core_catalog/bindings/document.lm2#L101272):**

  ```lm2
  document\pdf\pdfio\pdfioStreamPuts(input_st input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-stream.c:760](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=ru#line-760)

  Источник: [pdfio.h:250](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L250) · [pdfio-stream.c:761](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-stream.c#L761)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_be635a34b8fe5100).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioStreamPuts](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L250)

- [`document\pdf\pdfioStreamRead`](../../docs/core_catalog/bindings/document.lm2#L101836)

  **Форма вызова [`pdfioStreamRead`](../../docs/core_catalog/bindings/document.lm2#L101836):**

  ```lm2
  document\pdf\pdfio\pdfioStreamRead(input_st input_buffer input_bytes)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-stream.c:780](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=ru#line-780)

  Источник: [pdfio.h:251](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L251) · [pdfio-stream.c:782](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-stream.c#L782)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_37f9b05a7022d43a).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioStreamRead](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L251)

- [`document\pdf\pdfioStreamWrite`](../../docs/core_catalog/bindings/document.lm2#L101335)

  **Форма вызова [`pdfioStreamWrite`](../../docs/core_catalog/bindings/document.lm2#L101335):**

  ```lm2
  document\pdf\pdfio\pdfioStreamWrite(input_st input_buffer input_bytes)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-stream.c:846](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=ru#line-846)

  Источник: [pdfio.h:252](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L252) · [pdfio-stream.c:848](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-stream.c#L848)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_b62dbe94266a35d7).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioStreamWrite](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L252)

### Геометрия и состояние содержимого

| Аргументы | Назначение и использование |
| --- | --- |
| `st`, `pdf`, `page`, `dict` | Документ, страница, PDF-объект, словарь/массив, поток содержимого или шрифт. Эти объекты создаются в контексте соответствующего документа. |
| `width`, `x`, `y`, `x1`, `y1`, `x2`, `y2`, `tx` | Координаты и размеры в пространстве страницы PDF. Display_width/display_height задают размер размещения изображения отдельно от его пиксельных размеров. |
| `colour`, `fill_colour`, `border_width`, `xradius`, `yradius`, `m`, `sx`, `sy` | Цвета обводки/заливки, толщина и геометрия контура. Матрица/масштабы меняют координаты, even_odd выбирает правило заливки. |

- [`document\pdf\pdf_add_cubic_bezier`](../../docs/core_catalog/bindings/document.lm2#L99654)

  Добавьте в документ кубическую кривую Безье

  **Результат:** 0 в случае успеха, < 0 в случае неудачи.

  **Форма вызова [`pdf_add_cubic_bezier`](../../docs/core_catalog/bindings/document.lm2#L99654):**

  ```lm2
  document\pdf\pdfgen\pdf_add_cubic_bezier(input_pdf input_page input_x1 input_y1 input_x2 input_y2 input_xq1 input_yq1 input_xq2 input_yq2 input_width input_colour)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfgen.c:1805](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-1805)

  Источник: [pdfgen.h:335](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L335) · [pdfgen.h:351](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L351)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_pdfgen.ru.md#method-capi_1a17667a1f85af20).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfgen: pdf_add_cubic_bezier](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L351)

- [`document\pdf\pdf_add_ellipse`](../../docs/core_catalog/bindings/document.lm2#L99708)

  Добавьте эллипс в документ

  **Результат:** 0 в случае успеха, < 0 в случае неудачи.

  **Форма вызова [`pdf_add_ellipse`](../../docs/core_catalog/bindings/document.lm2#L99708):**

  ```lm2
  document\pdf\pdfgen\pdf_add_ellipse(input_pdf input_page input_x input_y input_xradius input_yradius input_width input_colour input_fill_colour)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfgen.c:1899](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-1899)

  Источник: [pdfgen.h:391](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L391) · [pdfgen.h:404](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L404)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_pdfgen.ru.md#method-capi_f413221b3703a0f5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfgen: pdf_add_ellipse](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L404)

- [`document\pdf\pdf_add_polygon`](../../docs/core_catalog/bindings/document.lm2#L99602)

  Добавьте контурный многоугольник в документ

  **Результат:** 0 в случае успеха, < 0 в случае неудачи.

  **Форма вызова [`pdf_add_polygon`](../../docs/core_catalog/bindings/document.lm2#L99602):**

  ```lm2
  document\pdf\pdfgen\pdf_add_polygon(input_pdf input_page input_x input_y input_count input_border_width input_colour)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfgen.c:1992](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-1992)

  Источник: [pdfgen.h:456](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L456) · [pdfgen.h:467](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L467)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_pdfgen.ru.md#method-capi_989a3135dd634eb5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfgen: pdf_add_polygon](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L467)

- [`document\pdf\pdf_add_quadratic_bezier`](../../docs/core_catalog/bindings/document.lm2#L99738)

  Добавьте в документ квадратичную кривую Безье

  **Результат:** 0 в случае успеха, < 0 в случае неудачи.

  **Форма вызова [`pdf_add_quadratic_bezier`](../../docs/core_catalog/bindings/document.lm2#L99738):**

  ```lm2
  document\pdf\pdfgen\pdf_add_quadratic_bezier(input_pdf input_page input_x1 input_y1 input_x2 input_y2 input_xq1 input_yq1 input_width input_colour)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfgen.c:1827](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-1827)

  Источник: [pdfgen.h:356](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L356) · [pdfgen.h:370](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L370)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_pdfgen.ru.md#method-capi_7c342e1cfffe64f3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfgen: pdf_add_quadratic_bezier](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L370)

- [`document\pdf\pdfioContentBeginMarked`](../../docs/core_catalog/bindings/document.lm2#L101321)

  PDF function рисования контента...

  **Форма вызова [`pdfioContentBeginMarked`](../../docs/core_catalog/bindings/document.lm2#L101321):**

  ```lm2
  document\pdf\pdfio\pdfioContentBeginMarked(input_st input_tag input_dict)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-content.c:484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-484)

  Источник: [pdfio-content.h:71](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L71) · [pdfio-content.h:72](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L72)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_fe05d65dab9bdebe).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioContentBeginMarked](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L72)

- [`document\pdf\pdfioContentEndMarked`](../../docs/core_catalog/bindings/document.lm2#L102360)

  **Форма вызова [`pdfioContentEndMarked`](../../docs/core_catalog/bindings/document.lm2#L102360):**

  ```lm2
  document\pdf\pdfio\pdfioContentEndMarked(input_st)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-content.c:567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-567)

  Источник: [pdfio-content.h:75](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L75) · [pdfio-content.c:568](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L568)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_2931cb3a9b38fa9b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioContentEndMarked](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L75)

- [`document\pdf\pdfioContentMatrixConcat`](../../docs/core_catalog/bindings/document.lm2#L101797)

  **Форма вызова [`pdfioContentMatrixConcat`](../../docs/core_catalog/bindings/document.lm2#L101797):**

  ```lm2
  document\pdf\pdfio\pdfioContentMatrixConcat(input_st input_m)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-content.c:606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-606)

  Источник: [pdfio-content.h:78](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L78) · [pdfio-content.c:608](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L608)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_e76f9d4d5575d852).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioContentMatrixConcat](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L78)

- [`document\pdf\pdfioContentMatrixScale`](../../docs/core_catalog/bindings/document.lm2#L101473)

  **Форма вызова [`pdfioContentMatrixScale`](../../docs/core_catalog/bindings/document.lm2#L101473):**

  ```lm2
  document\pdf\pdfio\pdfioContentMatrixScale(input_st input_sx input_sy)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-content.c:638](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-638)

  Источник: [pdfio-content.h:80](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L80) · [pdfio-content.c:639](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L639)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_a35cc59cd2011c96).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioContentMatrixScale](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L80)

- [`document\pdf\pdfioContentMatrixTranslate`](../../docs/core_catalog/bindings/document.lm2#L101486)

  **Форма вызова [`pdfioContentMatrixTranslate`](../../docs/core_catalog/bindings/document.lm2#L101486):**

  ```lm2
  document\pdf\pdfio\pdfioContentMatrixTranslate(input_st input_tx input_ty)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-content.c:652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-652)

  Источник: [pdfio-content.h:81](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L81) · [pdfio-content.c:653](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L653)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_f3e2895601f52d91).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioContentMatrixTranslate](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L81)

- [`document\pdf\pdfioContentRestore`](../../docs/core_catalog/bindings/document.lm2#L102375)

  **Форма вызова [`pdfioContentRestore`](../../docs/core_catalog/bindings/document.lm2#L102375):**

  ```lm2
  document\pdf\pdfio\pdfioContentRestore(input_st)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-content.c:785](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-785)

  Источник: [pdfio-content.h:90](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L90) · [pdfio-content.c:786](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L786)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_b98461d5b6852b6d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioContentRestore](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L90)

- [`document\pdf\pdfioContentSave`](../../docs/core_catalog/bindings/document.lm2#L102380)

  **Форма вызова [`pdfioContentSave`](../../docs/core_catalog/bindings/document.lm2#L102380):**

  ```lm2
  document\pdf\pdfio\pdfioContentSave(input_st)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-content.c:797](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-797)

  Источник: [pdfio-content.h:91](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L91)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_4f83d7353c43eb0f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioContentSave](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L91)

- [`document\pdf\pdfioContentSetFlatness`](../../docs/core_catalog/bindings/document.lm2#L101358)

  **Форма вызова [`pdfioContentSetFlatness`](../../docs/core_catalog/bindings/document.lm2#L101358):**

  ```lm2
  document\pdf\pdfio\pdfioContentSetFlatness(input_st input_f)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-content.c:916](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-916)

  Источник: [pdfio-content.h:99](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L99) · [pdfio-content.c:918](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L918)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_717bc506cd33f850).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioContentSetFlatness](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L99)

- [`document\pdf\pdfioContentSetMiterLimit`](../../docs/core_catalog/bindings/document.lm2#L101409)

  **Форма вызова [`pdfioContentSetMiterLimit`](../../docs/core_catalog/bindings/document.lm2#L101409):**

  ```lm2
  document\pdf\pdfio\pdfioContentSetMiterLimit(input_st input_limit)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-content.c:968](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-968)

  Источник: [pdfio-content.h:103](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L103) · [pdfio-content.c:970](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L970)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_6dbd35187854ac98).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioContentSetMiterLimit](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L103)

### Шрифты и вспомогательные данные

| Аргументы | Назначение и использование |
| --- | --- |
| `font` | Документ, страница, PDF-объект, словарь/массив, поток содержимого или шрифт. Эти объекты создаются в контексте соответствующего документа. |
| `err_cb`, `err_data`, `filename`, `data`, `data_size` | Файл или байтовое содержимое и callbacks ввода-вывода, ошибок/пароля. Пользовательское состояние передаётся вместе с каждым callback. |
| `font`, `s`, `size` | Шрифт, текст, размер и параметры расположения. Wrap_width ограничивает перенос, align выбирает выравнивание, text_width принимает рассчитанную ширину. |

- [`document\pdf\ttfCreate`](../../docs/core_catalog/bindings/document.lm2#L100138)

  function...

  **Форма вызова [`ttfCreate`](../../docs/core_catalog/bindings/document.lm2#L100138):**

  ```lm2
  document\pdf\pdfio\ttfCreate(input_filename input_idx input_err_cb input_err_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ttf.c:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-342)

  Источник: [ttf.h:79](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L79) · [ttf.h:83](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L83)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_7cc0b7c7aa248637).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: ttfCreate](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L83)

- [`document\pdf\ttfCreateData`](../../docs/core_catalog/bindings/document.lm2#L100156)

  **Форма вызова [`ttfCreateData`](../../docs/core_catalog/bindings/document.lm2#L100156):**

  ```lm2
  document\pdf\pdfio\ttfCreateData(input_data input_data_size input_idx input_err_cb input_err_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ttf.c:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-390)

  Источник: [ttf.h:84](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L84) · [ttf.c:390](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/ttf.c#L390)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_ca483cd1b5c50341).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: ttfCreateData](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L84)

- [`document\pdf\ttfDelete`](../../docs/core_catalog/bindings/document.lm2#L102531)

  **Форма вызова [`ttfDelete`](../../docs/core_catalog/bindings/document.lm2#L102531):**

  ```lm2
  document\pdf\pdfio\ttfDelete(input_font)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ttf.c:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-415)

  Источник: [ttf.h:85](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L85)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_ebe7fc22008a296f).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: ttfDelete](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L85)

- [`document\pdf\ttfGetAscent`](../../docs/core_catalog/bindings/document.lm2#L102453)

  **Форма вызова [`ttfGetAscent`](../../docs/core_catalog/bindings/document.lm2#L102453):**

  ```lm2
  document\pdf\pdfio\ttfGetAscent(input_font)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ttf.c:452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-452)

  Источник: [ttf.h:86](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L86)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_507901e4d377d1b0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: ttfGetAscent](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L86)

- [`document\pdf\ttfGetBounds`](../../docs/core_catalog/bindings/document.lm2#L101914)

  **Форма вызова [`ttfGetBounds`](../../docs/core_catalog/bindings/document.lm2#L101914):**

  ```lm2
  document\pdf\pdfio\ttfGetBounds(input_font input_bounds)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ttf.c:467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-467)

  Источник: [ttf.h:87](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L87) · [ttf.c:468](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/ttf.c#L468)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_3a08f36611769fa8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: ttfGetBounds](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L87)

- [`document\pdf\ttfGetCMap`](../../docs/core_catalog/bindings/document.lm2#L101902)

  **Форма вызова [`ttfGetCMap`](../../docs/core_catalog/bindings/document.lm2#L101902):**

  ```lm2
  document\pdf\pdfio\ttfGetCMap(input_font input_num_cmap)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ttf.c:504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-504)

  Источник: [ttf.h:88](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L88) · [ttf.c:504](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/ttf.c#L504)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_76b2cc8cc8b4439f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: ttfGetCMap](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L88)

- [`document\pdf\ttfGetCopyright`](../../docs/core_catalog/bindings/document.lm2#L102420)

  **Форма вызова [`ttfGetCopyright`](../../docs/core_catalog/bindings/document.lm2#L102420):**

  ```lm2
  document\pdf\pdfio\ttfGetCopyright(input_font)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ttf.c:526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-526)

  Источник: [ttf.h:90](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L90)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_913a7cbf7661a70c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: ttfGetCopyright](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L90)

- [`document\pdf\ttfGetDescent`](../../docs/core_catalog/bindings/document.lm2#L102463)

  **Форма вызова [`ttfGetDescent`](../../docs/core_catalog/bindings/document.lm2#L102463):**

  ```lm2
  document\pdf\pdfio\ttfGetDescent(input_font)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ttf.c:537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-537)

  Источник: [ttf.h:91](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L91)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_ea56518d38e0bb4c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: ttfGetDescent](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L91)

- [`document\pdf\ttfGetExtents`](../../docs/core_catalog/bindings/document.lm2#L101878)

  **Форма вызова [`ttfGetExtents`](../../docs/core_catalog/bindings/document.lm2#L101878):**

  ```lm2
  document\pdf\pdfio\ttfGetExtents(input_font input_size input_s input_extents)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ttf.c:554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-554)

  Источник: [ttf.h:92](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L92) · [ttf.c:558](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/ttf.c#L558)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_486997861e5fab56).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Типографика](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: ttfGetExtents](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L92)

- [`document\pdf\ttfGetFamily`](../../docs/core_catalog/bindings/document.lm2#L102425)

  **Форма вызова [`ttfGetFamily`](../../docs/core_catalog/bindings/document.lm2#L102425):**

  ```lm2
  document\pdf\pdfio\ttfGetFamily(input_font)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ttf.c:650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-650)

  Источник: [ttf.h:93](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L93)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_757474180b249c6d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: ttfGetFamily](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L93)

- [`document\pdf\ttfGetItalicAngle`](../../docs/core_catalog/bindings/document.lm2#L102444)

  **Форма вызова [`ttfGetItalicAngle`](../../docs/core_catalog/bindings/document.lm2#L102444):**

  ```lm2
  document\pdf\pdfio\ttfGetItalicAngle(input_font)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ttf.c:661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-661)

  Источник: [ttf.h:94](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L94)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_67c414ed3a794da3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: ttfGetItalicAngle](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L94)

- [`document\pdf\ttfGetPostScriptName`](../../docs/core_catalog/bindings/document.lm2#L102430)

  **Форма вызова [`ttfGetPostScriptName`](../../docs/core_catalog/bindings/document.lm2#L102430):**

  ```lm2
  document\pdf\pdfio\ttfGetPostScriptName(input_font)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ttf.c:705](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-705)

  Источник: [ttf.h:98](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L98) · [ttf.c:706](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/ttf.c#L706)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_0fc0d18ddc682644).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: ttfGetPostScriptName](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L98)

- [`document\pdf\ttfGetStretch`](../../docs/core_catalog/bindings/document.lm2#L102505)

  **Форма вызова [`ttfGetStretch`](../../docs/core_catalog/bindings/document.lm2#L102505):**

  ```lm2
  document\pdf\pdfio\ttfGetStretch(input_font)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ttf.c:717](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-717)

  Источник: [ttf.h:99](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L99)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_5e93d65b5c61f2d6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: ttfGetStretch](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L99)

- [`document\pdf\ttfGetStyle`](../../docs/core_catalog/bindings/document.lm2#L102514)

  **Форма вызова [`ttfGetStyle`](../../docs/core_catalog/bindings/document.lm2#L102514):**

  ```lm2
  document\pdf\pdfio\ttfGetStyle(input_font)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ttf.c:728](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-728)

  Источник: [ttf.h:100](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L100)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_59d3d98e69266d4c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: ttfGetStyle](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L100)

- [`document\pdf\ttfGetVersion`](../../docs/core_catalog/bindings/document.lm2#L102435)

  **Форма вызова [`ttfGetVersion`](../../docs/core_catalog/bindings/document.lm2#L102435):**

  ```lm2
  document\pdf\pdfio\ttfGetVersion(input_font)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ttf.c:739](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-739)

  Источник: [ttf.h:101](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L101)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_fe09e61d9d12d481).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: ttfGetVersion](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L101)

- [`document\pdf\ttfGetWeight`](../../docs/core_catalog/bindings/document.lm2#L102523)

  **Форма вызова [`ttfGetWeight`](../../docs/core_catalog/bindings/document.lm2#L102523):**

  ```lm2
  document\pdf\pdfio\ttfGetWeight(input_font)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ttf.c:750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-750)

  Источник: [ttf.h:103](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L103)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_58213007a1871420).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: ttfGetWeight](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L103)

- [`document\pdf\ttfIsFixedPitch`](../../docs/core_catalog/bindings/document.lm2#L102487)

  **Форма вызова [`ttfIsFixedPitch`](../../docs/core_catalog/bindings/document.lm2#L102487):**

  ```lm2
  document\pdf\pdfio\ttfIsFixedPitch(input_font)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ttf.c:796](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-796)

  Источник: [ttf.h:105](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L105)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_977f09f213b685a7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: ttfIsFixedPitch](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L105)

<a id="purpose-pages"></a>
## Страницы и размеры

Страницу создают с размерами и областью содержимого, затем добавляют в документ. Номер страницы, её ширина и высота относятся к странице; размер PDF-массива считает элементы отдельного объекта.

| Аргументы | Назначение и использование |
| --- | --- |
| `pdf`, `page`, `font`, `dict`, `a`, `st` | Документ, страница, PDF-объект, словарь/массив, поток содержимого или шрифт. Эти объекты создаются в контексте соответствующего документа. |
| `width`, `height` | Координаты и размеры в пространстве страницы PDF. Display_width/display_height задают размер размещения изображения отдельно от его пиксельных размеров. |
| `n`, `srcpage`, `dict`, `degrees`, `decode`, `ch` | Номер/исходная страница, словарь параметров и угол поворота. Decode выбирает декодирование открываемого потока страницы, ch используется для ширины символа. |

- [`document\pdf\pdf_append_page`](../../docs/core_catalog/bindings/document.lm2#L99983)

  Добавить новую страницу в данный PDF-файл

  **Результат:** новый object страницы

  **Форма вызова [`pdf_append_page`](../../docs/core_catalog/bindings/document.lm2#L99983):**

  ```lm2
  document\pdf\pdfgen\pdf_append_page(input_pdf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfgen.c:816](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-816)

  Источник: [pdfgen.h:251](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L251) · [pdfgen.h:256](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L256)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_pdfgen.ru.md#method-capi_268c763fd31be329).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfgen: pdf_append_page](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L256)

- [`document\pdf\pdf_height`](../../docs/core_catalog/bindings/document.lm2#L99964)

  Получает высоту документа PDF.

  **Результат:** высота документа PDF (в пунктах)

  **Форма вызова [`pdf_height`](../../docs/core_catalog/bindings/document.lm2#L99964):**

  ```lm2
  document\pdf\pdfgen\pdf_height(input_pdf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfgen.c:758](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-758)

  Источник: [pdfgen.h:237](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L237) · [pdfgen.h:242](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L242)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_pdfgen.ru.md#method-capi_0664010e65fe2217).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfgen: pdf_height](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L242)

- [`document\pdf\pdf_page_set_size`](../../docs/core_catalog/bindings/document.lm2#L99620)

  Отрегулируйте ширину/высоту конкретной страницы

  **Результат:** < 0 в случае неудачи, 0 в случае успеха.

  **Форма вызова [`pdf_page_set_size`](../../docs/core_catalog/bindings/document.lm2#L99620):**

  ```lm2
  document\pdf\pdfgen\pdf_page_set_size(input_pdf input_page input_width input_height)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfgen.c:831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-831)

  Источник: [pdfgen.h:258](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L258) · [pdfgen.h:266](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L266)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_pdfgen.ru.md#method-capi_6c560ee1679af1ca).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfgen: pdf_page_set_size](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L266)

- [`document\pdf\pdf_width`](../../docs/core_catalog/bindings/document.lm2#L99971)

  Получает ширину документа PDF.

  **Результат:** ширина документа PDF (в пунктах)

  **Форма вызова [`pdf_width`](../../docs/core_catalog/bindings/document.lm2#L99971):**

  ```lm2
  document\pdf\pdfgen\pdf_width(input_pdf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfgen.c:753](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-753)

  Источник: [pdfgen.h:244](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L244) · [pdfgen.h:249](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L249)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_pdfgen.ru.md#method-capi_69504dbf1022ce9e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfgen: pdf_width](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L249)

- [`document\pdf\pdfioArrayGetSize`](../../docs/core_catalog/bindings/document.lm2#L102114)

  **Форма вызова [`pdfioArrayGetSize`](../../docs/core_catalog/bindings/document.lm2#L102114):**

  ```lm2
  document\pdf\pdfio\pdfioArrayGetSize(input_a)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-array.c:545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-545)

  Источник: [pdfio.h:151](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L151)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_98004f45defe6c26).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioArrayGetSize](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L151)

- [`document\pdf\pdfioContentMatrixRotate`](../../docs/core_catalog/bindings/document.lm2#L101347)

  **Форма вызова [`pdfioContentMatrixRotate`](../../docs/core_catalog/bindings/document.lm2#L101347):**

  ```lm2
  document\pdf\pdfio\pdfioContentMatrixRotate(input_st input_degrees)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-content.c:619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-619)

  Источник: [pdfio-content.h:79](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L79) · [pdfio-content.c:621](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L621)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_2403ecd85f2ab93d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioContentMatrixRotate](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L79)

- [`document\pdf\pdfioFileCreatePage`](../../docs/core_catalog/bindings/document.lm2#L101022)

  TODO: Добавить номер, array, string и т. д. версии pdfioFileCreateObject?

  **Форма вызова [`pdfioFileCreatePage`](../../docs/core_catalog/bindings/document.lm2#L101022):**

  ```lm2
  document\pdf\pdfio\pdfioFileCreatePage(input_pdf input_dict)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-file.c:513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-513)

  Источник: [pdfio.h:193](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L193) · [pdfio.h:194](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L194)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_74341e051cc26654).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioFileCreatePage](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L194)

- [`document\pdf\pdfioFileGetNumPages`](../../docs/core_catalog/bindings/document.lm2#L102237)

  **Форма вызова [`pdfioFileGetNumPages`](../../docs/core_catalog/bindings/document.lm2#L102237):**

  ```lm2
  document\pdf\pdfio\pdfioFileGetNumPages(input_pdf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-file.c:965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-965)

  Источник: [pdfio.h:208](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L208)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_0f84f2a6e707f7fe).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioFileGetNumPages](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L208)

- [`document\pdf\pdfioFileGetPage`](../../docs/core_catalog/bindings/document.lm2#L101087)

  **Форма вызова [`pdfioFileGetPage`](../../docs/core_catalog/bindings/document.lm2#L101087):**

  ```lm2
  document\pdf\pdfio\pdfioFileGetPage(input_pdf input_n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-file.c:991](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-991)

  Источник: [pdfio.h:210](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L210) · [pdfio-file.c:992](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L992)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_2ab1f53e766b754d).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioFileGetPage](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L210)

- [`document\pdf\pdfioPageCopy`](../../docs/core_catalog/bindings/document.lm2#L101069)

  **Форма вызова [`pdfioPageCopy`](../../docs/core_catalog/bindings/document.lm2#L101069):**

  ```lm2
  document\pdf\pdfio\pdfioPageCopy(input_pdf input_srcpage)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-page.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-page.c&lang=ru#line-25)

  Источник: [pdfio.h:240](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L240) · [pdfio-page.c:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-page.c#L25)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_3083fee127addc05).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioPageCopy](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L240)

- [`document\pdf\pdfioPageGetNumStreams`](../../docs/core_catalog/bindings/document.lm2#L102350)

  **Форма вызова [`pdfioPageGetNumStreams`](../../docs/core_catalog/bindings/document.lm2#L102350):**

  ```lm2
  document\pdf\pdfio\pdfioPageGetNumStreams(input_page)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-page.c:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-page.c&lang=ru#line-141)

  Источник: [pdfio.h:241](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L241) · [pdfio-page.c:142](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-page.c#L142)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_1e072020267469b5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioPageGetNumStreams](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L241)

- [`document\pdf\pdfioPageOpenStream`](../../docs/core_catalog/bindings/document.lm2#L101243)

  **Форма вызова [`pdfioPageOpenStream`](../../docs/core_catalog/bindings/document.lm2#L101243):**

  ```lm2
  document\pdf\pdfio\pdfioPageOpenStream(input_page input_n input_decode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-page.c:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-page.c&lang=ru#line-162)

  Источник: [pdfio.h:242](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L242) · [pdfio-page.c:165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-page.c#L165)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_efb75499db865525).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioPageOpenStream](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L242)

- [`document\pdf\ttfGetCapHeight`](../../docs/core_catalog/bindings/document.lm2#L102458)

  **Форма вызова [`ttfGetCapHeight`](../../docs/core_catalog/bindings/document.lm2#L102458):**

  ```lm2
  document\pdf\pdfio\ttfGetCapHeight(input_font)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ttf.c:493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-493)

  Источник: [ttf.h:89](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L89)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_758866442027eea6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: ttfGetCapHeight](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L89)

- [`document\pdf\ttfGetWidth`](../../docs/core_catalog/bindings/document.lm2#L101890)

  **Форма вызова [`ttfGetWidth`](../../docs/core_catalog/bindings/document.lm2#L101890):**

  ```lm2
  document\pdf\pdfio\ttfGetWidth(input_font input_ch)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ttf.c:761](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-761)

  Источник: [ttf.h:102](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L102) · [ttf.c:762](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/ttf.c#L762)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_50a773a03e338300).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: ttfGetWidth](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L102)

- [`document\pdf\ttfGetXHeight`](../../docs/core_catalog/bindings/document.lm2#L102478)

  **Форма вызова [`ttfGetXHeight`](../../docs/core_catalog/bindings/document.lm2#L102478):**

  ```lm2
  document\pdf\pdfio\ttfGetXHeight(input_font)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ttf.c:785](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-785)

  Источник: [ttf.h:104](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L104)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_46f241ec40a24c41).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: ttfGetXHeight](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L104)

<a id="example-capi_69504dbf1022ce9e"></a>
### Шаблон вызова: `document\pdf\pdf_width`

Чтение заданной ширины ещё не сохранённого документа размером 300 × 200 пунктов.

Для этого вызова вызывающий код подготавливает значения DATA, описанные ниже. Шаблон использует уже созданные нативные ресурсы и буферы; их время жизни охватывает вызов.

```lm2
Examples:
    usage:
        @document\pdf\pdfgen\const_struct_pdf_doc: pdf
        return: float
        run:
            return: document\pdf\pdf_width(pdf)
```

Нативные входы этого примера:

| Аргумент | Значение и смысл |
| --- | --- |
| `pdf` | A live pdf_doc successfully created with width 300.0 and height 200.0 points; no output file is opened. |

Условия этого примера:

- Keep the document alive through the query and release it with pdf_destroy afterward.

Проверка ожидает нативный результат: `300.0`.

[Пример LMX](../../docs/core_catalog/bindings/documents_pdfgen.help.lm2#L47) · [Проверка LMX](../../docs/core_catalog/bindings/documents_pdfgen.help.lm2#L60)

Статус исполнения проверок: `NOT_RUN`.

<a id="example-capi_98004f45defe6c26"></a>
### Шаблон вызова: `document\pdf\pdfioArrayGetSize`

Подсчёт двух числовых значений в PDF-массиве.

Для этого вызова вызывающий код подготавливает значения DATA, описанные ниже. Шаблон использует уже созданные нативные ресурсы и буферы; их время жизни охватывает вызов.

```lm2
Examples:
    usage:
        @document\pdf\pdfio\pdfio_array_t: a
        return: size_t
        run:
            return: document\pdf\pdfioArrayGetSize(a)
```

Нативные входы этого примера:

| Аргумент | Значение и смысл |
| --- | --- |
| `a` | A pdfio_array_t created in a live fixture-owned pdfio_file_t, with two successful pdfioArrayAppendNumber operations for 1 and 2. |

Условия этого примера:

- Use an isolated in-memory or disposable output fixture and verify both append operations before calling the accessor.
- The array belongs to its PDFio file; keep that file open through the call and release the file through PDFio after the test.

Проверка ожидает нативный результат: `2`.

[Пример LMX](../../docs/core_catalog/bindings/pdf_extra_pdfio.help.lm2#L48) · [Проверка LMX](../../docs/core_catalog/bindings/pdf_extra_pdfio.help.lm2#L61)

Статус исполнения проверок: `NOT_RUN`.

<a id="purpose-text"></a>
## Текст и шрифты

Для текста выбирают шрифт, размер и параметры размещения, затем записывают строки. Измерение ширины помогает выравниванию и переносу; кодировка строки определяется выбранным текстовым интерфейсом.

| Аргументы | Назначение и использование |
| --- | --- |
| `st`, `pdf`, `font`, `dict`, `page`, `a`, `obj` | Документ, страница, PDF-объект, словарь/массив, поток содержимого или шрифт. Эти объекты создаются в контексте соответствующего документа. |
| `tx`, `ty`, `xoff`, `yoff`, `height` | Координаты и размеры в пространстве страницы PDF. Display_width/display_height задают размер размещения изображения отдельно от его пиксельных размеров. |
| `unicode`, `font`, `s`, `size`, `name`, `text`, `spacing`, `font_name` | Шрифт, текст, размер и параметры расположения. Wrap_width ограничивает перенос, align выбирает выравнивание, text_width принимает рассчитанную ширину. |

- [`document\pdf\pdf_add_text`](../../docs/core_catalog/bindings/document.lm2#L99565)

  Добавьте текстовую string в документ

  **Результат:** 0 в случае успеха, < 0 в случае неудачи.

  **Форма вызова [`pdf_add_text`](../../docs/core_catalog/bindings/document.lm2#L99565):**

  ```lm2
  document\pdf\pdfgen\pdf_add_text(input_pdf input_page input_text input_size input_xoff input_yoff input_colour)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfgen.c:1338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-1338)

  Источник: [pdfgen.h:285](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L285) · [pdfgen.h:296](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L296)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_pdfgen.ru.md#method-capi_030ad8ee2780a076).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Типографика](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfgen: pdf_add_text](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L296)

- [`document\pdf\pdf_add_text_wrap`](../../docs/core_catalog/bindings/document.lm2#L99541)

  Добавьте в документ текстовую string, перенеся ее, если она слишком длинная.

  **Результат:** < 0 в случае неудачи, >= 0 в случае успеха.

  **Форма вызова [`pdf_add_text_wrap`](../../docs/core_catalog/bindings/document.lm2#L99541):**

  ```lm2
  document\pdf\pdfgen\pdf_add_text_wrap(input_pdf input_page input_text input_size input_xoff input_yoff input_colour input_wrap_width input_align input_height)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfgen.c:1675](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-1675)

  Источник: [pdfgen.h:300](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L300) · [pdfgen.h:315](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L315)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_pdfgen.ru.md#method-capi_8fc3a9675c1fc27c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Типографика](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfgen: pdf_add_text_wrap](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L315)

- [`document\pdf\pdf_get_font_text_width`](../../docs/core_catalog/bindings/document.lm2#L99497)

  Вычислить ширину заданной string в текущем шрифте

  **Результат:** < 0 в случае неудачи, 0 в случае успеха.

  **Форма вызова [`pdf_get_font_text_width`](../../docs/core_catalog/bindings/document.lm2#L99497):**

  ```lm2
  document\pdf\pdfgen\pdf_get_font_text_width(input_pdf input_font_name input_text input_size input_text_width)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfgen.c:1654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-1654)

  Источник: [pdfgen.h:220](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L220) · [pdfgen.h:234](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L234)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_pdfgen.ru.md#method-capi_c6041e80ea268b49).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Типографика](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfgen: pdf_get_font_text_width](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L234)

- [`document\pdf\pdf_set_font`](../../docs/core_catalog/bindings/document.lm2#L99475)

  Устанавливает шрифт, используемый для текстовых object. Значением по умолчанию является Times-Roman, если эта function не вызывается. Примечание. Выбор шрифта должен быть выполнен до вывода текста и останется до тех пор, пока pdf_set_font не будет вызван снова.

  **Результат:** < 0 в случае неудачи, 0 в случае успеха.

  **Форма вызова [`pdf_set_font`](../../docs/core_catalog/bindings/document.lm2#L99475):**

  ```lm2
  document\pdf\pdfgen\pdf_set_font(input_pdf input_font)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfgen.c:789](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-789)

  Источник: [pdfgen.h:205](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L205) · [pdfgen.h:218](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L218)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_pdfgen.ru.md#method-capi_5281e01e5fb4f699).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Типографика](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfgen: pdf_set_font](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L218)

- [`document\pdf\pdfioArrayAppendString`](../../docs/core_catalog/bindings/document.lm2#L100218)

  **Форма вызова [`pdfioArrayAppendString`](../../docs/core_catalog/bindings/document.lm2#L100218):**

  ```lm2
  document\pdf\pdfio\pdfioArrayAppendString(input_a input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-array.c:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-232)

  Источник: [pdfio.h:140](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L140) · [pdfio-array.c:233](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-array.c#L233)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_d88155222432ef01).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioArrayAppendString](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L140)

- [`document\pdf\pdfioArrayGetString`](../../docs/core_catalog/bindings/document.lm2#L100309)

  **Форма вызова [`pdfioArrayGetString`](../../docs/core_catalog/bindings/document.lm2#L100309):**

  ```lm2
  document\pdf\pdfio\pdfioArrayGetString(input_a input_n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-array.c:580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-580)

  Источник: [pdfio.h:152](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L152) · [pdfio-array.c:580](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-array.c#L580)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_ad8f8df992374a2f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioArrayGetString](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L152)

- [`document\pdf\pdfioContentSetTextCharacterSpacing`](../../docs/core_catalog/bindings/document.lm2#L101442)

  **Форма вызова [`pdfioContentSetTextCharacterSpacing`](../../docs/core_catalog/bindings/document.lm2#L101442):**

  ```lm2
  document\pdf\pdfio\pdfioContentSetTextCharacterSpacing(input_st input_spacing)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-content.c:1066](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1066)

  Источник: [pdfio-content.h:110](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L110) · [pdfio-content.c:1068](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1068)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_6401884f7c91839b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Типографика](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioContentSetTextCharacterSpacing](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L110)

- [`document\pdf\pdfioContentSetTextFont`](../../docs/core_catalog/bindings/document.lm2#L101286)

  **Форма вызова [`pdfioContentSetTextFont`](../../docs/core_catalog/bindings/document.lm2#L101286):**

  ```lm2
  document\pdf\pdfio\pdfioContentSetTextFont(input_st input_name input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-content.c:1079](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1079)

  Источник: [pdfio-content.h:111](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L111) · [pdfio-content.c:1081](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1081)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_03b7d4f811c0fc36).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Типографика](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioContentSetTextFont](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L111)

- [`document\pdf\pdfioContentSetTextLeading`](../../docs/core_catalog/bindings/document.lm2#L101398)

  **Форма вызова [`pdfioContentSetTextLeading`](../../docs/core_catalog/bindings/document.lm2#L101398):**

  ```lm2
  document\pdf\pdfio\pdfioContentSetTextLeading(input_st input_leading)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-content.c:1093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1093)

  Источник: [pdfio-content.h:112](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L112) · [pdfio-content.c:1095](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1095)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_29f7c0baad9d8d47).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Типографика](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioContentSetTextLeading](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L112)

- [`document\pdf\pdfioContentSetTextMatrix`](../../docs/core_catalog/bindings/document.lm2#L101803)

  **Форма вызова [`pdfioContentSetTextMatrix`](../../docs/core_catalog/bindings/document.lm2#L101803):**

  ```lm2
  document\pdf\pdfio\pdfioContentSetTextMatrix(input_st input_m)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-content.c:1106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1106)

  Источник: [pdfio-content.h:113](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L113) · [pdfio-content.c:1108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1108)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_4da7e77588c4850a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Типографика](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioContentSetTextMatrix](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L113)

- [`document\pdf\pdfioContentSetTextRenderingMode`](../../docs/core_catalog/bindings/document.lm2#L101815)

  **Форма вызова [`pdfioContentSetTextRenderingMode`](../../docs/core_catalog/bindings/document.lm2#L101815):**

  ```lm2
  document\pdf\pdfio\pdfioContentSetTextRenderingMode(input_st input_mode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-content.c:1119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1119)

  Источник: [pdfio-content.h:114](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L114) · [pdfio-content.c:1121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1121)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_3f51cac8b6bee61d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Типографика](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioContentSetTextRenderingMode](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L114)

- [`document\pdf\pdfioContentSetTextRise`](../../docs/core_catalog/bindings/document.lm2#L101431)

  **Форма вызова [`pdfioContentSetTextRise`](../../docs/core_catalog/bindings/document.lm2#L101431):**

  ```lm2
  document\pdf\pdfio\pdfioContentSetTextRise(input_st input_rise)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-content.c:1132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1132)

  Источник: [pdfio-content.h:115](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L115) · [pdfio-content.c:1134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1134)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_50dd6ba19cf64f1c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Типографика](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioContentSetTextRise](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L115)

- [`document\pdf\pdfioContentSetTextWordSpacing`](../../docs/core_catalog/bindings/document.lm2#L101448)

  **Форма вызова [`pdfioContentSetTextWordSpacing`](../../docs/core_catalog/bindings/document.lm2#L101448):**

  ```lm2
  document\pdf\pdfio\pdfioContentSetTextWordSpacing(input_st input_spacing)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-content.c:1145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1145)

  Источник: [pdfio-content.h:116](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L116) · [pdfio-content.c:1147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1147)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_27099eb5337c6964).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Типографика](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioContentSetTextWordSpacing](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L116)

- [`document\pdf\pdfioContentSetTextXScaling`](../../docs/core_catalog/bindings/document.lm2#L101420)

  **Форма вызова [`pdfioContentSetTextXScaling`](../../docs/core_catalog/bindings/document.lm2#L101420):**

  ```lm2
  document\pdf\pdfio\pdfioContentSetTextXScaling(input_st input_percent)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-content.c:1158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1158)

  Источник: [pdfio-content.h:117](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L117) · [pdfio-content.c:1160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1160)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_2ba44347923507e0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Типографика](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioContentSetTextXScaling](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L117)

- [`document\pdf\pdfioContentTextBegin`](../../docs/core_catalog/bindings/document.lm2#L102390)

  **Форма вызова [`pdfioContentTextBegin`](../../docs/core_catalog/bindings/document.lm2#L102390):**

  ```lm2
  document\pdf\pdfio\pdfioContentTextBegin(input_st)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-content.c:1182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1182)

  Источник: [pdfio-content.h:119](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L119) · [pdfio-content.c:1183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1183)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_bd3e56e483ff65c1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Типографика](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioContentTextBegin](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L119)

- [`document\pdf\pdfioContentTextEnd`](../../docs/core_catalog/bindings/document.lm2#L102395)

  **Форма вызова [`pdfioContentTextEnd`](../../docs/core_catalog/bindings/document.lm2#L102395):**

  ```lm2
  document\pdf\pdfio\pdfioContentTextEnd(input_st)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-content.c:1194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1194)

  Источник: [pdfio-content.h:120](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L120)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_08756c8eda5dfd77).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Типографика](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioContentTextEnd](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L120)

- [`document\pdf\pdfioContentTextMeasure`](../../docs/core_catalog/bindings/document.lm2#L101205)

  **Форма вызова [`pdfioContentTextMeasure`](../../docs/core_catalog/bindings/document.lm2#L101205):**

  ```lm2
  document\pdf\pdfio\pdfioContentTextMeasure(input_font input_s input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-content.c:1211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1211)

  Источник: [pdfio-content.h:121](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L121) · [pdfio-content.c:1212](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1212)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_7c49212f4010fba2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Типографика](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioContentTextMeasure](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L121)

- [`document\pdf\pdfioContentTextMoveLine`](../../docs/core_catalog/bindings/document.lm2#L101493)

  **Форма вызова [`pdfioContentTextMoveLine`](../../docs/core_catalog/bindings/document.lm2#L101493):**

  ```lm2
  document\pdf\pdfio\pdfioContentTextMoveLine(input_st input_tx input_ty)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-content.c:1339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1339)

  Источник: [pdfio-content.h:122](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L122) · [pdfio-content.c:1340](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1340)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_2a9729c147729077).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Типографика](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioContentTextMoveLine](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L122)

- [`document\pdf\pdfioContentTextMoveTo`](../../docs/core_catalog/bindings/document.lm2#L101500)

  **Форма вызова [`pdfioContentTextMoveTo`](../../docs/core_catalog/bindings/document.lm2#L101500):**

  ```lm2
  document\pdf\pdfio\pdfioContentTextMoveTo(input_st input_tx input_ty)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-content.c:1353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1353)

  Источник: [pdfio-content.h:123](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L123) · [pdfio-content.c:1354](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1354)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_103b6013ebcf958c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Типографика](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioContentTextMoveTo](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L123)

- [`document\pdf\pdfioContentTextNewLine`](../../docs/core_catalog/bindings/document.lm2#L102400)

  **Форма вызова [`pdfioContentTextNewLine`](../../docs/core_catalog/bindings/document.lm2#L102400):**

  ```lm2
  document\pdf\pdfio\pdfioContentTextNewLine(input_st)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-content.c:1369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1369)

  Источник: [pdfio-content.h:124](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L124) · [pdfio-content.c:1370](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1370)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_24b7490dcaf81833).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Типографика](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioContentTextNewLine](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L124)

- [`document\pdf\pdfioContentTextNewLineShow`](../../docs/core_catalog/bindings/document.lm2#L101693)

  **Форма вызова [`pdfioContentTextNewLineShow`](../../docs/core_catalog/bindings/document.lm2#L101693):**

  ```lm2
  document\pdf\pdfio\pdfioContentTextNewLineShow(input_st input_ws input_cs input_unicode input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-content.c:1402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1402)

  Источник: [pdfio-content.h:125](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L125) · [pdfio-content.c:1405](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1405)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_239f77af6a6b69bf).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Типографика](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioContentTextNewLineShow](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L125)

- [`document\pdf\pdfioContentTextNewLineShowf`](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_5b95c2427c2d51dc)

  **Форма вызова `pdfioContentTextNewLineShowf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [pdfio-content.c:1452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1452)

  Источник: [pdfio-content.h:126](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L126) · [pdfio-content.c:1455](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1455)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_5b95c2427c2d51dc).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Типографика](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioContentTextNewLineShowf](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L126)

- [`document\pdf\pdfioContentTextNextLine`](../../docs/core_catalog/bindings/document.lm2#L102405)

  **Форма вызова [`pdfioContentTextNextLine`](../../docs/core_catalog/bindings/document.lm2#L102405):**

  ```lm2
  document\pdf\pdfio\pdfioContentTextNextLine(input_st)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-content.c:1383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1383)

  Источник: [pdfio-content.h:127](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L127) · [pdfio-content.c:1384](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1384)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_75cd13b37193d279).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Типографика](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioContentTextNextLine](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L127)

- [`document\pdf\pdfioContentTextShow`](../../docs/core_catalog/bindings/document.lm2#L101743)

  **Форма вызова [`pdfioContentTextShow`](../../docs/core_catalog/bindings/document.lm2#L101743):**

  ```lm2
  document\pdf\pdfio\pdfioContentTextShow(input_st input_unicode input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-content.c:1483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1483)

  Источник: [pdfio-content.h:128](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L128) · [pdfio-content.c:1486](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1486)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_56b6686b30dd04be).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Типографика](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioContentTextShow](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L128)

- [`document\pdf\pdfioContentTextShowJustified`](../../docs/core_catalog/bindings/document.lm2#L101761)

  **Форма вызова [`pdfioContentTextShowJustified`](../../docs/core_catalog/bindings/document.lm2#L101761):**

  ```lm2
  document\pdf\pdfio\pdfioContentTextShowJustified(input_st input_unicode input_num_fragments input_offsets input_fragments)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-content.c:1549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1549)

  Источник: [pdfio-content.h:130](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L130) · [pdfio-content.c:1554](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1554)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_55c177b6b7717180).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Типографика](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioContentTextShowJustified](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L130)

- [`document\pdf\pdfioContentTextShowf`](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_65eedb18d8721ca4)

  **Форма вызова `pdfioContentTextShowf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [pdfio-content.c:1512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1512)

  Источник: [pdfio-content.h:129](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L129) · [pdfio-content.c:1515](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1515)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_65eedb18d8721ca4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Типографика](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioContentTextShowf](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L129)

- [`document\pdf\pdfioDictGetString`](../../docs/core_catalog/bindings/document.lm2#L100436)

  **Форма вызова [`pdfioDictGetString`](../../docs/core_catalog/bindings/document.lm2#L100436):**

  ```lm2
  document\pdf\pdfio\pdfioDictGetString(input_dict input_key)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-dict.c:523](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-523)

  Источник: [pdfio.h:170](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L170) · [pdfio-dict.c:523](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L523)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_450b4d135b979dfd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioDictGetString](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L170)

- [`document\pdf\pdfioDictSetString`](../../docs/core_catalog/bindings/document.lm2#L100535)

  **Форма вызова [`pdfioDictSetString`](../../docs/core_catalog/bindings/document.lm2#L100535):**

  ```lm2
  document\pdf\pdfio\pdfioDictSetString(input_dict input_key input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-dict.c:1002](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-1002)

  Источник: [pdfio.h:183](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L183) · [pdfio-dict.c:1002](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L1002)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_0ca0e8a64b666478).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioDictSetString](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L183)

- [`document\pdf\pdfioDictSetStringf`](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_7ded590aebc08b0b)

  **Форма вызова `pdfioDictSetStringf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [pdfio-dict.c:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-1026)

  Источник: [pdfio.h:184](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L184) · [pdfio-dict.c:1027](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L1027)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_7ded590aebc08b0b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioDictSetStringf](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L184)

- [`document\pdf\pdfioFileCreateFontObjFromBase`](../../docs/core_catalog/bindings/document.lm2#L100747)

  **Форма вызова [`pdfioFileCreateFontObjFromBase`](../../docs/core_catalog/bindings/document.lm2#L100747):**

  ```lm2
  document\pdf\pdfio\pdfioFileCreateFontObjFromBase(input_pdf input_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-content.c:1708](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1708)

  Источник: [pdfio-content.h:134](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L134) · [pdfio-content.c:1710](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1710)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_8970ad8773ffa630).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Типографика](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioFileCreateFontObjFromBase](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L134)

- [`document\pdf\pdfioFileCreateFontObjFromData`](../../docs/core_catalog/bindings/document.lm2#L100934)

  **Форма вызова [`pdfioFileCreateFontObjFromData`](../../docs/core_catalog/bindings/document.lm2#L100934):**

  ```lm2
  document\pdf\pdfio\pdfioFileCreateFontObjFromData(input_pdf input_data input_datasize input_unicode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-content.c:1768](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1768)

  Источник: [pdfio-content.h:135](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L135) · [pdfio-content.c:1770](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1770)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_62d9dbc86026d62f).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Типографика](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioFileCreateFontObjFromData](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L135)

- [`document\pdf\pdfioFileCreateFontObjFromFile`](../../docs/core_catalog/bindings/document.lm2#L100864)

  **Форма вызова [`pdfioFileCreateFontObjFromFile`](../../docs/core_catalog/bindings/document.lm2#L100864):**

  ```lm2
  document\pdf\pdfio\pdfioFileCreateFontObjFromFile(input_pdf input_filename input_unicode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-content.c:1843](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1843)

  Источник: [pdfio-content.h:136](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L136) · [pdfio-content.c:1845](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1845)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_541b7818418f4d20).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Типографика](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioFileCreateFontObjFromFile](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L136)

- [`document\pdf\pdfioFileCreateStringObj`](../../docs/core_catalog/bindings/document.lm2#L100775)

  **Форма вызова [`pdfioFileCreateStringObj`](../../docs/core_catalog/bindings/document.lm2#L100775):**

  ```lm2
  document\pdf\pdfio\pdfioFileCreateStringObj(input_pdf input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-file.c:592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-592)

  Источник: [pdfio.h:195](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L195) · [pdfio-file.c:593](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L593)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_abf103b33629f376).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioFileCreateStringObj](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L195)

- [`document\pdf\pdfioPageDictAddFont`](../../docs/core_catalog/bindings/document.lm2#L100648)

  **Форма вызова [`pdfioPageDictAddFont`](../../docs/core_catalog/bindings/document.lm2#L100648):**

  ```lm2
  document\pdf\pdfio\pdfioPageDictAddFont(input_dict input_name input_obj)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-content.c:2379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-2379)

  Источник: [pdfio-content.h:149](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L149) · [pdfio-content.c:2380](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L2380)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_594e29f8a624b1d9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Типографика](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioPageDictAddFont](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L149)

- [`document\pdf\pdfioStreamPutChar`](../../docs/core_catalog/bindings/document.lm2#L101705)

  **Форма вызова [`pdfioStreamPutChar`](../../docs/core_catalog/bindings/document.lm2#L101705):**

  ```lm2
  document\pdf\pdfio\pdfioStreamPutChar(input_st input_ch)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-stream.c:740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=ru#line-740)

  Источник: [pdfio.h:249](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L249) · [pdfio-stream.c:741](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-stream.c#L741)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_9577cb75de8d6e2a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioStreamPutChar](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L249)

- [`document\pdf\pdfioStringCreate`](../../docs/core_catalog/bindings/document.lm2#L100764)

  **Форма вызова [`pdfioStringCreate`](../../docs/core_catalog/bindings/document.lm2#L100764):**

  ```lm2
  document\pdf\pdfio\pdfioStringCreate(input_pdf input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-string.c:717](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-string.c&lang=ru#line-717)

  Источник: [pdfio.h:254](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L254) · [pdfio-string.c:718](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-string.c#L718)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_8f39231666704616).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioStringCreate](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L254)

- [`document\pdf\pdfioStringCreatef`](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_c9bc6f4ed40c468d)

  **Форма вызова `pdfioStringCreatef`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [pdfio-string.c:793](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-string.c&lang=ru#line-793)

  Источник: [pdfio.h:255](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L255) · [pdfio-string.c:795](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-string.c#L795)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_c9bc6f4ed40c468d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioStringCreatef](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L255)

- [`document\pdf\ttfGetMaxChar`](../../docs/core_catalog/bindings/document.lm2#L102468)

  **Форма вызова [`ttfGetMaxChar`](../../docs/core_catalog/bindings/document.lm2#L102468):**

  ```lm2
  document\pdf\pdfio\ttfGetMaxChar(input_font)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ttf.c:672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-672)

  Источник: [ttf.h:95](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L95)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_c1df1181096df88e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: ttfGetMaxChar](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L95)

- [`document\pdf\ttfGetMinChar`](../../docs/core_catalog/bindings/document.lm2#L102473)

  **Форма вызова [`ttfGetMinChar`](../../docs/core_catalog/bindings/document.lm2#L102473):**

  ```lm2
  document\pdf\pdfio\ttfGetMinChar(input_font)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ttf.c:683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-683)

  Источник: [ttf.h:96](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L96)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_80748c972ef52cd0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: ttfGetMinChar](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L96)

- [`document\pdf\ttfGetNumFonts`](../../docs/core_catalog/bindings/document.lm2#L102496)

  **Форма вызова [`ttfGetNumFonts`](../../docs/core_catalog/bindings/document.lm2#L102496):**

  ```lm2
  document\pdf\pdfio\ttfGetNumFonts(input_font)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ttf.c:694](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-694)

  Источник: [ttf.h:97](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L97)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_2dc6f4ffcce21db2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Типографика](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: ttfGetNumFonts](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L97)

<a id="purpose-drawing"></a>
## Графика и цвета

Контур строят из отрезков и кривых, затем обводят или заполняют. Цвет, толщина линии, преобразование координат и clipping задают состояние рисования.

| Аргументы | Назначение и использование |
| --- | --- |
| `st`, `pdf`, `page`, `dict` | Документ, страница, PDF-объект, словарь/массив, поток содержимого или шрифт. Эти объекты создаются в контексте соответствующего документа. |
| `y`, `x`, `width`, `height`, `x1`, `y1`, `x2`, `y2` | Координаты и размеры в пространстве страницы PDF. Display_width/display_height задают размер размещения изображения отдельно от его пиксельных размеров. |
| `colour`, `border_width`, `even_odd`, `fill_colour`, `m`, `stroke_colour`, `stroke_width`, `radius` | Цвета обводки/заливки, толщина и геометрия контура. Матрица/масштабы меняют координаты, even_odd выбирает правило заливки. |
| `g`, `r`, `b`, `num_colors`, `name`, `c`, `m`, `k` | Компоненты RGB/CMYK, параметры цветового пространства или массив команд рисования с числом операций. |

- [`document\pdf\pdf_add_barcode`](../../docs/core_catalog/bindings/document.lm2#L99928)

  Добавьте штрих-код в документ

  **Результат:** < 0 в случае неудачи, >= 0 в случае успеха.

  **Форма вызова [`pdf_add_barcode`](../../docs/core_catalog/bindings/document.lm2#L99928):**

  ```lm2
  document\pdf\pdfgen\pdf_add_barcode(input_pdf input_page input_code input_x input_y input_width input_height input_string input_colour)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfgen.c:2237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-2237)

  Источник: [pdfgen.h:507](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L507) · [pdfgen.h:520](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L520)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_pdfgen.ru.md#method-capi_2c32cb1db1b808a6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfgen: pdf_add_barcode](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L520)

- [`document\pdf\pdf_add_circle`](../../docs/core_catalog/bindings/document.lm2#L99881)

  Добавьте круг в документ

  **Результат:** 0 в случае успеха, < 0 в случае неудачи.

  **Форма вызова [`pdf_add_circle`](../../docs/core_catalog/bindings/document.lm2#L99881):**

  ```lm2
  document\pdf\pdfgen\pdf_add_circle(input_pdf input_page input_x input_y input_radius input_width input_colour input_fill_colour)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfgen.c:1948](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-1948)

  Источник: [pdfgen.h:408](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L408) · [pdfgen.h:420](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L420)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_pdfgen.ru.md#method-capi_b30090617c8d9753).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfgen: pdf_add_circle](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L420)

- [`document\pdf\pdf_add_custom_path`](../../docs/core_catalog/bindings/document.lm2#L99952)

  Добавьте собственный путь к документу

  **Результат:** 0 в случае успеха, < 0 в случае неудачи.

  **Форма вызова [`pdf_add_custom_path`](../../docs/core_catalog/bindings/document.lm2#L99952):**

  ```lm2
  document\pdf\pdfgen\pdf_add_custom_path(input_pdf input_page input_operations input_operation_count input_stroke_width input_stroke_colour input_fill_colour)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfgen.c:1840](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-1840)

  Источник: [pdfgen.h:375](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L375) · [pdfgen.h:386](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L386)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_pdfgen.ru.md#method-capi_ca42ffc3b9d6c9a9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfgen: pdf_add_custom_path](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L386)

- [`document\pdf\pdf_add_filled_polygon`](../../docs/core_catalog/bindings/document.lm2#L99589)

  Добавьте в документ заполненный многоугольник

  **Результат:** 0 в случае успеха, < 0 в случае неудачи.

  **Форма вызова [`pdf_add_filled_polygon`](../../docs/core_catalog/bindings/document.lm2#L99589):**

  ```lm2
  document\pdf\pdfgen\pdf_add_filled_polygon(input_pdf input_page input_x input_y input_count input_border_width input_colour)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfgen.c:2013](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-2013)

  Источник: [pdfgen.h:471](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L471) · [pdfgen.h:482](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L482)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_pdfgen.ru.md#method-capi_75e90b0934ed70ed).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfgen: pdf_add_filled_polygon](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L482)

- [`document\pdf\pdf_add_filled_rectangle`](../../docs/core_catalog/bindings/document.lm2#L99841)

  Добавьте в документ закрашенный прямоугольник

  **Результат:** 0 в случае успеха, < 0 в случае неудачи.

  **Форма вызова [`pdf_add_filled_rectangle`](../../docs/core_catalog/bindings/document.lm2#L99841):**

  ```lm2
  document\pdf\pdfgen\pdf_add_filled_rectangle(input_pdf input_page input_x input_y input_width input_height input_border_width input_colour)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfgen.c:1974](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-1974)

  Источник: [pdfgen.h:440](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L440) · [pdfgen.h:452](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L452)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_pdfgen.ru.md#method-capi_b2271a8e19431571).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfgen: pdf_add_filled_rectangle](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L452)

- [`document\pdf\pdf_add_line`](../../docs/core_catalog/bindings/document.lm2#L99816)

  Добавьте строку в документ

  **Результат:** 0 в случае успеха, < 0 в случае неудачи.

  **Форма вызова [`pdf_add_line`](../../docs/core_catalog/bindings/document.lm2#L99816):**

  ```lm2
  document\pdf\pdfgen\pdf_add_line(input_pdf input_page input_x1 input_y1 input_x2 input_y2 input_width input_colour)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfgen.c:1786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-1786)

  Источник: [pdfgen.h:320](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L320) · [pdfgen.h:332](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L332)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_pdfgen.ru.md#method-capi_02378b6a48c3d7be).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfgen: pdf_add_line](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L332)

- [`document\pdf\pdf_add_rectangle`](../../docs/core_catalog/bindings/document.lm2#L99855)

  Добавьте контурный прямоугольник в документ

  **Результат:** 0 в случае успеха, < 0 в случае неудачи.

  **Форма вызова [`pdf_add_rectangle`](../../docs/core_catalog/bindings/document.lm2#L99855):**

  ```lm2
  document\pdf\pdfgen\pdf_add_rectangle(input_pdf input_page input_x input_y input_width input_height input_border_width input_colour)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfgen.c:1956](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-1956)

  Источник: [pdfgen.h:424](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L424) · [pdfgen.h:436](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L436)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_pdfgen.ru.md#method-capi_0fc9f8b49fc9e63b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfgen: pdf_add_rectangle](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L436)

- [`document\pdf\pdf_add_rgb24`](../../docs/core_catalog/bindings/document.lm2#L99766)

  Добавьте в документ необработанный buffer 24 bit на пиксель RGB в качестве изображения.

  **Результат:** < 0 в случае неудачи, >= 0 в случае успеха.

  **Форма вызова [`pdf_add_rgb24`](../../docs/core_catalog/bindings/document.lm2#L99766):**

  ```lm2
  document\pdf\pdfgen\pdf_add_rgb24(input_pdf input_page input_x input_y input_display_width input_display_height input_data input_width input_height)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfgen.c:2502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-2502)

  Источник: [pdfgen.h:541](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L541) · [pdfgen.h:554](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L554)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_pdfgen.ru.md#method-capi_61b9e555f702f33d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfgen: pdf_add_rgb24](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L554)

- [`document\pdf\pdfioArrayCreateColorFromICCObj`](../../docs/core_catalog/bindings/document.lm2#L101047)

  function...

  **Форма вызова [`pdfioArrayCreateColorFromICCObj`](../../docs/core_catalog/bindings/document.lm2#L101047):**

  ```lm2
  document\pdf\pdfio\pdfioArrayCreateColorFromICCObj(input_pdf input_icc_object)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-content.c:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-200)

  Источник: [pdfio-content.h:60](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L60) · [pdfio-content.h:65](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L65)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_6a19a7e1fd01e939).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioArrayCreateColorFromICCObj](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L65)

- [`document\pdf\pdfioArrayCreateColorFromMatrix`](../../docs/core_catalog/bindings/document.lm2#L101130)

  **Форма вызова [`pdfioArrayCreateColorFromMatrix`](../../docs/core_catalog/bindings/document.lm2#L101130):**

  ```lm2
  document\pdf\pdfio\pdfioArrayCreateColorFromMatrix(input_pdf input_num_colors input_gamma input_matrix input_white_point)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-content.c:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-227)

  Источник: [pdfio-content.h:66](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L66) · [pdfio-content.c:230](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L230)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_0cc06e5fcf141931).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioArrayCreateColorFromMatrix](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L66)

- [`document\pdf\pdfioArrayCreateColorFromPalette`](../../docs/core_catalog/bindings/document.lm2#L101112)

  **Форма вызова [`pdfioArrayCreateColorFromPalette`](../../docs/core_catalog/bindings/document.lm2#L101112):**

  ```lm2
  document\pdf\pdfio\pdfioArrayCreateColorFromPalette(input_pdf input_num_colors input_colors)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-content.c:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-313)

  Источник: [pdfio-content.h:67](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L67) · [pdfio-content.c:316](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L316)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_d8c292ef14facb46).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioArrayCreateColorFromPalette](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L67)

- [`document\pdf\pdfioArrayCreateColorFromPrimaries`](../../docs/core_catalog/bindings/document.lm2#L101160)

  **Форма вызова [`pdfioArrayCreateColorFromPrimaries`](../../docs/core_catalog/bindings/document.lm2#L101160):**

  ```lm2
  document\pdf\pdfio\pdfioArrayCreateColorFromPrimaries(input_pdf input_num_colors input_gamma input_wx input_wy input_rx input_ry input_gx input_gy input_bx input_by)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-content.c:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-343)

  Источник: [pdfio-content.h:68](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L68) · [pdfio-content.c:353](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L353)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_c0d0ef9dd3498f50).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioArrayCreateColorFromPrimaries](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L68)

- [`document\pdf\pdfioArrayCreateColorFromStandard`](../../docs/core_catalog/bindings/document.lm2#L101174)

  **Форма вызова [`pdfioArrayCreateColorFromStandard`](../../docs/core_catalog/bindings/document.lm2#L101174):**

  ```lm2
  document\pdf\pdfio\pdfioArrayCreateColorFromStandard(input_pdf input_num_colors input_cs)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-content.c:419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-419)

  Источник: [pdfio-content.h:69](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L69) · [pdfio-content.c:422](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L422)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_b18764a8e7aae02e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioArrayCreateColorFromStandard](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L69)

- [`document\pdf\pdfioContentClip`](../../docs/core_catalog/bindings/document.lm2#L101717)

  **Форма вызова [`pdfioContentClip`](../../docs/core_catalog/bindings/document.lm2#L101717):**

  ```lm2
  document\pdf\pdfio\pdfioContentClip(input_st input_even_odd)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-content.c:529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-529)

  Источник: [pdfio-content.h:73](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L73) · [pdfio-content.c:531](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L531)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_736ccbbdc5748892).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioContentClip](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L73)

- [`document\pdf\pdfioContentFill`](../../docs/core_catalog/bindings/document.lm2#L101723)

  **Форма вызова [`pdfioContentFill`](../../docs/core_catalog/bindings/document.lm2#L101723):**

  ```lm2
  document\pdf\pdfio\pdfioContentFill(input_st input_even_odd)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-content.c:579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-579)

  Источник: [pdfio-content.h:76](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L76) · [pdfio-content.c:581](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L581)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_62290b2cd4956539).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioContentFill](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L76)

- [`document\pdf\pdfioContentFillAndStroke`](../../docs/core_catalog/bindings/document.lm2#L101729)

  **Форма вызова [`pdfioContentFillAndStroke`](../../docs/core_catalog/bindings/document.lm2#L101729):**

  ```lm2
  document\pdf\pdfio\pdfioContentFillAndStroke(input_st input_even_odd)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-content.c:592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-592)

  Источник: [pdfio-content.h:77](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L77) · [pdfio-content.c:594](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L594)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_8a825eddf831991a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioContentFillAndStroke](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L77)

- [`document\pdf\pdfioContentPathClose`](../../docs/core_catalog/bindings/document.lm2#L102365)

  **Форма вызова [`pdfioContentPathClose`](../../docs/core_catalog/bindings/document.lm2#L102365):**

  ```lm2
  document\pdf\pdfio\pdfioContentPathClose(input_st)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-content.c:666](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-666)

  Источник: [pdfio-content.h:82](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L82) · [pdfio-content.c:667](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L667)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_2b074edc7cba1d7b).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioContentPathClose](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L82)

- [`document\pdf\pdfioContentPathCurve`](../../docs/core_catalog/bindings/document.lm2#L101675)

  **Форма вызова [`pdfioContentPathCurve`](../../docs/core_catalog/bindings/document.lm2#L101675):**

  ```lm2
  document\pdf\pdfio\pdfioContentPathCurve(input_st input_x1 input_y1 input_x2 input_y2 input_x3 input_y3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-content.c:678](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-678)

  Источник: [pdfio-content.h:83](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L83) · [pdfio-content.c:679](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L679)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_2400790a543ab6c5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioContentPathCurve](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L83)

- [`document\pdf\pdfioContentPathCurve13`](../../docs/core_catalog/bindings/document.lm2#L101619)

  **Форма вызова [`pdfioContentPathCurve13`](../../docs/core_catalog/bindings/document.lm2#L101619):**

  ```lm2
  document\pdf\pdfio\pdfioContentPathCurve13(input_st input_x1 input_y1 input_x3 input_y3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-content.c:696](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-696)

  Источник: [pdfio-content.h:84](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L84) · [pdfio-content.c:697](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L697)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_05c139fa17f813f9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioContentPathCurve13](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L84)

- [`document\pdf\pdfioContentPathCurve23`](../../docs/core_catalog/bindings/document.lm2#L101636)

  **Форма вызова [`pdfioContentPathCurve23`](../../docs/core_catalog/bindings/document.lm2#L101636):**

  ```lm2
  document\pdf\pdfio\pdfioContentPathCurve23(input_st input_x2 input_y2 input_x3 input_y3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-content.c:712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-712)

  Источник: [pdfio-content.h:85](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L85) · [pdfio-content.c:713](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L713)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_59db04057fa6c94d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioContentPathCurve23](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L85)

- [`document\pdf\pdfioContentPathEnd`](../../docs/core_catalog/bindings/document.lm2#L102370)

  **Форма вызова [`pdfioContentPathEnd`](../../docs/core_catalog/bindings/document.lm2#L102370):**

  ```lm2
  document\pdf\pdfio\pdfioContentPathEnd(input_st)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-content.c:730](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-730)

  Источник: [pdfio-content.h:86](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L86)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_142547a1f5f81c48).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioContentPathEnd](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L86)

- [`document\pdf\pdfioContentPathLineTo`](../../docs/core_catalog/bindings/document.lm2#L101513)

  **Форма вызова [`pdfioContentPathLineTo`](../../docs/core_catalog/bindings/document.lm2#L101513):**

  ```lm2
  document\pdf\pdfio\pdfioContentPathLineTo(input_st input_x input_y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-content.c:741](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-741)

  Источник: [pdfio-content.h:87](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L87) · [pdfio-content.c:742](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L742)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_6dc1da7d167950b7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioContentPathLineTo](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L87)

- [`document\pdf\pdfioContentPathMoveTo`](../../docs/core_catalog/bindings/document.lm2#L101520)

  **Форма вызова [`pdfioContentPathMoveTo`](../../docs/core_catalog/bindings/document.lm2#L101520):**

  ```lm2
  document\pdf\pdfio\pdfioContentPathMoveTo(input_st input_x input_y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-content.c:755](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-755)

  Источник: [pdfio-content.h:88](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L88) · [pdfio-content.c:756](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L756)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_7151ed5598ab2762).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioContentPathMoveTo](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L88)

- [`document\pdf\pdfioContentPathRect`](../../docs/core_catalog/bindings/document.lm2#L101653)

  **Форма вызова [`pdfioContentPathRect`](../../docs/core_catalog/bindings/document.lm2#L101653):**

  ```lm2
  document\pdf\pdfio\pdfioContentPathRect(input_st input_x input_y input_width input_height)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-content.c:769](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-769)

  Источник: [pdfio-content.h:89](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L89) · [pdfio-content.c:774](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L774)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_21145a614bd24101).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioContentPathRect](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L89)

- [`document\pdf\pdfioContentSetDashPattern`](../../docs/core_catalog/bindings/document.lm2#L101536)

  **Форма вызова [`pdfioContentSetDashPattern`](../../docs/core_catalog/bindings/document.lm2#L101536):**

  ```lm2
  document\pdf\pdfio\pdfioContentSetDashPattern(input_st input_phase input_on input_off)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-content.c:811](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-811)

  Источник: [pdfio-content.h:92](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L92) · [pdfio-content.c:815](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L815)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_69971e4747beb8d0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioContentSetDashPattern](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L92)

- [`document\pdf\pdfioContentSetFillColorDeviceCMYK`](../../docs/core_catalog/bindings/document.lm2#L101593)

  **Форма вызова [`pdfioContentSetFillColorDeviceCMYK`](../../docs/core_catalog/bindings/document.lm2#L101593):**

  ```lm2
  document\pdf\pdfio\pdfioContentSetFillColorDeviceCMYK(input_st input_c input_m input_y input_k)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-content.c:831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-831)

  Источник: [pdfio-content.h:93](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L93) · [pdfio-content.c:833](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L833)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_f23cadd76c510abc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioContentSetFillColorDeviceCMYK](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L93)

- [`document\pdf\pdfioContentSetFillColorDeviceGray`](../../docs/core_catalog/bindings/document.lm2#L101369)

  **Форма вызова [`pdfioContentSetFillColorDeviceGray`](../../docs/core_catalog/bindings/document.lm2#L101369):**

  ```lm2
  document\pdf\pdfio\pdfioContentSetFillColorDeviceGray(input_st input_g)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-content.c:847](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-847)

  Источник: [pdfio-content.h:94](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L94) · [pdfio-content.c:849](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L849)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_5c45572c435e16bc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioContentSetFillColorDeviceGray](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L94)

- [`document\pdf\pdfioContentSetFillColorDeviceRGB`](../../docs/core_catalog/bindings/document.lm2#L101551)

  **Форма вызова [`pdfioContentSetFillColorDeviceRGB`](../../docs/core_catalog/bindings/document.lm2#L101551):**

  ```lm2
  document\pdf\pdfio\pdfioContentSetFillColorDeviceRGB(input_st input_r input_g input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-content.c:860](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-860)

  Источник: [pdfio-content.h:95](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L95) · [pdfio-content.c:864](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L864)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_0941b04df0008f97).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioContentSetFillColorDeviceRGB](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L95)

- [`document\pdf\pdfioContentSetFillColorGray`](../../docs/core_catalog/bindings/document.lm2#L101375)

  **Форма вызова [`pdfioContentSetFillColorGray`](../../docs/core_catalog/bindings/document.lm2#L101375):**

  ```lm2
  document\pdf\pdfio\pdfioContentSetFillColorGray(input_st input_g)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-content.c:875](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-875)

  Источник: [pdfio-content.h:96](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L96) · [pdfio-content.c:877](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L877)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_3617514c1a1f72d2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioContentSetFillColorGray](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L96)

- [`document\pdf\pdfioContentSetFillColorRGB`](../../docs/core_catalog/bindings/document.lm2#L101559)

  **Форма вызова [`pdfioContentSetFillColorRGB`](../../docs/core_catalog/bindings/document.lm2#L101559):**

  ```lm2
  document\pdf\pdfio\pdfioContentSetFillColorRGB(input_st input_r input_g input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-content.c:888](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-888)

  Источник: [pdfio-content.h:97](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L97) · [pdfio-content.c:892](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L892)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_6fa5184ba3e03fa0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioContentSetFillColorRGB](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L97)

- [`document\pdf\pdfioContentSetFillColorSpace`](../../docs/core_catalog/bindings/document.lm2#L101255)

  **Форма вызова [`pdfioContentSetFillColorSpace`](../../docs/core_catalog/bindings/document.lm2#L101255):**

  ```lm2
  document\pdf\pdfio\pdfioContentSetFillColorSpace(input_st input_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-content.c:903](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-903)

  Источник: [pdfio-content.h:98](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L98) · [pdfio-content.c:905](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L905)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_14e2a08904d3f6f9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioContentSetFillColorSpace](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L98)

- [`document\pdf\pdfioContentSetLineCap`](../../docs/core_catalog/bindings/document.lm2#L101773)

  **Форма вызова [`pdfioContentSetLineCap`](../../docs/core_catalog/bindings/document.lm2#L101773):**

  ```lm2
  document\pdf\pdfio\pdfioContentSetLineCap(input_st input_lc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-content.c:929](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-929)

  Источник: [pdfio-content.h:100](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L100) · [pdfio-content.c:931](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L931)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_a1aa5ddfe4ff2e85).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioContentSetLineCap](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L100)

- [`document\pdf\pdfioContentSetLineJoin`](../../docs/core_catalog/bindings/document.lm2#L101785)

  **Форма вызова [`pdfioContentSetLineJoin`](../../docs/core_catalog/bindings/document.lm2#L101785):**

  ```lm2
  document\pdf\pdfio\pdfioContentSetLineJoin(input_st input_lj)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-content.c:942](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-942)

  Источник: [pdfio-content.h:101](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L101) · [pdfio-content.c:944](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L944)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_71e76462834d4d55).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioContentSetLineJoin](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L101)

- [`document\pdf\pdfioContentSetLineWidth`](../../docs/core_catalog/bindings/document.lm2#L101459)

  **Форма вызова [`pdfioContentSetLineWidth`](../../docs/core_catalog/bindings/document.lm2#L101459):**

  ```lm2
  document\pdf\pdfio\pdfioContentSetLineWidth(input_st input_width)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-content.c:955](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-955)

  Источник: [pdfio-content.h:102](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L102) · [pdfio-content.c:956](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L956)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_eb2a06a86ad24845).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioContentSetLineWidth](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L102)

- [`document\pdf\pdfioContentSetStrokeColorDeviceCMYK`](../../docs/core_catalog/bindings/document.lm2#L101602)

  **Форма вызова [`pdfioContentSetStrokeColorDeviceCMYK`](../../docs/core_catalog/bindings/document.lm2#L101602):**

  ```lm2
  document\pdf\pdfio\pdfioContentSetStrokeColorDeviceCMYK(input_st input_c input_m input_y input_k)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-content.c:981](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-981)

  Источник: [pdfio-content.h:104](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L104) · [pdfio-content.c:983](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L983)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_326b2d5f095e7a9d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioContentSetStrokeColorDeviceCMYK](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L104)

- [`document\pdf\pdfioContentSetStrokeColorDeviceGray`](../../docs/core_catalog/bindings/document.lm2#L101381)

  **Форма вызова [`pdfioContentSetStrokeColorDeviceGray`](../../docs/core_catalog/bindings/document.lm2#L101381):**

  ```lm2
  document\pdf\pdfio\pdfioContentSetStrokeColorDeviceGray(input_st input_g)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-content.c:997](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-997)

  Источник: [pdfio-content.h:105](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L105) · [pdfio-content.c:999](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L999)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_8edeff5831e9d58b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioContentSetStrokeColorDeviceGray](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L105)

- [`document\pdf\pdfioContentSetStrokeColorDeviceRGB`](../../docs/core_catalog/bindings/document.lm2#L101567)

  **Форма вызова [`pdfioContentSetStrokeColorDeviceRGB`](../../docs/core_catalog/bindings/document.lm2#L101567):**

  ```lm2
  document\pdf\pdfio\pdfioContentSetStrokeColorDeviceRGB(input_st input_r input_g input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-content.c:1010](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1010)

  Источник: [pdfio-content.h:106](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L106) · [pdfio-content.c:1014](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1014)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_453b81892e90f9cf).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioContentSetStrokeColorDeviceRGB](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L106)

- [`document\pdf\pdfioContentSetStrokeColorGray`](../../docs/core_catalog/bindings/document.lm2#L101387)

  **Форма вызова [`pdfioContentSetStrokeColorGray`](../../docs/core_catalog/bindings/document.lm2#L101387):**

  ```lm2
  document\pdf\pdfio\pdfioContentSetStrokeColorGray(input_st input_g)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-content.c:1025](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1025)

  Источник: [pdfio-content.h:107](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L107) · [pdfio-content.c:1027](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1027)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_8e84516cba91447b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioContentSetStrokeColorGray](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L107)

- [`document\pdf\pdfioContentSetStrokeColorRGB`](../../docs/core_catalog/bindings/document.lm2#L101575)

  **Форма вызова [`pdfioContentSetStrokeColorRGB`](../../docs/core_catalog/bindings/document.lm2#L101575):**

  ```lm2
  document\pdf\pdfio\pdfioContentSetStrokeColorRGB(input_st input_r input_g input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-content.c:1038](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1038)

  Источник: [pdfio-content.h:108](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L108) · [pdfio-content.c:1042](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1042)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_c4ab5b17c9b3613d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioContentSetStrokeColorRGB](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L108)

- [`document\pdf\pdfioContentSetStrokeColorSpace`](../../docs/core_catalog/bindings/document.lm2#L101261)

  **Форма вызова [`pdfioContentSetStrokeColorSpace`](../../docs/core_catalog/bindings/document.lm2#L101261):**

  ```lm2
  document\pdf\pdfio\pdfioContentSetStrokeColorSpace(input_st input_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-content.c:1053](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1053)

  Источник: [pdfio-content.h:109](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L109) · [pdfio-content.c:1055](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1055)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_fe6fac3cc55937cb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioContentSetStrokeColorSpace](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L109)

- [`document\pdf\pdfioContentStroke`](../../docs/core_catalog/bindings/document.lm2#L102385)

  **Форма вызова [`pdfioContentStroke`](../../docs/core_catalog/bindings/document.lm2#L102385):**

  ```lm2
  document\pdf\pdfio\pdfioContentStroke(input_st)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-content.c:1171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1171)

  Источник: [pdfio-content.h:118](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L118)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_67d88a5d3f4d66eb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioContentStroke](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L118)

- [`document\pdf\pdfioDictGetRect`](../../docs/core_catalog/bindings/document.lm2#L100669)

  **Форма вызова [`pdfioDictGetRect`](../../docs/core_catalog/bindings/document.lm2#L100669):**

  ```lm2
  document\pdf\pdfio\pdfioDictGetRect(input_dict input_key input_rect)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-dict.c:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-474)

  Источник: [pdfio.h:169](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L169) · [pdfio-dict.c:474](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L474)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_01ea15476b91ddce).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioDictGetRect](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L169)

- [`document\pdf\pdfioDictSetRect`](../../docs/core_catalog/bindings/document.lm2#L100682)

  **Форма вызова [`pdfioDictSetRect`](../../docs/core_catalog/bindings/document.lm2#L100682):**

  ```lm2
  document\pdf\pdfio\pdfioDictSetRect(input_dict input_key input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-dict.c:973](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-973)

  Источник: [pdfio.h:182](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L182) · [pdfio-dict.c:973](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L973)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_6091de99c0c3604e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioDictSetRect](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L182)

- [`document\pdf\pdfioPageDictAddColorSpace`](../../docs/core_catalog/bindings/document.lm2#L100607)

  Помощники по словарям страниц...

  **Форма вызова [`pdfioPageDictAddColorSpace`](../../docs/core_catalog/bindings/document.lm2#L100607):**

  ```lm2
  document\pdf\pdfio\pdfioPageDictAddColorSpace(input_dict input_name input_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-content.c:2333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-2333)

  Источник: [pdfio-content.h:147](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L147) · [pdfio-content.h:148](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L148)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_0636184d04090281).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioPageDictAddColorSpace](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L148)

<a id="purpose-images"></a>
## Изображения

Изображение создают из файла или массива пикселей, связывают с ресурсами страницы и размещают в её координатах. Размеры изображения и размер на странице задаются отдельно.

| Аргументы | Назначение и использование |
| --- | --- |
| `pdf`, `obj`, `page`, `dict`, `st` | Документ, страница, PDF-объект, словарь/массив, поток содержимого или шрифт. Эти объекты создаются в контексте соответствующего документа. |
| `x`, `y`, `display_width`, `display_height`, `width`, `height` | Координаты и размеры в пространстве страницы PDF. Display_width/display_height задают размер размещения изображения отдельно от его пиксельных размеров. |
| `data`, `interpolate`, `len`, `color_data`, `w`, `h`, `width`, `height` | Исходные пиксели с размерами/числом каналов либо файл изображения. Alpha описывает прозрачность, interpolate выбирает интерполяцию при масштабировании. |

- [`document\pdf\pdf_add_image_data`](../../docs/core_catalog/bindings/document.lm2#L99680)

  Добавьте данные изображения в качестве изображения в документ. Данные изображения должны быть в одном из format: JPEG, PNG, PPM  или BMP.

  **Результат:** < 0 в случае неудачи, >= 0 в случае успеха.

  **Форма вызова [`pdf_add_image_data`](../../docs/core_catalog/bindings/document.lm2#L99680):**

  ```lm2
  document\pdf\pdfgen\pdf_add_image_data(input_pdf input_page input_x input_y input_display_width input_display_height input_data input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfgen.c:2803](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-2803)

  Источник: [pdfgen.h:524](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L524) · [pdfgen.h:537](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L537)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_pdfgen.ru.md#method-capi_36152f0243ee3de4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfgen: pdf_add_image_data](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L537)

- [`document\pdf\pdf_add_image_file`](../../docs/core_catalog/bindings/document.lm2#L99790)

  Добавьте файл изображения в качестве изображения в документ. Поддержка format изображений: JPEG, PNG, BMP  и PPM.

  **Результат:** < 0 в случае неудачи, >= 0 в случае успеха.

  **Форма вызова [`pdf_add_image_file`](../../docs/core_catalog/bindings/document.lm2#L99790):**

  ```lm2
  document\pdf\pdfgen\pdf_add_image_file(input_pdf input_page input_x input_y input_display_width input_display_height input_image_filename)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfgen.c:2829](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-2829)

  Источник: [pdfgen.h:558](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L558) · [pdfgen.h:570](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L570)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_pdfgen.ru.md#method-capi_6f284dd1c94adb4f).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfgen: pdf_add_image_file](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L570)

- [`document\pdf\pdfioContentDrawImage`](../../docs/core_catalog/bindings/document.lm2#L101306)

  **Форма вызова [`pdfioContentDrawImage`](../../docs/core_catalog/bindings/document.lm2#L101306):**

  ```lm2
  document\pdf\pdfio\pdfioContentDrawImage(input_st input_name input_x input_y input_w input_h)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-content.c:545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-545)

  Источник: [pdfio-content.h:74](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L74) · [pdfio-content.c:551](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L551)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_f804db2d77f5232a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioContentDrawImage](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L74)

- [`document\pdf\pdfioFileCreateImageObjFromData`](../../docs/core_catalog/bindings/document.lm2#L100918)

  **Форма вызова [`pdfioFileCreateImageObjFromData`](../../docs/core_catalog/bindings/document.lm2#L100918):**

  ```lm2
  document\pdf\pdfio\pdfioFileCreateImageObjFromData(input_pdf input_data input_width input_height input_num_colors input_color_data input_alpha input_interpolate)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-content.c:2076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-2076)

  Источник: [pdfio-content.h:139](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L139) · [pdfio-content.c:2083](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L2083)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_bcd8ecace4475d34).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioFileCreateImageObjFromData](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L139)

- [`document\pdf\pdfioFileCreateImageObjFromFile`](../../docs/core_catalog/bindings/document.lm2#L100851)

  **Форма вызова [`pdfioFileCreateImageObjFromFile`](../../docs/core_catalog/bindings/document.lm2#L100851):**

  ```lm2
  document\pdf\pdfio\pdfioFileCreateImageObjFromFile(input_pdf input_filename input_interpolate)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-content.c:2141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-2141)

  Источник: [pdfio-content.h:140](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L140) · [pdfio-content.c:2143](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L2143)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_a680ea7c40fe031f).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioFileCreateImageObjFromFile](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L140)

- [`document\pdf\pdfioImageGetBytesPerLine`](../../docs/core_catalog/bindings/document.lm2#L102322)

  Помощники object изображения...

  **Форма вызова [`pdfioImageGetBytesPerLine`](../../docs/core_catalog/bindings/document.lm2#L102322):**

  ```lm2
  document\pdf\pdfio\pdfioImageGetBytesPerLine(input_obj)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-content.c:2221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-2221)

  Источник: [pdfio-content.h:142](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L142) · [pdfio-content.h:143](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L143)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_663a1ea8da87e7af).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioImageGetBytesPerLine](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L143)

- [`document\pdf\pdfioImageGetHeight`](../../docs/core_catalog/bindings/document.lm2#L102280)

  **Форма вызова [`pdfioImageGetHeight`](../../docs/core_catalog/bindings/document.lm2#L102280):**

  ```lm2
  document\pdf\pdfio\pdfioImageGetHeight(input_obj)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-content.c:2293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-2293)

  Источник: [pdfio-content.h:144](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L144)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_e08c9a4261551b90).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioImageGetHeight](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L144)

- [`document\pdf\pdfioImageGetWidth`](../../docs/core_catalog/bindings/document.lm2#L102285)

  **Форма вызова [`pdfioImageGetWidth`](../../docs/core_catalog/bindings/document.lm2#L102285):**

  ```lm2
  document\pdf\pdfio\pdfioImageGetWidth(input_obj)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-content.c:2307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-2307)

  Источник: [pdfio-content.h:145](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L145)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_a8bfb63f2398818a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioImageGetWidth](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L145)

- [`document\pdf\pdfioPageDictAddImage`](../../docs/core_catalog/bindings/document.lm2#L100655)

  **Форма вызова [`pdfioPageDictAddImage`](../../docs/core_catalog/bindings/document.lm2#L100655):**

  ```lm2
  document\pdf\pdfio\pdfioPageDictAddImage(input_dict input_name input_obj)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfio-content.c:2422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-2422)

  Источник: [pdfio-content.h:150](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L150) · [pdfio-content.c:2423](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L2423)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_a7de139d690938e1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfio: pdfioPageDictAddImage](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L150)

<a id="purpose-links"></a>
## Ссылки, аннотации и навигация

Закладка связывает подпись с местом в документе и может входить в иерархию закладок. Она задаёт навигацию независимо от графического содержимого страницы.

| Аргументы | Назначение и использование |
| --- | --- |
| `pdf`, `page` | Документ, страница, PDF-объект, словарь/массив, поток содержимого или шрифт. Эти объекты создаются в контексте соответствующего документа. |
| `parent`, `name`, `page` | Родительская закладка, её подпись и целевая страница. Parent задаёт место новой записи в дереве навигации. |

- [`document\pdf\pdf_add_bookmark`](../../docs/core_catalog/bindings/document.lm2#L99900)

  Добавить закладку в документ

  **Результат:** < 0 в случае неудачи, новый идентификатор закладки в случае успеха

  **Форма вызова [`pdf_add_bookmark`](../../docs/core_catalog/bindings/document.lm2#L99900):**

  ```lm2
  document\pdf\pdfgen\pdf_add_bookmark(input_pdf input_page input_parent input_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pdfgen.c:1179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-1179)

  Источник: [pdfgen.h:486](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L486) · [pdfgen.h:496](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L496)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_pdfgen.ru.md#method-capi_03b8acb9845478f8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Репозиторий: pdfgen: pdf_add_bookmark](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L496)

[Все группы операторов](../operators.ru.md)
