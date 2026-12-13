# Документы PDF

Документы PDF — библиотеки PDFGen и PDFio.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\pdf`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| PDFGen | [Справка](../../docs/core_catalog/bindings/documents_pdfgen.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/documents_pdfgen.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L99387) | Создание PDF-документов, страниц, текста и векторной графики. |
| PDFio | [Справка](../../docs/core_catalog/bindings/pdf_extra_pdfio.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L100065) | Чтение и запись PDF. |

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

- [`document\pdf\pdf_clear_err`](../../docs/core_catalog/bindings/document.lm2#L99962)

  Подтвердите выдающуюся ошибку PDF

  **Форма вызова [`pdf_clear_err`](../../docs/core_catalog/bindings/document.lm2#L99962):**

  ```lm2
  document\pdf\pdfgen\pdf_clear_err(input_pdf)
  ```

  **Реализация C:** [pdfgen.c:574](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-574)

  Источник: [pdfgen.h:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-199) · [Адаптер LMX: document.lm2:99957](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99957) · [pdfgen.h:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-203) · [Адаптер LMX: document.lm2:99957](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99957)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_pdfgen.ru.md#method-capi_b1892ab295be00ea).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfgen.h:203 (pdfgen: pdf_clear_err)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-203) · [Адаптер LMX: document.lm2:99957](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99957)

- [`document\pdf\pdf_create`](../../docs/core_catalog/bindings/document.lm2#L99401)

  Создайте новый object PDF с заданной шириной/высотой страницы.

  **Результат:** object документа PDF или NULL в случае сбоя.

  **Форма вызова [`pdf_create`](../../docs/core_catalog/bindings/document.lm2#L99401):**

  ```lm2
  document\pdf\pdfgen\pdf_create(input_width input_height input_info)
  ```

  **Реализация C:** [pdfgen.c:686](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-686)

  Источник: [pdfgen.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-174) · [Адаптер LMX: document.lm2:99390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99390) · [pdfgen.h:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-182) · [Адаптер LMX: document.lm2:99390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99390)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_pdfgen.ru.md#method-capi_500e16312f328667).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfgen.h:182 (pdfgen: pdf_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-182) · [Адаптер LMX: document.lm2:99390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99390)

  <a id="scenario-more_data_pdfgen_page"></a>
  **Собрать страницу PDF с текстом**

  Создадим страницу 200 на 100 пунктов и поместим слово Hello шрифтом Courier. Пункт — единица длины PDF, равная 1/72 дюйма; ширину текста вычислим тем же шрифтом.

  ```lm3
  include: "../bindings/document.lm2"
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/documents_pdfgen.lm2"

  PdfgenPage:
      return: int
      run:
          @document\pdf\pdfgen\struct_pdf_doc: pdfDocument := document\pdf\pdf_create(200, 100, 0)
          float: width
          [5]char: signature
          @Standard\File: file := Standard\tmpfile()
          Standard\assert(pdfDocument != 0 && file != 0)
          Standard\assert(document\pdf\pdf_set_font(pdfDocument, "Courier") = 0)
          @document\pdf\pdfgen\struct_pdf_object: page := document\pdf\pdf_append_page(pdfDocument)
          Standard\assert(page != 0)
          Standard\assert(document\pdf\pdf_add_text(pdfDocument, page, "Hello", 10, 20, 50, PdfgenNative\PDF_BLACK()) = 0)
          Standard\assert(document\pdf\pdf_get_font_text_width(pdfDocument, "Courier", "Hello", 10, @width) = 0 && width > 29.95 && width < 29.97)
          Standard\assert(document\pdf\pdf_save_file(pdfDocument, file) = 0)
          Standard\rewind(file)
          Standard\assert(Standard\fread(@signature[0], 1, 5, file) = 5 && Standard\memcmp(@signature[0], "%PDF-", 5) = 0)
          Standard\assert(Standard\fclose(file) = 0)
          document\pdf\pdf_destroy(pdfDocument)
          Standard\puts("PDF page: 200 x 100; text width: 29.96")
          return: 0
  ```

  При размере шрифта 10 вычисленная ширина Hello составляет около 29.96 пункта. Записанный поток начинается с %PDF-, после проверки закроем файл и освободим документ.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_pdfgen_page.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_pdfgen_page.lm3&lang=ru&ref=main#line-1)

- [`document\pdf\pdf_destroy`](../../docs/core_catalog/bindings/document.lm2#L99968)

  Уничтожить object PDF и всю связанную с ним memory.

  **Форма вызова [`pdf_destroy`](../../docs/core_catalog/bindings/document.lm2#L99968):**

  ```lm2
  document\pdf\pdfgen\pdf_destroy(input_pdf)
  ```

  **Реализация C:** [pdfgen.c:763](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-763)

  Источник: [pdfgen.h:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-185) · [Адаптер LMX: document.lm2:99957](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99957) · [pdfgen.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-189) · [Адаптер LMX: document.lm2:99957](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99957)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_pdfgen.ru.md#method-capi_3c5cd83b84fc9838).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfgen.h:189 (pdfgen: pdf_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-189) · [Адаптер LMX: document.lm2:99957](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99957)

- [`document\pdf\pdf_get_err`](../../docs/core_catalog/bindings/document.lm2#L99415)

  Получить сообщение об ошибке, если какая-либо операция завершилась неудачно

  **Результат:** NULL, если нет сообщения об ошибке, в противном случае строковое описание ошибки.

  **Форма вызова [`pdf_get_err`](../../docs/core_catalog/bindings/document.lm2#L99415):**

  ```lm2
  document\pdf\pdfgen\pdf_get_err(input_pdf input_errval)
  ```

  **Реализация C:** [pdfgen.c:563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-563)

  Источник: [pdfgen.h:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-191) · [Адаптер LMX: document.lm2:99406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99406) · [pdfgen.h:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-197) · [Адаптер LMX: document.lm2:99406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99406)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_pdfgen.ru.md#method-capi_fd5d2c46593ba029).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfgen.h:197 (pdfgen: pdf_get_err)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-197) · [Адаптер LMX: document.lm2:99406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99406)

- [`document\pdf\pdf_save`](../../docs/core_catalog/bindings/document.lm2#L99429)

  Сохраните данный PDF-документ с указанным именем файла.

  **Результат:** < 0 в случае неудачи, >= 0 в случае успеха.

  **Форма вызова [`pdf_save`](../../docs/core_catalog/bindings/document.lm2#L99429):**

  ```lm2
  document\pdf\pdfgen\pdf_save(input_pdf input_filename)
  ```

  **Реализация C:** [pdfgen.c:1130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-1130)

  Источник: [pdfgen.h:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-269) · [Адаптер LMX: document.lm2:99420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99420) · [pdfgen.h:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-275) · [Адаптер LMX: document.lm2:99420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99420)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_pdfgen.ru.md#method-capi_eb75225f4319609c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfgen.h:275 (pdfgen: pdf_save)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-275) · [Адаптер LMX: document.lm2:99420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99420)

- [`document\pdf\pdf_save_file`](../../docs/core_catalog/bindings/document.lm2#L99481)

  Сохраните данный PDF-документ в указанный вывод FILE.

  **Результат:** < 0 в случае неудачи, >= 0 в случае успеха.

  **Форма вызова [`pdf_save_file`](../../docs/core_catalog/bindings/document.lm2#L99481):**

  ```lm2
  document\pdf\pdfgen\pdf_save_file(input_pdf input_fp)
  ```

  **Реализация C:** [pdfgen.c:1080](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-1080)

  Источник: [pdfgen.h:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-277) · [Адаптер LMX: document.lm2:99472](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99472) · [pdfgen.h:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-283) · [Адаптер LMX: document.lm2:99472](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99472)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_pdfgen.ru.md#method-capi_0d0fae05dbd2b55f).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfgen.h:283 (pdfgen: pdf_save_file)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-283) · [Адаптер LMX: document.lm2:99472](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99472)

- [`document\pdf\pdfioFileAddOutputIntent`](../../docs/core_catalog/bindings/document.lm2#L100817)

  Ресурсные помощники...

  **Форма вызова [`pdfioFileAddOutputIntent`](../../docs/core_catalog/bindings/document.lm2#L100817):**

  ```lm2
  document\pdf\pdfio\pdfioFileAddOutputIntent(input_pdf input_subtype input_condition input_cond_id input_reg_name input_info input_profile)
  ```

  **Реализация C:** [pdfio-content.c:1606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1606)

  Источник: [pdfio-content.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-132) · [Адаптер LMX: document.lm2:100800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100800) · [pdfio-content.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-133) · [Адаптер LMX: document.lm2:100800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100800)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_7079aad292a6be4e).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:133 (pdfio: pdfioFileAddOutputIntent)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-133) · [Адаптер LMX: document.lm2:100800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100800)

- [`document\pdf\pdfioFileClose`](../../docs/core_catalog/bindings/document.lm2#L102175)

  **Форма вызова [`pdfioFileClose`](../../docs/core_catalog/bindings/document.lm2#L102175):**

  ```lm2
  document\pdf\pdfio\pdfioFileClose(input_pdf)
  ```

  **Реализация C:** [pdfio-file.c:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-113)

  Источник: [pdfio.h:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-186) · [Адаптер LMX: document.lm2:102170](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102170)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_8c7d83320cc8b4b1).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:186 (pdfio: pdfioFileClose)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-186) · [Адаптер LMX: document.lm2:102170](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102170)

- [`document\pdf\pdfioFileCreate`](../../docs/core_catalog/bindings/document.lm2#L100083)

  **Форма вызова [`pdfioFileCreate`](../../docs/core_catalog/bindings/document.lm2#L100083):**

  ```lm2
  document\pdf\pdfio\pdfioFileCreate(input_filename input_version input_media_box input_crop_box input_error_cb input_error_data)
  ```

  **Реализация C:** [pdfio-file.c:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-224)

  Источник: [pdfio.h:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-187) · [Адаптер LMX: document.lm2:100068](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100068) · [pdfio-file.c:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-228)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_9bd08d6935a5b5fe).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:187 (pdfio: pdfioFileCreate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-187) · [Адаптер LMX: document.lm2:100068](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100068)

- [`document\pdf\pdfioFileCreateArrayObj`](../../docs/core_catalog/bindings/document.lm2#L100967)

  **Форма вызова [`pdfioFileCreateArrayObj`](../../docs/core_catalog/bindings/document.lm2#L100967):**

  ```lm2
  document\pdf\pdfio\pdfioFileCreateArrayObj(input_pdf input_array)
  ```

  **Реализация C:** [pdfio-file.c:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-273)

  Источник: [pdfio.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-188) · [Адаптер LMX: document.lm2:100960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100960) · [pdfio-file.c:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-275)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_83678cc67e2bdbe3).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:188 (pdfio: pdfioFileCreateArrayObj)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-188) · [Адаптер LMX: document.lm2:100960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100960)

- [`document\pdf\pdfioFileCreateICCObjFromData`](../../docs/core_catalog/bindings/document.lm2#L100874)

  **Форма вызова [`pdfioFileCreateICCObjFromData`](../../docs/core_catalog/bindings/document.lm2#L100874):**

  ```lm2
  document\pdf\pdfio\pdfioFileCreateICCObjFromData(input_pdf input_data input_datalen input_num_colors)
  ```

  **Реализация C:** [pdfio-content.c:1927](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1927)

  Источник: [pdfio-content.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-137) · [Адаптер LMX: document.lm2:100863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100863) · [pdfio-content.c:1929](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1929)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_9660ffe5004b27a6).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:137 (pdfio: pdfioFileCreateICCObjFromData)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-137) · [Адаптер LMX: document.lm2:100863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100863)

- [`document\pdf\pdfioFileCreateICCObjFromFile`](../../docs/core_catalog/bindings/document.lm2#L100858)

  **Форма вызова [`pdfioFileCreateICCObjFromFile`](../../docs/core_catalog/bindings/document.lm2#L100858):**

  ```lm2
  document\pdf\pdfio\pdfioFileCreateICCObjFromFile(input_pdf input_filename input_num_colors)
  ```

  **Реализация C:** [pdfio-content.c:1981](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1981)

  Источник: [pdfio-content.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-138) · [Адаптер LMX: document.lm2:100849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100849) · [pdfio-content.c:1983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1983)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_732da73ede054eeb).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:138 (pdfio: pdfioFileCreateICCObjFromFile)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-138) · [Адаптер LMX: document.lm2:100849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100849)

- [`document\pdf\pdfioFileCreateNameObj`](../../docs/core_catalog/bindings/document.lm2#L100733)

  **Форма вызова [`pdfioFileCreateNameObj`](../../docs/core_catalog/bindings/document.lm2#L100733):**

  ```lm2
  document\pdf\pdfio\pdfioFileCreateNameObj(input_pdf input_name)
  ```

  **Реализация C:** [pdfio-file.c:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-301)

  Источник: [pdfio.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-189) · [Адаптер LMX: document.lm2:100720](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100720) · [pdfio-file.c:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-303)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_b0a89d4f8e4e2c25).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:189 (pdfio: pdfioFileCreateNameObj)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-189) · [Адаптер LMX: document.lm2:100720](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100720)

- [`document\pdf\pdfioFileCreateNumberObj`](../../docs/core_catalog/bindings/document.lm2#L100926)

  **Форма вызова [`pdfioFileCreateNumberObj`](../../docs/core_catalog/bindings/document.lm2#L100926):**

  ```lm2
  document\pdf\pdfio\pdfioFileCreateNumberObj(input_pdf input_number)
  ```

  **Реализация C:** [pdfio-file.c:332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-332)

  Источник: [pdfio.h:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-190) · [Адаптер LMX: document.lm2:100919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100919) · [pdfio-file.c:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-334)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_537d048bcaa53a6a).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:190 (pdfio: pdfioFileCreateNumberObj)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-190) · [Адаптер LMX: document.lm2:100919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100919)

- [`document\pdf\pdfioFileCreateObj`](../../docs/core_catalog/bindings/document.lm2#L100990)

  **Форма вызова [`pdfioFileCreateObj`](../../docs/core_catalog/bindings/document.lm2#L100990):**

  ```lm2
  document\pdf\pdfio\pdfioFileCreateObj(input_pdf input_dict)
  ```

  **Реализация C:** [pdfio-file.c:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-355)

  Источник: [pdfio.h:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-191) · [Адаптер LMX: document.lm2:100983](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100983) · [pdfio-file.c:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-357)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_2c92acc93ae015b4).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:191 (pdfio: pdfioFileCreateObj)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-191) · [Адаптер LMX: document.lm2:100983](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100983)

- [`document\pdf\pdfioFileCreateOutput`](../../docs/core_catalog/bindings/document.lm2#L100158)

  **Форма вызова [`pdfioFileCreateOutput`](../../docs/core_catalog/bindings/document.lm2#L100158):**

  ```lm2
  document\pdf\pdfio\pdfioFileCreateOutput(input_output_cb input_output_ctx input_version input_media_box input_crop_box input_error_cb input_error_data)
  ```

  **Реализация C:** [pdfio-file.c:493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-493)

  Источник: [pdfio.h:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-192) · [Адаптер LMX: document.lm2:100141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100141) · [pdfio-file.c:498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-498)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_8bccf6e25ad6ec03).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:192 (pdfio: pdfioFileCreateOutput)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-192) · [Адаптер LMX: document.lm2:100141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100141)

- [`document\pdf\pdfioFileCreateTemporary`](../../docs/core_catalog/bindings/document.lm2#L100180)

  **Форма вызова [`pdfioFileCreateTemporary`](../../docs/core_catalog/bindings/document.lm2#L100180):**

  ```lm2
  document\pdf\pdfio\pdfioFileCreateTemporary(input_buffer input_bufsize input_version input_media_box input_crop_box input_error_cb input_error_data)
  ```

  **Реализация C:** [pdfio-file.c:645](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-645)

  Источник: [pdfio.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-196) · [Адаптер LMX: document.lm2:100163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100163) · [pdfio-file.c:646](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-646)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_dca4b105afdc5e09).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:196 (pdfio: pdfioFileCreateTemporary)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-196) · [Адаптер LMX: document.lm2:100163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100163)

- [`document\pdf\pdfioFileFindObj`](../../docs/core_catalog/bindings/document.lm2#L101078)

  **Форма вызова [`pdfioFileFindObj`](../../docs/core_catalog/bindings/document.lm2#L101078):**

  ```lm2
  document\pdf\pdfio\pdfioFileFindObj(input_pdf input_number)
  ```

  **Реализация C:** [pdfio-file.c:770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-770)

  Источник: [pdfio.h:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-197) · [Адаптер LMX: document.lm2:101071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101071) · [pdfio-file.c:772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-772)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_e47e272a28ab7f2e).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:197 (pdfio: pdfioFileFindObj)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-197) · [Адаптер LMX: document.lm2:101071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101071)

- [`document\pdf\pdfioFileGetAuthor`](../../docs/core_catalog/bindings/document.lm2#L102126)

  **Форма вызова [`pdfioFileGetAuthor`](../../docs/core_catalog/bindings/document.lm2#L102126):**

  ```lm2
  document\pdf\pdfio\pdfioFileGetAuthor(input_pdf)
  ```

  **Реализация C:** [pdfio-file.c:843](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-843)

  Источник: [pdfio.h:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-198) · [Адаптер LMX: document.lm2:102121](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102121)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_a617f56ae03191bc).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:198 (pdfio: pdfioFileGetAuthor)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-198) · [Адаптер LMX: document.lm2:102121](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102121)

- [`document\pdf\pdfioFileGetCatalog`](../../docs/core_catalog/bindings/document.lm2#L102203)

  **Форма вызова [`pdfioFileGetCatalog`](../../docs/core_catalog/bindings/document.lm2#L102203):**

  ```lm2
  document\pdf\pdfio\pdfioFileGetCatalog(input_pdf)
  ```

  **Реализация C:** [pdfio-file.c:856](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-856)

  Источник: [pdfio.h:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-199) · [Адаптер LMX: document.lm2:102193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102193)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_49b3974d4832d03a).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:199 (pdfio: pdfioFileGetCatalog)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-199) · [Адаптер LMX: document.lm2:102193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102193)

- [`document\pdf\pdfioFileGetCreationDate`](../../docs/core_catalog/bindings/document.lm2#L102226)

  **Форма вызова [`pdfioFileGetCreationDate`](../../docs/core_catalog/bindings/document.lm2#L102226):**

  ```lm2
  document\pdf\pdfio\pdfioFileGetCreationDate(input_pdf)
  ```

  **Реализация C:** [pdfio-file.c:867](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-867)

  Источник: [pdfio.h:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-200) · [Адаптер LMX: document.lm2:102221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102221) · [pdfio-file.c:868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-868)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_dda0ee773c21930c).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:200 (pdfio: pdfioFileGetCreationDate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-200) · [Адаптер LMX: document.lm2:102221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102221)

- [`document\pdf\pdfioFileGetCreator`](../../docs/core_catalog/bindings/document.lm2#L102131)

  **Форма вызова [`pdfioFileGetCreator`](../../docs/core_catalog/bindings/document.lm2#L102131):**

  ```lm2
  document\pdf\pdfio\pdfioFileGetCreator(input_pdf)
  ```

  **Реализация C:** [pdfio-file.c:879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-879)

  Источник: [pdfio.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-201) · [Адаптер LMX: document.lm2:102121](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102121)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_0baacf83b9eef2e2).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:201 (pdfio: pdfioFileGetCreator)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-201) · [Адаптер LMX: document.lm2:102121](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102121)

- [`document\pdf\pdfioFileGetID`](../../docs/core_catalog/bindings/document.lm2#L102189)

  **Форма вызова [`pdfioFileGetID`](../../docs/core_catalog/bindings/document.lm2#L102189):**

  ```lm2
  document\pdf\pdfio\pdfioFileGetID(input_pdf)
  ```

  **Реализация C:** [pdfio-file.c:890](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-890)

  Источник: [pdfio.h:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-202) · [Адаптер LMX: document.lm2:102179](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102179)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_81edc6144a9d8934).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:202 (pdfio: pdfioFileGetID)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-202) · [Адаптер LMX: document.lm2:102179](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102179)

- [`document\pdf\pdfioFileGetKeywords`](../../docs/core_catalog/bindings/document.lm2#L102136)

  **Форма вызова [`pdfioFileGetKeywords`](../../docs/core_catalog/bindings/document.lm2#L102136):**

  ```lm2
  document\pdf\pdfio\pdfioFileGetKeywords(input_pdf)
  ```

  **Реализация C:** [pdfio-file.c:901](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-901)

  Источник: [pdfio.h:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-203) · [Адаптер LMX: document.lm2:102121](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102121)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_191cf252350cbe23).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:203 (pdfio: pdfioFileGetKeywords)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-203) · [Адаптер LMX: document.lm2:102121](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102121)

- [`document\pdf\pdfioFileGetLanguage`](../../docs/core_catalog/bindings/document.lm2#L102141)

  **Форма вызова [`pdfioFileGetLanguage`](../../docs/core_catalog/bindings/document.lm2#L102141):**

  ```lm2
  document\pdf\pdfio\pdfioFileGetLanguage(input_pdf)
  ```

  **Реализация C:** [pdfio-file.c:919](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-919)

  Источник: [pdfio.h:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-204) · [Адаптер LMX: document.lm2:102121](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102121)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_2a3154217aa0ede6).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:204 (pdfio: pdfioFileGetLanguage)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-204) · [Адаптер LMX: document.lm2:102121](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102121)

- [`document\pdf\pdfioFileGetModificationDate`](../../docs/core_catalog/bindings/document.lm2#L102231)

  **Форма вызова [`pdfioFileGetModificationDate`](../../docs/core_catalog/bindings/document.lm2#L102231):**

  ```lm2
  document\pdf\pdfio\pdfioFileGetModificationDate(input_pdf)
  ```

  **Реализация C:** [pdfio-file.c:930](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-930)

  Источник: [pdfio.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-205) · [Адаптер LMX: document.lm2:102221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102221) · [pdfio-file.c:931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-931)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_a2625f64189c0220).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:205 (pdfio: pdfioFileGetModificationDate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-205) · [Адаптер LMX: document.lm2:102221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102221)

- [`document\pdf\pdfioFileGetName`](../../docs/core_catalog/bindings/document.lm2#L102146)

  **Форма вызова [`pdfioFileGetName`](../../docs/core_catalog/bindings/document.lm2#L102146):**

  ```lm2
  document\pdf\pdfio\pdfioFileGetName(input_pdf)
  ```

  **Реализация C:** [pdfio-file.c:942](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-942)

  Источник: [pdfio.h:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-206) · [Адаптер LMX: document.lm2:102121](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102121)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_d2d1e65c257cc68b).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:206 (pdfio: pdfioFileGetName)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-206) · [Адаптер LMX: document.lm2:102121](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102121)

- [`document\pdf\pdfioFileGetNumObjs`](../../docs/core_catalog/bindings/document.lm2#L102212)

  **Форма вызова [`pdfioFileGetNumObjs`](../../docs/core_catalog/bindings/document.lm2#L102212):**

  ```lm2
  document\pdf\pdfio\pdfioFileGetNumObjs(input_pdf)
  ```

  **Реализация C:** [pdfio-file.c:953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-953)

  Источник: [pdfio.h:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-207) · [Адаптер LMX: document.lm2:102207](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102207) · [pdfio-file.c:954](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-954)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_322089d78a78cf0b).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:207 (pdfio: pdfioFileGetNumObjs)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-207) · [Адаптер LMX: document.lm2:102207](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102207)

- [`document\pdf\pdfioFileGetObj`](../../docs/core_catalog/bindings/document.lm2#L101061)

  **Форма вызова [`pdfioFileGetObj`](../../docs/core_catalog/bindings/document.lm2#L101061):**

  ```lm2
  document\pdf\pdfio\pdfioFileGetObj(input_pdf input_n)
  ```

  **Реализация C:** [pdfio-file.c:976](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-976)

  Источник: [pdfio.h:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-209) · [Адаптер LMX: document.lm2:101054](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101054) · [pdfio-file.c:977](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-977)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_32042c636a7f8331).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:209 (pdfio: pdfioFileGetObj)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-209) · [Адаптер LMX: document.lm2:101054](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101054)

- [`document\pdf\pdfioFileGetPermissions`](../../docs/core_catalog/bindings/document.lm2#L101014)

  **Форма вызова [`pdfioFileGetPermissions`](../../docs/core_catalog/bindings/document.lm2#L101014):**

  ```lm2
  document\pdf\pdfio\pdfioFileGetPermissions(input_pdf input_encryption)
  ```

  **Реализация C:** [pdfio-file.c:1009](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-1009)

  Источник: [pdfio.h:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-211) · [Адаптер LMX: document.lm2:101007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101007) · [pdfio-file.c:1011](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-1011)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_2cf55b91a7bd2ac7).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:211 (pdfio: pdfioFileGetPermissions)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-211) · [Адаптер LMX: document.lm2:101007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101007)

- [`document\pdf\pdfioFileGetProducer`](../../docs/core_catalog/bindings/document.lm2#L102151)

  **Форма вызова [`pdfioFileGetProducer`](../../docs/core_catalog/bindings/document.lm2#L102151):**

  ```lm2
  document\pdf\pdfio\pdfioFileGetProducer(input_pdf)
  ```

  **Реализация C:** [pdfio-file.c:1035](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-1035)

  Источник: [pdfio.h:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-212) · [Адаптер LMX: document.lm2:102121](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102121)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_f7dd830c197fdd13).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:212 (pdfio: pdfioFileGetProducer)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-212) · [Адаптер LMX: document.lm2:102121](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102121)

- [`document\pdf\pdfioFileGetSubject`](../../docs/core_catalog/bindings/document.lm2#L102156)

  **Форма вызова [`pdfioFileGetSubject`](../../docs/core_catalog/bindings/document.lm2#L102156):**

  ```lm2
  document\pdf\pdfio\pdfioFileGetSubject(input_pdf)
  ```

  **Реализация C:** [pdfio-file.c:1046](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-1046)

  Источник: [pdfio.h:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-213) · [Адаптер LMX: document.lm2:102121](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102121)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_bc819fc664b890e8).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:213 (pdfio: pdfioFileGetSubject)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-213) · [Адаптер LMX: document.lm2:102121](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102121)

- [`document\pdf\pdfioFileGetTitle`](../../docs/core_catalog/bindings/document.lm2#L102161)

  **Форма вызова [`pdfioFileGetTitle`](../../docs/core_catalog/bindings/document.lm2#L102161):**

  ```lm2
  document\pdf\pdfio\pdfioFileGetTitle(input_pdf)
  ```

  **Реализация C:** [pdfio-file.c:1057](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-1057)

  Источник: [pdfio.h:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-214) · [Адаптер LMX: document.lm2:102121](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102121)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_5a1d4e5bcf60b5e4).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:214 (pdfio: pdfioFileGetTitle)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-214) · [Адаптер LMX: document.lm2:102121](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102121)

- [`document\pdf\pdfioFileGetVersion`](../../docs/core_catalog/bindings/document.lm2#L102166)

  **Форма вызова [`pdfioFileGetVersion`](../../docs/core_catalog/bindings/document.lm2#L102166):**

  ```lm2
  document\pdf\pdfio\pdfioFileGetVersion(input_pdf)
  ```

  **Реализация C:** [pdfio-file.c:1068](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-1068)

  Источник: [pdfio.h:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-215) · [Адаптер LMX: document.lm2:102121](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102121) · [pdfio-file.c:1069](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-1069)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_091a2bb6edade493).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:215 (pdfio: pdfioFileGetVersion)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-215) · [Адаптер LMX: document.lm2:102121](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102121)

- [`document\pdf\pdfioFileOpen`](../../docs/core_catalog/bindings/document.lm2#L100101)

  **Форма вызова [`pdfioFileOpen`](../../docs/core_catalog/bindings/document.lm2#L100101):**

  ```lm2
  document\pdf\pdfio\pdfioFileOpen(input_filename input_password_cb input_password_data input_error_cb input_error_data)
  ```

  **Реализация C:** [pdfio-file.c:1113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-1113)

  Источник: [pdfio.h:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-216) · [Адаптер LMX: document.lm2:100088](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100088) · [pdfio-file.c:1118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-1118)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_1c0b0a11ed43c41b).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:216 (pdfio: pdfioFileOpen)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-216) · [Адаптер LMX: document.lm2:100088](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100088)

- [`document\pdf\pdfioFileSetAuthor`](../../docs/core_catalog/bindings/document.lm2#L100765)

  **Форма вызова [`pdfioFileSetAuthor`](../../docs/core_catalog/bindings/document.lm2#L100765):**

  ```lm2
  document\pdf\pdfio\pdfioFileSetAuthor(input_pdf input_value)
  ```

  **Реализация C:** [pdfio-file.c:1262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-1262)

  Источник: [pdfio.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-217) · [Адаптер LMX: document.lm2:100759](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100759) · [pdfio-file.c:1262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-1262)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_03fd6e027cc3f3d9).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:217 (pdfio: pdfioFileSetAuthor)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-217) · [Адаптер LMX: document.lm2:100759](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100759)

- [`document\pdf\pdfioFileSetCreationDate`](../../docs/core_catalog/bindings/document.lm2#L101165)

  **Форма вызова [`pdfioFileSetCreationDate`](../../docs/core_catalog/bindings/document.lm2#L101165):**

  ```lm2
  document\pdf\pdfio\pdfioFileSetCreationDate(input_pdf input_value)
  ```

  **Реализация C:** [pdfio-file.c:1275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-1275)

  Источник: [pdfio.h:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-218) · [Адаптер LMX: document.lm2:101159](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101159) · [pdfio-file.c:1276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-1276)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_b5e47a2de78ce8d2).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:218 (pdfio: pdfioFileSetCreationDate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-218) · [Адаптер LMX: document.lm2:101159](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101159)

- [`document\pdf\pdfioFileSetCreator`](../../docs/core_catalog/bindings/document.lm2#L100771)

  **Форма вызова [`pdfioFileSetCreator`](../../docs/core_catalog/bindings/document.lm2#L100771):**

  ```lm2
  document\pdf\pdfio\pdfioFileSetCreator(input_pdf input_value)
  ```

  **Реализация C:** [pdfio-file.c:1289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-1289)

  Источник: [pdfio.h:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-219) · [Адаптер LMX: document.lm2:100759](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100759) · [pdfio-file.c:1289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-1289)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_f9f77c374fa85ccd).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:219 (pdfio: pdfioFileSetCreator)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-219) · [Адаптер LMX: document.lm2:100759](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100759)

- [`document\pdf\pdfioFileSetKeywords`](../../docs/core_catalog/bindings/document.lm2#L100777)

  **Форма вызова [`pdfioFileSetKeywords`](../../docs/core_catalog/bindings/document.lm2#L100777):**

  ```lm2
  document\pdf\pdfio\pdfioFileSetKeywords(input_pdf input_value)
  ```

  **Реализация C:** [pdfio-file.c:1302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-1302)

  Источник: [pdfio.h:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-220) · [Адаптер LMX: document.lm2:100759](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100759) · [pdfio-file.c:1303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-1303)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_568f9aab629f302c).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:220 (pdfio: pdfioFileSetKeywords)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-220) · [Адаптер LMX: document.lm2:100759](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100759)

- [`document\pdf\pdfioFileSetLanguage`](../../docs/core_catalog/bindings/document.lm2#L100783)

  **Форма вызова [`pdfioFileSetLanguage`](../../docs/core_catalog/bindings/document.lm2#L100783):**

  ```lm2
  document\pdf\pdfio\pdfioFileSetLanguage(input_pdf input_value)
  ```

  **Реализация C:** [pdfio-file.c:1323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-1323)

  Источник: [pdfio.h:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-221) · [Адаптер LMX: document.lm2:100759](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100759) · [pdfio-file.c:1324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-1324)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_f3d58a5d9e760e7e).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:221 (pdfio: pdfioFileSetLanguage)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-221) · [Адаптер LMX: document.lm2:100759](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100759)

- [`document\pdf\pdfioFileSetModificationDate`](../../docs/core_catalog/bindings/document.lm2#L101171)

  **Форма вызова [`pdfioFileSetModificationDate`](../../docs/core_catalog/bindings/document.lm2#L101171):**

  ```lm2
  document\pdf\pdfio\pdfioFileSetModificationDate(input_pdf input_value)
  ```

  **Реализация C:** [pdfio-file.c:1336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-1336)

  Источник: [pdfio.h:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-222) · [Адаптер LMX: document.lm2:101159](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101159) · [pdfio-file.c:1337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-1337)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_e19fdbc3fba785f3).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:222 (pdfio: pdfioFileSetModificationDate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-222) · [Адаптер LMX: document.lm2:101159](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101159)

- [`document\pdf\pdfioFileSetPermissions`](../../docs/core_catalog/bindings/document.lm2#L100944)

  **Форма вызова [`pdfioFileSetPermissions`](../../docs/core_catalog/bindings/document.lm2#L100944):**

  ```lm2
  document\pdf\pdfio\pdfioFileSetPermissions(input_pdf input_permissions input_encryption input_owner_password input_user_password)
  ```

  **Реализация C:** [pdfio-file.c:1358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-1358)

  Источник: [pdfio.h:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-223) · [Адаптер LMX: document.lm2:100931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100931) · [pdfio-file.c:1361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-1361)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_c8fa7890f1fc5060).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:223 (pdfio: pdfioFileSetPermissions)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-223) · [Адаптер LMX: document.lm2:100931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100931)

- [`document\pdf\pdfioFileSetSubject`](../../docs/core_catalog/bindings/document.lm2#L100789)

  **Форма вызова [`pdfioFileSetSubject`](../../docs/core_catalog/bindings/document.lm2#L100789):**

  ```lm2
  document\pdf\pdfio\pdfioFileSetSubject(input_pdf input_value)
  ```

  **Реализация C:** [pdfio-file.c:1393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-1393)

  Источник: [pdfio.h:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-224) · [Адаптер LMX: document.lm2:100759](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100759) · [pdfio-file.c:1394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-1394)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_a83dc8964710e454).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:224 (pdfio: pdfioFileSetSubject)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-224) · [Адаптер LMX: document.lm2:100759](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100759)

- [`document\pdf\pdfioFileSetTitle`](../../docs/core_catalog/bindings/document.lm2#L100795)

  **Форма вызова [`pdfioFileSetTitle`](../../docs/core_catalog/bindings/document.lm2#L100795):**

  ```lm2
  document\pdf\pdfio\pdfioFileSetTitle(input_pdf input_value)
  ```

  **Реализация C:** [pdfio-file.c:1407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-1407)

  Источник: [pdfio.h:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-225) · [Адаптер LMX: document.lm2:100759](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100759) · [pdfio-file.c:1407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-1407)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_e0d9dd90df18127f).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:225 (pdfio: pdfioFileSetTitle)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-225) · [Адаптер LMX: document.lm2:100759](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100759)

- [`document\pdf\pdfioObjClose`](../../docs/core_catalog/bindings/document.lm2#L102274)

  **Форма вызова [`pdfioObjClose`](../../docs/core_catalog/bindings/document.lm2#L102274):**

  ```lm2
  document\pdf\pdfio\pdfioObjClose(input_obj)
  ```

  **Реализация C:** [pdfio-object.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=ru#line-19)

  Источник: [pdfio.h:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-227) · [Адаптер LMX: document.lm2:102269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102269)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_34c9ef56968a2b02).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:227 (pdfio: pdfioObjClose)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-227) · [Адаптер LMX: document.lm2:102269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102269)

- [`document\pdf\pdfioObjCopy`](../../docs/core_catalog/bindings/document.lm2#L101038)

  **Форма вызова [`pdfioObjCopy`](../../docs/core_catalog/bindings/document.lm2#L101038):**

  ```lm2
  document\pdf\pdfio\pdfioObjCopy(input_pdf input_srcobj)
  ```

  **Реализация C:** [pdfio-object.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=ru#line-62)

  Источник: [pdfio.h:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-228) · [Адаптер LMX: document.lm2:101031](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101031) · [pdfio-object.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=ru#line-62)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_e7def77c0216898d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:228 (pdfio: pdfioObjCopy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-228) · [Адаптер LMX: document.lm2:101031](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101031)

- [`document\pdf\pdfioObjCreateStream`](../../docs/core_catalog/bindings/document.lm2#L101209)

  **Форма вызова [`pdfioObjCreateStream`](../../docs/core_catalog/bindings/document.lm2#L101209):**

  ```lm2
  document\pdf\pdfio\pdfioObjCreateStream(input_obj input_compression)
  ```

  **Реализация C:** [pdfio-object.c:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=ru#line-158)

  Источник: [pdfio.h:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-229) · [Адаптер LMX: document.lm2:101202](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101202) · [pdfio-object.c:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=ru#line-160)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_7a06f2cece8653a8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:229 (pdfio: pdfioObjCreateStream)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-229) · [Адаптер LMX: document.lm2:101202](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101202)

- [`document\pdf\pdfioObjGetArray`](../../docs/core_catalog/bindings/document.lm2#L102283)

  **Форма вызова [`pdfioObjGetArray`](../../docs/core_catalog/bindings/document.lm2#L102283):**

  ```lm2
  document\pdf\pdfio\pdfioObjGetArray(input_obj)
  ```

  **Реализация C:** [pdfio-object.c:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=ru#line-252)

  Источник: [pdfio.h:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-230) · [Адаптер LMX: document.lm2:102278](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102278)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_b1d8f3725e17f6ff).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:230 (pdfio: pdfioObjGetArray)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-230) · [Адаптер LMX: document.lm2:102278](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102278)

- [`document\pdf\pdfioObjGetDict`](../../docs/core_catalog/bindings/document.lm2#L102292)

  **Форма вызова [`pdfioObjGetDict`](../../docs/core_catalog/bindings/document.lm2#L102292):**

  ```lm2
  document\pdf\pdfio\pdfioObjGetDict(input_obj)
  ```

  **Реализация C:** [pdfio-object.c:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=ru#line-272)

  Источник: [pdfio.h:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-231) · [Адаптер LMX: document.lm2:102287](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102287)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_58d42c4a492e5772).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:231 (pdfio: pdfioObjGetDict)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-231) · [Адаптер LMX: document.lm2:102287](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102287)

- [`document\pdf\pdfioObjGetGeneration`](../../docs/core_catalog/bindings/document.lm2#L102321)

  **Форма вызова [`pdfioObjGetGeneration`](../../docs/core_catalog/bindings/document.lm2#L102321):**

  ```lm2
  document\pdf\pdfio\pdfioObjGetGeneration(input_obj)
  ```

  **Реализация C:** [pdfio-object.c:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=ru#line-303)

  Источник: [pdfio.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-232) · [Адаптер LMX: document.lm2:102316](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102316)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_0181f98d2d295c21).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:232 (pdfio: pdfioObjGetGeneration)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-232) · [Адаптер LMX: document.lm2:102316](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102316)

- [`document\pdf\pdfioObjGetLength`](../../docs/core_catalog/bindings/document.lm2#L102307)

  **Форма вызова [`pdfioObjGetLength`](../../docs/core_catalog/bindings/document.lm2#L102307):**

  ```lm2
  document\pdf\pdfio\pdfioObjGetLength(input_obj)
  ```

  <a id="worked-capi_b90ea813a21b7f01"></a>
  **Пример на LMX · `pdfioObjGetLength`**

  Сравним результат `pdfioObjGetLength` с порогом 16, включая саму границу.

  ```lm2
  size_t: measured := document\pdf\pdfio\pdfioObjGetLength(obj)
  int: atLeast16 := measured >= 16
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  **Реализация C:** [pdfio-object.c:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=ru#line-314)

  Источник: [pdfio.h:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-233) · [Адаптер LMX: document.lm2:102296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102296)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_b90ea813a21b7f01).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:233 (pdfio: pdfioObjGetLength)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-233) · [Адаптер LMX: document.lm2:102296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102296)

