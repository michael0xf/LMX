# Документы PDF

Документы PDF — библиотеки PDFGen и PDFio.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\pdf`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| PDFGen | [Справка](../../docs/core_catalog/bindings/documents_pdfgen.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/documents_pdfgen.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L99302) | Создание PDF-документов, страниц, текста и векторной графики. |
| PDFio | [Справка](../../docs/core_catalog/bindings/pdf_extra_pdfio.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L99935) | Чтение и запись PDF. |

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

- [`document\pdf\pdf_clear_err`](../../docs/core_catalog/bindings/document.lm2#L99824)

  Подтвердите выдающуюся ошибку PDF

  **Форма вызова [`pdf_clear_err`](../../docs/core_catalog/bindings/document.lm2#L99824):**

  ```lm2
  document\pdf\pdfgen\pdf_clear_err(input_pdf)
  ```

  **Реализация C:** [pdfgen.c:574](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-574)

  Источник: [pdfgen.h:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-199) · [Адаптер LMX: document.lm2:99819](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99819) · [pdfgen.h:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-203) · [Адаптер LMX: document.lm2:99819](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99819)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_pdfgen.ru.md#method-capi_b1892ab295be00ea).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfgen.h:203 (pdfgen: pdf_clear_err)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-203) · [Адаптер LMX: document.lm2:99819](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99819)

- [`document\pdf\pdf_create`](../../docs/core_catalog/bindings/document.lm2#L99315)

  Создайте новый object PDF с заданной шириной/высотой страницы.

  **Результат:** object документа PDF или NULL в случае сбоя.

  **Форма вызова [`pdf_create`](../../docs/core_catalog/bindings/document.lm2#L99315):**

  ```lm2
  document\pdf\pdfgen\pdf_create(input_width input_height input_info)
  ```

  **Реализация C:** [pdfgen.c:686](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-686)

  Источник: [pdfgen.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-174) · [Адаптер LMX: document.lm2:99305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99305) · [pdfgen.h:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-182) · [Адаптер LMX: document.lm2:99305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99305)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_pdfgen.ru.md#method-capi_500e16312f328667).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfgen.h:182 (pdfgen: pdf_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-182) · [Адаптер LMX: document.lm2:99305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99305)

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

- [`document\pdf\pdf_destroy`](../../docs/core_catalog/bindings/document.lm2#L99830)

  Уничтожить object PDF и всю связанную с ним memory.

  **Форма вызова [`pdf_destroy`](../../docs/core_catalog/bindings/document.lm2#L99830):**

  ```lm2
  document\pdf\pdfgen\pdf_destroy(input_pdf)
  ```

  **Реализация C:** [pdfgen.c:763](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-763)

  Источник: [pdfgen.h:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-185) · [Адаптер LMX: document.lm2:99819](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99819) · [pdfgen.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-189) · [Адаптер LMX: document.lm2:99819](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99819)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_pdfgen.ru.md#method-capi_3c5cd83b84fc9838).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfgen.h:189 (pdfgen: pdf_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-189) · [Адаптер LMX: document.lm2:99819](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99819)

- [`document\pdf\pdf_get_err`](../../docs/core_catalog/bindings/document.lm2#L99329)

  Получить сообщение об ошибке, если какая-либо операция завершилась неудачно

  **Результат:** NULL, если нет сообщения об ошибке, в противном случае строковое описание ошибки.

  **Форма вызова [`pdf_get_err`](../../docs/core_catalog/bindings/document.lm2#L99329):**

  ```lm2
  document\pdf\pdfgen\pdf_get_err(input_pdf input_errval)
  ```

  **Реализация C:** [pdfgen.c:563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-563)

  Источник: [pdfgen.h:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-191) · [Адаптер LMX: document.lm2:99320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99320) · [pdfgen.h:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-197) · [Адаптер LMX: document.lm2:99320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99320)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_pdfgen.ru.md#method-capi_fd5d2c46593ba029).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfgen.h:197 (pdfgen: pdf_get_err)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-197) · [Адаптер LMX: document.lm2:99320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99320)

- [`document\pdf\pdf_save`](../../docs/core_catalog/bindings/document.lm2#L99343)

  Сохраните данный PDF-документ с указанным именем файла.

  **Результат:** < 0 в случае неудачи, >= 0 в случае успеха.

  **Форма вызова [`pdf_save`](../../docs/core_catalog/bindings/document.lm2#L99343):**

  ```lm2
  document\pdf\pdfgen\pdf_save(input_pdf input_filename)
  ```

  **Реализация C:** [pdfgen.c:1130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-1130)

  Источник: [pdfgen.h:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-269) · [Адаптер LMX: document.lm2:99334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99334) · [pdfgen.h:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-275) · [Адаптер LMX: document.lm2:99334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99334)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_pdfgen.ru.md#method-capi_eb75225f4319609c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfgen.h:275 (pdfgen: pdf_save)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-275) · [Адаптер LMX: document.lm2:99334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99334)

- [`document\pdf\pdf_save_file`](../../docs/core_catalog/bindings/document.lm2#L99394)

  Сохраните данный PDF-документ в указанный вывод FILE.

  **Результат:** < 0 в случае неудачи, >= 0 в случае успеха.

  **Форма вызова [`pdf_save_file`](../../docs/core_catalog/bindings/document.lm2#L99394):**

  ```lm2
  document\pdf\pdfgen\pdf_save_file(input_pdf input_fp)
  ```

  **Реализация C:** [pdfgen.c:1080](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-1080)

  Источник: [pdfgen.h:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-277) · [Адаптер LMX: document.lm2:99385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99385) · [pdfgen.h:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-283) · [Адаптер LMX: document.lm2:99385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99385)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_pdfgen.ru.md#method-capi_0d0fae05dbd2b55f).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfgen.h:283 (pdfgen: pdf_save_file)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-283) · [Адаптер LMX: document.lm2:99385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99385)

- [`document\pdf\pdfioFileAddOutputIntent`](../../docs/core_catalog/bindings/document.lm2#L100677)

  Ресурсные помощники...

  **Форма вызова [`pdfioFileAddOutputIntent`](../../docs/core_catalog/bindings/document.lm2#L100677):**

  ```lm2
  document\pdf\pdfio\pdfioFileAddOutputIntent(input_pdf input_subtype input_condition input_cond_id input_reg_name input_info input_profile)
  ```

  **Реализация C:** [pdfio-content.c:1606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1606)

  Источник: [pdfio-content.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-132) · [Адаптер LMX: document.lm2:100664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100664) · [pdfio-content.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-133) · [Адаптер LMX: document.lm2:100664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100664)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_7079aad292a6be4e).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:133 (pdfio: pdfioFileAddOutputIntent)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-133) · [Адаптер LMX: document.lm2:100664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100664)

- [`document\pdf\pdfioFileClose`](../../docs/core_catalog/bindings/document.lm2#L102031)

  **Форма вызова [`pdfioFileClose`](../../docs/core_catalog/bindings/document.lm2#L102031):**

  ```lm2
  document\pdf\pdfio\pdfioFileClose(input_pdf)
  ```

  **Реализация C:** [pdfio-file.c:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-113)

  Источник: [pdfio.h:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-186) · [Адаптер LMX: document.lm2:102026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102026)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_8c7d83320cc8b4b1).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:186 (pdfio: pdfioFileClose)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-186) · [Адаптер LMX: document.lm2:102026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102026)

- [`document\pdf\pdfioFileCreate`](../../docs/core_catalog/bindings/document.lm2#L99951)

  **Форма вызова [`pdfioFileCreate`](../../docs/core_catalog/bindings/document.lm2#L99951):**

  ```lm2
  document\pdf\pdfio\pdfioFileCreate(input_filename input_version input_media_box input_crop_box input_error_cb input_error_data)
  ```

  **Реализация C:** [pdfio-file.c:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-224)

  Источник: [pdfio.h:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-187) · [Адаптер LMX: document.lm2:99938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99938) · [pdfio-file.c:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-228)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_9bd08d6935a5b5fe).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:187 (pdfio: pdfioFileCreate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-187) · [Адаптер LMX: document.lm2:99938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99938)

- [`document\pdf\pdfioFileCreateArrayObj`](../../docs/core_catalog/bindings/document.lm2#L100822)

  **Форма вызова [`pdfioFileCreateArrayObj`](../../docs/core_catalog/bindings/document.lm2#L100822):**

  ```lm2
  document\pdf\pdfio\pdfioFileCreateArrayObj(input_pdf input_array)
  ```

  **Реализация C:** [pdfio-file.c:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-273)

  Источник: [pdfio.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-188) · [Адаптер LMX: document.lm2:100815](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100815) · [pdfio-file.c:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-275)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_83678cc67e2bdbe3).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:188 (pdfio: pdfioFileCreateArrayObj)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-188) · [Адаптер LMX: document.lm2:100815](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100815)

- [`document\pdf\pdfioFileCreateICCObjFromData`](../../docs/core_catalog/bindings/document.lm2#L100733)

  **Форма вызова [`pdfioFileCreateICCObjFromData`](../../docs/core_catalog/bindings/document.lm2#L100733):**

  ```lm2
  document\pdf\pdfio\pdfioFileCreateICCObjFromData(input_pdf input_data input_datalen input_num_colors)
  ```

  **Реализация C:** [pdfio-content.c:1927](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1927)

  Источник: [pdfio-content.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-137) · [Адаптер LMX: document.lm2:100723](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100723) · [pdfio-content.c:1929](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1929)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_9660ffe5004b27a6).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:137 (pdfio: pdfioFileCreateICCObjFromData)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-137) · [Адаптер LMX: document.lm2:100723](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100723)

- [`document\pdf\pdfioFileCreateICCObjFromFile`](../../docs/core_catalog/bindings/document.lm2#L100718)

  **Форма вызова [`pdfioFileCreateICCObjFromFile`](../../docs/core_catalog/bindings/document.lm2#L100718):**

  ```lm2
  document\pdf\pdfio\pdfioFileCreateICCObjFromFile(input_pdf input_filename input_num_colors)
  ```

  **Реализация C:** [pdfio-content.c:1981](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1981)

  Источник: [pdfio-content.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-138) · [Адаптер LMX: document.lm2:100709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100709) · [pdfio-content.c:1983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1983)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_732da73ede054eeb).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:138 (pdfio: pdfioFileCreateICCObjFromFile)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-138) · [Адаптер LMX: document.lm2:100709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100709)

- [`document\pdf\pdfioFileCreateNameObj`](../../docs/core_catalog/bindings/document.lm2#L100597)

  **Форма вызова [`pdfioFileCreateNameObj`](../../docs/core_catalog/bindings/document.lm2#L100597):**

  ```lm2
  document\pdf\pdfio\pdfioFileCreateNameObj(input_pdf input_name)
  ```

  **Реализация C:** [pdfio-file.c:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-301)

  Источник: [pdfio.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-189) · [Адаптер LMX: document.lm2:100584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100584) · [pdfio-file.c:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-303)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_b0a89d4f8e4e2c25).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:189 (pdfio: pdfioFileCreateNameObj)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-189) · [Адаптер LMX: document.lm2:100584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100584)

- [`document\pdf\pdfioFileCreateNumberObj`](../../docs/core_catalog/bindings/document.lm2#L100782)

  **Форма вызова [`pdfioFileCreateNumberObj`](../../docs/core_catalog/bindings/document.lm2#L100782):**

  ```lm2
  document\pdf\pdfio\pdfioFileCreateNumberObj(input_pdf input_number)
  ```

  **Реализация C:** [pdfio-file.c:332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-332)

  Источник: [pdfio.h:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-190) · [Адаптер LMX: document.lm2:100775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100775) · [pdfio-file.c:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-334)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_537d048bcaa53a6a).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:190 (pdfio: pdfioFileCreateNumberObj)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-190) · [Адаптер LMX: document.lm2:100775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100775)

- [`document\pdf\pdfioFileCreateObj`](../../docs/core_catalog/bindings/document.lm2#L100845)

  **Форма вызова [`pdfioFileCreateObj`](../../docs/core_catalog/bindings/document.lm2#L100845):**

  ```lm2
  document\pdf\pdfio\pdfioFileCreateObj(input_pdf input_dict)
  ```

  **Реализация C:** [pdfio-file.c:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-355)

  Источник: [pdfio.h:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-191) · [Адаптер LMX: document.lm2:100838](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100838) · [pdfio-file.c:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-357)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_2c92acc93ae015b4).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:191 (pdfio: pdfioFileCreateObj)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-191) · [Адаптер LMX: document.lm2:100838](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100838)

- [`document\pdf\pdfioFileCreateOutput`](../../docs/core_catalog/bindings/document.lm2#L100024)

  **Форма вызова [`pdfioFileCreateOutput`](../../docs/core_catalog/bindings/document.lm2#L100024):**

  ```lm2
  document\pdf\pdfio\pdfioFileCreateOutput(input_output_cb input_output_ctx input_version input_media_box input_crop_box input_error_cb input_error_data)
  ```

  **Реализация C:** [pdfio-file.c:493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-493)

  Источник: [pdfio.h:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-192) · [Адаптер LMX: document.lm2:100008](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100008) · [pdfio-file.c:498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-498)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_8bccf6e25ad6ec03).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:192 (pdfio: pdfioFileCreateOutput)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-192) · [Адаптер LMX: document.lm2:100008](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100008)

- [`document\pdf\pdfioFileCreateTemporary`](../../docs/core_catalog/bindings/document.lm2#L100045)

  **Форма вызова [`pdfioFileCreateTemporary`](../../docs/core_catalog/bindings/document.lm2#L100045):**

  ```lm2
  document\pdf\pdfio\pdfioFileCreateTemporary(input_buffer input_bufsize input_version input_media_box input_crop_box input_error_cb input_error_data)
  ```

  **Реализация C:** [pdfio-file.c:645](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-645)

  Источник: [pdfio.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-196) · [Адаптер LMX: document.lm2:100029](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100029) · [pdfio-file.c:646](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-646)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_dca4b105afdc5e09).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:196 (pdfio: pdfioFileCreateTemporary)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-196) · [Адаптер LMX: document.lm2:100029](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100029)

- [`document\pdf\pdfioFileFindObj`](../../docs/core_catalog/bindings/document.lm2#L100933)

  **Форма вызова [`pdfioFileFindObj`](../../docs/core_catalog/bindings/document.lm2#L100933):**

  ```lm2
  document\pdf\pdfio\pdfioFileFindObj(input_pdf input_number)
  ```

  **Реализация C:** [pdfio-file.c:770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-770)

  Источник: [pdfio.h:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-197) · [Адаптер LMX: document.lm2:100926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100926) · [pdfio-file.c:772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-772)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_e47e272a28ab7f2e).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:197 (pdfio: pdfioFileFindObj)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-197) · [Адаптер LMX: document.lm2:100926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100926)

- [`document\pdf\pdfioFileGetAuthor`](../../docs/core_catalog/bindings/document.lm2#L101982)

  **Форма вызова [`pdfioFileGetAuthor`](../../docs/core_catalog/bindings/document.lm2#L101982):**

  ```lm2
  document\pdf\pdfio\pdfioFileGetAuthor(input_pdf)
  ```

  **Реализация C:** [pdfio-file.c:843](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-843)

  Источник: [pdfio.h:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-198) · [Адаптер LMX: document.lm2:101977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101977)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_a617f56ae03191bc).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:198 (pdfio: pdfioFileGetAuthor)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-198) · [Адаптер LMX: document.lm2:101977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101977)

- [`document\pdf\pdfioFileGetCatalog`](../../docs/core_catalog/bindings/document.lm2#L102059)

  **Форма вызова [`pdfioFileGetCatalog`](../../docs/core_catalog/bindings/document.lm2#L102059):**

  ```lm2
  document\pdf\pdfio\pdfioFileGetCatalog(input_pdf)
  ```

  **Реализация C:** [pdfio-file.c:856](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-856)

  Источник: [pdfio.h:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-199) · [Адаптер LMX: document.lm2:102049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102049)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_49b3974d4832d03a).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:199 (pdfio: pdfioFileGetCatalog)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-199) · [Адаптер LMX: document.lm2:102049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102049)

- [`document\pdf\pdfioFileGetCreationDate`](../../docs/core_catalog/bindings/document.lm2#L102082)

  **Форма вызова [`pdfioFileGetCreationDate`](../../docs/core_catalog/bindings/document.lm2#L102082):**

  ```lm2
  document\pdf\pdfio\pdfioFileGetCreationDate(input_pdf)
  ```

  **Реализация C:** [pdfio-file.c:867](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-867)

  Источник: [pdfio.h:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-200) · [Адаптер LMX: document.lm2:102077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102077) · [pdfio-file.c:868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-868)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_dda0ee773c21930c).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:200 (pdfio: pdfioFileGetCreationDate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-200) · [Адаптер LMX: document.lm2:102077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102077)

- [`document\pdf\pdfioFileGetCreator`](../../docs/core_catalog/bindings/document.lm2#L101987)

  **Форма вызова [`pdfioFileGetCreator`](../../docs/core_catalog/bindings/document.lm2#L101987):**

  ```lm2
  document\pdf\pdfio\pdfioFileGetCreator(input_pdf)
  ```

  **Реализация C:** [pdfio-file.c:879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-879)

  Источник: [pdfio.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-201) · [Адаптер LMX: document.lm2:101977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101977)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_0baacf83b9eef2e2).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:201 (pdfio: pdfioFileGetCreator)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-201) · [Адаптер LMX: document.lm2:101977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101977)

- [`document\pdf\pdfioFileGetID`](../../docs/core_catalog/bindings/document.lm2#L102045)

  **Форма вызова [`pdfioFileGetID`](../../docs/core_catalog/bindings/document.lm2#L102045):**

  ```lm2
  document\pdf\pdfio\pdfioFileGetID(input_pdf)
  ```

  **Реализация C:** [pdfio-file.c:890](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-890)

  Источник: [pdfio.h:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-202) · [Адаптер LMX: document.lm2:102035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102035)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_81edc6144a9d8934).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:202 (pdfio: pdfioFileGetID)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-202) · [Адаптер LMX: document.lm2:102035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102035)

- [`document\pdf\pdfioFileGetKeywords`](../../docs/core_catalog/bindings/document.lm2#L101992)

  **Форма вызова [`pdfioFileGetKeywords`](../../docs/core_catalog/bindings/document.lm2#L101992):**

  ```lm2
  document\pdf\pdfio\pdfioFileGetKeywords(input_pdf)
  ```

  **Реализация C:** [pdfio-file.c:901](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-901)

  Источник: [pdfio.h:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-203) · [Адаптер LMX: document.lm2:101977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101977)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_191cf252350cbe23).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:203 (pdfio: pdfioFileGetKeywords)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-203) · [Адаптер LMX: document.lm2:101977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101977)

- [`document\pdf\pdfioFileGetLanguage`](../../docs/core_catalog/bindings/document.lm2#L101997)

  **Форма вызова [`pdfioFileGetLanguage`](../../docs/core_catalog/bindings/document.lm2#L101997):**

  ```lm2
  document\pdf\pdfio\pdfioFileGetLanguage(input_pdf)
  ```

  **Реализация C:** [pdfio-file.c:919](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-919)

  Источник: [pdfio.h:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-204) · [Адаптер LMX: document.lm2:101977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101977)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_2a3154217aa0ede6).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:204 (pdfio: pdfioFileGetLanguage)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-204) · [Адаптер LMX: document.lm2:101977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101977)

- [`document\pdf\pdfioFileGetModificationDate`](../../docs/core_catalog/bindings/document.lm2#L102087)

  **Форма вызова [`pdfioFileGetModificationDate`](../../docs/core_catalog/bindings/document.lm2#L102087):**

  ```lm2
  document\pdf\pdfio\pdfioFileGetModificationDate(input_pdf)
  ```

  **Реализация C:** [pdfio-file.c:930](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-930)

  Источник: [pdfio.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-205) · [Адаптер LMX: document.lm2:102077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102077) · [pdfio-file.c:931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-931)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_a2625f64189c0220).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:205 (pdfio: pdfioFileGetModificationDate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-205) · [Адаптер LMX: document.lm2:102077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102077)

- [`document\pdf\pdfioFileGetName`](../../docs/core_catalog/bindings/document.lm2#L102002)

  **Форма вызова [`pdfioFileGetName`](../../docs/core_catalog/bindings/document.lm2#L102002):**

  ```lm2
  document\pdf\pdfio\pdfioFileGetName(input_pdf)
  ```

  **Реализация C:** [pdfio-file.c:942](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-942)

  Источник: [pdfio.h:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-206) · [Адаптер LMX: document.lm2:101977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101977)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_d2d1e65c257cc68b).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:206 (pdfio: pdfioFileGetName)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-206) · [Адаптер LMX: document.lm2:101977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101977)

- [`document\pdf\pdfioFileGetNumObjs`](../../docs/core_catalog/bindings/document.lm2#L102068)

  **Форма вызова [`pdfioFileGetNumObjs`](../../docs/core_catalog/bindings/document.lm2#L102068):**

  ```lm2
  document\pdf\pdfio\pdfioFileGetNumObjs(input_pdf)
  ```

  **Реализация C:** [pdfio-file.c:953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-953)

  Источник: [pdfio.h:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-207) · [Адаптер LMX: document.lm2:102063](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102063) · [pdfio-file.c:954](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-954)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_322089d78a78cf0b).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:207 (pdfio: pdfioFileGetNumObjs)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-207) · [Адаптер LMX: document.lm2:102063](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102063)

- [`document\pdf\pdfioFileGetObj`](../../docs/core_catalog/bindings/document.lm2#L100916)

  **Форма вызова [`pdfioFileGetObj`](../../docs/core_catalog/bindings/document.lm2#L100916):**

  ```lm2
  document\pdf\pdfio\pdfioFileGetObj(input_pdf input_n)
  ```

  **Реализация C:** [pdfio-file.c:976](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-976)

  Источник: [pdfio.h:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-209) · [Адаптер LMX: document.lm2:100909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100909) · [pdfio-file.c:977](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-977)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_32042c636a7f8331).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:209 (pdfio: pdfioFileGetObj)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-209) · [Адаптер LMX: document.lm2:100909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100909)

- [`document\pdf\pdfioFileGetPermissions`](../../docs/core_catalog/bindings/document.lm2#L100869)

  **Форма вызова [`pdfioFileGetPermissions`](../../docs/core_catalog/bindings/document.lm2#L100869):**

  ```lm2
  document\pdf\pdfio\pdfioFileGetPermissions(input_pdf input_encryption)
  ```

  **Реализация C:** [pdfio-file.c:1009](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-1009)

  Источник: [pdfio.h:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-211) · [Адаптер LMX: document.lm2:100862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100862) · [pdfio-file.c:1011](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-1011)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_2cf55b91a7bd2ac7).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:211 (pdfio: pdfioFileGetPermissions)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-211) · [Адаптер LMX: document.lm2:100862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100862)

- [`document\pdf\pdfioFileGetProducer`](../../docs/core_catalog/bindings/document.lm2#L102007)

  **Форма вызова [`pdfioFileGetProducer`](../../docs/core_catalog/bindings/document.lm2#L102007):**

  ```lm2
  document\pdf\pdfio\pdfioFileGetProducer(input_pdf)
  ```

  **Реализация C:** [pdfio-file.c:1035](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-1035)

  Источник: [pdfio.h:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-212) · [Адаптер LMX: document.lm2:101977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101977)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_f7dd830c197fdd13).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:212 (pdfio: pdfioFileGetProducer)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-212) · [Адаптер LMX: document.lm2:101977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101977)

- [`document\pdf\pdfioFileGetSubject`](../../docs/core_catalog/bindings/document.lm2#L102012)

  **Форма вызова [`pdfioFileGetSubject`](../../docs/core_catalog/bindings/document.lm2#L102012):**

  ```lm2
  document\pdf\pdfio\pdfioFileGetSubject(input_pdf)
  ```

  **Реализация C:** [pdfio-file.c:1046](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-1046)

  Источник: [pdfio.h:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-213) · [Адаптер LMX: document.lm2:101977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101977)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_bc819fc664b890e8).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:213 (pdfio: pdfioFileGetSubject)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-213) · [Адаптер LMX: document.lm2:101977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101977)

- [`document\pdf\pdfioFileGetTitle`](../../docs/core_catalog/bindings/document.lm2#L102017)

  **Форма вызова [`pdfioFileGetTitle`](../../docs/core_catalog/bindings/document.lm2#L102017):**

  ```lm2
  document\pdf\pdfio\pdfioFileGetTitle(input_pdf)
  ```

  **Реализация C:** [pdfio-file.c:1057](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-1057)

  Источник: [pdfio.h:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-214) · [Адаптер LMX: document.lm2:101977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101977)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_5a1d4e5bcf60b5e4).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:214 (pdfio: pdfioFileGetTitle)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-214) · [Адаптер LMX: document.lm2:101977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101977)

- [`document\pdf\pdfioFileGetVersion`](../../docs/core_catalog/bindings/document.lm2#L102022)

  **Форма вызова [`pdfioFileGetVersion`](../../docs/core_catalog/bindings/document.lm2#L102022):**

  ```lm2
  document\pdf\pdfio\pdfioFileGetVersion(input_pdf)
  ```

  **Реализация C:** [pdfio-file.c:1068](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-1068)

  Источник: [pdfio.h:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-215) · [Адаптер LMX: document.lm2:101977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101977) · [pdfio-file.c:1069](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-1069)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_091a2bb6edade493).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:215 (pdfio: pdfioFileGetVersion)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-215) · [Адаптер LMX: document.lm2:101977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101977)

- [`document\pdf\pdfioFileOpen`](../../docs/core_catalog/bindings/document.lm2#L99969)

  **Форма вызова [`pdfioFileOpen`](../../docs/core_catalog/bindings/document.lm2#L99969):**

  ```lm2
  document\pdf\pdfio\pdfioFileOpen(input_filename input_password_cb input_password_data input_error_cb input_error_data)
  ```

  **Реализация C:** [pdfio-file.c:1113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-1113)

  Источник: [pdfio.h:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-216) · [Адаптер LMX: document.lm2:99956](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99956) · [pdfio-file.c:1118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-1118)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_1c0b0a11ed43c41b).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:216 (pdfio: pdfioFileOpen)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-216) · [Адаптер LMX: document.lm2:99956](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99956)

- [`document\pdf\pdfioFileSetAuthor`](../../docs/core_catalog/bindings/document.lm2#L100629)

  **Форма вызова [`pdfioFileSetAuthor`](../../docs/core_catalog/bindings/document.lm2#L100629):**

  ```lm2
  document\pdf\pdfio\pdfioFileSetAuthor(input_pdf input_value)
  ```

  **Реализация C:** [pdfio-file.c:1262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-1262)

  Источник: [pdfio.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-217) · [Адаптер LMX: document.lm2:100623](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100623) · [pdfio-file.c:1262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-1262)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_03fd6e027cc3f3d9).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:217 (pdfio: pdfioFileSetAuthor)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-217) · [Адаптер LMX: document.lm2:100623](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100623)

- [`document\pdf\pdfioFileSetCreationDate`](../../docs/core_catalog/bindings/document.lm2#L101012)

  **Форма вызова [`pdfioFileSetCreationDate`](../../docs/core_catalog/bindings/document.lm2#L101012):**

  ```lm2
  document\pdf\pdfio\pdfioFileSetCreationDate(input_pdf input_value)
  ```

  **Реализация C:** [pdfio-file.c:1275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-1275)

  Источник: [pdfio.h:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-218) · [Адаптер LMX: document.lm2:101006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101006) · [pdfio-file.c:1276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-1276)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_b5e47a2de78ce8d2).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:218 (pdfio: pdfioFileSetCreationDate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-218) · [Адаптер LMX: document.lm2:101006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101006)

- [`document\pdf\pdfioFileSetCreator`](../../docs/core_catalog/bindings/document.lm2#L100635)

  **Форма вызова [`pdfioFileSetCreator`](../../docs/core_catalog/bindings/document.lm2#L100635):**

  ```lm2
  document\pdf\pdfio\pdfioFileSetCreator(input_pdf input_value)
  ```

  **Реализация C:** [pdfio-file.c:1289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-1289)

  Источник: [pdfio.h:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-219) · [Адаптер LMX: document.lm2:100623](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100623) · [pdfio-file.c:1289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-1289)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_f9f77c374fa85ccd).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:219 (pdfio: pdfioFileSetCreator)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-219) · [Адаптер LMX: document.lm2:100623](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100623)

- [`document\pdf\pdfioFileSetKeywords`](../../docs/core_catalog/bindings/document.lm2#L100641)

  **Форма вызова [`pdfioFileSetKeywords`](../../docs/core_catalog/bindings/document.lm2#L100641):**

  ```lm2
  document\pdf\pdfio\pdfioFileSetKeywords(input_pdf input_value)
  ```

  **Реализация C:** [pdfio-file.c:1302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-1302)

  Источник: [pdfio.h:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-220) · [Адаптер LMX: document.lm2:100623](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100623) · [pdfio-file.c:1303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-1303)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_568f9aab629f302c).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:220 (pdfio: pdfioFileSetKeywords)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-220) · [Адаптер LMX: document.lm2:100623](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100623)

- [`document\pdf\pdfioFileSetLanguage`](../../docs/core_catalog/bindings/document.lm2#L100647)

  **Форма вызова [`pdfioFileSetLanguage`](../../docs/core_catalog/bindings/document.lm2#L100647):**

  ```lm2
  document\pdf\pdfio\pdfioFileSetLanguage(input_pdf input_value)
  ```

  **Реализация C:** [pdfio-file.c:1323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-1323)

  Источник: [pdfio.h:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-221) · [Адаптер LMX: document.lm2:100623](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100623) · [pdfio-file.c:1324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-1324)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_f3d58a5d9e760e7e).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:221 (pdfio: pdfioFileSetLanguage)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-221) · [Адаптер LMX: document.lm2:100623](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100623)

- [`document\pdf\pdfioFileSetModificationDate`](../../docs/core_catalog/bindings/document.lm2#L101018)

  **Форма вызова [`pdfioFileSetModificationDate`](../../docs/core_catalog/bindings/document.lm2#L101018):**

  ```lm2
  document\pdf\pdfio\pdfioFileSetModificationDate(input_pdf input_value)
  ```

  **Реализация C:** [pdfio-file.c:1336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-1336)

  Источник: [pdfio.h:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-222) · [Адаптер LMX: document.lm2:101006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101006) · [pdfio-file.c:1337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-1337)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_e19fdbc3fba785f3).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:222 (pdfio: pdfioFileSetModificationDate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-222) · [Адаптер LMX: document.lm2:101006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101006)

- [`document\pdf\pdfioFileSetPermissions`](../../docs/core_catalog/bindings/document.lm2#L100799)

  **Форма вызова [`pdfioFileSetPermissions`](../../docs/core_catalog/bindings/document.lm2#L100799):**

  ```lm2
  document\pdf\pdfio\pdfioFileSetPermissions(input_pdf input_permissions input_encryption input_owner_password input_user_password)
  ```

  **Реализация C:** [pdfio-file.c:1358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-1358)

  Источник: [pdfio.h:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-223) · [Адаптер LMX: document.lm2:100787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100787) · [pdfio-file.c:1361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-1361)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_c8fa7890f1fc5060).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:223 (pdfio: pdfioFileSetPermissions)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-223) · [Адаптер LMX: document.lm2:100787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100787)

- [`document\pdf\pdfioFileSetSubject`](../../docs/core_catalog/bindings/document.lm2#L100653)

  **Форма вызова [`pdfioFileSetSubject`](../../docs/core_catalog/bindings/document.lm2#L100653):**

  ```lm2
  document\pdf\pdfio\pdfioFileSetSubject(input_pdf input_value)
  ```

  **Реализация C:** [pdfio-file.c:1393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-1393)

  Источник: [pdfio.h:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-224) · [Адаптер LMX: document.lm2:100623](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100623) · [pdfio-file.c:1394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-1394)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_a83dc8964710e454).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:224 (pdfio: pdfioFileSetSubject)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-224) · [Адаптер LMX: document.lm2:100623](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100623)

- [`document\pdf\pdfioFileSetTitle`](../../docs/core_catalog/bindings/document.lm2#L100659)

  **Форма вызова [`pdfioFileSetTitle`](../../docs/core_catalog/bindings/document.lm2#L100659):**

  ```lm2
  document\pdf\pdfio\pdfioFileSetTitle(input_pdf input_value)
  ```

  **Реализация C:** [pdfio-file.c:1407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-1407)

  Источник: [pdfio.h:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-225) · [Адаптер LMX: document.lm2:100623](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100623) · [pdfio-file.c:1407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-1407)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_e0d9dd90df18127f).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:225 (pdfio: pdfioFileSetTitle)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-225) · [Адаптер LMX: document.lm2:100623](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100623)

- [`document\pdf\pdfioObjClose`](../../docs/core_catalog/bindings/document.lm2#L102130)

  **Форма вызова [`pdfioObjClose`](../../docs/core_catalog/bindings/document.lm2#L102130):**

  ```lm2
  document\pdf\pdfio\pdfioObjClose(input_obj)
  ```

  **Реализация C:** [pdfio-object.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=ru#line-19)

  Источник: [pdfio.h:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-227) · [Адаптер LMX: document.lm2:102125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102125)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_34c9ef56968a2b02).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:227 (pdfio: pdfioObjClose)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-227) · [Адаптер LMX: document.lm2:102125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102125)

- [`document\pdf\pdfioObjCopy`](../../docs/core_catalog/bindings/document.lm2#L100893)

  **Форма вызова [`pdfioObjCopy`](../../docs/core_catalog/bindings/document.lm2#L100893):**

  ```lm2
  document\pdf\pdfio\pdfioObjCopy(input_pdf input_srcobj)
  ```

  **Реализация C:** [pdfio-object.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=ru#line-62)

  Источник: [pdfio.h:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-228) · [Адаптер LMX: document.lm2:100886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100886) · [pdfio-object.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=ru#line-62)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_e7def77c0216898d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:228 (pdfio: pdfioObjCopy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-228) · [Адаптер LMX: document.lm2:100886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100886)

- [`document\pdf\pdfioObjCreateStream`](../../docs/core_catalog/bindings/document.lm2#L101056)

  **Форма вызова [`pdfioObjCreateStream`](../../docs/core_catalog/bindings/document.lm2#L101056):**

  ```lm2
  document\pdf\pdfio\pdfioObjCreateStream(input_obj input_compression)
  ```

  **Реализация C:** [pdfio-object.c:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=ru#line-158)

  Источник: [pdfio.h:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-229) · [Адаптер LMX: document.lm2:101049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101049) · [pdfio-object.c:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=ru#line-160)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_7a06f2cece8653a8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:229 (pdfio: pdfioObjCreateStream)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-229) · [Адаптер LMX: document.lm2:101049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101049)

- [`document\pdf\pdfioObjGetArray`](../../docs/core_catalog/bindings/document.lm2#L102139)

  **Форма вызова [`pdfioObjGetArray`](../../docs/core_catalog/bindings/document.lm2#L102139):**

  ```lm2
  document\pdf\pdfio\pdfioObjGetArray(input_obj)
  ```

  **Реализация C:** [pdfio-object.c:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=ru#line-252)

  Источник: [pdfio.h:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-230) · [Адаптер LMX: document.lm2:102134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102134)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_b1d8f3725e17f6ff).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:230 (pdfio: pdfioObjGetArray)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-230) · [Адаптер LMX: document.lm2:102134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102134)

- [`document\pdf\pdfioObjGetDict`](../../docs/core_catalog/bindings/document.lm2#L102148)

  **Форма вызова [`pdfioObjGetDict`](../../docs/core_catalog/bindings/document.lm2#L102148):**

  ```lm2
  document\pdf\pdfio\pdfioObjGetDict(input_obj)
  ```

  **Реализация C:** [pdfio-object.c:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=ru#line-272)

  Источник: [pdfio.h:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-231) · [Адаптер LMX: document.lm2:102143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102143)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_58d42c4a492e5772).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:231 (pdfio: pdfioObjGetDict)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-231) · [Адаптер LMX: document.lm2:102143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102143)

- [`document\pdf\pdfioObjGetGeneration`](../../docs/core_catalog/bindings/document.lm2#L102177)

  **Форма вызова [`pdfioObjGetGeneration`](../../docs/core_catalog/bindings/document.lm2#L102177):**

  ```lm2
  document\pdf\pdfio\pdfioObjGetGeneration(input_obj)
  ```

  **Реализация C:** [pdfio-object.c:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=ru#line-303)

  Источник: [pdfio.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-232) · [Адаптер LMX: document.lm2:102172](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102172)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_0181f98d2d295c21).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:232 (pdfio: pdfioObjGetGeneration)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-232) · [Адаптер LMX: document.lm2:102172](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102172)

- [`document\pdf\pdfioObjGetLength`](../../docs/core_catalog/bindings/document.lm2#L102163)

  **Форма вызова [`pdfioObjGetLength`](../../docs/core_catalog/bindings/document.lm2#L102163):**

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

  Источник: [pdfio.h:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-233) · [Адаптер LMX: document.lm2:102152](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102152)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_b90ea813a21b7f01).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:233 (pdfio: pdfioObjGetLength)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-233) · [Адаптер LMX: document.lm2:102152](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102152)

- [`document\pdf\pdfioObjGetName`](../../docs/core_catalog/bindings/document.lm2#L102097)

  **Форма вызова [`pdfioObjGetName`](../../docs/core_catalog/bindings/document.lm2#L102097):**

  ```lm2
  document\pdf\pdfio\pdfioObjGetName(input_obj)
  ```

  **Реализация C:** [pdfio-object.c:359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=ru#line-359)

  Источник: [pdfio.h:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-234) · [Адаптер LMX: document.lm2:102092](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102092)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_53ab49c41b1c5ba9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:234 (pdfio: pdfioObjGetName)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-234) · [Адаптер LMX: document.lm2:102092](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102092)

- [`document\pdf\pdfioObjGetNumber`](../../docs/core_catalog/bindings/document.lm2#L102168)

  **Форма вызова [`pdfioObjGetNumber`](../../docs/core_catalog/bindings/document.lm2#L102168):**

  ```lm2
  document\pdf\pdfio\pdfioObjGetNumber(input_obj)
  ```

  **Реализация C:** [pdfio-object.c:379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=ru#line-379)

  Источник: [pdfio.h:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-235) · [Адаптер LMX: document.lm2:102152](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102152)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_6656f1208ec031d1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:235 (pdfio: pdfioObjGetNumber)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-235) · [Адаптер LMX: document.lm2:102152](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102152)

- [`document\pdf\pdfioObjGetSubtype`](../../docs/core_catalog/bindings/document.lm2#L102102)

  **Форма вызова [`pdfioObjGetSubtype`](../../docs/core_catalog/bindings/document.lm2#L102102):**

  ```lm2
  document\pdf\pdfio\pdfioObjGetSubtype(input_obj)
  ```

  **Реализация C:** [pdfio-object.c:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=ru#line-403)

  Источник: [pdfio.h:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-236) · [Адаптер LMX: document.lm2:102092](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102092)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_347c30898d7522d0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:236 (pdfio: pdfioObjGetSubtype)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-236) · [Адаптер LMX: document.lm2:102092](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102092)

- [`document\pdf\pdfioObjGetType`](../../docs/core_catalog/bindings/document.lm2#L102107)

  **Форма вызова [`pdfioObjGetType`](../../docs/core_catalog/bindings/document.lm2#L102107):**

  ```lm2
  document\pdf\pdfio\pdfioObjGetType(input_obj)
  ```

  **Реализация C:** [pdfio-object.c:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=ru#line-433)

  Источник: [pdfio.h:237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-237) · [Адаптер LMX: document.lm2:102092](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102092)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_407e8f1f96cca2c1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:237 (pdfio: pdfioObjGetType)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-237) · [Адаптер LMX: document.lm2:102092](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102092)

- [`document\pdf\pdfioObjOpenStream`](../../docs/core_catalog/bindings/document.lm2#L101044)

  **Форма вызова [`pdfioObjOpenStream`](../../docs/core_catalog/bindings/document.lm2#L101044):**

  ```lm2
  document\pdf\pdfio\pdfioObjOpenStream(input_obj input_decode)
  ```

  **Реализация C:** [pdfio-object.c:562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=ru#line-562)

  Источник: [pdfio.h:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-238) · [Адаптер LMX: document.lm2:101037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101037) · [pdfio-object.c:563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=ru#line-563)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_c66df76a41024d38).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:238 (pdfio: pdfioObjOpenStream)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-238) · [Адаптер LMX: document.lm2:101037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101037)

### Словари и массивы PDF

| Аргументы | Назначение и использование |
| --- | --- |
| `dict`, `a`, `pdf` | Документ, страница, PDF-объект, словарь/массив, поток содержимого или шрифт. Эти объекты создаются в контексте соответствующего документа. |
| `key`, `value`, `n`, `valuelen`, `length`, `cb`, `cb_data` | Ключ словаря или индекс массива, устанавливаемое значение и его длина. Callback получает ключи при обходе словаря вместе с cb_data. |

- [`document\pdf\pdfioArrayAppendArray`](../../docs/core_catalog/bindings/document.lm2#L101962)

  function...

  **Форма вызова [`pdfioArrayAppendArray`](../../docs/core_catalog/bindings/document.lm2#L101962):**

  ```lm2
  document\pdf\pdfio\pdfioArrayAppendArray(input_a input_value)
  ```

  **Реализация C:** [pdfio-array.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-25)

  Источник: [pdfio.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-128) · [Адаптер LMX: document.lm2:101955](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101955) · [pdfio.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-132) · [Адаптер LMX: document.lm2:101955](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101955)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_1b3155b96ef3418e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:132 (pdfio: pdfioArrayAppendArray)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-132) · [Адаптер LMX: document.lm2:101955](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101955)

- [`document\pdf\pdfioArrayAppendBinary`](../../docs/core_catalog/bindings/document.lm2#L100077)

  **Форма вызова [`pdfioArrayAppendBinary`](../../docs/core_catalog/bindings/document.lm2#L100077):**

  ```lm2
  document\pdf\pdfio\pdfioArrayAppendBinary(input_a input_value input_valuelen)
  ```

  **Реализация C:** [pdfio-array.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-49)

  Источник: [pdfio.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-133) · [Адаптер LMX: document.lm2:100068](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100068) · [pdfio-array.c:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-50)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_a3a65ca1df58d5a9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:133 (pdfio: pdfioArrayAppendBinary)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-133) · [Адаптер LMX: document.lm2:100068](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100068)

- [`document\pdf\pdfioArrayAppendBoolean`](../../docs/core_catalog/bindings/document.lm2#L100101)

  **Форма вызова [`pdfioArrayAppendBoolean`](../../docs/core_catalog/bindings/document.lm2#L100101):**

  ```lm2
  document\pdf\pdfio\pdfioArrayAppendBoolean(input_a input_value)
  ```

  **Реализация C:** [pdfio-array.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-87)

  Источник: [pdfio.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-134) · [Адаптер LMX: document.lm2:100094](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100094) · [pdfio-array.c:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-88)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_f12ec090c48c204c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:134 (pdfio: pdfioArrayAppendBoolean)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-134) · [Адаптер LMX: document.lm2:100094](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100094)

- [`document\pdf\pdfioArrayAppendDate`](../../docs/core_catalog/bindings/document.lm2#L100252)

  **Форма вызова [`pdfioArrayAppendDate`](../../docs/core_catalog/bindings/document.lm2#L100252):**

  ```lm2
  document\pdf\pdfio\pdfioArrayAppendDate(input_a input_value)
  ```

  **Реализация C:** [pdfio-array.c:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-111)

  Источник: [pdfio.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-135) · [Адаптер LMX: document.lm2:100245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100245) · [pdfio-array.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-112)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_49584214d88253d8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:135 (pdfio: pdfioArrayAppendDate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-135) · [Адаптер LMX: document.lm2:100245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100245)

- [`document\pdf\pdfioArrayAppendDict`](../../docs/core_catalog/bindings/document.lm2#L100113)

  **Форма вызова [`pdfioArrayAppendDict`](../../docs/core_catalog/bindings/document.lm2#L100113):**

  ```lm2
  document\pdf\pdfio\pdfioArrayAppendDict(input_a input_value)
  ```

  **Реализация C:** [pdfio-array.c:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-135)

  Источник: [pdfio.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-136) · [Адаптер LMX: document.lm2:100106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100106) · [pdfio-array.c:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-136)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_e09a975179ac17a8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:136 (pdfio: pdfioArrayAppendDict)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-136) · [Адаптер LMX: document.lm2:100106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100106)

- [`document\pdf\pdfioArrayAppendName`](../../docs/core_catalog/bindings/document.lm2#L100057)

  **Форма вызова [`pdfioArrayAppendName`](../../docs/core_catalog/bindings/document.lm2#L100057):**

  ```lm2
  document\pdf\pdfio\pdfioArrayAppendName(input_a input_value)
  ```

  **Реализация C:** [pdfio-array.c:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-159)

  Источник: [pdfio.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-137) · [Адаптер LMX: document.lm2:100050](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100050) · [pdfio-array.c:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-160)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_13175d3256cdc4bb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:137 (pdfio: pdfioArrayAppendName)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-137) · [Адаптер LMX: document.lm2:100050](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100050)

- [`document\pdf\pdfioArrayAppendNumber`](../../docs/core_catalog/bindings/document.lm2#L100089)

  **Форма вызова [`pdfioArrayAppendNumber`](../../docs/core_catalog/bindings/document.lm2#L100089):**

  ```lm2
  document\pdf\pdfio\pdfioArrayAppendNumber(input_a input_value)
  ```

  **Реализация C:** [pdfio-array.c:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-183)

  Источник: [pdfio.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-138) · [Адаптер LMX: document.lm2:100082](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100082) · [pdfio-array.c:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-184)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_e52d5a6fcb4db201).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:138 (pdfio: pdfioArrayAppendNumber)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-138) · [Адаптер LMX: document.lm2:100082](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100082)

- [`document\pdf\pdfioArrayAppendObj`](../../docs/core_catalog/bindings/document.lm2#L100125)

  **Форма вызова [`pdfioArrayAppendObj`](../../docs/core_catalog/bindings/document.lm2#L100125):**

  ```lm2
  document\pdf\pdfio\pdfioArrayAppendObj(input_a input_value)
  ```

  **Реализация C:** [pdfio-array.c:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-207)

  Источник: [pdfio.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-139) · [Адаптер LMX: document.lm2:100118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100118) · [pdfio-array.c:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-208)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_0659fad67cedef73).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:139 (pdfio: pdfioArrayAppendObj)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-139) · [Адаптер LMX: document.lm2:100118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100118)

- [`document\pdf\pdfioArrayCopy`](../../docs/core_catalog/bindings/document.lm2#L100811)

  **Форма вызова [`pdfioArrayCopy`](../../docs/core_catalog/bindings/document.lm2#L100811):**

  ```lm2
  document\pdf\pdfio\pdfioArrayCopy(input_pdf input_a)
  ```

  **Реализация C:** [pdfio-array.c:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-256)

  Источник: [pdfio.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-141) · [Адаптер LMX: document.lm2:100804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100804) · [pdfio-array.c:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-257)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_9b6df76da86683ba).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:141 (pdfio: pdfioArrayCopy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-141) · [Адаптер LMX: document.lm2:100804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100804)

- [`document\pdf\pdfioArrayCreate`](../../docs/core_catalog/bindings/document.lm2#L102040)

  **Форма вызова [`pdfioArrayCreate`](../../docs/core_catalog/bindings/document.lm2#L102040):**

  ```lm2
  document\pdf\pdfio\pdfioArrayCreate(input_pdf)
  ```

  **Реализация C:** [pdfio-array.c:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-301)

  Источник: [pdfio.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-142) · [Адаптер LMX: document.lm2:102035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102035)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_0a9d87dfcc2ecb2b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:142 (pdfio: pdfioArrayCreate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-142) · [Адаптер LMX: document.lm2:102035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102035)

- [`document\pdf\pdfioArrayGetArray`](../../docs/core_catalog/bindings/document.lm2#L100137)

  **Форма вызова [`pdfioArrayGetArray`](../../docs/core_catalog/bindings/document.lm2#L100137):**

  ```lm2
  document\pdf\pdfio\pdfioArrayGetArray(input_a input_n)
  ```

  **Реализация C:** [pdfio-array.c:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-406)

  Источник: [pdfio.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-143) · [Адаптер LMX: document.lm2:100130](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100130) · [pdfio-array.c:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-406)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_ed3b6f95970ba498).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:143 (pdfio: pdfioArrayGetArray)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-143) · [Адаптер LMX: document.lm2:100130](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100130)

- [`document\pdf\pdfioArrayGetBinary`](../../docs/core_catalog/bindings/document.lm2#L100240)

  **Форма вызова [`pdfioArrayGetBinary`](../../docs/core_catalog/bindings/document.lm2#L100240):**

  ```lm2
  document\pdf\pdfio\pdfioArrayGetBinary(input_a input_n input_length)
  ```

  **Реализация C:** [pdfio-array.c:421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-421)

  Источник: [pdfio.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-144) · [Адаптер LMX: document.lm2:100231](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100231) · [pdfio-array.c:422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-422)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_d4c001a8b27eb874).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:144 (pdfio: pdfioArrayGetBinary)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-144) · [Адаптер LMX: document.lm2:100231](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100231)

- [`document\pdf\pdfioArrayGetBoolean`](../../docs/core_catalog/bindings/document.lm2#L100176)

  **Форма вызова [`pdfioArrayGetBoolean`](../../docs/core_catalog/bindings/document.lm2#L100176):**

  ```lm2
  document\pdf\pdfio\pdfioArrayGetBoolean(input_a input_n)
  ```

  **Реализация C:** [pdfio-array.c:455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-455)

  Источник: [pdfio.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-145) · [Адаптер LMX: document.lm2:100169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100169) · [pdfio-array.c:455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-455)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_855bfcc9408afd67).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:145 (pdfio: pdfioArrayGetBoolean)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-145) · [Адаптер LMX: document.lm2:100169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100169)

- [`document\pdf\pdfioArrayGetDate`](../../docs/core_catalog/bindings/document.lm2#L100226)

  **Форма вызова [`pdfioArrayGetDate`](../../docs/core_catalog/bindings/document.lm2#L100226):**

  ```lm2
  document\pdf\pdfio\pdfioArrayGetDate(input_a input_n)
  ```

  **Реализация C:** [pdfio-array.c:470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-470)

  Источник: [pdfio.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-146) · [Адаптер LMX: document.lm2:100219](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100219) · [pdfio-array.c:470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-470)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_ba3175cdd74c1cd2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:146 (pdfio: pdfioArrayGetDate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-146) · [Адаптер LMX: document.lm2:100219](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100219)

- [`document\pdf\pdfioArrayGetDict`](../../docs/core_catalog/bindings/document.lm2#L100204)

  **Форма вызова [`pdfioArrayGetDict`](../../docs/core_catalog/bindings/document.lm2#L100204):**

  ```lm2
  document\pdf\pdfio\pdfioArrayGetDict(input_a input_n)
  ```

  **Реализация C:** [pdfio-array.c:485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-485)

  Источник: [pdfio.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-147) · [Адаптер LMX: document.lm2:100197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100197) · [pdfio-array.c:485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-485)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_0013afe182a653e5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:147 (pdfio: pdfioArrayGetDict)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-147) · [Адаптер LMX: document.lm2:100197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100197)

- [`document\pdf\pdfioArrayGetName`](../../docs/core_catalog/bindings/document.lm2#L100148)

  **Форма вызова [`pdfioArrayGetName`](../../docs/core_catalog/bindings/document.lm2#L100148):**

  ```lm2
  document\pdf\pdfio\pdfioArrayGetName(input_a input_n)
  ```

  **Реализация C:** [pdfio-array.c:500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-500)

  Источник: [pdfio.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-148) · [Адаптер LMX: document.lm2:100141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100141) · [pdfio-array.c:500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-500)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_b42190da4c35685d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:148 (pdfio: pdfioArrayGetName)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-148) · [Адаптер LMX: document.lm2:100141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100141)

- [`document\pdf\pdfioArrayGetNumber`](../../docs/core_catalog/bindings/document.lm2#L100165)

  **Форма вызова [`pdfioArrayGetNumber`](../../docs/core_catalog/bindings/document.lm2#L100165):**

  ```lm2
  document\pdf\pdfio\pdfioArrayGetNumber(input_a input_n)
  ```

  **Реализация C:** [pdfio-array.c:515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-515)

  Источник: [pdfio.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-149) · [Адаптер LMX: document.lm2:100158](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100158) · [pdfio-array.c:515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-515)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_644109ee9227e8f5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:149 (pdfio: pdfioArrayGetNumber)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-149) · [Адаптер LMX: document.lm2:100158](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100158)

- [`document\pdf\pdfioArrayGetObj`](../../docs/core_catalog/bindings/document.lm2#L100215)

  **Форма вызова [`pdfioArrayGetObj`](../../docs/core_catalog/bindings/document.lm2#L100215):**

  ```lm2
  document\pdf\pdfio\pdfioArrayGetObj(input_a input_n)
  ```

  **Реализация C:** [pdfio-array.c:530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-530)

  Источник: [pdfio.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-150) · [Адаптер LMX: document.lm2:100208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100208) · [pdfio-array.c:530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-530)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_5a377cfc177162a5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:150 (pdfio: pdfioArrayGetObj)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-150) · [Адаптер LMX: document.lm2:100208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100208)

- [`document\pdf\pdfioArrayGetType`](../../docs/core_catalog/bindings/document.lm2#L100193)

  **Форма вызова [`pdfioArrayGetType`](../../docs/core_catalog/bindings/document.lm2#L100193):**

  ```lm2
  document\pdf\pdfio\pdfioArrayGetType(input_a input_n)
  ```

  **Реализация C:** [pdfio-array.c:595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-595)

  Источник: [pdfio.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-153) · [Адаптер LMX: document.lm2:100186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100186) · [pdfio-array.c:595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-595)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_1a762650a2955b6b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:153 (pdfio: pdfioArrayGetType)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-153) · [Адаптер LMX: document.lm2:100186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100186)

- [`document\pdf\pdfioArrayRemove`](../../docs/core_catalog/bindings/document.lm2#L100182)

  **Форма вызова [`pdfioArrayRemove`](../../docs/core_catalog/bindings/document.lm2#L100182):**

  ```lm2
  document\pdf\pdfio\pdfioArrayRemove(input_a input_n)
  ```

  **Реализация C:** [pdfio-array.c:675](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-675)

  Источник: [pdfio.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-154) · [Адаптер LMX: document.lm2:100169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100169) · [pdfio-array.c:675](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-675)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_8d8fa98a07dbc8d8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:154 (pdfio: pdfioArrayRemove)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-154) · [Адаптер LMX: document.lm2:100169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100169)

- [`document\pdf\pdfioDictClear`](../../docs/core_catalog/bindings/document.lm2#L100303)

  **Форма вызова [`pdfioDictClear`](../../docs/core_catalog/bindings/document.lm2#L100303):**

  ```lm2
  document\pdf\pdfio\pdfioDictClear(input_dict input_key)
  ```

  **Реализация C:** [pdfio-dict.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-28)

  Источник: [pdfio.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-156) · [Адаптер LMX: document.lm2:100296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100296) · [pdfio-dict.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-28)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_dcea4bff082ebb68).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:156 (pdfio: pdfioDictClear)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-156) · [Адаптер LMX: document.lm2:100296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100296)

- [`document\pdf\pdfioDictCopy`](../../docs/core_catalog/bindings/document.lm2#L100834)

  **Форма вызова [`pdfioDictCopy`](../../docs/core_catalog/bindings/document.lm2#L100834):**

  ```lm2
  document\pdf\pdfio\pdfioDictCopy(input_pdf input_dict)
  ```

  **Реализация C:** [pdfio-dict.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-71)

  Источник: [pdfio.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-157) · [Адаптер LMX: document.lm2:100827](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100827) · [pdfio-dict.c:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-72)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_28f401304fa125cf).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:157 (pdfio: pdfioDictCopy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-157) · [Адаптер LMX: document.lm2:100827](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100827)

- [`document\pdf\pdfioDictCreate`](../../docs/core_catalog/bindings/document.lm2#L102054)

  **Форма вызова [`pdfioDictCreate`](../../docs/core_catalog/bindings/document.lm2#L102054):**

  ```lm2
  document\pdf\pdfio\pdfioDictCreate(input_pdf)
  ```

  **Реализация C:** [pdfio-dict.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-157)

  Источник: [pdfio.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-158) · [Адаптер LMX: document.lm2:102049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102049)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_e5966116ce8840a5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:158 (pdfio: pdfioDictCreate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-158) · [Адаптер LMX: document.lm2:102049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102049)

- [`document\pdf\pdfioDictGetArray`](../../docs/core_catalog/bindings/document.lm2#L100337)

  **Форма вызова [`pdfioDictGetArray`](../../docs/core_catalog/bindings/document.lm2#L100337):**

  ```lm2
  document\pdf\pdfio\pdfioDictGetArray(input_dict input_key)
  ```

  **Реализация C:** [pdfio-dict.c:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-267)

  Источник: [pdfio.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-159) · [Адаптер LMX: document.lm2:100330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100330) · [pdfio-dict.c:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-267)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_5311a9a5e732262c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:159 (pdfio: pdfioDictGetArray)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-159) · [Адаптер LMX: document.lm2:100330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100330)

- [`document\pdf\pdfioDictGetBinary`](../../docs/core_catalog/bindings/document.lm2#L100540)

  **Форма вызова [`pdfioDictGetBinary`](../../docs/core_catalog/bindings/document.lm2#L100540):**

  ```lm2
  document\pdf\pdfio\pdfioDictGetBinary(input_dict input_key input_length)
  ```

  **Реализация C:** [pdfio-dict.c:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-285)

  Источник: [pdfio.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-160) · [Адаптер LMX: document.lm2:100531](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100531) · [pdfio-dict.c:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-285)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_ff0235f42d6affb6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:160 (pdfio: pdfioDictGetBinary)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-160) · [Адаптер LMX: document.lm2:100531](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100531)

- [`document\pdf\pdfioDictGetBoolean`](../../docs/core_catalog/bindings/document.lm2#L100309)

  **Форма вызова [`pdfioDictGetBoolean`](../../docs/core_catalog/bindings/document.lm2#L100309):**

  ```lm2
  document\pdf\pdfio\pdfioDictGetBoolean(input_dict input_key)
  ```

  **Реализация C:** [pdfio-dict.c:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-318)

  Источник: [pdfio.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-161) · [Адаптер LMX: document.lm2:100296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100296) · [pdfio-dict.c:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-318)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_9e68e57ff023da41).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:161 (pdfio: pdfioDictGetBoolean)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-161) · [Адаптер LMX: document.lm2:100296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100296)

- [`document\pdf\pdfioDictGetDate`](../../docs/core_catalog/bindings/document.lm2#L100359)

  **Форма вызова [`pdfioDictGetDate`](../../docs/core_catalog/bindings/document.lm2#L100359):**

  ```lm2
  document\pdf\pdfio\pdfioDictGetDate(input_dict input_key)
  ```

  **Реализация C:** [pdfio-dict.c:336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-336)

  Источник: [pdfio.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-162) · [Адаптер LMX: document.lm2:100352](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100352) · [pdfio-dict.c:336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-336)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_a413c6aa81077318).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:162 (pdfio: pdfioDictGetDate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-162) · [Адаптер LMX: document.lm2:100352](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100352)

- [`document\pdf\pdfioDictGetDict`](../../docs/core_catalog/bindings/document.lm2#L100264)

  **Форма вызова [`pdfioDictGetDict`](../../docs/core_catalog/bindings/document.lm2#L100264):**

  ```lm2
  document\pdf\pdfio\pdfioDictGetDict(input_dict input_key)
  ```

  **Реализация C:** [pdfio-dict.c:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-354)

  Источник: [pdfio.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-163) · [Адаптер LMX: document.lm2:100257](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100257) · [pdfio-dict.c:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-354)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_2e2523a00a02bf11).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:163 (pdfio: pdfioDictGetDict)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-163) · [Адаптер LMX: document.lm2:100257](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100257)

- [`document\pdf\pdfioDictGetKey`](../../docs/core_catalog/bindings/document.lm2#L100579)

  **Форма вызова [`pdfioDictGetKey`](../../docs/core_catalog/bindings/document.lm2#L100579):**

  ```lm2
  document\pdf\pdfio\pdfioDictGetKey(input_dict input_n)
  ```

  **Реализация C:** [pdfio-dict.c:395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-395)

  Источник: [pdfio.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-164) · [Адаптер LMX: document.lm2:100572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100572) · [pdfio-dict.c:395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-395)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_7f28308c4830d8da).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:164 (pdfio: pdfioDictGetKey)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-164) · [Адаптер LMX: document.lm2:100572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100572)

- [`document\pdf\pdfioDictGetName`](../../docs/core_catalog/bindings/document.lm2#L100275)

  **Форма вызова [`pdfioDictGetName`](../../docs/core_catalog/bindings/document.lm2#L100275):**

  ```lm2
  document\pdf\pdfio\pdfioDictGetName(input_dict input_key)
  ```

  **Реализация C:** [pdfio-dict.c:407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-407)

  Источник: [pdfio.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-165) · [Адаптер LMX: document.lm2:100268](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100268) · [pdfio-dict.c:407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-407)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_33a23cff58521e3b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:165 (pdfio: pdfioDictGetName)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-165) · [Адаптер LMX: document.lm2:100268](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100268)

- [`document\pdf\pdfioDictGetNumPairs`](../../docs/core_catalog/bindings/document.lm2#L101972)

  **Форма вызова [`pdfioDictGetNumPairs`](../../docs/core_catalog/bindings/document.lm2#L101972):**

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

  Источник: [pdfio.h:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-166) · [Адаптер LMX: document.lm2:101967](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101967)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_2a874837a6573db7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:166 (pdfio: pdfioDictGetNumPairs)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-166) · [Адаптер LMX: document.lm2:101967](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101967)

- [`document\pdf\pdfioDictGetNumber`](../../docs/core_catalog/bindings/document.lm2#L100292)

  **Форма вызова [`pdfioDictGetNumber`](../../docs/core_catalog/bindings/document.lm2#L100292):**

  ```lm2
  document\pdf\pdfio\pdfioDictGetNumber(input_dict input_key)
  ```

  **Реализация C:** [pdfio-dict.c:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-438)

  Источник: [pdfio.h:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-167) · [Адаптер LMX: document.lm2:100285](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100285) · [pdfio-dict.c:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-438)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_e689e203ad953e3d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:167 (pdfio: pdfioDictGetNumber)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-167) · [Адаптер LMX: document.lm2:100285](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100285)

- [`document\pdf\pdfioDictGetObj`](../../docs/core_catalog/bindings/document.lm2#L100348)

  **Форма вызова [`pdfioDictGetObj`](../../docs/core_catalog/bindings/document.lm2#L100348):**

  ```lm2
  document\pdf\pdfio\pdfioDictGetObj(input_dict input_key)
  ```

  **Реализация C:** [pdfio-dict.c:456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-456)

  Источник: [pdfio.h:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-168) · [Адаптер LMX: document.lm2:100341](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100341) · [pdfio-dict.c:456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-456)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_8d1da5fc2af4030c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:168 (pdfio: pdfioDictGetObj)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-168) · [Адаптер LMX: document.lm2:100341](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100341)

- [`document\pdf\pdfioDictGetType`](../../docs/core_catalog/bindings/document.lm2#L100326)

  **Форма вызова [`pdfioDictGetType`](../../docs/core_catalog/bindings/document.lm2#L100326):**

  ```lm2
  document\pdf\pdfio\pdfioDictGetType(input_dict input_key)
  ```

  **Реализация C:** [pdfio-dict.c:582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-582)

  Источник: [pdfio.h:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-171) · [Адаптер LMX: document.lm2:100319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100319) · [pdfio-dict.c:582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-582)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_9495b9dd0e11908c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:171 (pdfio: pdfioDictGetType)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-171) · [Адаптер LMX: document.lm2:100319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100319)

- [`document\pdf\pdfioDictIterateKeys`](../../docs/core_catalog/bindings/document.lm2#L100567)

  **Форма вызова [`pdfioDictIterateKeys`](../../docs/core_catalog/bindings/document.lm2#L100567):**

  ```lm2
  document\pdf\pdfio\pdfioDictIterateKeys(input_dict input_cb input_cb_data)
  ```

  **Реализация C:** [pdfio-dict.c:651](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-651)

  Источник: [pdfio.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-172) · [Адаптер LMX: document.lm2:100559](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100559) · [pdfio-dict.c:653](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-653)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_a4de7bb3787b64e7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:172 (pdfio: pdfioDictIterateKeys)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-172) · [Адаптер LMX: document.lm2:100559](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100559)

- [`document\pdf\pdfioDictSetArray`](../../docs/core_catalog/bindings/document.lm2#L100437)

  **Форма вызова [`pdfioDictSetArray`](../../docs/core_catalog/bindings/document.lm2#L100437):**

  ```lm2
  document\pdf\pdfio\pdfioDictSetArray(input_dict input_key input_value)
  ```

  **Реализация C:** [pdfio-dict.c:744](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-744)

  Источник: [pdfio.h:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-173) · [Адаптер LMX: document.lm2:100428](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100428) · [pdfio-dict.c:744](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-744)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_de0f585b6029b62d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:173 (pdfio: pdfioDictSetArray)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-173) · [Адаптер LMX: document.lm2:100428](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100428)

- [`document\pdf\pdfioDictSetBinary`](../../docs/core_catalog/bindings/document.lm2#L100395)

  **Форма вызова [`pdfioDictSetBinary`](../../docs/core_catalog/bindings/document.lm2#L100395):**

  ```lm2
  document\pdf\pdfio\pdfioDictSetBinary(input_dict input_key input_value input_valuelen)
  ```

  **Реализация C:** [pdfio-dict.c:769](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-769)

  Источник: [pdfio.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-174) · [Адаптер LMX: document.lm2:100384](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100384) · [pdfio-dict.c:770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-770)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_abd578f3f8cadc6d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:174 (pdfio: pdfioDictSetBinary)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-174) · [Адаптер LMX: document.lm2:100384](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100384)

- [`document\pdf\pdfioDictSetBoolean`](../../docs/core_catalog/bindings/document.lm2#L100423)

  **Форма вызова [`pdfioDictSetBoolean`](../../docs/core_catalog/bindings/document.lm2#L100423):**

  ```lm2
  document\pdf\pdfio\pdfioDictSetBoolean(input_dict input_key input_value)
  ```

  **Реализация C:** [pdfio-dict.c:806](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-806)

  Источник: [pdfio.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-175) · [Адаптер LMX: document.lm2:100414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100414) · [pdfio-dict.c:806](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-806)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_75c769e441c49f6c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:175 (pdfio: pdfioDictSetBoolean)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-175) · [Адаптер LMX: document.lm2:100414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100414)

- [`document\pdf\pdfioDictSetDate`](../../docs/core_catalog/bindings/document.lm2#L100554)

  **Форма вызова [`pdfioDictSetDate`](../../docs/core_catalog/bindings/document.lm2#L100554):**

  ```lm2
  document\pdf\pdfio\pdfioDictSetDate(input_dict input_key input_value)
  ```

  **Реализация C:** [pdfio-dict.c:830](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-830)

  Источник: [pdfio.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-176) · [Адаптер LMX: document.lm2:100545](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100545) · [pdfio-dict.c:830](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-830)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_e794d9a2ffe9cea6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:176 (pdfio: pdfioDictSetDate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-176) · [Адаптер LMX: document.lm2:100545](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100545)

- [`document\pdf\pdfioDictSetDict`](../../docs/core_catalog/bindings/document.lm2#L100465)

  **Форма вызова [`pdfioDictSetDict`](../../docs/core_catalog/bindings/document.lm2#L100465):**

  ```lm2
  document\pdf\pdfio\pdfioDictSetDict(input_dict input_key input_value)
  ```

  **Реализация C:** [pdfio-dict.c:854](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-854)

  Источник: [pdfio.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-177) · [Адаптер LMX: document.lm2:100456](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100456) · [pdfio-dict.c:854](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-854)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_dc5e5c51091c2976).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:177 (pdfio: pdfioDictSetDict)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-177) · [Адаптер LMX: document.lm2:100456](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100456)

- [`document\pdf\pdfioDictSetName`](../../docs/core_catalog/bindings/document.lm2#L100372)

  **Форма вызова [`pdfioDictSetName`](../../docs/core_catalog/bindings/document.lm2#L100372):**

  ```lm2
  document\pdf\pdfio\pdfioDictSetName(input_dict input_key input_value)
  ```

  **Реализация C:** [pdfio-dict.c:878](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-878)

  Источник: [pdfio.h:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-178) · [Адаптер LMX: document.lm2:100364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100364) · [pdfio-dict.c:878](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-878)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_d6c7b222bb8f3fab).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:178 (pdfio: pdfioDictSetName)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-178) · [Адаптер LMX: document.lm2:100364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100364)

- [`document\pdf\pdfioDictSetNull`](../../docs/core_catalog/bindings/document.lm2#L100315)

  **Форма вызова [`pdfioDictSetNull`](../../docs/core_catalog/bindings/document.lm2#L100315):**

  ```lm2
  document\pdf\pdfio\pdfioDictSetNull(input_dict input_key)
  ```

  **Реализация C:** [pdfio-dict.c:902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-902)

  Источник: [pdfio.h:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-179) · [Адаптер LMX: document.lm2:100296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100296) · [pdfio-dict.c:902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-902)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_33fedf66778837c9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:179 (pdfio: pdfioDictSetNull)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-179) · [Адаптер LMX: document.lm2:100296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100296)

- [`document\pdf\pdfioDictSetNumber`](../../docs/core_catalog/bindings/document.lm2#L100409)

  **Форма вызова [`pdfioDictSetNumber`](../../docs/core_catalog/bindings/document.lm2#L100409):**

  ```lm2
  document\pdf\pdfio\pdfioDictSetNumber(input_dict input_key input_value)
  ```

  **Реализация C:** [pdfio-dict.c:924](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-924)

  Источник: [pdfio.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-180) · [Адаптер LMX: document.lm2:100400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100400) · [pdfio-dict.c:924](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-924)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_a592f32ef6534d33).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:180 (pdfio: pdfioDictSetNumber)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-180) · [Адаптер LMX: document.lm2:100400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100400)

- [`document\pdf\pdfioDictSetObj`](../../docs/core_catalog/bindings/document.lm2#L100479)

  **Форма вызова [`pdfioDictSetObj`](../../docs/core_catalog/bindings/document.lm2#L100479):**

  ```lm2
  document\pdf\pdfio\pdfioDictSetObj(input_dict input_key input_value)
  ```

  **Реализация C:** [pdfio-dict.c:948](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-948)

  Источник: [pdfio.h:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-181) · [Адаптер LMX: document.lm2:100470](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100470) · [pdfio-dict.c:948](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-948)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_cebb6605eb8c13ba).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:181 (pdfio: pdfioDictSetObj)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-181) · [Адаптер LMX: document.lm2:100470](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100470)

### Потоки содержимого

| Аргументы | Назначение и использование |
| --- | --- |
| `st` | Документ, страница, PDF-объект, словарь/массив, поток содержимого или шрифт. Эти объекты создаются в контексте соответствующего документа. |
| `buffer`, `bytes`, `bufsize`, `s`, `format`, `varargs` | Читаемые/записываемые байты и длина, либо строка/формат вывода. Поток хранит текущую позицию между последовательными вызовами. |

- [`document\pdf\pdfioStreamClose`](../../docs/core_catalog/bindings/document.lm2#L102246)

  **Форма вызова [`pdfioStreamClose`](../../docs/core_catalog/bindings/document.lm2#L102246):**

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

  Источник: [pdfio.h:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-244) · [Адаптер LMX: document.lm2:102191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102191)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_b25329a67df41f71).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:244 (pdfio: pdfioStreamClose)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-244) · [Адаптер LMX: document.lm2:102191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102191)

- [`document\pdf\pdfioStreamConsume`](../../docs/core_catalog/bindings/document.lm2#L101661)

  **Форма вызова [`pdfioStreamConsume`](../../docs/core_catalog/bindings/document.lm2#L101661):**

  ```lm2
  document\pdf\pdfio\pdfioStreamConsume(input_st input_bytes)
  ```

  **Реализация C:** [pdfio-stream.c:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=ru#line-347)

  Источник: [pdfio.h:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-245) · [Адаптер LMX: document.lm2:101654](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101654) · [pdfio-stream.c:348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=ru#line-348)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_73b1d76620870f54).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:245 (pdfio: pdfioStreamConsume)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-245) · [Адаптер LMX: document.lm2:101654](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101654)

- [`document\pdf\pdfioStreamGetToken`](../../docs/core_catalog/bindings/document.lm2#L101649)

  **Форма вызова [`pdfioStreamGetToken`](../../docs/core_catalog/bindings/document.lm2#L101649):**

  ```lm2
  document\pdf\pdfio\pdfioStreamGetToken(input_st input_buffer input_bufsize)
  ```

  **Реализация C:** [pdfio-stream.c:395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=ru#line-395)

  Источник: [pdfio.h:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-246) · [Адаптер LMX: document.lm2:101640](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101640) · [pdfio-stream.c:397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=ru#line-397)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_a2721e1c2d10c5d6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:246 (pdfio: pdfioStreamGetToken)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-246) · [Адаптер LMX: document.lm2:101640](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101640)

- [`document\pdf\pdfioStreamPeek`](../../docs/core_catalog/bindings/document.lm2#L101628)

  **Форма вызова [`pdfioStreamPeek`](../../docs/core_catalog/bindings/document.lm2#L101628):**

  ```lm2
  document\pdf\pdfio\pdfioStreamPeek(input_st input_buffer input_bytes)
  ```

  **Реализация C:** [pdfio-stream.c:661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=ru#line-661)

  Источник: [pdfio.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-247) · [Адаптер LMX: document.lm2:101619](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101619) · [pdfio-stream.c:662](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=ru#line-662)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_f1b50d6a0e77034a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:247 (pdfio: pdfioStreamPeek)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-247) · [Адаптер LMX: document.lm2:101619](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101619)

- [`document\pdf\pdfioStreamPrintf`](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_fe9c9099165e144e)

  **Форма вызова `pdfioStreamPrintf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [pdfio-stream.c:712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=ru#line-712)

  Источник: [pdfio.h:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-248) · [Описание LMX: pdf_extra_pdfio.lmx:242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fpdf_extra_pdfio.lmx&lang=ru#line-242) · [pdfio-stream.c:714](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=ru#line-714)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_fe9c9099165e144e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:248 (pdfio: pdfioStreamPrintf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-248) · [Описание LMX: pdf_extra_pdfio.lmx:242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fpdf_extra_pdfio.lmx&lang=ru#line-242)

- [`document\pdf\pdfioStreamPuts`](../../docs/core_catalog/bindings/document.lm2#L101099)

  **Форма вызова [`pdfioStreamPuts`](../../docs/core_catalog/bindings/document.lm2#L101099):**

  ```lm2
  document\pdf\pdfio\pdfioStreamPuts(input_st input_s)
  ```

  **Реализация C:** [pdfio-stream.c:760](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=ru#line-760)

  Источник: [pdfio.h:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-250) · [Адаптер LMX: document.lm2:101092](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101092) · [pdfio-stream.c:761](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=ru#line-761)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_be635a34b8fe5100).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:250 (pdfio: pdfioStreamPuts)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-250) · [Адаптер LMX: document.lm2:101092](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101092)

- [`document\pdf\pdfioStreamRead`](../../docs/core_catalog/bindings/document.lm2#L101635)

  **Форма вызова [`pdfioStreamRead`](../../docs/core_catalog/bindings/document.lm2#L101635):**

  ```lm2
  document\pdf\pdfio\pdfioStreamRead(input_st input_buffer input_bytes)
  ```

  **Реализация C:** [pdfio-stream.c:780](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=ru#line-780)

  Источник: [pdfio.h:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-251) · [Адаптер LMX: document.lm2:101619](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101619) · [pdfio-stream.c:782](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=ru#line-782)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_37f9b05a7022d43a).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:251 (pdfio: pdfioStreamRead)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-251) · [Адаптер LMX: document.lm2:101619](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101619)

- [`document\pdf\pdfioStreamWrite`](../../docs/core_catalog/bindings/document.lm2#L101159)

  **Форма вызова [`pdfioStreamWrite`](../../docs/core_catalog/bindings/document.lm2#L101159):**

  ```lm2
  document\pdf\pdfio\pdfioStreamWrite(input_st input_buffer input_bytes)
  ```

  **Реализация C:** [pdfio-stream.c:846](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=ru#line-846)

  Источник: [pdfio.h:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-252) · [Адаптер LMX: document.lm2:101150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101150) · [pdfio-stream.c:848](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=ru#line-848)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_b62dbe94266a35d7).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:252 (pdfio: pdfioStreamWrite)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-252) · [Адаптер LMX: document.lm2:101150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101150)

### Геометрия и состояние содержимого

| Аргументы | Назначение и использование |
| --- | --- |
| `st`, `pdf`, `page`, `dict` | Документ, страница, PDF-объект, словарь/массив, поток содержимого или шрифт. Эти объекты создаются в контексте соответствующего документа. |
| `width`, `x`, `y`, `x1`, `y1`, `x2`, `y2`, `tx` | Координаты и размеры в пространстве страницы PDF. Display_width/display_height задают размер размещения изображения отдельно от его пиксельных размеров. |
| `colour`, `fill_colour`, `border_width`, `xradius`, `yradius`, `m`, `sx`, `sy` | Цвета обводки/заливки, толщина и геометрия контура. Матрица/масштабы меняют координаты, even_odd выбирает правило заливки. |

- [`document\pdf\pdf_add_cubic_bezier`](../../docs/core_catalog/bindings/document.lm2#L99523)

  Добавьте в документ кубическую кривую Безье

  **Результат:** 0 в случае успеха, < 0 в случае неудачи.

  **Форма вызова [`pdf_add_cubic_bezier`](../../docs/core_catalog/bindings/document.lm2#L99523):**

  ```lm2
  document\pdf\pdfgen\pdf_add_cubic_bezier(input_pdf input_page input_x1 input_y1 input_x2 input_y2 input_xq1 input_yq1 input_xq2 input_yq2 input_width input_colour)
  ```

  **Реализация C:** [pdfgen.c:1805](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-1805)

  Источник: [pdfgen.h:335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-335) · [Адаптер LMX: document.lm2:99502](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99502) · [pdfgen.h:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-351) · [Адаптер LMX: document.lm2:99502](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99502)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_pdfgen.ru.md#method-capi_1a17667a1f85af20).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfgen.h:351 (pdfgen: pdf_add_cubic_bezier)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-351) · [Адаптер LMX: document.lm2:99502](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99502)

- [`document\pdf\pdf_add_ellipse`](../../docs/core_catalog/bindings/document.lm2#L99569)

  Добавьте эллипс в документ

  **Результат:** 0 в случае успеха, < 0 в случае неудачи.

  **Форма вызова [`pdf_add_ellipse`](../../docs/core_catalog/bindings/document.lm2#L99569):**

  ```lm2
  document\pdf\pdfgen\pdf_add_ellipse(input_pdf input_page input_x input_y input_xradius input_yradius input_width input_colour input_fill_colour)
  ```

  **Реализация C:** [pdfgen.c:1899](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-1899)

  Источник: [pdfgen.h:391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-391) · [Адаптер LMX: document.lm2:99551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99551) · [pdfgen.h:404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-404) · [Адаптер LMX: document.lm2:99551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99551)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_pdfgen.ru.md#method-capi_f413221b3703a0f5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfgen.h:404 (pdfgen: pdf_add_ellipse)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-404) · [Адаптер LMX: document.lm2:99551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99551)

- [`document\pdf\pdf_add_polygon`](../../docs/core_catalog/bindings/document.lm2#L99480)

  Добавьте контурный многоугольник в документ

  **Результат:** 0 в случае успеха, < 0 в случае неудачи.

  **Форма вызова [`pdf_add_polygon`](../../docs/core_catalog/bindings/document.lm2#L99480):**

  ```lm2
  document\pdf\pdfgen\pdf_add_polygon(input_pdf input_page input_x input_y input_count input_border_width input_colour)
  ```

  **Реализация C:** [pdfgen.c:1992](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-1992)

  Источник: [pdfgen.h:456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-456) · [Адаптер LMX: document.lm2:99449](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99449) · [pdfgen.h:467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-467) · [Адаптер LMX: document.lm2:99449](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99449)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_pdfgen.ru.md#method-capi_989a3135dd634eb5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfgen.h:467 (pdfgen: pdf_add_polygon)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-467) · [Адаптер LMX: document.lm2:99449](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99449)

- [`document\pdf\pdf_add_quadratic_bezier`](../../docs/core_catalog/bindings/document.lm2#L99593)

  Добавьте в документ квадратичную кривую Безье

  **Результат:** 0 в случае успеха, < 0 в случае неудачи.

  **Форма вызова [`pdf_add_quadratic_bezier`](../../docs/core_catalog/bindings/document.lm2#L99593):**

  ```lm2
  document\pdf\pdfgen\pdf_add_quadratic_bezier(input_pdf input_page input_x1 input_y1 input_x2 input_y2 input_xq1 input_yq1 input_width input_colour)
  ```

  **Реализация C:** [pdfgen.c:1827](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-1827)

  Источник: [pdfgen.h:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-356) · [Адаптер LMX: document.lm2:99574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99574) · [pdfgen.h:370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-370) · [Адаптер LMX: document.lm2:99574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99574)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_pdfgen.ru.md#method-capi_7c342e1cfffe64f3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfgen.h:370 (pdfgen: pdf_add_quadratic_bezier)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-370) · [Адаптер LMX: document.lm2:99574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99574)

- [`document\pdf\pdfioContentBeginMarked`](../../docs/core_catalog/bindings/document.lm2#L101145)

  PDF function рисования контента...

  **Форма вызова [`pdfioContentBeginMarked`](../../docs/core_catalog/bindings/document.lm2#L101145):**

  ```lm2
  document\pdf\pdfio\pdfioContentBeginMarked(input_st input_tag input_dict)
  ```

  **Реализация C:** [pdfio-content.c:484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-484)

  Источник: [pdfio-content.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-71) · [Адаптер LMX: document.lm2:101135](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101135) · [pdfio-content.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-72) · [Адаптер LMX: document.lm2:101135](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101135)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_fe05d65dab9bdebe).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:72 (pdfio: pdfioContentBeginMarked)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-72) · [Адаптер LMX: document.lm2:101135](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101135)

- [`document\pdf\pdfioContentEndMarked`](../../docs/core_catalog/bindings/document.lm2#L102196)

  **Форма вызова [`pdfioContentEndMarked`](../../docs/core_catalog/bindings/document.lm2#L102196):**

  ```lm2
  document\pdf\pdfio\pdfioContentEndMarked(input_st)
  ```

  **Реализация C:** [pdfio-content.c:567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-567)

  Источник: [pdfio-content.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-75) · [Адаптер LMX: document.lm2:102191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102191) · [pdfio-content.c:568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-568)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_2931cb3a9b38fa9b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:75 (pdfio: pdfioContentEndMarked)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-75) · [Адаптер LMX: document.lm2:102191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102191)

- [`document\pdf\pdfioContentMatrixConcat`](../../docs/core_catalog/bindings/document.lm2#L101596)

  **Форма вызова [`pdfioContentMatrixConcat`](../../docs/core_catalog/bindings/document.lm2#L101596):**

  ```lm2
  document\pdf\pdfio\pdfioContentMatrixConcat(input_st input_m)
  ```

  **Реализация C:** [pdfio-content.c:606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-606)

  Источник: [pdfio-content.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-78) · [Адаптер LMX: document.lm2:101589](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101589) · [pdfio-content.c:608](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-608)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_e76f9d4d5575d852).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:78 (pdfio: pdfioContentMatrixConcat)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-78) · [Адаптер LMX: document.lm2:101589](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101589)

- [`document\pdf\pdfioContentMatrixScale`](../../docs/core_catalog/bindings/document.lm2#L101296)

  **Форма вызова [`pdfioContentMatrixScale`](../../docs/core_catalog/bindings/document.lm2#L101296):**

  ```lm2
  document\pdf\pdfio\pdfioContentMatrixScale(input_st input_sx input_sy)
  ```

  **Реализация C:** [pdfio-content.c:638](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-638)

  Источник: [pdfio-content.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-80) · [Адаптер LMX: document.lm2:101288](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101288) · [pdfio-content.c:639](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-639)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_a35cc59cd2011c96).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:80 (pdfio: pdfioContentMatrixScale)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-80) · [Адаптер LMX: document.lm2:101288](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101288)

- [`document\pdf\pdfioContentMatrixTranslate`](../../docs/core_catalog/bindings/document.lm2#L101308)

  **Форма вызова [`pdfioContentMatrixTranslate`](../../docs/core_catalog/bindings/document.lm2#L101308):**

  ```lm2
  document\pdf\pdfio\pdfioContentMatrixTranslate(input_st input_tx input_ty)
  ```

  **Реализация C:** [pdfio-content.c:652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-652)

  Источник: [pdfio-content.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-81) · [Адаптер LMX: document.lm2:101300](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101300) · [pdfio-content.c:653](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-653)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_f3e2895601f52d91).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:81 (pdfio: pdfioContentMatrixTranslate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-81) · [Адаптер LMX: document.lm2:101300](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101300)

- [`document\pdf\pdfioContentRestore`](../../docs/core_catalog/bindings/document.lm2#L102211)

  **Форма вызова [`pdfioContentRestore`](../../docs/core_catalog/bindings/document.lm2#L102211):**

  ```lm2
  document\pdf\pdfio\pdfioContentRestore(input_st)
  ```

  **Реализация C:** [pdfio-content.c:785](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-785)

  Источник: [pdfio-content.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-90) · [Адаптер LMX: document.lm2:102191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102191) · [pdfio-content.c:786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-786)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_b98461d5b6852b6d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:90 (pdfio: pdfioContentRestore)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-90) · [Адаптер LMX: document.lm2:102191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102191)

- [`document\pdf\pdfioContentSave`](../../docs/core_catalog/bindings/document.lm2#L102216)

  **Форма вызова [`pdfioContentSave`](../../docs/core_catalog/bindings/document.lm2#L102216):**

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

  Источник: [pdfio-content.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-91) · [Адаптер LMX: document.lm2:102191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102191)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_4f83d7353c43eb0f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:91 (pdfio: pdfioContentSave)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-91) · [Адаптер LMX: document.lm2:102191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102191)

- [`document\pdf\pdfioContentSetFlatness`](../../docs/core_catalog/bindings/document.lm2#L101182)

  **Форма вызова [`pdfioContentSetFlatness`](../../docs/core_catalog/bindings/document.lm2#L101182):**

  ```lm2
  document\pdf\pdfio\pdfioContentSetFlatness(input_st input_f)
  ```

  **Реализация C:** [pdfio-content.c:916](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-916)

  Источник: [pdfio-content.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-99) · [Адаптер LMX: document.lm2:101175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101175) · [pdfio-content.c:918](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-918)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_717bc506cd33f850).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:99 (pdfio: pdfioContentSetFlatness)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-99) · [Адаптер LMX: document.lm2:101175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101175)

- [`document\pdf\pdfioContentSetMiterLimit`](../../docs/core_catalog/bindings/document.lm2#L101233)

  **Форма вызова [`pdfioContentSetMiterLimit`](../../docs/core_catalog/bindings/document.lm2#L101233):**

  ```lm2
  document\pdf\pdfio\pdfioContentSetMiterLimit(input_st input_limit)
  ```

  **Реализация C:** [pdfio-content.c:968](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-968)

  Источник: [pdfio-content.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-103) · [Адаптер LMX: document.lm2:101226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101226) · [pdfio-content.c:970](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-970)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_6dbd35187854ac98).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:103 (pdfio: pdfioContentSetMiterLimit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-103) · [Адаптер LMX: document.lm2:101226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101226)

### Шрифты и вспомогательные данные

| Аргументы | Назначение и использование |
| --- | --- |
| `font` | Документ, страница, PDF-объект, словарь/массив, поток содержимого или шрифт. Эти объекты создаются в контексте соответствующего документа. |
| `err_cb`, `err_data`, `filename`, `data`, `data_size` | Файл или байтовое содержимое и callbacks ввода-вывода, ошибок/пароля. Пользовательское состояние передаётся вместе с каждым callback. |
| `font`, `s`, `size` | Шрифт, текст, размер и параметры расположения. Wrap_width ограничивает перенос, align выбирает выравнивание, text_width принимает рассчитанную ширину. |

- [`document\pdf\ttfCreate`](../../docs/core_catalog/bindings/document.lm2#L99986)

  function...

  **Форма вызова [`ttfCreate`](../../docs/core_catalog/bindings/document.lm2#L99986):**

  ```lm2
  document\pdf\pdfio\ttfCreate(input_filename input_idx input_err_cb input_err_data)
  ```

  **Реализация C:** [ttf.c:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-342)

  Источник: [ttf.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-79) · [Адаптер LMX: document.lm2:99974](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99974) · [ttf.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-83) · [Адаптер LMX: document.lm2:99974](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99974)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_7cc0b7c7aa248637).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: ttf.h:83 (pdfio: ttfCreate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-83) · [Адаптер LMX: document.lm2:99974](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99974)

- [`document\pdf\ttfCreateData`](../../docs/core_catalog/bindings/document.lm2#L100003)

  **Форма вызова [`ttfCreateData`](../../docs/core_catalog/bindings/document.lm2#L100003):**

  ```lm2
  document\pdf\pdfio\ttfCreateData(input_data input_data_size input_idx input_err_cb input_err_data)
  ```

  **Реализация C:** [ttf.c:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-390)

  Источник: [ttf.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-84) · [Адаптер LMX: document.lm2:99991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99991) · [ttf.c:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-390)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_ca483cd1b5c50341).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: ttf.h:84 (pdfio: ttfCreateData)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-84) · [Адаптер LMX: document.lm2:99991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99991)

- [`document\pdf\ttfDelete`](../../docs/core_catalog/bindings/document.lm2#L102367)

  **Форма вызова [`ttfDelete`](../../docs/core_catalog/bindings/document.lm2#L102367):**

  ```lm2
  document\pdf\pdfio\ttfDelete(input_font)
  ```

  **Реализация C:** [ttf.c:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-415)

  Источник: [ttf.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-85) · [Адаптер LMX: document.lm2:102363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102363)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_ebe7fc22008a296f).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: ttf.h:85 (pdfio: ttfDelete)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-85) · [Адаптер LMX: document.lm2:102363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102363)

- [`document\pdf\ttfGetAscent`](../../docs/core_catalog/bindings/document.lm2#L102289)

  **Форма вызова [`ttfGetAscent`](../../docs/core_catalog/bindings/document.lm2#L102289):**

  ```lm2
  document\pdf\pdfio\ttfGetAscent(input_font)
  ```

  **Реализация C:** [ttf.c:452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-452)

  Источник: [ttf.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-86) · [Адаптер LMX: document.lm2:102284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102284)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_507901e4d377d1b0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: ttf.h:86 (pdfio: ttfGetAscent)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-86) · [Адаптер LMX: document.lm2:102284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102284)

- [`document\pdf\ttfGetBounds`](../../docs/core_catalog/bindings/document.lm2#L101713)

  **Форма вызова [`ttfGetBounds`](../../docs/core_catalog/bindings/document.lm2#L101713):**

  ```lm2
  document\pdf\pdfio\ttfGetBounds(input_font input_bounds)
  ```

  **Реализация C:** [ttf.c:467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-467)

  Источник: [ttf.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-87) · [Адаптер LMX: document.lm2:101706](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101706) · [ttf.c:468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-468)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_3a08f36611769fa8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: ttf.h:87 (pdfio: ttfGetBounds)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-87) · [Адаптер LMX: document.lm2:101706](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101706)

- [`document\pdf\ttfGetCMap`](../../docs/core_catalog/bindings/document.lm2#L101701)

  **Форма вызова [`ttfGetCMap`](../../docs/core_catalog/bindings/document.lm2#L101701):**

  ```lm2
  document\pdf\pdfio\ttfGetCMap(input_font input_num_cmap)
  ```

  **Реализация C:** [ttf.c:504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-504)

  Источник: [ttf.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-88) · [Адаптер LMX: document.lm2:101694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101694) · [ttf.c:504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-504)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_76b2cc8cc8b4439f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: ttf.h:88 (pdfio: ttfGetCMap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-88) · [Адаптер LMX: document.lm2:101694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101694)

- [`document\pdf\ttfGetCopyright`](../../docs/core_catalog/bindings/document.lm2#L102256)

  **Форма вызова [`ttfGetCopyright`](../../docs/core_catalog/bindings/document.lm2#L102256):**

  ```lm2
  document\pdf\pdfio\ttfGetCopyright(input_font)
  ```

  **Реализация C:** [ttf.c:526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-526)

  Источник: [ttf.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-90) · [Адаптер LMX: document.lm2:102251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102251)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_913a7cbf7661a70c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: ttf.h:90 (pdfio: ttfGetCopyright)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-90) · [Адаптер LMX: document.lm2:102251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102251)

- [`document\pdf\ttfGetDescent`](../../docs/core_catalog/bindings/document.lm2#L102299)

  **Форма вызова [`ttfGetDescent`](../../docs/core_catalog/bindings/document.lm2#L102299):**

  ```lm2
  document\pdf\pdfio\ttfGetDescent(input_font)
  ```

  **Реализация C:** [ttf.c:537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-537)

  Источник: [ttf.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-91) · [Адаптер LMX: document.lm2:102284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102284)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_ea56518d38e0bb4c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: ttf.h:91 (pdfio: ttfGetDescent)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-91) · [Адаптер LMX: document.lm2:102284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102284)

- [`document\pdf\ttfGetExtents`](../../docs/core_catalog/bindings/document.lm2#L101677)

  **Форма вызова [`ttfGetExtents`](../../docs/core_catalog/bindings/document.lm2#L101677):**

  ```lm2
  document\pdf\pdfio\ttfGetExtents(input_font input_size input_s input_extents)
  ```

  **Реализация C:** [ttf.c:554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-554)

  Источник: [ttf.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-92) · [Адаптер LMX: document.lm2:101666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101666) · [ttf.c:558](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-558)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_486997861e5fab56).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Типографика](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: ttf.h:92 (pdfio: ttfGetExtents)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-92) · [Адаптер LMX: document.lm2:101666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101666)

- [`document\pdf\ttfGetFamily`](../../docs/core_catalog/bindings/document.lm2#L102261)

  **Форма вызова [`ttfGetFamily`](../../docs/core_catalog/bindings/document.lm2#L102261):**

  ```lm2
  document\pdf\pdfio\ttfGetFamily(input_font)
  ```

  **Реализация C:** [ttf.c:650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-650)

  Источник: [ttf.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-93) · [Адаптер LMX: document.lm2:102251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102251)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_757474180b249c6d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: ttf.h:93 (pdfio: ttfGetFamily)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-93) · [Адаптер LMX: document.lm2:102251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102251)

- [`document\pdf\ttfGetItalicAngle`](../../docs/core_catalog/bindings/document.lm2#L102280)

  **Форма вызова [`ttfGetItalicAngle`](../../docs/core_catalog/bindings/document.lm2#L102280):**

  ```lm2
  document\pdf\pdfio\ttfGetItalicAngle(input_font)
  ```

  **Реализация C:** [ttf.c:661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-661)

  Источник: [ttf.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-94) · [Адаптер LMX: document.lm2:102275](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102275)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_67c414ed3a794da3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: ttf.h:94 (pdfio: ttfGetItalicAngle)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-94) · [Адаптер LMX: document.lm2:102275](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102275)

- [`document\pdf\ttfGetPostScriptName`](../../docs/core_catalog/bindings/document.lm2#L102266)

  **Форма вызова [`ttfGetPostScriptName`](../../docs/core_catalog/bindings/document.lm2#L102266):**

  ```lm2
  document\pdf\pdfio\ttfGetPostScriptName(input_font)
  ```

  **Реализация C:** [ttf.c:705](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-705)

  Источник: [ttf.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-98) · [Адаптер LMX: document.lm2:102251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102251) · [ttf.c:706](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-706)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_0fc0d18ddc682644).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: ttf.h:98 (pdfio: ttfGetPostScriptName)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-98) · [Адаптер LMX: document.lm2:102251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102251)

- [`document\pdf\ttfGetStretch`](../../docs/core_catalog/bindings/document.lm2#L102341)

  **Форма вызова [`ttfGetStretch`](../../docs/core_catalog/bindings/document.lm2#L102341):**

  ```lm2
  document\pdf\pdfio\ttfGetStretch(input_font)
  ```

  **Реализация C:** [ttf.c:717](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-717)

  Источник: [ttf.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-99) · [Адаптер LMX: document.lm2:102336](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102336)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_5e93d65b5c61f2d6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: ttf.h:99 (pdfio: ttfGetStretch)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-99) · [Адаптер LMX: document.lm2:102336](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102336)

- [`document\pdf\ttfGetStyle`](../../docs/core_catalog/bindings/document.lm2#L102350)

  **Форма вызова [`ttfGetStyle`](../../docs/core_catalog/bindings/document.lm2#L102350):**

  ```lm2
  document\pdf\pdfio\ttfGetStyle(input_font)
  ```

  **Реализация C:** [ttf.c:728](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-728)

  Источник: [ttf.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-100) · [Адаптер LMX: document.lm2:102345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102345)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_59d3d98e69266d4c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: ttf.h:100 (pdfio: ttfGetStyle)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-100) · [Адаптер LMX: document.lm2:102345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102345)

- [`document\pdf\ttfGetVersion`](../../docs/core_catalog/bindings/document.lm2#L102271)

  **Форма вызова [`ttfGetVersion`](../../docs/core_catalog/bindings/document.lm2#L102271):**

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

  Источник: [ttf.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-101) · [Адаптер LMX: document.lm2:102251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102251)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_fe09e61d9d12d481).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: ttf.h:101 (pdfio: ttfGetVersion)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-101) · [Адаптер LMX: document.lm2:102251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102251)

- [`document\pdf\ttfGetWeight`](../../docs/core_catalog/bindings/document.lm2#L102359)

  **Форма вызова [`ttfGetWeight`](../../docs/core_catalog/bindings/document.lm2#L102359):**

  ```lm2
  document\pdf\pdfio\ttfGetWeight(input_font)
  ```

  **Реализация C:** [ttf.c:750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-750)

  Источник: [ttf.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-103) · [Адаптер LMX: document.lm2:102354](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102354)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_58213007a1871420).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: ttf.h:103 (pdfio: ttfGetWeight)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-103) · [Адаптер LMX: document.lm2:102354](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102354)

- [`document\pdf\ttfIsFixedPitch`](../../docs/core_catalog/bindings/document.lm2#L102323)

  **Форма вызова [`ttfIsFixedPitch`](../../docs/core_catalog/bindings/document.lm2#L102323):**

  ```lm2
  document\pdf\pdfio\ttfIsFixedPitch(input_font)
  ```

  **Реализация C:** [ttf.c:796](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-796)

  Источник: [ttf.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-105) · [Адаптер LMX: document.lm2:102318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102318)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_977f09f213b685a7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: ttf.h:105 (pdfio: ttfIsFixedPitch)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-105) · [Адаптер LMX: document.lm2:102318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102318)

<a id="purpose-pages"></a>
## Страницы и размеры

Страницу создают с размерами и областью содержимого, затем добавляют в документ. Номер страницы, её ширина и высота относятся к странице; размер PDF-массива считает элементы отдельного объекта.

| Аргументы | Назначение и использование |
| --- | --- |
| `pdf`, `page`, `font`, `dict`, `a`, `st` | Документ, страница, PDF-объект, словарь/массив, поток содержимого или шрифт. Эти объекты создаются в контексте соответствующего документа. |
| `width`, `height` | Координаты и размеры в пространстве страницы PDF. Display_width/display_height задают размер размещения изображения отдельно от его пиксельных размеров. |
| `n`, `srcpage`, `dict`, `degrees`, `decode`, `ch` | Номер/исходная страница, словарь параметров и угол поворота. Decode выбирает декодирование открываемого потока страницы, ch используется для ширины символа. |

- [`document\pdf\pdf_append_page`](../../docs/core_catalog/bindings/document.lm2#L99815)

  Добавить новую страницу в данный PDF-файл

  **Результат:** новый object страницы

  **Форма вызова [`pdf_append_page`](../../docs/core_catalog/bindings/document.lm2#L99815):**

  ```lm2
  document\pdf\pdfgen\pdf_append_page(input_pdf)
  ```

  **Реализация C:** [pdfgen.c:816](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-816)

  Источник: [pdfgen.h:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-251) · [Адаптер LMX: document.lm2:99808](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99808) · [pdfgen.h:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-256) · [Адаптер LMX: document.lm2:99808](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99808)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_pdfgen.ru.md#method-capi_268c763fd31be329).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfgen.h:256 (pdfgen: pdf_append_page)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-256) · [Адаптер LMX: document.lm2:99808](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99808)

- [`document\pdf\pdf_height`](../../docs/core_catalog/bindings/document.lm2#L99796)

  Получает высоту документа PDF.

  **Результат:** высота документа PDF (в пунктах)

  **Форма вызова [`pdf_height`](../../docs/core_catalog/bindings/document.lm2#L99796):**

  ```lm2
  document\pdf\pdfgen\pdf_height(input_pdf)
  ```

  <a id="worked-capi_0664010e65fe2217"></a>
  **Пример на LMX · `pdf_height`**

  Измерим отклонение результата `pdf_height` от опорного значения `reference`.

  ```lm2
  float: observed := document\pdf\pdfgen\pdf_height(pdf), difference := observed - reference
  ```

  Знак разности показывает направление отклонения. Например, для 2,5 и 2 получим 0,5.

  **Реализация C:** [pdfgen.c:758](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-758)

  Источник: [pdfgen.h:237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-237) · [Адаптер LMX: document.lm2:99789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99789) · [pdfgen.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-242) · [Адаптер LMX: document.lm2:99789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99789)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_pdfgen.ru.md#method-capi_0664010e65fe2217).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfgen.h:242 (pdfgen: pdf_height)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-242) · [Адаптер LMX: document.lm2:99789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99789)

- [`document\pdf\pdf_page_set_size`](../../docs/core_catalog/bindings/document.lm2#L99497)

  Отрегулируйте ширину/высоту конкретной страницы

  **Результат:** < 0 в случае неудачи, 0 в случае успеха.

  **Форма вызова [`pdf_page_set_size`](../../docs/core_catalog/bindings/document.lm2#L99497):**

  ```lm2
  document\pdf\pdfgen\pdf_page_set_size(input_pdf input_page input_width input_height)
  ```

  **Реализация C:** [pdfgen.c:831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-831)

  Источник: [pdfgen.h:258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-258) · [Адаптер LMX: document.lm2:99485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99485) · [pdfgen.h:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-266) · [Адаптер LMX: document.lm2:99485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99485)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_pdfgen.ru.md#method-capi_6c560ee1679af1ca).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfgen.h:266 (pdfgen: pdf_page_set_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-266) · [Адаптер LMX: document.lm2:99485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99485)

- [`document\pdf\pdf_width`](../../docs/core_catalog/bindings/document.lm2#L99803)

  Получает ширину документа PDF.

  **Результат:** ширина документа PDF (в пунктах)

  **Форма вызова [`pdf_width`](../../docs/core_catalog/bindings/document.lm2#L99803):**

  ```lm2
  document\pdf\pdfgen\pdf_width(input_pdf)
  ```

  **Реализация C:** [pdfgen.c:753](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-753)

  Источник: [pdfgen.h:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-244) · [Адаптер LMX: document.lm2:99789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99789) · [pdfgen.h:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-249) · [Адаптер LMX: document.lm2:99789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99789)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_pdfgen.ru.md#method-capi_69504dbf1022ce9e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfgen.h:249 (pdfgen: pdf_width)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-249) · [Адаптер LMX: document.lm2:99789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99789)

- [`document\pdf\pdfioArrayGetSize`](../../docs/core_catalog/bindings/document.lm2#L101951)

  **Форма вызова [`pdfioArrayGetSize`](../../docs/core_catalog/bindings/document.lm2#L101951):**

  ```lm2
  document\pdf\pdfio\pdfioArrayGetSize(input_a)
  ```

  **Реализация C:** [pdfio-array.c:545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-545)

  Источник: [pdfio.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-151) · [Адаптер LMX: document.lm2:101946](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101946)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_98004f45defe6c26).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:151 (pdfio: pdfioArrayGetSize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-151) · [Адаптер LMX: document.lm2:101946](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101946)

- [`document\pdf\pdfioContentMatrixRotate`](../../docs/core_catalog/bindings/document.lm2#L101171)

  **Форма вызова [`pdfioContentMatrixRotate`](../../docs/core_catalog/bindings/document.lm2#L101171):**

  ```lm2
  document\pdf\pdfio\pdfioContentMatrixRotate(input_st input_degrees)
  ```

  **Реализация C:** [pdfio-content.c:619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-619)

  Источник: [pdfio-content.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-79) · [Адаптер LMX: document.lm2:101164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101164) · [pdfio-content.c:621](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-621)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_2403ecd85f2ab93d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:79 (pdfio: pdfioContentMatrixRotate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-79) · [Адаптер LMX: document.lm2:101164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101164)

- [`document\pdf\pdfioFileCreatePage`](../../docs/core_catalog/bindings/document.lm2#L100857)

  TODO: Добавить номер, array, string и т. д. версии pdfioFileCreateObject?

  **Форма вызова [`pdfioFileCreatePage`](../../docs/core_catalog/bindings/document.lm2#L100857):**

  ```lm2
  document\pdf\pdfio\pdfioFileCreatePage(input_pdf input_dict)
  ```

  **Реализация C:** [pdfio-file.c:513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-513)

  Источник: [pdfio.h:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-193) · [Адаптер LMX: document.lm2:100849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100849) · [pdfio.h:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-194) · [Адаптер LMX: document.lm2:100849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100849)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_74341e051cc26654).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:194 (pdfio: pdfioFileCreatePage)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-194) · [Адаптер LMX: document.lm2:100849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100849)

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

- [`document\pdf\pdfioFileGetNumPages`](../../docs/core_catalog/bindings/document.lm2#L102073)

  **Форма вызова [`pdfioFileGetNumPages`](../../docs/core_catalog/bindings/document.lm2#L102073):**

  ```lm2
  document\pdf\pdfio\pdfioFileGetNumPages(input_pdf)
  ```

  **Реализация C:** [pdfio-file.c:965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-965)

  Источник: [pdfio.h:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-208) · [Адаптер LMX: document.lm2:102063](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102063)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_0f84f2a6e707f7fe).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:208 (pdfio: pdfioFileGetNumPages)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-208) · [Адаптер LMX: document.lm2:102063](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102063)

- [`document\pdf\pdfioFileGetPage`](../../docs/core_catalog/bindings/document.lm2#L100922)

  **Форма вызова [`pdfioFileGetPage`](../../docs/core_catalog/bindings/document.lm2#L100922):**

  ```lm2
  document\pdf\pdfio\pdfioFileGetPage(input_pdf input_n)
  ```

  **Реализация C:** [pdfio-file.c:991](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-991)

  Источник: [pdfio.h:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-210) · [Адаптер LMX: document.lm2:100909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100909) · [pdfio-file.c:992](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-992)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_2ab1f53e766b754d).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:210 (pdfio: pdfioFileGetPage)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-210) · [Адаптер LMX: document.lm2:100909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100909)

- [`document\pdf\pdfioPageCopy`](../../docs/core_catalog/bindings/document.lm2#L100904)

  **Форма вызова [`pdfioPageCopy`](../../docs/core_catalog/bindings/document.lm2#L100904):**

  ```lm2
  document\pdf\pdfio\pdfioPageCopy(input_pdf input_srcpage)
  ```

  **Реализация C:** [pdfio-page.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-page.c&lang=ru#line-25)

  Источник: [pdfio.h:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-240) · [Адаптер LMX: document.lm2:100897](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100897) · [pdfio-page.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-page.c&lang=ru#line-25)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_3083fee127addc05).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:240 (pdfio: pdfioPageCopy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-240) · [Адаптер LMX: document.lm2:100897](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100897)

- [`document\pdf\pdfioPageGetNumStreams`](../../docs/core_catalog/bindings/document.lm2#L102186)

  **Форма вызова [`pdfioPageGetNumStreams`](../../docs/core_catalog/bindings/document.lm2#L102186):**

  ```lm2
  document\pdf\pdfio\pdfioPageGetNumStreams(input_page)
  ```

  **Реализация C:** [pdfio-page.c:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-page.c&lang=ru#line-141)

  Источник: [pdfio.h:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-241) · [Адаптер LMX: document.lm2:102181](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102181) · [pdfio-page.c:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-page.c&lang=ru#line-142)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_1e072020267469b5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:241 (pdfio: pdfioPageGetNumStreams)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-241) · [Адаптер LMX: document.lm2:102181](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102181)

- [`document\pdf\pdfioPageOpenStream`](../../docs/core_catalog/bindings/document.lm2#L101070)

  **Форма вызова [`pdfioPageOpenStream`](../../docs/core_catalog/bindings/document.lm2#L101070):**

  ```lm2
  document\pdf\pdfio\pdfioPageOpenStream(input_page input_n input_decode)
  ```

  **Реализация C:** [pdfio-page.c:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-page.c&lang=ru#line-162)

  Источник: [pdfio.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-242) · [Адаптер LMX: document.lm2:101061](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101061) · [pdfio-page.c:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-page.c&lang=ru#line-165)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_efb75499db865525).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:242 (pdfio: pdfioPageOpenStream)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-242) · [Адаптер LMX: document.lm2:101061](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101061)

- [`document\pdf\ttfGetCapHeight`](../../docs/core_catalog/bindings/document.lm2#L102294)

  **Форма вызова [`ttfGetCapHeight`](../../docs/core_catalog/bindings/document.lm2#L102294):**

  ```lm2
  document\pdf\pdfio\ttfGetCapHeight(input_font)
  ```

  **Реализация C:** [ttf.c:493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-493)

  Источник: [ttf.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-89) · [Адаптер LMX: document.lm2:102284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102284)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_758866442027eea6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: ttf.h:89 (pdfio: ttfGetCapHeight)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-89) · [Адаптер LMX: document.lm2:102284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102284)

- [`document\pdf\ttfGetWidth`](../../docs/core_catalog/bindings/document.lm2#L101689)

  **Форма вызова [`ttfGetWidth`](../../docs/core_catalog/bindings/document.lm2#L101689):**

  ```lm2
  document\pdf\pdfio\ttfGetWidth(input_font input_ch)
  ```

  **Реализация C:** [ttf.c:761](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-761)

  Источник: [ttf.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-102) · [Адаптер LMX: document.lm2:101682](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101682) · [ttf.c:762](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-762)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_50a773a03e338300).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: ttf.h:102 (pdfio: ttfGetWidth)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-102) · [Адаптер LMX: document.lm2:101682](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101682)

- [`document\pdf\ttfGetXHeight`](../../docs/core_catalog/bindings/document.lm2#L102314)

  **Форма вызова [`ttfGetXHeight`](../../docs/core_catalog/bindings/document.lm2#L102314):**

  ```lm2
  document\pdf\pdfio\ttfGetXHeight(input_font)
  ```

  **Реализация C:** [ttf.c:785](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-785)

  Источник: [ttf.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-104) · [Адаптер LMX: document.lm2:102284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102284)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_46f241ec40a24c41).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: ttf.h:104 (pdfio: ttfGetXHeight)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-104) · [Адаптер LMX: document.lm2:102284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102284)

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

[`pdf_width`](../../docs/core_catalog/bindings/help/documents_pdfgen.ru.md#method-capi_69504dbf1022ce9e) · [Исходные данные](../../docs/core_catalog/bindings/documents_pdfgen.help.lm2#L53) · [Проверка вызова](../../docs/core_catalog/bindings/documents_pdfgen.help.lm2#L67)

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

[`pdfioArrayGetSize`](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_98004f45defe6c26) · [Исходные данные](../../docs/core_catalog/bindings/pdf_extra_pdfio.help.lm2#L54) · [Проверка вызова](../../docs/core_catalog/bindings/pdf_extra_pdfio.help.lm2#L68)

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

- [`document\pdf\pdf_add_text`](../../docs/core_catalog/bindings/document.lm2#L99444)

  Добавьте текстовую string в документ

  **Результат:** 0 в случае успеха, < 0 в случае неудачи.

  **Форма вызова [`pdf_add_text`](../../docs/core_catalog/bindings/document.lm2#L99444):**

  ```lm2
  document\pdf\pdfgen\pdf_add_text(input_pdf input_page input_text input_size input_xoff input_yoff input_colour)
  ```

  **Реализация C:** [pdfgen.c:1338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-1338)

  Источник: [pdfgen.h:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-285) · [Адаптер LMX: document.lm2:99427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99427) · [pdfgen.h:296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-296) · [Адаптер LMX: document.lm2:99427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99427)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_pdfgen.ru.md#method-capi_030ad8ee2780a076).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Типографика](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfgen.h:296 (pdfgen: pdf_add_text)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-296) · [Адаптер LMX: document.lm2:99427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99427)

- [`document\pdf\pdf_add_text_wrap`](../../docs/core_catalog/bindings/document.lm2#L99422)

  Добавьте в документ текстовую string, перенеся ее, если она слишком длинная.

  **Результат:** < 0 в случае неудачи, >= 0 в случае успеха.

  **Форма вызова [`pdf_add_text_wrap`](../../docs/core_catalog/bindings/document.lm2#L99422):**

  ```lm2
  document\pdf\pdfgen\pdf_add_text_wrap(input_pdf input_page input_text input_size input_xoff input_yoff input_colour input_wrap_width input_align input_height)
  ```

  **Реализация C:** [pdfgen.c:1675](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-1675)

  Источник: [pdfgen.h:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-300) · [Адаптер LMX: document.lm2:99399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99399) · [pdfgen.h:315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-315) · [Адаптер LMX: document.lm2:99399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99399)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_pdfgen.ru.md#method-capi_8fc3a9675c1fc27c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Типографика](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfgen.h:315 (pdfgen: pdf_add_text_wrap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-315) · [Адаптер LMX: document.lm2:99399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99399)

- [`document\pdf\pdf_get_font_text_width`](../../docs/core_catalog/bindings/document.lm2#L99380)

  Вычислить ширину заданной string в текущем шрифте

  **Результат:** < 0 в случае неудачи, 0 в случае успеха.

  **Форма вызова [`pdf_get_font_text_width`](../../docs/core_catalog/bindings/document.lm2#L99380):**

  ```lm2
  document\pdf\pdfgen\pdf_get_font_text_width(input_pdf input_font_name input_text input_size input_text_width)
  ```

  **Реализация C:** [pdfgen.c:1654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-1654)

  Источник: [pdfgen.h:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-220) · [Адаптер LMX: document.lm2:99364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99364) · [pdfgen.h:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-234) · [Адаптер LMX: document.lm2:99364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99364)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_pdfgen.ru.md#method-capi_c6041e80ea268b49).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Типографика](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfgen.h:234 (pdfgen: pdf_get_font_text_width)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-234) · [Адаптер LMX: document.lm2:99364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99364)

- [`document\pdf\pdf_set_font`](../../docs/core_catalog/bindings/document.lm2#L99359)

  Устанавливает шрифт, используемый для текстовых object. Значением по умолчанию является Times-Roman, если эта function не вызывается. Примечание. Выбор шрифта должен быть выполнен до вывода текста и останется до тех пор, пока pdf_set_font не будет вызван снова.

  **Результат:** < 0 в случае неудачи, 0 в случае успеха.

  **Форма вызова [`pdf_set_font`](../../docs/core_catalog/bindings/document.lm2#L99359):**

  ```lm2
  document\pdf\pdfgen\pdf_set_font(input_pdf input_font)
  ```

  **Реализация C:** [pdfgen.c:789](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-789)

  Источник: [pdfgen.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-205) · [Адаптер LMX: document.lm2:99347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99347) · [pdfgen.h:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-218) · [Адаптер LMX: document.lm2:99347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99347)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_pdfgen.ru.md#method-capi_5281e01e5fb4f699).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Типографика](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfgen.h:218 (pdfgen: pdf_set_font)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-218) · [Адаптер LMX: document.lm2:99347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99347)

- [`document\pdf\pdfioArrayAppendString`](../../docs/core_catalog/bindings/document.lm2#L100063)

  **Форма вызова [`pdfioArrayAppendString`](../../docs/core_catalog/bindings/document.lm2#L100063):**

  ```lm2
  document\pdf\pdfio\pdfioArrayAppendString(input_a input_value)
  ```

  **Реализация C:** [pdfio-array.c:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-232)

  Источник: [pdfio.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-140) · [Адаптер LMX: document.lm2:100050](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100050) · [pdfio-array.c:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-233)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_d88155222432ef01).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:140 (pdfio: pdfioArrayAppendString)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-140) · [Адаптер LMX: document.lm2:100050](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100050)

- [`document\pdf\pdfioArrayGetString`](../../docs/core_catalog/bindings/document.lm2#L100154)

  **Форма вызова [`pdfioArrayGetString`](../../docs/core_catalog/bindings/document.lm2#L100154):**

  ```lm2
  document\pdf\pdfio\pdfioArrayGetString(input_a input_n)
  ```

  **Реализация C:** [pdfio-array.c:580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-580)

  Источник: [pdfio.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-152) · [Адаптер LMX: document.lm2:100141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100141) · [pdfio-array.c:580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-580)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_ad8f8df992374a2f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:152 (pdfio: pdfioArrayGetString)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-152) · [Адаптер LMX: document.lm2:100141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100141)

- [`document\pdf\pdfioContentSetTextCharacterSpacing`](../../docs/core_catalog/bindings/document.lm2#L101266)

  **Форма вызова [`pdfioContentSetTextCharacterSpacing`](../../docs/core_catalog/bindings/document.lm2#L101266):**

  ```lm2
  document\pdf\pdfio\pdfioContentSetTextCharacterSpacing(input_st input_spacing)
  ```

  **Реализация C:** [pdfio-content.c:1066](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1066)

  Источник: [pdfio-content.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-110) · [Адаптер LMX: document.lm2:101259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101259) · [pdfio-content.c:1068](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1068)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_6401884f7c91839b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Типографика](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:110 (pdfio: pdfioContentSetTextCharacterSpacing)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-110) · [Адаптер LMX: document.lm2:101259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101259)

- [`document\pdf\pdfioContentSetTextFont`](../../docs/core_catalog/bindings/document.lm2#L101113)

  **Форма вызова [`pdfioContentSetTextFont`](../../docs/core_catalog/bindings/document.lm2#L101113):**

  ```lm2
  document\pdf\pdfio\pdfioContentSetTextFont(input_st input_name input_size)
  ```

  **Реализация C:** [pdfio-content.c:1079](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1079)

  Источник: [pdfio-content.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-111) · [Адаптер LMX: document.lm2:101104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101104) · [pdfio-content.c:1081](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1081)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_03b7d4f811c0fc36).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Типографика](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:111 (pdfio: pdfioContentSetTextFont)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-111) · [Адаптер LMX: document.lm2:101104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101104)

- [`document\pdf\pdfioContentSetTextLeading`](../../docs/core_catalog/bindings/document.lm2#L101222)

  **Форма вызова [`pdfioContentSetTextLeading`](../../docs/core_catalog/bindings/document.lm2#L101222):**

  ```lm2
  document\pdf\pdfio\pdfioContentSetTextLeading(input_st input_leading)
  ```

  **Реализация C:** [pdfio-content.c:1093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1093)

  Источник: [pdfio-content.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-112) · [Адаптер LMX: document.lm2:101215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101215) · [pdfio-content.c:1095](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1095)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_29f7c0baad9d8d47).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Типографика](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:112 (pdfio: pdfioContentSetTextLeading)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-112) · [Адаптер LMX: document.lm2:101215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101215)

- [`document\pdf\pdfioContentSetTextMatrix`](../../docs/core_catalog/bindings/document.lm2#L101602)

  **Форма вызова [`pdfioContentSetTextMatrix`](../../docs/core_catalog/bindings/document.lm2#L101602):**

  ```lm2
  document\pdf\pdfio\pdfioContentSetTextMatrix(input_st input_m)
  ```

  **Реализация C:** [pdfio-content.c:1106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1106)

  Источник: [pdfio-content.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-113) · [Адаптер LMX: document.lm2:101589](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101589) · [pdfio-content.c:1108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1108)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_4da7e77588c4850a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Типографика](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:113 (pdfio: pdfioContentSetTextMatrix)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-113) · [Адаптер LMX: document.lm2:101589](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101589)

- [`document\pdf\pdfioContentSetTextRenderingMode`](../../docs/core_catalog/bindings/document.lm2#L101614)

  **Форма вызова [`pdfioContentSetTextRenderingMode`](../../docs/core_catalog/bindings/document.lm2#L101614):**

  ```lm2
  document\pdf\pdfio\pdfioContentSetTextRenderingMode(input_st input_mode)
  ```

  **Реализация C:** [pdfio-content.c:1119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1119)

  Источник: [pdfio-content.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-114) · [Адаптер LMX: document.lm2:101607](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101607) · [pdfio-content.c:1121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1121)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_3f51cac8b6bee61d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Типографика](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:114 (pdfio: pdfioContentSetTextRenderingMode)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-114) · [Адаптер LMX: document.lm2:101607](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101607)

- [`document\pdf\pdfioContentSetTextRise`](../../docs/core_catalog/bindings/document.lm2#L101255)

  **Форма вызова [`pdfioContentSetTextRise`](../../docs/core_catalog/bindings/document.lm2#L101255):**

  ```lm2
  document\pdf\pdfio\pdfioContentSetTextRise(input_st input_rise)
  ```

  **Реализация C:** [pdfio-content.c:1132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1132)

  Источник: [pdfio-content.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-115) · [Адаптер LMX: document.lm2:101248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101248) · [pdfio-content.c:1134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1134)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_50dd6ba19cf64f1c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Типографика](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:115 (pdfio: pdfioContentSetTextRise)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-115) · [Адаптер LMX: document.lm2:101248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101248)

- [`document\pdf\pdfioContentSetTextWordSpacing`](../../docs/core_catalog/bindings/document.lm2#L101272)

  **Форма вызова [`pdfioContentSetTextWordSpacing`](../../docs/core_catalog/bindings/document.lm2#L101272):**

  ```lm2
  document\pdf\pdfio\pdfioContentSetTextWordSpacing(input_st input_spacing)
  ```

  **Реализация C:** [pdfio-content.c:1145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1145)

  Источник: [pdfio-content.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-116) · [Адаптер LMX: document.lm2:101259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101259) · [pdfio-content.c:1147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1147)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_27099eb5337c6964).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Типографика](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:116 (pdfio: pdfioContentSetTextWordSpacing)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-116) · [Адаптер LMX: document.lm2:101259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101259)

- [`document\pdf\pdfioContentSetTextXScaling`](../../docs/core_catalog/bindings/document.lm2#L101244)

  **Форма вызова [`pdfioContentSetTextXScaling`](../../docs/core_catalog/bindings/document.lm2#L101244):**

  ```lm2
  document\pdf\pdfio\pdfioContentSetTextXScaling(input_st input_percent)
  ```

  **Реализация C:** [pdfio-content.c:1158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1158)

  Источник: [pdfio-content.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-117) · [Адаптер LMX: document.lm2:101237](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101237) · [pdfio-content.c:1160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1160)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_2ba44347923507e0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Типографика](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:117 (pdfio: pdfioContentSetTextXScaling)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-117) · [Адаптер LMX: document.lm2:101237](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101237)

- [`document\pdf\pdfioContentTextBegin`](../../docs/core_catalog/bindings/document.lm2#L102226)

  **Форма вызова [`pdfioContentTextBegin`](../../docs/core_catalog/bindings/document.lm2#L102226):**

  ```lm2
  document\pdf\pdfio\pdfioContentTextBegin(input_st)
  ```

  **Реализация C:** [pdfio-content.c:1182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1182)

  Источник: [pdfio-content.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-119) · [Адаптер LMX: document.lm2:102191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102191) · [pdfio-content.c:1183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1183)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_bd3e56e483ff65c1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Типографика](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:119 (pdfio: pdfioContentTextBegin)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-119) · [Адаптер LMX: document.lm2:102191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102191)

- [`document\pdf\pdfioContentTextEnd`](../../docs/core_catalog/bindings/document.lm2#L102231)

  **Форма вызова [`pdfioContentTextEnd`](../../docs/core_catalog/bindings/document.lm2#L102231):**

  ```lm2
  document\pdf\pdfio\pdfioContentTextEnd(input_st)
  ```

  **Реализация C:** [pdfio-content.c:1194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1194)

  Источник: [pdfio-content.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-120) · [Адаптер LMX: document.lm2:102191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102191)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_08756c8eda5dfd77).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Типографика](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:120 (pdfio: pdfioContentTextEnd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-120) · [Адаптер LMX: document.lm2:102191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102191)

- [`document\pdf\pdfioContentTextMeasure`](../../docs/core_catalog/bindings/document.lm2#L101032)

  **Форма вызова [`pdfioContentTextMeasure`](../../docs/core_catalog/bindings/document.lm2#L101032):**

  ```lm2
  document\pdf\pdfio\pdfioContentTextMeasure(input_font input_s input_size)
  ```

  **Реализация C:** [pdfio-content.c:1211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1211)

  Источник: [pdfio-content.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-121) · [Адаптер LMX: document.lm2:101023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101023) · [pdfio-content.c:1212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1212)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_7c49212f4010fba2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Типографика](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:121 (pdfio: pdfioContentTextMeasure)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-121) · [Адаптер LMX: document.lm2:101023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101023)

- [`document\pdf\pdfioContentTextMoveLine`](../../docs/core_catalog/bindings/document.lm2#L101315)

  **Форма вызова [`pdfioContentTextMoveLine`](../../docs/core_catalog/bindings/document.lm2#L101315):**

  ```lm2
  document\pdf\pdfio\pdfioContentTextMoveLine(input_st input_tx input_ty)
  ```

  **Реализация C:** [pdfio-content.c:1339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1339)

  Источник: [pdfio-content.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-122) · [Адаптер LMX: document.lm2:101300](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101300) · [pdfio-content.c:1340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1340)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_2a9729c147729077).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Типографика](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:122 (pdfio: pdfioContentTextMoveLine)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-122) · [Адаптер LMX: document.lm2:101300](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101300)

- [`document\pdf\pdfioContentTextMoveTo`](../../docs/core_catalog/bindings/document.lm2#L101322)

  **Форма вызова [`pdfioContentTextMoveTo`](../../docs/core_catalog/bindings/document.lm2#L101322):**

  ```lm2
  document\pdf\pdfio\pdfioContentTextMoveTo(input_st input_tx input_ty)
  ```

  **Реализация C:** [pdfio-content.c:1353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1353)

  Источник: [pdfio-content.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-123) · [Адаптер LMX: document.lm2:101300](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101300) · [pdfio-content.c:1354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1354)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_103b6013ebcf958c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Типографика](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:123 (pdfio: pdfioContentTextMoveTo)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-123) · [Адаптер LMX: document.lm2:101300](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101300)

- [`document\pdf\pdfioContentTextNewLine`](../../docs/core_catalog/bindings/document.lm2#L102236)

  **Форма вызова [`pdfioContentTextNewLine`](../../docs/core_catalog/bindings/document.lm2#L102236):**

  ```lm2
  document\pdf\pdfio\pdfioContentTextNewLine(input_st)
  ```

  **Реализация C:** [pdfio-content.c:1369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1369)

  Источник: [pdfio-content.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-124) · [Адаптер LMX: document.lm2:102191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102191) · [pdfio-content.c:1370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1370)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_24b7490dcaf81833).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Типографика](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:124 (pdfio: pdfioContentTextNewLine)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-124) · [Адаптер LMX: document.lm2:102191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102191)

- [`document\pdf\pdfioContentTextNewLineShow`](../../docs/core_catalog/bindings/document.lm2#L101492)

  **Форма вызова [`pdfioContentTextNewLineShow`](../../docs/core_catalog/bindings/document.lm2#L101492):**

  ```lm2
  document\pdf\pdfio\pdfioContentTextNewLineShow(input_st input_ws input_cs input_unicode input_s)
  ```

  **Реализация C:** [pdfio-content.c:1402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1402)

  Источник: [pdfio-content.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-125) · [Адаптер LMX: document.lm2:101480](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101480) · [pdfio-content.c:1405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1405)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_239f77af6a6b69bf).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Типографика](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:125 (pdfio: pdfioContentTextNewLineShow)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-125) · [Адаптер LMX: document.lm2:101480](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101480)

- [`document\pdf\pdfioContentTextNewLineShowf`](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_5b95c2427c2d51dc)

  **Форма вызова `pdfioContentTextNewLineShowf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [pdfio-content.c:1452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1452)

  Источник: [pdfio-content.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-126) · [Описание LMX: pdf_extra_pdfio.lmx:136](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fpdf_extra_pdfio.lmx&lang=ru#line-136) · [pdfio-content.c:1455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1455)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_5b95c2427c2d51dc).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Типографика](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:126 (pdfio: pdfioContentTextNewLineShowf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-126) · [Описание LMX: pdf_extra_pdfio.lmx:136](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fpdf_extra_pdfio.lmx&lang=ru#line-136)

- [`document\pdf\pdfioContentTextNextLine`](../../docs/core_catalog/bindings/document.lm2#L102241)

  **Форма вызова [`pdfioContentTextNextLine`](../../docs/core_catalog/bindings/document.lm2#L102241):**

  ```lm2
  document\pdf\pdfio\pdfioContentTextNextLine(input_st)
  ```

  **Реализация C:** [pdfio-content.c:1383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1383)

  Источник: [pdfio-content.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-127) · [Адаптер LMX: document.lm2:102191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102191) · [pdfio-content.c:1384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1384)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_75cd13b37193d279).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Типографика](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:127 (pdfio: pdfioContentTextNextLine)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-127) · [Адаптер LMX: document.lm2:102191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102191)

- [`document\pdf\pdfioContentTextShow`](../../docs/core_catalog/bindings/document.lm2#L101542)

  **Форма вызова [`pdfioContentTextShow`](../../docs/core_catalog/bindings/document.lm2#L101542):**

  ```lm2
  document\pdf\pdfio\pdfioContentTextShow(input_st input_unicode input_s)
  ```

  **Реализация C:** [pdfio-content.c:1483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1483)

  Источник: [pdfio-content.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-128) · [Адаптер LMX: document.lm2:101533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101533) · [pdfio-content.c:1486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1486)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_56b6686b30dd04be).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Типографика](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:128 (pdfio: pdfioContentTextShow)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-128) · [Адаптер LMX: document.lm2:101533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101533)

- [`document\pdf\pdfioContentTextShowJustified`](../../docs/core_catalog/bindings/document.lm2#L101560)

  **Форма вызова [`pdfioContentTextShowJustified`](../../docs/core_catalog/bindings/document.lm2#L101560):**

  ```lm2
  document\pdf\pdfio\pdfioContentTextShowJustified(input_st input_unicode input_num_fragments input_offsets input_fragments)
  ```

  **Реализация C:** [pdfio-content.c:1549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1549)

  Источник: [pdfio-content.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-130) · [Адаптер LMX: document.lm2:101547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101547) · [pdfio-content.c:1554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1554)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_55c177b6b7717180).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Типографика](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:130 (pdfio: pdfioContentTextShowJustified)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-130) · [Адаптер LMX: document.lm2:101547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101547)

- [`document\pdf\pdfioContentTextShowf`](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_65eedb18d8721ca4)

  **Форма вызова `pdfioContentTextShowf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [pdfio-content.c:1512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1512)

  Источник: [pdfio-content.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-129) · [Описание LMX: pdf_extra_pdfio.lmx:140](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fpdf_extra_pdfio.lmx&lang=ru#line-140) · [pdfio-content.c:1515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1515)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_65eedb18d8721ca4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Типографика](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:129 (pdfio: pdfioContentTextShowf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-129) · [Описание LMX: pdf_extra_pdfio.lmx:140](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fpdf_extra_pdfio.lmx&lang=ru#line-140)

- [`document\pdf\pdfioDictGetString`](../../docs/core_catalog/bindings/document.lm2#L100281)

  **Форма вызова [`pdfioDictGetString`](../../docs/core_catalog/bindings/document.lm2#L100281):**

  ```lm2
  document\pdf\pdfio\pdfioDictGetString(input_dict input_key)
  ```

  **Реализация C:** [pdfio-dict.c:523](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-523)

  Источник: [pdfio.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-170) · [Адаптер LMX: document.lm2:100268](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100268) · [pdfio-dict.c:523](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-523)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_450b4d135b979dfd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:170 (pdfio: pdfioDictGetString)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-170) · [Адаптер LMX: document.lm2:100268](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100268)

- [`document\pdf\pdfioDictSetString`](../../docs/core_catalog/bindings/document.lm2#L100379)

  **Форма вызова [`pdfioDictSetString`](../../docs/core_catalog/bindings/document.lm2#L100379):**

  ```lm2
  document\pdf\pdfio\pdfioDictSetString(input_dict input_key input_value)
  ```

  **Реализация C:** [pdfio-dict.c:1002](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-1002)

  Источник: [pdfio.h:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-183) · [Адаптер LMX: document.lm2:100364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100364) · [pdfio-dict.c:1002](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-1002)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_0ca0e8a64b666478).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:183 (pdfio: pdfioDictSetString)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-183) · [Адаптер LMX: document.lm2:100364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100364)

- [`document\pdf\pdfioDictSetStringf`](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_7ded590aebc08b0b)

  **Форма вызова `pdfioDictSetStringf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [pdfio-dict.c:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-1026)

  Источник: [pdfio.h:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-184) · [Описание LMX: pdf_extra_pdfio.lmx:169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fpdf_extra_pdfio.lmx&lang=ru#line-169) · [pdfio-dict.c:1027](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-1027)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_7ded590aebc08b0b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:184 (pdfio: pdfioDictSetStringf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-184) · [Описание LMX: pdf_extra_pdfio.lmx:169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fpdf_extra_pdfio.lmx&lang=ru#line-169)

- [`document\pdf\pdfioFileCreateFontObjFromBase`](../../docs/core_catalog/bindings/document.lm2#L100591)

  **Форма вызова [`pdfioFileCreateFontObjFromBase`](../../docs/core_catalog/bindings/document.lm2#L100591):**

  ```lm2
  document\pdf\pdfio\pdfioFileCreateFontObjFromBase(input_pdf input_name)
  ```

  **Реализация C:** [pdfio-content.c:1708](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1708)

  Источник: [pdfio-content.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-134) · [Адаптер LMX: document.lm2:100584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100584) · [pdfio-content.c:1710](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1710)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_8970ad8773ffa630).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Типографика](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:134 (pdfio: pdfioFileCreateFontObjFromBase)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-134) · [Адаптер LMX: document.lm2:100584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100584)

- [`document\pdf\pdfioFileCreateFontObjFromData`](../../docs/core_catalog/bindings/document.lm2#L100770)

  **Форма вызова [`pdfioFileCreateFontObjFromData`](../../docs/core_catalog/bindings/document.lm2#L100770):**

  ```lm2
  document\pdf\pdfio\pdfioFileCreateFontObjFromData(input_pdf input_data input_datasize input_unicode)
  ```

  **Реализация C:** [pdfio-content.c:1768](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1768)

  Источник: [pdfio-content.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-135) · [Адаптер LMX: document.lm2:100759](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100759) · [pdfio-content.c:1770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1770)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_62d9dbc86026d62f).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Типографика](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:135 (pdfio: pdfioFileCreateFontObjFromData)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-135) · [Адаптер LMX: document.lm2:100759](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100759)

- [`document\pdf\pdfioFileCreateFontObjFromFile`](../../docs/core_catalog/bindings/document.lm2#L100704)

  **Форма вызова [`pdfioFileCreateFontObjFromFile`](../../docs/core_catalog/bindings/document.lm2#L100704):**

  ```lm2
  document\pdf\pdfio\pdfioFileCreateFontObjFromFile(input_pdf input_filename input_unicode)
  ```

  **Реализация C:** [pdfio-content.c:1843](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1843)

  Источник: [pdfio-content.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-136) · [Адаптер LMX: document.lm2:100695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100695) · [pdfio-content.c:1845](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1845)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_541b7818418f4d20).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Типографика](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:136 (pdfio: pdfioFileCreateFontObjFromFile)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-136) · [Адаптер LMX: document.lm2:100695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100695)

- [`document\pdf\pdfioFileCreateStringObj`](../../docs/core_catalog/bindings/document.lm2#L100619)

  **Форма вызова [`pdfioFileCreateStringObj`](../../docs/core_catalog/bindings/document.lm2#L100619):**

  ```lm2
  document\pdf\pdfio\pdfioFileCreateStringObj(input_pdf input_s)
  ```

  **Реализация C:** [pdfio-file.c:592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-592)

  Источник: [pdfio.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-195) · [Адаптер LMX: document.lm2:100612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100612) · [pdfio-file.c:593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-593)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_abf103b33629f376).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:195 (pdfio: pdfioFileCreateStringObj)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-195) · [Адаптер LMX: document.lm2:100612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100612)

- [`document\pdf\pdfioPageDictAddFont`](../../docs/core_catalog/bindings/document.lm2#L100492)

  **Форма вызова [`pdfioPageDictAddFont`](../../docs/core_catalog/bindings/document.lm2#L100492):**

  ```lm2
  document\pdf\pdfio\pdfioPageDictAddFont(input_dict input_name input_obj)
  ```

  **Реализация C:** [pdfio-content.c:2379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-2379)

  Источник: [pdfio-content.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-149) · [Адаптер LMX: document.lm2:100483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100483) · [pdfio-content.c:2380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-2380)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_594e29f8a624b1d9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Типографика](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:149 (pdfio: pdfioPageDictAddFont)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-149) · [Адаптер LMX: document.lm2:100483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100483)

- [`document\pdf\pdfioStreamPutChar`](../../docs/core_catalog/bindings/document.lm2#L101504)

  **Форма вызова [`pdfioStreamPutChar`](../../docs/core_catalog/bindings/document.lm2#L101504):**

  ```lm2
  document\pdf\pdfio\pdfioStreamPutChar(input_st input_ch)
  ```

  **Реализация C:** [pdfio-stream.c:740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=ru#line-740)

  Источник: [pdfio.h:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-249) · [Адаптер LMX: document.lm2:101497](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101497) · [pdfio-stream.c:741](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=ru#line-741)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_9577cb75de8d6e2a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:249 (pdfio: pdfioStreamPutChar)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-249) · [Адаптер LMX: document.lm2:101497](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101497)

- [`document\pdf\pdfioStringCreate`](../../docs/core_catalog/bindings/document.lm2#L100608)

  **Форма вызова [`pdfioStringCreate`](../../docs/core_catalog/bindings/document.lm2#L100608):**

  ```lm2
  document\pdf\pdfio\pdfioStringCreate(input_pdf input_s)
  ```

  **Реализация C:** [pdfio-string.c:717](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-string.c&lang=ru#line-717)

  Источник: [pdfio.h:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-254) · [Адаптер LMX: document.lm2:100601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100601) · [pdfio-string.c:718](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-string.c&lang=ru#line-718)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_8f39231666704616).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:254 (pdfio: pdfioStringCreate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-254) · [Адаптер LMX: document.lm2:100601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100601)

- [`document\pdf\pdfioStringCreatef`](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_c9bc6f4ed40c468d)

  **Форма вызова `pdfioStringCreatef`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [pdfio-string.c:793](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-string.c&lang=ru#line-793)

  Источник: [pdfio.h:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-255) · [Описание LMX: pdf_extra_pdfio.lmx:248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fpdf_extra_pdfio.lmx&lang=ru#line-248) · [pdfio-string.c:795](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-string.c&lang=ru#line-795)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_c9bc6f4ed40c468d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:255 (pdfio: pdfioStringCreatef)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-255) · [Описание LMX: pdf_extra_pdfio.lmx:248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fpdf_extra_pdfio.lmx&lang=ru#line-248)

- [`document\pdf\ttfGetMaxChar`](../../docs/core_catalog/bindings/document.lm2#L102304)

  **Форма вызова [`ttfGetMaxChar`](../../docs/core_catalog/bindings/document.lm2#L102304):**

  ```lm2
  document\pdf\pdfio\ttfGetMaxChar(input_font)
  ```

  **Реализация C:** [ttf.c:672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-672)

  Источник: [ttf.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-95) · [Адаптер LMX: document.lm2:102284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102284)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_c1df1181096df88e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: ttf.h:95 (pdfio: ttfGetMaxChar)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-95) · [Адаптер LMX: document.lm2:102284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102284)

- [`document\pdf\ttfGetMinChar`](../../docs/core_catalog/bindings/document.lm2#L102309)

  **Форма вызова [`ttfGetMinChar`](../../docs/core_catalog/bindings/document.lm2#L102309):**

  ```lm2
  document\pdf\pdfio\ttfGetMinChar(input_font)
  ```

  **Реализация C:** [ttf.c:683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-683)

  Источник: [ttf.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-96) · [Адаптер LMX: document.lm2:102284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102284)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_80748c972ef52cd0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: ttf.h:96 (pdfio: ttfGetMinChar)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-96) · [Адаптер LMX: document.lm2:102284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102284)

- [`document\pdf\ttfGetNumFonts`](../../docs/core_catalog/bindings/document.lm2#L102332)

  **Форма вызова [`ttfGetNumFonts`](../../docs/core_catalog/bindings/document.lm2#L102332):**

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

  Источник: [ttf.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-97) · [Адаптер LMX: document.lm2:102327](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102327)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_2dc6f4ffcce21db2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Типографика](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: ttf.h:97 (pdfio: ttfGetNumFonts)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-97) · [Адаптер LMX: document.lm2:102327](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102327)

<a id="purpose-drawing"></a>
## Графика и цвета

Контур строят из отрезков и кривых, затем обводят или заполняют. Цвет, толщина линии, преобразование координат и clipping задают состояние рисования.

| Аргументы | Назначение и использование |
| --- | --- |
| `st`, `pdf`, `page`, `dict` | Документ, страница, PDF-объект, словарь/массив, поток содержимого или шрифт. Эти объекты создаются в контексте соответствующего документа. |
| `y`, `x`, `width`, `height`, `x1`, `y1`, `x2`, `y2` | Координаты и размеры в пространстве страницы PDF. Display_width/display_height задают размер размещения изображения отдельно от его пиксельных размеров. |
| `colour`, `border_width`, `even_odd`, `fill_colour`, `m`, `stroke_colour`, `stroke_width`, `radius` | Цвета обводки/заливки, толщина и геометрия контура. Матрица/масштабы меняют координаты, even_odd выбирает правило заливки. |
| `g`, `r`, `b`, `num_colors`, `name`, `c`, `m`, `k` | Компоненты RGB/CMYK, параметры цветового пространства или массив команд рисования с числом операций. |

- [`document\pdf\pdf_add_barcode`](../../docs/core_catalog/bindings/document.lm2#L99761)

  Добавьте штрих-код в документ

  **Результат:** < 0 в случае неудачи, >= 0 в случае успеха.

  **Форма вызова [`pdf_add_barcode`](../../docs/core_catalog/bindings/document.lm2#L99761):**

  ```lm2
  document\pdf\pdfgen\pdf_add_barcode(input_pdf input_page input_code input_x input_y input_width input_height input_string input_colour)
  ```

  **Реализация C:** [pdfgen.c:2237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-2237)

  Источник: [pdfgen.h:507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-507) · [Адаптер LMX: document.lm2:99741](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99741) · [pdfgen.h:520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-520) · [Адаптер LMX: document.lm2:99741](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99741)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_pdfgen.ru.md#method-capi_2c32cb1db1b808a6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfgen.h:520 (pdfgen: pdf_add_barcode)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-520) · [Адаптер LMX: document.lm2:99741](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99741)

- [`document\pdf\pdf_add_circle`](../../docs/core_catalog/bindings/document.lm2#L99717)

  Добавьте круг в документ

  **Результат:** 0 в случае успеха, < 0 в случае неудачи.

  **Форма вызова [`pdf_add_circle`](../../docs/core_catalog/bindings/document.lm2#L99717):**

  ```lm2
  document\pdf\pdfgen\pdf_add_circle(input_pdf input_page input_x input_y input_radius input_width input_colour input_fill_colour)
  ```

  **Реализация C:** [pdfgen.c:1948](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-1948)

  Источник: [pdfgen.h:408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-408) · [Адаптер LMX: document.lm2:99700](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99700) · [pdfgen.h:420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-420) · [Адаптер LMX: document.lm2:99700](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99700)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_pdfgen.ru.md#method-capi_b30090617c8d9753).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfgen.h:420 (pdfgen: pdf_add_circle)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-420) · [Адаптер LMX: document.lm2:99700](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99700)

- [`document\pdf\pdf_add_custom_path`](../../docs/core_catalog/bindings/document.lm2#L99784)

  Добавьте собственный путь к документу

  **Результат:** 0 в случае успеха, < 0 в случае неудачи.

  **Форма вызова [`pdf_add_custom_path`](../../docs/core_catalog/bindings/document.lm2#L99784):**

  ```lm2
  document\pdf\pdfgen\pdf_add_custom_path(input_pdf input_page input_operations input_operation_count input_stroke_width input_stroke_colour input_fill_colour)
  ```

  **Реализация C:** [pdfgen.c:1840](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-1840)

  Источник: [pdfgen.h:375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-375) · [Адаптер LMX: document.lm2:99766](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99766) · [pdfgen.h:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-386) · [Адаптер LMX: document.lm2:99766](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99766)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_pdfgen.ru.md#method-capi_ca42ffc3b9d6c9a9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfgen.h:386 (pdfgen: pdf_add_custom_path)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-386) · [Адаптер LMX: document.lm2:99766](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99766)

- [`document\pdf\pdf_add_filled_polygon`](../../docs/core_catalog/bindings/document.lm2#L99467)

  Добавьте в документ заполненный многоугольник

  **Результат:** 0 в случае успеха, < 0 в случае неудачи.

  **Форма вызова [`pdf_add_filled_polygon`](../../docs/core_catalog/bindings/document.lm2#L99467):**

  ```lm2
  document\pdf\pdfgen\pdf_add_filled_polygon(input_pdf input_page input_x input_y input_count input_border_width input_colour)
  ```

  **Реализация C:** [pdfgen.c:2013](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-2013)

  Источник: [pdfgen.h:471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-471) · [Адаптер LMX: document.lm2:99449](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99449) · [pdfgen.h:482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-482) · [Адаптер LMX: document.lm2:99449](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99449)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_pdfgen.ru.md#method-capi_75e90b0934ed70ed).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfgen.h:482 (pdfgen: pdf_add_filled_polygon)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-482) · [Адаптер LMX: document.lm2:99449](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99449)

- [`document\pdf\pdf_add_filled_rectangle`](../../docs/core_catalog/bindings/document.lm2#L99681)

  Добавьте в документ закрашенный прямоугольник

  **Результат:** 0 в случае успеха, < 0 в случае неудачи.

  **Форма вызова [`pdf_add_filled_rectangle`](../../docs/core_catalog/bindings/document.lm2#L99681):**

  ```lm2
  document\pdf\pdfgen\pdf_add_filled_rectangle(input_pdf input_page input_x input_y input_width input_height input_border_width input_colour)
  ```

  **Реализация C:** [pdfgen.c:1974](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-1974)

  Источник: [pdfgen.h:440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-440) · [Адаптер LMX: document.lm2:99664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99664) · [pdfgen.h:452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-452) · [Адаптер LMX: document.lm2:99664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99664)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_pdfgen.ru.md#method-capi_b2271a8e19431571).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfgen.h:452 (pdfgen: pdf_add_filled_rectangle)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-452) · [Адаптер LMX: document.lm2:99664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99664)

- [`document\pdf\pdf_add_line`](../../docs/core_catalog/bindings/document.lm2#L99660)

  Добавьте строку в документ

  **Результат:** 0 в случае успеха, < 0 в случае неудачи.

  **Форма вызова [`pdf_add_line`](../../docs/core_catalog/bindings/document.lm2#L99660):**

  ```lm2
  document\pdf\pdfgen\pdf_add_line(input_pdf input_page input_x1 input_y1 input_x2 input_y2 input_width input_colour)
  ```

  **Реализация C:** [pdfgen.c:1786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-1786)

  Источник: [pdfgen.h:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-320) · [Адаптер LMX: document.lm2:99643](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99643) · [pdfgen.h:332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-332) · [Адаптер LMX: document.lm2:99643](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99643)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_pdfgen.ru.md#method-capi_02378b6a48c3d7be).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfgen.h:332 (pdfgen: pdf_add_line)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-332) · [Адаптер LMX: document.lm2:99643](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99643)

- [`document\pdf\pdf_add_rectangle`](../../docs/core_catalog/bindings/document.lm2#L99695)

  Добавьте контурный прямоугольник в документ

  **Результат:** 0 в случае успеха, < 0 в случае неудачи.

  **Форма вызова [`pdf_add_rectangle`](../../docs/core_catalog/bindings/document.lm2#L99695):**

  ```lm2
  document\pdf\pdfgen\pdf_add_rectangle(input_pdf input_page input_x input_y input_width input_height input_border_width input_colour)
  ```

  **Реализация C:** [pdfgen.c:1956](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-1956)

  Источник: [pdfgen.h:424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-424) · [Адаптер LMX: document.lm2:99664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99664) · [pdfgen.h:436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-436) · [Адаптер LMX: document.lm2:99664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99664)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_pdfgen.ru.md#method-capi_0fc9f8b49fc9e63b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfgen.h:436 (pdfgen: pdf_add_rectangle)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-436) · [Адаптер LMX: document.lm2:99664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99664)

- [`document\pdf\pdf_add_rgb24`](../../docs/core_catalog/bindings/document.lm2#L99617)

  Добавьте в документ необработанный buffer 24 bit на пиксель RGB в качестве изображения.

  **Результат:** < 0 в случае неудачи, >= 0 в случае успеха.

  **Форма вызова [`pdf_add_rgb24`](../../docs/core_catalog/bindings/document.lm2#L99617):**

  ```lm2
  document\pdf\pdfgen\pdf_add_rgb24(input_pdf input_page input_x input_y input_display_width input_display_height input_data input_width input_height)
  ```

  **Реализация C:** [pdfgen.c:2502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-2502)

  Источник: [pdfgen.h:541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-541) · [Адаптер LMX: document.lm2:99598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99598) · [pdfgen.h:554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-554) · [Адаптер LMX: document.lm2:99598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99598)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_pdfgen.ru.md#method-capi_61b9e555f702f33d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfgen.h:554 (pdfgen: pdf_add_rgb24)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-554) · [Адаптер LMX: document.lm2:99598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99598)

- [`document\pdf\pdfioArrayCreateColorFromICCObj`](../../docs/core_catalog/bindings/document.lm2#L100882)

  function...

  **Форма вызова [`pdfioArrayCreateColorFromICCObj`](../../docs/core_catalog/bindings/document.lm2#L100882):**

  ```lm2
  document\pdf\pdfio\pdfioArrayCreateColorFromICCObj(input_pdf input_icc_object)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  function цветового array...

  </details>

  **Реализация C:** [pdfio-content.c:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-200)

  Источник: [pdfio-content.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-60) · [Адаптер LMX: document.lm2:100874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100874) · [pdfio-content.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-65) · [Адаптер LMX: document.lm2:100874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100874)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_6a19a7e1fd01e939).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:65 (pdfio: pdfioArrayCreateColorFromICCObj)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-65) · [Адаптер LMX: document.lm2:100874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100874)

- [`document\pdf\pdfioArrayCreateColorFromMatrix`](../../docs/core_catalog/bindings/document.lm2#L100965)

  **Форма вызова [`pdfioArrayCreateColorFromMatrix`](../../docs/core_catalog/bindings/document.lm2#L100965):**

  ```lm2
  document\pdf\pdfio\pdfioArrayCreateColorFromMatrix(input_pdf input_num_colors input_gamma input_matrix input_white_point)
  ```

  **Реализация C:** [pdfio-content.c:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-227)

  Источник: [pdfio-content.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-66) · [Адаптер LMX: document.lm2:100952](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100952) · [pdfio-content.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-230)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_0cc06e5fcf141931).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:66 (pdfio: pdfioArrayCreateColorFromMatrix)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-66) · [Адаптер LMX: document.lm2:100952](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100952)

- [`document\pdf\pdfioArrayCreateColorFromPalette`](../../docs/core_catalog/bindings/document.lm2#L100947)

  **Форма вызова [`pdfioArrayCreateColorFromPalette`](../../docs/core_catalog/bindings/document.lm2#L100947):**

  ```lm2
  document\pdf\pdfio\pdfioArrayCreateColorFromPalette(input_pdf input_num_colors input_colors)
  ```

  **Реализация C:** [pdfio-content.c:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-313)

  Источник: [pdfio-content.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-67) · [Адаптер LMX: document.lm2:100938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100938) · [pdfio-content.c:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-316)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_d8c292ef14facb46).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:67 (pdfio: pdfioArrayCreateColorFromPalette)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-67) · [Адаптер LMX: document.lm2:100938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100938)

- [`document\pdf\pdfioArrayCreateColorFromPrimaries`](../../docs/core_catalog/bindings/document.lm2#L100987)

  **Форма вызова [`pdfioArrayCreateColorFromPrimaries`](../../docs/core_catalog/bindings/document.lm2#L100987):**

  ```lm2
  document\pdf\pdfio\pdfioArrayCreateColorFromPrimaries(input_pdf input_num_colors input_gamma input_wx input_wy input_rx input_ry input_gx input_gy input_bx input_by)
  ```

  **Реализация C:** [pdfio-content.c:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-343)

  Источник: [pdfio-content.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-68) · [Адаптер LMX: document.lm2:100970](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100970) · [pdfio-content.c:353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-353)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_c0d0ef9dd3498f50).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:68 (pdfio: pdfioArrayCreateColorFromPrimaries)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-68) · [Адаптер LMX: document.lm2:100970](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100970)

- [`document\pdf\pdfioArrayCreateColorFromStandard`](../../docs/core_catalog/bindings/document.lm2#L101001)

  **Форма вызова [`pdfioArrayCreateColorFromStandard`](../../docs/core_catalog/bindings/document.lm2#L101001):**

  ```lm2
  document\pdf\pdfio\pdfioArrayCreateColorFromStandard(input_pdf input_num_colors input_cs)
  ```

  **Реализация C:** [pdfio-content.c:419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-419)

  Источник: [pdfio-content.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-69) · [Адаптер LMX: document.lm2:100992](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100992) · [pdfio-content.c:422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-422)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_b18764a8e7aae02e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:69 (pdfio: pdfioArrayCreateColorFromStandard)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-69) · [Адаптер LMX: document.lm2:100992](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100992)

- [`document\pdf\pdfioContentClip`](../../docs/core_catalog/bindings/document.lm2#L101516)

  **Форма вызова [`pdfioContentClip`](../../docs/core_catalog/bindings/document.lm2#L101516):**

  ```lm2
  document\pdf\pdfio\pdfioContentClip(input_st input_even_odd)
  ```

  **Реализация C:** [pdfio-content.c:529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-529)

  Источник: [pdfio-content.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-73) · [Адаптер LMX: document.lm2:101509](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101509) · [pdfio-content.c:531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-531)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_736ccbbdc5748892).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:73 (pdfio: pdfioContentClip)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-73) · [Адаптер LMX: document.lm2:101509](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101509)

- [`document\pdf\pdfioContentFill`](../../docs/core_catalog/bindings/document.lm2#L101522)

  **Форма вызова [`pdfioContentFill`](../../docs/core_catalog/bindings/document.lm2#L101522):**

  ```lm2
  document\pdf\pdfio\pdfioContentFill(input_st input_even_odd)
  ```

  **Реализация C:** [pdfio-content.c:579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-579)

  Источник: [pdfio-content.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-76) · [Адаптер LMX: document.lm2:101509](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101509) · [pdfio-content.c:581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-581)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_62290b2cd4956539).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:76 (pdfio: pdfioContentFill)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-76) · [Адаптер LMX: document.lm2:101509](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101509)

- [`document\pdf\pdfioContentFillAndStroke`](../../docs/core_catalog/bindings/document.lm2#L101528)

  **Форма вызова [`pdfioContentFillAndStroke`](../../docs/core_catalog/bindings/document.lm2#L101528):**

  ```lm2
  document\pdf\pdfio\pdfioContentFillAndStroke(input_st input_even_odd)
  ```

  **Реализация C:** [pdfio-content.c:592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-592)

  Источник: [pdfio-content.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-77) · [Адаптер LMX: document.lm2:101509](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101509) · [pdfio-content.c:594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-594)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_8a825eddf831991a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:77 (pdfio: pdfioContentFillAndStroke)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-77) · [Адаптер LMX: document.lm2:101509](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101509)

- [`document\pdf\pdfioContentPathClose`](../../docs/core_catalog/bindings/document.lm2#L102201)

  **Форма вызова [`pdfioContentPathClose`](../../docs/core_catalog/bindings/document.lm2#L102201):**

  ```lm2
  document\pdf\pdfio\pdfioContentPathClose(input_st)
  ```

  **Реализация C:** [pdfio-content.c:666](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-666)

  Источник: [pdfio-content.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-82) · [Адаптер LMX: document.lm2:102191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102191) · [pdfio-content.c:667](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-667)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_2b074edc7cba1d7b).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:82 (pdfio: pdfioContentPathClose)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-82) · [Адаптер LMX: document.lm2:102191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102191)

- [`document\pdf\pdfioContentPathCurve`](../../docs/core_catalog/bindings/document.lm2#L101475)

  **Форма вызова [`pdfioContentPathCurve`](../../docs/core_catalog/bindings/document.lm2#L101475):**

  ```lm2
  document\pdf\pdfio\pdfioContentPathCurve(input_st input_x1 input_y1 input_x2 input_y2 input_x3 input_y3)
  ```

  **Реализация C:** [pdfio-content.c:678](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-678)

  Источник: [pdfio-content.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-83) · [Адаптер LMX: document.lm2:101463](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101463) · [pdfio-content.c:679](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-679)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_2400790a543ab6c5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:83 (pdfio: pdfioContentPathCurve)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-83) · [Адаптер LMX: document.lm2:101463](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101463)

- [`document\pdf\pdfioContentPathCurve13`](../../docs/core_catalog/bindings/document.lm2#L101430)

  **Форма вызова [`pdfioContentPathCurve13`](../../docs/core_catalog/bindings/document.lm2#L101430):**

  ```lm2
  document\pdf\pdfio\pdfioContentPathCurve13(input_st input_x1 input_y1 input_x3 input_y3)
  ```

  **Реализация C:** [pdfio-content.c:696](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-696)

  Источник: [pdfio-content.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-84) · [Адаптер LMX: document.lm2:101420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101420) · [pdfio-content.c:697](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-697)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_05c139fa17f813f9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:84 (pdfio: pdfioContentPathCurve13)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-84) · [Адаптер LMX: document.lm2:101420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101420)

- [`document\pdf\pdfioContentPathCurve23`](../../docs/core_catalog/bindings/document.lm2#L101444)

  **Форма вызова [`pdfioContentPathCurve23`](../../docs/core_catalog/bindings/document.lm2#L101444):**

  ```lm2
  document\pdf\pdfio\pdfioContentPathCurve23(input_st input_x2 input_y2 input_x3 input_y3)
  ```

  **Реализация C:** [pdfio-content.c:712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-712)

  Источник: [pdfio-content.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-85) · [Адаптер LMX: document.lm2:101434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101434) · [pdfio-content.c:713](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-713)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_59db04057fa6c94d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:85 (pdfio: pdfioContentPathCurve23)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-85) · [Адаптер LMX: document.lm2:101434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101434)

- [`document\pdf\pdfioContentPathEnd`](../../docs/core_catalog/bindings/document.lm2#L102206)

  **Форма вызова [`pdfioContentPathEnd`](../../docs/core_catalog/bindings/document.lm2#L102206):**

  ```lm2
  document\pdf\pdfio\pdfioContentPathEnd(input_st)
  ```

  **Реализация C:** [pdfio-content.c:730](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-730)

  Источник: [pdfio-content.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-86) · [Адаптер LMX: document.lm2:102191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102191)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_142547a1f5f81c48).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:86 (pdfio: pdfioContentPathEnd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-86) · [Адаптер LMX: document.lm2:102191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102191)

- [`document\pdf\pdfioContentPathLineTo`](../../docs/core_catalog/bindings/document.lm2#L101334)

  **Форма вызова [`pdfioContentPathLineTo`](../../docs/core_catalog/bindings/document.lm2#L101334):**

  ```lm2
  document\pdf\pdfio\pdfioContentPathLineTo(input_st input_x input_y)
  ```

  **Реализация C:** [pdfio-content.c:741](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-741)

  Источник: [pdfio-content.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-87) · [Адаптер LMX: document.lm2:101326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101326) · [pdfio-content.c:742](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-742)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_6dc1da7d167950b7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:87 (pdfio: pdfioContentPathLineTo)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-87) · [Адаптер LMX: document.lm2:101326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101326)

- [`document\pdf\pdfioContentPathMoveTo`](../../docs/core_catalog/bindings/document.lm2#L101341)

  **Форма вызова [`pdfioContentPathMoveTo`](../../docs/core_catalog/bindings/document.lm2#L101341):**

  ```lm2
  document\pdf\pdfio\pdfioContentPathMoveTo(input_st input_x input_y)
  ```

  **Реализация C:** [pdfio-content.c:755](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-755)

  Источник: [pdfio-content.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-88) · [Адаптер LMX: document.lm2:101326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101326) · [pdfio-content.c:756](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-756)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_7151ed5598ab2762).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:88 (pdfio: pdfioContentPathMoveTo)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-88) · [Адаптер LMX: document.lm2:101326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101326)

- [`document\pdf\pdfioContentPathRect`](../../docs/core_catalog/bindings/document.lm2#L101458)

  **Форма вызова [`pdfioContentPathRect`](../../docs/core_catalog/bindings/document.lm2#L101458):**

  ```lm2
  document\pdf\pdfio\pdfioContentPathRect(input_st input_x input_y input_width input_height)
  ```

  **Реализация C:** [pdfio-content.c:769](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-769)

  Источник: [pdfio-content.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-89) · [Адаптер LMX: document.lm2:101448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101448) · [pdfio-content.c:774](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-774)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_21145a614bd24101).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:89 (pdfio: pdfioContentPathRect)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-89) · [Адаптер LMX: document.lm2:101448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101448)

- [`document\pdf\pdfioContentSetDashPattern`](../../docs/core_catalog/bindings/document.lm2#L101355)

  **Форма вызова [`pdfioContentSetDashPattern`](../../docs/core_catalog/bindings/document.lm2#L101355):**

  ```lm2
  document\pdf\pdfio\pdfioContentSetDashPattern(input_st input_phase input_on input_off)
  ```

  **Реализация C:** [pdfio-content.c:811](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-811)

  Источник: [pdfio-content.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-92) · [Адаптер LMX: document.lm2:101346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101346) · [pdfio-content.c:815](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-815)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_69971e4747beb8d0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:92 (pdfio: pdfioContentSetDashPattern)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-92) · [Адаптер LMX: document.lm2:101346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101346)

- [`document\pdf\pdfioContentSetFillColorDeviceCMYK`](../../docs/core_catalog/bindings/document.lm2#L101407)

  **Форма вызова [`pdfioContentSetFillColorDeviceCMYK`](../../docs/core_catalog/bindings/document.lm2#L101407):**

  ```lm2
  document\pdf\pdfio\pdfioContentSetFillColorDeviceCMYK(input_st input_c input_m input_y input_k)
  ```

  **Реализация C:** [pdfio-content.c:831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-831)

  Источник: [pdfio-content.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-93) · [Адаптер LMX: document.lm2:101397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101397) · [pdfio-content.c:833](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-833)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_f23cadd76c510abc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:93 (pdfio: pdfioContentSetFillColorDeviceCMYK)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-93) · [Адаптер LMX: document.lm2:101397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101397)

- [`document\pdf\pdfioContentSetFillColorDeviceGray`](../../docs/core_catalog/bindings/document.lm2#L101193)

  **Форма вызова [`pdfioContentSetFillColorDeviceGray`](../../docs/core_catalog/bindings/document.lm2#L101193):**

  ```lm2
  document\pdf\pdfio\pdfioContentSetFillColorDeviceGray(input_st input_g)
  ```

  **Реализация C:** [pdfio-content.c:847](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-847)

  Источник: [pdfio-content.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-94) · [Адаптер LMX: document.lm2:101186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101186) · [pdfio-content.c:849](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-849)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_5c45572c435e16bc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:94 (pdfio: pdfioContentSetFillColorDeviceGray)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-94) · [Адаптер LMX: document.lm2:101186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101186)

- [`document\pdf\pdfioContentSetFillColorDeviceRGB`](../../docs/core_catalog/bindings/document.lm2#L101368)

  **Форма вызова [`pdfioContentSetFillColorDeviceRGB`](../../docs/core_catalog/bindings/document.lm2#L101368):**

  ```lm2
  document\pdf\pdfio\pdfioContentSetFillColorDeviceRGB(input_st input_r input_g input_b)
  ```

  **Реализация C:** [pdfio-content.c:860](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-860)

  Источник: [pdfio-content.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-95) · [Адаптер LMX: document.lm2:101359](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101359) · [pdfio-content.c:864](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-864)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_0941b04df0008f97).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:95 (pdfio: pdfioContentSetFillColorDeviceRGB)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-95) · [Адаптер LMX: document.lm2:101359](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101359)

- [`document\pdf\pdfioContentSetFillColorGray`](../../docs/core_catalog/bindings/document.lm2#L101199)

  **Форма вызова [`pdfioContentSetFillColorGray`](../../docs/core_catalog/bindings/document.lm2#L101199):**

  ```lm2
  document\pdf\pdfio\pdfioContentSetFillColorGray(input_st input_g)
  ```

  **Реализация C:** [pdfio-content.c:875](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-875)

  Источник: [pdfio-content.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-96) · [Адаптер LMX: document.lm2:101186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101186) · [pdfio-content.c:877](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-877)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_3617514c1a1f72d2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:96 (pdfio: pdfioContentSetFillColorGray)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-96) · [Адаптер LMX: document.lm2:101186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101186)

- [`document\pdf\pdfioContentSetFillColorRGB`](../../docs/core_catalog/bindings/document.lm2#L101376)

  **Форма вызова [`pdfioContentSetFillColorRGB`](../../docs/core_catalog/bindings/document.lm2#L101376):**

  ```lm2
  document\pdf\pdfio\pdfioContentSetFillColorRGB(input_st input_r input_g input_b)
  ```

  **Реализация C:** [pdfio-content.c:888](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-888)

  Источник: [pdfio-content.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-97) · [Адаптер LMX: document.lm2:101359](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101359) · [pdfio-content.c:892](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-892)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_6fa5184ba3e03fa0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:97 (pdfio: pdfioContentSetFillColorRGB)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-97) · [Адаптер LMX: document.lm2:101359](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101359)

- [`document\pdf\pdfioContentSetFillColorSpace`](../../docs/core_catalog/bindings/document.lm2#L101082)

  **Форма вызова [`pdfioContentSetFillColorSpace`](../../docs/core_catalog/bindings/document.lm2#L101082):**

  ```lm2
  document\pdf\pdfio\pdfioContentSetFillColorSpace(input_st input_name)
  ```

  **Реализация C:** [pdfio-content.c:903](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-903)

  Источник: [pdfio-content.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-98) · [Адаптер LMX: document.lm2:101075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101075) · [pdfio-content.c:905](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-905)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_14e2a08904d3f6f9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:98 (pdfio: pdfioContentSetFillColorSpace)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-98) · [Адаптер LMX: document.lm2:101075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101075)

- [`document\pdf\pdfioContentSetLineCap`](../../docs/core_catalog/bindings/document.lm2#L101572)

  **Форма вызова [`pdfioContentSetLineCap`](../../docs/core_catalog/bindings/document.lm2#L101572):**

  ```lm2
  document\pdf\pdfio\pdfioContentSetLineCap(input_st input_lc)
  ```

  **Реализация C:** [pdfio-content.c:929](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-929)

  Источник: [pdfio-content.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-100) · [Адаптер LMX: document.lm2:101565](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101565) · [pdfio-content.c:931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-931)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_a1aa5ddfe4ff2e85).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:100 (pdfio: pdfioContentSetLineCap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-100) · [Адаптер LMX: document.lm2:101565](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101565)

- [`document\pdf\pdfioContentSetLineJoin`](../../docs/core_catalog/bindings/document.lm2#L101584)

  **Форма вызова [`pdfioContentSetLineJoin`](../../docs/core_catalog/bindings/document.lm2#L101584):**

  ```lm2
  document\pdf\pdfio\pdfioContentSetLineJoin(input_st input_lj)
  ```

  **Реализация C:** [pdfio-content.c:942](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-942)

  Источник: [pdfio-content.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-101) · [Адаптер LMX: document.lm2:101577](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101577) · [pdfio-content.c:944](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-944)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_71e76462834d4d55).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:101 (pdfio: pdfioContentSetLineJoin)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-101) · [Адаптер LMX: document.lm2:101577](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101577)

- [`document\pdf\pdfioContentSetLineWidth`](../../docs/core_catalog/bindings/document.lm2#L101283)

  **Форма вызова [`pdfioContentSetLineWidth`](../../docs/core_catalog/bindings/document.lm2#L101283):**

  ```lm2
  document\pdf\pdfio\pdfioContentSetLineWidth(input_st input_width)
  ```

  **Реализация C:** [pdfio-content.c:955](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-955)

  Источник: [pdfio-content.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-102) · [Адаптер LMX: document.lm2:101276](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101276) · [pdfio-content.c:956](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-956)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_eb2a06a86ad24845).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:102 (pdfio: pdfioContentSetLineWidth)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-102) · [Адаптер LMX: document.lm2:101276](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101276)

- [`document\pdf\pdfioContentSetStrokeColorDeviceCMYK`](../../docs/core_catalog/bindings/document.lm2#L101416)

  **Форма вызова [`pdfioContentSetStrokeColorDeviceCMYK`](../../docs/core_catalog/bindings/document.lm2#L101416):**

  ```lm2
  document\pdf\pdfio\pdfioContentSetStrokeColorDeviceCMYK(input_st input_c input_m input_y input_k)
  ```

  **Реализация C:** [pdfio-content.c:981](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-981)

  Источник: [pdfio-content.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-104) · [Адаптер LMX: document.lm2:101397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101397) · [pdfio-content.c:983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-983)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_326b2d5f095e7a9d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:104 (pdfio: pdfioContentSetStrokeColorDeviceCMYK)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-104) · [Адаптер LMX: document.lm2:101397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101397)

- [`document\pdf\pdfioContentSetStrokeColorDeviceGray`](../../docs/core_catalog/bindings/document.lm2#L101205)

  **Форма вызова [`pdfioContentSetStrokeColorDeviceGray`](../../docs/core_catalog/bindings/document.lm2#L101205):**

  ```lm2
  document\pdf\pdfio\pdfioContentSetStrokeColorDeviceGray(input_st input_g)
  ```

  **Реализация C:** [pdfio-content.c:997](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-997)

  Источник: [pdfio-content.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-105) · [Адаптер LMX: document.lm2:101186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101186) · [pdfio-content.c:999](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-999)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_8edeff5831e9d58b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:105 (pdfio: pdfioContentSetStrokeColorDeviceGray)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-105) · [Адаптер LMX: document.lm2:101186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101186)

- [`document\pdf\pdfioContentSetStrokeColorDeviceRGB`](../../docs/core_catalog/bindings/document.lm2#L101384)

  **Форма вызова [`pdfioContentSetStrokeColorDeviceRGB`](../../docs/core_catalog/bindings/document.lm2#L101384):**

  ```lm2
  document\pdf\pdfio\pdfioContentSetStrokeColorDeviceRGB(input_st input_r input_g input_b)
  ```

  **Реализация C:** [pdfio-content.c:1010](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1010)

  Источник: [pdfio-content.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-106) · [Адаптер LMX: document.lm2:101359](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101359) · [pdfio-content.c:1014](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1014)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_453b81892e90f9cf).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:106 (pdfio: pdfioContentSetStrokeColorDeviceRGB)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-106) · [Адаптер LMX: document.lm2:101359](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101359)

- [`document\pdf\pdfioContentSetStrokeColorGray`](../../docs/core_catalog/bindings/document.lm2#L101211)

  **Форма вызова [`pdfioContentSetStrokeColorGray`](../../docs/core_catalog/bindings/document.lm2#L101211):**

  ```lm2
  document\pdf\pdfio\pdfioContentSetStrokeColorGray(input_st input_g)
  ```

  **Реализация C:** [pdfio-content.c:1025](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1025)

  Источник: [pdfio-content.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-107) · [Адаптер LMX: document.lm2:101186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101186) · [pdfio-content.c:1027](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1027)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_8e84516cba91447b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:107 (pdfio: pdfioContentSetStrokeColorGray)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-107) · [Адаптер LMX: document.lm2:101186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101186)

- [`document\pdf\pdfioContentSetStrokeColorRGB`](../../docs/core_catalog/bindings/document.lm2#L101392)

  **Форма вызова [`pdfioContentSetStrokeColorRGB`](../../docs/core_catalog/bindings/document.lm2#L101392):**

  ```lm2
  document\pdf\pdfio\pdfioContentSetStrokeColorRGB(input_st input_r input_g input_b)
  ```

  **Реализация C:** [pdfio-content.c:1038](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1038)

  Источник: [pdfio-content.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-108) · [Адаптер LMX: document.lm2:101359](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101359) · [pdfio-content.c:1042](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1042)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_c4ab5b17c9b3613d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:108 (pdfio: pdfioContentSetStrokeColorRGB)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-108) · [Адаптер LMX: document.lm2:101359](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101359)

- [`document\pdf\pdfioContentSetStrokeColorSpace`](../../docs/core_catalog/bindings/document.lm2#L101088)

  **Форма вызова [`pdfioContentSetStrokeColorSpace`](../../docs/core_catalog/bindings/document.lm2#L101088):**

  ```lm2
  document\pdf\pdfio\pdfioContentSetStrokeColorSpace(input_st input_name)
  ```

  **Реализация C:** [pdfio-content.c:1053](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1053)

  Источник: [pdfio-content.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-109) · [Адаптер LMX: document.lm2:101075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101075) · [pdfio-content.c:1055](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1055)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_fe6fac3cc55937cb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:109 (pdfio: pdfioContentSetStrokeColorSpace)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-109) · [Адаптер LMX: document.lm2:101075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101075)

- [`document\pdf\pdfioContentStroke`](../../docs/core_catalog/bindings/document.lm2#L102221)

  **Форма вызова [`pdfioContentStroke`](../../docs/core_catalog/bindings/document.lm2#L102221):**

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

  Источник: [pdfio-content.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-118) · [Адаптер LMX: document.lm2:102191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102191)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_67d88a5d3f4d66eb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:118 (pdfio: pdfioContentStroke)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-118) · [Адаптер LMX: document.lm2:102191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102191)

- [`document\pdf\pdfioDictGetRect`](../../docs/core_catalog/bindings/document.lm2#L100513)

  **Форма вызова [`pdfioDictGetRect`](../../docs/core_catalog/bindings/document.lm2#L100513):**

  ```lm2
  document\pdf\pdfio\pdfioDictGetRect(input_dict input_key input_rect)
  ```

  **Реализация C:** [pdfio-dict.c:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-474)

  Источник: [pdfio.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-169) · [Адаптер LMX: document.lm2:100504](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100504) · [pdfio-dict.c:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-474)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_01ea15476b91ddce).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:169 (pdfio: pdfioDictGetRect)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-169) · [Адаптер LMX: document.lm2:100504](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100504)

- [`document\pdf\pdfioDictSetRect`](../../docs/core_catalog/bindings/document.lm2#L100526)

  **Форма вызова [`pdfioDictSetRect`](../../docs/core_catalog/bindings/document.lm2#L100526):**

  ```lm2
  document\pdf\pdfio\pdfioDictSetRect(input_dict input_key input_value)
  ```

  **Реализация C:** [pdfio-dict.c:973](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-973)

  Источник: [pdfio.h:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-182) · [Адаптер LMX: document.lm2:100517](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100517) · [pdfio-dict.c:973](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-973)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_6091de99c0c3604e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio.h:182 (pdfio: pdfioDictSetRect)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-182) · [Адаптер LMX: document.lm2:100517](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100517)

- [`document\pdf\pdfioPageDictAddColorSpace`](../../docs/core_catalog/bindings/document.lm2#L100451)

  Помощники по словарям страниц...

  **Форма вызова [`pdfioPageDictAddColorSpace`](../../docs/core_catalog/bindings/document.lm2#L100451):**

  ```lm2
  document\pdf\pdfio\pdfioPageDictAddColorSpace(input_dict input_name input_data)
  ```

  **Реализация C:** [pdfio-content.c:2333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-2333)

  Источник: [pdfio-content.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-147) · [Адаптер LMX: document.lm2:100441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100441) · [pdfio-content.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-148) · [Адаптер LMX: document.lm2:100441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100441)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_0636184d04090281).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:148 (pdfio: pdfioPageDictAddColorSpace)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-148) · [Адаптер LMX: document.lm2:100441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100441)

<a id="purpose-images"></a>
## Изображения

Изображение создают из файла или массива пикселей, связывают с ресурсами страницы и размещают в её координатах. Размеры изображения и размер на странице задаются отдельно.

| Аргументы | Назначение и использование |
| --- | --- |
| `pdf`, `obj`, `page`, `dict`, `st` | Документ, страница, PDF-объект, словарь/массив, поток содержимого или шрифт. Эти объекты создаются в контексте соответствующего документа. |
| `x`, `y`, `display_width`, `display_height`, `width`, `height` | Координаты и размеры в пространстве страницы PDF. Display_width/display_height задают размер размещения изображения отдельно от его пиксельных размеров. |
| `data`, `interpolate`, `len`, `color_data`, `w`, `h`, `width`, `height` | Исходные пиксели с размерами/числом каналов либо файл изображения. Alpha описывает прозрачность, interpolate выбирает интерполяцию при масштабировании. |

- [`document\pdf\pdf_add_image_data`](../../docs/core_catalog/bindings/document.lm2#L99546)

  Добавьте данные изображения в качестве изображения в документ. Данные изображения должны быть в одном из format: JPEG, PNG, PPM  или BMP.

  **Результат:** < 0 в случае неудачи, >= 0 в случае успеха.

  **Форма вызова [`pdf_add_image_data`](../../docs/core_catalog/bindings/document.lm2#L99546):**

  ```lm2
  document\pdf\pdfgen\pdf_add_image_data(input_pdf input_page input_x input_y input_display_width input_display_height input_data input_len)
  ```

  **Реализация C:** [pdfgen.c:2803](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-2803)

  Источник: [pdfgen.h:524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-524) · [Адаптер LMX: document.lm2:99528](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99528) · [pdfgen.h:537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-537) · [Адаптер LMX: document.lm2:99528](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99528)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_pdfgen.ru.md#method-capi_36152f0243ee3de4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfgen.h:537 (pdfgen: pdf_add_image_data)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-537) · [Адаптер LMX: document.lm2:99528](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99528)

- [`document\pdf\pdf_add_image_file`](../../docs/core_catalog/bindings/document.lm2#L99638)

  Добавьте файл изображения в качестве изображения в документ. Поддержка format изображений: JPEG, PNG, BMP  и PPM.

  **Результат:** < 0 в случае неудачи, >= 0 в случае успеха.

  **Форма вызова [`pdf_add_image_file`](../../docs/core_catalog/bindings/document.lm2#L99638):**

  ```lm2
  document\pdf\pdfgen\pdf_add_image_file(input_pdf input_page input_x input_y input_display_width input_display_height input_image_filename)
  ```

  **Реализация C:** [pdfgen.c:2829](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-2829)

  Источник: [pdfgen.h:558](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-558) · [Адаптер LMX: document.lm2:99622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99622) · [pdfgen.h:570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-570) · [Адаптер LMX: document.lm2:99622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99622)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_pdfgen.ru.md#method-capi_6f284dd1c94adb4f).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfgen.h:570 (pdfgen: pdf_add_image_file)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-570) · [Адаптер LMX: document.lm2:99622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99622)

- [`document\pdf\pdfioContentDrawImage`](../../docs/core_catalog/bindings/document.lm2#L101130)

  **Форма вызова [`pdfioContentDrawImage`](../../docs/core_catalog/bindings/document.lm2#L101130):**

  ```lm2
  document\pdf\pdfio\pdfioContentDrawImage(input_st input_name input_x input_y input_w input_h)
  ```

  **Реализация C:** [pdfio-content.c:545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-545)

  Источник: [pdfio-content.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-74) · [Адаптер LMX: document.lm2:101118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101118) · [pdfio-content.c:551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-551)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_f804db2d77f5232a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:74 (pdfio: pdfioContentDrawImage)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-74) · [Адаптер LMX: document.lm2:101118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101118)

- [`document\pdf\pdfioFileCreateImageObjFromData`](../../docs/core_catalog/bindings/document.lm2#L100754)

  **Форма вызова [`pdfioFileCreateImageObjFromData`](../../docs/core_catalog/bindings/document.lm2#L100754):**

  ```lm2
  document\pdf\pdfio\pdfioFileCreateImageObjFromData(input_pdf input_data input_width input_height input_num_colors input_color_data input_alpha input_interpolate)
  ```

  **Реализация C:** [pdfio-content.c:2076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-2076)

  Источник: [pdfio-content.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-139) · [Адаптер LMX: document.lm2:100738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100738) · [pdfio-content.c:2083](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-2083)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_bcd8ecace4475d34).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:139 (pdfio: pdfioFileCreateImageObjFromData)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-139) · [Адаптер LMX: document.lm2:100738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100738)

- [`document\pdf\pdfioFileCreateImageObjFromFile`](../../docs/core_catalog/bindings/document.lm2#L100691)

  **Форма вызова [`pdfioFileCreateImageObjFromFile`](../../docs/core_catalog/bindings/document.lm2#L100691):**

  ```lm2
  document\pdf\pdfio\pdfioFileCreateImageObjFromFile(input_pdf input_filename input_interpolate)
  ```

  **Реализация C:** [pdfio-content.c:2141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-2141)

  Источник: [pdfio-content.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-140) · [Адаптер LMX: document.lm2:100682](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100682) · [pdfio-content.c:2143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-2143)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_a680ea7c40fe031f).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:140 (pdfio: pdfioFileCreateImageObjFromFile)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-140) · [Адаптер LMX: document.lm2:100682](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100682)

- [`document\pdf\pdfioImageGetBytesPerLine`](../../docs/core_catalog/bindings/document.lm2#L102158)

  Помощники object изображения...

  **Форма вызова [`pdfioImageGetBytesPerLine`](../../docs/core_catalog/bindings/document.lm2#L102158):**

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

  Источник: [pdfio-content.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-142) · [Адаптер LMX: document.lm2:102152](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102152) · [pdfio-content.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-143) · [Адаптер LMX: document.lm2:102152](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102152)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_663a1ea8da87e7af).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:143 (pdfio: pdfioImageGetBytesPerLine)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-143) · [Адаптер LMX: document.lm2:102152](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102152)

- [`document\pdf\pdfioImageGetHeight`](../../docs/core_catalog/bindings/document.lm2#L102116)

  **Форма вызова [`pdfioImageGetHeight`](../../docs/core_catalog/bindings/document.lm2#L102116):**

  ```lm2
  document\pdf\pdfio\pdfioImageGetHeight(input_obj)
  ```

  **Реализация C:** [pdfio-content.c:2293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-2293)

  Источник: [pdfio-content.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-144) · [Адаптер LMX: document.lm2:102111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102111)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_e08c9a4261551b90).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:144 (pdfio: pdfioImageGetHeight)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-144) · [Адаптер LMX: document.lm2:102111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102111)

- [`document\pdf\pdfioImageGetWidth`](../../docs/core_catalog/bindings/document.lm2#L102121)

  **Форма вызова [`pdfioImageGetWidth`](../../docs/core_catalog/bindings/document.lm2#L102121):**

  ```lm2
  document\pdf\pdfio\pdfioImageGetWidth(input_obj)
  ```

  **Реализация C:** [pdfio-content.c:2307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-2307)

  Источник: [pdfio-content.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-145) · [Адаптер LMX: document.lm2:102111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102111)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_a8bfb63f2398818a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:145 (pdfio: pdfioImageGetWidth)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-145) · [Адаптер LMX: document.lm2:102111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102111)

- [`document\pdf\pdfioPageDictAddImage`](../../docs/core_catalog/bindings/document.lm2#L100499)

  **Форма вызова [`pdfioPageDictAddImage`](../../docs/core_catalog/bindings/document.lm2#L100499):**

  ```lm2
  document\pdf\pdfio\pdfioPageDictAddImage(input_dict input_name input_obj)
  ```

  **Реализация C:** [pdfio-content.c:2422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-2422)

  Источник: [pdfio-content.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-150) · [Адаптер LMX: document.lm2:100483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100483) · [pdfio-content.c:2423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-2423)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_a7de139d690938e1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfio-content.h:150 (pdfio: pdfioPageDictAddImage)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-150) · [Адаптер LMX: document.lm2:100483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100483)

<a id="purpose-links"></a>
## Ссылки, аннотации и навигация

Закладка связывает подпись с местом в документе и может входить в иерархию закладок. Она задаёт навигацию независимо от графического содержимого страницы.

| Аргументы | Назначение и использование |
| --- | --- |
| `pdf`, `page` | Документ, страница, PDF-объект, словарь/массив, поток содержимого или шрифт. Эти объекты создаются в контексте соответствующего документа. |
| `parent`, `name`, `page` | Родительская закладка, её подпись и целевая страница. Parent задаёт место новой записи в дереве навигации. |

- [`document\pdf\pdf_add_bookmark`](../../docs/core_catalog/bindings/document.lm2#L99736)

  Добавить закладку в документ

  **Результат:** < 0 в случае неудачи, новый идентификатор закладки в случае успеха

  **Форма вызова [`pdf_add_bookmark`](../../docs/core_catalog/bindings/document.lm2#L99736):**

  ```lm2
  document\pdf\pdfgen\pdf_add_bookmark(input_pdf input_page input_parent input_name)
  ```

  <a id="worked-capi_03b8acb9845478f8"></a>
  **Пример на LMX · `pdf_add_bookmark`**

  Сверим ответ `pdf_add_bookmark` с контрольным значением `expected` того же типа.

  ```lm2
  int:
      observed := document\pdf\pdfgen\pdf_add_bookmark(pdf page parent name)
      matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация C:** [pdfgen.c:1179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-1179)

  Источник: [pdfgen.h:486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-486) · [Адаптер LMX: document.lm2:99722](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99722) · [pdfgen.h:496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-496) · [Адаптер LMX: document.lm2:99722](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99722)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_pdfgen.ru.md#method-capi_03b8acb9845478f8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Portable Document Format](https://ru.wikipedia.org/wiki/Portable_Document_Format) · [Исходник C: pdfgen.h:496 (pdfgen: pdf_add_bookmark)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-496) · [Адаптер LMX: document.lm2:99722](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99722)

[Все группы операторов](../operators.ru.md)
