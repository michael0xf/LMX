# Потоковое чтение

Потоковое чтение — библиотека libxml2.

[Все группы операторов](../operators.ru.md) · [Документы XML](document-xml.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\xml`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| libxml2 | [Справка](../../docs/core_catalog/bindings/scientific_formats_libxml2.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L96313) | Разбор, создание и изменение XML, поиск XPath и проверка документов. |

<a id="purpose-read"></a>
## Потоковое чтение

TextReader последовательно переходит по узлам XML. После Read проверяют результат, затем читают тип узла, имя, значение и атрибуты; состояние reader определяет доступность этих данных.

### Создание и завершение reader

| Аргументы | Назначение и использование |
| --- | --- |
| `reader`, `doc`, `cur` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `encoding`, `options`, `URL`, `URI`, `filename`, `fd`, `buffer`, `size` | Файл/URI, дескриптор или порция исходных байтов с длиной. Encoding задаёт кодировку, options — режим разбора; terminate завершает push-поток. |
| `ioread`, `ioclose`, `ioctx` | SAX и I/O-обработчики с пользовательским состоянием. Err/warn/serror получают диагностику; ioread/ioclose обслуживают открытый источник. |

- [`document\xml\xmlFreeTextReader`](../../docs/core_catalog/bindings/document.lm2#L108911)

  Deallocate all the resources associated to the reader

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlFreeTextReader(reader := input_reader)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlreader.c:2119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlreader.c#L2119) · [xmlreader.h:129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L129)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_3e7410fff910c914).

- [`document\xml\xmlNewTextReader`](../../docs/core_catalog/bindings/document.lm2#L104006)

  Constructors & Destructor

  **Результат:** the new xmlTextReader or NULL in case of error

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlNewTextReader(input := input_input; URI := input_URI)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlreader.c:1978](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlreader.c#L1978) · [xmlreader.h:119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L119)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_88a339aa081b6267).

- [`document\xml\xmlNewTextReaderFilename`](../../docs/core_catalog/bindings/document.lm2#L96323)

  Create an xmlTextReader structure fed with the resource at `URI`

  **Результат:** the new xmlTextReader or NULL in case of error

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlNewTextReaderFilename(URI := input_URI)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlreader.c:2077](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlreader.c#L2077) · [xmlreader.h:126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L126)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_d6b3f3e2af6285fa).

- [`document\xml\xmlReaderForDoc`](../../docs/core_catalog/bindings/document.lm2#L98436)

  Create an xmltextReader for an XML in-memory document. The parsing flags `options` are a combination of xmlParserOption.

  **Результат:** the new reader or NULL in case of error.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlReaderForDoc(cur := input_cur; URL := input_URL; encoding := input_encoding; options := input_options)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlreader.c:4984](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlreader.c#L4984) · [xmlreader.h:342](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L342)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_e1edad4c3f53f728).

- [`document\xml\xmlReaderForFd`](../../docs/core_catalog/bindings/document.lm2#L99250)

  Create an xmltextReader for an XML from a file descriptor. The parsing flags `options` are a combination of xmlParserOption. NOTE that the file descriptor will not be closed when the reader is closed or reset.

  **Результат:** the new reader or NULL in case of error.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlReaderForFd(fd := input_fd; URL := input_URL; encoding := input_encoding; options := input_options)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlreader.c:5067](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlreader.c#L5067) · [xmlreader.h:357](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L357)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_ef941b6db6acb054).

- [`document\xml\xmlReaderForFile`](../../docs/core_catalog/bindings/document.lm2#L97809)

  parse an XML file from the filesystem or the network. The parsing flags `options` are a combination of xmlParserOption.

  **Результат:** the new reader or NULL in case of error.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlReaderForFile(filename := input_filename; encoding := input_encoding; options := input_options)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlreader.c:5008](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlreader.c#L5008) · [xmlreader.h:347](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L347)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_1ed63a5227a508fd).

- [`document\xml\xmlReaderForIO`](../../docs/core_catalog/bindings/document.lm2#L99126)

  Create an xmltextReader for an XML document from I/O functions and source. The parsing flags `options` are a combination of xmlParserOption.

  **Результат:** the new reader or NULL in case of error.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlReaderForIO(ioread := input_ioread; ioclose := input_ioclose; ioctx := input_ioctx; URL := input_URL; encoding := input_encoding; options := input_options)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlreader.c:5119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlreader.c#L5119) · [xmlreader.h:362](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L362)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_1eba95c338a30ff7).

- [`document\xml\xmlReaderForMemory`](../../docs/core_catalog/bindings/document.lm2#L98121)

  Create an xmltextReader for an XML in-memory document. The parsing flags `options` are a combination of xmlParserOption.

  **Результат:** the new reader or NULL in case of error.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlReaderForMemory(buffer := input_buffer; size := input_size; URL := input_URL; encoding := input_encoding; options := input_options)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlreader.c:5032](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlreader.c#L5032) · [xmlreader.h:351](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L351)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_f54055b488bfc773).

- [`document\xml\xmlReaderNewDoc`](../../docs/core_catalog/bindings/document.lm2#L104632)

  Setup an xmltextReader to parse an XML in-memory document. The parsing flags `options` are a combination of xmlParserOption. This reuses the existing `reader` xmlTextReader.

  **Результат:** 0 in case of success and -1 in case of error

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlReaderNewDoc(reader := input_reader; cur := input_cur; URL := input_URL; encoding := input_encoding; options := input_options)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlreader.c:5204](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlreader.c#L5204) · [xmlreader.h:373](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L373)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_91b908f5d7c1c85b).

- [`document\xml\xmlReaderNewFd`](../../docs/core_catalog/bindings/document.lm2#L104939)

  Setup an xmltextReader to parse an XML from a file descriptor. NOTE that the file descriptor will not be closed when the reader is closed or reset. The parsing flags `options` are a combination of xmlParserOption. This reuses the existing `reader` xmlTextReader.

  **Результат:** 0 in case of success and -1 in case of error

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlReaderNewFd(reader := input_reader; fd := input_fd; URL := input_URL; encoding := input_encoding; options := input_options)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlreader.c:5320](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlreader.c#L5320) · [xmlreader.h:391](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L391)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_d0201093a53c5f44).

- [`document\xml\xmlReaderNewFile`](../../docs/core_catalog/bindings/document.lm2#L104752)

  parse an XML file from the filesystem or the network. The parsing flags `options` are a combination of xmlParserOption. This reuses the existing `reader` xmlTextReader.

  **Результат:** 0 in case of success and -1 in case of error

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlReaderNewFile(reader := input_reader; filename := input_filename; encoding := input_encoding; options := input_options)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlreader.c:5233](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlreader.c#L5233) · [xmlreader.h:379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L379)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_49410affdd6818b8).

- [`document\xml\xmlReaderNewIO`](../../docs/core_catalog/bindings/document.lm2#L104833)

  Setup an xmltextReader to parse an XML document from I/O functions and source. The parsing flags `options` are a combination of xmlParserOption. This reuses the existing `reader` xmlTextReader.

  **Результат:** 0 in case of success and -1 in case of error

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlReaderNewIO(reader := input_reader; ioread := input_ioread; ioclose := input_ioclose; ioctx := input_ioctx; URL := input_URL; encoding := input_encoding; options := input_options)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlreader.c:5367](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlreader.c#L5367) · [xmlreader.h:397](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L397)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_3fe82867db76ea13).

- [`document\xml\xmlReaderNewMemory`](../../docs/core_catalog/bindings/document.lm2#L104687)

  Setup an xmltextReader to parse an XML in-memory document. The parsing flags `options` are a combination of xmlParserOption. This reuses the existing `reader` xmlTextReader.

  **Результат:** 0 in case of success and -1 in case of error

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlReaderNewMemory(reader := input_reader; buffer := input_buffer; size := input_size; URL := input_URL; encoding := input_encoding; options := input_options)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlreader.c:5288](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlreader.c#L5288) · [xmlreader.h:384](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L384)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_d846a84176ef24a7).

- [`document\xml\xmlReaderNewWalker`](../../docs/core_catalog/bindings/document.lm2#L104969)

  Setup an xmltextReader to parse a preparsed XML document. This reuses the existing `reader` xmlTextReader.

  **Результат:** 0 in case of success and -1 in case of error

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlReaderNewWalker(reader := input_reader; doc := input_doc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlreader.c:5162](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlreader.c#L5162) · [xmlreader.h:370](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L370)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_323eac7b082151e2).

- [`document\xml\xmlReaderWalker`](../../docs/core_catalog/bindings/document.lm2#L107164)

  New more complete APIs for simpler creation and reuse of readers

  **Результат:** the new reader or NULL in case of error.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlReaderWalker(doc := input_doc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlreader.c:4951](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlreader.c#L4951) · [xmlreader.h:336](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L336)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_3e38bf0039b1bebb).

- [`document\xml\xmlTextReaderClose`](../../docs/core_catalog/bindings/document.lm2#L108618)

  Methods of the XmlTextReader

  **Результат:** 0 or -1 in case of error

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlTextReaderClose(reader := input_reader)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlreader.c:2193](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlreader.c#L2193) · [xmlreader.h:221](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L221)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_5b4c7399e71b84c8).

- [`document\xml\xmlTextReaderSetup`](../../docs/core_catalog/bindings/document.lm2#L104989)

  Setup an XML reader with new options

  **Результат:** 0 in case of success and -1 in case of error.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlTextReaderSetup(reader := input_reader; input := input_input; URL := input_URL; encoding := input_encoding; options := input_options)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlreader.c:4702](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlreader.c#L4702) · [xmlreader.h:132](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L132)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_25f6c03cc375be73).

### Переходы и атрибуты

| Аргументы | Назначение и использование |
| --- | --- |
| `reader` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `name`, `no`, `localName`, `namespaceURI`, `prefix` | Имя или номер атрибута, к которому перемещается reader. LocalName вместе с namespaceURI выбирают имя в пространстве имён. |

- [`document\xml\xmlTextReaderExpand`](../../docs/core_catalog/bindings/document.lm2#L108882)

  Reads the contents of the current node and the full subtree. It then makes the subtree available until the next #xmlTextReaderRead call

  **Результат:** a node pointer valid until the next #xmlTextReaderRead call
  or NULL in case of error.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlTextReaderExpand(reader := input_reader)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlreader.c:1563](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlreader.c#L1563) · [xmlreader.h:292](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L292)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_8d5098df835f79bc).

- [`document\xml\xmlTextReaderGetAttribute`](../../docs/core_catalog/bindings/document.lm2#L104780)

  Provides the value of the attribute with the specified qualified name.

  **Результат:** a string containing the value of the specified attribute, or NULL
  in case of error. The string must be deallocated by the caller.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlTextReaderGetAttribute(reader := input_reader; name := input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlreader.c:2289](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlreader.c#L2289) · [xmlreader.h:230](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L230)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_f806453596c53e4d).

- [`document\xml\xmlTextReaderGetAttributeNo`](../../docs/core_catalog/bindings/document.lm2#L104904)

  Provides the value of the attribute with the specified index relative to the containing element.

  **Результат:** a string containing the value of the specified attribute, or NULL
  in case of error. The string must be deallocated by the caller.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlTextReaderGetAttributeNo(reader := input_reader; no := input_no)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlreader.c:2238](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlreader.c#L2238) · [xmlreader.h:227](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L227)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_a7e85d34830d023b).

- [`document\xml\xmlTextReaderGetAttributeNs`](../../docs/core_catalog/bindings/document.lm2#L104664)

  Provides the value of the specified attribute

  **Результат:** a string containing the value of the specified attribute, or NULL
  in case of error. The string must be deallocated by the caller.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlTextReaderGetAttributeNs(reader := input_reader; localName := input_localName; namespaceURI := input_namespaceURI)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlreader.c:2372](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlreader.c#L2372) · [xmlreader.h:233](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L233)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_c59bf944216391a7).

- [`document\xml\xmlTextReaderLookupNamespace`](../../docs/core_catalog/bindings/document.lm2#L104795)

  Resolves a namespace prefix in the scope of the current element.

  **Результат:** a string containing the namespace URI to which the prefix maps
  or NULL in case of error. The string must be deallocated by the caller.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlTextReaderLookupNamespace(reader := input_reader; prefix := input_prefix)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlreader.c:2471](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlreader.c#L2471) · [xmlreader.h:239](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L239)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_78075006ac214076).

- [`document\xml\xmlTextReaderMoveToAttribute`](../../docs/core_catalog/bindings/document.lm2#L104766)

  Moves the position of the current instance to the attribute with the specified qualified name.

  **Результат:** 1 in case of success, -1 in case of error, 0 if not found

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlTextReaderMoveToAttribute(reader := input_reader; name := input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlreader.c:2548](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlreader.c#L2548) · [xmlreader.h:245](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L245)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_c3dee406c753d98b).

- [`document\xml\xmlTextReaderMoveToAttributeNo`](../../docs/core_catalog/bindings/document.lm2#L104890)

  Moves the position of the current instance to the attribute with the specified index relative to the containing element.

  **Результат:** 1 in case of success, -1 in case of error, 0 if not found

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlTextReaderMoveToAttributeNo(reader := input_reader; no := input_no)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlreader.c:2500](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlreader.c#L2500) · [xmlreader.h:242](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L242)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_a5b7cc2eac63e33d).

- [`document\xml\xmlTextReaderMoveToAttributeNs`](../../docs/core_catalog/bindings/document.lm2#L104648)

  Moves the position of the current instance to the attribute with the specified local name and namespace URI.

  **Результат:** 1 in case of success, -1 in case of error, 0 if not found

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlTextReaderMoveToAttributeNs(reader := input_reader; localName := input_localName; namespaceURI := input_namespaceURI)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlreader.c:2649](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlreader.c#L2649) · [xmlreader.h:248](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L248)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_f8ea340ea34b580e).

- [`document\xml\xmlTextReaderMoveToElement`](../../docs/core_catalog/bindings/document.lm2#L108689)

  Moves the position of the current instance to the node that contains the current Attribute node.

  **Результат:** 1 in case of success, -1 in case of error, 0 if not moved

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlTextReaderMoveToElement(reader := input_reader)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlreader.c:2772](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlreader.c#L2772) · [xmlreader.h:256](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L256)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_d17550dd130dbc28).

- [`document\xml\xmlTextReaderMoveToFirstAttribute`](../../docs/core_catalog/bindings/document.lm2#L108696)

  Moves the position of the current instance to the first attribute associated with the current node.

  **Результат:** 1 in case of success, -1 in case of error, 0 if not found

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlTextReaderMoveToFirstAttribute(reader := input_reader)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlreader.c:2708](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlreader.c#L2708) · [xmlreader.h:252](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L252)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_fedd7d595765c89a).

- [`document\xml\xmlTextReaderMoveToNextAttribute`](../../docs/core_catalog/bindings/document.lm2#L108703)

  Moves the position of the current instance to the next attribute associated with the current node.

  **Результат:** 1 in case of success, -1 in case of error, 0 if not found

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlTextReaderMoveToNextAttribute(reader := input_reader)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlreader.c:2735](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlreader.c#L2735) · [xmlreader.h:254](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L254)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_8a35d874e6197ce9).

- [`document\xml\xmlTextReaderNext`](../../docs/core_catalog/bindings/document.lm2#L108710)

  Skip to the node following the current one in document order while avoiding the subtree if any.

  **Результат:** 1 if the node was read successfully, 0 if there is no more
  nodes to read, or -1 in case of error

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlTextReaderNext(reader := input_reader)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlreader.c:1584](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlreader.c#L1584) · [xmlreader.h:294](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L294)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_a57d091e77fc9b74).

- [`document\xml\xmlTextReaderNextSibling`](../../docs/core_catalog/bindings/document.lm2#L108718)

  Skip to the node following the current one in document order while avoiding the subtree if any. Currently implemented only for Readers built on a document

  **Результат:** 1 if the node was read successfully, 0 if there is no more
  nodes to read, or -1 in case of error

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlTextReaderNextSibling(reader := input_reader)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlreader.c:1940](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlreader.c#L1940) · [xmlreader.h:296](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L296)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_09fc17550b104249).

- [`document\xml\xmlTextReaderPreserve`](../../docs/core_catalog/bindings/document.lm2#L108890)

  This tells the XML Reader to preserve the current node. The caller must also use #xmlTextReaderCurrentDoc to keep an handle on the resulting document once parsing has finished

  **Результат:** the xmlNode or NULL in case of error.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlTextReaderPreserve(reader := input_reader)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlreader.c:3805](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlreader.c#L3805) · [xmlreader.h:282](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L282)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_956c28d9fc1e1f6b).

- [`document\xml\xmlTextReaderRead`](../../docs/core_catalog/bindings/document.lm2#L108749)

  Iterators

  **Результат:** 1 if the node was read successfully, 0 if there is no more
  nodes to read, or -1 in case of error

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlTextReaderRead(reader := input_reader)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlreader.c:1191](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlreader.c#L1191) · [xmlreader.h:141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L141)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_76f684a29495d9ba).

### Сведения о текущем узле

| Аргументы | Назначение и использование |
| --- | --- |
| `reader`, `schema` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `f`, `arg`, `prop`, `locator`, `schema`, `value`, `loader`, `data` | Свойство reader и его значение, схема проверки или обработчик ошибок/загрузки с состоянием. Locator описывает место текущего сообщения. |

- [`document\xml\xmlTextReaderAttributeCount`](../../docs/core_catalog/bindings/document.lm2#L108611)

  Attributes of the node

  **Результат:** 0 i no attributes, -1 in case of error or the attribute count

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlTextReaderAttributeCount(reader := input_reader)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlreader.c:2876](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlreader.c#L2876) · [xmlreader.h:160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L160)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_82baaa171b91d3cb).

- [`document\xml\xmlTextReaderBaseUri`](../../docs/core_catalog/bindings/document.lm2#L108783)

  use the Const version of the routine for better performance and simpler code

  **Результат:** the base URI or NULL if not available,
  if non NULL it need to be freed by the caller.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlTextReaderBaseUri(reader := input_reader)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlreader.c:3318](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlreader.c#L3318) · [xmlreader.h:202](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L202)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_837f6c2b80dcbe10).

- [`document\xml\xmlTextReaderByteConsumed`](../../docs/core_catalog/bindings/document.lm2#L108600)

  Index lookup

  **Результат:** the index in bytes from the beginning of the entity or -1
  in case the index could not be computed.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlTextReaderByteConsumed(reader := input_reader)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlreader.c:4923](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlreader.c#L4923) · [xmlreader.h:330](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L330)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_3ffd9df273cde2d5).

- [`document\xml\xmlTextReaderConstBaseUri`](../../docs/core_catalog/bindings/document.lm2#L108521)

  The base URI of the node.

  **Результат:** the base URI or NULL if not available, the string
  will be deallocated with the reader

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlTextReaderConstBaseUri(reader := input_reader)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlreader.c:3339](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlreader.c#L3339) · [xmlreader.h:185](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L185)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_4db3d1452160de76).

- [`document\xml\xmlTextReaderConstEncoding`](../../docs/core_catalog/bindings/document.lm2#L108529)

  Determine the encoding of the document being read.

  **Результат:** a string containing the encoding of the document or NULL in
  case of error.  The string is deallocated with the reader.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlTextReaderConstEncoding(reader := input_reader)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlreader.c:2848](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlreader.c#L2848) · [xmlreader.h:260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L260)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_f59c547045ff0ba7).

- [`document\xml\xmlTextReaderConstLocalName`](../../docs/core_catalog/bindings/document.lm2#L108536)

  The local name of the node.

  **Результат:** the local name or NULL if not available, the
  string will be deallocated with the reader.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlTextReaderConstLocalName(reader := input_reader)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlreader.c:3043](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlreader.c#L3043) · [xmlreader.h:187](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L187)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_994cd36cb74a47bb).

- [`document\xml\xmlTextReaderConstName`](../../docs/core_catalog/bindings/document.lm2#L108543)

  The qualified name of the node, equal to Prefix :LocalName.

  **Результат:** the local name or NULL if not available, the string is
  deallocated with the reader.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlTextReaderConstName(reader := input_reader)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlreader.c:3143](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlreader.c#L3143) · [xmlreader.h:189](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L189)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_45adf1f1e737b460).

- [`document\xml\xmlTextReaderConstNamespaceUri`](../../docs/core_catalog/bindings/document.lm2#L108550)

  The URI defining the namespace associated with the node.

  **Результат:** the namespace URI or NULL if not available, the string
  will be deallocated with the reader

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlTextReaderConstNamespaceUri(reader := input_reader)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlreader.c:3292](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlreader.c#L3292) · [xmlreader.h:191](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L191)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_8c42bb590d20cfa9).

- [`document\xml\xmlTextReaderConstPrefix`](../../docs/core_catalog/bindings/document.lm2#L108557)

  A shorthand reference to the namespace associated with the node.

  **Результат:** the prefix or NULL if not available, the string is deallocated
  with the reader.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlTextReaderConstPrefix(reader := input_reader)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlreader.c:3236](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlreader.c#L3236) · [xmlreader.h:193](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L193)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_2e019f36413dc046).

- [`document\xml\xmlTextReaderConstString`](../../docs/core_catalog/bindings/document.lm2#L104808)

  Get an interned string from the reader, allows for example to speedup string name comparisons

  **Результат:** an interned copy of the string or NULL in case of error. The
  string will be deallocated with the reader.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlTextReaderConstString(reader := input_reader; str := input_str)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlreader.c:3617](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlreader.c#L3617) · [xmlreader.h:197](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L197)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_5a1b72a1edb8ee1d).

- [`document\xml\xmlTextReaderConstValue`](../../docs/core_catalog/bindings/document.lm2#L108564)

  Provides the text value of the node if present

  **Результат:** the string or NULL if not available. The result will be
  deallocated on the next Read() operation.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlTextReaderConstValue(reader := input_reader)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlreader.c:3490](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlreader.c#L3490) · [xmlreader.h:200](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L200)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_082d391cad7c52a8).

- [`document\xml\xmlTextReaderConstXmlLang`](../../docs/core_catalog/bindings/document.lm2#L108571)

  The xml:lang scope within which the node resides.

  **Результат:** the xml:lang value or NULL if none exists.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlTextReaderConstXmlLang(reader := input_reader)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlreader.c:3594](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlreader.c#L3594) · [xmlreader.h:195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_e72b8bbfa85e69c8).

- [`document\xml\xmlTextReaderConstXmlVersion`](../../docs/core_catalog/bindings/document.lm2#L108579)

  Determine the XML version of the document being read.

  **Результат:** a string containing the XML version of the document or NULL
  in case of error.  The string is deallocated with the reader.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlTextReaderConstXmlVersion(reader := input_reader)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlreader.c:4397](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlreader.c#L4397) · [xmlreader.h:325](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L325)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_b17ff4cc93ae8d7e).

- [`document\xml\xmlTextReaderCurrentDoc`](../../docs/core_catalog/bindings/document.lm2#L108862)

  Hacking interface allowing to get the xmlDoc corresponding to the current document being accessed by the xmlTextReader. NOTE: as a result of this call, the reader will not destroy the associated XML document and calling #xmlFreeDoc on the result is needed once the reader parsing has finished.

  **Результат:** the xmlDoc or NULL in case of error.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlTextReaderCurrentDoc(reader := input_reader)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlreader.c:3886](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlreader.c#L3886) · [xmlreader.h:290](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L290)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_821bbd98714ba217).

- [`document\xml\xmlTextReaderCurrentNode`](../../docs/core_catalog/bindings/document.lm2#L108874)

  Hacking interface allowing to get the xmlNode corresponding to the current node being accessed by the xmlTextReader. This is dangerous because the underlying node may be destroyed on the next Reads.

  **Результат:** the xmlNode or NULL in case of error.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlTextReaderCurrentNode(reader := input_reader)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlreader.c:3787](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlreader.c#L3787) · [xmlreader.h:273](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L273)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_65dab8a5b2b43da6).

- [`document\xml\xmlTextReaderDepth`](../../docs/core_catalog/bindings/document.lm2#L108625)

  The depth of the node in the tree.

  **Результат:** the depth or -1 in case of error

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlTextReaderDepth(reader := input_reader)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlreader.c:3364](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlreader.c#L3364) · [xmlreader.h:166](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L166)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_e302e81f89f6002b).

- [`document\xml\xmlTextReaderGetErrorHandler`](../../docs/core_catalog/bindings/document.lm2#L105069)

  Retrieve the error callback function and user argument.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlTextReaderGetErrorHandler(reader := input_reader; f := input_f; arg := input_arg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlreader.c:4634](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlreader.c#L4634) · [xmlreader.h:434](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L434)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_c0644a8d8e81f2ab).

- [`document\xml\xmlTextReaderGetLastError`](../../docs/core_catalog/bindings/document.lm2#L108589)

  **Результат:** the last error.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlTextReaderGetLastError(reader := input_reader)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlreader.c:4909](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlreader.c#L4909) · [xmlreader.h:139](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L139)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_48fbfb3da009c150).

- [`document\xml\xmlTextReaderGetParserColumnNumber`](../../docs/core_catalog/bindings/document.lm2#L108632)

  Provide the column number of the current parsing point.

  **Результат:** an int or 0 if not available

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlTextReaderGetParserColumnNumber(reader := input_reader)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlreader.c:3771](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlreader.c#L3771) · [xmlreader.h:279](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L279)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_3ff9cf5db2a82465).

- [`document\xml\xmlTextReaderGetParserLineNumber`](../../docs/core_catalog/bindings/document.lm2#L108639)

  Provide the line number of the current parsing point.

  **Результат:** an int or 0 if not available

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlTextReaderGetParserLineNumber(reader := input_reader)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlreader.c:3755](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlreader.c#L3755) · [xmlreader.h:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L276)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_794e953ea96b69f6).

- [`document\xml\xmlTextReaderGetParserProp`](../../docs/core_catalog/bindings/document.lm2#L104917)

  Read the parser internal property.

  **Результат:** the value, usually 0 or 1, or -1 in case of error.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlTextReaderGetParserProp(reader := input_reader; prop := input_prop)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlreader.c:3721](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlreader.c#L3721) · [xmlreader.h:270](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L270)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_b5543c380826aa8f).

- [`document\xml\xmlTextReaderGetRemainder`](../../docs/core_catalog/bindings/document.lm2#L108902)

  Method to get the remainder of the buffered XML. this method stops the parser, set its state to End Of File and return the input stream with what is left that the parser did not use.

  **Результат:** the xmlParserInputBuffer attached to the XML or NULL
  in case of error.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlTextReaderGetRemainder(reader := input_reader)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlreader.c:2422](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlreader.c#L2422) · [xmlreader.h:237](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L237)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_5fc02e5a5525c223).

- [`document\xml\xmlTextReaderHasAttributes`](../../docs/core_catalog/bindings/document.lm2#L108646)

  Whether the node has attributes.

  **Результат:** 1 if true, 0 if false, and -1 in case or error

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlTextReaderHasAttributes(reader := input_reader)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlreader.c:3386](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlreader.c#L3386) · [xmlreader.h:168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L168)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_8b5dcb7ddcf25e4e).

- [`document\xml\xmlTextReaderHasValue`](../../docs/core_catalog/bindings/document.lm2#L108653)

  Whether the node can have a text value.

  **Результат:** 1 if true, 0 if false, and -1 in case or error

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlTextReaderHasValue(reader := input_reader)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlreader.c:3411](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlreader.c#L3411) · [xmlreader.h:170](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L170)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_572ba5c51965c5b1).

- [`document\xml\xmlTextReaderIsDefault`](../../docs/core_catalog/bindings/document.lm2#L108660)

  Whether an Attribute node was generated from the default value defined in the DTD or schema.

  **Результат:** 0 if not defaulted, 1 if defaulted, and -1 in case of error

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlTextReaderIsDefault(reader := input_reader)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlreader.c:3550](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlreader.c#L3550) · [xmlreader.h:172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L172)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_1965fbfe2a70fe7a).

- [`document\xml\xmlTextReaderIsEmptyElement`](../../docs/core_catalog/bindings/document.lm2#L108667)

  Check if the current node is empty

  **Результат:** 1 if empty, 0 if not and -1 in case of error

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlTextReaderIsEmptyElement(reader := input_reader)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlreader.c:2987](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlreader.c#L2987) · [xmlreader.h:174](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L174)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_b6de7d4d9ccede08).

- [`document\xml\xmlTextReaderIsNamespaceDecl`](../../docs/core_catalog/bindings/document.lm2#L108675)

  Determine whether the current node is a namespace declaration rather than a regular attribute.

  **Результат:** 1 if the current node is a namespace declaration, 0 if it
  is a regular attribute or other type of node, or -1 in case of
  error.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlTextReaderIsNamespaceDecl(reader := input_reader)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlreader.c:4370](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlreader.c#L4370) · [xmlreader.h:182](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L182)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_188048b0ab2ac138).

- [`document\xml\xmlTextReaderLocalName`](../../docs/core_catalog/bindings/document.lm2#L108790)

  The local name of the node.

  **Результат:** the local name or NULL if not available,
  if non NULL it need to be freed by the caller.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlTextReaderLocalName(reader := input_reader)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlreader.c:3014](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlreader.c#L3014) · [xmlreader.h:209](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L209)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_37d3c9043bfd6690).

- [`document\xml\xmlTextReaderLocatorBaseURI`](../../docs/core_catalog/bindings/document.lm2#L97465)

  Obtain the base URI for the given locator.

  **Результат:** the base URI or NULL in case of error,
  if non NULL it need to be freed by the caller.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlTextReaderLocatorBaseURI(locator := input_locator)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlreader.c:4485](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlreader.c#L4485) · [xmlreader.h:424](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L424)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_e4ac6bd162875751).

- [`document\xml\xmlTextReaderLocatorLineNumber`](../../docs/core_catalog/bindings/document.lm2#L97454)

  Obtain the line number for the given locator.

  **Результат:** the line number or -1 in case of error.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlTextReaderLocatorLineNumber(locator := input_locator)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlreader.c:4451](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlreader.c#L4451) · [xmlreader.h:422](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L422)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_c94ac256363115f9).

- [`document\xml\xmlTextReaderName`](../../docs/core_catalog/bindings/document.lm2#L108797)

  The qualified name of the node, equal to Prefix :LocalName.

  **Результат:** the local name or NULL if not available,
  if non NULL it need to be freed by the caller.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlTextReaderName(reader := input_reader)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlreader.c:3072](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlreader.c#L3072) · [xmlreader.h:211](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L211)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_71e15eb09d5d0c29).

- [`document\xml\xmlTextReaderNamespaceUri`](../../docs/core_catalog/bindings/document.lm2#L108804)

  The URI defining the namespace associated with the node.

  **Результат:** the namespace URI or NULL if not available,
  if non NULL it need to be freed by the caller.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlTextReaderNamespaceUri(reader := input_reader)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlreader.c:3266](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlreader.c#L3266) · [xmlreader.h:213](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L213)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_f0b199f66e47e221).

- [`document\xml\xmlTextReaderNodeType`](../../docs/core_catalog/bindings/document.lm2#L108726)

  Get the node type of the current node Reference: http://www.gnu.org/software/dotgnu/pnetlib-doc/System/Xml/XmlNodeType.html

  **Результат:** the xmlReaderTypes of the current node or -1 in case of error

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlTextReaderNodeType(reader := input_reader)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlreader.c:2918](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlreader.c#L2918) · [xmlreader.h:176](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L176)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_cc9dbacb0efd79aa).

- [`document\xml\xmlTextReaderNormalization`](../../docs/core_catalog/bindings/document.lm2#L108735)

  The value indicating whether to normalize white space and attribute values. Since attribute value and end of line normalizations are a MUST in the XML specification only the value true is accepted. The broken behaviour of accepting out of range character entities like &\#0; is of course not supported either.

  **Результат:** 1 or -1 in case of error.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlTextReaderNormalization(reader := input_reader)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlreader.c:3633](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlreader.c#L3633) · [xmlreader.h:258](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L258)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_d4c9bffb62e94c23).

- [`document\xml\xmlTextReaderPrefix`](../../docs/core_catalog/bindings/document.lm2#L108811)

  A shorthand reference to the namespace associated with the node.

  **Результат:** the prefix or NULL if not available,
  if non NULL it need to be freed by the caller.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlTextReaderPrefix(reader := input_reader)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlreader.c:3206](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlreader.c#L3206) · [xmlreader.h:215](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L215)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_e785c28f5a1a4a7e).

- [`document\xml\xmlTextReaderQuoteChar`](../../docs/core_catalog/bindings/document.lm2#L108742)

  The quotation mark character used to enclose the value of an attribute.

  **Результат:** " or ' and -1 in case of error

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlTextReaderQuoteChar(reader := input_reader)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlreader.c:3564](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlreader.c#L3564) · [xmlreader.h:178](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L178)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_36dbeadc5fde4f1b).

- [`document\xml\xmlTextReaderReadAttributeValue`](../../docs/core_catalog/bindings/document.lm2#L108757)

  Parses an attribute value into one or more Text and EntityReference nodes.

  **Результат:** 1 in case of success, 0 if the reader was not positioned on an
  attribute node or all the attribute values have been read, or -1
  in case of error.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlTextReaderReadAttributeValue(reader := input_reader)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlreader.c:2794](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlreader.c#L2794) · [xmlreader.h:158](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L158)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_d888c7f193acd9ed).

- [`document\xml\xmlTextReaderReadInnerXml`](../../docs/core_catalog/bindings/document.lm2#L108819)

  Reads the contents of the current node, including child nodes and markup.

  **Результат:** a string containing the XML content, or NULL if the current node
  is neither an element nor attribute, or has no child nodes. The
  string must be deallocated by the caller.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlTextReaderReadInnerXml(reader := input_reader)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlreader.c:1647](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlreader.c#L1647) · [xmlreader.h:149](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L149)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_d81186ad51696860).

- [`document\xml\xmlTextReaderReadOuterXml`](../../docs/core_catalog/bindings/document.lm2#L108827)

  Reads the contents of the current node, including child nodes and markup.

  **Результат:** a string containing the node and any XML content, or NULL if the
  current node cannot be serialized. The string must be deallocated
  by the caller.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlTextReaderReadOuterXml(reader := input_reader)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlreader.c:1686](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlreader.c#L1686) · [xmlreader.h:152](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L152)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_ea802f0ff28c124a).

- [`document\xml\xmlTextReaderReadState`](../../docs/core_catalog/bindings/document.lm2#L108764)

  Gets the read state of the reader.

  **Результат:** the state value, or -1 in case of error

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlTextReaderReadState(reader := input_reader)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlreader.c:1550](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlreader.c#L1550) · [xmlreader.h:180](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L180)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_4ff90bad5fc2b34c).

- [`document\xml\xmlTextReaderReadString`](../../docs/core_catalog/bindings/document.lm2#L108835)

  Reads the contents of an element or a text node as a string.

  **Результат:** a string containing the contents of the non-empty Element or
  Text node (including CDATA sections), or NULL if the reader
  is positioned on any other type of node.
  The string must be deallocated by the caller.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlTextReaderReadString(reader := input_reader)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlreader.c:1725](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlreader.c#L1725) · [xmlreader.h:156](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L156)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_29660bdde63088d2).

- [`document\xml\xmlTextReaderRelaxNGSetSchema`](../../docs/core_catalog/bindings/document.lm2#L105005)

  Use RelaxNG to validate the document as it is processed. Activation is only possible before the first Read(). if `schema` is NULL, then RelaxNG validation is deactivated. The `schema` should not be freed until the reader is deallocated or its use has been deactivated.

  **Результат:** 0 in case the RelaxNG validation could be (de)activated and
  -1 in case of error.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlTextReaderRelaxNGSetSchema(reader := input_reader; schema := input_schema)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlreader.c:3910](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlreader.c#L3910) · [xmlreader.h:309](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L309)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_bff3d6b4f7118ab4).

- [`document\xml\xmlTextReaderSetErrorHandler`](../../docs/core_catalog/bindings/document.lm2#L104875)

  Register a callback function that will be called on error and warnings.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlTextReaderSetErrorHandler(reader := input_reader; f := input_f; arg := input_arg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlreader.c:4520](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlreader.c#L4520) · [xmlreader.h:426](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L426)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_2dc5796d4ff40c7f).

- [`document\xml\xmlTextReaderSetMaxAmplification`](../../docs/core_catalog/bindings/document.lm2#L105081)

  Set the maximum amplification factor. See #xmlCtxtSetMaxAmplification.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlTextReaderSetMaxAmplification(reader := input_reader; maxAmpl := input_maxAmpl)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlreader.c:4895](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlreader.c#L4895) · [xmlreader.h:136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L136)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_4c8caf40f02c4320).

- [`document\xml\xmlTextReaderSetParserProp`](../../docs/core_catalog/bindings/document.lm2#L104955)

  Extensions

  **Результат:** 0 if the call was successful, or -1 in case of error

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlTextReaderSetParserProp(reader := input_reader; prop := input_prop; value := input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlreader.c:3656](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlreader.c#L3656) · [xmlreader.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L262)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_c638187005cafcf2).

- [`document\xml\xmlTextReaderSetResourceLoader`](../../docs/core_catalog/bindings/document.lm2#L104847)

  Register a callback function that will be called to load external resources like entities.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlTextReaderSetResourceLoader(reader := input_reader; loader := input_loader; data := input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlreader.c:4651](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlreader.c#L4651) · [xmlreader.h:439](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L439)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_f7043ddb08c55413).

- [`document\xml\xmlTextReaderSetSchema`](../../docs/core_catalog/bindings/document.lm2#L105038)

  Use XSD Schema to validate the document as it is processed. Activation is only possible before the first Read(). if `schema` is NULL, then Schema validation is deactivated. The `schema` should not be freed until the reader is deallocated or its use has been deactivated.

  **Результат:** 0 in case the Schema validation could be (de)activated and
  -1 in case of error.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlTextReaderSetSchema(reader := input_reader; schema := input_schema)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlreader.c:4017](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlreader.c#L4017) · [xmlreader.h:321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L321)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_8dde85702bae6b2a).

- [`document\xml\xmlTextReaderSetStructuredErrorHandler`](../../docs/core_catalog/bindings/document.lm2#L104861)

  xmlTextReaderSetStructuredErrorHandler:

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlTextReaderSetStructuredErrorHandler(reader := input_reader; f := input_f; arg := input_arg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlreader.c:4577](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlreader.c#L4577) · [xmlreader.h:430](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L430)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_7d6bddeb4191631c).

- [`document\xml\xmlTextReaderStandalone`](../../docs/core_catalog/bindings/document.lm2#L108772)

  Determine the standalone status of the document being read.

  **Результат:** 1 if the document was declared to be standalone, 0 if it
  was declared to be not standalone, or -1 if the document did not
  specify its standalone status or in case of error.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlTextReaderStandalone(reader := input_reader)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlreader.c:4422](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlreader.c#L4422) · [xmlreader.h:327](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L327)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_60159fb48fbc0958).

- [`document\xml\xmlTextReaderValue`](../../docs/core_catalog/bindings/document.lm2#L108842)

  Provides the text value of the node if present

  **Результат:** the string or NULL if not available. The result must be deallocated
  with #xmlFree

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlTextReaderValue(reader := input_reader)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlreader.c:3443](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlreader.c#L3443) · [xmlreader.h:219](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L219)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_86c412253caaab7b).

- [`document\xml\xmlTextReaderXmlLang`](../../docs/core_catalog/bindings/document.lm2#L108849)

  The xml:lang scope within which the node resides.

  **Результат:** the xml:lang value or NULL if none exists.,
  if non NULL it need to be freed by the caller.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlTextReaderXmlLang(reader := input_reader)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlreader.c:3578](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlreader.c#L3578) · [xmlreader.h:217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L217)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_0a51de87459e8fac).

[Все группы операторов](../operators.ru.md) · [Документы XML](document-xml.ru.md)
