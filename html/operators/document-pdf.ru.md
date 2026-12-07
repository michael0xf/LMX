# Документы PDF

Документы PDF — библиотеки PDFGen и PDFio.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\pdf`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| PDFGen | [Справка](../../docs/core_catalog/bindings/documents_pdfgen.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L89487) | Создание PDF-документов, страниц, текста и векторной графики. |
| PDFio | [Справка](../../docs/core_catalog/bindings/pdf_extra_pdfio.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L90125) | Чтение и запись PDF. |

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

- [`document\pdf\pdf_clear_err`](../../docs/core_catalog/bindings/document.lm2#L89525)

  Подтвердите выдающуюся ошибку PDF

  **Форма вызова:**

  ```lm2
  document\pdf\pdfgen\pdf_clear_err(pdf := input_pdf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfgen.h:199](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L199) · [pdfgen.h:203](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L203)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_pdfgen.ru.md#method-capi_b1892ab295be00ea).

- [`document\pdf\pdf_create`](../../docs/core_catalog/bindings/document.lm2#L90068)

  Создайте новый object PDF с заданной шириной/высотой страницы.

  **Результат:** object документа PDF или NULL в случае сбоя.

  **Форма вызова:**

  ```lm2
  document\pdf\pdfgen\pdf_create(width := input_width; height := input_height; info := input_info)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfgen.h:174](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L174) · [pdfgen.h:182](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L182)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_pdfgen.ru.md#method-capi_500e16312f328667).

- [`document\pdf\pdf_destroy`](../../docs/core_catalog/bindings/document.lm2#L89531)

  Уничтожить object PDF и всю связанную с ним memory.

  **Форма вызова:**

  ```lm2
  document\pdf\pdfgen\pdf_destroy(pdf := input_pdf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfgen.h:185](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L185) · [pdfgen.h:189](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L189)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_pdfgen.ru.md#method-capi_3c5cd83b84fc9838).

- [`document\pdf\pdf_get_err`](../../docs/core_catalog/bindings/document.lm2#L89545)

  Получить сообщение об ошибке, если какая-либо операция завершилась неудачно

  **Результат:** NULL, если нет сообщения об ошибке, в противном случае строковое описание ошибки.

  **Форма вызова:**

  ```lm2
  document\pdf\pdfgen\pdf_get_err(pdf := input_pdf; errval := input_errval)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfgen.h:191](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L191) · [pdfgen.h:197](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L197)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_pdfgen.ru.md#method-capi_fd5d2c46593ba029).

- [`document\pdf\pdf_save`](../../docs/core_catalog/bindings/document.lm2#L89942)

  Сохраните данный PDF-документ с указанным именем файла.

  **Результат:** < 0 в случае неудачи, >= 0 в случае успеха.

  **Форма вызова:**

  ```lm2
  document\pdf\pdfgen\pdf_save(pdf := input_pdf; filename := input_filename)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfgen.h:269](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L269) · [pdfgen.h:275](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L275)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_pdfgen.ru.md#method-capi_eb75225f4319609c).

- [`document\pdf\pdf_save_file`](../../docs/core_catalog/bindings/document.lm2#L90052)

  Сохраните данный PDF-документ в указанный вывод FILE.

  **Результат:** < 0 в случае неудачи, >= 0 в случае успеха.

  **Форма вызова:**

  ```lm2
  document\pdf\pdfgen\pdf_save_file(pdf := input_pdf; fp := input_fp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfgen.h:277](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L277) · [pdfgen.h:283](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L283)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_pdfgen.ru.md#method-capi_0d0fae05dbd2b55f).

- [`document\pdf\pdfioFileAddOutputIntent`](../../docs/core_catalog/bindings/document.lm2#L90896)

  Ресурсные помощники...

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioFileAddOutputIntent(pdf := input_pdf; subtype := input_subtype; condition := input_condition; cond_id := input_cond_id; reg_name := input_reg_name; info := input_info; profile := input_profile)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio-content.h:132](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L132) · [pdfio-content.h:133](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L133)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_7079aad292a6be4e).

- [`document\pdf\pdfioFileClose`](../../docs/core_catalog/bindings/document.lm2#L91996)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioFileClose(pdf := input_pdf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio.h:186](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L186)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_8c7d83320cc8b4b1).

- [`document\pdf\pdfioFileCreate`](../../docs/core_catalog/bindings/document.lm2#L90143)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioFileCreate(filename := input_filename; version := input_version; media_box := input_media_box; crop_box := input_crop_box; error_cb := input_error_cb; error_data := input_error_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio.h:187](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L187)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_9bd08d6935a5b5fe).

- [`document\pdf\pdfioFileCreateArrayObj`](../../docs/core_catalog/bindings/document.lm2#L91022)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioFileCreateArrayObj(pdf := input_pdf; array := input_array)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio.h:188](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L188)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_83678cc67e2bdbe3).

- [`document\pdf\pdfioFileCreateICCObjFromData`](../../docs/core_catalog/bindings/document.lm2#L90936)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioFileCreateICCObjFromData(pdf := input_pdf; data := input_data; datalen := input_datalen; num_colors := input_num_colors)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio-content.h:137](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L137)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_9660ffe5004b27a6).

- [`document\pdf\pdfioFileCreateICCObjFromFile`](../../docs/core_catalog/bindings/document.lm2#L90874)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioFileCreateICCObjFromFile(pdf := input_pdf; filename := input_filename; num_colors := input_num_colors)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio-content.h:138](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L138)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_732da73ede054eeb).

- [`document\pdf\pdfioFileCreateNameObj`](../../docs/core_catalog/bindings/document.lm2#L90771)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioFileCreateNameObj(pdf := input_pdf; name := input_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio.h:189](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L189)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_b0a89d4f8e4e2c25).

- [`document\pdf\pdfioFileCreateNumberObj`](../../docs/core_catalog/bindings/document.lm2#L90999)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioFileCreateNumberObj(pdf := input_pdf; number := input_number)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio.h:190](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L190)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_537d048bcaa53a6a).

- [`document\pdf\pdfioFileCreateObj`](../../docs/core_catalog/bindings/document.lm2#L91045)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioFileCreateObj(pdf := input_pdf; dict := input_dict)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio.h:191](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L191)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_2c92acc93ae015b4).

- [`document\pdf\pdfioFileCreateOutput`](../../docs/core_catalog/bindings/document.lm2#L90218)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioFileCreateOutput(output_cb := input_output_cb; output_ctx := input_output_ctx; version := input_version; media_box := input_media_box; crop_box := input_crop_box; error_cb := input_error_cb; error_data := input_error_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio.h:192](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L192)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_8bccf6e25ad6ec03).

- [`document\pdf\pdfioFileCreateTemporary`](../../docs/core_catalog/bindings/document.lm2#L91954)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioFileCreateTemporary(buffer := input_buffer; bufsize := input_bufsize; version := input_version; media_box := input_media_box; crop_box := input_crop_box; error_cb := input_error_cb; error_data := input_error_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio.h:196](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L196)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_dca4b105afdc5e09).

- [`document\pdf\pdfioFileFindObj`](../../docs/core_catalog/bindings/document.lm2#L91133)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioFileFindObj(pdf := input_pdf; number := input_number)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio.h:197](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L197)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_e47e272a28ab7f2e).

- [`document\pdf\pdfioFileGetAuthor`](../../docs/core_catalog/bindings/document.lm2#L92005)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioFileGetAuthor(pdf := input_pdf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio.h:198](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L198)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_a617f56ae03191bc).

- [`document\pdf\pdfioFileGetCatalog`](../../docs/core_catalog/bindings/document.lm2#L92087)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioFileGetCatalog(pdf := input_pdf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio.h:199](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L199)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_49b3974d4832d03a).

- [`document\pdf\pdfioFileGetCreationDate`](../../docs/core_catalog/bindings/document.lm2#L92054)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioFileGetCreationDate(pdf := input_pdf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio.h:200](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L200)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_dda0ee773c21930c).

- [`document\pdf\pdfioFileGetCreator`](../../docs/core_catalog/bindings/document.lm2#L92010)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioFileGetCreator(pdf := input_pdf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio.h:201](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L201)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_0baacf83b9eef2e2).

- [`document\pdf\pdfioFileGetID`](../../docs/core_catalog/bindings/document.lm2#L92073)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioFileGetID(pdf := input_pdf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio.h:202](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L202)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_81edc6144a9d8934).

- [`document\pdf\pdfioFileGetKeywords`](../../docs/core_catalog/bindings/document.lm2#L92015)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioFileGetKeywords(pdf := input_pdf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio.h:203](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L203)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_191cf252350cbe23).

- [`document\pdf\pdfioFileGetLanguage`](../../docs/core_catalog/bindings/document.lm2#L92020)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioFileGetLanguage(pdf := input_pdf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio.h:204](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L204)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_2a3154217aa0ede6).

- [`document\pdf\pdfioFileGetModificationDate`](../../docs/core_catalog/bindings/document.lm2#L92059)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioFileGetModificationDate(pdf := input_pdf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio.h:205](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L205)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_a2625f64189c0220).

- [`document\pdf\pdfioFileGetName`](../../docs/core_catalog/bindings/document.lm2#L92025)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioFileGetName(pdf := input_pdf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio.h:206](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L206)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_d2d1e65c257cc68b).

- [`document\pdf\pdfioFileGetNumObjs`](../../docs/core_catalog/bindings/document.lm2#L92096)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioFileGetNumObjs(pdf := input_pdf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio.h:207](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L207)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_322089d78a78cf0b).

- [`document\pdf\pdfioFileGetObj`](../../docs/core_catalog/bindings/document.lm2#L91116)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioFileGetObj(pdf := input_pdf; n := input_n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio.h:209](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L209)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_32042c636a7f8331).

- [`document\pdf\pdfioFileGetPermissions`](../../docs/core_catalog/bindings/document.lm2#L91069)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioFileGetPermissions(pdf := input_pdf; encryption := input_encryption)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio.h:211](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L211)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_2cf55b91a7bd2ac7).

- [`document\pdf\pdfioFileGetProducer`](../../docs/core_catalog/bindings/document.lm2#L92030)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioFileGetProducer(pdf := input_pdf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio.h:212](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L212)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_f7dd830c197fdd13).

- [`document\pdf\pdfioFileGetSubject`](../../docs/core_catalog/bindings/document.lm2#L92035)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioFileGetSubject(pdf := input_pdf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio.h:213](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L213)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_bc819fc664b890e8).

- [`document\pdf\pdfioFileGetTitle`](../../docs/core_catalog/bindings/document.lm2#L92040)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioFileGetTitle(pdf := input_pdf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio.h:214](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L214)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_5a1d4e5bcf60b5e4).

- [`document\pdf\pdfioFileGetVersion`](../../docs/core_catalog/bindings/document.lm2#L92045)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioFileGetVersion(pdf := input_pdf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio.h:215](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L215)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_091a2bb6edade493).

- [`document\pdf\pdfioFileOpen`](../../docs/core_catalog/bindings/document.lm2#L90161)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioFileOpen(filename := input_filename; password_cb := input_password_cb; password_data := input_password_data; error_cb := input_error_cb; error_data := input_error_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio.h:216](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L216)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_1c0b0a11ed43c41b).

- [`document\pdf\pdfioFileSetAuthor`](../../docs/core_catalog/bindings/document.lm2#L90803)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioFileSetAuthor(pdf := input_pdf; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio.h:217](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L217)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_03fd6e027cc3f3d9).

- [`document\pdf\pdfioFileSetCreationDate`](../../docs/core_catalog/bindings/document.lm2#L90981)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioFileSetCreationDate(pdf := input_pdf; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio.h:218](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L218)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_b5e47a2de78ce8d2).

- [`document\pdf\pdfioFileSetCreator`](../../docs/core_catalog/bindings/document.lm2#L90809)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioFileSetCreator(pdf := input_pdf; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio.h:219](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L219)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_f9f77c374fa85ccd).

- [`document\pdf\pdfioFileSetKeywords`](../../docs/core_catalog/bindings/document.lm2#L90815)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioFileSetKeywords(pdf := input_pdf; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio.h:220](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L220)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_568f9aab629f302c).

- [`document\pdf\pdfioFileSetLanguage`](../../docs/core_catalog/bindings/document.lm2#L90821)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioFileSetLanguage(pdf := input_pdf; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio.h:221](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L221)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_f3d58a5d9e760e7e).

- [`document\pdf\pdfioFileSetModificationDate`](../../docs/core_catalog/bindings/document.lm2#L90987)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioFileSetModificationDate(pdf := input_pdf; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio.h:222](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L222)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_e19fdbc3fba785f3).

- [`document\pdf\pdfioFileSetPermissions`](../../docs/core_catalog/bindings/document.lm2#L90970)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioFileSetPermissions(pdf := input_pdf; permissions := input_permissions; encryption := input_encryption; owner_password := input_owner_password; user_password := input_user_password)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio.h:223](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L223)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_c8fa7890f1fc5060).

- [`document\pdf\pdfioFileSetSubject`](../../docs/core_catalog/bindings/document.lm2#L90827)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioFileSetSubject(pdf := input_pdf; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio.h:224](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L224)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_a83dc8964710e454).

- [`document\pdf\pdfioFileSetTitle`](../../docs/core_catalog/bindings/document.lm2#L90833)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioFileSetTitle(pdf := input_pdf; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio.h:225](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L225)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_e0d9dd90df18127f).

- [`document\pdf\pdfioObjClose`](../../docs/core_catalog/bindings/document.lm2#L92111)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioObjClose(obj := input_obj)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio.h:227](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L227)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_34c9ef56968a2b02).

- [`document\pdf\pdfioObjCopy`](../../docs/core_catalog/bindings/document.lm2#L91093)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioObjCopy(pdf := input_pdf; srcobj := input_srcobj)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio.h:228](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L228)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_e7def77c0216898d).

- [`document\pdf\pdfioObjCreateStream`](../../docs/core_catalog/bindings/document.lm2#L91247)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioObjCreateStream(obj := input_obj; compression := input_compression)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio.h:229](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L229)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_7a06f2cece8653a8).

- [`document\pdf\pdfioObjGetArray`](../../docs/core_catalog/bindings/document.lm2#L92162)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioObjGetArray(obj := input_obj)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio.h:230](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L230)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_b1d8f3725e17f6ff).

- [`document\pdf\pdfioObjGetDict`](../../docs/core_catalog/bindings/document.lm2#L92171)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioObjGetDict(obj := input_obj)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio.h:231](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L231)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_58d42c4a492e5772).

- [`document\pdf\pdfioObjGetGeneration`](../../docs/core_catalog/bindings/document.lm2#L92139)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioObjGetGeneration(obj := input_obj)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio.h:232](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L232)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_0181f98d2d295c21).

- [`document\pdf\pdfioObjGetLength`](../../docs/core_catalog/bindings/document.lm2#L92186)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioObjGetLength(obj := input_obj)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio.h:233](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L233)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_b90ea813a21b7f01).

- [`document\pdf\pdfioObjGetName`](../../docs/core_catalog/bindings/document.lm2#L92120)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioObjGetName(obj := input_obj)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio.h:234](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L234)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_53ab49c41b1c5ba9).

- [`document\pdf\pdfioObjGetNumber`](../../docs/core_catalog/bindings/document.lm2#L92191)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioObjGetNumber(obj := input_obj)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio.h:235](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L235)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_6656f1208ec031d1).

- [`document\pdf\pdfioObjGetSubtype`](../../docs/core_catalog/bindings/document.lm2#L92125)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioObjGetSubtype(obj := input_obj)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio.h:236](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L236)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_347c30898d7522d0).

- [`document\pdf\pdfioObjGetType`](../../docs/core_catalog/bindings/document.lm2#L92130)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioObjGetType(obj := input_obj)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio.h:237](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L237)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_407e8f1f96cca2c1).

- [`document\pdf\pdfioObjOpenStream`](../../docs/core_catalog/bindings/document.lm2#L91221)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioObjOpenStream(obj := input_obj; decode := input_decode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio.h:238](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L238)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_c66df76a41024d38).

### Словари и массивы PDF

| Аргументы | Назначение и использование |
| --- | --- |
| `dict`, `a`, `pdf` | Документ, страница, PDF-объект, словарь/массив, поток содержимого или шрифт. Эти объекты создаются в контексте соответствующего документа. |
| `key`, `value`, `n`, `valuelen`, `length`, `cb`, `cb_data` | Ключ словаря или индекс массива, устанавливаемое значение и его длина. Callback получает ключи при обходе словаря вместе с cb_data. |

- [`document\pdf\pdfioArrayAppendArray`](../../docs/core_catalog/bindings/document.lm2#L91976)

  function...

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioArrayAppendArray(a := input_a; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio.h:128](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L128) · [pdfio.h:132](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L132)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_1b3155b96ef3418e).

- [`document\pdf\pdfioArrayAppendBinary`](../../docs/core_catalog/bindings/document.lm2#L90262)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioArrayAppendBinary(a := input_a; value := input_value; valuelen := input_valuelen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio.h:133](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L133)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_a3a65ca1df58d5a9).

- [`document\pdf\pdfioArrayAppendBoolean`](../../docs/core_catalog/bindings/document.lm2#L90230)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioArrayAppendBoolean(a := input_a; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio.h:134](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L134)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_f12ec090c48c204c).

- [`document\pdf\pdfioArrayAppendDate`](../../docs/core_catalog/bindings/document.lm2#L90274)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioArrayAppendDate(a := input_a; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio.h:135](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L135)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_49584214d88253d8).

- [`document\pdf\pdfioArrayAppendDict`](../../docs/core_catalog/bindings/document.lm2#L90298)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioArrayAppendDict(a := input_a; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio.h:136](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L136)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_e09a975179ac17a8).

- [`document\pdf\pdfioArrayAppendName`](../../docs/core_catalog/bindings/document.lm2#L90242)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioArrayAppendName(a := input_a; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio.h:137](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L137)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_13175d3256cdc4bb).

- [`document\pdf\pdfioArrayAppendNumber`](../../docs/core_catalog/bindings/document.lm2#L90286)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioArrayAppendNumber(a := input_a; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio.h:138](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L138)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_e52d5a6fcb4db201).

- [`document\pdf\pdfioArrayAppendObj`](../../docs/core_catalog/bindings/document.lm2#L90310)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioArrayAppendObj(a := input_a; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio.h:139](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L139)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_0659fad67cedef73).

- [`document\pdf\pdfioArrayCopy`](../../docs/core_catalog/bindings/document.lm2#L91011)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioArrayCopy(pdf := input_pdf; a := input_a)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio.h:141](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L141)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_9b6df76da86683ba).

- [`document\pdf\pdfioArrayCreate`](../../docs/core_catalog/bindings/document.lm2#L92068)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioArrayCreate(pdf := input_pdf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio.h:142](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L142)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_0a9d87dfcc2ecb2b).

- [`document\pdf\pdfioArrayGetArray`](../../docs/core_catalog/bindings/document.lm2#L90322)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioArrayGetArray(a := input_a; n := input_n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio.h:143](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L143)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_ed3b6f95970ba498).

- [`document\pdf\pdfioArrayGetBinary`](../../docs/core_catalog/bindings/document.lm2#L90425)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioArrayGetBinary(a := input_a; n := input_n; length := input_length)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio.h:144](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L144)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_d4c001a8b27eb874).

- [`document\pdf\pdfioArrayGetBoolean`](../../docs/core_catalog/bindings/document.lm2#L90333)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioArrayGetBoolean(a := input_a; n := input_n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio.h:145](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L145)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_855bfcc9408afd67).

- [`document\pdf\pdfioArrayGetDate`](../../docs/core_catalog/bindings/document.lm2#L90378)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioArrayGetDate(a := input_a; n := input_n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio.h:146](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L146)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_ba3175cdd74c1cd2).

- [`document\pdf\pdfioArrayGetDict`](../../docs/core_catalog/bindings/document.lm2#L90400)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioArrayGetDict(a := input_a; n := input_n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio.h:147](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L147)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_0013afe182a653e5).

- [`document\pdf\pdfioArrayGetName`](../../docs/core_catalog/bindings/document.lm2#L90350)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioArrayGetName(a := input_a; n := input_n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio.h:148](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L148)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_b42190da4c35685d).

- [`document\pdf\pdfioArrayGetNumber`](../../docs/core_catalog/bindings/document.lm2#L90389)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioArrayGetNumber(a := input_a; n := input_n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio.h:149](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L149)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_644109ee9227e8f5).

- [`document\pdf\pdfioArrayGetObj`](../../docs/core_catalog/bindings/document.lm2#L90411)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioArrayGetObj(a := input_a; n := input_n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio.h:150](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L150)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_5a377cfc177162a5).

- [`document\pdf\pdfioArrayGetType`](../../docs/core_catalog/bindings/document.lm2#L90367)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioArrayGetType(a := input_a; n := input_n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio.h:153](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L153)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_1a762650a2955b6b).

- [`document\pdf\pdfioArrayRemove`](../../docs/core_catalog/bindings/document.lm2#L90339)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioArrayRemove(a := input_a; n := input_n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio.h:154](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L154)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_8d8fa98a07dbc8d8).

- [`document\pdf\pdfioDictClear`](../../docs/core_catalog/bindings/document.lm2#L90448)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioDictClear(dict := input_dict; key := input_key)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio.h:156](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L156)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_dcea4bff082ebb68).

- [`document\pdf\pdfioDictCopy`](../../docs/core_catalog/bindings/document.lm2#L91034)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioDictCopy(pdf := input_pdf; dict := input_dict)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio.h:157](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L157)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_28f401304fa125cf).

- [`document\pdf\pdfioDictCreate`](../../docs/core_catalog/bindings/document.lm2#L92082)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioDictCreate(pdf := input_pdf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio.h:158](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L158)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_e5966116ce8840a5).

- [`document\pdf\pdfioDictGetArray`](../../docs/core_catalog/bindings/document.lm2#L90521)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioDictGetArray(dict := input_dict; key := input_key)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio.h:159](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L159)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_5311a9a5e732262c).

- [`document\pdf\pdfioDictGetBinary`](../../docs/core_catalog/bindings/document.lm2#L90588)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioDictGetBinary(dict := input_dict; key := input_key; length := input_length)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio.h:160](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L160)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_ff0235f42d6affb6).

- [`document\pdf\pdfioDictGetBoolean`](../../docs/core_catalog/bindings/document.lm2#L90454)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioDictGetBoolean(dict := input_dict; key := input_key)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio.h:161](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L161)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_9e68e57ff023da41).

- [`document\pdf\pdfioDictGetDate`](../../docs/core_catalog/bindings/document.lm2#L90499)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioDictGetDate(dict := input_dict; key := input_key)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio.h:162](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L162)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_a413c6aa81077318).

- [`document\pdf\pdfioDictGetDict`](../../docs/core_catalog/bindings/document.lm2#L90437)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioDictGetDict(dict := input_dict; key := input_key)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio.h:163](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L163)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_2e2523a00a02bf11).

- [`document\pdf\pdfioDictGetKey`](../../docs/core_catalog/bindings/document.lm2#L90753)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioDictGetKey(dict := input_dict; n := input_n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio.h:164](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L164)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_7f28308c4830d8da).

- [`document\pdf\pdfioDictGetName`](../../docs/core_catalog/bindings/document.lm2#L90471)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioDictGetName(dict := input_dict; key := input_key)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio.h:165](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L165)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_33a23cff58521e3b).

- [`document\pdf\pdfioDictGetNumPairs`](../../docs/core_catalog/bindings/document.lm2#L91986)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioDictGetNumPairs(dict := input_dict)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio.h:166](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L166)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_2a874837a6573db7).

- [`document\pdf\pdfioDictGetNumber`](../../docs/core_catalog/bindings/document.lm2#L90510)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioDictGetNumber(dict := input_dict; key := input_key)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio.h:167](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L167)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_e689e203ad953e3d).

- [`document\pdf\pdfioDictGetObj`](../../docs/core_catalog/bindings/document.lm2#L90532)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioDictGetObj(dict := input_dict; key := input_key)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio.h:168](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L168)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_8d1da5fc2af4030c).

- [`document\pdf\pdfioDictGetType`](../../docs/core_catalog/bindings/document.lm2#L90488)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioDictGetType(dict := input_dict; key := input_key)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio.h:171](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L171)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_9495b9dd0e11908c).

- [`document\pdf\pdfioDictIterateKeys`](../../docs/core_catalog/bindings/document.lm2#L90741)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioDictIterateKeys(dict := input_dict; cb := input_cb; cb_data := input_cb_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio.h:172](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L172)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_a4de7bb3787b64e7).

- [`document\pdf\pdfioDictSetArray`](../../docs/core_catalog/bindings/document.lm2#L90653)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioDictSetArray(dict := input_dict; key := input_key; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio.h:173](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L173)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_de0f585b6029b62d).

- [`document\pdf\pdfioDictSetBinary`](../../docs/core_catalog/bindings/document.lm2#L90639)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioDictSetBinary(dict := input_dict; key := input_key; value := input_value; valuelen := input_valuelen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio.h:174](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L174)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_abd578f3f8cadc6d).

- [`document\pdf\pdfioDictSetBoolean`](../../docs/core_catalog/bindings/document.lm2#L90546)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioDictSetBoolean(dict := input_dict; key := input_key; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio.h:175](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L175)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_75c769e441c49f6c).

- [`document\pdf\pdfioDictSetDate`](../../docs/core_catalog/bindings/document.lm2#L90560)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioDictSetDate(dict := input_dict; key := input_key; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio.h:176](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L176)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_e794d9a2ffe9cea6).

- [`document\pdf\pdfioDictSetDict`](../../docs/core_catalog/bindings/document.lm2#L90623)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioDictSetDict(dict := input_dict; key := input_key; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio.h:177](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L177)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_dc5e5c51091c2976).

- [`document\pdf\pdfioDictSetName`](../../docs/core_catalog/bindings/document.lm2#L90602)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioDictSetName(dict := input_dict; key := input_key; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio.h:178](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L178)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_d6c7b222bb8f3fab).

- [`document\pdf\pdfioDictSetNull`](../../docs/core_catalog/bindings/document.lm2#L90460)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioDictSetNull(dict := input_dict; key := input_key)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio.h:179](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L179)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_33fedf66778837c9).

- [`document\pdf\pdfioDictSetNumber`](../../docs/core_catalog/bindings/document.lm2#L90574)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioDictSetNumber(dict := input_dict; key := input_key; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio.h:180](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L180)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_a592f32ef6534d33).

- [`document\pdf\pdfioDictSetObj`](../../docs/core_catalog/bindings/document.lm2#L90681)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioDictSetObj(dict := input_dict; key := input_key; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio.h:181](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L181)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_cebb6605eb8c13ba).

### Потоки содержимого

| Аргументы | Назначение и использование |
| --- | --- |
| `st` | Документ, страница, PDF-объект, словарь/массив, поток содержимого или шрифт. Эти объекты создаются в контексте соответствующего документа. |
| `buffer`, `bytes`, `bufsize`, `s`, `format`, `varargs` | Читаемые/записываемые байты и длина, либо строка/формат вывода. Поток хранит текущую позицию между последовательными вызовами. |

- [`document\pdf\pdfioStreamClose`](../../docs/core_catalog/bindings/document.lm2#L92260)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioStreamClose(st := input_st)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio.h:244](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L244)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_b25329a67df41f71).

- [`document\pdf\pdfioStreamConsume`](../../docs/core_catalog/bindings/document.lm2#L91880)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioStreamConsume(st := input_st; bytes := input_bytes)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio.h:245](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L245)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_73b1d76620870f54).

- [`document\pdf\pdfioStreamGetToken`](../../docs/core_catalog/bindings/document.lm2#L91868)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioStreamGetToken(st := input_st; buffer := input_buffer; bufsize := input_bufsize)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio.h:246](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L246)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_a2721e1c2d10c5d6).

- [`document\pdf\pdfioStreamPeek`](../../docs/core_catalog/bindings/document.lm2#L91847)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioStreamPeek(st := input_st; buffer := input_buffer; bytes := input_bytes)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio.h:247](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L247)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_f1b50d6a0e77034a).

- [`document\pdf\pdfioStreamPrintf`](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_fe9c9099165e144e)

  **Форма вызова:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  Источник: [pdfio.h:248](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L248)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_fe9c9099165e144e).

- [`document\pdf\pdfioStreamPuts`](../../docs/core_catalog/bindings/document.lm2#L91381)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioStreamPuts(st := input_st; s := input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio.h:250](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L250)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_be635a34b8fe5100).

- [`document\pdf\pdfioStreamRead`](../../docs/core_catalog/bindings/document.lm2#L91854)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioStreamRead(st := input_st; buffer := input_buffer; bytes := input_bytes)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio.h:251](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L251)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_37f9b05a7022d43a).

- [`document\pdf\pdfioStreamWrite`](../../docs/core_catalog/bindings/document.lm2#L91409)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioStreamWrite(st := input_st; buffer := input_buffer; bytes := input_bytes)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio.h:252](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L252)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_b62dbe94266a35d7).

### Геометрия и состояние содержимого

| Аргументы | Назначение и использование |
| --- | --- |
| `st`, `pdf`, `page`, `dict` | Документ, страница, PDF-объект, словарь/массив, поток содержимого или шрифт. Эти объекты создаются в контексте соответствующего документа. |
| `width`, `x`, `y`, `x1`, `y1`, `x2`, `y2`, `tx` | Координаты и размеры в пространстве страницы PDF. Display_width/display_height задают размер размещения изображения отдельно от его пиксельных размеров. |
| `colour`, `fill_colour`, `border_width`, `xradius`, `yradius`, `m`, `sx`, `sy` | Цвета обводки/заливки, толщина и геометрия контура. Матрица/масштабы меняют координаты, even_odd выбирает правило заливки. |

- [`document\pdf\pdf_add_cubic_bezier`](../../docs/core_catalog/bindings/document.lm2#L89579)

  Добавьте в документ кубическую кривую Безье

  **Результат:** 0 в случае успеха, < 0 в случае неудачи.

  **Форма вызова:**

  ```lm2
  document\pdf\pdfgen\pdf_add_cubic_bezier(pdf := input_pdf; page := input_page; x1 := input_x1; y1 := input_y1; x2 := input_x2; y2 := input_y2; xq1 := input_xq1; yq1 := input_yq1; xq2 := input_xq2; yq2 := input_yq2; width := input_width; colour := input_colour)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfgen.h:335](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L335) · [pdfgen.h:351](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L351)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_pdfgen.ru.md#method-capi_1a17667a1f85af20).

- [`document\pdf\pdf_add_ellipse`](../../docs/core_catalog/bindings/document.lm2#L89631)

  Добавьте эллипс в документ

  **Результат:** 0 в случае успеха, < 0 в случае неудачи.

  **Форма вызова:**

  ```lm2
  document\pdf\pdfgen\pdf_add_ellipse(pdf := input_pdf; page := input_page; x := input_x; y := input_y; xradius := input_xradius; yradius := input_yradius; width := input_width; colour := input_colour; fill_colour := input_fill_colour)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfgen.h:391](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L391) · [pdfgen.h:404](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L404)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_pdfgen.ru.md#method-capi_f413221b3703a0f5).

- [`document\pdf\pdf_add_polygon`](../../docs/core_catalog/bindings/document.lm2#L89928)

  Добавьте контурный многоугольник в документ

  **Результат:** 0 в случае успеха, < 0 в случае неудачи.

  **Форма вызова:**

  ```lm2
  document\pdf\pdfgen\pdf_add_polygon(pdf := input_pdf; page := input_page; x := input_x; y := input_y; count := input_count; border_width := input_border_width; colour := input_colour)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfgen.h:456](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L456) · [pdfgen.h:467](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L467)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_pdfgen.ru.md#method-capi_989a3135dd634eb5).

- [`document\pdf\pdf_add_quadratic_bezier`](../../docs/core_catalog/bindings/document.lm2#L89865)

  Добавьте в документ квадратичную кривую Безье

  **Результат:** 0 в случае успеха, < 0 в случае неудачи.

  **Форма вызова:**

  ```lm2
  document\pdf\pdfgen\pdf_add_quadratic_bezier(pdf := input_pdf; page := input_page; x1 := input_x1; y1 := input_y1; x2 := input_x2; y2 := input_y2; xq1 := input_xq1; yq1 := input_yq1; width := input_width; colour := input_colour)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfgen.h:356](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L356) · [pdfgen.h:370](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L370)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_pdfgen.ru.md#method-capi_7c342e1cfffe64f3).

- [`document\pdf\pdfioContentBeginMarked`](../../docs/core_catalog/bindings/document.lm2#L91332)

  PDF function рисования контента...

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioContentBeginMarked(st := input_st; tag := input_tag; dict := input_dict)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio-content.h:71](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L71) · [pdfio-content.h:72](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L72)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_fe05d65dab9bdebe).

- [`document\pdf\pdfioContentEndMarked`](../../docs/core_catalog/bindings/document.lm2#L92210)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioContentEndMarked(st := input_st)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio-content.h:75](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L75)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_2931cb3a9b38fa9b).

- [`document\pdf\pdfioContentMatrixConcat`](../../docs/core_catalog/bindings/document.lm2#L91445)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioContentMatrixConcat(st := input_st; m := input_m)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio-content.h:78](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L78)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_e76f9d4d5575d852).

- [`document\pdf\pdfioContentMatrixScale`](../../docs/core_catalog/bindings/document.lm2#L91601)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioContentMatrixScale(st := input_st; sx := input_sx; sy := input_sy)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio-content.h:80](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L80)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_a35cc59cd2011c96).

- [`document\pdf\pdfioContentMatrixTranslate`](../../docs/core_catalog/bindings/document.lm2#L91614)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioContentMatrixTranslate(st := input_st; tx := input_tx; ty := input_ty)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio-content.h:81](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L81)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_f3e2895601f52d91).

- [`document\pdf\pdfioContentRestore`](../../docs/core_catalog/bindings/document.lm2#L92225)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioContentRestore(st := input_st)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio-content.h:90](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L90)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_b98461d5b6852b6d).

- [`document\pdf\pdfioContentSave`](../../docs/core_catalog/bindings/document.lm2#L92230)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioContentSave(st := input_st)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio-content.h:91](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L91)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_4f83d7353c43eb0f).

- [`document\pdf\pdfioContentSetFlatness`](../../docs/core_catalog/bindings/document.lm2#L91486)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioContentSetFlatness(st := input_st; f := input_f)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio-content.h:99](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L99)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_717bc506cd33f850).

- [`document\pdf\pdfioContentSetMiterLimit`](../../docs/core_catalog/bindings/document.lm2#L91537)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioContentSetMiterLimit(st := input_st; limit := input_limit)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio-content.h:103](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L103)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_6dbd35187854ac98).

### Шрифты и вспомогательные данные

| Аргументы | Назначение и использование |
| --- | --- |
| `font` | Документ, страница, PDF-объект, словарь/массив, поток содержимого или шрифт. Эти объекты создаются в контексте соответствующего документа. |
| `err_cb`, `err_data`, `filename`, `data`, `data_size` | Файл или байтовое содержимое и callbacks ввода-вывода, ошибок/пароля. Пользовательское состояние передаётся вместе с каждым callback. |
| `font`, `s`, `size` | Шрифт, текст, размер и параметры расположения. Wrap_width ограничивает перенос, align выбирает выравнивание, text_width принимает рассчитанную ширину. |

- [`document\pdf\ttfCreate`](../../docs/core_catalog/bindings/document.lm2#L90178)

  function...

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\ttfCreate(filename := input_filename; idx := input_idx; err_cb := input_err_cb; err_data := input_err_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ttf.h:79](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L79) · [ttf.h:83](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L83)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_7cc0b7c7aa248637).

- [`document\pdf\ttfCreateData`](../../docs/core_catalog/bindings/document.lm2#L90196)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\ttfCreateData(data := input_data; data_size := input_data_size; idx := input_idx; err_cb := input_err_cb; err_data := input_err_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ttf.h:84](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L84)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_ca483cd1b5c50341).

- [`document\pdf\ttfDelete`](../../docs/core_catalog/bindings/document.lm2#L92381)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\ttfDelete(font := input_font)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ttf.h:85](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L85)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_ebe7fc22008a296f).

- [`document\pdf\ttfGetAscent`](../../docs/core_catalog/bindings/document.lm2#L92339)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\ttfGetAscent(font := input_font)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ttf.h:86](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L86)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_507901e4d377d1b0).

- [`document\pdf\ttfGetBounds`](../../docs/core_catalog/bindings/document.lm2#L91920)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\ttfGetBounds(font := input_font; bounds := input_bounds)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ttf.h:87](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L87)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_3a08f36611769fa8).

- [`document\pdf\ttfGetCMap`](../../docs/core_catalog/bindings/document.lm2#L91932)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\ttfGetCMap(font := input_font; num_cmap := input_num_cmap)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ttf.h:88](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L88)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_76b2cc8cc8b4439f).

- [`document\pdf\ttfGetCopyright`](../../docs/core_catalog/bindings/document.lm2#L92279)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\ttfGetCopyright(font := input_font)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ttf.h:90](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L90)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_913a7cbf7661a70c).

- [`document\pdf\ttfGetDescent`](../../docs/core_catalog/bindings/document.lm2#L92349)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\ttfGetDescent(font := input_font)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ttf.h:91](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L91)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_ea56518d38e0bb4c).

- [`document\pdf\ttfGetExtents`](../../docs/core_catalog/bindings/document.lm2#L91896)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\ttfGetExtents(font := input_font; size := input_size; s := input_s; extents := input_extents)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ttf.h:92](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L92)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_486997861e5fab56).

- [`document\pdf\ttfGetFamily`](../../docs/core_catalog/bindings/document.lm2#L92284)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\ttfGetFamily(font := input_font)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ttf.h:93](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L93)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_757474180b249c6d).

- [`document\pdf\ttfGetItalicAngle`](../../docs/core_catalog/bindings/document.lm2#L92330)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\ttfGetItalicAngle(font := input_font)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ttf.h:94](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L94)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_67c414ed3a794da3).

- [`document\pdf\ttfGetPostScriptName`](../../docs/core_catalog/bindings/document.lm2#L92289)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\ttfGetPostScriptName(font := input_font)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ttf.h:98](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L98)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_0fc0d18ddc682644).

- [`document\pdf\ttfGetStretch`](../../docs/core_catalog/bindings/document.lm2#L92303)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\ttfGetStretch(font := input_font)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ttf.h:99](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L99)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_5e93d65b5c61f2d6).

- [`document\pdf\ttfGetStyle`](../../docs/core_catalog/bindings/document.lm2#L92312)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\ttfGetStyle(font := input_font)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ttf.h:100](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L100)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_59d3d98e69266d4c).

- [`document\pdf\ttfGetVersion`](../../docs/core_catalog/bindings/document.lm2#L92294)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\ttfGetVersion(font := input_font)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ttf.h:101](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L101)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_fe09e61d9d12d481).

- [`document\pdf\ttfGetWeight`](../../docs/core_catalog/bindings/document.lm2#L92321)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\ttfGetWeight(font := input_font)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ttf.h:103](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L103)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_58213007a1871420).

- [`document\pdf\ttfIsFixedPitch`](../../docs/core_catalog/bindings/document.lm2#L92270)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\ttfIsFixedPitch(font := input_font)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ttf.h:105](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L105)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_977f09f213b685a7).

<a id="purpose-pages"></a>
## Страницы и размеры

Страницу создают с размерами и областью содержимого, затем добавляют в документ. Номер страницы, её ширина и высота относятся к странице; размер PDF-массива считает элементы отдельного объекта.

| Аргументы | Назначение и использование |
| --- | --- |
| `pdf`, `page`, `font`, `dict`, `a`, `st` | Документ, страница, PDF-объект, словарь/массив, поток содержимого или шрифт. Эти объекты создаются в контексте соответствующего документа. |
| `width`, `height` | Координаты и размеры в пространстве страницы PDF. Display_width/display_height задают размер размещения изображения отдельно от его пиксельных размеров. |
| `n`, `srcpage`, `dict`, `degrees`, `decode`, `ch` | Номер/исходная страница, словарь параметров и угол поворота. Decode выбирает декодирование открываемого потока страницы, ch используется для ширины символа. |

- [`document\pdf\pdf_append_page`](../../docs/core_catalog/bindings/document.lm2#L89516)

  Добавить новую страницу в данный PDF-файл

  **Результат:** новый object страницы

  **Форма вызова:**

  ```lm2
  document\pdf\pdfgen\pdf_append_page(pdf := input_pdf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfgen.h:251](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L251) · [pdfgen.h:256](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L256)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_pdfgen.ru.md#method-capi_268c763fd31be329).

- [`document\pdf\pdf_height`](../../docs/core_catalog/bindings/document.lm2#L89497)

  Получает высоту документа PDF.

  **Результат:** высота документа PDF (в пунктах)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfgen\pdf_height(pdf := input_pdf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfgen.h:237](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L237) · [pdfgen.h:242](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L242)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_pdfgen.ru.md#method-capi_0664010e65fe2217).

- [`document\pdf\pdf_page_set_size`](../../docs/core_catalog/bindings/document.lm2#L89835)

  Отрегулируйте ширину/высоту конкретной страницы

  **Результат:** < 0 в случае неудачи, 0 в случае успеха.

  **Форма вызова:**

  ```lm2
  document\pdf\pdfgen\pdf_page_set_size(pdf := input_pdf; page := input_page; width := input_width; height := input_height)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfgen.h:258](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L258) · [pdfgen.h:266](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L266)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_pdfgen.ru.md#method-capi_6c560ee1679af1ca).

- [`document\pdf\pdf_width`](../../docs/core_catalog/bindings/document.lm2#L89504)

  Получает ширину документа PDF.

  **Результат:** ширина документа PDF (в пунктах)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfgen\pdf_width(pdf := input_pdf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfgen.h:244](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L244) · [pdfgen.h:249](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L249)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_pdfgen.ru.md#method-capi_69504dbf1022ce9e).

- [`document\pdf\pdfioArrayGetSize`](../../docs/core_catalog/bindings/document.lm2#L91964)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioArrayGetSize(a := input_a)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio.h:151](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L151)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_98004f45defe6c26).

- [`document\pdf\pdfioContentMatrixRotate`](../../docs/core_catalog/bindings/document.lm2#L91475)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioContentMatrixRotate(st := input_st; degrees := input_degrees)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio-content.h:79](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L79)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_2403ecd85f2ab93d).

- [`document\pdf\pdfioFileCreatePage`](../../docs/core_catalog/bindings/document.lm2#L91057)

  TODO: Добавить номер, array, string и т. д. версии pdfioFileCreateObject?

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioFileCreatePage(pdf := input_pdf; dict := input_dict)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio.h:193](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L193) · [pdfio.h:194](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L194)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_74341e051cc26654).

- [`document\pdf\pdfioFileGetNumPages`](../../docs/core_catalog/bindings/document.lm2#L92101)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioFileGetNumPages(pdf := input_pdf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio.h:208](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L208)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_0f84f2a6e707f7fe).

- [`document\pdf\pdfioFileGetPage`](../../docs/core_catalog/bindings/document.lm2#L91122)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioFileGetPage(pdf := input_pdf; n := input_n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio.h:210](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L210)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_2ab1f53e766b754d).

- [`document\pdf\pdfioPageCopy`](../../docs/core_catalog/bindings/document.lm2#L91104)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioPageCopy(pdf := input_pdf; srcpage := input_srcpage)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio.h:240](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L240)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_3083fee127addc05).

- [`document\pdf\pdfioPageGetNumStreams`](../../docs/core_catalog/bindings/document.lm2#L92200)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioPageGetNumStreams(page := input_page)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio.h:241](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L241)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_1e072020267469b5).

- [`document\pdf\pdfioPageOpenStream`](../../docs/core_catalog/bindings/document.lm2#L91261)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioPageOpenStream(page := input_page; n := input_n; decode := input_decode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio.h:242](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L242)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_efb75499db865525).

- [`document\pdf\ttfGetCapHeight`](../../docs/core_catalog/bindings/document.lm2#L92344)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\ttfGetCapHeight(font := input_font)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ttf.h:89](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L89)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_758866442027eea6).

- [`document\pdf\ttfGetWidth`](../../docs/core_catalog/bindings/document.lm2#L91908)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\ttfGetWidth(font := input_font; ch := input_ch)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ttf.h:102](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L102)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_50a773a03e338300).

- [`document\pdf\ttfGetXHeight`](../../docs/core_catalog/bindings/document.lm2#L92364)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\ttfGetXHeight(font := input_font)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ttf.h:104](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L104)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_46f241ec40a24c41).

<a id="example-capi_69504dbf1022ce9e"></a>
### Шаблон вызова: `document\pdf\pdf_width`

Чтение заданной ширины ещё не сохранённого документа размером 300 × 200 пунктов.

Для этого вызова вызывающий код подготавливает значения DATA, описанные ниже. Шаблон использует уже созданные нативные ресурсы и буферы; их время жизни охватывает вызов.

```lm2
Examples:
    usage:
        c.lmx_documents_pdfgen_readonly_struct_pdf_doc_fc57d5c53a: pdf
        return: float
        run:
            return: document\pdf\pdf_width(pdf := pdf)
```

Нативные входы этого примера:

| Аргумент | Значение и смысл |
| --- | --- |
| `pdf` | A live pdf_doc successfully created with width 300.0 and height 200.0 points; no output file is opened. |

Условия этого примера:

- Keep the document alive through the query and release it with pdf_destroy afterward.

Проверка ожидает нативный результат: `300.0`.

[Пример LMX](../../docs/core_catalog/bindings/documents_pdfgen.help.lm2#L46) · [Проверка LMX](../../docs/core_catalog/bindings/documents_pdfgen.help.lm2#L59)

Статус исполнения проверок: `NOT_RUN`.

<a id="example-capi_98004f45defe6c26"></a>
### Шаблон вызова: `document\pdf\pdfioArrayGetSize`

Подсчёт двух числовых значений в PDF-массиве.

Для этого вызова вызывающий код подготавливает значения DATA, описанные ниже. Шаблон использует уже созданные нативные ресурсы и буферы; их время жизни охватывает вызов.

```lm2
Examples:
    usage:
        @c.pdfio_array_t: a
        return: size_t
        run:
            return: document\pdf\pdfioArrayGetSize(a := a)
```

Нативные входы этого примера:

| Аргумент | Значение и смысл |
| --- | --- |
| `a` | A pdfio_array_t created in a live fixture-owned pdfio_file_t, with two successful pdfioArrayAppendNumber operations for 1 and 2. |

Условия этого примера:

- Use an isolated in-memory or disposable output fixture and verify both append operations before calling the accessor.
- The array belongs to its PDFio file; keep that file open through the call and release the file through PDFio after the test.

Проверка ожидает нативный результат: `2`.

[Пример LMX](../../docs/core_catalog/bindings/pdf_extra_pdfio.help.lm2#L47) · [Проверка LMX](../../docs/core_catalog/bindings/pdf_extra_pdfio.help.lm2#L60)

Статус исполнения проверок: `NOT_RUN`.

<a id="purpose-text"></a>
## Текст и шрифты

Для текста выбирают шрифт, размер и параметры размещения, затем записывают строки. Измерение ширины помогает выравниванию и переносу; кодировка строки определяется выбранным текстовым интерфейсом.

| Аргументы | Назначение и использование |
| --- | --- |
| `st`, `pdf`, `font`, `dict`, `page`, `a`, `obj` | Документ, страница, PDF-объект, словарь/массив, поток содержимого или шрифт. Эти объекты создаются в контексте соответствующего документа. |
| `tx`, `ty`, `xoff`, `yoff`, `height` | Координаты и размеры в пространстве страницы PDF. Display_width/display_height задают размер размещения изображения отдельно от его пиксельных размеров. |
| `unicode`, `font`, `s`, `size`, `name`, `text`, `spacing`, `font_name` | Шрифт, текст, размер и параметры расположения. Wrap_width ограничивает перенос, align выбирает выравнивание, text_width принимает рассчитанную ширину. |

- [`document\pdf\pdf_add_text`](../../docs/core_catalog/bindings/document.lm2#L89603)

  Добавьте текстовую string в документ

  **Результат:** 0 в случае успеха, < 0 в случае неудачи.

  **Форма вызова:**

  ```lm2
  document\pdf\pdfgen\pdf_add_text(pdf := input_pdf; page := input_page; text := input_text; size := input_size; xoff := input_xoff; yoff := input_yoff; colour := input_colour)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfgen.h:285](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L285) · [pdfgen.h:296](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L296)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_pdfgen.ru.md#method-capi_030ad8ee2780a076).

- [`document\pdf\pdf_add_text_wrap`](../../docs/core_catalog/bindings/document.lm2#L89988)

  Добавьте в документ текстовую string, перенеся ее, если она слишком длинная.

  **Результат:** < 0 в случае неудачи, >= 0 в случае успеха.

  **Форма вызова:**

  ```lm2
  document\pdf\pdfgen\pdf_add_text_wrap(pdf := input_pdf; page := input_page; text := input_text; size := input_size; xoff := input_xoff; yoff := input_yoff; colour := input_colour; wrap_width := input_wrap_width; align := input_align; height := input_height)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfgen.h:300](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L300) · [pdfgen.h:315](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L315)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_pdfgen.ru.md#method-capi_8fc3a9675c1fc27c).

- [`document\pdf\pdf_get_font_text_width`](../../docs/core_catalog/bindings/document.lm2#L89765)

  Вычислить ширину заданной string в текущем шрифте

  **Результат:** < 0 в случае неудачи, 0 в случае успеха.

  **Форма вызова:**

  ```lm2
  document\pdf\pdfgen\pdf_get_font_text_width(pdf := input_pdf; font_name := input_font_name; text := input_text; size := input_size; text_width := input_text_width)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfgen.h:220](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L220) · [pdfgen.h:234](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L234)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_pdfgen.ru.md#method-capi_c6041e80ea268b49).

- [`document\pdf\pdf_set_font`](../../docs/core_catalog/bindings/document.lm2#L89958)

  Устанавливает шрифт, используемый для текстовых object. Значением по умолчанию является Times-Roman, если эта function не вызывается. Примечание. Выбор шрифта должен быть выполнен до вывода текста и останется до тех пор, пока pdf_set_font не будет вызван снова.

  **Результат:** < 0 в случае неудачи, 0 в случае успеха.

  **Форма вызова:**

  ```lm2
  document\pdf\pdfgen\pdf_set_font(pdf := input_pdf; font := input_font)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfgen.h:205](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L205) · [pdfgen.h:218](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L218)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_pdfgen.ru.md#method-capi_5281e01e5fb4f699).

- [`document\pdf\pdfioArrayAppendString`](../../docs/core_catalog/bindings/document.lm2#L90248)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioArrayAppendString(a := input_a; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio.h:140](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L140)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_d88155222432ef01).

- [`document\pdf\pdfioArrayGetString`](../../docs/core_catalog/bindings/document.lm2#L90356)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioArrayGetString(a := input_a; n := input_n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio.h:152](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L152)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_ad8f8df992374a2f).

- [`document\pdf\pdfioContentSetTextCharacterSpacing`](../../docs/core_catalog/bindings/document.lm2#L91570)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioContentSetTextCharacterSpacing(st := input_st; spacing := input_spacing)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio-content.h:110](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L110)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_6401884f7c91839b).

- [`document\pdf\pdfioContentSetTextFont`](../../docs/core_catalog/bindings/document.lm2#L91395)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioContentSetTextFont(st := input_st; name := input_name; size := input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio-content.h:111](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L111)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_03b7d4f811c0fc36).

- [`document\pdf\pdfioContentSetTextLeading`](../../docs/core_catalog/bindings/document.lm2#L91526)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioContentSetTextLeading(st := input_st; leading := input_leading)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio-content.h:112](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L112)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_29f7c0baad9d8d47).

- [`document\pdf\pdfioContentSetTextMatrix`](../../docs/core_catalog/bindings/document.lm2#L91451)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioContentSetTextMatrix(st := input_st; m := input_m)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio-content.h:113](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L113)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_4da7e77588c4850a).

- [`document\pdf\pdfioContentSetTextRenderingMode`](../../docs/core_catalog/bindings/document.lm2#L91463)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioContentSetTextRenderingMode(st := input_st; mode := input_mode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio-content.h:114](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L114)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_3f51cac8b6bee61d).

- [`document\pdf\pdfioContentSetTextRise`](../../docs/core_catalog/bindings/document.lm2#L91559)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioContentSetTextRise(st := input_st; rise := input_rise)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio-content.h:115](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L115)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_50dd6ba19cf64f1c).

- [`document\pdf\pdfioContentSetTextWordSpacing`](../../docs/core_catalog/bindings/document.lm2#L91576)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioContentSetTextWordSpacing(st := input_st; spacing := input_spacing)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio-content.h:116](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L116)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_27099eb5337c6964).

- [`document\pdf\pdfioContentSetTextXScaling`](../../docs/core_catalog/bindings/document.lm2#L91548)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioContentSetTextXScaling(st := input_st; percent := input_percent)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio-content.h:117](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L117)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_2ba44347923507e0).

- [`document\pdf\pdfioContentTextBegin`](../../docs/core_catalog/bindings/document.lm2#L92240)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioContentTextBegin(st := input_st)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio-content.h:119](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L119)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_bd3e56e483ff65c1).

- [`document\pdf\pdfioContentTextEnd`](../../docs/core_catalog/bindings/document.lm2#L92245)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioContentTextEnd(st := input_st)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio-content.h:120](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L120)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_08756c8eda5dfd77).

- [`document\pdf\pdfioContentTextMeasure`](../../docs/core_catalog/bindings/document.lm2#L91235)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioContentTextMeasure(font := input_font; s := input_s; size := input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio-content.h:121](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L121)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_7c49212f4010fba2).

- [`document\pdf\pdfioContentTextMoveLine`](../../docs/core_catalog/bindings/document.lm2#L91621)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioContentTextMoveLine(st := input_st; tx := input_tx; ty := input_ty)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio-content.h:122](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L122)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_2a9729c147729077).

- [`document\pdf\pdfioContentTextMoveTo`](../../docs/core_catalog/bindings/document.lm2#L91628)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioContentTextMoveTo(st := input_st; tx := input_tx; ty := input_ty)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio-content.h:123](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L123)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_103b6013ebcf958c).

- [`document\pdf\pdfioContentTextNewLine`](../../docs/core_catalog/bindings/document.lm2#L92250)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioContentTextNewLine(st := input_st)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio-content.h:124](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L124)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_24b7490dcaf81833).

- [`document\pdf\pdfioContentTextNewLineShow`](../../docs/core_catalog/bindings/document.lm2#L91666)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioContentTextNewLineShow(st := input_st; ws := input_ws; cs := input_cs; unicode := input_unicode; s := input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio-content.h:125](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L125)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_239f77af6a6b69bf).

- [`document\pdf\pdfioContentTextNewLineShowf`](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_5b95c2427c2d51dc)

  **Форма вызова:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  Источник: [pdfio-content.h:126](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L126)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_5b95c2427c2d51dc).

- [`document\pdf\pdfioContentTextNextLine`](../../docs/core_catalog/bindings/document.lm2#L92255)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioContentTextNextLine(st := input_st)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio-content.h:127](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_75cd13b37193d279).

- [`document\pdf\pdfioContentTextShow`](../../docs/core_catalog/bindings/document.lm2#L91299)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioContentTextShow(st := input_st; unicode := input_unicode; s := input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio-content.h:128](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L128)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_56b6686b30dd04be).

- [`document\pdf\pdfioContentTextShowJustified`](../../docs/core_catalog/bindings/document.lm2#L91317)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioContentTextShowJustified(st := input_st; unicode := input_unicode; num_fragments := input_num_fragments; offsets := input_offsets; fragments := input_fragments)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio-content.h:130](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L130)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_55c177b6b7717180).

- [`document\pdf\pdfioContentTextShowf`](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_65eedb18d8721ca4)

  **Форма вызова:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  Источник: [pdfio-content.h:129](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L129)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_65eedb18d8721ca4).

- [`document\pdf\pdfioDictGetString`](../../docs/core_catalog/bindings/document.lm2#L90477)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioDictGetString(dict := input_dict; key := input_key)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio.h:170](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L170)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_450b4d135b979dfd).

- [`document\pdf\pdfioDictSetString`](../../docs/core_catalog/bindings/document.lm2#L90609)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioDictSetString(dict := input_dict; key := input_key; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio.h:183](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L183)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_0ca0e8a64b666478).

- [`document\pdf\pdfioDictSetStringf`](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_7ded590aebc08b0b)

  **Форма вызова:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  Источник: [pdfio.h:184](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L184)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_7ded590aebc08b0b).

- [`document\pdf\pdfioFileCreateFontObjFromBase`](../../docs/core_catalog/bindings/document.lm2#L90765)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioFileCreateFontObjFromBase(pdf := input_pdf; name := input_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio-content.h:134](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L134)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_8970ad8773ffa630).

- [`document\pdf\pdfioFileCreateFontObjFromData`](../../docs/core_catalog/bindings/document.lm2#L90952)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioFileCreateFontObjFromData(pdf := input_pdf; data := input_data; datasize := input_datasize; unicode := input_unicode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio-content.h:135](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L135)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_62d9dbc86026d62f).

- [`document\pdf\pdfioFileCreateFontObjFromFile`](../../docs/core_catalog/bindings/document.lm2#L90860)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioFileCreateFontObjFromFile(pdf := input_pdf; filename := input_filename; unicode := input_unicode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio-content.h:136](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L136)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_541b7818418f4d20).

- [`document\pdf\pdfioFileCreateStringObj`](../../docs/core_catalog/bindings/document.lm2#L90782)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioFileCreateStringObj(pdf := input_pdf; s := input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio.h:195](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L195)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_abf103b33629f376).

- [`document\pdf\pdfioPageDictAddFont`](../../docs/core_catalog/bindings/document.lm2#L90694)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioPageDictAddFont(dict := input_dict; name := input_name; obj := input_obj)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio-content.h:149](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L149)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_594e29f8a624b1d9).

- [`document\pdf\pdfioStreamPutChar`](../../docs/core_catalog/bindings/document.lm2#L91833)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioStreamPutChar(st := input_st; ch := input_ch)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio.h:249](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L249)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_9577cb75de8d6e2a).

- [`document\pdf\pdfioStringCreate`](../../docs/core_catalog/bindings/document.lm2#L90793)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioStringCreate(pdf := input_pdf; s := input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio.h:254](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L254)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_8f39231666704616).

- [`document\pdf\pdfioStringCreatef`](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_c9bc6f4ed40c468d)

  **Форма вызова:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  Источник: [pdfio.h:255](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L255)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_c9bc6f4ed40c468d).

- [`document\pdf\ttfGetMaxChar`](../../docs/core_catalog/bindings/document.lm2#L92354)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\ttfGetMaxChar(font := input_font)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ttf.h:95](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L95)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_c1df1181096df88e).

- [`document\pdf\ttfGetMinChar`](../../docs/core_catalog/bindings/document.lm2#L92359)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\ttfGetMinChar(font := input_font)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ttf.h:96](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L96)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_80748c972ef52cd0).

- [`document\pdf\ttfGetNumFonts`](../../docs/core_catalog/bindings/document.lm2#L92373)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\ttfGetNumFonts(font := input_font)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ttf.h:97](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L97)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_2dc6f4ffcce21db2).

<a id="purpose-drawing"></a>
## Графика и цвета

Контур строят из отрезков и кривых, затем обводят или заполняют. Цвет, толщина линии, преобразование координат и clipping задают состояние рисования.

| Аргументы | Назначение и использование |
| --- | --- |
| `st`, `pdf`, `page`, `dict` | Документ, страница, PDF-объект, словарь/массив, поток содержимого или шрифт. Эти объекты создаются в контексте соответствующего документа. |
| `y`, `x`, `width`, `height`, `x1`, `y1`, `x2`, `y2` | Координаты и размеры в пространстве страницы PDF. Display_width/display_height задают размер размещения изображения отдельно от его пиксельных размеров. |
| `colour`, `border_width`, `even_odd`, `fill_colour`, `m`, `stroke_colour`, `stroke_width`, `radius` | Цвета обводки/заливки, толщина и геометрия контура. Матрица/масштабы меняют координаты, even_odd выбирает правило заливки. |
| `g`, `r`, `b`, `num_colors`, `name`, `c`, `m`, `k` | Компоненты RGB/CMYK, параметры цветового пространства или массив команд рисования с числом операций. |

- [`document\pdf\pdf_add_barcode`](../../docs/core_catalog/bindings/document.lm2#L89743)

  Добавьте штрих-код в документ

  **Результат:** < 0 в случае неудачи, >= 0 в случае успеха.

  **Форма вызова:**

  ```lm2
  document\pdf\pdfgen\pdf_add_barcode(pdf := input_pdf; page := input_page; code := input_code; x := input_x; y := input_y; width := input_width; height := input_height; string := input_string; colour := input_colour)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfgen.h:507](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L507) · [pdfgen.h:520](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L520)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_pdfgen.ru.md#method-capi_2c32cb1db1b808a6).

- [`document\pdf\pdf_add_circle`](../../docs/core_catalog/bindings/document.lm2#L89891)

  Добавьте круг в документ

  **Результат:** 0 в случае успеха, < 0 в случае неудачи.

  **Форма вызова:**

  ```lm2
  document\pdf\pdfgen\pdf_add_circle(pdf := input_pdf; page := input_page; x := input_x; y := input_y; radius := input_radius; width := input_width; colour := input_colour; fill_colour := input_fill_colour)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfgen.h:408](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L408) · [pdfgen.h:420](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L420)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_pdfgen.ru.md#method-capi_b30090617c8d9753).

- [`document\pdf\pdf_add_custom_path`](../../docs/core_catalog/bindings/document.lm2#L89817)

  Добавьте собственный путь к документу

  **Результат:** 0 в случае успеха, < 0 в случае неудачи.

  **Форма вызова:**

  ```lm2
  document\pdf\pdfgen\pdf_add_custom_path(pdf := input_pdf; page := input_page; operations := input_operations; operation_count := input_operation_count; stroke_width := input_stroke_width; stroke_colour := input_stroke_colour; fill_colour := input_fill_colour)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfgen.h:375](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L375) · [pdfgen.h:386](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L386)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_pdfgen.ru.md#method-capi_ca42ffc3b9d6c9a9).

- [`document\pdf\pdf_add_filled_polygon`](../../docs/core_catalog/bindings/document.lm2#L89915)

  Добавьте в документ заполненный многоугольник

  **Результат:** 0 в случае успеха, < 0 в случае неудачи.

  **Форма вызова:**

  ```lm2
  document\pdf\pdfgen\pdf_add_filled_polygon(pdf := input_pdf; page := input_page; x := input_x; y := input_y; count := input_count; border_width := input_border_width; colour := input_colour)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfgen.h:471](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L471) · [pdfgen.h:482](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L482)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_pdfgen.ru.md#method-capi_75e90b0934ed70ed).

- [`document\pdf\pdf_add_filled_rectangle`](../../docs/core_catalog/bindings/document.lm2#L89701)

  Добавьте в документ закрашенный прямоугольник

  **Результат:** 0 в случае успеха, < 0 в случае неудачи.

  **Форма вызова:**

  ```lm2
  document\pdf\pdfgen\pdf_add_filled_rectangle(pdf := input_pdf; page := input_page; x := input_x; y := input_y; width := input_width; height := input_height; border_width := input_border_width; colour := input_colour)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfgen.h:440](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L440) · [pdfgen.h:452](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L452)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_pdfgen.ru.md#method-capi_b2271a8e19431571).

- [`document\pdf\pdf_add_line`](../../docs/core_catalog/bindings/document.lm2#L89676)

  Добавьте строку в документ

  **Результат:** 0 в случае успеха, < 0 в случае неудачи.

  **Форма вызова:**

  ```lm2
  document\pdf\pdfgen\pdf_add_line(pdf := input_pdf; page := input_page; x1 := input_x1; y1 := input_y1; x2 := input_x2; y2 := input_y2; width := input_width; colour := input_colour)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfgen.h:320](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L320) · [pdfgen.h:332](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L332)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_pdfgen.ru.md#method-capi_02378b6a48c3d7be).

- [`document\pdf\pdf_add_rectangle`](../../docs/core_catalog/bindings/document.lm2#L89715)

  Добавьте контурный прямоугольник в документ

  **Результат:** 0 в случае успеха, < 0 в случае неудачи.

  **Форма вызова:**

  ```lm2
  document\pdf\pdfgen\pdf_add_rectangle(pdf := input_pdf; page := input_page; x := input_x; y := input_y; width := input_width; height := input_height; border_width := input_border_width; colour := input_colour)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfgen.h:424](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L424) · [pdfgen.h:436](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L436)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_pdfgen.ru.md#method-capi_0fc9f8b49fc9e63b).

- [`document\pdf\pdf_add_rgb24`](../../docs/core_catalog/bindings/document.lm2#L89793)

  Добавьте в документ необработанный buffer 24 bit на пиксель RGB в качестве изображения.

  **Результат:** < 0 в случае неудачи, >= 0 в случае успеха.

  **Форма вызова:**

  ```lm2
  document\pdf\pdfgen\pdf_add_rgb24(pdf := input_pdf; page := input_page; x := input_x; y := input_y; display_width := input_display_width; display_height := input_display_height; data := input_data; width := input_width; height := input_height)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfgen.h:541](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L541) · [pdfgen.h:554](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L554)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_pdfgen.ru.md#method-capi_61b9e555f702f33d).

- [`document\pdf\pdfioArrayCreateColorFromICCObj`](../../docs/core_catalog/bindings/document.lm2#L91082)

  function...

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioArrayCreateColorFromICCObj(pdf := input_pdf; icc_object := input_icc_object)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio-content.h:60](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L60) · [pdfio-content.h:65](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L65)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_6a19a7e1fd01e939).

- [`document\pdf\pdfioArrayCreateColorFromMatrix`](../../docs/core_catalog/bindings/document.lm2#L91179)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioArrayCreateColorFromMatrix(pdf := input_pdf; num_colors := input_num_colors; gamma := input_gamma; matrix := input_matrix; white_point := input_white_point)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio-content.h:66](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L66)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_0cc06e5fcf141931).

- [`document\pdf\pdfioArrayCreateColorFromPalette`](../../docs/core_catalog/bindings/document.lm2#L91147)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioArrayCreateColorFromPalette(pdf := input_pdf; num_colors := input_num_colors; colors := input_colors)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio-content.h:67](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L67)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_d8c292ef14facb46).

- [`document\pdf\pdfioArrayCreateColorFromPrimaries`](../../docs/core_catalog/bindings/document.lm2#L91209)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioArrayCreateColorFromPrimaries(pdf := input_pdf; num_colors := input_num_colors; gamma := input_gamma; wx := input_wx; wy := input_wy; rx := input_rx; ry := input_ry; gx := input_gx; gy := input_gy; bx := input_bx; by := input_by)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio-content.h:68](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L68)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_c0d0ef9dd3498f50).

- [`document\pdf\pdfioArrayCreateColorFromStandard`](../../docs/core_catalog/bindings/document.lm2#L91161)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioArrayCreateColorFromStandard(pdf := input_pdf; num_colors := input_num_colors; cs := input_cs)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio-content.h:69](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L69)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_b18764a8e7aae02e).

- [`document\pdf\pdfioContentClip`](../../docs/core_catalog/bindings/document.lm2#L91273)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioContentClip(st := input_st; even_odd := input_even_odd)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio-content.h:73](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L73)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_736ccbbdc5748892).

- [`document\pdf\pdfioContentFill`](../../docs/core_catalog/bindings/document.lm2#L91279)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioContentFill(st := input_st; even_odd := input_even_odd)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio-content.h:76](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L76)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_62290b2cd4956539).

- [`document\pdf\pdfioContentFillAndStroke`](../../docs/core_catalog/bindings/document.lm2#L91285)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioContentFillAndStroke(st := input_st; even_odd := input_even_odd)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio-content.h:77](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L77)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_8a825eddf831991a).

- [`document\pdf\pdfioContentPathClose`](../../docs/core_catalog/bindings/document.lm2#L92215)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioContentPathClose(st := input_st)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio-content.h:82](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L82)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_2b074edc7cba1d7b).

- [`document\pdf\pdfioContentPathCurve`](../../docs/core_catalog/bindings/document.lm2#L91821)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioContentPathCurve(st := input_st; x1 := input_x1; y1 := input_y1; x2 := input_x2; y2 := input_y2; x3 := input_x3; y3 := input_y3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio-content.h:83](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L83)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_2400790a543ab6c5).

- [`document\pdf\pdfioContentPathCurve13`](../../docs/core_catalog/bindings/document.lm2#L91765)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioContentPathCurve13(st := input_st; x1 := input_x1; y1 := input_y1; x3 := input_x3; y3 := input_y3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio-content.h:84](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L84)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_05c139fa17f813f9).

- [`document\pdf\pdfioContentPathCurve23`](../../docs/core_catalog/bindings/document.lm2#L91782)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioContentPathCurve23(st := input_st; x2 := input_x2; y2 := input_y2; x3 := input_x3; y3 := input_y3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio-content.h:85](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L85)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_59db04057fa6c94d).

- [`document\pdf\pdfioContentPathEnd`](../../docs/core_catalog/bindings/document.lm2#L92220)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioContentPathEnd(st := input_st)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio-content.h:86](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L86)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_142547a1f5f81c48).

- [`document\pdf\pdfioContentPathLineTo`](../../docs/core_catalog/bindings/document.lm2#L91641)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioContentPathLineTo(st := input_st; x := input_x; y := input_y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio-content.h:87](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L87)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_6dc1da7d167950b7).

- [`document\pdf\pdfioContentPathMoveTo`](../../docs/core_catalog/bindings/document.lm2#L91648)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioContentPathMoveTo(st := input_st; x := input_x; y := input_y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio-content.h:88](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L88)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_7151ed5598ab2762).

- [`document\pdf\pdfioContentPathRect`](../../docs/core_catalog/bindings/document.lm2#L91799)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioContentPathRect(st := input_st; x := input_x; y := input_y; width := input_width; height := input_height)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio-content.h:89](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L89)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_21145a614bd24101).

- [`document\pdf\pdfioContentSetDashPattern`](../../docs/core_catalog/bindings/document.lm2#L91682)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioContentSetDashPattern(st := input_st; phase := input_phase; on := input_on; off := input_off)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio-content.h:92](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L92)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_69971e4747beb8d0).

- [`document\pdf\pdfioContentSetFillColorDeviceCMYK`](../../docs/core_catalog/bindings/document.lm2#L91739)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioContentSetFillColorDeviceCMYK(st := input_st; c := input_c; m := input_m; y := input_y; k := input_k)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio-content.h:93](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L93)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_f23cadd76c510abc).

- [`document\pdf\pdfioContentSetFillColorDeviceGray`](../../docs/core_catalog/bindings/document.lm2#L91497)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioContentSetFillColorDeviceGray(st := input_st; g := input_g)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio-content.h:94](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L94)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_5c45572c435e16bc).

- [`document\pdf\pdfioContentSetFillColorDeviceRGB`](../../docs/core_catalog/bindings/document.lm2#L91697)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioContentSetFillColorDeviceRGB(st := input_st; r := input_r; g := input_g; b := input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio-content.h:95](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L95)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_0941b04df0008f97).

- [`document\pdf\pdfioContentSetFillColorGray`](../../docs/core_catalog/bindings/document.lm2#L91503)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioContentSetFillColorGray(st := input_st; g := input_g)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio-content.h:96](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L96)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_3617514c1a1f72d2).

- [`document\pdf\pdfioContentSetFillColorRGB`](../../docs/core_catalog/bindings/document.lm2#L91705)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioContentSetFillColorRGB(st := input_st; r := input_r; g := input_g; b := input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio-content.h:97](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L97)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_6fa5184ba3e03fa0).

- [`document\pdf\pdfioContentSetFillColorSpace`](../../docs/core_catalog/bindings/document.lm2#L91364)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioContentSetFillColorSpace(st := input_st; name := input_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio-content.h:98](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L98)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_14e2a08904d3f6f9).

- [`document\pdf\pdfioContentSetLineCap`](../../docs/core_catalog/bindings/document.lm2#L91421)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioContentSetLineCap(st := input_st; lc := input_lc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio-content.h:100](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L100)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_a1aa5ddfe4ff2e85).

- [`document\pdf\pdfioContentSetLineJoin`](../../docs/core_catalog/bindings/document.lm2#L91433)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioContentSetLineJoin(st := input_st; lj := input_lj)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio-content.h:101](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L101)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_71e76462834d4d55).

- [`document\pdf\pdfioContentSetLineWidth`](../../docs/core_catalog/bindings/document.lm2#L91587)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioContentSetLineWidth(st := input_st; width := input_width)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio-content.h:102](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L102)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_eb2a06a86ad24845).

- [`document\pdf\pdfioContentSetStrokeColorDeviceCMYK`](../../docs/core_catalog/bindings/document.lm2#L91748)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioContentSetStrokeColorDeviceCMYK(st := input_st; c := input_c; m := input_m; y := input_y; k := input_k)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio-content.h:104](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L104)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_326b2d5f095e7a9d).

- [`document\pdf\pdfioContentSetStrokeColorDeviceGray`](../../docs/core_catalog/bindings/document.lm2#L91509)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioContentSetStrokeColorDeviceGray(st := input_st; g := input_g)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio-content.h:105](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L105)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_8edeff5831e9d58b).

- [`document\pdf\pdfioContentSetStrokeColorDeviceRGB`](../../docs/core_catalog/bindings/document.lm2#L91713)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioContentSetStrokeColorDeviceRGB(st := input_st; r := input_r; g := input_g; b := input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio-content.h:106](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L106)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_453b81892e90f9cf).

- [`document\pdf\pdfioContentSetStrokeColorGray`](../../docs/core_catalog/bindings/document.lm2#L91515)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioContentSetStrokeColorGray(st := input_st; g := input_g)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio-content.h:107](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L107)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_8e84516cba91447b).

- [`document\pdf\pdfioContentSetStrokeColorRGB`](../../docs/core_catalog/bindings/document.lm2#L91721)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioContentSetStrokeColorRGB(st := input_st; r := input_r; g := input_g; b := input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio-content.h:108](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L108)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_c4ab5b17c9b3613d).

- [`document\pdf\pdfioContentSetStrokeColorSpace`](../../docs/core_catalog/bindings/document.lm2#L91370)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioContentSetStrokeColorSpace(st := input_st; name := input_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio-content.h:109](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L109)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_fe6fac3cc55937cb).

- [`document\pdf\pdfioContentStroke`](../../docs/core_catalog/bindings/document.lm2#L92235)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioContentStroke(st := input_st)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio-content.h:118](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L118)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_67d88a5d3f4d66eb).

- [`document\pdf\pdfioDictGetRect`](../../docs/core_catalog/bindings/document.lm2#L90715)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioDictGetRect(dict := input_dict; key := input_key; rect := input_rect)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio.h:169](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L169)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_01ea15476b91ddce).

- [`document\pdf\pdfioDictSetRect`](../../docs/core_catalog/bindings/document.lm2#L90728)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioDictSetRect(dict := input_dict; key := input_key; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio.h:182](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L182)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_6091de99c0c3604e).

- [`document\pdf\pdfioPageDictAddColorSpace`](../../docs/core_catalog/bindings/document.lm2#L90667)

  Помощники по словарям страниц...

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioPageDictAddColorSpace(dict := input_dict; name := input_name; data := input_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio-content.h:147](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L147) · [pdfio-content.h:148](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L148)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_0636184d04090281).

<a id="purpose-images"></a>
## Изображения

Изображение создают из файла или массива пикселей, связывают с ресурсами страницы и размещают в её координатах. Размеры изображения и размер на странице задаются отдельно.

| Аргументы | Назначение и использование |
| --- | --- |
| `pdf`, `obj`, `page`, `dict`, `st` | Документ, страница, PDF-объект, словарь/массив, поток содержимого или шрифт. Эти объекты создаются в контексте соответствующего документа. |
| `x`, `y`, `display_width`, `display_height`, `width`, `height` | Координаты и размеры в пространстве страницы PDF. Display_width/display_height задают размер размещения изображения отдельно от его пиксельных размеров. |
| `data`, `interpolate`, `len`, `color_data`, `w`, `h`, `width`, `height` | Исходные пиксели с размерами/числом каналов либо файл изображения. Alpha описывает прозрачность, interpolate выбирает интерполяцию при масштабировании. |

- [`document\pdf\pdf_add_image_data`](../../docs/core_catalog/bindings/document.lm2#L90014)

  Добавьте данные изображения в качестве изображения в документ. Данные изображения должны быть в одном из format: JPEG, PNG, PPM  или BMP.

  **Результат:** < 0 в случае неудачи, >= 0 в случае успеха.

  **Форма вызова:**

  ```lm2
  document\pdf\pdfgen\pdf_add_image_data(pdf := input_pdf; page := input_page; x := input_x; y := input_y; display_width := input_display_width; display_height := input_display_height; data := input_data; len := input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfgen.h:524](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L524) · [pdfgen.h:537](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L537)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_pdfgen.ru.md#method-capi_36152f0243ee3de4).

- [`document\pdf\pdf_add_image_file`](../../docs/core_catalog/bindings/document.lm2#L90038)

  Добавьте файл изображения в качестве изображения в документ. Поддержка format изображений: JPEG, PNG, BMP  и PPM.

  **Результат:** < 0 в случае неудачи, >= 0 в случае успеха.

  **Форма вызова:**

  ```lm2
  document\pdf\pdfgen\pdf_add_image_file(pdf := input_pdf; page := input_page; x := input_x; y := input_y; display_width := input_display_width; display_height := input_display_height; image_filename := input_image_filename)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfgen.h:558](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L558) · [pdfgen.h:570](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L570)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_pdfgen.ru.md#method-capi_6f284dd1c94adb4f).

- [`document\pdf\pdfioContentDrawImage`](../../docs/core_catalog/bindings/document.lm2#L91352)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioContentDrawImage(st := input_st; name := input_name; x := input_x; y := input_y; w := input_w; h := input_h)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio-content.h:74](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L74)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_f804db2d77f5232a).

- [`document\pdf\pdfioFileCreateImageObjFromData`](../../docs/core_catalog/bindings/document.lm2#L90920)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioFileCreateImageObjFromData(pdf := input_pdf; data := input_data; width := input_width; height := input_height; num_colors := input_num_colors; color_data := input_color_data; alpha := input_alpha; interpolate := input_interpolate)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio-content.h:139](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L139)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_bcd8ecace4475d34).

- [`document\pdf\pdfioFileCreateImageObjFromFile`](../../docs/core_catalog/bindings/document.lm2#L90847)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioFileCreateImageObjFromFile(pdf := input_pdf; filename := input_filename; interpolate := input_interpolate)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio-content.h:140](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L140)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_a680ea7c40fe031f).

- [`document\pdf\pdfioImageGetBytesPerLine`](../../docs/core_catalog/bindings/document.lm2#L92181)

  Помощники object изображения...

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioImageGetBytesPerLine(obj := input_obj)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio-content.h:142](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L142) · [pdfio-content.h:143](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L143)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_663a1ea8da87e7af).

- [`document\pdf\pdfioImageGetHeight`](../../docs/core_catalog/bindings/document.lm2#L92148)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioImageGetHeight(obj := input_obj)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio-content.h:144](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L144)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_e08c9a4261551b90).

- [`document\pdf\pdfioImageGetWidth`](../../docs/core_catalog/bindings/document.lm2#L92153)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioImageGetWidth(obj := input_obj)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio-content.h:145](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L145)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_a8bfb63f2398818a).

- [`document\pdf\pdfioPageDictAddImage`](../../docs/core_catalog/bindings/document.lm2#L90701)

  **Форма вызова:**

  ```lm2
  document\pdf\pdfio\pdfioPageDictAddImage(dict := input_dict; name := input_name; obj := input_obj)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfio-content.h:150](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L150)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_a7de139d690938e1).

<a id="purpose-links"></a>
## Ссылки, аннотации и навигация

Закладка связывает подпись с местом в документе и может входить в иерархию закладок. Она задаёт навигацию независимо от графического содержимого страницы.

| Аргументы | Назначение и использование |
| --- | --- |
| `pdf`, `page` | Документ, страница, PDF-объект, словарь/массив, поток содержимого или шрифт. Эти объекты создаются в контексте соответствующего документа. |
| `parent`, `name`, `page` | Родительская закладка, её подпись и целевая страница. Parent задаёт место новой записи в дереве навигации. |

- [`document\pdf\pdf_add_bookmark`](../../docs/core_catalog/bindings/document.lm2#L89650)

  Добавить закладку в документ

  **Результат:** < 0 в случае неудачи, новый идентификатор закладки в случае успеха

  **Форма вызова:**

  ```lm2
  document\pdf\pdfgen\pdf_add_bookmark(pdf := input_pdf; page := input_page; parent := input_parent; name := input_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pdfgen.h:486](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L486) · [pdfgen.h:496](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L496)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_pdfgen.ru.md#method-capi_03b8acb9845478f8).

[Все группы операторов](../operators.ru.md)