- [`document\pdf\pdfioObjGetName`](../../docs/core_catalog/bindings/document.lm2#L102241)

  **Форма вызова [`pdfioObjGetName`](../../docs/core_catalog/bindings/document.lm2#L102241):**

  ```lm2
  document\pdf\pdfio\pdfioObjGetName(input_obj)
  ```

  **Реализация C:** [pdfio-object.c:359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=ru#line-359)

  Источник: [pdfio.h:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-234) · [Адаптер LMX: document.lm2:102236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102236)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_53ab49c41b1c5ba9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:234 (pdfio: pdfioObjGetName)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-234) · [Адаптер LMX: document.lm2:102236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102236)

- [`document\pdf\pdfioObjGetNumber`](../../docs/core_catalog/bindings/document.lm2#L102312)

  **Форма вызова [`pdfioObjGetNumber`](../../docs/core_catalog/bindings/document.lm2#L102312):**

  ```lm2
  document\pdf\pdfio\pdfioObjGetNumber(input_obj)
  ```

  **Реализация C:** [pdfio-object.c:379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=ru#line-379)

  Источник: [pdfio.h:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-235) · [Адаптер LMX: document.lm2:102296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102296)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_6656f1208ec031d1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:235 (pdfio: pdfioObjGetNumber)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-235) · [Адаптер LMX: document.lm2:102296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102296)

- [`document\pdf\pdfioObjGetSubtype`](../../docs/core_catalog/bindings/document.lm2#L102246)

  **Форма вызова [`pdfioObjGetSubtype`](../../docs/core_catalog/bindings/document.lm2#L102246):**

  ```lm2
  document\pdf\pdfio\pdfioObjGetSubtype(input_obj)
  ```

  **Реализация C:** [pdfio-object.c:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=ru#line-403)

  Источник: [pdfio.h:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-236) · [Адаптер LMX: document.lm2:102236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102236)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_347c30898d7522d0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:236 (pdfio: pdfioObjGetSubtype)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-236) · [Адаптер LMX: document.lm2:102236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102236)

- [`document\pdf\pdfioObjGetType`](../../docs/core_catalog/bindings/document.lm2#L102251)

  **Форма вызова [`pdfioObjGetType`](../../docs/core_catalog/bindings/document.lm2#L102251):**

  ```lm2
  document\pdf\pdfio\pdfioObjGetType(input_obj)
  ```

  **Реализация C:** [pdfio-object.c:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=ru#line-433)

  Источник: [pdfio.h:237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-237) · [Адаптер LMX: document.lm2:102236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102236)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_407e8f1f96cca2c1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:237 (pdfio: pdfioObjGetType)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-237) · [Адаптер LMX: document.lm2:102236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102236)

- [`document\pdf\pdfioObjOpenStream`](../../docs/core_catalog/bindings/document.lm2#L101197)

  **Форма вызова [`pdfioObjOpenStream`](../../docs/core_catalog/bindings/document.lm2#L101197):**

  ```lm2
  document\pdf\pdfio\pdfioObjOpenStream(input_obj input_decode)
  ```

  **Реализация C:** [pdfio-object.c:562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=ru#line-562)

  Источник: [pdfio.h:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-238) · [Адаптер LMX: document.lm2:101190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101190) · [pdfio-object.c:563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=ru#line-563)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_c66df76a41024d38).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:238 (pdfio: pdfioObjOpenStream)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-238) · [Адаптер LMX: document.lm2:101190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101190)

### Словари и массивы PDF

| Аргументы | Назначение и использование |
| --- | --- |
| `dict`, `a`, `pdf` | Документ, страница, PDF-объект, словарь/массив, поток содержимого или шрифт. Эти объекты создаются в контексте соответствующего документа. |
| `key`, `value`, `n`, `valuelen`, `length`, `cb`, `cb_data` | Ключ словаря или индекс массива, устанавливаемое значение и его длина. Callback получает ключи при обходе словаря вместе с cb_data. |

- [`document\pdf\pdfioArrayAppendArray`](../../docs/core_catalog/bindings/document.lm2#L102106)

  function...

  **Форма вызова [`pdfioArrayAppendArray`](../../docs/core_catalog/bindings/document.lm2#L102106):**

  ```lm2
  document\pdf\pdfio\pdfioArrayAppendArray(input_a input_value)
  ```

  **Реализация C:** [pdfio-array.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-25)

  Источник: [pdfio.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-128) · [Адаптер LMX: document.lm2:102098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102098) · [pdfio.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-132) · [Адаптер LMX: document.lm2:102098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102098)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_1b3155b96ef3418e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:132 (pdfio: pdfioArrayAppendArray)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-132) · [Адаптер LMX: document.lm2:102098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102098)

- [`document\pdf\pdfioArrayAppendBinary`](../../docs/core_catalog/bindings/document.lm2#L100212)

  **Форма вызова [`pdfioArrayAppendBinary`](../../docs/core_catalog/bindings/document.lm2#L100212):**

  ```lm2
  document\pdf\pdfio\pdfioArrayAppendBinary(input_a input_value input_valuelen)
  ```

  **Реализация C:** [pdfio-array.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-49)

  Источник: [pdfio.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-133) · [Адаптер LMX: document.lm2:100203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100203) · [pdfio-array.c:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-50)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_a3a65ca1df58d5a9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:133 (pdfio: pdfioArrayAppendBinary)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-133) · [Адаптер LMX: document.lm2:100203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100203)

- [`document\pdf\pdfioArrayAppendBoolean`](../../docs/core_catalog/bindings/document.lm2#L100236)

  **Форма вызова [`pdfioArrayAppendBoolean`](../../docs/core_catalog/bindings/document.lm2#L100236):**

  ```lm2
  document\pdf\pdfio\pdfioArrayAppendBoolean(input_a input_value)
  ```

  **Реализация C:** [pdfio-array.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-87)

  Источник: [pdfio.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-134) · [Адаптер LMX: document.lm2:100229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100229) · [pdfio-array.c:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-88)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_f12ec090c48c204c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:134 (pdfio: pdfioArrayAppendBoolean)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-134) · [Адаптер LMX: document.lm2:100229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100229)

- [`document\pdf\pdfioArrayAppendDate`](../../docs/core_catalog/bindings/document.lm2#L100387)

  **Форма вызова [`pdfioArrayAppendDate`](../../docs/core_catalog/bindings/document.lm2#L100387):**

  ```lm2
  document\pdf\pdfio\pdfioArrayAppendDate(input_a input_value)
  ```

  **Реализация C:** [pdfio-array.c:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-111)

  Источник: [pdfio.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-135) · [Адаптер LMX: document.lm2:100380](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100380) · [pdfio-array.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-112)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_49584214d88253d8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:135 (pdfio: pdfioArrayAppendDate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-135) · [Адаптер LMX: document.lm2:100380](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100380)

- [`document\pdf\pdfioArrayAppendDict`](../../docs/core_catalog/bindings/document.lm2#L100248)

  **Форма вызова [`pdfioArrayAppendDict`](../../docs/core_catalog/bindings/document.lm2#L100248):**

  ```lm2
  document\pdf\pdfio\pdfioArrayAppendDict(input_a input_value)
  ```

  **Реализация C:** [pdfio-array.c:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-135)

  Источник: [pdfio.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-136) · [Адаптер LMX: document.lm2:100241](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100241) · [pdfio-array.c:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-136)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_e09a975179ac17a8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:136 (pdfio: pdfioArrayAppendDict)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-136) · [Адаптер LMX: document.lm2:100241](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100241)

- [`document\pdf\pdfioArrayAppendName`](../../docs/core_catalog/bindings/document.lm2#L100192)

  **Форма вызова [`pdfioArrayAppendName`](../../docs/core_catalog/bindings/document.lm2#L100192):**

  ```lm2
  document\pdf\pdfio\pdfioArrayAppendName(input_a input_value)
  ```

  **Реализация C:** [pdfio-array.c:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-159)

  Источник: [pdfio.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-137) · [Адаптер LMX: document.lm2:100185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100185) · [pdfio-array.c:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-160)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_13175d3256cdc4bb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:137 (pdfio: pdfioArrayAppendName)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-137) · [Адаптер LMX: document.lm2:100185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100185)

- [`document\pdf\pdfioArrayAppendNumber`](../../docs/core_catalog/bindings/document.lm2#L100224)

  **Форма вызова [`pdfioArrayAppendNumber`](../../docs/core_catalog/bindings/document.lm2#L100224):**

  ```lm2
  document\pdf\pdfio\pdfioArrayAppendNumber(input_a input_value)
  ```

  **Реализация C:** [pdfio-array.c:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-183)

  Источник: [pdfio.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-138) · [Адаптер LMX: document.lm2:100217](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100217) · [pdfio-array.c:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-184)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_e52d5a6fcb4db201).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:138 (pdfio: pdfioArrayAppendNumber)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-138) · [Адаптер LMX: document.lm2:100217](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100217)

- [`document\pdf\pdfioArrayAppendObj`](../../docs/core_catalog/bindings/document.lm2#L100260)

  **Форма вызова [`pdfioArrayAppendObj`](../../docs/core_catalog/bindings/document.lm2#L100260):**

  ```lm2
  document\pdf\pdfio\pdfioArrayAppendObj(input_a input_value)
  ```

  **Реализация C:** [pdfio-array.c:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-207)

  Источник: [pdfio.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-139) · [Адаптер LMX: document.lm2:100253](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100253) · [pdfio-array.c:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-208)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_0659fad67cedef73).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:139 (pdfio: pdfioArrayAppendObj)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-139) · [Адаптер LMX: document.lm2:100253](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100253)

- [`document\pdf\pdfioArrayCopy`](../../docs/core_catalog/bindings/document.lm2#L100956)

  **Форма вызова [`pdfioArrayCopy`](../../docs/core_catalog/bindings/document.lm2#L100956):**

  ```lm2
  document\pdf\pdfio\pdfioArrayCopy(input_pdf input_a)
  ```

  **Реализация C:** [pdfio-array.c:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-256)

  Источник: [pdfio.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-141) · [Адаптер LMX: document.lm2:100949](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100949) · [pdfio-array.c:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-257)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_9b6df76da86683ba).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:141 (pdfio: pdfioArrayCopy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-141) · [Адаптер LMX: document.lm2:100949](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100949)

- [`document\pdf\pdfioArrayCreate`](../../docs/core_catalog/bindings/document.lm2#L102184)

  **Форма вызова [`pdfioArrayCreate`](../../docs/core_catalog/bindings/document.lm2#L102184):**

  ```lm2
  document\pdf\pdfio\pdfioArrayCreate(input_pdf)
  ```

  **Реализация C:** [pdfio-array.c:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-301)

  Источник: [pdfio.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-142) · [Адаптер LMX: document.lm2:102179](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102179)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_0a9d87dfcc2ecb2b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:142 (pdfio: pdfioArrayCreate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-142) · [Адаптер LMX: document.lm2:102179](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102179)

- [`document\pdf\pdfioArrayGetArray`](../../docs/core_catalog/bindings/document.lm2#L100272)

  **Форма вызова [`pdfioArrayGetArray`](../../docs/core_catalog/bindings/document.lm2#L100272):**

  ```lm2
  document\pdf\pdfio\pdfioArrayGetArray(input_a input_n)
  ```

  **Реализация C:** [pdfio-array.c:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-406)

  Источник: [pdfio.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-143) · [Адаптер LMX: document.lm2:100265](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100265) · [pdfio-array.c:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-406)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_ed3b6f95970ba498).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:143 (pdfio: pdfioArrayGetArray)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-143) · [Адаптер LMX: document.lm2:100265](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100265)

- [`document\pdf\pdfioArrayGetBinary`](../../docs/core_catalog/bindings/document.lm2#L100375)

  **Форма вызова [`pdfioArrayGetBinary`](../../docs/core_catalog/bindings/document.lm2#L100375):**

  ```lm2
  document\pdf\pdfio\pdfioArrayGetBinary(input_a input_n input_length)
  ```

  **Реализация C:** [pdfio-array.c:421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-421)

  Источник: [pdfio.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-144) · [Адаптер LMX: document.lm2:100366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100366) · [pdfio-array.c:422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-422)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_d4c001a8b27eb874).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:144 (pdfio: pdfioArrayGetBinary)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-144) · [Адаптер LMX: document.lm2:100366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100366)

- [`document\pdf\pdfioArrayGetBoolean`](../../docs/core_catalog/bindings/document.lm2#L100311)

  **Форма вызова [`pdfioArrayGetBoolean`](../../docs/core_catalog/bindings/document.lm2#L100311):**

  ```lm2
  document\pdf\pdfio\pdfioArrayGetBoolean(input_a input_n)
  ```

  **Реализация C:** [pdfio-array.c:455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-455)

  Источник: [pdfio.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-145) · [Адаптер LMX: document.lm2:100304](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100304) · [pdfio-array.c:455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-455)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_855bfcc9408afd67).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:145 (pdfio: pdfioArrayGetBoolean)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-145) · [Адаптер LMX: document.lm2:100304](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100304)

- [`document\pdf\pdfioArrayGetDate`](../../docs/core_catalog/bindings/document.lm2#L100361)

  **Форма вызова [`pdfioArrayGetDate`](../../docs/core_catalog/bindings/document.lm2#L100361):**

  ```lm2
  document\pdf\pdfio\pdfioArrayGetDate(input_a input_n)
  ```

  **Реализация C:** [pdfio-array.c:470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-470)

  Источник: [pdfio.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-146) · [Адаптер LMX: document.lm2:100354](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100354) · [pdfio-array.c:470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-470)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_ba3175cdd74c1cd2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:146 (pdfio: pdfioArrayGetDate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-146) · [Адаптер LMX: document.lm2:100354](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100354)

- [`document\pdf\pdfioArrayGetDict`](../../docs/core_catalog/bindings/document.lm2#L100339)

  **Форма вызова [`pdfioArrayGetDict`](../../docs/core_catalog/bindings/document.lm2#L100339):**

  ```lm2
  document\pdf\pdfio\pdfioArrayGetDict(input_a input_n)
  ```

  **Реализация C:** [pdfio-array.c:485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-485)

  Источник: [pdfio.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-147) · [Адаптер LMX: document.lm2:100332](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100332) · [pdfio-array.c:485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-485)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_0013afe182a653e5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:147 (pdfio: pdfioArrayGetDict)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-147) · [Адаптер LMX: document.lm2:100332](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100332)

- [`document\pdf\pdfioArrayGetName`](../../docs/core_catalog/bindings/document.lm2#L100283)

  **Форма вызова [`pdfioArrayGetName`](../../docs/core_catalog/bindings/document.lm2#L100283):**

  ```lm2
  document\pdf\pdfio\pdfioArrayGetName(input_a input_n)
  ```

  **Реализация C:** [pdfio-array.c:500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-500)

  Источник: [pdfio.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-148) · [Адаптер LMX: document.lm2:100276](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100276) · [pdfio-array.c:500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-500)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_b42190da4c35685d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:148 (pdfio: pdfioArrayGetName)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-148) · [Адаптер LMX: document.lm2:100276](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100276)

- [`document\pdf\pdfioArrayGetNumber`](../../docs/core_catalog/bindings/document.lm2#L100300)

  **Форма вызова [`pdfioArrayGetNumber`](../../docs/core_catalog/bindings/document.lm2#L100300):**

  ```lm2
  document\pdf\pdfio\pdfioArrayGetNumber(input_a input_n)
  ```

  **Реализация C:** [pdfio-array.c:515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-515)

  Источник: [pdfio.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-149) · [Адаптер LMX: document.lm2:100293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100293) · [pdfio-array.c:515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-515)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_644109ee9227e8f5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:149 (pdfio: pdfioArrayGetNumber)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-149) · [Адаптер LMX: document.lm2:100293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100293)

- [`document\pdf\pdfioArrayGetObj`](../../docs/core_catalog/bindings/document.lm2#L100350)

  **Форма вызова [`pdfioArrayGetObj`](../../docs/core_catalog/bindings/document.lm2#L100350):**

  ```lm2
  document\pdf\pdfio\pdfioArrayGetObj(input_a input_n)
  ```

  **Реализация C:** [pdfio-array.c:530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-530)

  Источник: [pdfio.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-150) · [Адаптер LMX: document.lm2:100343](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100343) · [pdfio-array.c:530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-530)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_5a377cfc177162a5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:150 (pdfio: pdfioArrayGetObj)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-150) · [Адаптер LMX: document.lm2:100343](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100343)

- [`document\pdf\pdfioArrayGetType`](../../docs/core_catalog/bindings/document.lm2#L100328)

  **Форма вызова [`pdfioArrayGetType`](../../docs/core_catalog/bindings/document.lm2#L100328):**

  ```lm2
  document\pdf\pdfio\pdfioArrayGetType(input_a input_n)
  ```

  **Реализация C:** [pdfio-array.c:595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-595)

  Источник: [pdfio.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-153) · [Адаптер LMX: document.lm2:100321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100321) · [pdfio-array.c:595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-595)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_1a762650a2955b6b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:153 (pdfio: pdfioArrayGetType)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-153) · [Адаптер LMX: document.lm2:100321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100321)

- [`document\pdf\pdfioArrayRemove`](../../docs/core_catalog/bindings/document.lm2#L100317)

  **Форма вызова [`pdfioArrayRemove`](../../docs/core_catalog/bindings/document.lm2#L100317):**

  ```lm2
  document\pdf\pdfio\pdfioArrayRemove(input_a input_n)
  ```

  **Реализация C:** [pdfio-array.c:675](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-675)

  Источник: [pdfio.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-154) · [Адаптер LMX: document.lm2:100304](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100304) · [pdfio-array.c:675](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-675)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_8d8fa98a07dbc8d8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:154 (pdfio: pdfioArrayRemove)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-154) · [Адаптер LMX: document.lm2:100304](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100304)

- [`document\pdf\pdfioDictClear`](../../docs/core_catalog/bindings/document.lm2#L100438)

  **Форма вызова [`pdfioDictClear`](../../docs/core_catalog/bindings/document.lm2#L100438):**

  ```lm2
  document\pdf\pdfio\pdfioDictClear(input_dict input_key)
  ```

  **Реализация C:** [pdfio-dict.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-28)

  Источник: [pdfio.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-156) · [Адаптер LMX: document.lm2:100431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100431) · [pdfio-dict.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-28)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_dcea4bff082ebb68).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:156 (pdfio: pdfioDictClear)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-156) · [Адаптер LMX: document.lm2:100431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100431)

- [`document\pdf\pdfioDictCopy`](../../docs/core_catalog/bindings/document.lm2#L100979)

  **Форма вызова [`pdfioDictCopy`](../../docs/core_catalog/bindings/document.lm2#L100979):**

  ```lm2
  document\pdf\pdfio\pdfioDictCopy(input_pdf input_dict)
  ```

  **Реализация C:** [pdfio-dict.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-71)

  Источник: [pdfio.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-157) · [Адаптер LMX: document.lm2:100972](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100972) · [pdfio-dict.c:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-72)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_28f401304fa125cf).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:157 (pdfio: pdfioDictCopy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-157) · [Адаптер LMX: document.lm2:100972](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100972)

- [`document\pdf\pdfioDictCreate`](../../docs/core_catalog/bindings/document.lm2#L102198)

  **Форма вызова [`pdfioDictCreate`](../../docs/core_catalog/bindings/document.lm2#L102198):**

  ```lm2
  document\pdf\pdfio\pdfioDictCreate(input_pdf)
  ```

  **Реализация C:** [pdfio-dict.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-157)

  Источник: [pdfio.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-158) · [Адаптер LMX: document.lm2:102193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102193)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_e5966116ce8840a5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:158 (pdfio: pdfioDictCreate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-158) · [Адаптер LMX: document.lm2:102193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102193)

- [`document\pdf\pdfioDictGetArray`](../../docs/core_catalog/bindings/document.lm2#L100472)

  **Форма вызова [`pdfioDictGetArray`](../../docs/core_catalog/bindings/document.lm2#L100472):**

  ```lm2
  document\pdf\pdfio\pdfioDictGetArray(input_dict input_key)
  ```

  **Реализация C:** [pdfio-dict.c:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-267)

  Источник: [pdfio.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-159) · [Адаптер LMX: document.lm2:100465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100465) · [pdfio-dict.c:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-267)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_5311a9a5e732262c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:159 (pdfio: pdfioDictGetArray)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-159) · [Адаптер LMX: document.lm2:100465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100465)

- [`document\pdf\pdfioDictGetBinary`](../../docs/core_catalog/bindings/document.lm2#L100676)

  **Форма вызова [`pdfioDictGetBinary`](../../docs/core_catalog/bindings/document.lm2#L100676):**

  ```lm2
  document\pdf\pdfio\pdfioDictGetBinary(input_dict input_key input_length)
  ```

  **Реализация C:** [pdfio-dict.c:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-285)

  Источник: [pdfio.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-160) · [Адаптер LMX: document.lm2:100667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100667) · [pdfio-dict.c:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-285)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_ff0235f42d6affb6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:160 (pdfio: pdfioDictGetBinary)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-160) · [Адаптер LMX: document.lm2:100667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100667)

- [`document\pdf\pdfioDictGetBoolean`](../../docs/core_catalog/bindings/document.lm2#L100444)

  **Форма вызова [`pdfioDictGetBoolean`](../../docs/core_catalog/bindings/document.lm2#L100444):**

  ```lm2
  document\pdf\pdfio\pdfioDictGetBoolean(input_dict input_key)
  ```

  **Реализация C:** [pdfio-dict.c:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-318)

  Источник: [pdfio.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-161) · [Адаптер LMX: document.lm2:100431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100431) · [pdfio-dict.c:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-318)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_9e68e57ff023da41).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:161 (pdfio: pdfioDictGetBoolean)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-161) · [Адаптер LMX: document.lm2:100431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100431)

- [`document\pdf\pdfioDictGetDate`](../../docs/core_catalog/bindings/document.lm2#L100494)

  **Форма вызова [`pdfioDictGetDate`](../../docs/core_catalog/bindings/document.lm2#L100494):**

  ```lm2
  document\pdf\pdfio\pdfioDictGetDate(input_dict input_key)
  ```

  **Реализация C:** [pdfio-dict.c:336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-336)

  Источник: [pdfio.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-162) · [Адаптер LMX: document.lm2:100487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100487) · [pdfio-dict.c:336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-336)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_a413c6aa81077318).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:162 (pdfio: pdfioDictGetDate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-162) · [Адаптер LMX: document.lm2:100487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100487)

- [`document\pdf\pdfioDictGetDict`](../../docs/core_catalog/bindings/document.lm2#L100399)

  **Форма вызова [`pdfioDictGetDict`](../../docs/core_catalog/bindings/document.lm2#L100399):**

  ```lm2
  document\pdf\pdfio\pdfioDictGetDict(input_dict input_key)
  ```

  **Реализация C:** [pdfio-dict.c:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-354)

  Источник: [pdfio.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-163) · [Адаптер LMX: document.lm2:100392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100392) · [pdfio-dict.c:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-354)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_2e2523a00a02bf11).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:163 (pdfio: pdfioDictGetDict)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-163) · [Адаптер LMX: document.lm2:100392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100392)

- [`document\pdf\pdfioDictGetKey`](../../docs/core_catalog/bindings/document.lm2#L100715)

  **Форма вызова [`pdfioDictGetKey`](../../docs/core_catalog/bindings/document.lm2#L100715):**

  ```lm2
  document\pdf\pdfio\pdfioDictGetKey(input_dict input_n)
  ```

  **Реализация C:** [pdfio-dict.c:395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-395)

  Источник: [pdfio.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-164) · [Адаптер LMX: document.lm2:100708](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100708) · [pdfio-dict.c:395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-395)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_7f28308c4830d8da).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:164 (pdfio: pdfioDictGetKey)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-164) · [Адаптер LMX: document.lm2:100708](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100708)

- [`document\pdf\pdfioDictGetName`](../../docs/core_catalog/bindings/document.lm2#L100410)

  **Форма вызова [`pdfioDictGetName`](../../docs/core_catalog/bindings/document.lm2#L100410):**

  ```lm2
  document\pdf\pdfio\pdfioDictGetName(input_dict input_key)
  ```

  **Реализация C:** [pdfio-dict.c:407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-407)

  Источник: [pdfio.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-165) · [Адаптер LMX: document.lm2:100403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100403) · [pdfio-dict.c:407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-407)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_33a23cff58521e3b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:165 (pdfio: pdfioDictGetName)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-165) · [Адаптер LMX: document.lm2:100403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100403)

- [`document\pdf\pdfioDictGetNumPairs`](../../docs/core_catalog/bindings/document.lm2#L102116)

  **Форма вызова [`pdfioDictGetNumPairs`](../../docs/core_catalog/bindings/document.lm2#L102116):**

  ```lm2
  document\pdf\pdfio\pdfioDictGetNumPairs(input_dict)
  ```

  <a id="worked-capi_2a874837a6573db7"></a>
  **Пример на LMX · `pdfioDictGetNumPairs`**

  Сравним результат `pdfioDictGetNumPairs` с порогом 16, включая саму границу.

  ```lm2
  size_t: measured := document\pdf\pdfio\pdfioDictGetNumPairs(dict)
  int: atLeast16 := measured >= 16
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  **Реализация C:** [pdfio-dict.c:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-427)

  Источник: [pdfio.h:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-166) · [Адаптер LMX: document.lm2:102111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102111)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_2a874837a6573db7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:166 (pdfio: pdfioDictGetNumPairs)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-166) · [Адаптер LMX: document.lm2:102111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102111)

- [`document\pdf\pdfioDictGetNumber`](../../docs/core_catalog/bindings/document.lm2#L100427)

  **Форма вызова [`pdfioDictGetNumber`](../../docs/core_catalog/bindings/document.lm2#L100427):**

  ```lm2
  document\pdf\pdfio\pdfioDictGetNumber(input_dict input_key)
  ```

  **Реализация C:** [pdfio-dict.c:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-438)

  Источник: [pdfio.h:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-167) · [Адаптер LMX: document.lm2:100420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100420) · [pdfio-dict.c:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-438)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_e689e203ad953e3d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:167 (pdfio: pdfioDictGetNumber)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-167) · [Адаптер LMX: document.lm2:100420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100420)

- [`document\pdf\pdfioDictGetObj`](../../docs/core_catalog/bindings/document.lm2#L100483)

  **Форма вызова [`pdfioDictGetObj`](../../docs/core_catalog/bindings/document.lm2#L100483):**

  ```lm2
  document\pdf\pdfio\pdfioDictGetObj(input_dict input_key)
  ```

  **Реализация C:** [pdfio-dict.c:456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-456)

  Источник: [pdfio.h:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-168) · [Адаптер LMX: document.lm2:100476](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100476) · [pdfio-dict.c:456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-456)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_8d1da5fc2af4030c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:168 (pdfio: pdfioDictGetObj)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-168) · [Адаптер LMX: document.lm2:100476](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100476)

- [`document\pdf\pdfioDictGetType`](../../docs/core_catalog/bindings/document.lm2#L100461)

  **Форма вызова [`pdfioDictGetType`](../../docs/core_catalog/bindings/document.lm2#L100461):**

  ```lm2
  document\pdf\pdfio\pdfioDictGetType(input_dict input_key)
  ```

  **Реализация C:** [pdfio-dict.c:582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-582)

  Источник: [pdfio.h:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-171) · [Адаптер LMX: document.lm2:100454](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100454) · [pdfio-dict.c:582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-582)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_9495b9dd0e11908c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:171 (pdfio: pdfioDictGetType)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-171) · [Адаптер LMX: document.lm2:100454](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100454)

- [`document\pdf\pdfioDictIterateKeys`](../../docs/core_catalog/bindings/document.lm2#L100703)

  **Форма вызова [`pdfioDictIterateKeys`](../../docs/core_catalog/bindings/document.lm2#L100703):**

  ```lm2
  document\pdf\pdfio\pdfioDictIterateKeys(input_dict input_cb input_cb_data)
  ```

  **Реализация C:** [pdfio-dict.c:651](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-651)

  Источник: [pdfio.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-172) · [Адаптер LMX: document.lm2:100695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100695) · [pdfio-dict.c:653](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-653)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_a4de7bb3787b64e7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:172 (pdfio: pdfioDictIterateKeys)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-172) · [Адаптер LMX: document.lm2:100695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100695)

- [`document\pdf\pdfioDictSetArray`](../../docs/core_catalog/bindings/document.lm2#L100573)

  **Форма вызова [`pdfioDictSetArray`](../../docs/core_catalog/bindings/document.lm2#L100573):**

  ```lm2
  document\pdf\pdfio\pdfioDictSetArray(input_dict input_key input_value)
  ```

  **Реализация C:** [pdfio-dict.c:744](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-744)

  Источник: [pdfio.h:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-173) · [Адаптер LMX: document.lm2:100564](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100564) · [pdfio-dict.c:744](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-744)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_de0f585b6029b62d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:173 (pdfio: pdfioDictSetArray)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-173) · [Адаптер LMX: document.lm2:100564](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100564)

- [`document\pdf\pdfioDictSetBinary`](../../docs/core_catalog/bindings/document.lm2#L100531)

  **Форма вызова [`pdfioDictSetBinary`](../../docs/core_catalog/bindings/document.lm2#L100531):**

  ```lm2
  document\pdf\pdfio\pdfioDictSetBinary(input_dict input_key input_value input_valuelen)
  ```

  **Реализация C:** [pdfio-dict.c:769](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-769)

  Источник: [pdfio.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-174) · [Адаптер LMX: document.lm2:100520](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100520) · [pdfio-dict.c:770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-770)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_abd578f3f8cadc6d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:174 (pdfio: pdfioDictSetBinary)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-174) · [Адаптер LMX: document.lm2:100520](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100520)

- [`document\pdf\pdfioDictSetBoolean`](../../docs/core_catalog/bindings/document.lm2#L100559)

  **Форма вызова [`pdfioDictSetBoolean`](../../docs/core_catalog/bindings/document.lm2#L100559):**

  ```lm2
  document\pdf\pdfio\pdfioDictSetBoolean(input_dict input_key input_value)
  ```

  **Реализация C:** [pdfio-dict.c:806](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-806)

  Источник: [pdfio.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-175) · [Адаптер LMX: document.lm2:100550](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100550) · [pdfio-dict.c:806](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-806)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_75c769e441c49f6c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:175 (pdfio: pdfioDictSetBoolean)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-175) · [Адаптер LMX: document.lm2:100550](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100550)

- [`document\pdf\pdfioDictSetDate`](../../docs/core_catalog/bindings/document.lm2#L100690)

  **Форма вызова [`pdfioDictSetDate`](../../docs/core_catalog/bindings/document.lm2#L100690):**

  ```lm2
  document\pdf\pdfio\pdfioDictSetDate(input_dict input_key input_value)
  ```

  **Реализация C:** [pdfio-dict.c:830](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-830)

  Источник: [pdfio.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-176) · [Адаптер LMX: document.lm2:100681](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100681) · [pdfio-dict.c:830](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-830)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_e794d9a2ffe9cea6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:176 (pdfio: pdfioDictSetDate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-176) · [Адаптер LMX: document.lm2:100681](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100681)

- [`document\pdf\pdfioDictSetDict`](../../docs/core_catalog/bindings/document.lm2#L100601)

  **Форма вызова [`pdfioDictSetDict`](../../docs/core_catalog/bindings/document.lm2#L100601):**

  ```lm2
  document\pdf\pdfio\pdfioDictSetDict(input_dict input_key input_value)
  ```

  **Реализация C:** [pdfio-dict.c:854](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-854)

  Источник: [pdfio.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-177) · [Адаптер LMX: document.lm2:100592](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100592) · [pdfio-dict.c:854](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-854)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_dc5e5c51091c2976).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:177 (pdfio: pdfioDictSetDict)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-177) · [Адаптер LMX: document.lm2:100592](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100592)

- [`document\pdf\pdfioDictSetName`](../../docs/core_catalog/bindings/document.lm2#L100508)

  **Форма вызова [`pdfioDictSetName`](../../docs/core_catalog/bindings/document.lm2#L100508):**

  ```lm2
  document\pdf\pdfio\pdfioDictSetName(input_dict input_key input_value)
  ```

  **Реализация C:** [pdfio-dict.c:878](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-878)

  Источник: [pdfio.h:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-178) · [Адаптер LMX: document.lm2:100499](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100499) · [pdfio-dict.c:878](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-878)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_d6c7b222bb8f3fab).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:178 (pdfio: pdfioDictSetName)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-178) · [Адаптер LMX: document.lm2:100499](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100499)

- [`document\pdf\pdfioDictSetNull`](../../docs/core_catalog/bindings/document.lm2#L100450)

  **Форма вызова [`pdfioDictSetNull`](../../docs/core_catalog/bindings/document.lm2#L100450):**

  ```lm2
  document\pdf\pdfio\pdfioDictSetNull(input_dict input_key)
  ```

  **Реализация C:** [pdfio-dict.c:902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-902)

  Источник: [pdfio.h:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-179) · [Адаптер LMX: document.lm2:100431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100431) · [pdfio-dict.c:902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-902)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_33fedf66778837c9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:179 (pdfio: pdfioDictSetNull)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-179) · [Адаптер LMX: document.lm2:100431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100431)

- [`document\pdf\pdfioDictSetNumber`](../../docs/core_catalog/bindings/document.lm2#L100545)

  **Форма вызова [`pdfioDictSetNumber`](../../docs/core_catalog/bindings/document.lm2#L100545):**

  ```lm2
  document\pdf\pdfio\pdfioDictSetNumber(input_dict input_key input_value)
  ```

  **Реализация C:** [pdfio-dict.c:924](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-924)

  Источник: [pdfio.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-180) · [Адаптер LMX: document.lm2:100536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100536) · [pdfio-dict.c:924](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-924)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_a592f32ef6534d33).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:180 (pdfio: pdfioDictSetNumber)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-180) · [Адаптер LMX: document.lm2:100536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100536)

- [`document\pdf\pdfioDictSetObj`](../../docs/core_catalog/bindings/document.lm2#L100615)

  **Форма вызова [`pdfioDictSetObj`](../../docs/core_catalog/bindings/document.lm2#L100615):**

  ```lm2
  document\pdf\pdfio\pdfioDictSetObj(input_dict input_key input_value)
  ```

  **Реализация C:** [pdfio-dict.c:948](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-948)

  Источник: [pdfio.h:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-181) · [Адаптер LMX: document.lm2:100606](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100606) · [pdfio-dict.c:948](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-948)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_cebb6605eb8c13ba).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:181 (pdfio: pdfioDictSetObj)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-181) · [Адаптер LMX: document.lm2:100606](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100606)

### Потоки содержимого

| Аргументы | Назначение и использование |
| --- | --- |
| `st` | Документ, страница, PDF-объект, словарь/массив, поток содержимого или шрифт. Эти объекты создаются в контексте соответствующего документа. |
| `buffer`, `bytes`, `bufsize`, `s`, `format`, `varargs` | Читаемые/записываемые байты и длина, либо строка/формат вывода. Поток хранит текущую позицию между последовательными вызовами. |

- [`document\pdf\pdfioStreamClose`](../../docs/core_catalog/bindings/document.lm2#L102390)

  **Форма вызова [`pdfioStreamClose`](../../docs/core_catalog/bindings/document.lm2#L102390):**

  ```lm2
  document\pdf\pdfio\pdfioStreamClose(input_st)
  ```

  <a id="worked-capi_b25329a67df41f71"></a>
  **Пример на LMX · `pdfioStreamClose`**

  Сохраним ответ `pdfioStreamClose` и отметим его в счётчике истинных ответов.

  ```lm2
  int: matches := 0
  native_bool: flag := document\pdf\pdfio\pdfioStreamClose(st)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  **Реализация C:** [pdfio-stream.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=ru#line-28)

  Источник: [pdfio.h:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-244) · [Адаптер LMX: document.lm2:102335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102335)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_b25329a67df41f71).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:244 (pdfio: pdfioStreamClose)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-244) · [Адаптер LMX: document.lm2:102335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102335)

- [`document\pdf\pdfioStreamConsume`](../../docs/core_catalog/bindings/document.lm2#L101842)

  **Форма вызова [`pdfioStreamConsume`](../../docs/core_catalog/bindings/document.lm2#L101842):**

  ```lm2
  document\pdf\pdfio\pdfioStreamConsume(input_st input_bytes)
  ```

  **Реализация C:** [pdfio-stream.c:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=ru#line-347)

  Источник: [pdfio.h:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-245) · [Адаптер LMX: document.lm2:101835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101835) · [pdfio-stream.c:348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=ru#line-348)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_73b1d76620870f54).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:245 (pdfio: pdfioStreamConsume)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-245) · [Адаптер LMX: document.lm2:101835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101835)

- [`document\pdf\pdfioStreamGetToken`](../../docs/core_catalog/bindings/document.lm2#L101830)

  **Форма вызова [`pdfioStreamGetToken`](../../docs/core_catalog/bindings/document.lm2#L101830):**

  ```lm2
  document\pdf\pdfio\pdfioStreamGetToken(input_st input_buffer input_bufsize)
  ```

  **Реализация C:** [pdfio-stream.c:395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=ru#line-395)

  Источник: [pdfio.h:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-246) · [Адаптер LMX: document.lm2:101821](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101821) · [pdfio-stream.c:397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=ru#line-397)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_a2721e1c2d10c5d6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:246 (pdfio: pdfioStreamGetToken)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-246) · [Адаптер LMX: document.lm2:101821](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101821)

- [`document\pdf\pdfioStreamPeek`](../../docs/core_catalog/bindings/document.lm2#L101809)

  **Форма вызова [`pdfioStreamPeek`](../../docs/core_catalog/bindings/document.lm2#L101809):**

  ```lm2
  document\pdf\pdfio\pdfioStreamPeek(input_st input_buffer input_bytes)
  ```

  **Реализация C:** [pdfio-stream.c:661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=ru#line-661)

  Источник: [pdfio.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-247) · [Адаптер LMX: document.lm2:101800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101800) · [pdfio-stream.c:662](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=ru#line-662)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_f1b50d6a0e77034a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:247 (pdfio: pdfioStreamPeek)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-247) · [Адаптер LMX: document.lm2:101800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101800)

- [`document\pdf\pdfioStreamPrintf`](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_fe9c9099165e144e)

  **Форма вызова `pdfioStreamPrintf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [pdfio-stream.c:712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=ru#line-712)

  Источник: [pdfio.h:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-248) · [Описание LMX: pdf_extra_pdfio.lmx:242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fpdf_extra_pdfio.lmx&lang=ru#line-242) · [pdfio-stream.c:714](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=ru#line-714)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_fe9c9099165e144e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:248 (pdfio: pdfioStreamPrintf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-248) · [Описание LMX: pdf_extra_pdfio.lmx:242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fpdf_extra_pdfio.lmx&lang=ru#line-242)

- [`document\pdf\pdfioStreamPuts`](../../docs/core_catalog/bindings/document.lm2#L101252)

  **Форма вызова [`pdfioStreamPuts`](../../docs/core_catalog/bindings/document.lm2#L101252):**

  ```lm2
  document\pdf\pdfio\pdfioStreamPuts(input_st input_s)
  ```

  **Реализация C:** [pdfio-stream.c:760](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=ru#line-760)

  Источник: [pdfio.h:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-250) · [Адаптер LMX: document.lm2:101245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101245) · [pdfio-stream.c:761](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=ru#line-761)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_be635a34b8fe5100).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:250 (pdfio: pdfioStreamPuts)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-250) · [Адаптер LMX: document.lm2:101245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101245)

- [`document\pdf\pdfioStreamRead`](../../docs/core_catalog/bindings/document.lm2#L101816)

  **Форма вызова [`pdfioStreamRead`](../../docs/core_catalog/bindings/document.lm2#L101816):**

  ```lm2
  document\pdf\pdfio\pdfioStreamRead(input_st input_buffer input_bytes)
  ```

  **Реализация C:** [pdfio-stream.c:780](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=ru#line-780)

  Источник: [pdfio.h:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-251) · [Адаптер LMX: document.lm2:101800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101800) · [pdfio-stream.c:782](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=ru#line-782)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_37f9b05a7022d43a).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:251 (pdfio: pdfioStreamRead)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-251) · [Адаптер LMX: document.lm2:101800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101800)

- [`document\pdf\pdfioStreamWrite`](../../docs/core_catalog/bindings/document.lm2#L101315)

  **Форма вызова [`pdfioStreamWrite`](../../docs/core_catalog/bindings/document.lm2#L101315):**

  ```lm2
  document\pdf\pdfio\pdfioStreamWrite(input_st input_buffer input_bytes)
  ```

  **Реализация C:** [pdfio-stream.c:846](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=ru#line-846)

  Источник: [pdfio.h:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-252) · [Адаптер LMX: document.lm2:101306](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101306) · [pdfio-stream.c:848](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=ru#line-848)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_b62dbe94266a35d7).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:252 (pdfio: pdfioStreamWrite)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-252) · [Адаптер LMX: document.lm2:101306](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101306)

### Геометрия и состояние содержимого

| Аргументы | Назначение и использование |
| --- | --- |
| `st`, `pdf`, `page`, `dict` | Документ, страница, PDF-объект, словарь/массив, поток содержимого или шрифт. Эти объекты создаются в контексте соответствующего документа. |
| `width`, `x`, `y`, `x1`, `y1`, `x2`, `y2`, `tx` | Координаты и размеры в пространстве страницы PDF. Display_width/display_height задают размер размещения изображения отдельно от его пиксельных размеров. |
| `colour`, `fill_colour`, `border_width`, `xradius`, `yradius`, `m`, `sx`, `sy` | Цвета обводки/заливки, толщина и геометрия контура. Матрица/масштабы меняют координаты, even_odd выбирает правило заливки. |

- [`document\pdf\pdf_add_cubic_bezier`](../../docs/core_catalog/bindings/document.lm2#L99624)

  Добавьте в документ кубическую кривую Безье

  **Результат:** 0 в случае успеха, < 0 в случае неудачи.

  **Форма вызова [`pdf_add_cubic_bezier`](../../docs/core_catalog/bindings/document.lm2#L99624):**

  ```lm2
  document\pdf\pdfgen\pdf_add_cubic_bezier(input_pdf input_page input_x1 input_y1 input_x2 input_y2 input_xq1 input_yq1 input_xq2 input_yq2 input_width input_colour)
  ```

  **Реализация C:** [pdfgen.c:1805](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-1805)

  Источник: [pdfgen.h:335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-335) · [Адаптер LMX: document.lm2:99595](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99595) · [pdfgen.h:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-351) · [Адаптер LMX: document.lm2:99595](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99595)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_pdfgen.ru.md#method-capi_1a17667a1f85af20).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfgen.h:351 (pdfgen: pdf_add_cubic_bezier)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-351) · [Адаптер LMX: document.lm2:99595](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99595)

- [`document\pdf\pdf_add_ellipse`](../../docs/core_catalog/bindings/document.lm2#L99678)

  Добавьте эллипс в документ

  **Результат:** 0 в случае успеха, < 0 в случае неудачи.

  **Форма вызова [`pdf_add_ellipse`](../../docs/core_catalog/bindings/document.lm2#L99678):**

  ```lm2
  document\pdf\pdfgen\pdf_add_ellipse(input_pdf input_page input_x input_y input_xradius input_yradius input_width input_colour input_fill_colour)
  ```

  **Реализация C:** [pdfgen.c:1899](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-1899)

  Источник: [pdfgen.h:391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-391) · [Адаптер LMX: document.lm2:99655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99655) · [pdfgen.h:404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-404) · [Адаптер LMX: document.lm2:99655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99655)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_pdfgen.ru.md#method-capi_f413221b3703a0f5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfgen.h:404 (pdfgen: pdf_add_ellipse)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-404) · [Адаптер LMX: document.lm2:99655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99655)

- [`document\pdf\pdf_add_polygon`](../../docs/core_catalog/bindings/document.lm2#L99572)

  Добавьте контурный многоугольник в документ

  **Результат:** 0 в случае успеха, < 0 в случае неудачи.

  **Форма вызова [`pdf_add_polygon`](../../docs/core_catalog/bindings/document.lm2#L99572):**

  ```lm2
  document\pdf\pdfgen\pdf_add_polygon(input_pdf input_page input_x input_y input_count input_border_width input_colour)
  ```

  **Реализация C:** [pdfgen.c:1992](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-1992)

  Источник: [pdfgen.h:456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-456) · [Адаптер LMX: document.lm2:99540](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99540) · [pdfgen.h:467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-467) · [Адаптер LMX: document.lm2:99540](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99540)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_pdfgen.ru.md#method-capi_989a3135dd634eb5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfgen.h:467 (pdfgen: pdf_add_polygon)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-467) · [Адаптер LMX: document.lm2:99540](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99540)

- [`document\pdf\pdf_add_quadratic_bezier`](../../docs/core_catalog/bindings/document.lm2#L99708)

  Добавьте в документ квадратичную кривую Безье

  **Результат:** 0 в случае успеха, < 0 в случае неудачи.

  **Форма вызова [`pdf_add_quadratic_bezier`](../../docs/core_catalog/bindings/document.lm2#L99708):**

  ```lm2
  document\pdf\pdfgen\pdf_add_quadratic_bezier(input_pdf input_page input_x1 input_y1 input_x2 input_y2 input_xq1 input_yq1 input_width input_colour)
  ```

  **Реализация C:** [pdfgen.c:1827](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-1827)

  Источник: [pdfgen.h:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-356) · [Адаптер LMX: document.lm2:99683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99683) · [pdfgen.h:370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-370) · [Адаптер LMX: document.lm2:99683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99683)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_pdfgen.ru.md#method-capi_7c342e1cfffe64f3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfgen.h:370 (pdfgen: pdf_add_quadratic_bezier)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-370) · [Адаптер LMX: document.lm2:99683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99683)

- [`document\pdf\pdfioContentBeginMarked`](../../docs/core_catalog/bindings/document.lm2#L101301)

  PDF function рисования контента...

  **Форма вызова [`pdfioContentBeginMarked`](../../docs/core_catalog/bindings/document.lm2#L101301):**

  ```lm2
  document\pdf\pdfio\pdfioContentBeginMarked(input_st input_tag input_dict)
  ```

  **Реализация C:** [pdfio-content.c:484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-484)

  Источник: [pdfio-content.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-71) · [Адаптер LMX: document.lm2:101291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101291) · [pdfio-content.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-72) · [Адаптер LMX: document.lm2:101291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101291)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_fe05d65dab9bdebe).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:72 (pdfio: pdfioContentBeginMarked)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-72) · [Адаптер LMX: document.lm2:101291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101291)

- [`document\pdf\pdfioContentEndMarked`](../../docs/core_catalog/bindings/document.lm2#L102340)

  **Форма вызова [`pdfioContentEndMarked`](../../docs/core_catalog/bindings/document.lm2#L102340):**

  ```lm2
  document\pdf\pdfio\pdfioContentEndMarked(input_st)
  ```

  **Реализация C:** [pdfio-content.c:567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-567)

  Источник: [pdfio-content.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-75) · [Адаптер LMX: document.lm2:102335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102335) · [pdfio-content.c:568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-568)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_2931cb3a9b38fa9b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:75 (pdfio: pdfioContentEndMarked)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-75) · [Адаптер LMX: document.lm2:102335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102335)

- [`document\pdf\pdfioContentMatrixConcat`](../../docs/core_catalog/bindings/document.lm2#L101777)

  **Форма вызова [`pdfioContentMatrixConcat`](../../docs/core_catalog/bindings/document.lm2#L101777):**

  ```lm2
  document\pdf\pdfio\pdfioContentMatrixConcat(input_st input_m)
  ```

  **Реализация C:** [pdfio-content.c:606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-606)

  Источник: [pdfio-content.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-78) · [Адаптер LMX: document.lm2:101770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101770) · [pdfio-content.c:608](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-608)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_e76f9d4d5575d852).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:78 (pdfio: pdfioContentMatrixConcat)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-78) · [Адаптер LMX: document.lm2:101770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101770)

- [`document\pdf\pdfioContentMatrixScale`](../../docs/core_catalog/bindings/document.lm2#L101453)

  **Форма вызова [`pdfioContentMatrixScale`](../../docs/core_catalog/bindings/document.lm2#L101453):**

  ```lm2
  document\pdf\pdfio\pdfioContentMatrixScale(input_st input_sx input_sy)
  ```

  **Реализация C:** [pdfio-content.c:638](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-638)

  Источник: [pdfio-content.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-80) · [Адаптер LMX: document.lm2:101444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101444) · [pdfio-content.c:639](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-639)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_a35cc59cd2011c96).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:80 (pdfio: pdfioContentMatrixScale)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-80) · [Адаптер LMX: document.lm2:101444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101444)

- [`document\pdf\pdfioContentMatrixTranslate`](../../docs/core_catalog/bindings/document.lm2#L101466)

  **Форма вызова [`pdfioContentMatrixTranslate`](../../docs/core_catalog/bindings/document.lm2#L101466):**

  ```lm2
  document\pdf\pdfio\pdfioContentMatrixTranslate(input_st input_tx input_ty)
  ```

  **Реализация C:** [pdfio-content.c:652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-652)

  Источник: [pdfio-content.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-81) · [Адаптер LMX: document.lm2:101457](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101457) · [pdfio-content.c:653](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-653)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_f3e2895601f52d91).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:81 (pdfio: pdfioContentMatrixTranslate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-81) · [Адаптер LMX: document.lm2:101457](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101457)

- [`document\pdf\pdfioContentRestore`](../../docs/core_catalog/bindings/document.lm2#L102355)

  **Форма вызова [`pdfioContentRestore`](../../docs/core_catalog/bindings/document.lm2#L102355):**

  ```lm2
  document\pdf\pdfio\pdfioContentRestore(input_st)
  ```

  **Реализация C:** [pdfio-content.c:785](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-785)

  Источник: [pdfio-content.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-90) · [Адаптер LMX: document.lm2:102335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102335) · [pdfio-content.c:786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-786)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_b98461d5b6852b6d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:90 (pdfio: pdfioContentRestore)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-90) · [Адаптер LMX: document.lm2:102335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102335)

- [`document\pdf\pdfioContentSave`](../../docs/core_catalog/bindings/document.lm2#L102360)

  **Форма вызова [`pdfioContentSave`](../../docs/core_catalog/bindings/document.lm2#L102360):**

  ```lm2
  document\pdf\pdfio\pdfioContentSave(input_st)
  ```

  <a id="worked-capi_4f83d7353c43eb0f"></a>
  **Пример на LMX · `pdfioContentSave`**

  Сохраним ответ `pdfioContentSave` и отметим его в счётчике истинных ответов.

  ```lm2
  int: matches := 0
  native_bool: flag := document\pdf\pdfio\pdfioContentSave(st)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  **Реализация C:** [pdfio-content.c:797](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-797)

  Источник: [pdfio-content.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-91) · [Адаптер LMX: document.lm2:102335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102335)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_4f83d7353c43eb0f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:91 (pdfio: pdfioContentSave)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-91) · [Адаптер LMX: document.lm2:102335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102335)

- [`document\pdf\pdfioContentSetFlatness`](../../docs/core_catalog/bindings/document.lm2#L101338)

  **Форма вызова [`pdfioContentSetFlatness`](../../docs/core_catalog/bindings/document.lm2#L101338):**

  ```lm2
  document\pdf\pdfio\pdfioContentSetFlatness(input_st input_f)
  ```

  **Реализация C:** [pdfio-content.c:916](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-916)

  Источник: [pdfio-content.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-99) · [Адаптер LMX: document.lm2:101331](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101331) · [pdfio-content.c:918](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-918)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_717bc506cd33f850).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:99 (pdfio: pdfioContentSetFlatness)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-99) · [Адаптер LMX: document.lm2:101331](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101331)

- [`document\pdf\pdfioContentSetMiterLimit`](../../docs/core_catalog/bindings/document.lm2#L101389)

  **Форма вызова [`pdfioContentSetMiterLimit`](../../docs/core_catalog/bindings/document.lm2#L101389):**

  ```lm2
  document\pdf\pdfio\pdfioContentSetMiterLimit(input_st input_limit)
  ```

  **Реализация C:** [pdfio-content.c:968](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-968)

  Источник: [pdfio-content.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-103) · [Адаптер LMX: document.lm2:101382](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101382) · [pdfio-content.c:970](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-970)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_6dbd35187854ac98).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:103 (pdfio: pdfioContentSetMiterLimit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-103) · [Адаптер LMX: document.lm2:101382](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101382)

### Шрифты и вспомогательные данные

| Аргументы | Назначение и использование |
| --- | --- |
| `font` | Документ, страница, PDF-объект, словарь/массив, поток содержимого или шрифт. Эти объекты создаются в контексте соответствующего документа. |
| `err_cb`, `err_data`, `filename`, `data`, `data_size` | Файл или байтовое содержимое и callbacks ввода-вывода, ошибок/пароля. Пользовательское состояние передаётся вместе с каждым callback. |
| `font`, `s`, `size` | Шрифт, текст, размер и параметры расположения. Wrap_width ограничивает перенос, align выбирает выравнивание, text_width принимает рассчитанную ширину. |

- [`document\pdf\ttfCreate`](../../docs/core_catalog/bindings/document.lm2#L100118)

  function...

  **Форма вызова [`ttfCreate`](../../docs/core_catalog/bindings/document.lm2#L100118):**

  ```lm2
  document\pdf\pdfio\ttfCreate(input_filename input_idx input_err_cb input_err_data)
  ```

  **Реализация C:** [ttf.c:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-342)

  Источник: [ttf.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-79) · [Адаптер LMX: document.lm2:100106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100106) · [ttf.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-83) · [Адаптер LMX: document.lm2:100106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100106)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_7cc0b7c7aa248637).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: ttf.h:83 (pdfio: ttfCreate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-83) · [Адаптер LMX: document.lm2:100106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100106)

- [`document\pdf\ttfCreateData`](../../docs/core_catalog/bindings/document.lm2#L100136)

  **Форма вызова [`ttfCreateData`](../../docs/core_catalog/bindings/document.lm2#L100136):**

  ```lm2
  document\pdf\pdfio\ttfCreateData(input_data input_data_size input_idx input_err_cb input_err_data)
  ```

  **Реализация C:** [ttf.c:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-390)

  Источник: [ttf.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-84) · [Адаптер LMX: document.lm2:100123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100123) · [ttf.c:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-390)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_ca483cd1b5c50341).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: ttf.h:84 (pdfio: ttfCreateData)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-84) · [Адаптер LMX: document.lm2:100123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100123)

- [`document\pdf\ttfDelete`](../../docs/core_catalog/bindings/document.lm2#L102511)

  **Форма вызова [`ttfDelete`](../../docs/core_catalog/bindings/document.lm2#L102511):**

  ```lm2
  document\pdf\pdfio\ttfDelete(input_font)
  ```

  **Реализация C:** [ttf.c:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-415)

  Источник: [ttf.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-85) · [Адаптер LMX: document.lm2:102507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102507)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_ebe7fc22008a296f).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: ttf.h:85 (pdfio: ttfDelete)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-85) · [Адаптер LMX: document.lm2:102507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102507)

- [`document\pdf\ttfGetAscent`](../../docs/core_catalog/bindings/document.lm2#L102433)

  **Форма вызова [`ttfGetAscent`](../../docs/core_catalog/bindings/document.lm2#L102433):**

  ```lm2
  document\pdf\pdfio\ttfGetAscent(input_font)
  ```

  **Реализация C:** [ttf.c:452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-452)

  Источник: [ttf.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-86) · [Адаптер LMX: document.lm2:102428](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102428)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_507901e4d377d1b0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: ttf.h:86 (pdfio: ttfGetAscent)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-86) · [Адаптер LMX: document.lm2:102428](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102428)

- [`document\pdf\ttfGetBounds`](../../docs/core_catalog/bindings/document.lm2#L101894)

  **Форма вызова [`ttfGetBounds`](../../docs/core_catalog/bindings/document.lm2#L101894):**

  ```lm2
  document\pdf\pdfio\ttfGetBounds(input_font input_bounds)
  ```

  **Реализация C:** [ttf.c:467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-467)

  Источник: [ttf.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-87) · [Адаптер LMX: document.lm2:101887](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101887) · [ttf.c:468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-468)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_3a08f36611769fa8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: ttf.h:87 (pdfio: ttfGetBounds)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-87) · [Адаптер LMX: document.lm2:101887](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101887)

- [`document\pdf\ttfGetCMap`](../../docs/core_catalog/bindings/document.lm2#L101882)

  **Форма вызова [`ttfGetCMap`](../../docs/core_catalog/bindings/document.lm2#L101882):**

  ```lm2
  document\pdf\pdfio\ttfGetCMap(input_font input_num_cmap)
  ```

  **Реализация C:** [ttf.c:504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-504)

  Источник: [ttf.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-88) · [Адаптер LMX: document.lm2:101875](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101875) · [ttf.c:504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-504)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_76b2cc8cc8b4439f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: ttf.h:88 (pdfio: ttfGetCMap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-88) · [Адаптер LMX: document.lm2:101875](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101875)

- [`document\pdf\ttfGetCopyright`](../../docs/core_catalog/bindings/document.lm2#L102400)

  **Форма вызова [`ttfGetCopyright`](../../docs/core_catalog/bindings/document.lm2#L102400):**

  ```lm2
  document\pdf\pdfio\ttfGetCopyright(input_font)
  ```

  **Реализация C:** [ttf.c:526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-526)

  Источник: [ttf.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-90) · [Адаптер LMX: document.lm2:102395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102395)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_913a7cbf7661a70c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: ttf.h:90 (pdfio: ttfGetCopyright)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-90) · [Адаптер LMX: document.lm2:102395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102395)

- [`document\pdf\ttfGetDescent`](../../docs/core_catalog/bindings/document.lm2#L102443)

  **Форма вызова [`ttfGetDescent`](../../docs/core_catalog/bindings/document.lm2#L102443):**

  ```lm2
  document\pdf\pdfio\ttfGetDescent(input_font)
  ```

  **Реализация C:** [ttf.c:537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-537)

  Источник: [ttf.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-91) · [Адаптер LMX: document.lm2:102428](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102428)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_ea56518d38e0bb4c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: ttf.h:91 (pdfio: ttfGetDescent)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-91) · [Адаптер LMX: document.lm2:102428](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102428)

- [`document\pdf\ttfGetExtents`](../../docs/core_catalog/bindings/document.lm2#L101858)

  **Форма вызова [`ttfGetExtents`](../../docs/core_catalog/bindings/document.lm2#L101858):**

  ```lm2
  document\pdf\pdfio\ttfGetExtents(input_font input_size input_s input_extents)
  ```

  **Реализация C:** [ttf.c:554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-554)

  Источник: [ttf.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-92) · [Адаптер LMX: document.lm2:101847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101847) · [ttf.c:558](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-558)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_486997861e5fab56).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Типографика](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: ttf.h:92 (pdfio: ttfGetExtents)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-92) · [Адаптер LMX: document.lm2:101847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101847)

- [`document\pdf\ttfGetFamily`](../../docs/core_catalog/bindings/document.lm2#L102405)

  **Форма вызова [`ttfGetFamily`](../../docs/core_catalog/bindings/document.lm2#L102405):**

  ```lm2
  document\pdf\pdfio\ttfGetFamily(input_font)
  ```

  **Реализация C:** [ttf.c:650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-650)

  Источник: [ttf.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-93) · [Адаптер LMX: document.lm2:102395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102395)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_757474180b249c6d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: ttf.h:93 (pdfio: ttfGetFamily)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-93) · [Адаптер LMX: document.lm2:102395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102395)

- [`document\pdf\ttfGetItalicAngle`](../../docs/core_catalog/bindings/document.lm2#L102424)

  **Форма вызова [`ttfGetItalicAngle`](../../docs/core_catalog/bindings/document.lm2#L102424):**

  ```lm2
  document\pdf\pdfio\ttfGetItalicAngle(input_font)
  ```

  **Реализация C:** [ttf.c:661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-661)

  Источник: [ttf.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-94) · [Адаптер LMX: document.lm2:102419](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102419)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_67c414ed3a794da3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: ttf.h:94 (pdfio: ttfGetItalicAngle)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-94) · [Адаптер LMX: document.lm2:102419](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102419)

- [`document\pdf\ttfGetPostScriptName`](../../docs/core_catalog/bindings/document.lm2#L102410)

  **Форма вызова [`ttfGetPostScriptName`](../../docs/core_catalog/bindings/document.lm2#L102410):**

  ```lm2
  document\pdf\pdfio\ttfGetPostScriptName(input_font)
  ```

  **Реализация C:** [ttf.c:705](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-705)

  Источник: [ttf.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-98) · [Адаптер LMX: document.lm2:102395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102395) · [ttf.c:706](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-706)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_0fc0d18ddc682644).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: ttf.h:98 (pdfio: ttfGetPostScriptName)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-98) · [Адаптер LMX: document.lm2:102395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102395)

- [`document\pdf\ttfGetStretch`](../../docs/core_catalog/bindings/document.lm2#L102485)

  **Форма вызова [`ttfGetStretch`](../../docs/core_catalog/bindings/document.lm2#L102485):**

  ```lm2
  document\pdf\pdfio\ttfGetStretch(input_font)
  ```

  **Реализация C:** [ttf.c:717](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-717)

  Источник: [ttf.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-99) · [Адаптер LMX: document.lm2:102480](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102480)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_5e93d65b5c61f2d6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: ttf.h:99 (pdfio: ttfGetStretch)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-99) · [Адаптер LMX: document.lm2:102480](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102480)

- [`document\pdf\ttfGetStyle`](../../docs/core_catalog/bindings/document.lm2#L102494)

  **Форма вызова [`ttfGetStyle`](../../docs/core_catalog/bindings/document.lm2#L102494):**

  ```lm2
  document\pdf\pdfio\ttfGetStyle(input_font)
  ```

  **Реализация C:** [ttf.c:728](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-728)

  Источник: [ttf.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-100) · [Адаптер LMX: document.lm2:102489](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102489)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_59d3d98e69266d4c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: ttf.h:100 (pdfio: ttfGetStyle)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-100) · [Адаптер LMX: document.lm2:102489](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102489)

- [`document\pdf\ttfGetVersion`](../../docs/core_catalog/bindings/document.lm2#L102415)

  **Форма вызова [`ttfGetVersion`](../../docs/core_catalog/bindings/document.lm2#L102415):**

  ```lm2
  document\pdf\pdfio\ttfGetVersion(input_font)
  ```

  <a id="worked-capi_fe09e61d9d12d481"></a>
  **Пример на LMX · `ttfGetVersion`**

  Сохраним адрес, возвращённый `ttfGetVersion`, и проверим его перед обращением к данным.

  ```lm2
  const: @char: address := document\pdf\pdfio\ttfGetVersion(font)
  int: hasAddress := address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация C:** [ttf.c:739](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-739)

  Источник: [ttf.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-101) · [Адаптер LMX: document.lm2:102395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102395)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_fe09e61d9d12d481).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: ttf.h:101 (pdfio: ttfGetVersion)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-101) · [Адаптер LMX: document.lm2:102395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102395)

- [`document\pdf\ttfGetWeight`](../../docs/core_catalog/bindings/document.lm2#L102503)

  **Форма вызова [`ttfGetWeight`](../../docs/core_catalog/bindings/document.lm2#L102503):**

  ```lm2
  document\pdf\pdfio\ttfGetWeight(input_font)
  ```

  **Реализация C:** [ttf.c:750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-750)

  Источник: [ttf.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-103) · [Адаптер LMX: document.lm2:102498](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102498)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_58213007a1871420).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: ttf.h:103 (pdfio: ttfGetWeight)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-103) · [Адаптер LMX: document.lm2:102498](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102498)

- [`document\pdf\ttfIsFixedPitch`](../../docs/core_catalog/bindings/document.lm2#L102467)

  **Форма вызова [`ttfIsFixedPitch`](../../docs/core_catalog/bindings/document.lm2#L102467):**

  ```lm2
  document\pdf\pdfio\ttfIsFixedPitch(input_font)
  ```

  **Реализация C:** [ttf.c:796](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-796)

  Источник: [ttf.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-105) · [Адаптер LMX: document.lm2:102462](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102462)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_977f09f213b685a7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: ttf.h:105 (pdfio: ttfIsFixedPitch)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-105) · [Адаптер LMX: document.lm2:102462](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102462)

<a id="purpose-pages"></a>
## Страницы и размеры

Страницу создают с размерами и областью содержимого, затем добавляют в документ. Номер страницы, её ширина и высота относятся к странице; размер PDF-массива считает элементы отдельного объекта.

| Аргументы | Назначение и использование |
| --- | --- |
| `pdf`, `page`, `font`, `dict`, `a`, `st` | Документ, страница, PDF-объект, словарь/массив, поток содержимого или шрифт. Эти объекты создаются в контексте соответствующего документа. |
| `width`, `height` | Координаты и размеры в пространстве страницы PDF. Display_width/display_height задают размер размещения изображения отдельно от его пиксельных размеров. |
| `n`, `srcpage`, `dict`, `degrees`, `decode`, `ch` | Номер/исходная страница, словарь параметров и угол поворота. Decode выбирает декодирование открываемого потока страницы, ch используется для ширины символа. |

- [`document\pdf\pdf_append_page`](../../docs/core_catalog/bindings/document.lm2#L99953)

  Добавить новую страницу в данный PDF-файл

  **Результат:** новый object страницы

  **Форма вызова [`pdf_append_page`](../../docs/core_catalog/bindings/document.lm2#L99953):**

  ```lm2
  document\pdf\pdfgen\pdf_append_page(input_pdf)
  ```

  **Реализация C:** [pdfgen.c:816](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-816)

  Источник: [pdfgen.h:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-251) · [Адаптер LMX: document.lm2:99946](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99946) · [pdfgen.h:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-256) · [Адаптер LMX: document.lm2:99946](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99946)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_pdfgen.ru.md#method-capi_268c763fd31be329).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfgen.h:256 (pdfgen: pdf_append_page)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-256) · [Адаптер LMX: document.lm2:99946](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99946)

- [`document\pdf\pdf_height`](../../docs/core_catalog/bindings/document.lm2#L99934)

  Получает высоту документа PDF.

  **Результат:** высота документа PDF (в пунктах)

  **Форма вызова [`pdf_height`](../../docs/core_catalog/bindings/document.lm2#L99934):**

  ```lm2
  document\pdf\pdfgen\pdf_height(input_pdf)
  ```

  <a id="worked-capi_0664010e65fe2217"></a>
  **Пример на LMX · `pdf_height`**

  Измерим отклонение результата `pdf_height` от опорного значения `reference`.

  ```lm2
  float: observed := document\pdf\pdfgen\pdf_height(pdf)
  float: difference := observed - reference
  ```

  Знак разности показывает направление отклонения. Например, для 2,5 и 2 получим 0,5.

  **Реализация C:** [pdfgen.c:758](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-758)

  Источник: [pdfgen.h:237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-237) · [Адаптер LMX: document.lm2:99927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99927) · [pdfgen.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-242) · [Адаптер LMX: document.lm2:99927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99927)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_pdfgen.ru.md#method-capi_0664010e65fe2217).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfgen.h:242 (pdfgen: pdf_height)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-242) · [Адаптер LMX: document.lm2:99927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99927)

- [`document\pdf\pdf_page_set_size`](../../docs/core_catalog/bindings/document.lm2#L99590)

  Отрегулируйте ширину/высоту конкретной страницы

  **Результат:** < 0 в случае неудачи, 0 в случае успеха.

  **Форма вызова [`pdf_page_set_size`](../../docs/core_catalog/bindings/document.lm2#L99590):**

  ```lm2
  document\pdf\pdfgen\pdf_page_set_size(input_pdf input_page input_width input_height)
  ```

  **Реализация C:** [pdfgen.c:831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-831)

  Источник: [pdfgen.h:258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-258) · [Адаптер LMX: document.lm2:99577](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99577) · [pdfgen.h:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-266) · [Адаптер LMX: document.lm2:99577](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99577)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_pdfgen.ru.md#method-capi_6c560ee1679af1ca).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfgen.h:266 (pdfgen: pdf_page_set_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-266) · [Адаптер LMX: document.lm2:99577](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99577)

- [`document\pdf\pdf_width`](../../docs/core_catalog/bindings/document.lm2#L99941)

  Получает ширину документа PDF.

  **Результат:** ширина документа PDF (в пунктах)

  **Форма вызова [`pdf_width`](../../docs/core_catalog/bindings/document.lm2#L99941):**

  ```lm2
  document\pdf\pdfgen\pdf_width(input_pdf)
  ```

  **Реализация C:** [pdfgen.c:753](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-753)

  Источник: [pdfgen.h:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-244) · [Адаптер LMX: document.lm2:99927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99927) · [pdfgen.h:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-249) · [Адаптер LMX: document.lm2:99927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99927)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_pdfgen.ru.md#method-capi_69504dbf1022ce9e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfgen.h:249 (pdfgen: pdf_width)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-249) · [Адаптер LMX: document.lm2:99927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99927)

- [`document\pdf\pdfioArrayGetSize`](../../docs/core_catalog/bindings/document.lm2#L102094)

  **Форма вызова [`pdfioArrayGetSize`](../../docs/core_catalog/bindings/document.lm2#L102094):**

  ```lm2
  document\pdf\pdfio\pdfioArrayGetSize(input_a)
  ```

  **Реализация C:** [pdfio-array.c:545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-545)

  Источник: [pdfio.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-151) · [Адаптер LMX: document.lm2:102089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102089)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_98004f45defe6c26).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:151 (pdfio: pdfioArrayGetSize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-151) · [Адаптер LMX: document.lm2:102089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102089)

- [`document\pdf\pdfioContentMatrixRotate`](../../docs/core_catalog/bindings/document.lm2#L101327)

  **Форма вызова [`pdfioContentMatrixRotate`](../../docs/core_catalog/bindings/document.lm2#L101327):**

  ```lm2
  document\pdf\pdfio\pdfioContentMatrixRotate(input_st input_degrees)
  ```

  **Реализация C:** [pdfio-content.c:619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-619)

  Источник: [pdfio-content.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-79) · [Адаптер LMX: document.lm2:101320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101320) · [pdfio-content.c:621](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-621)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_2403ecd85f2ab93d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:79 (pdfio: pdfioContentMatrixRotate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-79) · [Адаптер LMX: document.lm2:101320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101320)

- [`document\pdf\pdfioFileCreatePage`](../../docs/core_catalog/bindings/document.lm2#L101002)

  TODO: Добавить номер, array, string и т. д. версии pdfioFileCreateObject?

  **Форма вызова [`pdfioFileCreatePage`](../../docs/core_catalog/bindings/document.lm2#L101002):**

  ```lm2
  document\pdf\pdfio\pdfioFileCreatePage(input_pdf input_dict)
  ```

  **Реализация C:** [pdfio-file.c:513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-513)

  Источник: [pdfio.h:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-193) · [Адаптер LMX: document.lm2:100994](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100994) · [pdfio.h:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-194) · [Адаптер LMX: document.lm2:100994](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100994)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_74341e051cc26654).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:194 (pdfio: pdfioFileCreatePage)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-194) · [Адаптер LMX: document.lm2:100994](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100994)

  <a id="scenario-more_data_pdfio_metadata"></a>
  **Сохранить PDF и прочитать его метаданные**

  Создадим одностраничный PDF с заголовком Field notes и явно заданным размером страницы. Пустой поток страницы тоже нужно закрыть перед закрытием документа.

  ```lm3
  include: "../bindings/document.lm2"
  include: "../bindings/standard.lm2"

  PdfioMetadata:
      return: int
      run:
          document\pdf\pdfio\pdfio_rect_t: box
          box\x1 := 0
          box\y1 := 0
          box\x2 := 200
          box\y2 := 100
          @document\pdf\pdfio\pdfio_file_t: file := document\pdf\pdfioFileCreate("notes.pdf", "1.7", @box, @box, 0, 0)
          Standard\assert(file != 0)
          document\pdf\pdfioFileSetTitle(file, "Field notes")
          @document\pdf\pdfio\pdfio_dict_t: page := document\pdf\pdfioDictCreate(file)
          Standard\assert(page != 0)
          @document\pdf\pdfio\pdfio_stream_t: stream := document\pdf\pdfioFileCreatePage(file, page)
          Standard\assert(stream != 0)
          Standard\assert(document\pdf\pdfioStreamClose(stream))
          Standard\assert(document\pdf\pdfioFileClose(file))
          file := document\pdf\pdfioFileOpen("notes.pdf", 0, 0, 0, 0)
          Standard\assert(file != 0)
          Standard\assert(document\pdf\pdfioFileGetNumPages(file) = 1 && Standard\strcmp(document\pdf\pdfioFileGetTitle(file), "Field notes") = 0)
          Standard\assert(document\pdf\pdfioFileClose(file))
          Standard\assert(Standard\remove("notes.pdf") = 0)
          Standard\puts("PDF title: Field notes; pages: 1")
          return: 0
  ```

  После повторного открытия проверим заголовок и число страниц. Строку заголовка использует сам файл, поэтому сравним её до закрытия и удаления PDF.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_pdfio_metadata.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_pdfio_metadata.lm3&lang=ru&ref=main#line-1)

- [`document\pdf\pdfioFileGetNumPages`](../../docs/core_catalog/bindings/document.lm2#L102217)

  **Форма вызова [`pdfioFileGetNumPages`](../../docs/core_catalog/bindings/document.lm2#L102217):**

  ```lm2
  document\pdf\pdfio\pdfioFileGetNumPages(input_pdf)
  ```

  **Реализация C:** [pdfio-file.c:965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-965)

  Источник: [pdfio.h:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-208) · [Адаптер LMX: document.lm2:102207](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102207)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_0f84f2a6e707f7fe).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:208 (pdfio: pdfioFileGetNumPages)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-208) · [Адаптер LMX: document.lm2:102207](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102207)

- [`document\pdf\pdfioFileGetPage`](../../docs/core_catalog/bindings/document.lm2#L101067)

  **Форма вызова [`pdfioFileGetPage`](../../docs/core_catalog/bindings/document.lm2#L101067):**

  ```lm2
  document\pdf\pdfio\pdfioFileGetPage(input_pdf input_n)
  ```

  **Реализация C:** [pdfio-file.c:991](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-991)

  Источник: [pdfio.h:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-210) · [Адаптер LMX: document.lm2:101054](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101054) · [pdfio-file.c:992](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-992)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_2ab1f53e766b754d).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:210 (pdfio: pdfioFileGetPage)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-210) · [Адаптер LMX: document.lm2:101054](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101054)

- [`document\pdf\pdfioPageCopy`](../../docs/core_catalog/bindings/document.lm2#L101049)

  **Форма вызова [`pdfioPageCopy`](../../docs/core_catalog/bindings/document.lm2#L101049):**

  ```lm2
  document\pdf\pdfio\pdfioPageCopy(input_pdf input_srcpage)
  ```

  **Реализация C:** [pdfio-page.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-page.c&lang=ru#line-25)

  Источник: [pdfio.h:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-240) · [Адаптер LMX: document.lm2:101042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101042) · [pdfio-page.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-page.c&lang=ru#line-25)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_3083fee127addc05).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:240 (pdfio: pdfioPageCopy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-240) · [Адаптер LMX: document.lm2:101042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101042)

- [`document\pdf\pdfioPageGetNumStreams`](../../docs/core_catalog/bindings/document.lm2#L102330)

  **Форма вызова [`pdfioPageGetNumStreams`](../../docs/core_catalog/bindings/document.lm2#L102330):**

  ```lm2
  document\pdf\pdfio\pdfioPageGetNumStreams(input_page)
  ```

  **Реализация C:** [pdfio-page.c:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-page.c&lang=ru#line-141)

  Источник: [pdfio.h:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-241) · [Адаптер LMX: document.lm2:102325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102325) · [pdfio-page.c:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-page.c&lang=ru#line-142)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_1e072020267469b5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:241 (pdfio: pdfioPageGetNumStreams)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-241) · [Адаптер LMX: document.lm2:102325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102325)

- [`document\pdf\pdfioPageOpenStream`](../../docs/core_catalog/bindings/document.lm2#L101223)

  **Форма вызова [`pdfioPageOpenStream`](../../docs/core_catalog/bindings/document.lm2#L101223):**

  ```lm2
  document\pdf\pdfio\pdfioPageOpenStream(input_page input_n input_decode)
  ```

  **Реализация C:** [pdfio-page.c:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-page.c&lang=ru#line-162)

  Источник: [pdfio.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-242) · [Адаптер LMX: document.lm2:101214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101214) · [pdfio-page.c:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-page.c&lang=ru#line-165)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_efb75499db865525).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:242 (pdfio: pdfioPageOpenStream)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-242) · [Адаптер LMX: document.lm2:101214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101214)

- [`document\pdf\ttfGetCapHeight`](../../docs/core_catalog/bindings/document.lm2#L102438)

  **Форма вызова [`ttfGetCapHeight`](../../docs/core_catalog/bindings/document.lm2#L102438):**

  ```lm2
  document\pdf\pdfio\ttfGetCapHeight(input_font)
  ```

  **Реализация C:** [ttf.c:493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-493)

  Источник: [ttf.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-89) · [Адаптер LMX: document.lm2:102428](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102428)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_758866442027eea6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: ttf.h:89 (pdfio: ttfGetCapHeight)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-89) · [Адаптер LMX: document.lm2:102428](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102428)

- [`document\pdf\ttfGetWidth`](../../docs/core_catalog/bindings/document.lm2#L101870)

  **Форма вызова [`ttfGetWidth`](../../docs/core_catalog/bindings/document.lm2#L101870):**

  ```lm2
  document\pdf\pdfio\ttfGetWidth(input_font input_ch)
  ```

  **Реализация C:** [ttf.c:761](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-761)

  Источник: [ttf.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-102) · [Адаптер LMX: document.lm2:101863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101863) · [ttf.c:762](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-762)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_50a773a03e338300).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: ttf.h:102 (pdfio: ttfGetWidth)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-102) · [Адаптер LMX: document.lm2:101863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101863)

- [`document\pdf\ttfGetXHeight`](../../docs/core_catalog/bindings/document.lm2#L102458)

  **Форма вызова [`ttfGetXHeight`](../../docs/core_catalog/bindings/document.lm2#L102458):**

  ```lm2
  document\pdf\pdfio\ttfGetXHeight(input_font)
  ```

  **Реализация C:** [ttf.c:785](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-785)

  Источник: [ttf.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-104) · [Адаптер LMX: document.lm2:102428](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102428)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_46f241ec40a24c41).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: ttf.h:104 (pdfio: ttfGetXHeight)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-104) · [Адаптер LMX: document.lm2:102428](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102428)

<a id="example-capi_69504dbf1022ce9e"></a>
### Пример на LMX · `pdf_width`

Создадим документ PDF шириной 300 и высотой 200 пунктов. По краям страницы оставим поля по 20 пунктов.

```lm2
TextWidth:
    const: @document\pdf\pdfgen\struct_pdf_doc: page
    return: float
    run:
        float: width := document\pdf\pdfgen\pdf_width(page)
        return: width - 40.0
```

После вычета обоих полей ширина текста равна 260 пунктам. Размер можно узнать ещё до сохранения файла.

[`pdf_width`](../../docs/core_catalog/bindings/help/documents_pdfgen.ru.md#method-capi_69504dbf1022ce9e) · [Исходные данные](../../docs/core_catalog/bindings/documents_pdfgen.help.lm2#L47) · [Проверка вызова](../../docs/core_catalog/bindings/documents_pdfgen.help.lm2#L60)

**Практические примеры**

- [Собрать страницу PDF с текстом](../../docs/core_catalog/bindings/help/documents_pdfgen.ru.md#scenario-more_data_pdfgen_page)

<a id="example-capi_98004f45defe6c26"></a>
### Пример на LMX · `pdfioArrayGetSize`

В открытом PDF создадим массив и добавим в него числа 1 и 2 через `pdfioArrayAppendNumber`. Узнаем, сколько элементов можно прочитать.

```lm2
PdfArraySize:
    @document\pdf\pdfio\pdfio_array_t: numbers
    return: size_t
    run:
        return: document\pdf\pdfio\pdfioArrayGetSize(numbers)
```

Размер равен 2. При нумерации с нуля последний элемент имеет индекс 1.

[`pdfioArrayGetSize`](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_98004f45defe6c26) · [Исходные данные](../../docs/core_catalog/bindings/pdf_extra_pdfio.help.lm2#L48) · [Проверка вызова](../../docs/core_catalog/bindings/pdf_extra_pdfio.help.lm2#L61)

**Практические примеры**

- [Сохранить PDF и прочитать его метаданные](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#scenario-more_data_pdfio_metadata)

<a id="purpose-text"></a>
## Текст и шрифты

Для текста выбирают шрифт, размер и параметры размещения, затем записывают строки. Измерение ширины помогает выравниванию и переносу; кодировка строки определяется выбранным текстовым интерфейсом.

| Аргументы | Назначение и использование |
| --- | --- |
| `st`, `pdf`, `font`, `dict`, `page`, `a`, `obj` | Документ, страница, PDF-объект, словарь/массив, поток содержимого или шрифт. Эти объекты создаются в контексте соответствующего документа. |
| `tx`, `ty`, `xoff`, `yoff`, `height` | Координаты и размеры в пространстве страницы PDF. Display_width/display_height задают размер размещения изображения отдельно от его пиксельных размеров. |
| `unicode`, `font`, `s`, `size`, `name`, `text`, `spacing`, `font_name` | Шрифт, текст, размер и параметры расположения. Wrap_width ограничивает перенос, align выбирает выравнивание, text_width принимает рассчитанную ширину. |

- [`document\pdf\pdf_add_text`](../../docs/core_catalog/bindings/document.lm2#L99535)

  Добавьте текстовую string в документ

  **Результат:** 0 в случае успеха, < 0 в случае неудачи.

  **Форма вызова [`pdf_add_text`](../../docs/core_catalog/bindings/document.lm2#L99535):**

  ```lm2
  document\pdf\pdfgen\pdf_add_text(input_pdf input_page input_text input_size input_xoff input_yoff input_colour)
  ```

  **Реализация C:** [pdfgen.c:1338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-1338)

  Источник: [pdfgen.h:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-285) · [Адаптер LMX: document.lm2:99516](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99516) · [pdfgen.h:296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-296) · [Адаптер LMX: document.lm2:99516](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99516)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_pdfgen.ru.md#method-capi_030ad8ee2780a076).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Типографика](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfgen.h:296 (pdfgen: pdf_add_text)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-296) · [Адаптер LMX: document.lm2:99516](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99516)

- [`document\pdf\pdf_add_text_wrap`](../../docs/core_catalog/bindings/document.lm2#L99511)

  Добавьте в документ текстовую string, перенеся ее, если она слишком длинная.

  **Результат:** < 0 в случае неудачи, >= 0 в случае успеха.

  **Форма вызова [`pdf_add_text_wrap`](../../docs/core_catalog/bindings/document.lm2#L99511):**

  ```lm2
  document\pdf\pdfgen\pdf_add_text_wrap(input_pdf input_page input_text input_size input_xoff input_yoff input_colour input_wrap_width input_align input_height)
  ```

  **Реализация C:** [pdfgen.c:1675](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-1675)

  Источник: [pdfgen.h:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-300) · [Адаптер LMX: document.lm2:99486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99486) · [pdfgen.h:315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-315) · [Адаптер LMX: document.lm2:99486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99486)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_pdfgen.ru.md#method-capi_8fc3a9675c1fc27c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Типографика](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfgen.h:315 (pdfgen: pdf_add_text_wrap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-315) · [Адаптер LMX: document.lm2:99486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99486)

- [`document\pdf\pdf_get_font_text_width`](../../docs/core_catalog/bindings/document.lm2#L99467)

  Вычислить ширину заданной string в текущем шрифте

  **Результат:** < 0 в случае неудачи, 0 в случае успеха.

  **Форма вызова [`pdf_get_font_text_width`](../../docs/core_catalog/bindings/document.lm2#L99467):**

  ```lm2
  document\pdf\pdfgen\pdf_get_font_text_width(input_pdf input_font_name input_text input_size input_text_width)
  ```

  **Реализация C:** [pdfgen.c:1654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-1654)

  Источник: [pdfgen.h:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-220) · [Адаптер LMX: document.lm2:99450](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99450) · [pdfgen.h:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-234) · [Адаптер LMX: document.lm2:99450](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99450)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_pdfgen.ru.md#method-capi_c6041e80ea268b49).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Типографика](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfgen.h:234 (pdfgen: pdf_get_font_text_width)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-234) · [Адаптер LMX: document.lm2:99450](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99450)

- [`document\pdf\pdf_set_font`](../../docs/core_catalog/bindings/document.lm2#L99445)

  Устанавливает шрифт, используемый для текстовых object. Значением по умолчанию является Times-Roman, если эта function не вызывается. Примечание. Выбор шрифта должен быть выполнен до вывода текста и останется до тех пор, пока pdf_set_font не будет вызван снова.

  **Результат:** < 0 в случае неудачи, 0 в случае успеха.

  **Форма вызова [`pdf_set_font`](../../docs/core_catalog/bindings/document.lm2#L99445):**

  ```lm2
  document\pdf\pdfgen\pdf_set_font(input_pdf input_font)
  ```

  **Реализация C:** [pdfgen.c:789](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-789)

  Источник: [pdfgen.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-205) · [Адаптер LMX: document.lm2:99433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99433) · [pdfgen.h:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-218) · [Адаптер LMX: document.lm2:99433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99433)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_pdfgen.ru.md#method-capi_5281e01e5fb4f699).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Типографика](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfgen.h:218 (pdfgen: pdf_set_font)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-218) · [Адаптер LMX: document.lm2:99433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99433)

- [`document\pdf\pdfioArrayAppendString`](../../docs/core_catalog/bindings/document.lm2#L100198)

  **Форма вызова [`pdfioArrayAppendString`](../../docs/core_catalog/bindings/document.lm2#L100198):**

  ```lm2
  document\pdf\pdfio\pdfioArrayAppendString(input_a input_value)
  ```

  **Реализация C:** [pdfio-array.c:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-232)

  Источник: [pdfio.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-140) · [Адаптер LMX: document.lm2:100185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100185) · [pdfio-array.c:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-233)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_d88155222432ef01).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:140 (pdfio: pdfioArrayAppendString)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-140) · [Адаптер LMX: document.lm2:100185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100185)

- [`document\pdf\pdfioArrayGetString`](../../docs/core_catalog/bindings/document.lm2#L100289)

  **Форма вызова [`pdfioArrayGetString`](../../docs/core_catalog/bindings/document.lm2#L100289):**

  ```lm2
  document\pdf\pdfio\pdfioArrayGetString(input_a input_n)
  ```

  **Реализация C:** [pdfio-array.c:580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-580)

  Источник: [pdfio.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-152) · [Адаптер LMX: document.lm2:100276](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100276) · [pdfio-array.c:580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-580)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_ad8f8df992374a2f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:152 (pdfio: pdfioArrayGetString)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-152) · [Адаптер LMX: document.lm2:100276](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100276)

- [`document\pdf\pdfioContentSetTextCharacterSpacing`](../../docs/core_catalog/bindings/document.lm2#L101422)

  **Форма вызова [`pdfioContentSetTextCharacterSpacing`](../../docs/core_catalog/bindings/document.lm2#L101422):**

  ```lm2
  document\pdf\pdfio\pdfioContentSetTextCharacterSpacing(input_st input_spacing)
  ```

  **Реализация C:** [pdfio-content.c:1066](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1066)

  Источник: [pdfio-content.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-110) · [Адаптер LMX: document.lm2:101415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101415) · [pdfio-content.c:1068](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1068)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_6401884f7c91839b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Типографика](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:110 (pdfio: pdfioContentSetTextCharacterSpacing)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-110) · [Адаптер LMX: document.lm2:101415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101415)

- [`document\pdf\pdfioContentSetTextFont`](../../docs/core_catalog/bindings/document.lm2#L101266)

  **Форма вызова [`pdfioContentSetTextFont`](../../docs/core_catalog/bindings/document.lm2#L101266):**

  ```lm2
  document\pdf\pdfio\pdfioContentSetTextFont(input_st input_name input_size)
  ```

  **Реализация C:** [pdfio-content.c:1079](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1079)

  Источник: [pdfio-content.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-111) · [Адаптер LMX: document.lm2:101257](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101257) · [pdfio-content.c:1081](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1081)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_03b7d4f811c0fc36).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Типографика](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:111 (pdfio: pdfioContentSetTextFont)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-111) · [Адаптер LMX: document.lm2:101257](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101257)

- [`document\pdf\pdfioContentSetTextLeading`](../../docs/core_catalog/bindings/document.lm2#L101378)

  **Форма вызова [`pdfioContentSetTextLeading`](../../docs/core_catalog/bindings/document.lm2#L101378):**

  ```lm2
  document\pdf\pdfio\pdfioContentSetTextLeading(input_st input_leading)
  ```

  **Реализация C:** [pdfio-content.c:1093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1093)

  Источник: [pdfio-content.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-112) · [Адаптер LMX: document.lm2:101371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101371) · [pdfio-content.c:1095](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1095)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_29f7c0baad9d8d47).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Типографика](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:112 (pdfio: pdfioContentSetTextLeading)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-112) · [Адаптер LMX: document.lm2:101371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101371)

- [`document\pdf\pdfioContentSetTextMatrix`](../../docs/core_catalog/bindings/document.lm2#L101783)

  **Форма вызова [`pdfioContentSetTextMatrix`](../../docs/core_catalog/bindings/document.lm2#L101783):**

  ```lm2
  document\pdf\pdfio\pdfioContentSetTextMatrix(input_st input_m)
  ```

  **Реализация C:** [pdfio-content.c:1106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1106)

  Источник: [pdfio-content.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-113) · [Адаптер LMX: document.lm2:101770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101770) · [pdfio-content.c:1108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1108)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_4da7e77588c4850a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Типографика](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:113 (pdfio: pdfioContentSetTextMatrix)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-113) · [Адаптер LMX: document.lm2:101770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101770)

- [`document\pdf\pdfioContentSetTextRenderingMode`](../../docs/core_catalog/bindings/document.lm2#L101795)

  **Форма вызова [`pdfioContentSetTextRenderingMode`](../../docs/core_catalog/bindings/document.lm2#L101795):**

  ```lm2
  document\pdf\pdfio\pdfioContentSetTextRenderingMode(input_st input_mode)
  ```

  **Реализация C:** [pdfio-content.c:1119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1119)

  Источник: [pdfio-content.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-114) · [Адаптер LMX: document.lm2:101788](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101788) · [pdfio-content.c:1121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1121)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_3f51cac8b6bee61d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Типографика](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:114 (pdfio: pdfioContentSetTextRenderingMode)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-114) · [Адаптер LMX: document.lm2:101788](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101788)

- [`document\pdf\pdfioContentSetTextRise`](../../docs/core_catalog/bindings/document.lm2#L101411)

  **Форма вызова [`pdfioContentSetTextRise`](../../docs/core_catalog/bindings/document.lm2#L101411):**

  ```lm2
  document\pdf\pdfio\pdfioContentSetTextRise(input_st input_rise)
  ```

  **Реализация C:** [pdfio-content.c:1132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1132)

  Источник: [pdfio-content.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-115) · [Адаптер LMX: document.lm2:101404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101404) · [pdfio-content.c:1134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1134)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_50dd6ba19cf64f1c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Типографика](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:115 (pdfio: pdfioContentSetTextRise)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-115) · [Адаптер LMX: document.lm2:101404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101404)

- [`document\pdf\pdfioContentSetTextWordSpacing`](../../docs/core_catalog/bindings/document.lm2#L101428)

  **Форма вызова [`pdfioContentSetTextWordSpacing`](../../docs/core_catalog/bindings/document.lm2#L101428):**

  ```lm2
  document\pdf\pdfio\pdfioContentSetTextWordSpacing(input_st input_spacing)
  ```

  **Реализация C:** [pdfio-content.c:1145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1145)

  Источник: [pdfio-content.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-116) · [Адаптер LMX: document.lm2:101415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101415) · [pdfio-content.c:1147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1147)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_27099eb5337c6964).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Типографика](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:116 (pdfio: pdfioContentSetTextWordSpacing)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-116) · [Адаптер LMX: document.lm2:101415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101415)

- [`document\pdf\pdfioContentSetTextXScaling`](../../docs/core_catalog/bindings/document.lm2#L101400)

  **Форма вызова [`pdfioContentSetTextXScaling`](../../docs/core_catalog/bindings/document.lm2#L101400):**

  ```lm2
  document\pdf\pdfio\pdfioContentSetTextXScaling(input_st input_percent)
  ```

  **Реализация C:** [pdfio-content.c:1158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1158)

  Источник: [pdfio-content.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-117) · [Адаптер LMX: document.lm2:101393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101393) · [pdfio-content.c:1160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1160)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_2ba44347923507e0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Типографика](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:117 (pdfio: pdfioContentSetTextXScaling)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-117) · [Адаптер LMX: document.lm2:101393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101393)

- [`document\pdf\pdfioContentTextBegin`](../../docs/core_catalog/bindings/document.lm2#L102370)

  **Форма вызова [`pdfioContentTextBegin`](../../docs/core_catalog/bindings/document.lm2#L102370):**

  ```lm2
  document\pdf\pdfio\pdfioContentTextBegin(input_st)
  ```

  **Реализация C:** [pdfio-content.c:1182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1182)

  Источник: [pdfio-content.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-119) · [Адаптер LMX: document.lm2:102335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102335) · [pdfio-content.c:1183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1183)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_bd3e56e483ff65c1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Типографика](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:119 (pdfio: pdfioContentTextBegin)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-119) · [Адаптер LMX: document.lm2:102335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102335)

- [`document\pdf\pdfioContentTextEnd`](../../docs/core_catalog/bindings/document.lm2#L102375)

  **Форма вызова [`pdfioContentTextEnd`](../../docs/core_catalog/bindings/document.lm2#L102375):**

  ```lm2
  document\pdf\pdfio\pdfioContentTextEnd(input_st)
  ```

  **Реализация C:** [pdfio-content.c:1194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1194)

  Источник: [pdfio-content.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-120) · [Адаптер LMX: document.lm2:102335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102335)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_08756c8eda5dfd77).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Типографика](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:120 (pdfio: pdfioContentTextEnd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-120) · [Адаптер LMX: document.lm2:102335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102335)

- [`document\pdf\pdfioContentTextMeasure`](../../docs/core_catalog/bindings/document.lm2#L101185)

  **Форма вызова [`pdfioContentTextMeasure`](../../docs/core_catalog/bindings/document.lm2#L101185):**

  ```lm2
  document\pdf\pdfio\pdfioContentTextMeasure(input_font input_s input_size)
  ```

  **Реализация C:** [pdfio-content.c:1211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1211)

  Источник: [pdfio-content.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-121) · [Адаптер LMX: document.lm2:101176](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101176) · [pdfio-content.c:1212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1212)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_7c49212f4010fba2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Типографика](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:121 (pdfio: pdfioContentTextMeasure)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-121) · [Адаптер LMX: document.lm2:101176](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101176)

- [`document\pdf\pdfioContentTextMoveLine`](../../docs/core_catalog/bindings/document.lm2#L101473)

  **Форма вызова [`pdfioContentTextMoveLine`](../../docs/core_catalog/bindings/document.lm2#L101473):**

  ```lm2
  document\pdf\pdfio\pdfioContentTextMoveLine(input_st input_tx input_ty)
  ```

  **Реализация C:** [pdfio-content.c:1339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1339)

  Источник: [pdfio-content.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-122) · [Адаптер LMX: document.lm2:101457](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101457) · [pdfio-content.c:1340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1340)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_2a9729c147729077).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Типографика](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:122 (pdfio: pdfioContentTextMoveLine)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-122) · [Адаптер LMX: document.lm2:101457](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101457)

- [`document\pdf\pdfioContentTextMoveTo`](../../docs/core_catalog/bindings/document.lm2#L101480)

  **Форма вызова [`pdfioContentTextMoveTo`](../../docs/core_catalog/bindings/document.lm2#L101480):**

  ```lm2
  document\pdf\pdfio\pdfioContentTextMoveTo(input_st input_tx input_ty)
  ```

  **Реализация C:** [pdfio-content.c:1353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1353)

  Источник: [pdfio-content.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-123) · [Адаптер LMX: document.lm2:101457](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101457) · [pdfio-content.c:1354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1354)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_103b6013ebcf958c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Типографика](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:123 (pdfio: pdfioContentTextMoveTo)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-123) · [Адаптер LMX: document.lm2:101457](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101457)

- [`document\pdf\pdfioContentTextNewLine`](../../docs/core_catalog/bindings/document.lm2#L102380)

  **Форма вызова [`pdfioContentTextNewLine`](../../docs/core_catalog/bindings/document.lm2#L102380):**

  ```lm2
  document\pdf\pdfio\pdfioContentTextNewLine(input_st)
  ```

  **Реализация C:** [pdfio-content.c:1369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1369)

  Источник: [pdfio-content.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-124) · [Адаптер LMX: document.lm2:102335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102335) · [pdfio-content.c:1370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1370)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_24b7490dcaf81833).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Типографика](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:124 (pdfio: pdfioContentTextNewLine)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-124) · [Адаптер LMX: document.lm2:102335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102335)

- [`document\pdf\pdfioContentTextNewLineShow`](../../docs/core_catalog/bindings/document.lm2#L101673)

  **Форма вызова [`pdfioContentTextNewLineShow`](../../docs/core_catalog/bindings/document.lm2#L101673):**

  ```lm2
  document\pdf\pdfio\pdfioContentTextNewLineShow(input_st input_ws input_cs input_unicode input_s)
  ```

  **Реализация C:** [pdfio-content.c:1402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1402)

  Источник: [pdfio-content.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-125) · [Адаптер LMX: document.lm2:101660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101660) · [pdfio-content.c:1405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1405)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_239f77af6a6b69bf).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Типографика](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:125 (pdfio: pdfioContentTextNewLineShow)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-125) · [Адаптер LMX: document.lm2:101660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101660)

- [`document\pdf\pdfioContentTextNewLineShowf`](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_5b95c2427c2d51dc)

  **Форма вызова `pdfioContentTextNewLineShowf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [pdfio-content.c:1452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1452)

  Источник: [pdfio-content.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-126) · [Описание LMX: pdf_extra_pdfio.lmx:136](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fpdf_extra_pdfio.lmx&lang=ru#line-136) · [pdfio-content.c:1455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1455)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_5b95c2427c2d51dc).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Типографика](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:126 (pdfio: pdfioContentTextNewLineShowf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-126) · [Описание LMX: pdf_extra_pdfio.lmx:136](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fpdf_extra_pdfio.lmx&lang=ru#line-136)

- [`document\pdf\pdfioContentTextNextLine`](../../docs/core_catalog/bindings/document.lm2#L102385)

  **Форма вызова [`pdfioContentTextNextLine`](../../docs/core_catalog/bindings/document.lm2#L102385):**

  ```lm2
  document\pdf\pdfio\pdfioContentTextNextLine(input_st)
  ```

  **Реализация C:** [pdfio-content.c:1383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1383)

  Источник: [pdfio-content.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-127) · [Адаптер LMX: document.lm2:102335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102335) · [pdfio-content.c:1384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1384)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_75cd13b37193d279).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Типографика](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:127 (pdfio: pdfioContentTextNextLine)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-127) · [Адаптер LMX: document.lm2:102335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102335)

- [`document\pdf\pdfioContentTextShow`](../../docs/core_catalog/bindings/document.lm2#L101723)

  **Форма вызова [`pdfioContentTextShow`](../../docs/core_catalog/bindings/document.lm2#L101723):**

  ```lm2
  document\pdf\pdfio\pdfioContentTextShow(input_st input_unicode input_s)
  ```

  **Реализация C:** [pdfio-content.c:1483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1483)

  Источник: [pdfio-content.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-128) · [Адаптер LMX: document.lm2:101714](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101714) · [pdfio-content.c:1486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1486)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_56b6686b30dd04be).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Типографика](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:128 (pdfio: pdfioContentTextShow)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-128) · [Адаптер LMX: document.lm2:101714](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101714)

- [`document\pdf\pdfioContentTextShowJustified`](../../docs/core_catalog/bindings/document.lm2#L101741)

  **Форма вызова [`pdfioContentTextShowJustified`](../../docs/core_catalog/bindings/document.lm2#L101741):**

  ```lm2
  document\pdf\pdfio\pdfioContentTextShowJustified(input_st input_unicode input_num_fragments input_offsets input_fragments)
  ```

  **Реализация C:** [pdfio-content.c:1549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1549)

  Источник: [pdfio-content.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-130) · [Адаптер LMX: document.lm2:101728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101728) · [pdfio-content.c:1554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1554)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_55c177b6b7717180).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Типографика](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:130 (pdfio: pdfioContentTextShowJustified)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-130) · [Адаптер LMX: document.lm2:101728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101728)

- [`document\pdf\pdfioContentTextShowf`](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_65eedb18d8721ca4)

  **Форма вызова `pdfioContentTextShowf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [pdfio-content.c:1512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1512)

  Источник: [pdfio-content.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-129) · [Описание LMX: pdf_extra_pdfio.lmx:140](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fpdf_extra_pdfio.lmx&lang=ru#line-140) · [pdfio-content.c:1515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1515)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_65eedb18d8721ca4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Типографика](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:129 (pdfio: pdfioContentTextShowf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-129) · [Описание LMX: pdf_extra_pdfio.lmx:140](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fpdf_extra_pdfio.lmx&lang=ru#line-140)

- [`document\pdf\pdfioDictGetString`](../../docs/core_catalog/bindings/document.lm2#L100416)

  **Форма вызова [`pdfioDictGetString`](../../docs/core_catalog/bindings/document.lm2#L100416):**

  ```lm2
  document\pdf\pdfio\pdfioDictGetString(input_dict input_key)
  ```

  **Реализация C:** [pdfio-dict.c:523](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-523)

  Источник: [pdfio.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-170) · [Адаптер LMX: document.lm2:100403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100403) · [pdfio-dict.c:523](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-523)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_450b4d135b979dfd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:170 (pdfio: pdfioDictGetString)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-170) · [Адаптер LMX: document.lm2:100403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100403)

- [`document\pdf\pdfioDictSetString`](../../docs/core_catalog/bindings/document.lm2#L100515)

  **Форма вызова [`pdfioDictSetString`](../../docs/core_catalog/bindings/document.lm2#L100515):**

  ```lm2
  document\pdf\pdfio\pdfioDictSetString(input_dict input_key input_value)
  ```

  **Реализация C:** [pdfio-dict.c:1002](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-1002)

  Источник: [pdfio.h:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-183) · [Адаптер LMX: document.lm2:100499](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100499) · [pdfio-dict.c:1002](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-1002)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_0ca0e8a64b666478).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:183 (pdfio: pdfioDictSetString)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-183) · [Адаптер LMX: document.lm2:100499](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100499)

- [`document\pdf\pdfioDictSetStringf`](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_7ded590aebc08b0b)

  **Форма вызова `pdfioDictSetStringf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [pdfio-dict.c:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-1026)

  Источник: [pdfio.h:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-184) · [Описание LMX: pdf_extra_pdfio.lmx:169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fpdf_extra_pdfio.lmx&lang=ru#line-169) · [pdfio-dict.c:1027](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-1027)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_7ded590aebc08b0b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:184 (pdfio: pdfioDictSetStringf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-184) · [Описание LMX: pdf_extra_pdfio.lmx:169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fpdf_extra_pdfio.lmx&lang=ru#line-169)

- [`document\pdf\pdfioFileCreateFontObjFromBase`](../../docs/core_catalog/bindings/document.lm2#L100727)

  **Форма вызова [`pdfioFileCreateFontObjFromBase`](../../docs/core_catalog/bindings/document.lm2#L100727):**

  ```lm2
  document\pdf\pdfio\pdfioFileCreateFontObjFromBase(input_pdf input_name)
  ```

  **Реализация C:** [pdfio-content.c:1708](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1708)

  Источник: [pdfio-content.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-134) · [Адаптер LMX: document.lm2:100720](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100720) · [pdfio-content.c:1710](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1710)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_8970ad8773ffa630).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Типографика](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:134 (pdfio: pdfioFileCreateFontObjFromBase)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-134) · [Адаптер LMX: document.lm2:100720](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100720)

- [`document\pdf\pdfioFileCreateFontObjFromData`](../../docs/core_catalog/bindings/document.lm2#L100914)

  **Форма вызова [`pdfioFileCreateFontObjFromData`](../../docs/core_catalog/bindings/document.lm2#L100914):**

  ```lm2
  document\pdf\pdfio\pdfioFileCreateFontObjFromData(input_pdf input_data input_datasize input_unicode)
  ```

  **Реализация C:** [pdfio-content.c:1768](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1768)

  Источник: [pdfio-content.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-135) · [Адаптер LMX: document.lm2:100903](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100903) · [pdfio-content.c:1770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1770)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_62d9dbc86026d62f).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Типографика](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:135 (pdfio: pdfioFileCreateFontObjFromData)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-135) · [Адаптер LMX: document.lm2:100903](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100903)

- [`document\pdf\pdfioFileCreateFontObjFromFile`](../../docs/core_catalog/bindings/document.lm2#L100844)

  **Форма вызова [`pdfioFileCreateFontObjFromFile`](../../docs/core_catalog/bindings/document.lm2#L100844):**

  ```lm2
  document\pdf\pdfio\pdfioFileCreateFontObjFromFile(input_pdf input_filename input_unicode)
  ```

  **Реализация C:** [pdfio-content.c:1843](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1843)

  Источник: [pdfio-content.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-136) · [Адаптер LMX: document.lm2:100835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100835) · [pdfio-content.c:1845](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1845)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_541b7818418f4d20).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Типографика](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:136 (pdfio: pdfioFileCreateFontObjFromFile)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-136) · [Адаптер LMX: document.lm2:100835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100835)

- [`document\pdf\pdfioFileCreateStringObj`](../../docs/core_catalog/bindings/document.lm2#L100755)

  **Форма вызова [`pdfioFileCreateStringObj`](../../docs/core_catalog/bindings/document.lm2#L100755):**

  ```lm2
  document\pdf\pdfio\pdfioFileCreateStringObj(input_pdf input_s)
  ```

  **Реализация C:** [pdfio-file.c:592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-592)

  Источник: [pdfio.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-195) · [Адаптер LMX: document.lm2:100748](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100748) · [pdfio-file.c:593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-593)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_abf103b33629f376).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:195 (pdfio: pdfioFileCreateStringObj)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-195) · [Адаптер LMX: document.lm2:100748](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100748)

- [`document\pdf\pdfioPageDictAddFont`](../../docs/core_catalog/bindings/document.lm2#L100628)

  **Форма вызова [`pdfioPageDictAddFont`](../../docs/core_catalog/bindings/document.lm2#L100628):**

  ```lm2
  document\pdf\pdfio\pdfioPageDictAddFont(input_dict input_name input_obj)
  ```

  **Реализация C:** [pdfio-content.c:2379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-2379)

  Источник: [pdfio-content.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-149) · [Адаптер LMX: document.lm2:100619](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100619) · [pdfio-content.c:2380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-2380)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_594e29f8a624b1d9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Типографика](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:149 (pdfio: pdfioPageDictAddFont)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-149) · [Адаптер LMX: document.lm2:100619](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100619)

- [`document\pdf\pdfioStreamPutChar`](../../docs/core_catalog/bindings/document.lm2#L101685)

  **Форма вызова [`pdfioStreamPutChar`](../../docs/core_catalog/bindings/document.lm2#L101685):**

  ```lm2
  document\pdf\pdfio\pdfioStreamPutChar(input_st input_ch)
  ```

  **Реализация C:** [pdfio-stream.c:740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=ru#line-740)

  Источник: [pdfio.h:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-249) · [Адаптер LMX: document.lm2:101678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101678) · [pdfio-stream.c:741](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=ru#line-741)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_9577cb75de8d6e2a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:249 (pdfio: pdfioStreamPutChar)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-249) · [Адаптер LMX: document.lm2:101678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101678)

- [`document\pdf\pdfioStringCreate`](../../docs/core_catalog/bindings/document.lm2#L100744)

  **Форма вызова [`pdfioStringCreate`](../../docs/core_catalog/bindings/document.lm2#L100744):**

  ```lm2
  document\pdf\pdfio\pdfioStringCreate(input_pdf input_s)
  ```

  **Реализация C:** [pdfio-string.c:717](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-string.c&lang=ru#line-717)

  Источник: [pdfio.h:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-254) · [Адаптер LMX: document.lm2:100737](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100737) · [pdfio-string.c:718](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-string.c&lang=ru#line-718)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_8f39231666704616).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:254 (pdfio: pdfioStringCreate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-254) · [Адаптер LMX: document.lm2:100737](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100737)

- [`document\pdf\pdfioStringCreatef`](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_c9bc6f4ed40c468d)

  **Форма вызова `pdfioStringCreatef`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [pdfio-string.c:793](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-string.c&lang=ru#line-793)

  Источник: [pdfio.h:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-255) · [Описание LMX: pdf_extra_pdfio.lmx:248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fpdf_extra_pdfio.lmx&lang=ru#line-248) · [pdfio-string.c:795](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-string.c&lang=ru#line-795)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_c9bc6f4ed40c468d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:255 (pdfio: pdfioStringCreatef)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-255) · [Описание LMX: pdf_extra_pdfio.lmx:248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fpdf_extra_pdfio.lmx&lang=ru#line-248)

- [`document\pdf\ttfGetMaxChar`](../../docs/core_catalog/bindings/document.lm2#L102448)

  **Форма вызова [`ttfGetMaxChar`](../../docs/core_catalog/bindings/document.lm2#L102448):**

  ```lm2
  document\pdf\pdfio\ttfGetMaxChar(input_font)
  ```

  **Реализация C:** [ttf.c:672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-672)

  Источник: [ttf.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-95) · [Адаптер LMX: document.lm2:102428](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102428)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_c1df1181096df88e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: ttf.h:95 (pdfio: ttfGetMaxChar)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-95) · [Адаптер LMX: document.lm2:102428](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102428)

- [`document\pdf\ttfGetMinChar`](../../docs/core_catalog/bindings/document.lm2#L102453)

  **Форма вызова [`ttfGetMinChar`](../../docs/core_catalog/bindings/document.lm2#L102453):**

  ```lm2
  document\pdf\pdfio\ttfGetMinChar(input_font)
  ```

  **Реализация C:** [ttf.c:683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-683)

  Источник: [ttf.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-96) · [Адаптер LMX: document.lm2:102428](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102428)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_80748c972ef52cd0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: ttf.h:96 (pdfio: ttfGetMinChar)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-96) · [Адаптер LMX: document.lm2:102428](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102428)

- [`document\pdf\ttfGetNumFonts`](../../docs/core_catalog/bindings/document.lm2#L102476)

  **Форма вызова [`ttfGetNumFonts`](../../docs/core_catalog/bindings/document.lm2#L102476):**

  ```lm2
  document\pdf\pdfio\ttfGetNumFonts(input_font)
  ```

  <a id="worked-capi_2dc6f4ffcce21db2"></a>
  **Пример на LMX · `ttfGetNumFonts`**

  Сравним результат `ttfGetNumFonts` с порогом 16, включая саму границу.

  ```lm2
  size_t: measured := document\pdf\pdfio\ttfGetNumFonts(font)
  int: atLeast16 := measured >= 16
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  **Реализация C:** [ttf.c:694](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-694)

  Источник: [ttf.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-97) · [Адаптер LMX: document.lm2:102471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102471)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_2dc6f4ffcce21db2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Типографика](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: ttf.h:97 (pdfio: ttfGetNumFonts)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-97) · [Адаптер LMX: document.lm2:102471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102471)

<a id="purpose-drawing"></a>
## Графика и цвета

Контур строят из отрезков и кривых, затем обводят или заполняют. Цвет, толщина линии, преобразование координат и clipping задают состояние рисования.

| Аргументы | Назначение и использование |
| --- | --- |
| `st`, `pdf`, `page`, `dict` | Документ, страница, PDF-объект, словарь/массив, поток содержимого или шрифт. Эти объекты создаются в контексте соответствующего документа. |
| `y`, `x`, `width`, `height`, `x1`, `y1`, `x2`, `y2` | Координаты и размеры в пространстве страницы PDF. Display_width/display_height задают размер размещения изображения отдельно от его пиксельных размеров. |
| `colour`, `border_width`, `even_odd`, `fill_colour`, `m`, `stroke_colour`, `stroke_width`, `radius` | Цвета обводки/заливки, толщина и геометрия контура. Матрица/масштабы меняют координаты, even_odd выбирает правило заливки. |
| `g`, `r`, `b`, `num_colors`, `name`, `c`, `m`, `k` | Компоненты RGB/CMYK, параметры цветового пространства или массив команд рисования с числом операций. |

- [`document\pdf\pdf_add_barcode`](../../docs/core_catalog/bindings/document.lm2#L99898)

  Добавьте штрих-код в документ

  **Результат:** < 0 в случае неудачи, >= 0 в случае успеха.

  **Форма вызова [`pdf_add_barcode`](../../docs/core_catalog/bindings/document.lm2#L99898):**

  ```lm2
  document\pdf\pdfgen\pdf_add_barcode(input_pdf input_page input_code input_x input_y input_width input_height input_string input_colour)
  ```

  **Реализация C:** [pdfgen.c:2237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-2237)

  Источник: [pdfgen.h:507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-507) · [Адаптер LMX: document.lm2:99875](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99875) · [pdfgen.h:520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-520) · [Адаптер LMX: document.lm2:99875](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99875)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_pdfgen.ru.md#method-capi_2c32cb1db1b808a6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfgen.h:520 (pdfgen: pdf_add_barcode)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-520) · [Адаптер LMX: document.lm2:99875](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99875)

- [`document\pdf\pdf_add_circle`](../../docs/core_catalog/bindings/document.lm2#L99851)

  Добавьте круг в документ

  **Результат:** 0 в случае успеха, < 0 в случае неудачи.

  **Форма вызова [`pdf_add_circle`](../../docs/core_catalog/bindings/document.lm2#L99851):**

  ```lm2
  document\pdf\pdfgen\pdf_add_circle(input_pdf input_page input_x input_y input_radius input_width input_colour input_fill_colour)
  ```

  **Реализация C:** [pdfgen.c:1948](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-1948)

  Источник: [pdfgen.h:408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-408) · [Адаптер LMX: document.lm2:99830](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99830) · [pdfgen.h:420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-420) · [Адаптер LMX: document.lm2:99830](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99830)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_pdfgen.ru.md#method-capi_b30090617c8d9753).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfgen.h:420 (pdfgen: pdf_add_circle)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-420) · [Адаптер LMX: document.lm2:99830](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99830)

- [`document\pdf\pdf_add_custom_path`](../../docs/core_catalog/bindings/document.lm2#L99922)

  Добавьте собственный путь к документу

  **Результат:** 0 в случае успеха, < 0 в случае неудачи.

  **Форма вызова [`pdf_add_custom_path`](../../docs/core_catalog/bindings/document.lm2#L99922):**

  ```lm2
  document\pdf\pdfgen\pdf_add_custom_path(input_pdf input_page input_operations input_operation_count input_stroke_width input_stroke_colour input_fill_colour)
  ```

  **Реализация C:** [pdfgen.c:1840](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-1840)

  Источник: [pdfgen.h:375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-375) · [Адаптер LMX: document.lm2:99903](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99903) · [pdfgen.h:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-386) · [Адаптер LMX: document.lm2:99903](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99903)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_pdfgen.ru.md#method-capi_ca42ffc3b9d6c9a9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfgen.h:386 (pdfgen: pdf_add_custom_path)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-386) · [Адаптер LMX: document.lm2:99903](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99903)

- [`document\pdf\pdf_add_filled_polygon`](../../docs/core_catalog/bindings/document.lm2#L99559)

  Добавьте в документ заполненный многоугольник

  **Результат:** 0 в случае успеха, < 0 в случае неудачи.

  **Форма вызова [`pdf_add_filled_polygon`](../../docs/core_catalog/bindings/document.lm2#L99559):**

  ```lm2
  document\pdf\pdfgen\pdf_add_filled_polygon(input_pdf input_page input_x input_y input_count input_border_width input_colour)
  ```

  **Реализация C:** [pdfgen.c:2013](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-2013)

  Источник: [pdfgen.h:471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-471) · [Адаптер LMX: document.lm2:99540](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99540) · [pdfgen.h:482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-482) · [Адаптер LMX: document.lm2:99540](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99540)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_pdfgen.ru.md#method-capi_75e90b0934ed70ed).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfgen.h:482 (pdfgen: pdf_add_filled_polygon)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-482) · [Адаптер LMX: document.lm2:99540](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99540)

- [`document\pdf\pdf_add_filled_rectangle`](../../docs/core_catalog/bindings/document.lm2#L99811)

  Добавьте в документ закрашенный прямоугольник

  **Результат:** 0 в случае успеха, < 0 в случае неудачи.

  **Форма вызова [`pdf_add_filled_rectangle`](../../docs/core_catalog/bindings/document.lm2#L99811):**

  ```lm2
  document\pdf\pdfgen\pdf_add_filled_rectangle(input_pdf input_page input_x input_y input_width input_height input_border_width input_colour)
  ```

  **Реализация C:** [pdfgen.c:1974](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-1974)

  Источник: [pdfgen.h:440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-440) · [Адаптер LMX: document.lm2:99790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99790) · [pdfgen.h:452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-452) · [Адаптер LMX: document.lm2:99790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99790)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_pdfgen.ru.md#method-capi_b2271a8e19431571).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfgen.h:452 (pdfgen: pdf_add_filled_rectangle)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-452) · [Адаптер LMX: document.lm2:99790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99790)

- [`document\pdf\pdf_add_line`](../../docs/core_catalog/bindings/document.lm2#L99786)

  Добавьте строку в документ

  **Результат:** 0 в случае успеха, < 0 в случае неудачи.

  **Форма вызова [`pdf_add_line`](../../docs/core_catalog/bindings/document.lm2#L99786):**

  ```lm2
  document\pdf\pdfgen\pdf_add_line(input_pdf input_page input_x1 input_y1 input_x2 input_y2 input_width input_colour)
  ```

  **Реализация C:** [pdfgen.c:1786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-1786)

  Источник: [pdfgen.h:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-320) · [Адаптер LMX: document.lm2:99765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99765) · [pdfgen.h:332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-332) · [Адаптер LMX: document.lm2:99765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99765)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_pdfgen.ru.md#method-capi_02378b6a48c3d7be).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfgen.h:332 (pdfgen: pdf_add_line)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-332) · [Адаптер LMX: document.lm2:99765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99765)

- [`document\pdf\pdf_add_rectangle`](../../docs/core_catalog/bindings/document.lm2#L99825)

  Добавьте контурный прямоугольник в документ

  **Результат:** 0 в случае успеха, < 0 в случае неудачи.

  **Форма вызова [`pdf_add_rectangle`](../../docs/core_catalog/bindings/document.lm2#L99825):**

  ```lm2
  document\pdf\pdfgen\pdf_add_rectangle(input_pdf input_page input_x input_y input_width input_height input_border_width input_colour)
  ```

  **Реализация C:** [pdfgen.c:1956](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-1956)

  Источник: [pdfgen.h:424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-424) · [Адаптер LMX: document.lm2:99790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99790) · [pdfgen.h:436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-436) · [Адаптер LMX: document.lm2:99790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99790)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_pdfgen.ru.md#method-capi_0fc9f8b49fc9e63b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfgen.h:436 (pdfgen: pdf_add_rectangle)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-436) · [Адаптер LMX: document.lm2:99790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99790)

- [`document\pdf\pdf_add_rgb24`](../../docs/core_catalog/bindings/document.lm2#L99736)

  Добавьте в документ необработанный buffer 24 bit на пиксель RGB в качестве изображения.

  **Результат:** < 0 в случае неудачи, >= 0 в случае успеха.

  **Форма вызова [`pdf_add_rgb24`](../../docs/core_catalog/bindings/document.lm2#L99736):**

  ```lm2
  document\pdf\pdfgen\pdf_add_rgb24(input_pdf input_page input_x input_y input_display_width input_display_height input_data input_width input_height)
  ```

  **Реализация C:** [pdfgen.c:2502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-2502)

  Источник: [pdfgen.h:541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-541) · [Адаптер LMX: document.lm2:99713](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99713) · [pdfgen.h:554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-554) · [Адаптер LMX: document.lm2:99713](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99713)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_pdfgen.ru.md#method-capi_61b9e555f702f33d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfgen.h:554 (pdfgen: pdf_add_rgb24)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-554) · [Адаптер LMX: document.lm2:99713](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99713)

- [`document\pdf\pdfioArrayCreateColorFromICCObj`](../../docs/core_catalog/bindings/document.lm2#L101027)

  function...

  **Форма вызова [`pdfioArrayCreateColorFromICCObj`](../../docs/core_catalog/bindings/document.lm2#L101027):**

  ```lm2
  document\pdf\pdfio\pdfioArrayCreateColorFromICCObj(input_pdf input_icc_object)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  function цветового array...

  </details>

  **Реализация C:** [pdfio-content.c:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-200)

  Источник: [pdfio-content.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-60) · [Адаптер LMX: document.lm2:101019](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101019) · [pdfio-content.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-65) · [Адаптер LMX: document.lm2:101019](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101019)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_6a19a7e1fd01e939).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:65 (pdfio: pdfioArrayCreateColorFromICCObj)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-65) · [Адаптер LMX: document.lm2:101019](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101019)

- [`document\pdf\pdfioArrayCreateColorFromMatrix`](../../docs/core_catalog/bindings/document.lm2#L101110)

  **Форма вызова [`pdfioArrayCreateColorFromMatrix`](../../docs/core_catalog/bindings/document.lm2#L101110):**

  ```lm2
  document\pdf\pdfio\pdfioArrayCreateColorFromMatrix(input_pdf input_num_colors input_gamma input_matrix input_white_point)
  ```

  **Реализация C:** [pdfio-content.c:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-227)

  Источник: [pdfio-content.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-66) · [Адаптер LMX: document.lm2:101097](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101097) · [pdfio-content.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-230)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_0cc06e5fcf141931).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:66 (pdfio: pdfioArrayCreateColorFromMatrix)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-66) · [Адаптер LMX: document.lm2:101097](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101097)

- [`document\pdf\pdfioArrayCreateColorFromPalette`](../../docs/core_catalog/bindings/document.lm2#L101092)

  **Форма вызова [`pdfioArrayCreateColorFromPalette`](../../docs/core_catalog/bindings/document.lm2#L101092):**

  ```lm2
  document\pdf\pdfio\pdfioArrayCreateColorFromPalette(input_pdf input_num_colors input_colors)
  ```

  **Реализация C:** [pdfio-content.c:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-313)

  Источник: [pdfio-content.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-67) · [Адаптер LMX: document.lm2:101083](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101083) · [pdfio-content.c:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-316)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_d8c292ef14facb46).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:67 (pdfio: pdfioArrayCreateColorFromPalette)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-67) · [Адаптер LMX: document.lm2:101083](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101083)

- [`document\pdf\pdfioArrayCreateColorFromPrimaries`](../../docs/core_catalog/bindings/document.lm2#L101140)

  **Форма вызова [`pdfioArrayCreateColorFromPrimaries`](../../docs/core_catalog/bindings/document.lm2#L101140):**

  ```lm2
  document\pdf\pdfio\pdfioArrayCreateColorFromPrimaries(input_pdf input_num_colors input_gamma input_wx input_wy input_rx input_ry input_gx input_gy input_bx input_by)
  ```

  **Реализация C:** [pdfio-content.c:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-343)

  Источник: [pdfio-content.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-68) · [Адаптер LMX: document.lm2:101115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101115) · [pdfio-content.c:353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-353)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_c0d0ef9dd3498f50).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:68 (pdfio: pdfioArrayCreateColorFromPrimaries)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-68) · [Адаптер LMX: document.lm2:101115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101115)

- [`document\pdf\pdfioArrayCreateColorFromStandard`](../../docs/core_catalog/bindings/document.lm2#L101154)

  **Форма вызова [`pdfioArrayCreateColorFromStandard`](../../docs/core_catalog/bindings/document.lm2#L101154):**

  ```lm2
  document\pdf\pdfio\pdfioArrayCreateColorFromStandard(input_pdf input_num_colors input_cs)
  ```

  **Реализация C:** [pdfio-content.c:419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-419)

  Источник: [pdfio-content.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-69) · [Адаптер LMX: document.lm2:101145](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101145) · [pdfio-content.c:422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-422)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_b18764a8e7aae02e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:69 (pdfio: pdfioArrayCreateColorFromStandard)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-69) · [Адаптер LMX: document.lm2:101145](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101145)

- [`document\pdf\pdfioContentClip`](../../docs/core_catalog/bindings/document.lm2#L101697)

  **Форма вызова [`pdfioContentClip`](../../docs/core_catalog/bindings/document.lm2#L101697):**

  ```lm2
  document\pdf\pdfio\pdfioContentClip(input_st input_even_odd)
  ```

  **Реализация C:** [pdfio-content.c:529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-529)

  Источник: [pdfio-content.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-73) · [Адаптер LMX: document.lm2:101690](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101690) · [pdfio-content.c:531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-531)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_736ccbbdc5748892).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:73 (pdfio: pdfioContentClip)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-73) · [Адаптер LMX: document.lm2:101690](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101690)

- [`document\pdf\pdfioContentFill`](../../docs/core_catalog/bindings/document.lm2#L101703)

  **Форма вызова [`pdfioContentFill`](../../docs/core_catalog/bindings/document.lm2#L101703):**

  ```lm2
  document\pdf\pdfio\pdfioContentFill(input_st input_even_odd)
  ```

  **Реализация C:** [pdfio-content.c:579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-579)

  Источник: [pdfio-content.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-76) · [Адаптер LMX: document.lm2:101690](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101690) · [pdfio-content.c:581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-581)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_62290b2cd4956539).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:76 (pdfio: pdfioContentFill)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-76) · [Адаптер LMX: document.lm2:101690](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101690)

- [`document\pdf\pdfioContentFillAndStroke`](../../docs/core_catalog/bindings/document.lm2#L101709)

  **Форма вызова [`pdfioContentFillAndStroke`](../../docs/core_catalog/bindings/document.lm2#L101709):**

  ```lm2
  document\pdf\pdfio\pdfioContentFillAndStroke(input_st input_even_odd)
  ```

  **Реализация C:** [pdfio-content.c:592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-592)

  Источник: [pdfio-content.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-77) · [Адаптер LMX: document.lm2:101690](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101690) · [pdfio-content.c:594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-594)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_8a825eddf831991a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:77 (pdfio: pdfioContentFillAndStroke)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-77) · [Адаптер LMX: document.lm2:101690](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101690)

- [`document\pdf\pdfioContentPathClose`](../../docs/core_catalog/bindings/document.lm2#L102345)

  **Форма вызова [`pdfioContentPathClose`](../../docs/core_catalog/bindings/document.lm2#L102345):**

  ```lm2
  document\pdf\pdfio\pdfioContentPathClose(input_st)
  ```

  **Реализация C:** [pdfio-content.c:666](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-666)

  Источник: [pdfio-content.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-82) · [Адаптер LMX: document.lm2:102335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102335) · [pdfio-content.c:667](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-667)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_2b074edc7cba1d7b).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:82 (pdfio: pdfioContentPathClose)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-82) · [Адаптер LMX: document.lm2:102335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102335)

- [`document\pdf\pdfioContentPathCurve`](../../docs/core_catalog/bindings/document.lm2#L101655)

  **Форма вызова [`pdfioContentPathCurve`](../../docs/core_catalog/bindings/document.lm2#L101655):**

  ```lm2
  document\pdf\pdfio\pdfioContentPathCurve(input_st input_x1 input_y1 input_x2 input_y2 input_x3 input_y3)
  ```

  **Реализация C:** [pdfio-content.c:678](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-678)

  Источник: [pdfio-content.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-83) · [Адаптер LMX: document.lm2:101638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101638) · [pdfio-content.c:679](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-679)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_2400790a543ab6c5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:83 (pdfio: pdfioContentPathCurve)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-83) · [Адаптер LMX: document.lm2:101638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101638)

- [`document\pdf\pdfioContentPathCurve13`](../../docs/core_catalog/bindings/document.lm2#L101599)

  **Форма вызова [`pdfioContentPathCurve13`](../../docs/core_catalog/bindings/document.lm2#L101599):**

  ```lm2
  document\pdf\pdfio\pdfioContentPathCurve13(input_st input_x1 input_y1 input_x3 input_y3)
  ```

  **Реализация C:** [pdfio-content.c:696](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-696)

  Источник: [pdfio-content.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-84) · [Адаптер LMX: document.lm2:101586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101586) · [pdfio-content.c:697](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-697)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_05c139fa17f813f9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:84 (pdfio: pdfioContentPathCurve13)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-84) · [Адаптер LMX: document.lm2:101586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101586)

- [`document\pdf\pdfioContentPathCurve23`](../../docs/core_catalog/bindings/document.lm2#L101616)

  **Форма вызова [`pdfioContentPathCurve23`](../../docs/core_catalog/bindings/document.lm2#L101616):**

  ```lm2
  document\pdf\pdfio\pdfioContentPathCurve23(input_st input_x2 input_y2 input_x3 input_y3)
  ```

  **Реализация C:** [pdfio-content.c:712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-712)

  Источник: [pdfio-content.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-85) · [Адаптер LMX: document.lm2:101603](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101603) · [pdfio-content.c:713](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-713)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_59db04057fa6c94d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:85 (pdfio: pdfioContentPathCurve23)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-85) · [Адаптер LMX: document.lm2:101603](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101603)

- [`document\pdf\pdfioContentPathEnd`](../../docs/core_catalog/bindings/document.lm2#L102350)

  **Форма вызова [`pdfioContentPathEnd`](../../docs/core_catalog/bindings/document.lm2#L102350):**

  ```lm2
  document\pdf\pdfio\pdfioContentPathEnd(input_st)
  ```

  **Реализация C:** [pdfio-content.c:730](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-730)

  Источник: [pdfio-content.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-86) · [Адаптер LMX: document.lm2:102335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102335)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_142547a1f5f81c48).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:86 (pdfio: pdfioContentPathEnd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-86) · [Адаптер LMX: document.lm2:102335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102335)

- [`document\pdf\pdfioContentPathLineTo`](../../docs/core_catalog/bindings/document.lm2#L101493)

  **Форма вызова [`pdfioContentPathLineTo`](../../docs/core_catalog/bindings/document.lm2#L101493):**

  ```lm2
  document\pdf\pdfio\pdfioContentPathLineTo(input_st input_x input_y)
  ```

  **Реализация C:** [pdfio-content.c:741](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-741)

  Источник: [pdfio-content.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-87) · [Адаптер LMX: document.lm2:101484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101484) · [pdfio-content.c:742](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-742)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_6dc1da7d167950b7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:87 (pdfio: pdfioContentPathLineTo)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-87) · [Адаптер LMX: document.lm2:101484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101484)

- [`document\pdf\pdfioContentPathMoveTo`](../../docs/core_catalog/bindings/document.lm2#L101500)

  **Форма вызова [`pdfioContentPathMoveTo`](../../docs/core_catalog/bindings/document.lm2#L101500):**

  ```lm2
  document\pdf\pdfio\pdfioContentPathMoveTo(input_st input_x input_y)
  ```

  **Реализация C:** [pdfio-content.c:755](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-755)

  Источник: [pdfio-content.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-88) · [Адаптер LMX: document.lm2:101484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101484) · [pdfio-content.c:756](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-756)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_7151ed5598ab2762).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:88 (pdfio: pdfioContentPathMoveTo)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-88) · [Адаптер LMX: document.lm2:101484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101484)

- [`document\pdf\pdfioContentPathRect`](../../docs/core_catalog/bindings/document.lm2#L101633)

  **Форма вызова [`pdfioContentPathRect`](../../docs/core_catalog/bindings/document.lm2#L101633):**

  ```lm2
  document\pdf\pdfio\pdfioContentPathRect(input_st input_x input_y input_width input_height)
  ```

  **Реализация C:** [pdfio-content.c:769](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-769)

  Источник: [pdfio-content.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-89) · [Адаптер LMX: document.lm2:101620](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101620) · [pdfio-content.c:774](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-774)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_21145a614bd24101).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:89 (pdfio: pdfioContentPathRect)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-89) · [Адаптер LMX: document.lm2:101620](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101620)

- [`document\pdf\pdfioContentSetDashPattern`](../../docs/core_catalog/bindings/document.lm2#L101516)

  **Форма вызова [`pdfioContentSetDashPattern`](../../docs/core_catalog/bindings/document.lm2#L101516):**

  ```lm2
  document\pdf\pdfio\pdfioContentSetDashPattern(input_st input_phase input_on input_off)
  ```

  **Реализация C:** [pdfio-content.c:811](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-811)

  Источник: [pdfio-content.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-92) · [Адаптер LMX: document.lm2:101505](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101505) · [pdfio-content.c:815](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-815)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_69971e4747beb8d0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:92 (pdfio: pdfioContentSetDashPattern)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-92) · [Адаптер LMX: document.lm2:101505](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101505)

- [`document\pdf\pdfioContentSetFillColorDeviceCMYK`](../../docs/core_catalog/bindings/document.lm2#L101573)

  **Форма вызова [`pdfioContentSetFillColorDeviceCMYK`](../../docs/core_catalog/bindings/document.lm2#L101573):**

  ```lm2
  document\pdf\pdfio\pdfioContentSetFillColorDeviceCMYK(input_st input_c input_m input_y input_k)
  ```

  **Реализация C:** [pdfio-content.c:831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-831)

  Источник: [pdfio-content.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-93) · [Адаптер LMX: document.lm2:101560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101560) · [pdfio-content.c:833](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-833)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_f23cadd76c510abc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:93 (pdfio: pdfioContentSetFillColorDeviceCMYK)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-93) · [Адаптер LMX: document.lm2:101560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101560)

- [`document\pdf\pdfioContentSetFillColorDeviceGray`](../../docs/core_catalog/bindings/document.lm2#L101349)

  **Форма вызова [`pdfioContentSetFillColorDeviceGray`](../../docs/core_catalog/bindings/document.lm2#L101349):**

  ```lm2
  document\pdf\pdfio\pdfioContentSetFillColorDeviceGray(input_st input_g)
  ```

  **Реализация C:** [pdfio-content.c:847](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-847)

  Источник: [pdfio-content.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-94) · [Адаптер LMX: document.lm2:101342](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101342) · [pdfio-content.c:849](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-849)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_5c45572c435e16bc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:94 (pdfio: pdfioContentSetFillColorDeviceGray)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-94) · [Адаптер LMX: document.lm2:101342](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101342)

- [`document\pdf\pdfioContentSetFillColorDeviceRGB`](../../docs/core_catalog/bindings/document.lm2#L101531)

  **Форма вызова [`pdfioContentSetFillColorDeviceRGB`](../../docs/core_catalog/bindings/document.lm2#L101531):**

  ```lm2
  document\pdf\pdfio\pdfioContentSetFillColorDeviceRGB(input_st input_r input_g input_b)
  ```

  **Реализация C:** [pdfio-content.c:860](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-860)

  Источник: [pdfio-content.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-95) · [Адаптер LMX: document.lm2:101520](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101520) · [pdfio-content.c:864](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-864)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_0941b04df0008f97).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:95 (pdfio: pdfioContentSetFillColorDeviceRGB)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-95) · [Адаптер LMX: document.lm2:101520](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101520)

- [`document\pdf\pdfioContentSetFillColorGray`](../../docs/core_catalog/bindings/document.lm2#L101355)

  **Форма вызова [`pdfioContentSetFillColorGray`](../../docs/core_catalog/bindings/document.lm2#L101355):**

  ```lm2
  document\pdf\pdfio\pdfioContentSetFillColorGray(input_st input_g)
  ```

  **Реализация C:** [pdfio-content.c:875](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-875)

  Источник: [pdfio-content.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-96) · [Адаптер LMX: document.lm2:101342](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101342) · [pdfio-content.c:877](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-877)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_3617514c1a1f72d2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:96 (pdfio: pdfioContentSetFillColorGray)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-96) · [Адаптер LMX: document.lm2:101342](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101342)

- [`document\pdf\pdfioContentSetFillColorRGB`](../../docs/core_catalog/bindings/document.lm2#L101539)

  **Форма вызова [`pdfioContentSetFillColorRGB`](../../docs/core_catalog/bindings/document.lm2#L101539):**

  ```lm2
  document\pdf\pdfio\pdfioContentSetFillColorRGB(input_st input_r input_g input_b)
  ```

  **Реализация C:** [pdfio-content.c:888](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-888)

  Источник: [pdfio-content.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-97) · [Адаптер LMX: document.lm2:101520](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101520) · [pdfio-content.c:892](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-892)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_6fa5184ba3e03fa0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:97 (pdfio: pdfioContentSetFillColorRGB)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-97) · [Адаптер LMX: document.lm2:101520](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101520)

- [`document\pdf\pdfioContentSetFillColorSpace`](../../docs/core_catalog/bindings/document.lm2#L101235)

  **Форма вызова [`pdfioContentSetFillColorSpace`](../../docs/core_catalog/bindings/document.lm2#L101235):**

  ```lm2
  document\pdf\pdfio\pdfioContentSetFillColorSpace(input_st input_name)
  ```

  **Реализация C:** [pdfio-content.c:903](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-903)

  Источник: [pdfio-content.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-98) · [Адаптер LMX: document.lm2:101228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101228) · [pdfio-content.c:905](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-905)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_14e2a08904d3f6f9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:98 (pdfio: pdfioContentSetFillColorSpace)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-98) · [Адаптер LMX: document.lm2:101228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101228)

- [`document\pdf\pdfioContentSetLineCap`](../../docs/core_catalog/bindings/document.lm2#L101753)

  **Форма вызова [`pdfioContentSetLineCap`](../../docs/core_catalog/bindings/document.lm2#L101753):**

  ```lm2
  document\pdf\pdfio\pdfioContentSetLineCap(input_st input_lc)
  ```

  **Реализация C:** [pdfio-content.c:929](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-929)

  Источник: [pdfio-content.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-100) · [Адаптер LMX: document.lm2:101746](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101746) · [pdfio-content.c:931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-931)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_a1aa5ddfe4ff2e85).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:100 (pdfio: pdfioContentSetLineCap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-100) · [Адаптер LMX: document.lm2:101746](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101746)

- [`document\pdf\pdfioContentSetLineJoin`](../../docs/core_catalog/bindings/document.lm2#L101765)

  **Форма вызова [`pdfioContentSetLineJoin`](../../docs/core_catalog/bindings/document.lm2#L101765):**

  ```lm2
  document\pdf\pdfio\pdfioContentSetLineJoin(input_st input_lj)
  ```

  **Реализация C:** [pdfio-content.c:942](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-942)

  Источник: [pdfio-content.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-101) · [Адаптер LMX: document.lm2:101758](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101758) · [pdfio-content.c:944](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-944)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_71e76462834d4d55).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:101 (pdfio: pdfioContentSetLineJoin)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-101) · [Адаптер LMX: document.lm2:101758](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101758)

- [`document\pdf\pdfioContentSetLineWidth`](../../docs/core_catalog/bindings/document.lm2#L101439)

  **Форма вызова [`pdfioContentSetLineWidth`](../../docs/core_catalog/bindings/document.lm2#L101439):**

  ```lm2
  document\pdf\pdfio\pdfioContentSetLineWidth(input_st input_width)
  ```

  **Реализация C:** [pdfio-content.c:955](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-955)

  Источник: [pdfio-content.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-102) · [Адаптер LMX: document.lm2:101432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101432) · [pdfio-content.c:956](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-956)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_eb2a06a86ad24845).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:102 (pdfio: pdfioContentSetLineWidth)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-102) · [Адаптер LMX: document.lm2:101432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101432)

- [`document\pdf\pdfioContentSetStrokeColorDeviceCMYK`](../../docs/core_catalog/bindings/document.lm2#L101582)

  **Форма вызова [`pdfioContentSetStrokeColorDeviceCMYK`](../../docs/core_catalog/bindings/document.lm2#L101582):**

  ```lm2
  document\pdf\pdfio\pdfioContentSetStrokeColorDeviceCMYK(input_st input_c input_m input_y input_k)
  ```

  **Реализация C:** [pdfio-content.c:981](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-981)

  Источник: [pdfio-content.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-104) · [Адаптер LMX: document.lm2:101560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101560) · [pdfio-content.c:983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-983)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_326b2d5f095e7a9d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:104 (pdfio: pdfioContentSetStrokeColorDeviceCMYK)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-104) · [Адаптер LMX: document.lm2:101560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101560)

- [`document\pdf\pdfioContentSetStrokeColorDeviceGray`](../../docs/core_catalog/bindings/document.lm2#L101361)

  **Форма вызова [`pdfioContentSetStrokeColorDeviceGray`](../../docs/core_catalog/bindings/document.lm2#L101361):**

  ```lm2
  document\pdf\pdfio\pdfioContentSetStrokeColorDeviceGray(input_st input_g)
  ```

  **Реализация C:** [pdfio-content.c:997](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-997)

  Источник: [pdfio-content.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-105) · [Адаптер LMX: document.lm2:101342](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101342) · [pdfio-content.c:999](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-999)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_8edeff5831e9d58b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:105 (pdfio: pdfioContentSetStrokeColorDeviceGray)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-105) · [Адаптер LMX: document.lm2:101342](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101342)

- [`document\pdf\pdfioContentSetStrokeColorDeviceRGB`](../../docs/core_catalog/bindings/document.lm2#L101547)

  **Форма вызова [`pdfioContentSetStrokeColorDeviceRGB`](../../docs/core_catalog/bindings/document.lm2#L101547):**

  ```lm2
  document\pdf\pdfio\pdfioContentSetStrokeColorDeviceRGB(input_st input_r input_g input_b)
  ```

  **Реализация C:** [pdfio-content.c:1010](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1010)

  Источник: [pdfio-content.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-106) · [Адаптер LMX: document.lm2:101520](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101520) · [pdfio-content.c:1014](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1014)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_453b81892e90f9cf).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:106 (pdfio: pdfioContentSetStrokeColorDeviceRGB)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-106) · [Адаптер LMX: document.lm2:101520](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101520)

- [`document\pdf\pdfioContentSetStrokeColorGray`](../../docs/core_catalog/bindings/document.lm2#L101367)

  **Форма вызова [`pdfioContentSetStrokeColorGray`](../../docs/core_catalog/bindings/document.lm2#L101367):**

  ```lm2
  document\pdf\pdfio\pdfioContentSetStrokeColorGray(input_st input_g)
  ```

  **Реализация C:** [pdfio-content.c:1025](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1025)

  Источник: [pdfio-content.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-107) · [Адаптер LMX: document.lm2:101342](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101342) · [pdfio-content.c:1027](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1027)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_8e84516cba91447b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:107 (pdfio: pdfioContentSetStrokeColorGray)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-107) · [Адаптер LMX: document.lm2:101342](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101342)

- [`document\pdf\pdfioContentSetStrokeColorRGB`](../../docs/core_catalog/bindings/document.lm2#L101555)

  **Форма вызова [`pdfioContentSetStrokeColorRGB`](../../docs/core_catalog/bindings/document.lm2#L101555):**

  ```lm2
  document\pdf\pdfio\pdfioContentSetStrokeColorRGB(input_st input_r input_g input_b)
  ```

  **Реализация C:** [pdfio-content.c:1038](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1038)

  Источник: [pdfio-content.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-108) · [Адаптер LMX: document.lm2:101520](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101520) · [pdfio-content.c:1042](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1042)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_c4ab5b17c9b3613d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:108 (pdfio: pdfioContentSetStrokeColorRGB)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-108) · [Адаптер LMX: document.lm2:101520](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101520)

- [`document\pdf\pdfioContentSetStrokeColorSpace`](../../docs/core_catalog/bindings/document.lm2#L101241)

  **Форма вызова [`pdfioContentSetStrokeColorSpace`](../../docs/core_catalog/bindings/document.lm2#L101241):**

  ```lm2
  document\pdf\pdfio\pdfioContentSetStrokeColorSpace(input_st input_name)
  ```

  **Реализация C:** [pdfio-content.c:1053](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1053)

  Источник: [pdfio-content.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-109) · [Адаптер LMX: document.lm2:101228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101228) · [pdfio-content.c:1055](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1055)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_fe6fac3cc55937cb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:109 (pdfio: pdfioContentSetStrokeColorSpace)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-109) · [Адаптер LMX: document.lm2:101228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101228)

- [`document\pdf\pdfioContentStroke`](../../docs/core_catalog/bindings/document.lm2#L102365)

  **Форма вызова [`pdfioContentStroke`](../../docs/core_catalog/bindings/document.lm2#L102365):**

  ```lm2
  document\pdf\pdfio\pdfioContentStroke(input_st)
  ```

  <a id="worked-capi_67d88a5d3f4d66eb"></a>
  **Пример на LMX · `pdfioContentStroke`**

  Сохраним ответ `pdfioContentStroke` и отметим его в счётчике истинных ответов.

  ```lm2
  int: matches := 0
  native_bool: flag := document\pdf\pdfio\pdfioContentStroke(st)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  **Реализация C:** [pdfio-content.c:1171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1171)

  Источник: [pdfio-content.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-118) · [Адаптер LMX: document.lm2:102335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102335)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_67d88a5d3f4d66eb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:118 (pdfio: pdfioContentStroke)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-118) · [Адаптер LMX: document.lm2:102335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102335)

- [`document\pdf\pdfioDictGetRect`](../../docs/core_catalog/bindings/document.lm2#L100649)

  **Форма вызова [`pdfioDictGetRect`](../../docs/core_catalog/bindings/document.lm2#L100649):**

  ```lm2
  document\pdf\pdfio\pdfioDictGetRect(input_dict input_key input_rect)
  ```

  **Реализация C:** [pdfio-dict.c:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-474)

  Источник: [pdfio.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-169) · [Адаптер LMX: document.lm2:100640](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100640) · [pdfio-dict.c:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-474)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_01ea15476b91ddce).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:169 (pdfio: pdfioDictGetRect)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-169) · [Адаптер LMX: document.lm2:100640](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100640)

- [`document\pdf\pdfioDictSetRect`](../../docs/core_catalog/bindings/document.lm2#L100662)

  **Форма вызова [`pdfioDictSetRect`](../../docs/core_catalog/bindings/document.lm2#L100662):**

  ```lm2
  document\pdf\pdfio\pdfioDictSetRect(input_dict input_key input_value)
  ```

  **Реализация C:** [pdfio-dict.c:973](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-973)

  Источник: [pdfio.h:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-182) · [Адаптер LMX: document.lm2:100653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100653) · [pdfio-dict.c:973](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-973)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_6091de99c0c3604e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:182 (pdfio: pdfioDictSetRect)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-182) · [Адаптер LMX: document.lm2:100653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100653)

- [`document\pdf\pdfioPageDictAddColorSpace`](../../docs/core_catalog/bindings/document.lm2#L100587)

  Помощники по словарям страниц...

  **Форма вызова [`pdfioPageDictAddColorSpace`](../../docs/core_catalog/bindings/document.lm2#L100587):**

  ```lm2
  document\pdf\pdfio\pdfioPageDictAddColorSpace(input_dict input_name input_data)
  ```

  **Реализация C:** [pdfio-content.c:2333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-2333)

  Источник: [pdfio-content.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-147) · [Адаптер LMX: document.lm2:100577](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100577) · [pdfio-content.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-148) · [Адаптер LMX: document.lm2:100577](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100577)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_0636184d04090281).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:148 (pdfio: pdfioPageDictAddColorSpace)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-148) · [Адаптер LMX: document.lm2:100577](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100577)

<a id="purpose-images"></a>
## Изображения

Изображение создают из файла или массива пикселей, связывают с ресурсами страницы и размещают в её координатах. Размеры изображения и размер на странице задаются отдельно.

| Аргументы | Назначение и использование |
| --- | --- |
| `pdf`, `obj`, `page`, `dict`, `st` | Документ, страница, PDF-объект, словарь/массив, поток содержимого или шрифт. Эти объекты создаются в контексте соответствующего документа. |
| `x`, `y`, `display_width`, `display_height`, `width`, `height` | Координаты и размеры в пространстве страницы PDF. Display_width/display_height задают размер размещения изображения отдельно от его пиксельных размеров. |
| `data`, `interpolate`, `len`, `color_data`, `w`, `h`, `width`, `height` | Исходные пиксели с размерами/числом каналов либо файл изображения. Alpha описывает прозрачность, interpolate выбирает интерполяцию при масштабировании. |

- [`document\pdf\pdf_add_image_data`](../../docs/core_catalog/bindings/document.lm2#L99650)

  Добавьте данные изображения в качестве изображения в документ. Данные изображения должны быть в одном из format: JPEG, PNG, PPM  или BMP.

  **Результат:** < 0 в случае неудачи, >= 0 в случае успеха.

  **Форма вызова [`pdf_add_image_data`](../../docs/core_catalog/bindings/document.lm2#L99650):**

  ```lm2
  document\pdf\pdfgen\pdf_add_image_data(input_pdf input_page input_x input_y input_display_width input_display_height input_data input_len)
  ```

  **Реализация C:** [pdfgen.c:2803](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-2803)

  Источник: [pdfgen.h:524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-524) · [Адаптер LMX: document.lm2:99629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99629) · [pdfgen.h:537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-537) · [Адаптер LMX: document.lm2:99629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99629)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_pdfgen.ru.md#method-capi_36152f0243ee3de4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfgen.h:537 (pdfgen: pdf_add_image_data)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-537) · [Адаптер LMX: document.lm2:99629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99629)

- [`document\pdf\pdf_add_image_file`](../../docs/core_catalog/bindings/document.lm2#L99760)

  Добавьте файл изображения в качестве изображения в документ. Поддержка format изображений: JPEG, PNG, BMP  и PPM.

  **Результат:** < 0 в случае неудачи, >= 0 в случае успеха.

  **Форма вызова [`pdf_add_image_file`](../../docs/core_catalog/bindings/document.lm2#L99760):**

  ```lm2
  document\pdf\pdfgen\pdf_add_image_file(input_pdf input_page input_x input_y input_display_width input_display_height input_image_filename)
  ```

  **Реализация C:** [pdfgen.c:2829](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-2829)

  Источник: [pdfgen.h:558](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-558) · [Адаптер LMX: document.lm2:99741](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99741) · [pdfgen.h:570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-570) · [Адаптер LMX: document.lm2:99741](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99741)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_pdfgen.ru.md#method-capi_6f284dd1c94adb4f).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfgen.h:570 (pdfgen: pdf_add_image_file)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-570) · [Адаптер LMX: document.lm2:99741](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99741)

- [`document\pdf\pdfioContentDrawImage`](../../docs/core_catalog/bindings/document.lm2#L101286)

  **Форма вызова [`pdfioContentDrawImage`](../../docs/core_catalog/bindings/document.lm2#L101286):**

  ```lm2
  document\pdf\pdfio\pdfioContentDrawImage(input_st input_name input_x input_y input_w input_h)
  ```

  **Реализация C:** [pdfio-content.c:545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-545)

  Источник: [pdfio-content.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-74) · [Адаптер LMX: document.lm2:101271](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101271) · [pdfio-content.c:551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-551)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_f804db2d77f5232a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:74 (pdfio: pdfioContentDrawImage)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-74) · [Адаптер LMX: document.lm2:101271](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101271)

- [`document\pdf\pdfioFileCreateImageObjFromData`](../../docs/core_catalog/bindings/document.lm2#L100898)

  **Форма вызова [`pdfioFileCreateImageObjFromData`](../../docs/core_catalog/bindings/document.lm2#L100898):**

  ```lm2
  document\pdf\pdfio\pdfioFileCreateImageObjFromData(input_pdf input_data input_width input_height input_num_colors input_color_data input_alpha input_interpolate)
  ```

  **Реализация C:** [pdfio-content.c:2076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-2076)

  Источник: [pdfio-content.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-139) · [Адаптер LMX: document.lm2:100879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100879) · [pdfio-content.c:2083](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-2083)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_bcd8ecace4475d34).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:139 (pdfio: pdfioFileCreateImageObjFromData)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-139) · [Адаптер LMX: document.lm2:100879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100879)

- [`document\pdf\pdfioFileCreateImageObjFromFile`](../../docs/core_catalog/bindings/document.lm2#L100831)

  **Форма вызова [`pdfioFileCreateImageObjFromFile`](../../docs/core_catalog/bindings/document.lm2#L100831):**

  ```lm2
  document\pdf\pdfio\pdfioFileCreateImageObjFromFile(input_pdf input_filename input_interpolate)
  ```

  **Реализация C:** [pdfio-content.c:2141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-2141)

  Источник: [pdfio-content.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-140) · [Адаптер LMX: document.lm2:100822](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100822) · [pdfio-content.c:2143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-2143)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_a680ea7c40fe031f).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:140 (pdfio: pdfioFileCreateImageObjFromFile)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-140) · [Адаптер LMX: document.lm2:100822](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100822)

- [`document\pdf\pdfioImageGetBytesPerLine`](../../docs/core_catalog/bindings/document.lm2#L102302)

  Помощники object изображения...

  **Форма вызова [`pdfioImageGetBytesPerLine`](../../docs/core_catalog/bindings/document.lm2#L102302):**

  ```lm2
  document\pdf\pdfio\pdfioImageGetBytesPerLine(input_obj)
  ```

  <a id="worked-capi_663a1ea8da87e7af"></a>
  **Пример на LMX · `pdfioImageGetBytesPerLine`**

  Сравним результат `pdfioImageGetBytesPerLine` с порогом 16, включая саму границу.

  ```lm2
  size_t: measured := document\pdf\pdfio\pdfioImageGetBytesPerLine(obj)
  int: atLeast16 := measured >= 16
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  **Реализация C:** [pdfio-content.c:2221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-2221)

  Источник: [pdfio-content.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-142) · [Адаптер LMX: document.lm2:102296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102296) · [pdfio-content.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-143) · [Адаптер LMX: document.lm2:102296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102296)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_663a1ea8da87e7af).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:143 (pdfio: pdfioImageGetBytesPerLine)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-143) · [Адаптер LMX: document.lm2:102296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102296)

- [`document\pdf\pdfioImageGetHeight`](../../docs/core_catalog/bindings/document.lm2#L102260)

  **Форма вызова [`pdfioImageGetHeight`](../../docs/core_catalog/bindings/document.lm2#L102260):**

  ```lm2
  document\pdf\pdfio\pdfioImageGetHeight(input_obj)
  ```

  **Реализация C:** [pdfio-content.c:2293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-2293)

  Источник: [pdfio-content.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-144) · [Адаптер LMX: document.lm2:102255](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102255)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_e08c9a4261551b90).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:144 (pdfio: pdfioImageGetHeight)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-144) · [Адаптер LMX: document.lm2:102255](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102255)

- [`document\pdf\pdfioImageGetWidth`](../../docs/core_catalog/bindings/document.lm2#L102265)

  **Форма вызова [`pdfioImageGetWidth`](../../docs/core_catalog/bindings/document.lm2#L102265):**

  ```lm2
  document\pdf\pdfio\pdfioImageGetWidth(input_obj)
  ```

  **Реализация C:** [pdfio-content.c:2307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-2307)

  Источник: [pdfio-content.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-145) · [Адаптер LMX: document.lm2:102255](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102255)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_a8bfb63f2398818a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:145 (pdfio: pdfioImageGetWidth)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-145) · [Адаптер LMX: document.lm2:102255](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102255)

- [`document\pdf\pdfioPageDictAddImage`](../../docs/core_catalog/bindings/document.lm2#L100635)

  **Форма вызова [`pdfioPageDictAddImage`](../../docs/core_catalog/bindings/document.lm2#L100635):**

  ```lm2
  document\pdf\pdfio\pdfioPageDictAddImage(input_dict input_name input_obj)
  ```

  **Реализация C:** [pdfio-content.c:2422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-2422)

  Источник: [pdfio-content.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-150) · [Адаптер LMX: document.lm2:100619](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100619) · [pdfio-content.c:2423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-2423)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_a7de139d690938e1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:150 (pdfio: pdfioPageDictAddImage)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-150) · [Адаптер LMX: document.lm2:100619](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100619)

<a id="purpose-links"></a>
## Ссылки, аннотации и навигация

Закладка связывает подпись с местом в документе и может входить в иерархию закладок. Она задаёт навигацию независимо от графического содержимого страницы.

| Аргументы | Назначение и использование |
| --- | --- |
| `pdf`, `page` | Документ, страница, PDF-объект, словарь/массив, поток содержимого или шрифт. Эти объекты создаются в контексте соответствующего документа. |
| `parent`, `name`, `page` | Родительская закладка, её подпись и целевая страница. Parent задаёт место новой записи в дереве навигации. |

- [`document\pdf\pdf_add_bookmark`](../../docs/core_catalog/bindings/document.lm2#L99870)

  Добавить закладку в документ

  **Результат:** < 0 в случае неудачи, новый идентификатор закладки в случае успеха

  **Форма вызова [`pdf_add_bookmark`](../../docs/core_catalog/bindings/document.lm2#L99870):**

  ```lm2
  document\pdf\pdfgen\pdf_add_bookmark(input_pdf input_page input_parent input_name)
  ```

  <a id="worked-capi_03b8acb9845478f8"></a>
  **Пример на LMX · `pdf_add_bookmark`**

  Сверим ответ `pdf_add_bookmark` с контрольным значением `expected` того же типа.

  ```lm2
  int: observed := document\pdf\pdfgen\pdf_add_bookmark(pdf page parent name)
  int: matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация C:** [pdfgen.c:1179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-1179)

  Источник: [pdfgen.h:486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-486) · [Адаптер LMX: document.lm2:99856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99856) · [pdfgen.h:496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-496) · [Адаптер LMX: document.lm2:99856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99856)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_pdfgen.ru.md#method-capi_03b8acb9845478f8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfgen.h:496 (pdfgen: pdf_add_bookmark)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-496) · [Адаптер LMX: document.lm2:99856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99856)

[Все группы операторов](../operators.ru.md)
