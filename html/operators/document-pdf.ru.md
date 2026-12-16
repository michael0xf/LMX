# Документы PDF

Документы PDF — библиотеки PDFGen и PDFio.

[Все группы операторов](../operators.ru.md)

**Adapter** — метод LMX, который передаёт аргументы функции внешней библиотеки. Таблицы используют имена её параметров. [Имена полей LMX, вызов и результат adapter](../operators.ru.md#adapter-use).

Группа: `document.pdf`.

| Библиотека | Справка | Adapters | Что делает |
| --- | --- | --- | --- |
| PDFGen | [Справка](../../docs/core_catalog/bindings/documents_pdfgen.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/documents_pdfgen.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L97172) | Создание PDF-документов, страниц, текста и векторной графики. |
| PDFio | [Справка](../../docs/core_catalog/bindings/pdf_extra_pdfio.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L97798) | Чтение и запись PDF. |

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

- [`document.pdf\pdf_clear_err`](../../docs/core_catalog/bindings/document.lm2#L97695)

  Подтвердите выдающуюся ошибку PDF

  **Форма вызова [`pdf_clear_err`](../../docs/core_catalog/bindings/document.lm2#L97695):**

  ```lm2
  document.pdf\pdfgen\pdf_clear_err(input_pdf)
  ```

  **Реализация C:** [pdfgen.c:574](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-574)

  Источник: [pdfgen.h:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-199) · [LMX adapter: document.lm2:97690](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-97690) · [pdfgen.h:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-203) · [LMX adapter: document.lm2:97690](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-97690)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_pdfgen.ru.md#method-capi_b1892ab295be00ea).

  <a id="reading-method-capi_b1892ab295be00ea"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdf_create`](../../docs/core_catalog/bindings/document.lm2#L97186)

  Создайте новый object PDF с заданной шириной/высотой страницы.

  **Результат:** object документа PDF или NULL в случае сбоя.

  **Форма вызова [`pdf_create`](../../docs/core_catalog/bindings/document.lm2#L97186):**

  ```lm2
  document.pdf\pdfgen\pdf_create(input_width input_height input_info)
  ```

  **Реализация C:** [pdfgen.c:686](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-686)

  Источник: [pdfgen.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-174) · [LMX adapter: document.lm2:97176](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-97176) · [pdfgen.h:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-182) · [LMX adapter: document.lm2:97176](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-97176)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_pdfgen.ru.md#method-capi_500e16312f328667).

  <a id="reading-method-capi_500e16312f328667"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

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
          pdfDocument :@document.pdf\pdfgen\struct_pdf_doc document.pdf\pdf_create(200, 100, 0)
          width :float
          signature :[5]char
          file :@Standard\File Standard\tmpfile()
          Standard\assert(pdfDocument != 0 && file != 0)
          Standard\assert(document.pdf\pdf_set_font(pdfDocument, "Courier") = 0)
          page :@document.pdf\pdfgen\struct_pdf_object document.pdf\pdf_append_page(pdfDocument)
          Standard\assert(page != 0)
          Standard\assert(document.pdf\pdf_add_text(pdfDocument, page, "Hello", 10, 20, 50, PdfgenNative.PDF_BLACK()) = 0)
          Standard\assert(document.pdf\pdf_get_font_text_width(pdfDocument, "Courier", "Hello", 10, @width) = 0 && width > 29.95 && width < 29.97)
          Standard\assert(document.pdf\pdf_save_file(pdfDocument, file) = 0)
          Standard\rewind(file)
          Standard\assert(Standard\fread(@signature[0], 1, 5, file) = 5 && Standard\memcmp(@signature[0], "%PDF-", 5) = 0)
          Standard\assert(Standard\fclose(file) = 0)
          document.pdf\pdf_destroy(pdfDocument)
          Standard\puts("PDF page: 200 x 100; text width: 29.96")
          return: 0
  ```

  При размере шрифта 10 вычисленная ширина Hello составляет около 29.96 пункта. Записанный поток начинается с %PDF-, после проверки закроем файл и освободим документ.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_pdfgen_page.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_pdfgen_page.lm3&lang=ru&ref=main#line-1)

- [`document.pdf\pdf_destroy`](../../docs/core_catalog/bindings/document.lm2#L97701)

  Уничтожить object PDF и всю связанную с ним memory.

  **Форма вызова [`pdf_destroy`](../../docs/core_catalog/bindings/document.lm2#L97701):**

  ```lm2
  document.pdf\pdfgen\pdf_destroy(input_pdf)
  ```

  **Реализация C:** [pdfgen.c:763](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-763)

  Источник: [pdfgen.h:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-185) · [LMX adapter: document.lm2:97690](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-97690) · [pdfgen.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-189) · [LMX adapter: document.lm2:97690](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-97690)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_pdfgen.ru.md#method-capi_3c5cd83b84fc9838).

  <a id="reading-method-capi_3c5cd83b84fc9838"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdf_get_err`](../../docs/core_catalog/bindings/document.lm2#L97200)

  Получить сообщение об ошибке, если какая-либо операция завершилась неудачно

  **Результат:** NULL, если нет сообщения об ошибке, в противном случае строковое описание ошибки.

  **Форма вызова [`pdf_get_err`](../../docs/core_catalog/bindings/document.lm2#L97200):**

  ```lm2
  document.pdf\pdfgen\pdf_get_err(input_pdf input_errval)
  ```

  **Реализация C:** [pdfgen.c:563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-563)

  Источник: [pdfgen.h:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-191) · [LMX adapter: document.lm2:97191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-97191) · [pdfgen.h:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-197) · [LMX adapter: document.lm2:97191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-97191)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_pdfgen.ru.md#method-capi_fd5d2c46593ba029).

  <a id="reading-method-capi_fd5d2c46593ba029"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdf_save`](../../docs/core_catalog/bindings/document.lm2#L97214)

  Сохраните данный PDF-документ с указанным именем файла.

  **Результат:** < 0 в случае неудачи, >= 0 в случае успеха.

  **Форма вызова [`pdf_save`](../../docs/core_catalog/bindings/document.lm2#L97214):**

  ```lm2
  document.pdf\pdfgen\pdf_save(input_pdf input_filename)
  ```

  <a id="worked-capi_eb75225f4319609c"></a>
  **Пример на LMX · `pdf_save`**

  Фрагмент создаёт документ и сохраняет его в moon.pdf.

  ```lm2
  pdf :@document.pdf\pdfgen\struct_pdf_doc document.pdf\pdfgen\pdf_create(200 100 0)
  filename :[]char "moon.pdf\0"
  document.pdf\pdfgen\pdf_save(pdf @filename[0])
  ```

  Проверяется код сохранения. Успешная запись файла не заменяет проверки шрифтов, reading order и пробной печати; document затем освобождают отдельной операцией.

  **Реализация C:** [pdfgen.c:1130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-1130)

  Источник: [pdfgen.h:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-269) · [LMX adapter: document.lm2:97205](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-97205) · [pdfgen.h:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-275) · [LMX adapter: document.lm2:97205](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-97205)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_pdfgen.ru.md#method-capi_eb75225f4319609c).

  <a id="reading-method-capi_eb75225f4319609c"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdf_save_file`](../../docs/core_catalog/bindings/document.lm2#L97265)

  Сохраните данный PDF-документ в указанный вывод FILE.

  **Результат:** < 0 в случае неудачи, >= 0 в случае успеха.

  **Форма вызова [`pdf_save_file`](../../docs/core_catalog/bindings/document.lm2#L97265):**

  ```lm2
  document.pdf\pdfgen\pdf_save_file(input_pdf input_fp)
  ```

  **Реализация C:** [pdfgen.c:1080](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-1080)

  Источник: [pdfgen.h:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-277) · [LMX adapter: document.lm2:97256](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-97256) · [pdfgen.h:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-283) · [LMX adapter: document.lm2:97256](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-97256)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_pdfgen.ru.md#method-capi_0d0fae05dbd2b55f).

  <a id="reading-method-capi_0d0fae05dbd2b55f"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioFileAddOutputIntent`](../../docs/core_catalog/bindings/document.lm2#L98541)

  Ресурсные помощники...

  **Форма вызова [`pdfioFileAddOutputIntent`](../../docs/core_catalog/bindings/document.lm2#L98541):**

  ```lm2
  document.pdf\pdfio\pdfioFileAddOutputIntent(input_pdf input_subtype input_condition input_cond_id input_reg_name input_info input_profile)
  ```

  **Реализация C:** [pdfio-content.c:1606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1606)

  Источник: [pdfio-content.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-132) · [LMX adapter: document.lm2:98528](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-98528) · [pdfio-content.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-133) · [LMX adapter: document.lm2:98528](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-98528)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_7079aad292a6be4e).

  <a id="reading-method-capi_7079aad292a6be4e"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioFileClose`](../../docs/core_catalog/bindings/document.lm2#L99667)

  **Форма вызова [`pdfioFileClose`](../../docs/core_catalog/bindings/document.lm2#L99667):**

  ```lm2
  document.pdf\pdfio\pdfioFileClose(input_pdf)
  ```

  **Реализация C:** [pdfio-file.c:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-113)

  Источник: [pdfio.h:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-186) · [LMX adapter: document.lm2:99662](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99662)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_8c7d83320cc8b4b1).

  <a id="reading-method-capi_8c7d83320cc8b4b1"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioFileCreate`](../../docs/core_catalog/bindings/document.lm2#L97815)

  **Форма вызова [`pdfioFileCreate`](../../docs/core_catalog/bindings/document.lm2#L97815):**

  ```lm2
  document.pdf\pdfio\pdfioFileCreate(input_filename input_version input_media_box input_crop_box input_error_cb input_error_data)
  ```

  **Реализация C:** [pdfio-file.c:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-224)

  Источник: [pdfio.h:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-187) · [LMX adapter: document.lm2:97802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-97802) · [pdfio-file.c:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-228)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_9bd08d6935a5b5fe).

  <a id="reading-method-capi_9bd08d6935a5b5fe"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioFileCreateArrayObj`](../../docs/core_catalog/bindings/document.lm2#L98686)

  **Форма вызова [`pdfioFileCreateArrayObj`](../../docs/core_catalog/bindings/document.lm2#L98686):**

  ```lm2
  document.pdf\pdfio\pdfioFileCreateArrayObj(input_pdf input_array)
  ```

  **Реализация C:** [pdfio-file.c:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-273)

  Источник: [pdfio.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-188) · [LMX adapter: document.lm2:98679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-98679) · [pdfio-file.c:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-275)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_83678cc67e2bdbe3).

  <a id="reading-method-capi_83678cc67e2bdbe3"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioFileCreateICCObjFromData`](../../docs/core_catalog/bindings/document.lm2#L98597)

  **Форма вызова [`pdfioFileCreateICCObjFromData`](../../docs/core_catalog/bindings/document.lm2#L98597):**

  ```lm2
  document.pdf\pdfio\pdfioFileCreateICCObjFromData(input_pdf input_data input_datalen input_num_colors)
  ```

  **Реализация C:** [pdfio-content.c:1927](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1927)

  Источник: [pdfio-content.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-137) · [LMX adapter: document.lm2:98587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-98587) · [pdfio-content.c:1929](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1929)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_9660ffe5004b27a6).

  <a id="reading-method-capi_9660ffe5004b27a6"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioFileCreateICCObjFromFile`](../../docs/core_catalog/bindings/document.lm2#L98582)

  **Форма вызова [`pdfioFileCreateICCObjFromFile`](../../docs/core_catalog/bindings/document.lm2#L98582):**

  ```lm2
  document.pdf\pdfio\pdfioFileCreateICCObjFromFile(input_pdf input_filename input_num_colors)
  ```

  **Реализация C:** [pdfio-content.c:1981](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1981)

  Источник: [pdfio-content.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-138) · [LMX adapter: document.lm2:98573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-98573) · [pdfio-content.c:1983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1983)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_732da73ede054eeb).

  <a id="reading-method-capi_732da73ede054eeb"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioFileCreateNameObj`](../../docs/core_catalog/bindings/document.lm2#L98461)

  **Форма вызова [`pdfioFileCreateNameObj`](../../docs/core_catalog/bindings/document.lm2#L98461):**

  ```lm2
  document.pdf\pdfio\pdfioFileCreateNameObj(input_pdf input_name)
  ```

  **Реализация C:** [pdfio-file.c:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-301)

  Источник: [pdfio.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-189) · [LMX adapter: document.lm2:98448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-98448) · [pdfio-file.c:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-303)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_b0a89d4f8e4e2c25).

  <a id="reading-method-capi_b0a89d4f8e4e2c25"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioFileCreateNumberObj`](../../docs/core_catalog/bindings/document.lm2#L98646)

  **Форма вызова [`pdfioFileCreateNumberObj`](../../docs/core_catalog/bindings/document.lm2#L98646):**

  ```lm2
  document.pdf\pdfio\pdfioFileCreateNumberObj(input_pdf input_number)
  ```

  **Реализация C:** [pdfio-file.c:332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-332)

  Источник: [pdfio.h:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-190) · [LMX adapter: document.lm2:98639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-98639) · [pdfio-file.c:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-334)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_537d048bcaa53a6a).

  <a id="reading-method-capi_537d048bcaa53a6a"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioFileCreateObj`](../../docs/core_catalog/bindings/document.lm2#L98709)

  **Форма вызова [`pdfioFileCreateObj`](../../docs/core_catalog/bindings/document.lm2#L98709):**

  ```lm2
  document.pdf\pdfio\pdfioFileCreateObj(input_pdf input_dict)
  ```

  **Реализация C:** [pdfio-file.c:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-355)

  Источник: [pdfio.h:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-191) · [LMX adapter: document.lm2:98702](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-98702) · [pdfio-file.c:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-357)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_2c92acc93ae015b4).

  <a id="reading-method-capi_2c92acc93ae015b4"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioFileCreateOutput`](../../docs/core_catalog/bindings/document.lm2#L97888)

  **Форма вызова [`pdfioFileCreateOutput`](../../docs/core_catalog/bindings/document.lm2#L97888):**

  ```lm2
  document.pdf\pdfio\pdfioFileCreateOutput(input_output_cb input_output_ctx input_version input_media_box input_crop_box input_error_cb input_error_data)
  ```

  **Реализация C:** [pdfio-file.c:493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-493)

  Источник: [pdfio.h:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-192) · [LMX adapter: document.lm2:97872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-97872) · [pdfio-file.c:498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-498)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_8bccf6e25ad6ec03).

  <a id="reading-method-capi_8bccf6e25ad6ec03"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioFileCreateTemporary`](../../docs/core_catalog/bindings/document.lm2#L97909)

  **Форма вызова [`pdfioFileCreateTemporary`](../../docs/core_catalog/bindings/document.lm2#L97909):**

  ```lm2
  document.pdf\pdfio\pdfioFileCreateTemporary(input_buffer input_bufsize input_version input_media_box input_crop_box input_error_cb input_error_data)
  ```

  **Реализация C:** [pdfio-file.c:645](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-645)

  Источник: [pdfio.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-196) · [LMX adapter: document.lm2:97893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-97893) · [pdfio-file.c:646](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-646)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_dca4b105afdc5e09).

  <a id="reading-method-capi_dca4b105afdc5e09"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioFileFindObj`](../../docs/core_catalog/bindings/document.lm2#L98797)

  **Форма вызова [`pdfioFileFindObj`](../../docs/core_catalog/bindings/document.lm2#L98797):**

  ```lm2
  document.pdf\pdfio\pdfioFileFindObj(input_pdf input_number)
  ```

  **Реализация C:** [pdfio-file.c:770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-770)

  Источник: [pdfio.h:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-197) · [LMX adapter: document.lm2:98790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-98790) · [pdfio-file.c:772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-772)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_e47e272a28ab7f2e).

  <a id="reading-method-capi_e47e272a28ab7f2e"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioFileGetAuthor`](../../docs/core_catalog/bindings/document.lm2#L99618)

  **Форма вызова [`pdfioFileGetAuthor`](../../docs/core_catalog/bindings/document.lm2#L99618):**

  ```lm2
  document.pdf\pdfio\pdfioFileGetAuthor(input_pdf)
  ```

  **Реализация C:** [pdfio-file.c:843](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-843)

  Источник: [pdfio.h:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-198) · [LMX adapter: document.lm2:99613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99613)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_a617f56ae03191bc).

  <a id="reading-method-capi_a617f56ae03191bc"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioFileGetCatalog`](../../docs/core_catalog/bindings/document.lm2#L99695)

  **Форма вызова [`pdfioFileGetCatalog`](../../docs/core_catalog/bindings/document.lm2#L99695):**

  ```lm2
  document.pdf\pdfio\pdfioFileGetCatalog(input_pdf)
  ```

  **Реализация C:** [pdfio-file.c:856](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-856)

  Источник: [pdfio.h:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-199) · [LMX adapter: document.lm2:99685](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99685)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_49b3974d4832d03a).

  <a id="reading-method-capi_49b3974d4832d03a"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioFileGetCreationDate`](../../docs/core_catalog/bindings/document.lm2#L99718)

  **Форма вызова [`pdfioFileGetCreationDate`](../../docs/core_catalog/bindings/document.lm2#L99718):**

  ```lm2
  document.pdf\pdfio\pdfioFileGetCreationDate(input_pdf)
  ```

  **Реализация C:** [pdfio-file.c:867](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-867)

  Источник: [pdfio.h:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-200) · [LMX adapter: document.lm2:99713](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99713) · [pdfio-file.c:868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-868)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_dda0ee773c21930c).

  <a id="reading-method-capi_dda0ee773c21930c"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioFileGetCreator`](../../docs/core_catalog/bindings/document.lm2#L99623)

  **Форма вызова [`pdfioFileGetCreator`](../../docs/core_catalog/bindings/document.lm2#L99623):**

  ```lm2
  document.pdf\pdfio\pdfioFileGetCreator(input_pdf)
  ```

  **Реализация C:** [pdfio-file.c:879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-879)

  Источник: [pdfio.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-201) · [LMX adapter: document.lm2:99613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99613)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_0baacf83b9eef2e2).

  <a id="reading-method-capi_0baacf83b9eef2e2"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioFileGetID`](../../docs/core_catalog/bindings/document.lm2#L99681)

  **Форма вызова [`pdfioFileGetID`](../../docs/core_catalog/bindings/document.lm2#L99681):**

  ```lm2
  document.pdf\pdfio\pdfioFileGetID(input_pdf)
  ```

  **Реализация C:** [pdfio-file.c:890](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-890)

  Источник: [pdfio.h:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-202) · [LMX adapter: document.lm2:99671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99671)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_81edc6144a9d8934).

  <a id="reading-method-capi_81edc6144a9d8934"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioFileGetKeywords`](../../docs/core_catalog/bindings/document.lm2#L99628)

  **Форма вызова [`pdfioFileGetKeywords`](../../docs/core_catalog/bindings/document.lm2#L99628):**

  ```lm2
  document.pdf\pdfio\pdfioFileGetKeywords(input_pdf)
  ```

  **Реализация C:** [pdfio-file.c:901](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-901)

  Источник: [pdfio.h:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-203) · [LMX adapter: document.lm2:99613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99613)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_191cf252350cbe23).

  <a id="reading-method-capi_191cf252350cbe23"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioFileGetLanguage`](../../docs/core_catalog/bindings/document.lm2#L99633)

  **Форма вызова [`pdfioFileGetLanguage`](../../docs/core_catalog/bindings/document.lm2#L99633):**

  ```lm2
  document.pdf\pdfio\pdfioFileGetLanguage(input_pdf)
  ```

  **Реализация C:** [pdfio-file.c:919](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-919)

  Источник: [pdfio.h:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-204) · [LMX adapter: document.lm2:99613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99613)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_2a3154217aa0ede6).

  <a id="reading-method-capi_2a3154217aa0ede6"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioFileGetModificationDate`](../../docs/core_catalog/bindings/document.lm2#L99723)

  **Форма вызова [`pdfioFileGetModificationDate`](../../docs/core_catalog/bindings/document.lm2#L99723):**

  ```lm2
  document.pdf\pdfio\pdfioFileGetModificationDate(input_pdf)
  ```

  **Реализация C:** [pdfio-file.c:930](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-930)

  Источник: [pdfio.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-205) · [LMX adapter: document.lm2:99713](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99713) · [pdfio-file.c:931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-931)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_a2625f64189c0220).

  <a id="reading-method-capi_a2625f64189c0220"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioFileGetName`](../../docs/core_catalog/bindings/document.lm2#L99638)

  **Форма вызова [`pdfioFileGetName`](../../docs/core_catalog/bindings/document.lm2#L99638):**

  ```lm2
  document.pdf\pdfio\pdfioFileGetName(input_pdf)
  ```

  **Реализация C:** [pdfio-file.c:942](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-942)

  Источник: [pdfio.h:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-206) · [LMX adapter: document.lm2:99613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99613)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_d2d1e65c257cc68b).

  <a id="reading-method-capi_d2d1e65c257cc68b"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioFileGetNumObjs`](../../docs/core_catalog/bindings/document.lm2#L99704)

  **Форма вызова [`pdfioFileGetNumObjs`](../../docs/core_catalog/bindings/document.lm2#L99704):**

  ```lm2
  document.pdf\pdfio\pdfioFileGetNumObjs(input_pdf)
  ```

  **Реализация C:** [pdfio-file.c:953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-953)

  Источник: [pdfio.h:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-207) · [LMX adapter: document.lm2:99699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99699) · [pdfio-file.c:954](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-954)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_322089d78a78cf0b).

  <a id="reading-method-capi_322089d78a78cf0b"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioFileGetObj`](../../docs/core_catalog/bindings/document.lm2#L98780)

  **Форма вызова [`pdfioFileGetObj`](../../docs/core_catalog/bindings/document.lm2#L98780):**

  ```lm2
  document.pdf\pdfio\pdfioFileGetObj(input_pdf input_n)
  ```

  **Реализация C:** [pdfio-file.c:976](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-976)

  Источник: [pdfio.h:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-209) · [LMX adapter: document.lm2:98773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-98773) · [pdfio-file.c:977](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-977)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_32042c636a7f8331).

  <a id="reading-method-capi_32042c636a7f8331"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioFileGetPermissions`](../../docs/core_catalog/bindings/document.lm2#L98733)

  **Форма вызова [`pdfioFileGetPermissions`](../../docs/core_catalog/bindings/document.lm2#L98733):**

  ```lm2
  document.pdf\pdfio\pdfioFileGetPermissions(input_pdf input_encryption)
  ```

  **Реализация C:** [pdfio-file.c:1009](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-1009)

  Источник: [pdfio.h:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-211) · [LMX adapter: document.lm2:98726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-98726) · [pdfio-file.c:1011](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-1011)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_2cf55b91a7bd2ac7).

  <a id="reading-method-capi_2cf55b91a7bd2ac7"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioFileGetProducer`](../../docs/core_catalog/bindings/document.lm2#L99643)

  **Форма вызова [`pdfioFileGetProducer`](../../docs/core_catalog/bindings/document.lm2#L99643):**

  ```lm2
  document.pdf\pdfio\pdfioFileGetProducer(input_pdf)
  ```

  **Реализация C:** [pdfio-file.c:1035](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-1035)

  Источник: [pdfio.h:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-212) · [LMX adapter: document.lm2:99613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99613)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_f7dd830c197fdd13).

  <a id="reading-method-capi_f7dd830c197fdd13"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioFileGetSubject`](../../docs/core_catalog/bindings/document.lm2#L99648)

  **Форма вызова [`pdfioFileGetSubject`](../../docs/core_catalog/bindings/document.lm2#L99648):**

  ```lm2
  document.pdf\pdfio\pdfioFileGetSubject(input_pdf)
  ```

  **Реализация C:** [pdfio-file.c:1046](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-1046)

  Источник: [pdfio.h:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-213) · [LMX adapter: document.lm2:99613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99613)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_bc819fc664b890e8).

  <a id="reading-method-capi_bc819fc664b890e8"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioFileGetTitle`](../../docs/core_catalog/bindings/document.lm2#L99653)

  **Форма вызова [`pdfioFileGetTitle`](../../docs/core_catalog/bindings/document.lm2#L99653):**

  ```lm2
  document.pdf\pdfio\pdfioFileGetTitle(input_pdf)
  ```

  **Реализация C:** [pdfio-file.c:1057](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-1057)

  Источник: [pdfio.h:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-214) · [LMX adapter: document.lm2:99613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99613)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_5a1d4e5bcf60b5e4).

  <a id="reading-method-capi_5a1d4e5bcf60b5e4"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioFileGetVersion`](../../docs/core_catalog/bindings/document.lm2#L99658)

  **Форма вызова [`pdfioFileGetVersion`](../../docs/core_catalog/bindings/document.lm2#L99658):**

  ```lm2
  document.pdf\pdfio\pdfioFileGetVersion(input_pdf)
  ```

  **Реализация C:** [pdfio-file.c:1068](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-1068)

  Источник: [pdfio.h:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-215) · [LMX adapter: document.lm2:99613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99613) · [pdfio-file.c:1069](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-1069)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_091a2bb6edade493).

  <a id="reading-method-capi_091a2bb6edade493"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioFileOpen`](../../docs/core_catalog/bindings/document.lm2#L97833)

  **Форма вызова [`pdfioFileOpen`](../../docs/core_catalog/bindings/document.lm2#L97833):**

  ```lm2
  document.pdf\pdfio\pdfioFileOpen(input_filename input_password_cb input_password_data input_error_cb input_error_data)
  ```

  **Реализация C:** [pdfio-file.c:1113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-1113)

  Источник: [pdfio.h:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-216) · [LMX adapter: document.lm2:97820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-97820) · [pdfio-file.c:1118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-1118)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_1c0b0a11ed43c41b).

  <a id="reading-method-capi_1c0b0a11ed43c41b"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioFileSetAuthor`](../../docs/core_catalog/bindings/document.lm2#L98493)

  **Форма вызова [`pdfioFileSetAuthor`](../../docs/core_catalog/bindings/document.lm2#L98493):**

  ```lm2
  document.pdf\pdfio\pdfioFileSetAuthor(input_pdf input_value)
  ```

  **Реализация C:** [pdfio-file.c:1262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-1262)

  Источник: [pdfio.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-217) · [LMX adapter: document.lm2:98487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-98487) · [pdfio-file.c:1262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-1262)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_03fd6e027cc3f3d9).

  <a id="reading-method-capi_03fd6e027cc3f3d9"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioFileSetCreationDate`](../../docs/core_catalog/bindings/document.lm2#L98876)

  **Форма вызова [`pdfioFileSetCreationDate`](../../docs/core_catalog/bindings/document.lm2#L98876):**

  ```lm2
  document.pdf\pdfio\pdfioFileSetCreationDate(input_pdf input_value)
  ```

  **Реализация C:** [pdfio-file.c:1275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-1275)

  Источник: [pdfio.h:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-218) · [LMX adapter: document.lm2:98870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-98870) · [pdfio-file.c:1276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-1276)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_b5e47a2de78ce8d2).

  <a id="reading-method-capi_b5e47a2de78ce8d2"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioFileSetCreator`](../../docs/core_catalog/bindings/document.lm2#L98499)

  **Форма вызова [`pdfioFileSetCreator`](../../docs/core_catalog/bindings/document.lm2#L98499):**

  ```lm2
  document.pdf\pdfio\pdfioFileSetCreator(input_pdf input_value)
  ```

  **Реализация C:** [pdfio-file.c:1289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-1289)

  Источник: [pdfio.h:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-219) · [LMX adapter: document.lm2:98487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-98487) · [pdfio-file.c:1289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-1289)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_f9f77c374fa85ccd).

  <a id="reading-method-capi_f9f77c374fa85ccd"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioFileSetKeywords`](../../docs/core_catalog/bindings/document.lm2#L98505)

  **Форма вызова [`pdfioFileSetKeywords`](../../docs/core_catalog/bindings/document.lm2#L98505):**

  ```lm2
  document.pdf\pdfio\pdfioFileSetKeywords(input_pdf input_value)
  ```

  **Реализация C:** [pdfio-file.c:1302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-1302)

  Источник: [pdfio.h:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-220) · [LMX adapter: document.lm2:98487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-98487) · [pdfio-file.c:1303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-1303)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_568f9aab629f302c).

  <a id="reading-method-capi_568f9aab629f302c"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioFileSetLanguage`](../../docs/core_catalog/bindings/document.lm2#L98511)

  **Форма вызова [`pdfioFileSetLanguage`](../../docs/core_catalog/bindings/document.lm2#L98511):**

  ```lm2
  document.pdf\pdfio\pdfioFileSetLanguage(input_pdf input_value)
  ```

  **Реализация C:** [pdfio-file.c:1323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-1323)

  Источник: [pdfio.h:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-221) · [LMX adapter: document.lm2:98487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-98487) · [pdfio-file.c:1324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-1324)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_f3d58a5d9e760e7e).

  <a id="reading-method-capi_f3d58a5d9e760e7e"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioFileSetModificationDate`](../../docs/core_catalog/bindings/document.lm2#L98882)

  **Форма вызова [`pdfioFileSetModificationDate`](../../docs/core_catalog/bindings/document.lm2#L98882):**

  ```lm2
  document.pdf\pdfio\pdfioFileSetModificationDate(input_pdf input_value)
  ```

  **Реализация C:** [pdfio-file.c:1336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-1336)

  Источник: [pdfio.h:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-222) · [LMX adapter: document.lm2:98870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-98870) · [pdfio-file.c:1337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-1337)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_e19fdbc3fba785f3).

  <a id="reading-method-capi_e19fdbc3fba785f3"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioFileSetPermissions`](../../docs/core_catalog/bindings/document.lm2#L98663)

  **Форма вызова [`pdfioFileSetPermissions`](../../docs/core_catalog/bindings/document.lm2#L98663):**

  ```lm2
  document.pdf\pdfio\pdfioFileSetPermissions(input_pdf input_permissions input_encryption input_owner_password input_user_password)
  ```

  **Реализация C:** [pdfio-file.c:1358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-1358)

  Источник: [pdfio.h:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-223) · [LMX adapter: document.lm2:98651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-98651) · [pdfio-file.c:1361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-1361)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_c8fa7890f1fc5060).

  <a id="reading-method-capi_c8fa7890f1fc5060"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioFileSetSubject`](../../docs/core_catalog/bindings/document.lm2#L98517)

  **Форма вызова [`pdfioFileSetSubject`](../../docs/core_catalog/bindings/document.lm2#L98517):**

  ```lm2
  document.pdf\pdfio\pdfioFileSetSubject(input_pdf input_value)
  ```

  **Реализация C:** [pdfio-file.c:1393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-1393)

  Источник: [pdfio.h:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-224) · [LMX adapter: document.lm2:98487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-98487) · [pdfio-file.c:1394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-1394)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_a83dc8964710e454).

  <a id="reading-method-capi_a83dc8964710e454"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioFileSetTitle`](../../docs/core_catalog/bindings/document.lm2#L98523)

  **Форма вызова [`pdfioFileSetTitle`](../../docs/core_catalog/bindings/document.lm2#L98523):**

  ```lm2
  document.pdf\pdfio\pdfioFileSetTitle(input_pdf input_value)
  ```

  **Реализация C:** [pdfio-file.c:1407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-1407)

  Источник: [pdfio.h:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-225) · [LMX adapter: document.lm2:98487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-98487) · [pdfio-file.c:1407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-1407)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_e0d9dd90df18127f).

  <a id="reading-method-capi_e0d9dd90df18127f"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioObjClose`](../../docs/core_catalog/bindings/document.lm2#L99766)

  **Форма вызова [`pdfioObjClose`](../../docs/core_catalog/bindings/document.lm2#L99766):**

  ```lm2
  document.pdf\pdfio\pdfioObjClose(input_obj)
  ```

  **Реализация C:** [pdfio-object.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=ru#line-19)

  Источник: [pdfio.h:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-227) · [LMX adapter: document.lm2:99761](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99761)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_34c9ef56968a2b02).

  <a id="reading-method-capi_34c9ef56968a2b02"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioObjCopy`](../../docs/core_catalog/bindings/document.lm2#L98757)

  **Форма вызова [`pdfioObjCopy`](../../docs/core_catalog/bindings/document.lm2#L98757):**

  ```lm2
  document.pdf\pdfio\pdfioObjCopy(input_pdf input_srcobj)
  ```

  **Реализация C:** [pdfio-object.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=ru#line-62)

  Источник: [pdfio.h:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-228) · [LMX adapter: document.lm2:98750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-98750) · [pdfio-object.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=ru#line-62)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_e7def77c0216898d).

  <a id="reading-method-capi_e7def77c0216898d"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioObjCreateStream`](../../docs/core_catalog/bindings/document.lm2#L98920)

  **Форма вызова [`pdfioObjCreateStream`](../../docs/core_catalog/bindings/document.lm2#L98920):**

  ```lm2
  document.pdf\pdfio\pdfioObjCreateStream(input_obj input_compression)
  ```

  **Реализация C:** [pdfio-object.c:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=ru#line-158)

  Источник: [pdfio.h:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-229) · [LMX adapter: document.lm2:98913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-98913) · [pdfio-object.c:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=ru#line-160)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_7a06f2cece8653a8).

  <a id="reading-method-capi_7a06f2cece8653a8"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioObjGetArray`](../../docs/core_catalog/bindings/document.lm2#L99775)

  **Форма вызова [`pdfioObjGetArray`](../../docs/core_catalog/bindings/document.lm2#L99775):**

  ```lm2
  document.pdf\pdfio\pdfioObjGetArray(input_obj)
  ```

  **Реализация C:** [pdfio-object.c:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=ru#line-252)

  Источник: [pdfio.h:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-230) · [LMX adapter: document.lm2:99770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99770)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_b1d8f3725e17f6ff).

  <a id="reading-method-capi_b1d8f3725e17f6ff"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioObjGetDict`](../../docs/core_catalog/bindings/document.lm2#L99784)

  **Форма вызова [`pdfioObjGetDict`](../../docs/core_catalog/bindings/document.lm2#L99784):**

  ```lm2
  document.pdf\pdfio\pdfioObjGetDict(input_obj)
  ```

  **Реализация C:** [pdfio-object.c:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=ru#line-272)

  Источник: [pdfio.h:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-231) · [LMX adapter: document.lm2:99779](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99779)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_58d42c4a492e5772).

  <a id="reading-method-capi_58d42c4a492e5772"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioObjGetGeneration`](../../docs/core_catalog/bindings/document.lm2#L99813)

  **Форма вызова [`pdfioObjGetGeneration`](../../docs/core_catalog/bindings/document.lm2#L99813):**

  ```lm2
  document.pdf\pdfio\pdfioObjGetGeneration(input_obj)
  ```

  **Реализация C:** [pdfio-object.c:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=ru#line-303)

  Источник: [pdfio.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-232) · [LMX adapter: document.lm2:99808](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99808)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_0181f98d2d295c21).

  <a id="reading-method-capi_0181f98d2d295c21"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioObjGetLength`](../../docs/core_catalog/bindings/document.lm2#L99799)

  **Форма вызова [`pdfioObjGetLength`](../../docs/core_catalog/bindings/document.lm2#L99799):**

  ```lm2
  document.pdf\pdfio\pdfioObjGetLength(input_obj)
  ```

  <a id="worked-capi_b90ea813a21b7f01"></a>
  **Пример на LMX · `pdfioObjGetLength`**

  Сравним результат `pdfioObjGetLength` с порогом 16, включая саму границу.

  ```lm2
  measured :size_t document.pdf\pdfio\pdfioObjGetLength(obj)
  atLeast16 :int (measured >= 16)
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  **Реализация C:** [pdfio-object.c:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=ru#line-314)

  Источник: [pdfio.h:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-233) · [LMX adapter: document.lm2:99788](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99788)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_b90ea813a21b7f01).

  <a id="reading-method-capi_b90ea813a21b7f01"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioObjGetName`](../../docs/core_catalog/bindings/document.lm2#L99733)

  **Форма вызова [`pdfioObjGetName`](../../docs/core_catalog/bindings/document.lm2#L99733):**

  ```lm2
  document.pdf\pdfio\pdfioObjGetName(input_obj)
  ```

  **Реализация C:** [pdfio-object.c:359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=ru#line-359)

  Источник: [pdfio.h:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-234) · [LMX adapter: document.lm2:99728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99728)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_53ab49c41b1c5ba9).

  <a id="reading-method-capi_53ab49c41b1c5ba9"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioObjGetNumber`](../../docs/core_catalog/bindings/document.lm2#L99804)

  **Форма вызова [`pdfioObjGetNumber`](../../docs/core_catalog/bindings/document.lm2#L99804):**

  ```lm2
  document.pdf\pdfio\pdfioObjGetNumber(input_obj)
  ```

  **Реализация C:** [pdfio-object.c:379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=ru#line-379)

  Источник: [pdfio.h:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-235) · [LMX adapter: document.lm2:99788](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99788)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_6656f1208ec031d1).

  <a id="reading-method-capi_6656f1208ec031d1"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioObjGetSubtype`](../../docs/core_catalog/bindings/document.lm2#L99738)

  **Форма вызова [`pdfioObjGetSubtype`](../../docs/core_catalog/bindings/document.lm2#L99738):**

  ```lm2
  document.pdf\pdfio\pdfioObjGetSubtype(input_obj)
  ```

  **Реализация C:** [pdfio-object.c:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=ru#line-403)

  Источник: [pdfio.h:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-236) · [LMX adapter: document.lm2:99728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99728)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_347c30898d7522d0).

  <a id="reading-method-capi_347c30898d7522d0"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioObjGetType`](../../docs/core_catalog/bindings/document.lm2#L99743)

  **Форма вызова [`pdfioObjGetType`](../../docs/core_catalog/bindings/document.lm2#L99743):**

  ```lm2
  document.pdf\pdfio\pdfioObjGetType(input_obj)
  ```

  **Реализация C:** [pdfio-object.c:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=ru#line-433)

  Источник: [pdfio.h:237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-237) · [LMX adapter: document.lm2:99728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99728)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_407e8f1f96cca2c1).

  <a id="reading-method-capi_407e8f1f96cca2c1"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioObjOpenStream`](../../docs/core_catalog/bindings/document.lm2#L98908)

  **Форма вызова [`pdfioObjOpenStream`](../../docs/core_catalog/bindings/document.lm2#L98908):**

  ```lm2
  document.pdf\pdfio\pdfioObjOpenStream(input_obj input_decode)
  ```

  **Реализация C:** [pdfio-object.c:562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=ru#line-562)

  Источник: [pdfio.h:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-238) · [LMX adapter: document.lm2:98901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-98901) · [pdfio-object.c:563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=ru#line-563)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_c66df76a41024d38).

  <a id="reading-method-capi_c66df76a41024d38"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

### Словари и массивы PDF

| Аргументы | Назначение и использование |
| --- | --- |
| `dict`, `a`, `pdf` | Документ, страница, PDF-объект, словарь/массив, поток содержимого или шрифт. Эти объекты создаются в контексте соответствующего документа. |
| `key`, `value`, `n`, `valuelen`, `length`, `cb`, `cb_data` | Ключ словаря или индекс массива, устанавливаемое значение и его длина. Callback получает ключи при обходе словаря вместе с cb_data. |

- [`document.pdf\pdfioArrayAppendArray`](../../docs/core_catalog/bindings/document.lm2#L99598)

  function...

  **Форма вызова [`pdfioArrayAppendArray`](../../docs/core_catalog/bindings/document.lm2#L99598):**

  ```lm2
  document.pdf\pdfio\pdfioArrayAppendArray(input_a input_value)
  ```

  **Реализация C:** [pdfio-array.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-25)

  Источник: [pdfio.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-128) · [LMX adapter: document.lm2:99591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99591) · [pdfio.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-132) · [LMX adapter: document.lm2:99591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99591)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_1b3155b96ef3418e).

  <a id="reading-method-capi_1b3155b96ef3418e"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioArrayAppendBinary`](../../docs/core_catalog/bindings/document.lm2#L97941)

  **Форма вызова [`pdfioArrayAppendBinary`](../../docs/core_catalog/bindings/document.lm2#L97941):**

  ```lm2
  document.pdf\pdfio\pdfioArrayAppendBinary(input_a input_value input_valuelen)
  ```

  **Реализация C:** [pdfio-array.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-49)

  Источник: [pdfio.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-133) · [LMX adapter: document.lm2:97932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-97932) · [pdfio-array.c:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-50)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_a3a65ca1df58d5a9).

  <a id="reading-method-capi_a3a65ca1df58d5a9"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioArrayAppendBoolean`](../../docs/core_catalog/bindings/document.lm2#L97965)

  **Форма вызова [`pdfioArrayAppendBoolean`](../../docs/core_catalog/bindings/document.lm2#L97965):**

  ```lm2
  document.pdf\pdfio\pdfioArrayAppendBoolean(input_a input_value)
  ```

  **Реализация C:** [pdfio-array.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-87)

  Источник: [pdfio.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-134) · [LMX adapter: document.lm2:97958](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-97958) · [pdfio-array.c:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-88)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_f12ec090c48c204c).

  <a id="reading-method-capi_f12ec090c48c204c"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioArrayAppendDate`](../../docs/core_catalog/bindings/document.lm2#L98116)

  **Форма вызова [`pdfioArrayAppendDate`](../../docs/core_catalog/bindings/document.lm2#L98116):**

  ```lm2
  document.pdf\pdfio\pdfioArrayAppendDate(input_a input_value)
  ```

  **Реализация C:** [pdfio-array.c:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-111)

  Источник: [pdfio.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-135) · [LMX adapter: document.lm2:98109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-98109) · [pdfio-array.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-112)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_49584214d88253d8).

  <a id="reading-method-capi_49584214d88253d8"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioArrayAppendDict`](../../docs/core_catalog/bindings/document.lm2#L97977)

  **Форма вызова [`pdfioArrayAppendDict`](../../docs/core_catalog/bindings/document.lm2#L97977):**

  ```lm2
  document.pdf\pdfio\pdfioArrayAppendDict(input_a input_value)
  ```

  **Реализация C:** [pdfio-array.c:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-135)

  Источник: [pdfio.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-136) · [LMX adapter: document.lm2:97970](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-97970) · [pdfio-array.c:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-136)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_e09a975179ac17a8).

  <a id="reading-method-capi_e09a975179ac17a8"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioArrayAppendName`](../../docs/core_catalog/bindings/document.lm2#L97921)

  **Форма вызова [`pdfioArrayAppendName`](../../docs/core_catalog/bindings/document.lm2#L97921):**

  ```lm2
  document.pdf\pdfio\pdfioArrayAppendName(input_a input_value)
  ```

  **Реализация C:** [pdfio-array.c:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-159)

  Источник: [pdfio.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-137) · [LMX adapter: document.lm2:97914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-97914) · [pdfio-array.c:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-160)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_13175d3256cdc4bb).

  <a id="reading-method-capi_13175d3256cdc4bb"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioArrayAppendNumber`](../../docs/core_catalog/bindings/document.lm2#L97953)

  **Форма вызова [`pdfioArrayAppendNumber`](../../docs/core_catalog/bindings/document.lm2#L97953):**

  ```lm2
  document.pdf\pdfio\pdfioArrayAppendNumber(input_a input_value)
  ```

  **Реализация C:** [pdfio-array.c:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-183)

  Источник: [pdfio.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-138) · [LMX adapter: document.lm2:97946](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-97946) · [pdfio-array.c:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-184)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_e52d5a6fcb4db201).

  <a id="reading-method-capi_e52d5a6fcb4db201"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioArrayAppendObj`](../../docs/core_catalog/bindings/document.lm2#L97989)

  **Форма вызова [`pdfioArrayAppendObj`](../../docs/core_catalog/bindings/document.lm2#L97989):**

  ```lm2
  document.pdf\pdfio\pdfioArrayAppendObj(input_a input_value)
  ```

  **Реализация C:** [pdfio-array.c:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-207)

  Источник: [pdfio.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-139) · [LMX adapter: document.lm2:97982](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-97982) · [pdfio-array.c:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-208)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_0659fad67cedef73).

  <a id="reading-method-capi_0659fad67cedef73"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioArrayCopy`](../../docs/core_catalog/bindings/document.lm2#L98675)

  **Форма вызова [`pdfioArrayCopy`](../../docs/core_catalog/bindings/document.lm2#L98675):**

  ```lm2
  document.pdf\pdfio\pdfioArrayCopy(input_pdf input_a)
  ```

  **Реализация C:** [pdfio-array.c:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-256)

  Источник: [pdfio.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-141) · [LMX adapter: document.lm2:98668](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-98668) · [pdfio-array.c:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-257)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_9b6df76da86683ba).

  <a id="reading-method-capi_9b6df76da86683ba"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioArrayCreate`](../../docs/core_catalog/bindings/document.lm2#L99676)

  **Форма вызова [`pdfioArrayCreate`](../../docs/core_catalog/bindings/document.lm2#L99676):**

  ```lm2
  document.pdf\pdfio\pdfioArrayCreate(input_pdf)
  ```

  **Реализация C:** [pdfio-array.c:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-301)

  Источник: [pdfio.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-142) · [LMX adapter: document.lm2:99671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99671)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_0a9d87dfcc2ecb2b).

  <a id="reading-method-capi_0a9d87dfcc2ecb2b"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioArrayGetArray`](../../docs/core_catalog/bindings/document.lm2#L98001)

  **Форма вызова [`pdfioArrayGetArray`](../../docs/core_catalog/bindings/document.lm2#L98001):**

  ```lm2
  document.pdf\pdfio\pdfioArrayGetArray(input_a input_n)
  ```

  **Реализация C:** [pdfio-array.c:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-406)

  Источник: [pdfio.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-143) · [LMX adapter: document.lm2:97994](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-97994) · [pdfio-array.c:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-406)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_ed3b6f95970ba498).

  <a id="reading-method-capi_ed3b6f95970ba498"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioArrayGetBinary`](../../docs/core_catalog/bindings/document.lm2#L98104)

  **Форма вызова [`pdfioArrayGetBinary`](../../docs/core_catalog/bindings/document.lm2#L98104):**

  ```lm2
  document.pdf\pdfio\pdfioArrayGetBinary(input_a input_n input_length)
  ```

  **Реализация C:** [pdfio-array.c:421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-421)

  Источник: [pdfio.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-144) · [LMX adapter: document.lm2:98095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-98095) · [pdfio-array.c:422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-422)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_d4c001a8b27eb874).

  <a id="reading-method-capi_d4c001a8b27eb874"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioArrayGetBoolean`](../../docs/core_catalog/bindings/document.lm2#L98040)

  **Форма вызова [`pdfioArrayGetBoolean`](../../docs/core_catalog/bindings/document.lm2#L98040):**

  ```lm2
  document.pdf\pdfio\pdfioArrayGetBoolean(input_a input_n)
  ```

  **Реализация C:** [pdfio-array.c:455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-455)

  Источник: [pdfio.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-145) · [LMX adapter: document.lm2:98033](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-98033) · [pdfio-array.c:455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-455)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_855bfcc9408afd67).

  <a id="reading-method-capi_855bfcc9408afd67"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioArrayGetDate`](../../docs/core_catalog/bindings/document.lm2#L98090)

  **Форма вызова [`pdfioArrayGetDate`](../../docs/core_catalog/bindings/document.lm2#L98090):**

  ```lm2
  document.pdf\pdfio\pdfioArrayGetDate(input_a input_n)
  ```

  **Реализация C:** [pdfio-array.c:470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-470)

  Источник: [pdfio.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-146) · [LMX adapter: document.lm2:98083](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-98083) · [pdfio-array.c:470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-470)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_ba3175cdd74c1cd2).

  <a id="reading-method-capi_ba3175cdd74c1cd2"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioArrayGetDict`](../../docs/core_catalog/bindings/document.lm2#L98068)

  **Форма вызова [`pdfioArrayGetDict`](../../docs/core_catalog/bindings/document.lm2#L98068):**

  ```lm2
  document.pdf\pdfio\pdfioArrayGetDict(input_a input_n)
  ```

  **Реализация C:** [pdfio-array.c:485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-485)

  Источник: [pdfio.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-147) · [LMX adapter: document.lm2:98061](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-98061) · [pdfio-array.c:485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-485)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_0013afe182a653e5).

  <a id="reading-method-capi_0013afe182a653e5"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioArrayGetName`](../../docs/core_catalog/bindings/document.lm2#L98012)

  **Форма вызова [`pdfioArrayGetName`](../../docs/core_catalog/bindings/document.lm2#L98012):**

  ```lm2
  document.pdf\pdfio\pdfioArrayGetName(input_a input_n)
  ```

  **Реализация C:** [pdfio-array.c:500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-500)

  Источник: [pdfio.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-148) · [LMX adapter: document.lm2:98005](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-98005) · [pdfio-array.c:500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-500)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_b42190da4c35685d).

  <a id="reading-method-capi_b42190da4c35685d"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioArrayGetNumber`](../../docs/core_catalog/bindings/document.lm2#L98029)

  **Форма вызова [`pdfioArrayGetNumber`](../../docs/core_catalog/bindings/document.lm2#L98029):**

  ```lm2
  document.pdf\pdfio\pdfioArrayGetNumber(input_a input_n)
  ```

  **Реализация C:** [pdfio-array.c:515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-515)

  Источник: [pdfio.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-149) · [LMX adapter: document.lm2:98022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-98022) · [pdfio-array.c:515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-515)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_644109ee9227e8f5).

  <a id="reading-method-capi_644109ee9227e8f5"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioArrayGetObj`](../../docs/core_catalog/bindings/document.lm2#L98079)

  **Форма вызова [`pdfioArrayGetObj`](../../docs/core_catalog/bindings/document.lm2#L98079):**

  ```lm2
  document.pdf\pdfio\pdfioArrayGetObj(input_a input_n)
  ```

  **Реализация C:** [pdfio-array.c:530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-530)

  Источник: [pdfio.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-150) · [LMX adapter: document.lm2:98072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-98072) · [pdfio-array.c:530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-530)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_5a377cfc177162a5).

  <a id="reading-method-capi_5a377cfc177162a5"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioArrayGetType`](../../docs/core_catalog/bindings/document.lm2#L98057)

  **Форма вызова [`pdfioArrayGetType`](../../docs/core_catalog/bindings/document.lm2#L98057):**

  ```lm2
  document.pdf\pdfio\pdfioArrayGetType(input_a input_n)
  ```

  **Реализация C:** [pdfio-array.c:595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-595)

  Источник: [pdfio.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-153) · [LMX adapter: document.lm2:98050](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-98050) · [pdfio-array.c:595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-595)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_1a762650a2955b6b).

  <a id="reading-method-capi_1a762650a2955b6b"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioArrayRemove`](../../docs/core_catalog/bindings/document.lm2#L98046)

  **Форма вызова [`pdfioArrayRemove`](../../docs/core_catalog/bindings/document.lm2#L98046):**

  ```lm2
  document.pdf\pdfio\pdfioArrayRemove(input_a input_n)
  ```

  **Реализация C:** [pdfio-array.c:675](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-675)

  Источник: [pdfio.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-154) · [LMX adapter: document.lm2:98033](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-98033) · [pdfio-array.c:675](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-675)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_8d8fa98a07dbc8d8).

  <a id="reading-method-capi_8d8fa98a07dbc8d8"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioDictClear`](../../docs/core_catalog/bindings/document.lm2#L98167)

  **Форма вызова [`pdfioDictClear`](../../docs/core_catalog/bindings/document.lm2#L98167):**

  ```lm2
  document.pdf\pdfio\pdfioDictClear(input_dict input_key)
  ```

  **Реализация C:** [pdfio-dict.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-28)

  Источник: [pdfio.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-156) · [LMX adapter: document.lm2:98160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-98160) · [pdfio-dict.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-28)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_dcea4bff082ebb68).

  <a id="reading-method-capi_dcea4bff082ebb68"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioDictCopy`](../../docs/core_catalog/bindings/document.lm2#L98698)

  **Форма вызова [`pdfioDictCopy`](../../docs/core_catalog/bindings/document.lm2#L98698):**

  ```lm2
  document.pdf\pdfio\pdfioDictCopy(input_pdf input_dict)
  ```

  **Реализация C:** [pdfio-dict.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-71)

  Источник: [pdfio.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-157) · [LMX adapter: document.lm2:98691](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-98691) · [pdfio-dict.c:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-72)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_28f401304fa125cf).

  <a id="reading-method-capi_28f401304fa125cf"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioDictCreate`](../../docs/core_catalog/bindings/document.lm2#L99690)

  **Форма вызова [`pdfioDictCreate`](../../docs/core_catalog/bindings/document.lm2#L99690):**

  ```lm2
  document.pdf\pdfio\pdfioDictCreate(input_pdf)
  ```

  **Реализация C:** [pdfio-dict.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-157)

  Источник: [pdfio.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-158) · [LMX adapter: document.lm2:99685](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99685)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_e5966116ce8840a5).

  <a id="reading-method-capi_e5966116ce8840a5"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioDictGetArray`](../../docs/core_catalog/bindings/document.lm2#L98201)

  **Форма вызова [`pdfioDictGetArray`](../../docs/core_catalog/bindings/document.lm2#L98201):**

  ```lm2
  document.pdf\pdfio\pdfioDictGetArray(input_dict input_key)
  ```

  **Реализация C:** [pdfio-dict.c:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-267)

  Источник: [pdfio.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-159) · [LMX adapter: document.lm2:98194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-98194) · [pdfio-dict.c:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-267)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_5311a9a5e732262c).

  <a id="reading-method-capi_5311a9a5e732262c"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioDictGetBinary`](../../docs/core_catalog/bindings/document.lm2#L98404)

  **Форма вызова [`pdfioDictGetBinary`](../../docs/core_catalog/bindings/document.lm2#L98404):**

  ```lm2
  document.pdf\pdfio\pdfioDictGetBinary(input_dict input_key input_length)
  ```

  **Реализация C:** [pdfio-dict.c:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-285)

  Источник: [pdfio.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-160) · [LMX adapter: document.lm2:98395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-98395) · [pdfio-dict.c:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-285)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_ff0235f42d6affb6).

  <a id="reading-method-capi_ff0235f42d6affb6"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioDictGetBoolean`](../../docs/core_catalog/bindings/document.lm2#L98173)

  **Форма вызова [`pdfioDictGetBoolean`](../../docs/core_catalog/bindings/document.lm2#L98173):**

  ```lm2
  document.pdf\pdfio\pdfioDictGetBoolean(input_dict input_key)
  ```

  **Реализация C:** [pdfio-dict.c:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-318)

  Источник: [pdfio.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-161) · [LMX adapter: document.lm2:98160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-98160) · [pdfio-dict.c:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-318)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_9e68e57ff023da41).

  <a id="reading-method-capi_9e68e57ff023da41"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioDictGetDate`](../../docs/core_catalog/bindings/document.lm2#L98223)

  **Форма вызова [`pdfioDictGetDate`](../../docs/core_catalog/bindings/document.lm2#L98223):**

  ```lm2
  document.pdf\pdfio\pdfioDictGetDate(input_dict input_key)
  ```

  **Реализация C:** [pdfio-dict.c:336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-336)

  Источник: [pdfio.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-162) · [LMX adapter: document.lm2:98216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-98216) · [pdfio-dict.c:336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-336)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_a413c6aa81077318).

  <a id="reading-method-capi_a413c6aa81077318"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioDictGetDict`](../../docs/core_catalog/bindings/document.lm2#L98128)

  **Форма вызова [`pdfioDictGetDict`](../../docs/core_catalog/bindings/document.lm2#L98128):**

  ```lm2
  document.pdf\pdfio\pdfioDictGetDict(input_dict input_key)
  ```

  **Реализация C:** [pdfio-dict.c:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-354)

  Источник: [pdfio.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-163) · [LMX adapter: document.lm2:98121](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-98121) · [pdfio-dict.c:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-354)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_2e2523a00a02bf11).

  <a id="reading-method-capi_2e2523a00a02bf11"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioDictGetKey`](../../docs/core_catalog/bindings/document.lm2#L98443)

  **Форма вызова [`pdfioDictGetKey`](../../docs/core_catalog/bindings/document.lm2#L98443):**

  ```lm2
  document.pdf\pdfio\pdfioDictGetKey(input_dict input_n)
  ```

  **Реализация C:** [pdfio-dict.c:395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-395)

  Источник: [pdfio.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-164) · [LMX adapter: document.lm2:98436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-98436) · [pdfio-dict.c:395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-395)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_7f28308c4830d8da).

  <a id="reading-method-capi_7f28308c4830d8da"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioDictGetName`](../../docs/core_catalog/bindings/document.lm2#L98139)

  **Форма вызова [`pdfioDictGetName`](../../docs/core_catalog/bindings/document.lm2#L98139):**

  ```lm2
  document.pdf\pdfio\pdfioDictGetName(input_dict input_key)
  ```

  **Реализация C:** [pdfio-dict.c:407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-407)

  Источник: [pdfio.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-165) · [LMX adapter: document.lm2:98132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-98132) · [pdfio-dict.c:407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-407)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_33a23cff58521e3b).

  <a id="reading-method-capi_33a23cff58521e3b"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioDictGetNumPairs`](../../docs/core_catalog/bindings/document.lm2#L99608)

  **Форма вызова [`pdfioDictGetNumPairs`](../../docs/core_catalog/bindings/document.lm2#L99608):**

  ```lm2
  document.pdf\pdfio\pdfioDictGetNumPairs(input_dict)
  ```

  <a id="worked-capi_2a874837a6573db7"></a>
  **Пример на LMX · `pdfioDictGetNumPairs`**

  Сравним результат `pdfioDictGetNumPairs` с порогом 16, включая саму границу.

  ```lm2
  measured :size_t document.pdf\pdfio\pdfioDictGetNumPairs(dict)
  atLeast16 :int (measured >= 16)
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  **Реализация C:** [pdfio-dict.c:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-427)

  Источник: [pdfio.h:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-166) · [LMX adapter: document.lm2:99603](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99603)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_2a874837a6573db7).

  <a id="reading-method-capi_2a874837a6573db7"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioDictGetNumber`](../../docs/core_catalog/bindings/document.lm2#L98156)

  **Форма вызова [`pdfioDictGetNumber`](../../docs/core_catalog/bindings/document.lm2#L98156):**

  ```lm2
  document.pdf\pdfio\pdfioDictGetNumber(input_dict input_key)
  ```

  **Реализация C:** [pdfio-dict.c:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-438)

  Источник: [pdfio.h:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-167) · [LMX adapter: document.lm2:98149](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-98149) · [pdfio-dict.c:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-438)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_e689e203ad953e3d).

  <a id="reading-method-capi_e689e203ad953e3d"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioDictGetObj`](../../docs/core_catalog/bindings/document.lm2#L98212)

  **Форма вызова [`pdfioDictGetObj`](../../docs/core_catalog/bindings/document.lm2#L98212):**

  ```lm2
  document.pdf\pdfio\pdfioDictGetObj(input_dict input_key)
  ```

  **Реализация C:** [pdfio-dict.c:456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-456)

  Источник: [pdfio.h:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-168) · [LMX adapter: document.lm2:98205](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-98205) · [pdfio-dict.c:456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-456)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_8d1da5fc2af4030c).

  <a id="reading-method-capi_8d1da5fc2af4030c"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioDictGetType`](../../docs/core_catalog/bindings/document.lm2#L98190)

  **Форма вызова [`pdfioDictGetType`](../../docs/core_catalog/bindings/document.lm2#L98190):**

  ```lm2
  document.pdf\pdfio\pdfioDictGetType(input_dict input_key)
  ```

  **Реализация C:** [pdfio-dict.c:582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-582)

  Источник: [pdfio.h:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-171) · [LMX adapter: document.lm2:98183](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-98183) · [pdfio-dict.c:582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-582)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_9495b9dd0e11908c).

  <a id="reading-method-capi_9495b9dd0e11908c"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioDictIterateKeys`](../../docs/core_catalog/bindings/document.lm2#L98431)

  **Форма вызова [`pdfioDictIterateKeys`](../../docs/core_catalog/bindings/document.lm2#L98431):**

  ```lm2
  document.pdf\pdfio\pdfioDictIterateKeys(input_dict input_cb input_cb_data)
  ```

  **Реализация C:** [pdfio-dict.c:651](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-651)

  Источник: [pdfio.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-172) · [LMX adapter: document.lm2:98423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-98423) · [pdfio-dict.c:653](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-653)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_a4de7bb3787b64e7).

  <a id="reading-method-capi_a4de7bb3787b64e7"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioDictSetArray`](../../docs/core_catalog/bindings/document.lm2#L98301)

  **Форма вызова [`pdfioDictSetArray`](../../docs/core_catalog/bindings/document.lm2#L98301):**

  ```lm2
  document.pdf\pdfio\pdfioDictSetArray(input_dict input_key input_value)
  ```

  **Реализация C:** [pdfio-dict.c:744](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-744)

  Источник: [pdfio.h:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-173) · [LMX adapter: document.lm2:98292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-98292) · [pdfio-dict.c:744](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-744)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_de0f585b6029b62d).

  <a id="reading-method-capi_de0f585b6029b62d"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioDictSetBinary`](../../docs/core_catalog/bindings/document.lm2#L98259)

  **Форма вызова [`pdfioDictSetBinary`](../../docs/core_catalog/bindings/document.lm2#L98259):**

  ```lm2
  document.pdf\pdfio\pdfioDictSetBinary(input_dict input_key input_value input_valuelen)
  ```

  **Реализация C:** [pdfio-dict.c:769](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-769)

  Источник: [pdfio.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-174) · [LMX adapter: document.lm2:98248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-98248) · [pdfio-dict.c:770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-770)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_abd578f3f8cadc6d).

  <a id="reading-method-capi_abd578f3f8cadc6d"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioDictSetBoolean`](../../docs/core_catalog/bindings/document.lm2#L98287)

  **Форма вызова [`pdfioDictSetBoolean`](../../docs/core_catalog/bindings/document.lm2#L98287):**

  ```lm2
  document.pdf\pdfio\pdfioDictSetBoolean(input_dict input_key input_value)
  ```

  **Реализация C:** [pdfio-dict.c:806](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-806)

  Источник: [pdfio.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-175) · [LMX adapter: document.lm2:98278](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-98278) · [pdfio-dict.c:806](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-806)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_75c769e441c49f6c).

  <a id="reading-method-capi_75c769e441c49f6c"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioDictSetDate`](../../docs/core_catalog/bindings/document.lm2#L98418)

  **Форма вызова [`pdfioDictSetDate`](../../docs/core_catalog/bindings/document.lm2#L98418):**

  ```lm2
  document.pdf\pdfio\pdfioDictSetDate(input_dict input_key input_value)
  ```

  **Реализация C:** [pdfio-dict.c:830](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-830)

  Источник: [pdfio.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-176) · [LMX adapter: document.lm2:98409](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-98409) · [pdfio-dict.c:830](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-830)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_e794d9a2ffe9cea6).

  <a id="reading-method-capi_e794d9a2ffe9cea6"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioDictSetDict`](../../docs/core_catalog/bindings/document.lm2#L98329)

  **Форма вызова [`pdfioDictSetDict`](../../docs/core_catalog/bindings/document.lm2#L98329):**

  ```lm2
  document.pdf\pdfio\pdfioDictSetDict(input_dict input_key input_value)
  ```

  **Реализация C:** [pdfio-dict.c:854](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-854)

  Источник: [pdfio.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-177) · [LMX adapter: document.lm2:98320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-98320) · [pdfio-dict.c:854](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-854)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_dc5e5c51091c2976).

  <a id="reading-method-capi_dc5e5c51091c2976"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioDictSetName`](../../docs/core_catalog/bindings/document.lm2#L98236)

  **Форма вызова [`pdfioDictSetName`](../../docs/core_catalog/bindings/document.lm2#L98236):**

  ```lm2
  document.pdf\pdfio\pdfioDictSetName(input_dict input_key input_value)
  ```

  **Реализация C:** [pdfio-dict.c:878](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-878)

  Источник: [pdfio.h:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-178) · [LMX adapter: document.lm2:98228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-98228) · [pdfio-dict.c:878](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-878)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_d6c7b222bb8f3fab).

  <a id="reading-method-capi_d6c7b222bb8f3fab"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioDictSetNull`](../../docs/core_catalog/bindings/document.lm2#L98179)

  **Форма вызова [`pdfioDictSetNull`](../../docs/core_catalog/bindings/document.lm2#L98179):**

  ```lm2
  document.pdf\pdfio\pdfioDictSetNull(input_dict input_key)
  ```

  **Реализация C:** [pdfio-dict.c:902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-902)

  Источник: [pdfio.h:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-179) · [LMX adapter: document.lm2:98160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-98160) · [pdfio-dict.c:902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-902)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_33fedf66778837c9).

  <a id="reading-method-capi_33fedf66778837c9"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioDictSetNumber`](../../docs/core_catalog/bindings/document.lm2#L98273)

  **Форма вызова [`pdfioDictSetNumber`](../../docs/core_catalog/bindings/document.lm2#L98273):**

  ```lm2
  document.pdf\pdfio\pdfioDictSetNumber(input_dict input_key input_value)
  ```

  **Реализация C:** [pdfio-dict.c:924](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-924)

  Источник: [pdfio.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-180) · [LMX adapter: document.lm2:98264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-98264) · [pdfio-dict.c:924](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-924)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_a592f32ef6534d33).

  <a id="reading-method-capi_a592f32ef6534d33"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioDictSetObj`](../../docs/core_catalog/bindings/document.lm2#L98343)

  **Форма вызова [`pdfioDictSetObj`](../../docs/core_catalog/bindings/document.lm2#L98343):**

  ```lm2
  document.pdf\pdfio\pdfioDictSetObj(input_dict input_key input_value)
  ```

  **Реализация C:** [pdfio-dict.c:948](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-948)

  Источник: [pdfio.h:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-181) · [LMX adapter: document.lm2:98334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-98334) · [pdfio-dict.c:948](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-948)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_cebb6605eb8c13ba).

  <a id="reading-method-capi_cebb6605eb8c13ba"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

### Потоки содержимого

| Аргументы | Назначение и использование |
| --- | --- |
| `st` | Документ, страница, PDF-объект, словарь/массив, поток содержимого или шрифт. Эти объекты создаются в контексте соответствующего документа. |
| `buffer`, `bytes`, `bufsize`, `s`, `format`, `varargs` | Читаемые/записываемые байты и длина, либо строка/формат вывода. Поток хранит текущую позицию между последовательными вызовами. |

- [`document.pdf\pdfioStreamClose`](../../docs/core_catalog/bindings/document.lm2#L99882)

  **Форма вызова [`pdfioStreamClose`](../../docs/core_catalog/bindings/document.lm2#L99882):**

  ```lm2
  document.pdf\pdfio\pdfioStreamClose(input_st)
  ```

  <a id="worked-capi_b25329a67df41f71"></a>
  **Пример на LMX · `pdfioStreamClose`**

  Сохраним ответ `pdfioStreamClose` и отметим его в счётчике истинных ответов.

  ```lm2
  matches :int 0
  flag :native_bool document.pdf\pdfio\pdfioStreamClose(st)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  **Реализация C:** [pdfio-stream.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=ru#line-28)

  Источник: [pdfio.h:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-244) · [LMX adapter: document.lm2:99827](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99827)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_b25329a67df41f71).

  <a id="reading-method-capi_b25329a67df41f71"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioStreamConsume`](../../docs/core_catalog/bindings/document.lm2#L99525)

  **Форма вызова [`pdfioStreamConsume`](../../docs/core_catalog/bindings/document.lm2#L99525):**

  ```lm2
  document.pdf\pdfio\pdfioStreamConsume(input_st input_bytes)
  ```

  **Реализация C:** [pdfio-stream.c:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=ru#line-347)

  Источник: [pdfio.h:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-245) · [LMX adapter: document.lm2:99518](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99518) · [pdfio-stream.c:348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=ru#line-348)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_73b1d76620870f54).

  <a id="reading-method-capi_73b1d76620870f54"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioStreamGetToken`](../../docs/core_catalog/bindings/document.lm2#L99513)

  **Форма вызова [`pdfioStreamGetToken`](../../docs/core_catalog/bindings/document.lm2#L99513):**

  ```lm2
  document.pdf\pdfio\pdfioStreamGetToken(input_st input_buffer input_bufsize)
  ```

  **Реализация C:** [pdfio-stream.c:395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=ru#line-395)

  Источник: [pdfio.h:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-246) · [LMX adapter: document.lm2:99504](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99504) · [pdfio-stream.c:397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=ru#line-397)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_a2721e1c2d10c5d6).

  <a id="reading-method-capi_a2721e1c2d10c5d6"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioStreamPeek`](../../docs/core_catalog/bindings/document.lm2#L99492)

  **Форма вызова [`pdfioStreamPeek`](../../docs/core_catalog/bindings/document.lm2#L99492):**

  ```lm2
  document.pdf\pdfio\pdfioStreamPeek(input_st input_buffer input_bytes)
  ```

  **Реализация C:** [pdfio-stream.c:661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=ru#line-661)

  Источник: [pdfio.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-247) · [LMX adapter: document.lm2:99483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99483) · [pdfio-stream.c:662](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=ru#line-662)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_f1b50d6a0e77034a).

  <a id="reading-method-capi_f1b50d6a0e77034a"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioStreamPrintf`](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_fe9c9099165e144e)

  **Форма вызова `pdfioStreamPrintf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [pdfio-stream.c:712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=ru#line-712)

  Источник: [pdfio.h:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-248) · [Описание LMX: pdf_extra_pdfio.lmx:242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fpdf_extra_pdfio.lmx&lang=ru#line-242) · [pdfio-stream.c:714](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=ru#line-714)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_fe9c9099165e144e).

  <a id="reading-method-capi_fe9c9099165e144e"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioStreamPuts`](../../docs/core_catalog/bindings/document.lm2#L98963)

  **Форма вызова [`pdfioStreamPuts`](../../docs/core_catalog/bindings/document.lm2#L98963):**

  ```lm2
  document.pdf\pdfio\pdfioStreamPuts(input_st input_s)
  ```

  **Реализация C:** [pdfio-stream.c:760](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=ru#line-760)

  Источник: [pdfio.h:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-250) · [LMX adapter: document.lm2:98956](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-98956) · [pdfio-stream.c:761](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=ru#line-761)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_be635a34b8fe5100).

  <a id="reading-method-capi_be635a34b8fe5100"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioStreamRead`](../../docs/core_catalog/bindings/document.lm2#L99499)

  **Форма вызова [`pdfioStreamRead`](../../docs/core_catalog/bindings/document.lm2#L99499):**

  ```lm2
  document.pdf\pdfio\pdfioStreamRead(input_st input_buffer input_bytes)
  ```

  **Реализация C:** [pdfio-stream.c:780](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=ru#line-780)

  Источник: [pdfio.h:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-251) · [LMX adapter: document.lm2:99483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99483) · [pdfio-stream.c:782](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=ru#line-782)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_37f9b05a7022d43a).

  <a id="reading-method-capi_37f9b05a7022d43a"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioStreamWrite`](../../docs/core_catalog/bindings/document.lm2#L99023)

  **Форма вызова [`pdfioStreamWrite`](../../docs/core_catalog/bindings/document.lm2#L99023):**

  ```lm2
  document.pdf\pdfio\pdfioStreamWrite(input_st input_buffer input_bytes)
  ```

  **Реализация C:** [pdfio-stream.c:846](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=ru#line-846)

  Источник: [pdfio.h:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-252) · [LMX adapter: document.lm2:99014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99014) · [pdfio-stream.c:848](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=ru#line-848)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_b62dbe94266a35d7).

  <a id="reading-method-capi_b62dbe94266a35d7"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

### Геометрия и состояние содержимого

| Аргументы | Назначение и использование |
| --- | --- |
| `st`, `pdf`, `page`, `dict` | Документ, страница, PDF-объект, словарь/массив, поток содержимого или шрифт. Эти объекты создаются в контексте соответствующего документа. |
| `width`, `x`, `y`, `x1`, `y1`, `x2`, `y2`, `tx` | Координаты и размеры в пространстве страницы PDF. Display_width/display_height задают размер размещения изображения отдельно от его пиксельных размеров. |
| `colour`, `fill_colour`, `border_width`, `xradius`, `yradius`, `m`, `sx`, `sy` | Цвета обводки/заливки, толщина и геометрия контура. Матрица/масштабы меняют координаты, even_odd выбирает правило заливки. |

- [`document.pdf\pdf_add_cubic_bezier`](../../docs/core_catalog/bindings/document.lm2#L97394)

  Добавьте в документ кубическую кривую Безье

  **Результат:** 0 в случае успеха, < 0 в случае неудачи.

  **Форма вызова [`pdf_add_cubic_bezier`](../../docs/core_catalog/bindings/document.lm2#L97394):**

  ```lm2
  document.pdf\pdfgen\pdf_add_cubic_bezier(input_pdf input_page input_x1 input_y1 input_x2 input_y2 input_xq1 input_yq1 input_xq2 input_yq2 input_width input_colour)
  ```

  **Реализация C:** [pdfgen.c:1805](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-1805)

  Источник: [pdfgen.h:335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-335) · [LMX adapter: document.lm2:97373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-97373) · [pdfgen.h:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-351) · [LMX adapter: document.lm2:97373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-97373)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_pdfgen.ru.md#method-capi_1a17667a1f85af20).

  <a id="reading-method-capi_1a17667a1f85af20"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdf_add_ellipse`](../../docs/core_catalog/bindings/document.lm2#L97440)

  Добавьте эллипс в документ

  **Результат:** 0 в случае успеха, < 0 в случае неудачи.

  **Форма вызова [`pdf_add_ellipse`](../../docs/core_catalog/bindings/document.lm2#L97440):**

  ```lm2
  document.pdf\pdfgen\pdf_add_ellipse(input_pdf input_page input_x input_y input_xradius input_yradius input_width input_colour input_fill_colour)
  ```

  **Реализация C:** [pdfgen.c:1899](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-1899)

  Источник: [pdfgen.h:391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-391) · [LMX adapter: document.lm2:97422](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-97422) · [pdfgen.h:404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-404) · [LMX adapter: document.lm2:97422](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-97422)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_pdfgen.ru.md#method-capi_f413221b3703a0f5).

  <a id="reading-method-capi_f413221b3703a0f5"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdf_add_polygon`](../../docs/core_catalog/bindings/document.lm2#L97351)

  Добавьте контурный многоугольник в документ

  **Результат:** 0 в случае успеха, < 0 в случае неудачи.

  **Форма вызова [`pdf_add_polygon`](../../docs/core_catalog/bindings/document.lm2#L97351):**

  ```lm2
  document.pdf\pdfgen\pdf_add_polygon(input_pdf input_page input_x input_y input_count input_border_width input_colour)
  ```

  **Реализация C:** [pdfgen.c:1992](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-1992)

  Источник: [pdfgen.h:456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-456) · [LMX adapter: document.lm2:97320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-97320) · [pdfgen.h:467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-467) · [LMX adapter: document.lm2:97320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-97320)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_pdfgen.ru.md#method-capi_989a3135dd634eb5).

  <a id="reading-method-capi_989a3135dd634eb5"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdf_add_quadratic_bezier`](../../docs/core_catalog/bindings/document.lm2#L97464)

  Добавьте в документ квадратичную кривую Безье

  **Результат:** 0 в случае успеха, < 0 в случае неудачи.

  **Форма вызова [`pdf_add_quadratic_bezier`](../../docs/core_catalog/bindings/document.lm2#L97464):**

  ```lm2
  document.pdf\pdfgen\pdf_add_quadratic_bezier(input_pdf input_page input_x1 input_y1 input_x2 input_y2 input_xq1 input_yq1 input_width input_colour)
  ```

  **Реализация C:** [pdfgen.c:1827](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-1827)

  Источник: [pdfgen.h:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-356) · [LMX adapter: document.lm2:97445](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-97445) · [pdfgen.h:370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-370) · [LMX adapter: document.lm2:97445](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-97445)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_pdfgen.ru.md#method-capi_7c342e1cfffe64f3).

  <a id="reading-method-capi_7c342e1cfffe64f3"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioContentBeginMarked`](../../docs/core_catalog/bindings/document.lm2#L99009)

  PDF function рисования контента...

  **Форма вызова [`pdfioContentBeginMarked`](../../docs/core_catalog/bindings/document.lm2#L99009):**

  ```lm2
  document.pdf\pdfio\pdfioContentBeginMarked(input_st input_tag input_dict)
  ```

  **Реализация C:** [pdfio-content.c:484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-484)

  Источник: [pdfio-content.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-71) · [LMX adapter: document.lm2:98999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-98999) · [pdfio-content.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-72) · [LMX adapter: document.lm2:98999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-98999)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_fe05d65dab9bdebe).

  <a id="reading-method-capi_fe05d65dab9bdebe"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioContentEndMarked`](../../docs/core_catalog/bindings/document.lm2#L99832)

  **Форма вызова [`pdfioContentEndMarked`](../../docs/core_catalog/bindings/document.lm2#L99832):**

  ```lm2
  document.pdf\pdfio\pdfioContentEndMarked(input_st)
  ```

  **Реализация C:** [pdfio-content.c:567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-567)

  Источник: [pdfio-content.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-75) · [LMX adapter: document.lm2:99827](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99827) · [pdfio-content.c:568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-568)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_2931cb3a9b38fa9b).

  <a id="reading-method-capi_2931cb3a9b38fa9b"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioContentMatrixConcat`](../../docs/core_catalog/bindings/document.lm2#L99460)

  **Форма вызова [`pdfioContentMatrixConcat`](../../docs/core_catalog/bindings/document.lm2#L99460):**

  ```lm2
  document.pdf\pdfio\pdfioContentMatrixConcat(input_st input_m)
  ```

  **Реализация C:** [pdfio-content.c:606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-606)

  Источник: [pdfio-content.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-78) · [LMX adapter: document.lm2:99453](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99453) · [pdfio-content.c:608](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-608)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_e76f9d4d5575d852).

  <a id="reading-method-capi_e76f9d4d5575d852"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioContentMatrixScale`](../../docs/core_catalog/bindings/document.lm2#L99160)

  **Форма вызова [`pdfioContentMatrixScale`](../../docs/core_catalog/bindings/document.lm2#L99160):**

  ```lm2
  document.pdf\pdfio\pdfioContentMatrixScale(input_st input_sx input_sy)
  ```

  **Реализация C:** [pdfio-content.c:638](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-638)

  Источник: [pdfio-content.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-80) · [LMX adapter: document.lm2:99152](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99152) · [pdfio-content.c:639](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-639)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_a35cc59cd2011c96).

  <a id="reading-method-capi_a35cc59cd2011c96"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioContentMatrixTranslate`](../../docs/core_catalog/bindings/document.lm2#L99172)

  **Форма вызова [`pdfioContentMatrixTranslate`](../../docs/core_catalog/bindings/document.lm2#L99172):**

  ```lm2
  document.pdf\pdfio\pdfioContentMatrixTranslate(input_st input_tx input_ty)
  ```

  **Реализация C:** [pdfio-content.c:652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-652)

  Источник: [pdfio-content.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-81) · [LMX adapter: document.lm2:99164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99164) · [pdfio-content.c:653](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-653)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_f3e2895601f52d91).

  <a id="reading-method-capi_f3e2895601f52d91"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioContentRestore`](../../docs/core_catalog/bindings/document.lm2#L99847)

  **Форма вызова [`pdfioContentRestore`](../../docs/core_catalog/bindings/document.lm2#L99847):**

  ```lm2
  document.pdf\pdfio\pdfioContentRestore(input_st)
  ```

  **Реализация C:** [pdfio-content.c:785](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-785)

  Источник: [pdfio-content.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-90) · [LMX adapter: document.lm2:99827](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99827) · [pdfio-content.c:786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-786)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_b98461d5b6852b6d).

  <a id="reading-method-capi_b98461d5b6852b6d"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioContentSave`](../../docs/core_catalog/bindings/document.lm2#L99852)

  **Форма вызова [`pdfioContentSave`](../../docs/core_catalog/bindings/document.lm2#L99852):**

  ```lm2
  document.pdf\pdfio\pdfioContentSave(input_st)
  ```

  <a id="worked-capi_4f83d7353c43eb0f"></a>
  **Пример на LMX · `pdfioContentSave`**

  Сохраним ответ `pdfioContentSave` и отметим его в счётчике истинных ответов.

  ```lm2
  matches :int 0
  flag :native_bool document.pdf\pdfio\pdfioContentSave(st)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  **Реализация C:** [pdfio-content.c:797](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-797)

  Источник: [pdfio-content.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-91) · [LMX adapter: document.lm2:99827](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99827)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_4f83d7353c43eb0f).

  <a id="reading-method-capi_4f83d7353c43eb0f"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioContentSetFlatness`](../../docs/core_catalog/bindings/document.lm2#L99046)

  **Форма вызова [`pdfioContentSetFlatness`](../../docs/core_catalog/bindings/document.lm2#L99046):**

  ```lm2
  document.pdf\pdfio\pdfioContentSetFlatness(input_st input_f)
  ```

  **Реализация C:** [pdfio-content.c:916](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-916)

  Источник: [pdfio-content.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-99) · [LMX adapter: document.lm2:99039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99039) · [pdfio-content.c:918](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-918)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_717bc506cd33f850).

  <a id="reading-method-capi_717bc506cd33f850"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioContentSetMiterLimit`](../../docs/core_catalog/bindings/document.lm2#L99097)

  **Форма вызова [`pdfioContentSetMiterLimit`](../../docs/core_catalog/bindings/document.lm2#L99097):**

  ```lm2
  document.pdf\pdfio\pdfioContentSetMiterLimit(input_st input_limit)
  ```

  **Реализация C:** [pdfio-content.c:968](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-968)

  Источник: [pdfio-content.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-103) · [LMX adapter: document.lm2:99090](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99090) · [pdfio-content.c:970](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-970)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_6dbd35187854ac98).

  <a id="reading-method-capi_6dbd35187854ac98"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

### Шрифты и вспомогательные данные

| Аргументы | Назначение и использование |
| --- | --- |
| `font` | Документ, страница, PDF-объект, словарь/массив, поток содержимого или шрифт. Эти объекты создаются в контексте соответствующего документа. |
| `err_cb`, `err_data`, `filename`, `data`, `data_size` | Файл или байтовое содержимое и callbacks ввода-вывода, ошибок/пароля. Пользовательское состояние передаётся вместе с каждым callback. |
| `font`, `s`, `size` | Шрифт, текст, размер и параметры расположения. Wrap_width ограничивает перенос, align выбирает выравнивание, text_width принимает рассчитанную ширину. |

- [`document.pdf\ttfCreate`](../../docs/core_catalog/bindings/document.lm2#L97850)

  function...

  **Форма вызова [`ttfCreate`](../../docs/core_catalog/bindings/document.lm2#L97850):**

  ```lm2
  document.pdf\pdfio\ttfCreate(input_filename input_idx input_err_cb input_err_data)
  ```

  **Реализация C:** [ttf.c:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-342)

  Источник: [ttf.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-79) · [LMX adapter: document.lm2:97838](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-97838) · [ttf.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-83) · [LMX adapter: document.lm2:97838](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-97838)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_7cc0b7c7aa248637).

  <a id="reading-method-capi_7cc0b7c7aa248637"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\ttfCreateData`](../../docs/core_catalog/bindings/document.lm2#L97867)

  **Форма вызова [`ttfCreateData`](../../docs/core_catalog/bindings/document.lm2#L97867):**

  ```lm2
  document.pdf\pdfio\ttfCreateData(input_data input_data_size input_idx input_err_cb input_err_data)
  ```

  **Реализация C:** [ttf.c:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-390)

  Источник: [ttf.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-84) · [LMX adapter: document.lm2:97855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-97855) · [ttf.c:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-390)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_ca483cd1b5c50341).

  <a id="reading-method-capi_ca483cd1b5c50341"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\ttfDelete`](../../docs/core_catalog/bindings/document.lm2#L100003)

  **Форма вызова [`ttfDelete`](../../docs/core_catalog/bindings/document.lm2#L100003):**

  ```lm2
  document.pdf\pdfio\ttfDelete(input_font)
  ```

  **Реализация C:** [ttf.c:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-415)

  Источник: [ttf.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-85) · [LMX adapter: document.lm2:99999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99999)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_ebe7fc22008a296f).

  <a id="reading-method-capi_ebe7fc22008a296f"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\ttfGetAscent`](../../docs/core_catalog/bindings/document.lm2#L99925)

  **Форма вызова [`ttfGetAscent`](../../docs/core_catalog/bindings/document.lm2#L99925):**

  ```lm2
  document.pdf\pdfio\ttfGetAscent(input_font)
  ```

  **Реализация C:** [ttf.c:452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-452)

  Источник: [ttf.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-86) · [LMX adapter: document.lm2:99920](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99920)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_507901e4d377d1b0).

  <a id="reading-method-capi_507901e4d377d1b0"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\ttfGetBounds`](../../docs/core_catalog/bindings/document.lm2#L99577)

  **Форма вызова [`ttfGetBounds`](../../docs/core_catalog/bindings/document.lm2#L99577):**

  ```lm2
  document.pdf\pdfio\ttfGetBounds(input_font input_bounds)
  ```

  **Реализация C:** [ttf.c:467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-467)

  Источник: [ttf.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-87) · [LMX adapter: document.lm2:99570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99570) · [ttf.c:468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-468)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_3a08f36611769fa8).

  <a id="reading-method-capi_3a08f36611769fa8"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\ttfGetCMap`](../../docs/core_catalog/bindings/document.lm2#L99565)

  **Форма вызова [`ttfGetCMap`](../../docs/core_catalog/bindings/document.lm2#L99565):**

  ```lm2
  document.pdf\pdfio\ttfGetCMap(input_font input_num_cmap)
  ```

  **Реализация C:** [ttf.c:504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-504)

  Источник: [ttf.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-88) · [LMX adapter: document.lm2:99558](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99558) · [ttf.c:504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-504)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_76b2cc8cc8b4439f).

  <a id="reading-method-capi_76b2cc8cc8b4439f"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\ttfGetCopyright`](../../docs/core_catalog/bindings/document.lm2#L99892)

  **Форма вызова [`ttfGetCopyright`](../../docs/core_catalog/bindings/document.lm2#L99892):**

  ```lm2
  document.pdf\pdfio\ttfGetCopyright(input_font)
  ```

  **Реализация C:** [ttf.c:526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-526)

  Источник: [ttf.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-90) · [LMX adapter: document.lm2:99887](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99887)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_913a7cbf7661a70c).

  <a id="reading-method-capi_913a7cbf7661a70c"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\ttfGetDescent`](../../docs/core_catalog/bindings/document.lm2#L99935)

  **Форма вызова [`ttfGetDescent`](../../docs/core_catalog/bindings/document.lm2#L99935):**

  ```lm2
  document.pdf\pdfio\ttfGetDescent(input_font)
  ```

  **Реализация C:** [ttf.c:537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-537)

  Источник: [ttf.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-91) · [LMX adapter: document.lm2:99920](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99920)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_ea56518d38e0bb4c).

  <a id="reading-method-capi_ea56518d38e0bb4c"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\ttfGetExtents`](../../docs/core_catalog/bindings/document.lm2#L99541)

  **Форма вызова [`ttfGetExtents`](../../docs/core_catalog/bindings/document.lm2#L99541):**

  ```lm2
  document.pdf\pdfio\ttfGetExtents(input_font input_size input_s input_extents)
  ```

  **Реализация C:** [ttf.c:554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-554)

  Источник: [ttf.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-92) · [LMX adapter: document.lm2:99530](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99530) · [ttf.c:558](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-558)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_486997861e5fab56).

  <a id="reading-method-capi_486997861e5fab56"></a>

  [По теме: Как fonts и glyphs превращают символы в строки на экране](../read.html?doc=html/reading/fonts.ru.md&lang=ru)

- [`document.pdf\ttfGetFamily`](../../docs/core_catalog/bindings/document.lm2#L99897)

  **Форма вызова [`ttfGetFamily`](../../docs/core_catalog/bindings/document.lm2#L99897):**

  ```lm2
  document.pdf\pdfio\ttfGetFamily(input_font)
  ```

  **Реализация C:** [ttf.c:650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-650)

  Источник: [ttf.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-93) · [LMX adapter: document.lm2:99887](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99887)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_757474180b249c6d).

  <a id="reading-method-capi_757474180b249c6d"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\ttfGetItalicAngle`](../../docs/core_catalog/bindings/document.lm2#L99916)

  **Форма вызова [`ttfGetItalicAngle`](../../docs/core_catalog/bindings/document.lm2#L99916):**

  ```lm2
  document.pdf\pdfio\ttfGetItalicAngle(input_font)
  ```

  **Реализация C:** [ttf.c:661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-661)

  Источник: [ttf.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-94) · [LMX adapter: document.lm2:99911](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99911)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_67c414ed3a794da3).

  <a id="reading-method-capi_67c414ed3a794da3"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\ttfGetPostScriptName`](../../docs/core_catalog/bindings/document.lm2#L99902)

  **Форма вызова [`ttfGetPostScriptName`](../../docs/core_catalog/bindings/document.lm2#L99902):**

  ```lm2
  document.pdf\pdfio\ttfGetPostScriptName(input_font)
  ```

  **Реализация C:** [ttf.c:705](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-705)

  Источник: [ttf.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-98) · [LMX adapter: document.lm2:99887](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99887) · [ttf.c:706](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-706)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_0fc0d18ddc682644).

  <a id="reading-method-capi_0fc0d18ddc682644"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\ttfGetStretch`](../../docs/core_catalog/bindings/document.lm2#L99977)

  **Форма вызова [`ttfGetStretch`](../../docs/core_catalog/bindings/document.lm2#L99977):**

  ```lm2
  document.pdf\pdfio\ttfGetStretch(input_font)
  ```

  **Реализация C:** [ttf.c:717](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-717)

  Источник: [ttf.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-99) · [LMX adapter: document.lm2:99972](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99972)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_5e93d65b5c61f2d6).

  <a id="reading-method-capi_5e93d65b5c61f2d6"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\ttfGetStyle`](../../docs/core_catalog/bindings/document.lm2#L99986)

  **Форма вызова [`ttfGetStyle`](../../docs/core_catalog/bindings/document.lm2#L99986):**

  ```lm2
  document.pdf\pdfio\ttfGetStyle(input_font)
  ```

  **Реализация C:** [ttf.c:728](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-728)

  Источник: [ttf.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-100) · [LMX adapter: document.lm2:99981](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99981)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_59d3d98e69266d4c).

  <a id="reading-method-capi_59d3d98e69266d4c"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\ttfGetVersion`](../../docs/core_catalog/bindings/document.lm2#L99907)

  **Форма вызова [`ttfGetVersion`](../../docs/core_catalog/bindings/document.lm2#L99907):**

  ```lm2
  document.pdf\pdfio\ttfGetVersion(input_font)
  ```

  <a id="worked-capi_fe09e61d9d12d481"></a>
  **Пример на LMX · `ttfGetVersion`**

  Сохраним адрес, возвращённый `ttfGetVersion`, и проверим его перед обращением к данным.

  ```lm2
  const: address :@char document.pdf\pdfio\ttfGetVersion(font)
  hasAddress :int (address != 0)
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация C:** [ttf.c:739](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-739)

  Источник: [ttf.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-101) · [LMX adapter: document.lm2:99887](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99887)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_fe09e61d9d12d481).

  <a id="reading-method-capi_fe09e61d9d12d481"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\ttfGetWeight`](../../docs/core_catalog/bindings/document.lm2#L99995)

  **Форма вызова [`ttfGetWeight`](../../docs/core_catalog/bindings/document.lm2#L99995):**

  ```lm2
  document.pdf\pdfio\ttfGetWeight(input_font)
  ```

  **Реализация C:** [ttf.c:750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-750)

  Источник: [ttf.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-103) · [LMX adapter: document.lm2:99990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99990)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_58213007a1871420).

  <a id="reading-method-capi_58213007a1871420"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\ttfIsFixedPitch`](../../docs/core_catalog/bindings/document.lm2#L99959)

  **Форма вызова [`ttfIsFixedPitch`](../../docs/core_catalog/bindings/document.lm2#L99959):**

  ```lm2
  document.pdf\pdfio\ttfIsFixedPitch(input_font)
  ```

  **Реализация C:** [ttf.c:796](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-796)

  Источник: [ttf.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-105) · [LMX adapter: document.lm2:99954](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99954)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_977f09f213b685a7).

  <a id="reading-method-capi_977f09f213b685a7"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

<a id="purpose-pages"></a>
## Страницы и размеры

Страницу создают с размерами и областью содержимого, затем добавляют в документ. Номер страницы, её ширина и высота относятся к странице; размер PDF-массива считает элементы отдельного объекта.

| Аргументы | Назначение и использование |
| --- | --- |
| `pdf`, `page`, `font`, `dict`, `a`, `st` | Документ, страница, PDF-объект, словарь/массив, поток содержимого или шрифт. Эти объекты создаются в контексте соответствующего документа. |
| `width`, `height` | Координаты и размеры в пространстве страницы PDF. Display_width/display_height задают размер размещения изображения отдельно от его пиксельных размеров. |
| `n`, `srcpage`, `dict`, `degrees`, `decode`, `ch` | Номер/исходная страница, словарь параметров и угол поворота. Decode выбирает декодирование открываемого потока страницы, ch используется для ширины символа. |

- [`document.pdf\pdf_append_page`](../../docs/core_catalog/bindings/document.lm2#L97686)

  Добавить новую страницу в данный PDF-файл

  **Результат:** новый object страницы

  **Форма вызова [`pdf_append_page`](../../docs/core_catalog/bindings/document.lm2#L97686):**

  ```lm2
  document.pdf\pdfgen\pdf_append_page(input_pdf)
  ```

  **Реализация C:** [pdfgen.c:816](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-816)

  Источник: [pdfgen.h:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-251) · [LMX adapter: document.lm2:97679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-97679) · [pdfgen.h:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-256) · [LMX adapter: document.lm2:97679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-97679)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_pdfgen.ru.md#method-capi_268c763fd31be329).

  <a id="reading-method-capi_268c763fd31be329"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdf_height`](../../docs/core_catalog/bindings/document.lm2#L97667)

  Получает высоту документа PDF.

  **Результат:** высота документа PDF (в пунктах)

  **Форма вызова [`pdf_height`](../../docs/core_catalog/bindings/document.lm2#L97667):**

  ```lm2
  document.pdf\pdfgen\pdf_height(input_pdf)
  ```

  <a id="worked-capi_0664010e65fe2217"></a>
  **Пример на LMX · `pdf_height`**

  Измерим отклонение результата `pdf_height` от опорного значения `reference`.

  ```lm2
  float: observed := document.pdf\pdfgen\pdf_height(pdf), difference := observed - reference
  ```

  Знак разности показывает направление отклонения. Например, для 2,5 и 2 получим 0,5.

  **Реализация C:** [pdfgen.c:758](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-758)

  Источник: [pdfgen.h:237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-237) · [LMX adapter: document.lm2:97660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-97660) · [pdfgen.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-242) · [LMX adapter: document.lm2:97660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-97660)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_pdfgen.ru.md#method-capi_0664010e65fe2217).

  <a id="reading-method-capi_0664010e65fe2217"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdf_page_set_size`](../../docs/core_catalog/bindings/document.lm2#L97368)

  Отрегулируйте ширину/высоту конкретной страницы

  **Результат:** < 0 в случае неудачи, 0 в случае успеха.

  **Форма вызова [`pdf_page_set_size`](../../docs/core_catalog/bindings/document.lm2#L97368):**

  ```lm2
  document.pdf\pdfgen\pdf_page_set_size(input_pdf input_page input_width input_height)
  ```

  **Реализация C:** [pdfgen.c:831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-831)

  Источник: [pdfgen.h:258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-258) · [LMX adapter: document.lm2:97356](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-97356) · [pdfgen.h:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-266) · [LMX adapter: document.lm2:97356](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-97356)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_pdfgen.ru.md#method-capi_6c560ee1679af1ca).

  <a id="reading-method-capi_6c560ee1679af1ca"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdf_width`](../../docs/core_catalog/bindings/document.lm2#L97674)

  Получает ширину документа PDF.

  **Результат:** ширина документа PDF (в пунктах)

  **Форма вызова [`pdf_width`](../../docs/core_catalog/bindings/document.lm2#L97674):**

  ```lm2
  document.pdf\pdfgen\pdf_width(input_pdf)
  ```

  **Реализация C:** [pdfgen.c:753](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-753)

  Источник: [pdfgen.h:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-244) · [LMX adapter: document.lm2:97660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-97660) · [pdfgen.h:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-249) · [LMX adapter: document.lm2:97660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-97660)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_pdfgen.ru.md#method-capi_69504dbf1022ce9e).

  <a id="reading-method-capi_69504dbf1022ce9e"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioArrayGetSize`](../../docs/core_catalog/bindings/document.lm2#L99587)

  **Форма вызова [`pdfioArrayGetSize`](../../docs/core_catalog/bindings/document.lm2#L99587):**

  ```lm2
  document.pdf\pdfio\pdfioArrayGetSize(input_a)
  ```

  **Реализация C:** [pdfio-array.c:545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-545)

  Источник: [pdfio.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-151) · [LMX adapter: document.lm2:99582](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99582)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_98004f45defe6c26).

  <a id="reading-method-capi_98004f45defe6c26"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioContentMatrixRotate`](../../docs/core_catalog/bindings/document.lm2#L99035)

  **Форма вызова [`pdfioContentMatrixRotate`](../../docs/core_catalog/bindings/document.lm2#L99035):**

  ```lm2
  document.pdf\pdfio\pdfioContentMatrixRotate(input_st input_degrees)
  ```

  **Реализация C:** [pdfio-content.c:619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-619)

  Источник: [pdfio-content.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-79) · [LMX adapter: document.lm2:99028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99028) · [pdfio-content.c:621](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-621)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_2403ecd85f2ab93d).

  <a id="reading-method-capi_2403ecd85f2ab93d"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioFileCreatePage`](../../docs/core_catalog/bindings/document.lm2#L98721)

  TODO: Добавить номер, array, string и т. д. версии pdfioFileCreateObject?

  **Форма вызова [`pdfioFileCreatePage`](../../docs/core_catalog/bindings/document.lm2#L98721):**

  ```lm2
  document.pdf\pdfio\pdfioFileCreatePage(input_pdf input_dict)
  ```

  **Реализация C:** [pdfio-file.c:513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-513)

  Источник: [pdfio.h:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-193) · [LMX adapter: document.lm2:98713](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-98713) · [pdfio.h:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-194) · [LMX adapter: document.lm2:98713](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-98713)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_74341e051cc26654).

  <a id="reading-method-capi_74341e051cc26654"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

  <a id="scenario-more_data_pdfio_metadata"></a>
  **Сохранить PDF и прочитать его метаданные**

  Создадим одностраничный PDF с заголовком Field notes и явно заданным размером страницы. Пустой поток страницы тоже нужно закрыть перед закрытием документа.

  ```lm3
  include: "../bindings/document.lm2"
  include: "../bindings/standard.lm2"

  PdfioMetadata:
      return: int
      run:
          box :document.pdf\pdfio\pdfio_rect_t
          box\x1 := 0
          box\y1 := 0
          box\x2 := 200
          box\y2 := 100
          file :@document.pdf\pdfio\pdfio_file_t document.pdf\pdfioFileCreate("notes.pdf", "1.7", @box, @box, 0, 0)
          Standard\assert(file != 0)
          document.pdf\pdfioFileSetTitle(file, "Field notes")
          page :@document.pdf\pdfio\pdfio_dict_t document.pdf\pdfioDictCreate(file)
          Standard\assert(page != 0)
          stream :@document.pdf\pdfio\pdfio_stream_t document.pdf\pdfioFileCreatePage(file, page)
          Standard\assert(stream != 0)
          Standard\assert(document.pdf\pdfioStreamClose(stream))
          Standard\assert(document.pdf\pdfioFileClose(file))
          file := document.pdf\pdfioFileOpen("notes.pdf", 0, 0, 0, 0)
          Standard\assert(file != 0)
          Standard\assert(document.pdf\pdfioFileGetNumPages(file) = 1 && Standard\strcmp(document.pdf\pdfioFileGetTitle(file), "Field notes") = 0)
          Standard\assert(document.pdf\pdfioFileClose(file))
          Standard\assert(Standard\remove("notes.pdf") = 0)
          Standard\puts("PDF title: Field notes; pages: 1")
          return: 0
  ```

  После повторного открытия проверим заголовок и число страниц. Строку заголовка использует сам файл, поэтому сравним её до закрытия и удаления PDF.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_pdfio_metadata.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_pdfio_metadata.lm3&lang=ru&ref=main#line-1)

- [`document.pdf\pdfioFileGetNumPages`](../../docs/core_catalog/bindings/document.lm2#L99709)

  **Форма вызова [`pdfioFileGetNumPages`](../../docs/core_catalog/bindings/document.lm2#L99709):**

  ```lm2
  document.pdf\pdfio\pdfioFileGetNumPages(input_pdf)
  ```

  **Реализация C:** [pdfio-file.c:965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-965)

  Источник: [pdfio.h:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-208) · [LMX adapter: document.lm2:99699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99699)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_0f84f2a6e707f7fe).

  <a id="reading-method-capi_0f84f2a6e707f7fe"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioFileGetPage`](../../docs/core_catalog/bindings/document.lm2#L98786)

  **Форма вызова [`pdfioFileGetPage`](../../docs/core_catalog/bindings/document.lm2#L98786):**

  ```lm2
  document.pdf\pdfio\pdfioFileGetPage(input_pdf input_n)
  ```

  **Реализация C:** [pdfio-file.c:991](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-991)

  Источник: [pdfio.h:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-210) · [LMX adapter: document.lm2:98773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-98773) · [pdfio-file.c:992](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-992)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_2ab1f53e766b754d).

  <a id="reading-method-capi_2ab1f53e766b754d"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioPageCopy`](../../docs/core_catalog/bindings/document.lm2#L98768)

  **Форма вызова [`pdfioPageCopy`](../../docs/core_catalog/bindings/document.lm2#L98768):**

  ```lm2
  document.pdf\pdfio\pdfioPageCopy(input_pdf input_srcpage)
  ```

  **Реализация C:** [pdfio-page.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-page.c&lang=ru#line-25)

  Источник: [pdfio.h:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-240) · [LMX adapter: document.lm2:98761](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-98761) · [pdfio-page.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-page.c&lang=ru#line-25)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_3083fee127addc05).

  <a id="reading-method-capi_3083fee127addc05"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioPageGetNumStreams`](../../docs/core_catalog/bindings/document.lm2#L99822)

  **Форма вызова [`pdfioPageGetNumStreams`](../../docs/core_catalog/bindings/document.lm2#L99822):**

  ```lm2
  document.pdf\pdfio\pdfioPageGetNumStreams(input_page)
  ```

  **Реализация C:** [pdfio-page.c:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-page.c&lang=ru#line-141)

  Источник: [pdfio.h:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-241) · [LMX adapter: document.lm2:99817](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99817) · [pdfio-page.c:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-page.c&lang=ru#line-142)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_1e072020267469b5).

  <a id="reading-method-capi_1e072020267469b5"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioPageOpenStream`](../../docs/core_catalog/bindings/document.lm2#L98934)

  **Форма вызова [`pdfioPageOpenStream`](../../docs/core_catalog/bindings/document.lm2#L98934):**

  ```lm2
  document.pdf\pdfio\pdfioPageOpenStream(input_page input_n input_decode)
  ```

  **Реализация C:** [pdfio-page.c:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-page.c&lang=ru#line-162)

  Источник: [pdfio.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-242) · [LMX adapter: document.lm2:98925](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-98925) · [pdfio-page.c:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-page.c&lang=ru#line-165)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_efb75499db865525).

  <a id="reading-method-capi_efb75499db865525"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\ttfGetCapHeight`](../../docs/core_catalog/bindings/document.lm2#L99930)

  **Форма вызова [`ttfGetCapHeight`](../../docs/core_catalog/bindings/document.lm2#L99930):**

  ```lm2
  document.pdf\pdfio\ttfGetCapHeight(input_font)
  ```

  **Реализация C:** [ttf.c:493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-493)

  Источник: [ttf.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-89) · [LMX adapter: document.lm2:99920](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99920)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_758866442027eea6).

  <a id="reading-method-capi_758866442027eea6"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\ttfGetWidth`](../../docs/core_catalog/bindings/document.lm2#L99553)

  **Форма вызова [`ttfGetWidth`](../../docs/core_catalog/bindings/document.lm2#L99553):**

  ```lm2
  document.pdf\pdfio\ttfGetWidth(input_font input_ch)
  ```

  **Реализация C:** [ttf.c:761](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-761)

  Источник: [ttf.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-102) · [LMX adapter: document.lm2:99546](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99546) · [ttf.c:762](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-762)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_50a773a03e338300).

  <a id="reading-method-capi_50a773a03e338300"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\ttfGetXHeight`](../../docs/core_catalog/bindings/document.lm2#L99950)

  **Форма вызова [`ttfGetXHeight`](../../docs/core_catalog/bindings/document.lm2#L99950):**

  ```lm2
  document.pdf\pdfio\ttfGetXHeight(input_font)
  ```

  **Реализация C:** [ttf.c:785](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-785)

  Источник: [ttf.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-104) · [LMX adapter: document.lm2:99920](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99920)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_46f241ec40a24c41).

  <a id="reading-method-capi_46f241ec40a24c41"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

<a id="example-capi_69504dbf1022ce9e"></a>
### Пример на LMX · `pdf_width`

Создадим документ PDF шириной 300 и высотой 200 пунктов. По краям страницы оставим поля по 20 пунктов.

```lm2
TextWidth:
    const: page :@document.pdf\pdfgen\struct_pdf_doc
    return: float
    run:
        width :float document.pdf\pdfgen\pdf_width(page)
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
    numbers :@document.pdf\pdfio\pdfio_array_t
    return: size_t
    run:
        return: document.pdf\pdfio\pdfioArrayGetSize(numbers)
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

- [`document.pdf\pdf_add_text`](../../docs/core_catalog/bindings/document.lm2#L97315)

  Добавьте текстовую string в документ

  **Результат:** 0 в случае успеха, < 0 в случае неудачи.

  **Форма вызова [`pdf_add_text`](../../docs/core_catalog/bindings/document.lm2#L97315):**

  ```lm2
  document.pdf\pdfgen\pdf_add_text(input_pdf input_page input_text input_size input_xoff input_yoff input_colour)
  ```

  **Реализация C:** [pdfgen.c:1338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-1338)

  Источник: [pdfgen.h:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-285) · [LMX adapter: document.lm2:97298](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-97298) · [pdfgen.h:296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-296) · [LMX adapter: document.lm2:97298](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-97298)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_pdfgen.ru.md#method-capi_030ad8ee2780a076).

  <a id="reading-method-capi_030ad8ee2780a076"></a>

  [По теме: Как fonts и glyphs превращают символы в строки на экране](../read.html?doc=html/reading/fonts.ru.md&lang=ru)

- [`document.pdf\pdf_add_text_wrap`](../../docs/core_catalog/bindings/document.lm2#L97293)

  Добавьте в документ текстовую string, перенеся ее, если она слишком длинная.

  **Результат:** < 0 в случае неудачи, >= 0 в случае успеха.

  **Форма вызова [`pdf_add_text_wrap`](../../docs/core_catalog/bindings/document.lm2#L97293):**

  ```lm2
  document.pdf\pdfgen\pdf_add_text_wrap(input_pdf input_page input_text input_size input_xoff input_yoff input_colour input_wrap_width input_align input_height)
  ```

  **Реализация C:** [pdfgen.c:1675](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-1675)

  Источник: [pdfgen.h:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-300) · [LMX adapter: document.lm2:97270](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-97270) · [pdfgen.h:315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-315) · [LMX adapter: document.lm2:97270](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-97270)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_pdfgen.ru.md#method-capi_8fc3a9675c1fc27c).

  <a id="reading-method-capi_8fc3a9675c1fc27c"></a>

  [По теме: Как fonts и glyphs превращают символы в строки на экране](../read.html?doc=html/reading/fonts.ru.md&lang=ru)

- [`document.pdf\pdf_get_font_text_width`](../../docs/core_catalog/bindings/document.lm2#L97251)

  Вычислить ширину заданной string в текущем шрифте

  **Результат:** < 0 в случае неудачи, 0 в случае успеха.

  **Форма вызова [`pdf_get_font_text_width`](../../docs/core_catalog/bindings/document.lm2#L97251):**

  ```lm2
  document.pdf\pdfgen\pdf_get_font_text_width(input_pdf input_font_name input_text input_size input_text_width)
  ```

  **Реализация C:** [pdfgen.c:1654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-1654)

  Источник: [pdfgen.h:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-220) · [LMX adapter: document.lm2:97235](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-97235) · [pdfgen.h:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-234) · [LMX adapter: document.lm2:97235](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-97235)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_pdfgen.ru.md#method-capi_c6041e80ea268b49).

  <a id="reading-method-capi_c6041e80ea268b49"></a>

  [По теме: Как fonts и glyphs превращают символы в строки на экране](../read.html?doc=html/reading/fonts.ru.md&lang=ru)

- [`document.pdf\pdf_set_font`](../../docs/core_catalog/bindings/document.lm2#L97230)

  Устанавливает шрифт, используемый для текстовых object. Значением по умолчанию является Times-Roman, если эта function не вызывается. Примечание. Выбор шрифта должен быть выполнен до вывода текста и останется до тех пор, пока pdf_set_font не будет вызван снова.

  **Результат:** < 0 в случае неудачи, 0 в случае успеха.

  **Форма вызова [`pdf_set_font`](../../docs/core_catalog/bindings/document.lm2#L97230):**

  ```lm2
  document.pdf\pdfgen\pdf_set_font(input_pdf input_font)
  ```

  **Реализация C:** [pdfgen.c:789](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-789)

  Источник: [pdfgen.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-205) · [LMX adapter: document.lm2:97218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-97218) · [pdfgen.h:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-218) · [LMX adapter: document.lm2:97218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-97218)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_pdfgen.ru.md#method-capi_5281e01e5fb4f699).

  <a id="reading-method-capi_5281e01e5fb4f699"></a>

  [По теме: Как fonts и glyphs превращают символы в строки на экране](../read.html?doc=html/reading/fonts.ru.md&lang=ru)

- [`document.pdf\pdfioArrayAppendString`](../../docs/core_catalog/bindings/document.lm2#L97927)

  **Форма вызова [`pdfioArrayAppendString`](../../docs/core_catalog/bindings/document.lm2#L97927):**

  ```lm2
  document.pdf\pdfio\pdfioArrayAppendString(input_a input_value)
  ```

  **Реализация C:** [pdfio-array.c:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-232)

  Источник: [pdfio.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-140) · [LMX adapter: document.lm2:97914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-97914) · [pdfio-array.c:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-233)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_d88155222432ef01).

  <a id="reading-method-capi_d88155222432ef01"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioArrayGetString`](../../docs/core_catalog/bindings/document.lm2#L98018)

  **Форма вызова [`pdfioArrayGetString`](../../docs/core_catalog/bindings/document.lm2#L98018):**

  ```lm2
  document.pdf\pdfio\pdfioArrayGetString(input_a input_n)
  ```

  **Реализация C:** [pdfio-array.c:580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-580)

  Источник: [pdfio.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-152) · [LMX adapter: document.lm2:98005](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-98005) · [pdfio-array.c:580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=ru#line-580)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_ad8f8df992374a2f).

  <a id="reading-method-capi_ad8f8df992374a2f"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioContentSetTextCharacterSpacing`](../../docs/core_catalog/bindings/document.lm2#L99130)

  **Форма вызова [`pdfioContentSetTextCharacterSpacing`](../../docs/core_catalog/bindings/document.lm2#L99130):**

  ```lm2
  document.pdf\pdfio\pdfioContentSetTextCharacterSpacing(input_st input_spacing)
  ```

  **Реализация C:** [pdfio-content.c:1066](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1066)

  Источник: [pdfio-content.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-110) · [LMX adapter: document.lm2:99123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99123) · [pdfio-content.c:1068](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1068)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_6401884f7c91839b).

  <a id="reading-method-capi_6401884f7c91839b"></a>

  [По теме: Как fonts и glyphs превращают символы в строки на экране](../read.html?doc=html/reading/fonts.ru.md&lang=ru)

- [`document.pdf\pdfioContentSetTextFont`](../../docs/core_catalog/bindings/document.lm2#L98977)

  **Форма вызова [`pdfioContentSetTextFont`](../../docs/core_catalog/bindings/document.lm2#L98977):**

  ```lm2
  document.pdf\pdfio\pdfioContentSetTextFont(input_st input_name input_size)
  ```

  **Реализация C:** [pdfio-content.c:1079](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1079)

  Источник: [pdfio-content.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-111) · [LMX adapter: document.lm2:98968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-98968) · [pdfio-content.c:1081](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1081)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_03b7d4f811c0fc36).

  <a id="reading-method-capi_03b7d4f811c0fc36"></a>

  [По теме: Как fonts и glyphs превращают символы в строки на экране](../read.html?doc=html/reading/fonts.ru.md&lang=ru)

- [`document.pdf\pdfioContentSetTextLeading`](../../docs/core_catalog/bindings/document.lm2#L99086)

  **Форма вызова [`pdfioContentSetTextLeading`](../../docs/core_catalog/bindings/document.lm2#L99086):**

  ```lm2
  document.pdf\pdfio\pdfioContentSetTextLeading(input_st input_leading)
  ```

  **Реализация C:** [pdfio-content.c:1093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1093)

  Источник: [pdfio-content.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-112) · [LMX adapter: document.lm2:99079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99079) · [pdfio-content.c:1095](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1095)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_29f7c0baad9d8d47).

  <a id="reading-method-capi_29f7c0baad9d8d47"></a>

  [По теме: Как fonts и glyphs превращают символы в строки на экране](../read.html?doc=html/reading/fonts.ru.md&lang=ru)

- [`document.pdf\pdfioContentSetTextMatrix`](../../docs/core_catalog/bindings/document.lm2#L99466)

  **Форма вызова [`pdfioContentSetTextMatrix`](../../docs/core_catalog/bindings/document.lm2#L99466):**

  ```lm2
  document.pdf\pdfio\pdfioContentSetTextMatrix(input_st input_m)
  ```

  **Реализация C:** [pdfio-content.c:1106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1106)

  Источник: [pdfio-content.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-113) · [LMX adapter: document.lm2:99453](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99453) · [pdfio-content.c:1108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1108)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_4da7e77588c4850a).

  <a id="reading-method-capi_4da7e77588c4850a"></a>

  [По теме: Как fonts и glyphs превращают символы в строки на экране](../read.html?doc=html/reading/fonts.ru.md&lang=ru)

- [`document.pdf\pdfioContentSetTextRenderingMode`](../../docs/core_catalog/bindings/document.lm2#L99478)

  **Форма вызова [`pdfioContentSetTextRenderingMode`](../../docs/core_catalog/bindings/document.lm2#L99478):**

  ```lm2
  document.pdf\pdfio\pdfioContentSetTextRenderingMode(input_st input_mode)
  ```

  **Реализация C:** [pdfio-content.c:1119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1119)

  Источник: [pdfio-content.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-114) · [LMX adapter: document.lm2:99471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99471) · [pdfio-content.c:1121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1121)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_3f51cac8b6bee61d).

  <a id="reading-method-capi_3f51cac8b6bee61d"></a>

  [По теме: Как fonts и glyphs превращают символы в строки на экране](../read.html?doc=html/reading/fonts.ru.md&lang=ru)

- [`document.pdf\pdfioContentSetTextRise`](../../docs/core_catalog/bindings/document.lm2#L99119)

  **Форма вызова [`pdfioContentSetTextRise`](../../docs/core_catalog/bindings/document.lm2#L99119):**

  ```lm2
  document.pdf\pdfio\pdfioContentSetTextRise(input_st input_rise)
  ```

  **Реализация C:** [pdfio-content.c:1132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1132)

  Источник: [pdfio-content.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-115) · [LMX adapter: document.lm2:99112](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99112) · [pdfio-content.c:1134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1134)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_50dd6ba19cf64f1c).

  <a id="reading-method-capi_50dd6ba19cf64f1c"></a>

  [По теме: Как fonts и glyphs превращают символы в строки на экране](../read.html?doc=html/reading/fonts.ru.md&lang=ru)

- [`document.pdf\pdfioContentSetTextWordSpacing`](../../docs/core_catalog/bindings/document.lm2#L99136)

  **Форма вызова [`pdfioContentSetTextWordSpacing`](../../docs/core_catalog/bindings/document.lm2#L99136):**

  ```lm2
  document.pdf\pdfio\pdfioContentSetTextWordSpacing(input_st input_spacing)
  ```

  **Реализация C:** [pdfio-content.c:1145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1145)

  Источник: [pdfio-content.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-116) · [LMX adapter: document.lm2:99123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99123) · [pdfio-content.c:1147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1147)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_27099eb5337c6964).

  <a id="reading-method-capi_27099eb5337c6964"></a>

  [По теме: Как fonts и glyphs превращают символы в строки на экране](../read.html?doc=html/reading/fonts.ru.md&lang=ru)

- [`document.pdf\pdfioContentSetTextXScaling`](../../docs/core_catalog/bindings/document.lm2#L99108)

  **Форма вызова [`pdfioContentSetTextXScaling`](../../docs/core_catalog/bindings/document.lm2#L99108):**

  ```lm2
  document.pdf\pdfio\pdfioContentSetTextXScaling(input_st input_percent)
  ```

  **Реализация C:** [pdfio-content.c:1158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1158)

  Источник: [pdfio-content.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-117) · [LMX adapter: document.lm2:99101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99101) · [pdfio-content.c:1160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1160)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_2ba44347923507e0).

  <a id="reading-method-capi_2ba44347923507e0"></a>

  [По теме: Как fonts и glyphs превращают символы в строки на экране](../read.html?doc=html/reading/fonts.ru.md&lang=ru)

- [`document.pdf\pdfioContentTextBegin`](../../docs/core_catalog/bindings/document.lm2#L99862)

  **Форма вызова [`pdfioContentTextBegin`](../../docs/core_catalog/bindings/document.lm2#L99862):**

  ```lm2
  document.pdf\pdfio\pdfioContentTextBegin(input_st)
  ```

  **Реализация C:** [pdfio-content.c:1182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1182)

  Источник: [pdfio-content.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-119) · [LMX adapter: document.lm2:99827](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99827) · [pdfio-content.c:1183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1183)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_bd3e56e483ff65c1).

  <a id="reading-method-capi_bd3e56e483ff65c1"></a>

  [По теме: Как fonts и glyphs превращают символы в строки на экране](../read.html?doc=html/reading/fonts.ru.md&lang=ru)

- [`document.pdf\pdfioContentTextEnd`](../../docs/core_catalog/bindings/document.lm2#L99867)

  **Форма вызова [`pdfioContentTextEnd`](../../docs/core_catalog/bindings/document.lm2#L99867):**

  ```lm2
  document.pdf\pdfio\pdfioContentTextEnd(input_st)
  ```

  **Реализация C:** [pdfio-content.c:1194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1194)

  Источник: [pdfio-content.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-120) · [LMX adapter: document.lm2:99827](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99827)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_08756c8eda5dfd77).

  <a id="reading-method-capi_08756c8eda5dfd77"></a>

  [По теме: Как fonts и glyphs превращают символы в строки на экране](../read.html?doc=html/reading/fonts.ru.md&lang=ru)

- [`document.pdf\pdfioContentTextMeasure`](../../docs/core_catalog/bindings/document.lm2#L98896)

  **Форма вызова [`pdfioContentTextMeasure`](../../docs/core_catalog/bindings/document.lm2#L98896):**

  ```lm2
  document.pdf\pdfio\pdfioContentTextMeasure(input_font input_s input_size)
  ```

  **Реализация C:** [pdfio-content.c:1211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1211)

  Источник: [pdfio-content.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-121) · [LMX adapter: document.lm2:98887](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-98887) · [pdfio-content.c:1212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1212)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_7c49212f4010fba2).

  <a id="reading-method-capi_7c49212f4010fba2"></a>

  [По теме: Как fonts и glyphs превращают символы в строки на экране](../read.html?doc=html/reading/fonts.ru.md&lang=ru)

- [`document.pdf\pdfioContentTextMoveLine`](../../docs/core_catalog/bindings/document.lm2#L99179)

  **Форма вызова [`pdfioContentTextMoveLine`](../../docs/core_catalog/bindings/document.lm2#L99179):**

  ```lm2
  document.pdf\pdfio\pdfioContentTextMoveLine(input_st input_tx input_ty)
  ```

  **Реализация C:** [pdfio-content.c:1339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1339)

  Источник: [pdfio-content.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-122) · [LMX adapter: document.lm2:99164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99164) · [pdfio-content.c:1340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1340)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_2a9729c147729077).

  <a id="reading-method-capi_2a9729c147729077"></a>

  [По теме: Как fonts и glyphs превращают символы в строки на экране](../read.html?doc=html/reading/fonts.ru.md&lang=ru)

- [`document.pdf\pdfioContentTextMoveTo`](../../docs/core_catalog/bindings/document.lm2#L99186)

  **Форма вызова [`pdfioContentTextMoveTo`](../../docs/core_catalog/bindings/document.lm2#L99186):**

  ```lm2
  document.pdf\pdfio\pdfioContentTextMoveTo(input_st input_tx input_ty)
  ```

  **Реализация C:** [pdfio-content.c:1353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1353)

  Источник: [pdfio-content.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-123) · [LMX adapter: document.lm2:99164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99164) · [pdfio-content.c:1354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1354)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_103b6013ebcf958c).

  <a id="reading-method-capi_103b6013ebcf958c"></a>

  [По теме: Как fonts и glyphs превращают символы в строки на экране](../read.html?doc=html/reading/fonts.ru.md&lang=ru)

- [`document.pdf\pdfioContentTextNewLine`](../../docs/core_catalog/bindings/document.lm2#L99872)

  **Форма вызова [`pdfioContentTextNewLine`](../../docs/core_catalog/bindings/document.lm2#L99872):**

  ```lm2
  document.pdf\pdfio\pdfioContentTextNewLine(input_st)
  ```

  **Реализация C:** [pdfio-content.c:1369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1369)

  Источник: [pdfio-content.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-124) · [LMX adapter: document.lm2:99827](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99827) · [pdfio-content.c:1370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1370)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_24b7490dcaf81833).

  <a id="reading-method-capi_24b7490dcaf81833"></a>

  [По теме: Как fonts и glyphs превращают символы в строки на экране](../read.html?doc=html/reading/fonts.ru.md&lang=ru)

- [`document.pdf\pdfioContentTextNewLineShow`](../../docs/core_catalog/bindings/document.lm2#L99356)

  **Форма вызова [`pdfioContentTextNewLineShow`](../../docs/core_catalog/bindings/document.lm2#L99356):**

  ```lm2
  document.pdf\pdfio\pdfioContentTextNewLineShow(input_st input_ws input_cs input_unicode input_s)
  ```

  **Реализация C:** [pdfio-content.c:1402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1402)

  Источник: [pdfio-content.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-125) · [LMX adapter: document.lm2:99344](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99344) · [pdfio-content.c:1405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1405)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_239f77af6a6b69bf).

  <a id="reading-method-capi_239f77af6a6b69bf"></a>

  [По теме: Как fonts и glyphs превращают символы в строки на экране](../read.html?doc=html/reading/fonts.ru.md&lang=ru)

- [`document.pdf\pdfioContentTextNewLineShowf`](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_5b95c2427c2d51dc)

  **Форма вызова `pdfioContentTextNewLineShowf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [pdfio-content.c:1452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1452)

  Источник: [pdfio-content.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-126) · [Описание LMX: pdf_extra_pdfio.lmx:136](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fpdf_extra_pdfio.lmx&lang=ru#line-136) · [pdfio-content.c:1455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1455)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_5b95c2427c2d51dc).

  <a id="reading-method-capi_5b95c2427c2d51dc"></a>

  [По теме: Как fonts и glyphs превращают символы в строки на экране](../read.html?doc=html/reading/fonts.ru.md&lang=ru)

- [`document.pdf\pdfioContentTextNextLine`](../../docs/core_catalog/bindings/document.lm2#L99877)

  **Форма вызова [`pdfioContentTextNextLine`](../../docs/core_catalog/bindings/document.lm2#L99877):**

  ```lm2
  document.pdf\pdfio\pdfioContentTextNextLine(input_st)
  ```

  **Реализация C:** [pdfio-content.c:1383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1383)

  Источник: [pdfio-content.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-127) · [LMX adapter: document.lm2:99827](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99827) · [pdfio-content.c:1384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1384)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_75cd13b37193d279).

  <a id="reading-method-capi_75cd13b37193d279"></a>

  [По теме: Как fonts и glyphs превращают символы в строки на экране](../read.html?doc=html/reading/fonts.ru.md&lang=ru)

- [`document.pdf\pdfioContentTextShow`](../../docs/core_catalog/bindings/document.lm2#L99406)

  **Форма вызова [`pdfioContentTextShow`](../../docs/core_catalog/bindings/document.lm2#L99406):**

  ```lm2
  document.pdf\pdfio\pdfioContentTextShow(input_st input_unicode input_s)
  ```

  **Реализация C:** [pdfio-content.c:1483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1483)

  Источник: [pdfio-content.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-128) · [LMX adapter: document.lm2:99397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99397) · [pdfio-content.c:1486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1486)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_56b6686b30dd04be).

  <a id="reading-method-capi_56b6686b30dd04be"></a>

  [По теме: Как fonts и glyphs превращают символы в строки на экране](../read.html?doc=html/reading/fonts.ru.md&lang=ru)

- [`document.pdf\pdfioContentTextShowJustified`](../../docs/core_catalog/bindings/document.lm2#L99424)

  **Форма вызова [`pdfioContentTextShowJustified`](../../docs/core_catalog/bindings/document.lm2#L99424):**

  ```lm2
  document.pdf\pdfio\pdfioContentTextShowJustified(input_st input_unicode input_num_fragments input_offsets input_fragments)
  ```

  **Реализация C:** [pdfio-content.c:1549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1549)

  Источник: [pdfio-content.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-130) · [LMX adapter: document.lm2:99411](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99411) · [pdfio-content.c:1554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1554)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_55c177b6b7717180).

  <a id="reading-method-capi_55c177b6b7717180"></a>

  [По теме: Как fonts и glyphs превращают символы в строки на экране](../read.html?doc=html/reading/fonts.ru.md&lang=ru)

- [`document.pdf\pdfioContentTextShowf`](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_65eedb18d8721ca4)

  **Форма вызова `pdfioContentTextShowf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [pdfio-content.c:1512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1512)

  Источник: [pdfio-content.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-129) · [Описание LMX: pdf_extra_pdfio.lmx:140](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fpdf_extra_pdfio.lmx&lang=ru#line-140) · [pdfio-content.c:1515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1515)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_65eedb18d8721ca4).

  <a id="reading-method-capi_65eedb18d8721ca4"></a>

  [По теме: Как fonts и glyphs превращают символы в строки на экране](../read.html?doc=html/reading/fonts.ru.md&lang=ru)

- [`document.pdf\pdfioDictGetString`](../../docs/core_catalog/bindings/document.lm2#L98145)

  **Форма вызова [`pdfioDictGetString`](../../docs/core_catalog/bindings/document.lm2#L98145):**

  ```lm2
  document.pdf\pdfio\pdfioDictGetString(input_dict input_key)
  ```

  **Реализация C:** [pdfio-dict.c:523](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-523)

  Источник: [pdfio.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-170) · [LMX adapter: document.lm2:98132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-98132) · [pdfio-dict.c:523](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-523)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_450b4d135b979dfd).

  <a id="reading-method-capi_450b4d135b979dfd"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioDictSetString`](../../docs/core_catalog/bindings/document.lm2#L98243)

  **Форма вызова [`pdfioDictSetString`](../../docs/core_catalog/bindings/document.lm2#L98243):**

  ```lm2
  document.pdf\pdfio\pdfioDictSetString(input_dict input_key input_value)
  ```

  **Реализация C:** [pdfio-dict.c:1002](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-1002)

  Источник: [pdfio.h:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-183) · [LMX adapter: document.lm2:98228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-98228) · [pdfio-dict.c:1002](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-1002)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_0ca0e8a64b666478).

  <a id="reading-method-capi_0ca0e8a64b666478"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioDictSetStringf`](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_7ded590aebc08b0b)

  **Форма вызова `pdfioDictSetStringf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [pdfio-dict.c:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-1026)

  Источник: [pdfio.h:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-184) · [Описание LMX: pdf_extra_pdfio.lmx:169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fpdf_extra_pdfio.lmx&lang=ru#line-169) · [pdfio-dict.c:1027](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-1027)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_7ded590aebc08b0b).

  <a id="reading-method-capi_7ded590aebc08b0b"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioFileCreateFontObjFromBase`](../../docs/core_catalog/bindings/document.lm2#L98455)

  **Форма вызова [`pdfioFileCreateFontObjFromBase`](../../docs/core_catalog/bindings/document.lm2#L98455):**

  ```lm2
  document.pdf\pdfio\pdfioFileCreateFontObjFromBase(input_pdf input_name)
  ```

  **Реализация C:** [pdfio-content.c:1708](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1708)

  Источник: [pdfio-content.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-134) · [LMX adapter: document.lm2:98448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-98448) · [pdfio-content.c:1710](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1710)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_8970ad8773ffa630).

  <a id="reading-method-capi_8970ad8773ffa630"></a>

  [По теме: Как fonts и glyphs превращают символы в строки на экране](../read.html?doc=html/reading/fonts.ru.md&lang=ru)

- [`document.pdf\pdfioFileCreateFontObjFromData`](../../docs/core_catalog/bindings/document.lm2#L98634)

  **Форма вызова [`pdfioFileCreateFontObjFromData`](../../docs/core_catalog/bindings/document.lm2#L98634):**

  ```lm2
  document.pdf\pdfio\pdfioFileCreateFontObjFromData(input_pdf input_data input_datasize input_unicode)
  ```

  **Реализация C:** [pdfio-content.c:1768](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1768)

  Источник: [pdfio-content.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-135) · [LMX adapter: document.lm2:98623](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-98623) · [pdfio-content.c:1770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1770)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_62d9dbc86026d62f).

  <a id="reading-method-capi_62d9dbc86026d62f"></a>

  [По теме: Как fonts и glyphs превращают символы в строки на экране](../read.html?doc=html/reading/fonts.ru.md&lang=ru)

- [`document.pdf\pdfioFileCreateFontObjFromFile`](../../docs/core_catalog/bindings/document.lm2#L98568)

  **Форма вызова [`pdfioFileCreateFontObjFromFile`](../../docs/core_catalog/bindings/document.lm2#L98568):**

  ```lm2
  document.pdf\pdfio\pdfioFileCreateFontObjFromFile(input_pdf input_filename input_unicode)
  ```

  **Реализация C:** [pdfio-content.c:1843](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1843)

  Источник: [pdfio-content.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-136) · [LMX adapter: document.lm2:98559](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-98559) · [pdfio-content.c:1845](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1845)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_541b7818418f4d20).

  <a id="reading-method-capi_541b7818418f4d20"></a>

  [По теме: Как fonts и glyphs превращают символы в строки на экране](../read.html?doc=html/reading/fonts.ru.md&lang=ru)

- [`document.pdf\pdfioFileCreateStringObj`](../../docs/core_catalog/bindings/document.lm2#L98483)

  **Форма вызова [`pdfioFileCreateStringObj`](../../docs/core_catalog/bindings/document.lm2#L98483):**

  ```lm2
  document.pdf\pdfio\pdfioFileCreateStringObj(input_pdf input_s)
  ```

  **Реализация C:** [pdfio-file.c:592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-592)

  Источник: [pdfio.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-195) · [LMX adapter: document.lm2:98476](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-98476) · [pdfio-file.c:593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=ru#line-593)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_abf103b33629f376).

  <a id="reading-method-capi_abf103b33629f376"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioPageDictAddFont`](../../docs/core_catalog/bindings/document.lm2#L98356)

  **Форма вызова [`pdfioPageDictAddFont`](../../docs/core_catalog/bindings/document.lm2#L98356):**

  ```lm2
  document.pdf\pdfio\pdfioPageDictAddFont(input_dict input_name input_obj)
  ```

  **Реализация C:** [pdfio-content.c:2379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-2379)

  Источник: [pdfio-content.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-149) · [LMX adapter: document.lm2:98347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-98347) · [pdfio-content.c:2380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-2380)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_594e29f8a624b1d9).

  <a id="reading-method-capi_594e29f8a624b1d9"></a>

  [По теме: Как fonts и glyphs превращают символы в строки на экране](../read.html?doc=html/reading/fonts.ru.md&lang=ru)

- [`document.pdf\pdfioStreamPutChar`](../../docs/core_catalog/bindings/document.lm2#L99368)

  **Форма вызова [`pdfioStreamPutChar`](../../docs/core_catalog/bindings/document.lm2#L99368):**

  ```lm2
  document.pdf\pdfio\pdfioStreamPutChar(input_st input_ch)
  ```

  **Реализация C:** [pdfio-stream.c:740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=ru#line-740)

  Источник: [pdfio.h:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-249) · [LMX adapter: document.lm2:99361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99361) · [pdfio-stream.c:741](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=ru#line-741)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_9577cb75de8d6e2a).

  <a id="reading-method-capi_9577cb75de8d6e2a"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioStringCreate`](../../docs/core_catalog/bindings/document.lm2#L98472)

  **Форма вызова [`pdfioStringCreate`](../../docs/core_catalog/bindings/document.lm2#L98472):**

  ```lm2
  document.pdf\pdfio\pdfioStringCreate(input_pdf input_s)
  ```

  **Реализация C:** [pdfio-string.c:717](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-string.c&lang=ru#line-717)

  Источник: [pdfio.h:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-254) · [LMX adapter: document.lm2:98465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-98465) · [pdfio-string.c:718](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-string.c&lang=ru#line-718)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_8f39231666704616).

  <a id="reading-method-capi_8f39231666704616"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioStringCreatef`](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_c9bc6f4ed40c468d)

  **Форма вызова `pdfioStringCreatef`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [pdfio-string.c:793](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-string.c&lang=ru#line-793)

  Источник: [pdfio.h:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-255) · [Описание LMX: pdf_extra_pdfio.lmx:248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fpdf_extra_pdfio.lmx&lang=ru#line-248) · [pdfio-string.c:795](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-string.c&lang=ru#line-795)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_c9bc6f4ed40c468d).

  <a id="reading-method-capi_c9bc6f4ed40c468d"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\ttfGetMaxChar`](../../docs/core_catalog/bindings/document.lm2#L99940)

  **Форма вызова [`ttfGetMaxChar`](../../docs/core_catalog/bindings/document.lm2#L99940):**

  ```lm2
  document.pdf\pdfio\ttfGetMaxChar(input_font)
  ```

  **Реализация C:** [ttf.c:672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-672)

  Источник: [ttf.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-95) · [LMX adapter: document.lm2:99920](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99920)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_c1df1181096df88e).

  <a id="reading-method-capi_c1df1181096df88e"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\ttfGetMinChar`](../../docs/core_catalog/bindings/document.lm2#L99945)

  **Форма вызова [`ttfGetMinChar`](../../docs/core_catalog/bindings/document.lm2#L99945):**

  ```lm2
  document.pdf\pdfio\ttfGetMinChar(input_font)
  ```

  **Реализация C:** [ttf.c:683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-683)

  Источник: [ttf.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-96) · [LMX adapter: document.lm2:99920](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99920)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_80748c972ef52cd0).

  <a id="reading-method-capi_80748c972ef52cd0"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\ttfGetNumFonts`](../../docs/core_catalog/bindings/document.lm2#L99968)

  **Форма вызова [`ttfGetNumFonts`](../../docs/core_catalog/bindings/document.lm2#L99968):**

  ```lm2
  document.pdf\pdfio\ttfGetNumFonts(input_font)
  ```

  <a id="worked-capi_2dc6f4ffcce21db2"></a>
  **Пример на LMX · `ttfGetNumFonts`**

  Сравним результат `ttfGetNumFonts` с порогом 16, включая саму границу.

  ```lm2
  measured :size_t document.pdf\pdfio\ttfGetNumFonts(font)
  atLeast16 :int (measured >= 16)
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  **Реализация C:** [ttf.c:694](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=ru#line-694)

  Источник: [ttf.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=ru#line-97) · [LMX adapter: document.lm2:99963](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99963)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_2dc6f4ffcce21db2).

  <a id="reading-method-capi_2dc6f4ffcce21db2"></a>

  [По теме: Как fonts и glyphs превращают символы в строки на экране](../read.html?doc=html/reading/fonts.ru.md&lang=ru)

<a id="purpose-drawing"></a>
## Графика и цвета

Контур строят из отрезков и кривых, затем обводят или заполняют. Цвет, толщина линии, преобразование координат и clipping задают состояние рисования.

| Аргументы | Назначение и использование |
| --- | --- |
| `st`, `pdf`, `page`, `dict` | Документ, страница, PDF-объект, словарь/массив, поток содержимого или шрифт. Эти объекты создаются в контексте соответствующего документа. |
| `y`, `x`, `width`, `height`, `x1`, `y1`, `x2`, `y2` | Координаты и размеры в пространстве страницы PDF. Display_width/display_height задают размер размещения изображения отдельно от его пиксельных размеров. |
| `colour`, `border_width`, `even_odd`, `fill_colour`, `m`, `stroke_colour`, `stroke_width`, `radius` | Цвета обводки/заливки, толщина и геометрия контура. Матрица/масштабы меняют координаты, even_odd выбирает правило заливки. |
| `g`, `r`, `b`, `num_colors`, `name`, `c`, `m`, `k` | Компоненты RGB/CMYK, параметры цветового пространства или массив команд рисования с числом операций. |

- [`document.pdf\pdf_add_barcode`](../../docs/core_catalog/bindings/document.lm2#L97632)

  Добавьте штрих-код в документ

  **Результат:** < 0 в случае неудачи, >= 0 в случае успеха.

  **Форма вызова [`pdf_add_barcode`](../../docs/core_catalog/bindings/document.lm2#L97632):**

  ```lm2
  document.pdf\pdfgen\pdf_add_barcode(input_pdf input_page input_code input_x input_y input_width input_height input_string input_colour)
  ```

  **Реализация C:** [pdfgen.c:2237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-2237)

  Источник: [pdfgen.h:507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-507) · [LMX adapter: document.lm2:97612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-97612) · [pdfgen.h:520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-520) · [LMX adapter: document.lm2:97612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-97612)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_pdfgen.ru.md#method-capi_2c32cb1db1b808a6).

  <a id="reading-method-capi_2c32cb1db1b808a6"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdf_add_circle`](../../docs/core_catalog/bindings/document.lm2#L97588)

  Добавьте круг в документ

  **Результат:** 0 в случае успеха, < 0 в случае неудачи.

  **Форма вызова [`pdf_add_circle`](../../docs/core_catalog/bindings/document.lm2#L97588):**

  ```lm2
  document.pdf\pdfgen\pdf_add_circle(input_pdf input_page input_x input_y input_radius input_width input_colour input_fill_colour)
  ```

  **Реализация C:** [pdfgen.c:1948](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-1948)

  Источник: [pdfgen.h:408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-408) · [LMX adapter: document.lm2:97571](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-97571) · [pdfgen.h:420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-420) · [LMX adapter: document.lm2:97571](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-97571)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_pdfgen.ru.md#method-capi_b30090617c8d9753).

  <a id="reading-method-capi_b30090617c8d9753"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdf_add_custom_path`](../../docs/core_catalog/bindings/document.lm2#L97655)

  Добавьте собственный путь к документу

  **Результат:** 0 в случае успеха, < 0 в случае неудачи.

  **Форма вызова [`pdf_add_custom_path`](../../docs/core_catalog/bindings/document.lm2#L97655):**

  ```lm2
  document.pdf\pdfgen\pdf_add_custom_path(input_pdf input_page input_operations input_operation_count input_stroke_width input_stroke_colour input_fill_colour)
  ```

  **Реализация C:** [pdfgen.c:1840](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-1840)

  Источник: [pdfgen.h:375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-375) · [LMX adapter: document.lm2:97637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-97637) · [pdfgen.h:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-386) · [LMX adapter: document.lm2:97637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-97637)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_pdfgen.ru.md#method-capi_ca42ffc3b9d6c9a9).

  <a id="reading-method-capi_ca42ffc3b9d6c9a9"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdf_add_filled_polygon`](../../docs/core_catalog/bindings/document.lm2#L97338)

  Добавьте в документ заполненный многоугольник

  **Результат:** 0 в случае успеха, < 0 в случае неудачи.

  **Форма вызова [`pdf_add_filled_polygon`](../../docs/core_catalog/bindings/document.lm2#L97338):**

  ```lm2
  document.pdf\pdfgen\pdf_add_filled_polygon(input_pdf input_page input_x input_y input_count input_border_width input_colour)
  ```

  **Реализация C:** [pdfgen.c:2013](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-2013)

  Источник: [pdfgen.h:471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-471) · [LMX adapter: document.lm2:97320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-97320) · [pdfgen.h:482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-482) · [LMX adapter: document.lm2:97320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-97320)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_pdfgen.ru.md#method-capi_75e90b0934ed70ed).

  <a id="reading-method-capi_75e90b0934ed70ed"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdf_add_filled_rectangle`](../../docs/core_catalog/bindings/document.lm2#L97552)

  Добавьте в документ закрашенный прямоугольник

  **Результат:** 0 в случае успеха, < 0 в случае неудачи.

  **Форма вызова [`pdf_add_filled_rectangle`](../../docs/core_catalog/bindings/document.lm2#L97552):**

  ```lm2
  document.pdf\pdfgen\pdf_add_filled_rectangle(input_pdf input_page input_x input_y input_width input_height input_border_width input_colour)
  ```

  **Реализация C:** [pdfgen.c:1974](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-1974)

  Источник: [pdfgen.h:440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-440) · [LMX adapter: document.lm2:97535](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-97535) · [pdfgen.h:452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-452) · [LMX adapter: document.lm2:97535](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-97535)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_pdfgen.ru.md#method-capi_b2271a8e19431571).

  <a id="reading-method-capi_b2271a8e19431571"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdf_add_line`](../../docs/core_catalog/bindings/document.lm2#L97531)

  Добавьте строку в документ

  **Результат:** 0 в случае успеха, < 0 в случае неудачи.

  **Форма вызова [`pdf_add_line`](../../docs/core_catalog/bindings/document.lm2#L97531):**

  ```lm2
  document.pdf\pdfgen\pdf_add_line(input_pdf input_page input_x1 input_y1 input_x2 input_y2 input_width input_colour)
  ```

  <a id="worked-capi_02378b6a48c3d7be"></a>
  **Пример на LMX · `pdf_add_line`**

  Фрагмент создаёт страницу 200×100 и рисует отрезок цветом PDF_BLACK.

  ```lm2
  pdf :@document.pdf\pdfgen\struct_pdf_doc document.pdf\pdfgen\pdf_create(200 100 0)
  page :@document.pdf\pdfgen\struct_pdf_object document.pdf\pdfgen\pdf_append_page(pdf)
  document.pdf\pdfgen\pdf_add_line(pdf page 50.0 40.0 150.0 40.0 2.0 PdfgenNative.PDF_BLACK())
  ```

  Получается горизонтальный отрезок длиной 100 points и толщиной 2 points. Оба конца имеют одинаковый y = 40.

  **Реализация C:** [pdfgen.c:1786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-1786)

  Источник: [pdfgen.h:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-320) · [LMX adapter: document.lm2:97514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-97514) · [pdfgen.h:332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-332) · [LMX adapter: document.lm2:97514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-97514)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_pdfgen.ru.md#method-capi_02378b6a48c3d7be).

  <a id="reading-method-capi_02378b6a48c3d7be"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdf_add_rectangle`](../../docs/core_catalog/bindings/document.lm2#L97566)

  Добавьте контурный прямоугольник в документ

  **Результат:** 0 в случае успеха, < 0 в случае неудачи.

  **Форма вызова [`pdf_add_rectangle`](../../docs/core_catalog/bindings/document.lm2#L97566):**

  ```lm2
  document.pdf\pdfgen\pdf_add_rectangle(input_pdf input_page input_x input_y input_width input_height input_border_width input_colour)
  ```

  **Реализация C:** [pdfgen.c:1956](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-1956)

  Источник: [pdfgen.h:424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-424) · [LMX adapter: document.lm2:97535](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-97535) · [pdfgen.h:436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-436) · [LMX adapter: document.lm2:97535](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-97535)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_pdfgen.ru.md#method-capi_0fc9f8b49fc9e63b).

  <a id="reading-method-capi_0fc9f8b49fc9e63b"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdf_add_rgb24`](../../docs/core_catalog/bindings/document.lm2#L97488)

  Добавьте в документ необработанный buffer 24 bit на пиксель RGB в качестве изображения.

  **Результат:** < 0 в случае неудачи, >= 0 в случае успеха.

  **Форма вызова [`pdf_add_rgb24`](../../docs/core_catalog/bindings/document.lm2#L97488):**

  ```lm2
  document.pdf\pdfgen\pdf_add_rgb24(input_pdf input_page input_x input_y input_display_width input_display_height input_data input_width input_height)
  ```

  **Реализация C:** [pdfgen.c:2502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-2502)

  Источник: [pdfgen.h:541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-541) · [LMX adapter: document.lm2:97469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-97469) · [pdfgen.h:554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-554) · [LMX adapter: document.lm2:97469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-97469)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_pdfgen.ru.md#method-capi_61b9e555f702f33d).

  <a id="reading-method-capi_61b9e555f702f33d"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioArrayCreateColorFromICCObj`](../../docs/core_catalog/bindings/document.lm2#L98746)

  function...

  **Форма вызова [`pdfioArrayCreateColorFromICCObj`](../../docs/core_catalog/bindings/document.lm2#L98746):**

  ```lm2
  document.pdf\pdfio\pdfioArrayCreateColorFromICCObj(input_pdf input_icc_object)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  function цветового array...

  </details>

  **Реализация C:** [pdfio-content.c:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-200)

  Источник: [pdfio-content.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-60) · [LMX adapter: document.lm2:98738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-98738) · [pdfio-content.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-65) · [LMX adapter: document.lm2:98738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-98738)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_6a19a7e1fd01e939).

  <a id="reading-method-capi_6a19a7e1fd01e939"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioArrayCreateColorFromMatrix`](../../docs/core_catalog/bindings/document.lm2#L98829)

  **Форма вызова [`pdfioArrayCreateColorFromMatrix`](../../docs/core_catalog/bindings/document.lm2#L98829):**

  ```lm2
  document.pdf\pdfio\pdfioArrayCreateColorFromMatrix(input_pdf input_num_colors input_gamma input_matrix input_white_point)
  ```

  **Реализация C:** [pdfio-content.c:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-227)

  Источник: [pdfio-content.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-66) · [LMX adapter: document.lm2:98816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-98816) · [pdfio-content.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-230)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_0cc06e5fcf141931).

  <a id="reading-method-capi_0cc06e5fcf141931"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioArrayCreateColorFromPalette`](../../docs/core_catalog/bindings/document.lm2#L98811)

  **Форма вызова [`pdfioArrayCreateColorFromPalette`](../../docs/core_catalog/bindings/document.lm2#L98811):**

  ```lm2
  document.pdf\pdfio\pdfioArrayCreateColorFromPalette(input_pdf input_num_colors input_colors)
  ```

  **Реализация C:** [pdfio-content.c:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-313)

  Источник: [pdfio-content.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-67) · [LMX adapter: document.lm2:98802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-98802) · [pdfio-content.c:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-316)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_d8c292ef14facb46).

  <a id="reading-method-capi_d8c292ef14facb46"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioArrayCreateColorFromPrimaries`](../../docs/core_catalog/bindings/document.lm2#L98851)

  **Форма вызова [`pdfioArrayCreateColorFromPrimaries`](../../docs/core_catalog/bindings/document.lm2#L98851):**

  ```lm2
  document.pdf\pdfio\pdfioArrayCreateColorFromPrimaries(input_pdf input_num_colors input_gamma input_wx input_wy input_rx input_ry input_gx input_gy input_bx input_by)
  ```

  **Реализация C:** [pdfio-content.c:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-343)

  Источник: [pdfio-content.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-68) · [LMX adapter: document.lm2:98834](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-98834) · [pdfio-content.c:353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-353)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_c0d0ef9dd3498f50).

  <a id="reading-method-capi_c0d0ef9dd3498f50"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioArrayCreateColorFromStandard`](../../docs/core_catalog/bindings/document.lm2#L98865)

  **Форма вызова [`pdfioArrayCreateColorFromStandard`](../../docs/core_catalog/bindings/document.lm2#L98865):**

  ```lm2
  document.pdf\pdfio\pdfioArrayCreateColorFromStandard(input_pdf input_num_colors input_cs)
  ```

  **Реализация C:** [pdfio-content.c:419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-419)

  Источник: [pdfio-content.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-69) · [LMX adapter: document.lm2:98856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-98856) · [pdfio-content.c:422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-422)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_b18764a8e7aae02e).

  <a id="reading-method-capi_b18764a8e7aae02e"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioContentClip`](../../docs/core_catalog/bindings/document.lm2#L99380)

  **Форма вызова [`pdfioContentClip`](../../docs/core_catalog/bindings/document.lm2#L99380):**

  ```lm2
  document.pdf\pdfio\pdfioContentClip(input_st input_even_odd)
  ```

  **Реализация C:** [pdfio-content.c:529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-529)

  Источник: [pdfio-content.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-73) · [LMX adapter: document.lm2:99373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99373) · [pdfio-content.c:531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-531)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_736ccbbdc5748892).

  <a id="reading-method-capi_736ccbbdc5748892"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioContentFill`](../../docs/core_catalog/bindings/document.lm2#L99386)

  **Форма вызова [`pdfioContentFill`](../../docs/core_catalog/bindings/document.lm2#L99386):**

  ```lm2
  document.pdf\pdfio\pdfioContentFill(input_st input_even_odd)
  ```

  **Реализация C:** [pdfio-content.c:579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-579)

  Источник: [pdfio-content.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-76) · [LMX adapter: document.lm2:99373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99373) · [pdfio-content.c:581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-581)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_62290b2cd4956539).

  <a id="reading-method-capi_62290b2cd4956539"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioContentFillAndStroke`](../../docs/core_catalog/bindings/document.lm2#L99392)

  **Форма вызова [`pdfioContentFillAndStroke`](../../docs/core_catalog/bindings/document.lm2#L99392):**

  ```lm2
  document.pdf\pdfio\pdfioContentFillAndStroke(input_st input_even_odd)
  ```

  **Реализация C:** [pdfio-content.c:592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-592)

  Источник: [pdfio-content.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-77) · [LMX adapter: document.lm2:99373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99373) · [pdfio-content.c:594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-594)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_8a825eddf831991a).

  <a id="reading-method-capi_8a825eddf831991a"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioContentPathClose`](../../docs/core_catalog/bindings/document.lm2#L99837)

  **Форма вызова [`pdfioContentPathClose`](../../docs/core_catalog/bindings/document.lm2#L99837):**

  ```lm2
  document.pdf\pdfio\pdfioContentPathClose(input_st)
  ```

  **Реализация C:** [pdfio-content.c:666](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-666)

  Источник: [pdfio-content.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-82) · [LMX adapter: document.lm2:99827](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99827) · [pdfio-content.c:667](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-667)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_2b074edc7cba1d7b).

  <a id="reading-method-capi_2b074edc7cba1d7b"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioContentPathCurve`](../../docs/core_catalog/bindings/document.lm2#L99339)

  **Форма вызова [`pdfioContentPathCurve`](../../docs/core_catalog/bindings/document.lm2#L99339):**

  ```lm2
  document.pdf\pdfio\pdfioContentPathCurve(input_st input_x1 input_y1 input_x2 input_y2 input_x3 input_y3)
  ```

  **Реализация C:** [pdfio-content.c:678](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-678)

  Источник: [pdfio-content.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-83) · [LMX adapter: document.lm2:99327](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99327) · [pdfio-content.c:679](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-679)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_2400790a543ab6c5).

  <a id="reading-method-capi_2400790a543ab6c5"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioContentPathCurve13`](../../docs/core_catalog/bindings/document.lm2#L99294)

  **Форма вызова [`pdfioContentPathCurve13`](../../docs/core_catalog/bindings/document.lm2#L99294):**

  ```lm2
  document.pdf\pdfio\pdfioContentPathCurve13(input_st input_x1 input_y1 input_x3 input_y3)
  ```

  **Реализация C:** [pdfio-content.c:696](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-696)

  Источник: [pdfio-content.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-84) · [LMX adapter: document.lm2:99284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99284) · [pdfio-content.c:697](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-697)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_05c139fa17f813f9).

  <a id="reading-method-capi_05c139fa17f813f9"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioContentPathCurve23`](../../docs/core_catalog/bindings/document.lm2#L99308)

  **Форма вызова [`pdfioContentPathCurve23`](../../docs/core_catalog/bindings/document.lm2#L99308):**

  ```lm2
  document.pdf\pdfio\pdfioContentPathCurve23(input_st input_x2 input_y2 input_x3 input_y3)
  ```

  **Реализация C:** [pdfio-content.c:712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-712)

  Источник: [pdfio-content.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-85) · [LMX adapter: document.lm2:99298](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99298) · [pdfio-content.c:713](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-713)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_59db04057fa6c94d).

  <a id="reading-method-capi_59db04057fa6c94d"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioContentPathEnd`](../../docs/core_catalog/bindings/document.lm2#L99842)

  **Форма вызова [`pdfioContentPathEnd`](../../docs/core_catalog/bindings/document.lm2#L99842):**

  ```lm2
  document.pdf\pdfio\pdfioContentPathEnd(input_st)
  ```

  **Реализация C:** [pdfio-content.c:730](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-730)

  Источник: [pdfio-content.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-86) · [LMX adapter: document.lm2:99827](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99827)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_142547a1f5f81c48).

  <a id="reading-method-capi_142547a1f5f81c48"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioContentPathLineTo`](../../docs/core_catalog/bindings/document.lm2#L99198)

  **Форма вызова [`pdfioContentPathLineTo`](../../docs/core_catalog/bindings/document.lm2#L99198):**

  ```lm2
  document.pdf\pdfio\pdfioContentPathLineTo(input_st input_x input_y)
  ```

  **Реализация C:** [pdfio-content.c:741](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-741)

  Источник: [pdfio-content.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-87) · [LMX adapter: document.lm2:99190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99190) · [pdfio-content.c:742](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-742)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_6dc1da7d167950b7).

  <a id="reading-method-capi_6dc1da7d167950b7"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioContentPathMoveTo`](../../docs/core_catalog/bindings/document.lm2#L99205)

  **Форма вызова [`pdfioContentPathMoveTo`](../../docs/core_catalog/bindings/document.lm2#L99205):**

  ```lm2
  document.pdf\pdfio\pdfioContentPathMoveTo(input_st input_x input_y)
  ```

  **Реализация C:** [pdfio-content.c:755](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-755)

  Источник: [pdfio-content.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-88) · [LMX adapter: document.lm2:99190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99190) · [pdfio-content.c:756](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-756)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_7151ed5598ab2762).

  <a id="reading-method-capi_7151ed5598ab2762"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioContentPathRect`](../../docs/core_catalog/bindings/document.lm2#L99322)

  **Форма вызова [`pdfioContentPathRect`](../../docs/core_catalog/bindings/document.lm2#L99322):**

  ```lm2
  document.pdf\pdfio\pdfioContentPathRect(input_st input_x input_y input_width input_height)
  ```

  **Реализация C:** [pdfio-content.c:769](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-769)

  Источник: [pdfio-content.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-89) · [LMX adapter: document.lm2:99312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99312) · [pdfio-content.c:774](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-774)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_21145a614bd24101).

  <a id="reading-method-capi_21145a614bd24101"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioContentSetDashPattern`](../../docs/core_catalog/bindings/document.lm2#L99219)

  **Форма вызова [`pdfioContentSetDashPattern`](../../docs/core_catalog/bindings/document.lm2#L99219):**

  ```lm2
  document.pdf\pdfio\pdfioContentSetDashPattern(input_st input_phase input_on input_off)
  ```

  **Реализация C:** [pdfio-content.c:811](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-811)

  Источник: [pdfio-content.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-92) · [LMX adapter: document.lm2:99210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99210) · [pdfio-content.c:815](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-815)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_69971e4747beb8d0).

  <a id="reading-method-capi_69971e4747beb8d0"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioContentSetFillColorDeviceCMYK`](../../docs/core_catalog/bindings/document.lm2#L99271)

  **Форма вызова [`pdfioContentSetFillColorDeviceCMYK`](../../docs/core_catalog/bindings/document.lm2#L99271):**

  ```lm2
  document.pdf\pdfio\pdfioContentSetFillColorDeviceCMYK(input_st input_c input_m input_y input_k)
  ```

  **Реализация C:** [pdfio-content.c:831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-831)

  Источник: [pdfio-content.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-93) · [LMX adapter: document.lm2:99261](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99261) · [pdfio-content.c:833](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-833)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_f23cadd76c510abc).

  <a id="reading-method-capi_f23cadd76c510abc"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioContentSetFillColorDeviceGray`](../../docs/core_catalog/bindings/document.lm2#L99057)

  **Форма вызова [`pdfioContentSetFillColorDeviceGray`](../../docs/core_catalog/bindings/document.lm2#L99057):**

  ```lm2
  document.pdf\pdfio\pdfioContentSetFillColorDeviceGray(input_st input_g)
  ```

  **Реализация C:** [pdfio-content.c:847](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-847)

  Источник: [pdfio-content.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-94) · [LMX adapter: document.lm2:99050](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99050) · [pdfio-content.c:849](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-849)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_5c45572c435e16bc).

  <a id="reading-method-capi_5c45572c435e16bc"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioContentSetFillColorDeviceRGB`](../../docs/core_catalog/bindings/document.lm2#L99232)

  **Форма вызова [`pdfioContentSetFillColorDeviceRGB`](../../docs/core_catalog/bindings/document.lm2#L99232):**

  ```lm2
  document.pdf\pdfio\pdfioContentSetFillColorDeviceRGB(input_st input_r input_g input_b)
  ```

  **Реализация C:** [pdfio-content.c:860](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-860)

  Источник: [pdfio-content.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-95) · [LMX adapter: document.lm2:99223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99223) · [pdfio-content.c:864](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-864)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_0941b04df0008f97).

  <a id="reading-method-capi_0941b04df0008f97"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioContentSetFillColorGray`](../../docs/core_catalog/bindings/document.lm2#L99063)

  **Форма вызова [`pdfioContentSetFillColorGray`](../../docs/core_catalog/bindings/document.lm2#L99063):**

  ```lm2
  document.pdf\pdfio\pdfioContentSetFillColorGray(input_st input_g)
  ```

  **Реализация C:** [pdfio-content.c:875](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-875)

  Источник: [pdfio-content.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-96) · [LMX adapter: document.lm2:99050](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99050) · [pdfio-content.c:877](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-877)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_3617514c1a1f72d2).

  <a id="reading-method-capi_3617514c1a1f72d2"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioContentSetFillColorRGB`](../../docs/core_catalog/bindings/document.lm2#L99240)

  **Форма вызова [`pdfioContentSetFillColorRGB`](../../docs/core_catalog/bindings/document.lm2#L99240):**

  ```lm2
  document.pdf\pdfio\pdfioContentSetFillColorRGB(input_st input_r input_g input_b)
  ```

  **Реализация C:** [pdfio-content.c:888](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-888)

  Источник: [pdfio-content.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-97) · [LMX adapter: document.lm2:99223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99223) · [pdfio-content.c:892](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-892)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_6fa5184ba3e03fa0).

  <a id="reading-method-capi_6fa5184ba3e03fa0"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioContentSetFillColorSpace`](../../docs/core_catalog/bindings/document.lm2#L98946)

  **Форма вызова [`pdfioContentSetFillColorSpace`](../../docs/core_catalog/bindings/document.lm2#L98946):**

  ```lm2
  document.pdf\pdfio\pdfioContentSetFillColorSpace(input_st input_name)
  ```

  **Реализация C:** [pdfio-content.c:903](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-903)

  Источник: [pdfio-content.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-98) · [LMX adapter: document.lm2:98939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-98939) · [pdfio-content.c:905](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-905)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_14e2a08904d3f6f9).

  <a id="reading-method-capi_14e2a08904d3f6f9"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioContentSetLineCap`](../../docs/core_catalog/bindings/document.lm2#L99436)

  **Форма вызова [`pdfioContentSetLineCap`](../../docs/core_catalog/bindings/document.lm2#L99436):**

  ```lm2
  document.pdf\pdfio\pdfioContentSetLineCap(input_st input_lc)
  ```

  **Реализация C:** [pdfio-content.c:929](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-929)

  Источник: [pdfio-content.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-100) · [LMX adapter: document.lm2:99429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99429) · [pdfio-content.c:931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-931)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_a1aa5ddfe4ff2e85).

  <a id="reading-method-capi_a1aa5ddfe4ff2e85"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioContentSetLineJoin`](../../docs/core_catalog/bindings/document.lm2#L99448)

  **Форма вызова [`pdfioContentSetLineJoin`](../../docs/core_catalog/bindings/document.lm2#L99448):**

  ```lm2
  document.pdf\pdfio\pdfioContentSetLineJoin(input_st input_lj)
  ```

  **Реализация C:** [pdfio-content.c:942](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-942)

  Источник: [pdfio-content.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-101) · [LMX adapter: document.lm2:99441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99441) · [pdfio-content.c:944](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-944)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_71e76462834d4d55).

  <a id="reading-method-capi_71e76462834d4d55"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioContentSetLineWidth`](../../docs/core_catalog/bindings/document.lm2#L99147)

  **Форма вызова [`pdfioContentSetLineWidth`](../../docs/core_catalog/bindings/document.lm2#L99147):**

  ```lm2
  document.pdf\pdfio\pdfioContentSetLineWidth(input_st input_width)
  ```

  **Реализация C:** [pdfio-content.c:955](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-955)

  Источник: [pdfio-content.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-102) · [LMX adapter: document.lm2:99140](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99140) · [pdfio-content.c:956](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-956)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_eb2a06a86ad24845).

  <a id="reading-method-capi_eb2a06a86ad24845"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioContentSetStrokeColorDeviceCMYK`](../../docs/core_catalog/bindings/document.lm2#L99280)

  **Форма вызова [`pdfioContentSetStrokeColorDeviceCMYK`](../../docs/core_catalog/bindings/document.lm2#L99280):**

  ```lm2
  document.pdf\pdfio\pdfioContentSetStrokeColorDeviceCMYK(input_st input_c input_m input_y input_k)
  ```

  **Реализация C:** [pdfio-content.c:981](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-981)

  Источник: [pdfio-content.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-104) · [LMX adapter: document.lm2:99261](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99261) · [pdfio-content.c:983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-983)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_326b2d5f095e7a9d).

  <a id="reading-method-capi_326b2d5f095e7a9d"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioContentSetStrokeColorDeviceGray`](../../docs/core_catalog/bindings/document.lm2#L99069)

  **Форма вызова [`pdfioContentSetStrokeColorDeviceGray`](../../docs/core_catalog/bindings/document.lm2#L99069):**

  ```lm2
  document.pdf\pdfio\pdfioContentSetStrokeColorDeviceGray(input_st input_g)
  ```

  **Реализация C:** [pdfio-content.c:997](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-997)

  Источник: [pdfio-content.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-105) · [LMX adapter: document.lm2:99050](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99050) · [pdfio-content.c:999](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-999)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_8edeff5831e9d58b).

  <a id="reading-method-capi_8edeff5831e9d58b"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioContentSetStrokeColorDeviceRGB`](../../docs/core_catalog/bindings/document.lm2#L99248)

  **Форма вызова [`pdfioContentSetStrokeColorDeviceRGB`](../../docs/core_catalog/bindings/document.lm2#L99248):**

  ```lm2
  document.pdf\pdfio\pdfioContentSetStrokeColorDeviceRGB(input_st input_r input_g input_b)
  ```

  **Реализация C:** [pdfio-content.c:1010](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1010)

  Источник: [pdfio-content.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-106) · [LMX adapter: document.lm2:99223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99223) · [pdfio-content.c:1014](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1014)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_453b81892e90f9cf).

  <a id="reading-method-capi_453b81892e90f9cf"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioContentSetStrokeColorGray`](../../docs/core_catalog/bindings/document.lm2#L99075)

  **Форма вызова [`pdfioContentSetStrokeColorGray`](../../docs/core_catalog/bindings/document.lm2#L99075):**

  ```lm2
  document.pdf\pdfio\pdfioContentSetStrokeColorGray(input_st input_g)
  ```

  **Реализация C:** [pdfio-content.c:1025](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1025)

  Источник: [pdfio-content.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-107) · [LMX adapter: document.lm2:99050](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99050) · [pdfio-content.c:1027](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1027)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_8e84516cba91447b).

  <a id="reading-method-capi_8e84516cba91447b"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioContentSetStrokeColorRGB`](../../docs/core_catalog/bindings/document.lm2#L99256)

  **Форма вызова [`pdfioContentSetStrokeColorRGB`](../../docs/core_catalog/bindings/document.lm2#L99256):**

  ```lm2
  document.pdf\pdfio\pdfioContentSetStrokeColorRGB(input_st input_r input_g input_b)
  ```

  **Реализация C:** [pdfio-content.c:1038](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1038)

  Источник: [pdfio-content.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-108) · [LMX adapter: document.lm2:99223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99223) · [pdfio-content.c:1042](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1042)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_c4ab5b17c9b3613d).

  <a id="reading-method-capi_c4ab5b17c9b3613d"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioContentSetStrokeColorSpace`](../../docs/core_catalog/bindings/document.lm2#L98952)

  **Форма вызова [`pdfioContentSetStrokeColorSpace`](../../docs/core_catalog/bindings/document.lm2#L98952):**

  ```lm2
  document.pdf\pdfio\pdfioContentSetStrokeColorSpace(input_st input_name)
  ```

  **Реализация C:** [pdfio-content.c:1053](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1053)

  Источник: [pdfio-content.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-109) · [LMX adapter: document.lm2:98939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-98939) · [pdfio-content.c:1055](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1055)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_fe6fac3cc55937cb).

  <a id="reading-method-capi_fe6fac3cc55937cb"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioContentStroke`](../../docs/core_catalog/bindings/document.lm2#L99857)

  **Форма вызова [`pdfioContentStroke`](../../docs/core_catalog/bindings/document.lm2#L99857):**

  ```lm2
  document.pdf\pdfio\pdfioContentStroke(input_st)
  ```

  <a id="worked-capi_67d88a5d3f4d66eb"></a>
  **Пример на LMX · `pdfioContentStroke`**

  Сохраним ответ `pdfioContentStroke` и отметим его в счётчике истинных ответов.

  ```lm2
  matches :int 0
  flag :native_bool document.pdf\pdfio\pdfioContentStroke(st)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  **Реализация C:** [pdfio-content.c:1171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-1171)

  Источник: [pdfio-content.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-118) · [LMX adapter: document.lm2:99827](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99827)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_67d88a5d3f4d66eb).

  <a id="reading-method-capi_67d88a5d3f4d66eb"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioDictGetRect`](../../docs/core_catalog/bindings/document.lm2#L98377)

  **Форма вызова [`pdfioDictGetRect`](../../docs/core_catalog/bindings/document.lm2#L98377):**

  ```lm2
  document.pdf\pdfio\pdfioDictGetRect(input_dict input_key input_rect)
  ```

  **Реализация C:** [pdfio-dict.c:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-474)

  Источник: [pdfio.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-169) · [LMX adapter: document.lm2:98368](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-98368) · [pdfio-dict.c:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-474)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_01ea15476b91ddce).

  <a id="reading-method-capi_01ea15476b91ddce"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioDictSetRect`](../../docs/core_catalog/bindings/document.lm2#L98390)

  **Форма вызова [`pdfioDictSetRect`](../../docs/core_catalog/bindings/document.lm2#L98390):**

  ```lm2
  document.pdf\pdfio\pdfioDictSetRect(input_dict input_key input_value)
  ```

  **Реализация C:** [pdfio-dict.c:973](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-973)

  Источник: [pdfio.h:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=ru#line-182) · [LMX adapter: document.lm2:98381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-98381) · [pdfio-dict.c:973](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=ru#line-973)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_6091de99c0c3604e).

  <a id="reading-method-capi_6091de99c0c3604e"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

- [`document.pdf\pdfioPageDictAddColorSpace`](../../docs/core_catalog/bindings/document.lm2#L98315)

  Помощники по словарям страниц...

  **Форма вызова [`pdfioPageDictAddColorSpace`](../../docs/core_catalog/bindings/document.lm2#L98315):**

  ```lm2
  document.pdf\pdfio\pdfioPageDictAddColorSpace(input_dict input_name input_data)
  ```

  **Реализация C:** [pdfio-content.c:2333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-2333)

  Источник: [pdfio-content.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-147) · [LMX adapter: document.lm2:98305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-98305) · [pdfio-content.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-148) · [LMX adapter: document.lm2:98305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-98305)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_0636184d04090281).

  <a id="reading-method-capi_0636184d04090281"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

<a id="purpose-images"></a>
## Изображения

Изображение создают из файла или массива пикселей, связывают с ресурсами страницы и размещают в её координатах. Размеры изображения и размер на странице задаются отдельно.

| Аргументы | Назначение и использование |
| --- | --- |
| `pdf`, `obj`, `page`, `dict`, `st` | Документ, страница, PDF-объект, словарь/массив, поток содержимого или шрифт. Эти объекты создаются в контексте соответствующего документа. |
| `x`, `y`, `display_width`, `display_height`, `width`, `height` | Координаты и размеры в пространстве страницы PDF. Display_width/display_height задают размер размещения изображения отдельно от его пиксельных размеров. |
| `data`, `interpolate`, `len`, `color_data`, `w`, `h`, `width`, `height` | Исходные пиксели с размерами/числом каналов либо файл изображения. Alpha описывает прозрачность, interpolate выбирает интерполяцию при масштабировании. |

- [`document.pdf\pdf_add_image_data`](../../docs/core_catalog/bindings/document.lm2#L97417)

  Добавьте данные изображения в качестве изображения в документ. Данные изображения должны быть в одном из format: JPEG, PNG, PPM  или BMP.

  **Результат:** < 0 в случае неудачи, >= 0 в случае успеха.

  **Форма вызова [`pdf_add_image_data`](../../docs/core_catalog/bindings/document.lm2#L97417):**

  ```lm2
  document.pdf\pdfgen\pdf_add_image_data(input_pdf input_page input_x input_y input_display_width input_display_height input_data input_len)
  ```

  **Реализация C:** [pdfgen.c:2803](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-2803)

  Источник: [pdfgen.h:524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-524) · [LMX adapter: document.lm2:97399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-97399) · [pdfgen.h:537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-537) · [LMX adapter: document.lm2:97399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-97399)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_pdfgen.ru.md#method-capi_36152f0243ee3de4).

  <a id="reading-method-capi_36152f0243ee3de4"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`document.pdf\pdf_add_image_file`](../../docs/core_catalog/bindings/document.lm2#L97509)

  Добавьте файл изображения в качестве изображения в документ. Поддержка format изображений: JPEG, PNG, BMP  и PPM.

  **Результат:** < 0 в случае неудачи, >= 0 в случае успеха.

  **Форма вызова [`pdf_add_image_file`](../../docs/core_catalog/bindings/document.lm2#L97509):**

  ```lm2
  document.pdf\pdfgen\pdf_add_image_file(input_pdf input_page input_x input_y input_display_width input_display_height input_image_filename)
  ```

  **Реализация C:** [pdfgen.c:2829](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-2829)

  Источник: [pdfgen.h:558](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-558) · [LMX adapter: document.lm2:97493](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-97493) · [pdfgen.h:570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-570) · [LMX adapter: document.lm2:97493](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-97493)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_pdfgen.ru.md#method-capi_6f284dd1c94adb4f).

  <a id="reading-method-capi_6f284dd1c94adb4f"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`document.pdf\pdfioContentDrawImage`](../../docs/core_catalog/bindings/document.lm2#L98994)

  **Форма вызова [`pdfioContentDrawImage`](../../docs/core_catalog/bindings/document.lm2#L98994):**

  ```lm2
  document.pdf\pdfio\pdfioContentDrawImage(input_st input_name input_x input_y input_w input_h)
  ```

  **Реализация C:** [pdfio-content.c:545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-545)

  Источник: [pdfio-content.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-74) · [LMX adapter: document.lm2:98982](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-98982) · [pdfio-content.c:551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-551)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_f804db2d77f5232a).

  <a id="reading-method-capi_f804db2d77f5232a"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`document.pdf\pdfioFileCreateImageObjFromData`](../../docs/core_catalog/bindings/document.lm2#L98618)

  **Форма вызова [`pdfioFileCreateImageObjFromData`](../../docs/core_catalog/bindings/document.lm2#L98618):**

  ```lm2
  document.pdf\pdfio\pdfioFileCreateImageObjFromData(input_pdf input_data input_width input_height input_num_colors input_color_data input_alpha input_interpolate)
  ```

  **Реализация C:** [pdfio-content.c:2076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-2076)

  Источник: [pdfio-content.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-139) · [LMX adapter: document.lm2:98602](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-98602) · [pdfio-content.c:2083](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-2083)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_bcd8ecace4475d34).

  <a id="reading-method-capi_bcd8ecace4475d34"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`document.pdf\pdfioFileCreateImageObjFromFile`](../../docs/core_catalog/bindings/document.lm2#L98555)

  **Форма вызова [`pdfioFileCreateImageObjFromFile`](../../docs/core_catalog/bindings/document.lm2#L98555):**

  ```lm2
  document.pdf\pdfio\pdfioFileCreateImageObjFromFile(input_pdf input_filename input_interpolate)
  ```

  **Реализация C:** [pdfio-content.c:2141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-2141)

  Источник: [pdfio-content.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-140) · [LMX adapter: document.lm2:98546](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-98546) · [pdfio-content.c:2143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-2143)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_a680ea7c40fe031f).

  <a id="reading-method-capi_a680ea7c40fe031f"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`document.pdf\pdfioImageGetBytesPerLine`](../../docs/core_catalog/bindings/document.lm2#L99794)

  Помощники object изображения...

  **Форма вызова [`pdfioImageGetBytesPerLine`](../../docs/core_catalog/bindings/document.lm2#L99794):**

  ```lm2
  document.pdf\pdfio\pdfioImageGetBytesPerLine(input_obj)
  ```

  <a id="worked-capi_663a1ea8da87e7af"></a>
  **Пример на LMX · `pdfioImageGetBytesPerLine`**

  Сравним результат `pdfioImageGetBytesPerLine` с порогом 16, включая саму границу.

  ```lm2
  measured :size_t document.pdf\pdfio\pdfioImageGetBytesPerLine(obj)
  atLeast16 :int (measured >= 16)
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  **Реализация C:** [pdfio-content.c:2221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-2221)

  Источник: [pdfio-content.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-142) · [LMX adapter: document.lm2:99788](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99788) · [pdfio-content.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-143) · [LMX adapter: document.lm2:99788](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99788)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_663a1ea8da87e7af).

  <a id="reading-method-capi_663a1ea8da87e7af"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`document.pdf\pdfioImageGetHeight`](../../docs/core_catalog/bindings/document.lm2#L99752)

  **Форма вызова [`pdfioImageGetHeight`](../../docs/core_catalog/bindings/document.lm2#L99752):**

  ```lm2
  document.pdf\pdfio\pdfioImageGetHeight(input_obj)
  ```

  **Реализация C:** [pdfio-content.c:2293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-2293)

  Источник: [pdfio-content.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-144) · [LMX adapter: document.lm2:99747](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99747)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_e08c9a4261551b90).

  <a id="reading-method-capi_e08c9a4261551b90"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`document.pdf\pdfioImageGetWidth`](../../docs/core_catalog/bindings/document.lm2#L99757)

  **Форма вызова [`pdfioImageGetWidth`](../../docs/core_catalog/bindings/document.lm2#L99757):**

  ```lm2
  document.pdf\pdfio\pdfioImageGetWidth(input_obj)
  ```

  **Реализация C:** [pdfio-content.c:2307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-2307)

  Источник: [pdfio-content.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-145) · [LMX adapter: document.lm2:99747](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-99747)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_a8bfb63f2398818a).

  <a id="reading-method-capi_a8bfb63f2398818a"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`document.pdf\pdfioPageDictAddImage`](../../docs/core_catalog/bindings/document.lm2#L98363)

  **Форма вызова [`pdfioPageDictAddImage`](../../docs/core_catalog/bindings/document.lm2#L98363):**

  ```lm2
  document.pdf\pdfio\pdfioPageDictAddImage(input_dict input_name input_obj)
  ```

  **Реализация C:** [pdfio-content.c:2422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-2422)

  Источник: [pdfio-content.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=ru#line-150) · [LMX adapter: document.lm2:98347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-98347) · [pdfio-content.c:2423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=ru#line-2423)

  [Полная справка](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#method-capi_a7de139d690938e1).

  <a id="reading-method-capi_a7de139d690938e1"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

<a id="purpose-links"></a>
## Ссылки, аннотации и навигация

Закладка связывает подпись с местом в документе и может входить в иерархию закладок. Она задаёт навигацию независимо от графического содержимого страницы.

| Аргументы | Назначение и использование |
| --- | --- |
| `pdf`, `page` | Документ, страница, PDF-объект, словарь/массив, поток содержимого или шрифт. Эти объекты создаются в контексте соответствующего документа. |
| `parent`, `name`, `page` | Родительская закладка, её подпись и целевая страница. Parent задаёт место новой записи в дереве навигации. |

- [`document.pdf\pdf_add_bookmark`](../../docs/core_catalog/bindings/document.lm2#L97607)

  Добавить закладку в документ

  **Результат:** < 0 в случае неудачи, новый идентификатор закладки в случае успеха

  **Форма вызова [`pdf_add_bookmark`](../../docs/core_catalog/bindings/document.lm2#L97607):**

  ```lm2
  document.pdf\pdfgen\pdf_add_bookmark(input_pdf input_page input_parent input_name)
  ```

  <a id="worked-capi_03b8acb9845478f8"></a>
  **Пример на LMX · `pdf_add_bookmark`**

  Сверим ответ `pdf_add_bookmark` с контрольным значением `expected` того же типа.

  ```lm2
  int:
      observed := document.pdf\pdfgen\pdf_add_bookmark(pdf page parent name)
      matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация C:** [pdfgen.c:1179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=ru#line-1179)

  Источник: [pdfgen.h:486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-486) · [LMX adapter: document.lm2:97593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-97593) · [pdfgen.h:496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=ru#line-496) · [LMX adapter: document.lm2:97593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-97593)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_pdfgen.ru.md#method-capi_03b8acb9845478f8).

  <a id="reading-method-capi_03b8acb9845478f8"></a>

  [По теме: Как PDF сохраняет layout, text и graphics страницы](../read.html?doc=html/reading/pdf-print.ru.md&lang=ru)

[Все группы операторов](../operators.ru.md)
