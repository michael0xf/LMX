# Потоковое чтение

Потоковое чтение — библиотека libxml2.

[Все группы операторов](../operators.ru.md) · [Документы XML](document-xml.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\xml`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| libxml2 | [Справка](../../docs/core_catalog/bindings/scientific_formats_libxml2.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L107358) | Разбор, создание и изменение XML, поиск XPath и проверка документов. |

<a id="purpose-read"></a>
## Потоковое чтение

TextReader последовательно переходит по узлам XML. После Read проверяют результат, затем читают тип узла, имя, значение и атрибуты; состояние reader определяет доступность этих данных.

### Создание и завершение reader

| Аргументы | Назначение и использование |
| --- | --- |
| `reader`, `doc`, `cur` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `encoding`, `options`, `URL`, `URI`, `filename`, `fd`, `buffer`, `size` | Файл/URI, дескриптор или порция исходных байтов с длиной. Encoding задаёт кодировку, options — режим разбора; terminate завершает push-поток. |
| `ioread`, `ioclose`, `ioctx` | SAX и I/O-обработчики с пользовательским состоянием. Err/warn/serror получают диагностику; ioread/ioclose обслуживают открытый источник. |

- [`document\xml\xmlFreeTextReader`](../../docs/core_catalog/bindings/document.lm2#L120080)

  Освободите все ресурсы, связанные с устройством чтения.

  **Форма вызова [`xmlFreeTextReader`](../../docs/core_catalog/bindings/document.lm2#L120080):**

  ```lm2
  document\xml\libxml2\xmlFreeTextReader(input_reader)
  ```

  **Реализация C:** [xmlreader.c:2125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-2125)

  Источник: [xmlreader.c:2119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-2119) · [xmlreader.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=ru#line-129) · [Адаптер LMX: document.lm2:120075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-120075)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_3e7410fff910c914).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNewTextReader`](../../docs/core_catalog/bindings/document.lm2#L114393)

  Конструкторы и деструктор

  **Результат:** новый xmlTextReader или NULL в случае ошибки

  **Форма вызова [`xmlNewTextReader`](../../docs/core_catalog/bindings/document.lm2#L114393):**

  ```lm2
  document\xml\libxml2\xmlNewTextReader(input_input input_URI)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Создайте structure xmlTextReader, наполненную `input`.

  </details>

  **Реализация C:** [xmlreader.c:1986](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-1986)

  Источник: [xmlreader.c:1978](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-1978) · [xmlreader.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=ru#line-119) · [Адаптер LMX: document.lm2:114384](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-114384)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_88a339aa081b6267).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNewTextReaderFilename`](../../docs/core_catalog/bindings/document.lm2#L107848)

  Создайте structure xmlTextReader с ресурсом по адресу `URI`.

  **Результат:** новый xmlTextReader или NULL в случае ошибки

  **Форма вызова [`xmlNewTextReaderFilename`](../../docs/core_catalog/bindings/document.lm2#L107848):**

  ```lm2
  document\xml\libxml2\xmlNewTextReaderFilename(input_URI)
  ```

  <a id="worked-capi_d6b3f3e2af6285fa"></a>
  **Пример на LMX · `xmlNewTextReaderFilename`**

  Сохраним адрес, возвращённый `xmlNewTextReaderFilename`, и проверим его перед обращением к данным.

  ```lm2
  @document\xml\libxml2\xmlTextReader: address := document\xml\libxml2\xmlNewTextReaderFilename(URI)
  int: hasAddress := address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация C:** [xmlreader.c:2084](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-2084)

  Источник: [xmlreader.c:2077](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-2077) · [xmlreader.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=ru#line-126) · [Адаптер LMX: document.lm2:107841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-107841)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_d6b3f3e2af6285fa).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlReaderForDoc`](../../docs/core_catalog/bindings/document.lm2#L109884)

  Создайте xmltextReader для документа XML в memory. flag синтаксического анализа `options` представляют собой комбинацию xmlParserOption.

  **Результат:** новый ридер или NULL в случае ошибки.

  **Форма вызова [`xmlReaderForDoc`](../../docs/core_catalog/bindings/document.lm2#L109884):**

  ```lm2
  document\xml\libxml2\xmlReaderForDoc(input_cur input_URL input_encoding input_options)
  ```

  **Реализация C:** [xmlreader.c:4995](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-4995)

  Источник: [xmlreader.c:4984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-4984) · [xmlreader.h:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=ru#line-342) · [Адаптер LMX: document.lm2:109871](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-109871)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_e1edad4c3f53f728).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlReaderForFd`](../../docs/core_catalog/bindings/document.lm2#L109006)

  Создайте xmltextReader для XML из file descriptor. flag синтаксического анализа `options` представляют собой комбинацию xmlParserOption. обратите внимание, что file descriptor не будет закрыт при закрытии или сбросе программы чтения.

  **Результат:** новый ридер или NULL в случае ошибки.

  **Форма вызова [`xmlReaderForFd`](../../docs/core_catalog/bindings/document.lm2#L109006):**

  ```lm2
  document\xml\libxml2\xmlReaderForFd(input_fd input_URL input_encoding input_options)
  ```

  **Реализация C:** [xmlreader.c:5080](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-5080)

  Источник: [xmlreader.c:5067](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-5067) · [xmlreader.h:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=ru#line-357) · [Адаптер LMX: document.lm2:108993](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-108993)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_ef941b6db6acb054).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlReaderForFile`](../../docs/core_catalog/bindings/document.lm2#L108387)

  проанализировать файл XML из файловой системы или сети. flag синтаксического анализа `options` представляют собой комбинацию xmlParserOption.

  **Результат:** новый ридер или NULL в случае ошибки.

  **Форма вызова [`xmlReaderForFile`](../../docs/core_catalog/bindings/document.lm2#L108387):**

  ```lm2
  document\xml\libxml2\xmlReaderForFile(input_filename input_encoding input_options)
  ```

  **Реализация C:** [xmlreader.c:5018](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-5018)

  Источник: [xmlreader.c:5008](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-5008) · [xmlreader.h:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=ru#line-347) · [Адаптер LMX: document.lm2:108376](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-108376)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_1ed63a5227a508fd).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlReaderForIO`](../../docs/core_catalog/bindings/document.lm2#L116668)

  Создайте xmltextReader для документа XML из function ввода-вывода и источника. flag синтаксического анализа `options` представляют собой комбинацию xmlParserOption.

  **Результат:** новый ридер или NULL в случае ошибки.

  **Форма вызова [`xmlReaderForIO`](../../docs/core_catalog/bindings/document.lm2#L116668):**

  ```lm2
  document\xml\libxml2\xmlReaderForIO(input_ioread input_ioclose input_ioctx input_URL input_encoding input_options)
  ```

  **Реализация C:** [xmlreader.c:5132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-5132)

  Источник: [xmlreader.c:5119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-5119) · [xmlreader.h:362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=ru#line-362) · [Адаптер LMX: document.lm2:116651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-116651)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_1eba95c338a30ff7).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlReaderForMemory`](../../docs/core_catalog/bindings/document.lm2#L108635)

  Создайте xmltextReader для документа XML в memory. flag синтаксического анализа `options` представляют собой комбинацию xmlParserOption.

  **Результат:** новый ридер или NULL в случае ошибки.

  **Форма вызова [`xmlReaderForMemory`](../../docs/core_catalog/bindings/document.lm2#L108635):**

  ```lm2
  document\xml\libxml2\xmlReaderForMemory(input_buffer input_size input_URL input_encoding input_options)
  ```

  **Реализация C:** [xmlreader.c:5044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-5044)

  Источник: [xmlreader.c:5032](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-5032) · [xmlreader.h:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=ru#line-351) · [Адаптер LMX: document.lm2:108620](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-108620)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_f54055b488bfc773).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlReaderNewDoc`](../../docs/core_catalog/bindings/document.lm2#L115214)

  Настройте xmltextReader для анализа документа XML в memory. flag синтаксического анализа `options` представляют собой комбинацию xmlParserOption. Это повторно использует существующий `reader` xmlTextReader..

  **Результат:** 0 в случае успеха и -1 в случае ошибки.

  **Форма вызова [`xmlReaderNewDoc`](../../docs/core_catalog/bindings/document.lm2#L115214):**

  ```lm2
  document\xml\libxml2\xmlReaderNewDoc(input_reader input_cur input_URL input_encoding input_options)
  ```

  **Реализация C:** [xmlreader.c:5217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-5217)

  Источник: [xmlreader.c:5204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-5204) · [xmlreader.h:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=ru#line-373) · [Адаптер LMX: document.lm2:115199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-115199)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_91b908f5d7c1c85b).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlReaderNewFd`](../../docs/core_catalog/bindings/document.lm2#L115123)

  Настройте xmltextReader для анализа XML из file descriptor. обратите внимание, что file descriptor не будет закрыт при закрытии или сбросе программы чтения. flag синтаксического анализа `options` представляют собой комбинацию xmlParserOption. Это повторно использует существующий `reader` xmlTextReader..

  **Результат:** 0 в случае успеха и -1 в случае ошибки.

  **Форма вызова [`xmlReaderNewFd`](../../docs/core_catalog/bindings/document.lm2#L115123):**

  ```lm2
  document\xml\libxml2\xmlReaderNewFd(input_reader input_fd input_URL input_encoding input_options)
  ```

  **Реализация C:** [xmlreader.c:5335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-5335)

  Источник: [xmlreader.c:5320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-5320) · [xmlreader.h:391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=ru#line-391) · [Адаптер LMX: document.lm2:115107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-115107)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_d0201093a53c5f44).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlReaderNewFile`](../../docs/core_catalog/bindings/document.lm2#L115038)

  проанализировать файл XML из файловой системы или сети. flag синтаксического анализа `options` представляют собой комбинацию xmlParserOption. Это повторно использует существующий `reader` xmlTextReader..

  **Результат:** 0 в случае успеха и -1 в случае ошибки.

  **Форма вызова [`xmlReaderNewFile`](../../docs/core_catalog/bindings/document.lm2#L115038):**

  ```lm2
  document\xml\libxml2\xmlReaderNewFile(input_reader input_filename input_encoding input_options)
  ```

  **Реализация C:** [xmlreader.c:5245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-5245)

  Источник: [xmlreader.c:5233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-5233) · [xmlreader.h:379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=ru#line-379) · [Адаптер LMX: document.lm2:115025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-115025)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_49410affdd6818b8).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlReaderNewIO`](../../docs/core_catalog/bindings/document.lm2#L115410)

  Настройте xmltextReader для анализа документа XML на основе function ввода-вывода и источника. flag синтаксического анализа `options` представляют собой комбинацию xmlParserOption. Это повторно использует существующий `reader` xmlTextReader..

  **Результат:** 0 в случае успеха и -1 в случае ошибки.

  **Форма вызова [`xmlReaderNewIO`](../../docs/core_catalog/bindings/document.lm2#L115410):**

  ```lm2
  document\xml\libxml2\xmlReaderNewIO(input_reader input_ioread input_ioclose input_ioctx input_URL input_encoding input_options)
  ```

  **Реализация C:** [xmlreader.c:5383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-5383)

  Источник: [xmlreader.c:5367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-5367) · [xmlreader.h:397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=ru#line-397) · [Адаптер LMX: document.lm2:115391](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-115391)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_3fe82867db76ea13).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlReaderNewMemory`](../../docs/core_catalog/bindings/document.lm2#L115060)

  Настройте xmltextReader для анализа документа XML в memory. flag синтаксического анализа `options` представляют собой комбинацию xmlParserOption. Это повторно использует существующий `reader` xmlTextReader..

  **Результат:** 0 в случае успеха и -1 в случае ошибки.

  **Форма вызова [`xmlReaderNewMemory`](../../docs/core_catalog/bindings/document.lm2#L115060):**

  ```lm2
  document\xml\libxml2\xmlReaderNewMemory(input_reader input_buffer input_size input_URL input_encoding input_options)
  ```

  **Реализация C:** [xmlreader.c:5302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-5302)

  Источник: [xmlreader.c:5288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-5288) · [xmlreader.h:384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=ru#line-384) · [Адаптер LMX: document.lm2:115043](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-115043)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_d846a84176ef24a7).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlReaderNewWalker`](../../docs/core_catalog/bindings/document.lm2#L115275)

  Настройте xmltextReader для анализа подготовленного документа XML. Это повторно использует существующий `reader` xmlTextReader..

  **Результат:** 0 в случае успеха и -1 в случае ошибки.

  **Форма вызова [`xmlReaderNewWalker`](../../docs/core_catalog/bindings/document.lm2#L115275):**

  ```lm2
  document\xml\libxml2\xmlReaderNewWalker(input_reader input_doc)
  ```

  **Реализация C:** [xmlreader.c:5171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-5171)

  Источник: [xmlreader.c:5162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-5162) · [xmlreader.h:370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=ru#line-370) · [Адаптер LMX: document.lm2:115266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-115266)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_323eac7b082151e2).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlReaderWalker`](../../docs/core_catalog/bindings/document.lm2#L118339)

  Новые, более полные API-интерфейсы для упрощения создания и повторного использования средств чтения.

  **Результат:** новый ридер или NULL в случае ошибки.

  **Форма вызова [`xmlReaderWalker`](../../docs/core_catalog/bindings/document.lm2#L118339):**

  ```lm2
  document\xml\libxml2\xmlReaderWalker(input_doc)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Создайте xmltextReader для подготовленного документа.

  </details>

  **Реализация C:** [xmlreader.c:4958](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-4958)

  Источник: [xmlreader.c:4951](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-4951) · [xmlreader.h:336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=ru#line-336) · [Адаптер LMX: document.lm2:118332](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-118332)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_3e38bf0039b1bebb).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextReaderClose`](../../docs/core_catalog/bindings/document.lm2#L119697)

  method XmlTextReader

  **Результат:** 0 или -1 в случае ошибки.

  **Форма вызова [`xmlTextReaderClose`](../../docs/core_catalog/bindings/document.lm2#L119697):**

  ```lm2
  document\xml\libxml2\xmlTextReaderClose(input_reader)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Этот method освобождает все ресурсы, выделенные текущим instance, изменяет состояние на «Закрыто» и закрывает все базовые входные данные.

  </details>

  **Реализация C:** [xmlreader.c:2201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-2201)

  Источник: [xmlreader.c:2193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-2193) · [xmlreader.h:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=ru#line-221) · [Адаптер LMX: document.lm2:119683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-119683)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_5b4c7399e71b84c8).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextReaderSetup`](../../docs/core_catalog/bindings/document.lm2#L115294)

  Настройте считыватель XML с новыми опциями

  **Результат:** 0 в случае успеха и -1 в случае ошибки.

  **Форма вызова [`xmlTextReaderSetup`](../../docs/core_catalog/bindings/document.lm2#L115294):**

  ```lm2
  document\xml\libxml2\xmlTextReaderSetup(input_reader input_input input_URL input_encoding input_options)
  ```

  **Реализация C:** [xmlreader.c:4714](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-4714)

  Источник: [xmlreader.c:4702](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-4702) · [xmlreader.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=ru#line-132) · [Адаптер LMX: document.lm2:115280](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-115280)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_25f6c03cc375be73).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

### Переходы и атрибуты

| Аргументы | Назначение и использование |
| --- | --- |
| `reader` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `name`, `no`, `localName`, `namespaceURI`, `prefix` | Имя или номер атрибута, к которому перемещается reader. LocalName вместе с namespaceURI выбирают имя в пространстве имён. |

- [`document\xml\xmlTextReaderExpand`](../../docs/core_catalog/bindings/document.lm2#L120051)

  Считывает содержимое текущего узла и всего поддерева. Затем он делает поддерево доступным до следующего вызова #xmlTextReaderRead.

  **Результат:** pointer узла действителен до следующего вызова #xmlTextReaderRead или NULL в случае ошибки.

  **Форма вызова [`xmlTextReaderExpand`](../../docs/core_catalog/bindings/document.lm2#L120051):**

  ```lm2
  document\xml\libxml2\xmlTextReaderExpand(input_reader)
  ```

  **Реализация C:** [xmlreader.c:1572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-1572)

  Источник: [xmlreader.c:1563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-1563) · [xmlreader.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=ru#line-292) · [Адаптер LMX: document.lm2:120035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-120035)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_8d5098df835f79bc).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextReaderGetAttribute`](../../docs/core_catalog/bindings/document.lm2#L115166)

  Предоставляет значение атрибута с указанным полным именем.

  **Результат:** string, содержащая значение указанного атрибута, или NULL в случае ошибки. string должна быть освобождена вызывающей стороной.

  **Форма вызова [`xmlTextReaderGetAttribute`](../../docs/core_catalog/bindings/document.lm2#L115166):**

  ```lm2
  document\xml\libxml2\xmlTextReaderGetAttribute(input_reader input_name)
  ```

  **Реализация C:** [xmlreader.c:2298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-2298)

  Источник: [xmlreader.c:2289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-2289) · [xmlreader.h:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=ru#line-230) · [Адаптер LMX: document.lm2:115156](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-115156)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_f806453596c53e4d).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextReaderGetAttributeNo`](../../docs/core_catalog/bindings/document.lm2#L115089)

  Предоставляет значение атрибута с указанным index относительно содержащего его элемента.

  **Результат:** string, содержащая значение указанного атрибута, или NULL в случае ошибки. string должна быть освобождена вызывающей стороной.

  **Форма вызова [`xmlTextReaderGetAttributeNo`](../../docs/core_catalog/bindings/document.lm2#L115089):**

  ```lm2
  document\xml\libxml2\xmlTextReaderGetAttributeNo(input_reader input_no)
  ```

  <a id="worked-capi_a7e85d34830d023b"></a>
  **Пример на LMX · `xmlTextReaderGetAttributeNo`**

  Сохраним адрес, возвращённый `xmlTextReaderGetAttributeNo`, и проверим его перед обращением к данным.

  ```lm2
  @document\xml\libxml2\xmlChar: address := document\xml\libxml2\xmlTextReaderGetAttributeNo(reader no)
  int: hasAddress := address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация C:** [xmlreader.c:2248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-2248)

  Источник: [xmlreader.c:2238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-2238) · [xmlreader.h:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=ru#line-227) · [Адаптер LMX: document.lm2:115079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-115079)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_a7e85d34830d023b).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextReaderGetAttributeNs`](../../docs/core_catalog/bindings/document.lm2#L115244)

  Предоставляет значение указанного атрибута

  **Результат:** string, содержащая значение указанного атрибута, или NULL в случае ошибки. string должна быть освобождена вызывающей стороной.

  **Форма вызова [`xmlTextReaderGetAttributeNs`](../../docs/core_catalog/bindings/document.lm2#L115244):**

  ```lm2
  document\xml\libxml2\xmlTextReaderGetAttributeNs(input_reader input_localName input_namespaceURI)
  ```

  **Реализация C:** [xmlreader.c:2382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-2382)

  Источник: [xmlreader.c:2372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-2372) · [xmlreader.h:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=ru#line-233) · [Адаптер LMX: document.lm2:115233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-115233)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_c59bf944216391a7).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextReaderLookupNamespace`](../../docs/core_catalog/bindings/document.lm2#L115181)

  Разрешает префикс namespace в области текущего элемента.

  **Результат:** string, содержащая namespace URI, которому соответствует префикс, или NULL в случае ошибки. string должна быть освобождена вызывающей стороной.

  **Форма вызова [`xmlTextReaderLookupNamespace`](../../docs/core_catalog/bindings/document.lm2#L115181):**

  ```lm2
  document\xml\libxml2\xmlTextReaderLookupNamespace(input_reader input_prefix)
  ```

  **Реализация C:** [xmlreader.c:2481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-2481)

  Источник: [xmlreader.c:2471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-2471) · [xmlreader.h:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=ru#line-239) · [Адаптер LMX: document.lm2:115170](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-115170)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_78075006ac214076).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextReaderMoveToAttribute`](../../docs/core_catalog/bindings/document.lm2#L115152)

  Перемещает позицию текущего instance в атрибут с указанным полным именем.

  **Результат:** 1 в случае успеха, -1 в случае ошибки, 0, если не найден.

  **Форма вызова [`xmlTextReaderMoveToAttribute`](../../docs/core_catalog/bindings/document.lm2#L115152):**

  ```lm2
  document\xml\libxml2\xmlTextReaderMoveToAttribute(input_reader input_name)
  ```

  **Реализация C:** [xmlreader.c:2557](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-2557)

  Источник: [xmlreader.c:2548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-2548) · [xmlreader.h:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=ru#line-245) · [Адаптер LMX: document.lm2:115143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-115143)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_c3dee406c753d98b).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextReaderMoveToAttributeNo`](../../docs/core_catalog/bindings/document.lm2#L115075)

  Перемещает позицию текущего instance в атрибут с указанным index относительно содержащего его элемента.

  **Результат:** 1 в случае успеха, -1 в случае ошибки, 0, если не найден.

  **Форма вызова [`xmlTextReaderMoveToAttributeNo`](../../docs/core_catalog/bindings/document.lm2#L115075):**

  ```lm2
  document\xml\libxml2\xmlTextReaderMoveToAttributeNo(input_reader input_no)
  ```

  **Реализация C:** [xmlreader.c:2510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-2510)

  Источник: [xmlreader.c:2500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-2500) · [xmlreader.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=ru#line-242) · [Адаптер LMX: document.lm2:115065](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-115065)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_a5b7cc2eac63e33d).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextReaderMoveToAttributeNs`](../../docs/core_catalog/bindings/document.lm2#L115229)

  Перемещает позицию текущего instance в атрибут с указанным локальным именем и namespace URI.

  **Результат:** 1 в случае успеха, -1 в случае ошибки, 0, если не найден.

  **Форма вызова [`xmlTextReaderMoveToAttributeNs`](../../docs/core_catalog/bindings/document.lm2#L115229):**

  ```lm2
  document\xml\libxml2\xmlTextReaderMoveToAttributeNs(input_reader input_localName input_namespaceURI)
  ```

  **Реализация C:** [xmlreader.c:2659](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-2659)

  Источник: [xmlreader.c:2649](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-2649) · [xmlreader.h:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=ru#line-248) · [Адаптер LMX: document.lm2:115219](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-115219)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_f8ea340ea34b580e).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextReaderMoveToElement`](../../docs/core_catalog/bindings/document.lm2#L119768)

  Перемещает позицию текущего instance в узел, содержащий текущий узел Атрибута.

  **Результат:** 1 в случае успеха, -1 в случае ошибки, 0, если не перемещено

  **Форма вызова [`xmlTextReaderMoveToElement`](../../docs/core_catalog/bindings/document.lm2#L119768):**

  ```lm2
  document\xml\libxml2\xmlTextReaderMoveToElement(input_reader)
  ```

  **Реализация C:** [xmlreader.c:2780](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-2780)

  Источник: [xmlreader.c:2772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-2772) · [xmlreader.h:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=ru#line-256) · [Адаптер LMX: document.lm2:119683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-119683)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_d17550dd130dbc28).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextReaderMoveToFirstAttribute`](../../docs/core_catalog/bindings/document.lm2#L119775)

  Перемещает позицию текущего instance к первому атрибуту, связанному с текущим узлом.

  **Результат:** 1 в случае успеха, -1 в случае ошибки, 0, если не найден.

  **Форма вызова [`xmlTextReaderMoveToFirstAttribute`](../../docs/core_catalog/bindings/document.lm2#L119775):**

  ```lm2
  document\xml\libxml2\xmlTextReaderMoveToFirstAttribute(input_reader)
  ```

  **Реализация C:** [xmlreader.c:2716](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-2716)

  Источник: [xmlreader.c:2708](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-2708) · [xmlreader.h:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=ru#line-252) · [Адаптер LMX: document.lm2:119683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-119683)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_fedd7d595765c89a).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextReaderMoveToNextAttribute`](../../docs/core_catalog/bindings/document.lm2#L119782)

  Перемещает позицию текущего instance к следующему атрибуту, связанному с текущим узлом.

  **Результат:** 1 в случае успеха, -1 в случае ошибки, 0, если не найден.

  **Форма вызова [`xmlTextReaderMoveToNextAttribute`](../../docs/core_catalog/bindings/document.lm2#L119782):**

  ```lm2
  document\xml\libxml2\xmlTextReaderMoveToNextAttribute(input_reader)
  ```

  **Реализация C:** [xmlreader.c:2743](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-2743)

  Источник: [xmlreader.c:2735](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-2735) · [xmlreader.h:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=ru#line-254) · [Адаптер LMX: document.lm2:119683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-119683)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_8a35d874e6197ce9).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextReaderNext`](../../docs/core_catalog/bindings/document.lm2#L119789)

  Перейдите к узлу, следующему за текущим в порядке документов, избегая при этом поддерева, если таковое имеется.

  **Результат:** 1, если узел был прочитан успешно, 0, если узлов для чтения больше нет, или -1 в случае ошибки.

  **Форма вызова [`xmlTextReaderNext`](../../docs/core_catalog/bindings/document.lm2#L119789):**

  ```lm2
  document\xml\libxml2\xmlTextReaderNext(input_reader)
  ```

  **Реализация C:** [xmlreader.c:1593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-1593)

  Источник: [xmlreader.c:1584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-1584) · [xmlreader.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=ru#line-294) · [Адаптер LMX: document.lm2:119683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-119683)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_a57d091e77fc9b74).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextReaderNextSibling`](../../docs/core_catalog/bindings/document.lm2#L119797)

  Перейдите к узлу, следующему за текущим в порядке документов, избегая при этом поддерева, если таковое имеется. В настоящее время реализовано только для Readers, созданных на основе документа.

  **Результат:** 1, если узел был прочитан успешно, 0, если узлов для чтения больше нет, или -1 в случае ошибки.

  **Форма вызова [`xmlTextReaderNextSibling`](../../docs/core_catalog/bindings/document.lm2#L119797):**

  ```lm2
  document\xml\libxml2\xmlTextReaderNextSibling(input_reader)
  ```

  **Реализация C:** [xmlreader.c:1950](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-1950)

  Источник: [xmlreader.c:1940](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-1940) · [xmlreader.h:296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=ru#line-296) · [Адаптер LMX: document.lm2:119683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-119683)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_09fc17550b104249).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextReaderPreserve`](../../docs/core_catalog/bindings/document.lm2#L120059)

  Это сообщает считывателю XML сохранить текущий узел. Вызывающий также должен использовать #xmlTextReaderCurrentDoc, чтобы сохранить handle результирующего документа после завершения синтаксического анализа.

  **Результат:** xmlNode или NULL в случае ошибки.

  **Форма вызова [`xmlTextReaderPreserve`](../../docs/core_catalog/bindings/document.lm2#L120059):**

  ```lm2
  document\xml\libxml2\xmlTextReaderPreserve(input_reader)
  ```

  **Реализация C:** [xmlreader.c:3814](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-3814)

  Источник: [xmlreader.c:3805](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-3805) · [xmlreader.h:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=ru#line-282) · [Адаптер LMX: document.lm2:120035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-120035)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_956c28d9fc1e1f6b).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextReaderRead`](../../docs/core_catalog/bindings/document.lm2#L119828)

  iterator

  **Результат:** 1, если узел был прочитан успешно, 0, если узлов для чтения больше нет, или -1 в случае ошибки.

  **Форма вызова [`xmlTextReaderRead`](../../docs/core_catalog/bindings/document.lm2#L119828):**

  ```lm2
  document\xml\libxml2\xmlTextReaderRead(input_reader)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Перемещает позицию текущего instance на следующий узел в stream, раскрывая его свойства.

  </details>

  **Реализация C:** [xmlreader.c:1200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-1200)

  Источник: [xmlreader.c:1191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-1191) · [xmlreader.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=ru#line-141) · [Адаптер LMX: document.lm2:119683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-119683)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_76f684a29495d9ba).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

### Сведения о текущем узле

| Аргументы | Назначение и использование |
| --- | --- |
| `reader`, `schema` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `f`, `arg`, `prop`, `locator`, `schema`, `value`, `loader`, `data` | Свойство reader и его значение, схема проверки или обработчик ошибок/загрузки с состоянием. Locator описывает место текущего сообщения. |

- [`document\xml\xmlTextReaderAttributeCount`](../../docs/core_catalog/bindings/document.lm2#L119690)

  Атрибуты узла

  **Результат:** 0 без атрибутов, -1 в случае ошибки или количества атрибутов.

  **Форма вызова [`xmlTextReaderAttributeCount`](../../docs/core_catalog/bindings/document.lm2#L119690):**

  ```lm2
  document\xml\libxml2\xmlTextReaderAttributeCount(input_reader)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Предоставляет количество атрибутов текущего узла.

  </details>

  **Реализация C:** [xmlreader.c:2883](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-2883)

  Источник: [xmlreader.c:2876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-2876) · [xmlreader.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=ru#line-160) · [Адаптер LMX: document.lm2:119683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-119683)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_82baaa171b91d3cb).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextReaderBaseUri`](../../docs/core_catalog/bindings/document.lm2#L119952)

  используйте версию подпрограммы Const для повышения производительности и упрощения кода.

  **Результат:** база URI или NULL, если она недоступна, если нет NULL, она должна быть освобождена вызывающей стороной.

  **Форма вызова [`xmlTextReaderBaseUri`](../../docs/core_catalog/bindings/document.lm2#L119952):**

  ```lm2
  document\xml\libxml2\xmlTextReaderBaseUri(input_reader)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  База URI узла.

  </details>

  **Реализация C:** [xmlreader.c:3326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-3326)

  Источник: [xmlreader.c:3318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-3318) · [xmlreader.h:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=ru#line-202) · [Адаптер LMX: document.lm2:119945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-119945)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_837f6c2b80dcbe10).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: URI](https://ru.wikipedia.org/wiki/URI) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextReaderByteConsumed`](../../docs/core_catalog/bindings/document.lm2#L119862)

  Поиск по index

  **Результат:** index в byte от начала объекта или -1, если index не удалось вычислить.

  **Форма вызова [`xmlTextReaderByteConsumed`](../../docs/core_catalog/bindings/document.lm2#L119862):**

  ```lm2
  document\xml\libxml2\xmlTextReaderByteConsumed(input_reader)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function предоставляет текущий index анализатора, используемого считывателем, относительно начала текущего объекта.
  На самом деле эта function просто оборачивает вызов #xmlByteConsumed для context синтаксического анализатора, связанного с устройством чтения.
  См. #xmlByteConsumed для получения дополнительной информации.

  устарело: возвращаемое значение в основном случайное и бесполезное.
  Он отражает предстоящее чтение parser и никак не связан с текущим узлом.

  </details>

  **Реализация C:** [xmlreader.c:4939](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-4939)

  Источник: [xmlreader.c:4923](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-4923) · [xmlreader.h:330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=ru#line-330) · [Адаптер LMX: document.lm2:119855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-119855)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_3ffd9df273cde2d5).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextReaderConstBaseUri`](../../docs/core_catalog/bindings/document.lm2#L119873)

  База URI узла.

  **Результат:** базовый URI или NULL, если он недоступен, string будет освобождена с помощью средства чтения

  **Форма вызова [`xmlTextReaderConstBaseUri`](../../docs/core_catalog/bindings/document.lm2#L119873):**

  ```lm2
  document\xml\libxml2\xmlTextReaderConstBaseUri(input_reader)
  ```

  **Реализация C:** [xmlreader.c:3347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-3347)

  Источник: [xmlreader.c:3339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-3339) · [xmlreader.h:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=ru#line-185) · [Адаптер LMX: document.lm2:119866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-119866)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_4db3d1452160de76).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: URI](https://ru.wikipedia.org/wiki/URI) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextReaderConstEncoding`](../../docs/core_catalog/bindings/document.lm2#L119881)

  Определить кодировку читаемого документа.

  **Результат:** string, содержащая кодировку документа или NULL в случае ошибки.  string освобождается вместе с устройством чтения.

  **Форма вызова [`xmlTextReaderConstEncoding`](../../docs/core_catalog/bindings/document.lm2#L119881):**

  ```lm2
  document\xml\libxml2\xmlTextReaderConstEncoding(input_reader)
  ```

  **Реализация C:** [xmlreader.c:2856](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-2856)

  Источник: [xmlreader.c:2848](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-2848) · [xmlreader.h:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=ru#line-260) · [Адаптер LMX: document.lm2:119866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-119866)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_f59c547045ff0ba7).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextReaderConstLocalName`](../../docs/core_catalog/bindings/document.lm2#L119888)

  Локальное имя узла.

  **Результат:** локальное имя или NULL, если оно недоступно, string будет освобождена с помощью средства чтения.

  **Форма вызова [`xmlTextReaderConstLocalName`](../../docs/core_catalog/bindings/document.lm2#L119888):**

  ```lm2
  document\xml\libxml2\xmlTextReaderConstLocalName(input_reader)
  ```

  **Реализация C:** [xmlreader.c:3051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-3051)

  Источник: [xmlreader.c:3043](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-3043) · [xmlreader.h:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=ru#line-187) · [Адаптер LMX: document.lm2:119866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-119866)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_994cd36cb74a47bb).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextReaderConstName`](../../docs/core_catalog/bindings/document.lm2#L119895)

  Полное имя узла, равное Prefix :LocalName.

  **Результат:** локальное имя или NULL, если оно недоступно, string освобождается с помощью средства чтения.

  **Форма вызова [`xmlTextReaderConstName`](../../docs/core_catalog/bindings/document.lm2#L119895):**

  ```lm2
  document\xml\libxml2\xmlTextReaderConstName(input_reader)
  ```

  **Реализация C:** [xmlreader.c:3151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-3151)

  Источник: [xmlreader.c:3143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-3143) · [xmlreader.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=ru#line-189) · [Адаптер LMX: document.lm2:119866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-119866)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_45adf1f1e737b460).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextReaderConstNamespaceUri`](../../docs/core_catalog/bindings/document.lm2#L119902)

  URI, определяющий namespace, связанное с узлом.

  **Результат:** namespace URI или NULL, если оно недоступно, string будет освобождена с помощью средства чтения

  **Форма вызова [`xmlTextReaderConstNamespaceUri`](../../docs/core_catalog/bindings/document.lm2#L119902):**

  ```lm2
  document\xml\libxml2\xmlTextReaderConstNamespaceUri(input_reader)
  ```

  **Реализация C:** [xmlreader.c:3300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-3300)

  Источник: [xmlreader.c:3292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-3292) · [xmlreader.h:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=ru#line-191) · [Адаптер LMX: document.lm2:119866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-119866)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_8c42bb590d20cfa9).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: URI](https://ru.wikipedia.org/wiki/URI) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextReaderConstPrefix`](../../docs/core_catalog/bindings/document.lm2#L119909)

  Сокращенная ссылка на namespace, связанное с узлом.

  **Результат:** префикс или NULL, если он недоступен, string освобождается с помощью средства чтения.

  **Форма вызова [`xmlTextReaderConstPrefix`](../../docs/core_catalog/bindings/document.lm2#L119909):**

  ```lm2
  document\xml\libxml2\xmlTextReaderConstPrefix(input_reader)
  ```

  **Реализация C:** [xmlreader.c:3244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-3244)

  Источник: [xmlreader.c:3236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-3236) · [xmlreader.h:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=ru#line-193) · [Адаптер LMX: document.lm2:119866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-119866)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_2e019f36413dc046).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextReaderConstString`](../../docs/core_catalog/bindings/document.lm2#L115194)

  Получить встроенную string из средства чтения, что позволяет, например, ускорить сравнение имен string.

  **Результат:** внутренняя копия string или NULL в случае ошибки. string будет освобождена вместе с устройством чтения.

  **Форма вызова [`xmlTextReaderConstString`](../../docs/core_catalog/bindings/document.lm2#L115194):**

  ```lm2
  document\xml\libxml2\xmlTextReaderConstString(input_reader input_str)
  ```

  **Реализация C:** [xmlreader.c:3627](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-3627)

  Источник: [xmlreader.c:3617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-3617) · [xmlreader.h:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=ru#line-197) · [Адаптер LMX: document.lm2:115185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-115185)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_5a1b72a1edb8ee1d).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextReaderConstValue`](../../docs/core_catalog/bindings/document.lm2#L119916)

  Предоставляет текстовое значение узла, если оно присутствует.

  **Результат:** string или NULL, если она недоступна. Результат будет освобожден при следующей операции Read().

  **Форма вызова [`xmlTextReaderConstValue`](../../docs/core_catalog/bindings/document.lm2#L119916):**

  ```lm2
  document\xml\libxml2\xmlTextReaderConstValue(input_reader)
  ```

  **Реализация C:** [xmlreader.c:3498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-3498)

  Источник: [xmlreader.c:3490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-3490) · [xmlreader.h:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=ru#line-200) · [Адаптер LMX: document.lm2:119866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-119866)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_082d391cad7c52a8).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextReaderConstXmlLang`](../../docs/core_catalog/bindings/document.lm2#L119923)

  Область xml:lang, в которой находится узел.

  **Результат:** значение xml:lang или NULL, если его нет.

  **Форма вызова [`xmlTextReaderConstXmlLang`](../../docs/core_catalog/bindings/document.lm2#L119923):**

  ```lm2
  document\xml\libxml2\xmlTextReaderConstXmlLang(input_reader)
  ```

  **Реализация C:** [xmlreader.c:3601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-3601)

  Источник: [xmlreader.c:3594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-3594) · [xmlreader.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=ru#line-195) · [Адаптер LMX: document.lm2:119866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-119866)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_e72b8bbfa85e69c8).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextReaderConstXmlVersion`](../../docs/core_catalog/bindings/document.lm2#L119931)

  Определите версию XML читаемого документа.

  **Результат:** string, содержащая версию документа XML или NULL в случае ошибки.  string освобождается вместе с устройством чтения.

  **Форма вызова [`xmlTextReaderConstXmlVersion`](../../docs/core_catalog/bindings/document.lm2#L119931):**

  ```lm2
  document\xml\libxml2\xmlTextReaderConstXmlVersion(input_reader)
  ```

  **Реализация C:** [xmlreader.c:4405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-4405)

  Источник: [xmlreader.c:4397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-4397) · [xmlreader.h:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=ru#line-325) · [Адаптер LMX: document.lm2:119866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-119866)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_b17ff4cc93ae8d7e).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextReaderCurrentDoc`](../../docs/core_catalog/bindings/document.lm2#L120031)

  Интерфейс взлома, позволяющий получить xmlDoc, соответствующий текущему документу, к которому обращается xmlTextReader. примечание: в результате этого вызова программа чтения не уничтожит связанный документ XML, и вызов #xmlFreeDoc для результата необходим после завершения анализа программы чтения.

  **Результат:** xmlDoc или NULL в случае ошибки.

  **Форма вызова [`xmlTextReaderCurrentDoc`](../../docs/core_catalog/bindings/document.lm2#L120031):**

  ```lm2
  document\xml\libxml2\xmlTextReaderCurrentDoc(input_reader)
  ```

  **Реализация C:** [xmlreader.c:3897](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-3897)

  Источник: [xmlreader.c:3886](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-3886) · [xmlreader.h:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=ru#line-290) · [Адаптер LMX: document.lm2:120022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-120022)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_821bbd98714ba217).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextReaderCurrentNode`](../../docs/core_catalog/bindings/document.lm2#L120043)

  Интерфейс взлома, позволяющий получить xmlNode, соответствующий текущему узлу, к которому обращается xmlTextReader. Это опасно, поскольку базовый узел может быть уничтожен при следующем чтении.

  **Результат:** xmlNode или NULL в случае ошибки.

  **Форма вызова [`xmlTextReaderCurrentNode`](../../docs/core_catalog/bindings/document.lm2#L120043):**

  ```lm2
  document\xml\libxml2\xmlTextReaderCurrentNode(input_reader)
  ```

  **Реализация C:** [xmlreader.c:3796](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-3796)

  Источник: [xmlreader.c:3787](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-3787) · [xmlreader.h:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=ru#line-273) · [Адаптер LMX: document.lm2:120035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-120035)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_65dab8a5b2b43da6).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextReaderDepth`](../../docs/core_catalog/bindings/document.lm2#L119704)

  Глубина узла в дереве.

  **Результат:** глубина или -1 в случае ошибки

  **Форма вызова [`xmlTextReaderDepth`](../../docs/core_catalog/bindings/document.lm2#L119704):**

  ```lm2
  document\xml\libxml2\xmlTextReaderDepth(input_reader)
  ```

  **Реализация C:** [xmlreader.c:3371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-3371)

  Источник: [xmlreader.c:3364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-3364) · [xmlreader.h:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=ru#line-166) · [Адаптер LMX: document.lm2:119683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-119683)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_e302e81f89f6002b).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextReaderGetErrorHandler`](../../docs/core_catalog/bindings/document.lm2#L115374)

  Получите callback ошибки и пользовательский argument.

  **Форма вызова [`xmlTextReaderGetErrorHandler`](../../docs/core_catalog/bindings/document.lm2#L115374):**

  ```lm2
  document\xml\libxml2\xmlTextReaderGetErrorHandler(input_reader input_f input_arg)
  ```

  **Реализация C:** [xmlreader.c:4642](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-4642)

  Источник: [xmlreader.c:4634](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-4634) · [xmlreader.h:434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=ru#line-434) · [Адаптер LMX: document.lm2:115365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-115365)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_c0644a8d8e81f2ab).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextReaderGetLastError`](../../docs/core_catalog/bindings/document.lm2#L119941)

  **Результат:** последняя ошибка.

  **Форма вызова [`xmlTextReaderGetLastError`](../../docs/core_catalog/bindings/document.lm2#L119941):**

  ```lm2
  document\xml\libxml2\xmlTextReaderGetLastError(input_reader)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  с: 2.13.0

  </details>

  **Реализация C:** [xmlreader.c:4916](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-4916)

  Источник: [xmlreader.c:4909](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-4909) · [xmlreader.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=ru#line-139) · [Адаптер LMX: document.lm2:119935](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-119935)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_48fbfb3da009c150).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextReaderGetParserColumnNumber`](../../docs/core_catalog/bindings/document.lm2#L119711)

  Укажите номер столбца текущей точки синтаксического анализа.

  **Результат:** int или 0, если недоступен.

  **Форма вызова [`xmlTextReaderGetParserColumnNumber`](../../docs/core_catalog/bindings/document.lm2#L119711):**

  ```lm2
  document\xml\libxml2\xmlTextReaderGetParserColumnNumber(input_reader)
  ```

  **Реализация C:** [xmlreader.c:3778](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-3778)

  Источник: [xmlreader.c:3771](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-3771) · [xmlreader.h:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=ru#line-279) · [Адаптер LMX: document.lm2:119683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-119683)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_3ff9cf5db2a82465).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextReaderGetParserLineNumber`](../../docs/core_catalog/bindings/document.lm2#L119718)

  Укажите номер строки текущей точки синтаксического анализа.

  **Результат:** int или 0, если недоступен.

  **Форма вызова [`xmlTextReaderGetParserLineNumber`](../../docs/core_catalog/bindings/document.lm2#L119718):**

  ```lm2
  document\xml\libxml2\xmlTextReaderGetParserLineNumber(input_reader)
  ```

  <a id="worked-capi_794e953ea96b69f6"></a>
  **Пример на LMX · `xmlTextReaderGetParserLineNumber`**

  Сравним результат `xmlTextReaderGetParserLineNumber` с порогом 16, включая саму границу.

  ```lm2
  int:
      measured := document\xml\libxml2\xmlTextReaderGetParserLineNumber(reader)
      atLeast16 := measured >= 16
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  **Реализация C:** [xmlreader.c:3762](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-3762)

  Источник: [xmlreader.c:3755](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-3755) · [xmlreader.h:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=ru#line-276) · [Адаптер LMX: document.lm2:119683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-119683)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_794e953ea96b69f6).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextReaderGetParserProp`](../../docs/core_catalog/bindings/document.lm2#L115102)

  Прочтите внутреннее свойство parser.

  **Результат:** значение, обычно 0 или 1, или -1 в случае ошибки.

  **Форма вызова [`xmlTextReaderGetParserProp`](../../docs/core_catalog/bindings/document.lm2#L115102):**

  ```lm2
  document\xml\libxml2\xmlTextReaderGetParserProp(input_reader input_prop)
  ```

  **Реализация C:** [xmlreader.c:3729](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-3729)

  Источник: [xmlreader.c:3721](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-3721) · [xmlreader.h:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=ru#line-270) · [Адаптер LMX: document.lm2:115093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-115093)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_b5543c380826aa8f).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextReaderGetRemainder`](../../docs/core_catalog/bindings/document.lm2#L120071)

  method получения остатка буферизованного XML. этот method останавливает анализатор, устанавливает его состояние в «Конец файла» и возвращает input stream с тем, что осталось, что анализатор не использовал.

  **Результат:** xmlParserInputBuffer, прикрепленный к XML или NULL в случае ошибки.

  **Форма вызова [`xmlTextReaderGetRemainder`](../../docs/core_catalog/bindings/document.lm2#L120071):**

  ```lm2
  document\xml\libxml2\xmlTextReaderGetRemainder(input_reader)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Реализация не очень хорошая, parser определенно продвинулся дальше того, что осталось в read->input, и возникла проблема с распределением. Лучше всего было бы переписать его по-другому.

  </details>

  **Реализация C:** [xmlreader.c:2436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-2436)

  Источник: [xmlreader.c:2422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-2422) · [xmlreader.h:237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=ru#line-237) · [Адаптер LMX: document.lm2:120063](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-120063)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_5fc02e5a5525c223).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextReaderHasAttributes`](../../docs/core_catalog/bindings/document.lm2#L119725)

  Имеет ли узел атрибуты.

  **Результат:** 1, если истинно, 0, если ложно, и -1 в случае ошибки или ошибки.

  **Форма вызова [`xmlTextReaderHasAttributes`](../../docs/core_catalog/bindings/document.lm2#L119725):**

  ```lm2
  document\xml\libxml2\xmlTextReaderHasAttributes(input_reader)
  ```

  **Реализация C:** [xmlreader.c:3393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-3393)

  Источник: [xmlreader.c:3386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-3386) · [xmlreader.h:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=ru#line-168) · [Адаптер LMX: document.lm2:119683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-119683)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_8b5dcb7ddcf25e4e).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextReaderHasValue`](../../docs/core_catalog/bindings/document.lm2#L119732)

  Может ли узел иметь текстовое значение.

  **Результат:** 1, если истинно, 0, если ложно, и -1 в случае ошибки или ошибки.

  **Форма вызова [`xmlTextReaderHasValue`](../../docs/core_catalog/bindings/document.lm2#L119732):**

  ```lm2
  document\xml\libxml2\xmlTextReaderHasValue(input_reader)
  ```

  **Реализация C:** [xmlreader.c:3418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-3418)

  Источник: [xmlreader.c:3411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-3411) · [xmlreader.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=ru#line-170) · [Адаптер LMX: document.lm2:119683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-119683)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_572ba5c51965c5b1).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextReaderIsDefault`](../../docs/core_catalog/bindings/document.lm2#L119739)

  Был ли узел атрибута создан на основе значения по умолчанию, определенного в DTD или схеме.

  **Результат:** 0, если не установлено по умолчанию, 1, если установлено по умолчанию, и -1 в случае ошибки.

  **Форма вызова [`xmlTextReaderIsDefault`](../../docs/core_catalog/bindings/document.lm2#L119739):**

  ```lm2
  document\xml\libxml2\xmlTextReaderIsDefault(input_reader)
  ```

  **Реализация C:** [xmlreader.c:3558](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-3558)

  Источник: [xmlreader.c:3550](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-3550) · [xmlreader.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=ru#line-172) · [Адаптер LMX: document.lm2:119683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-119683)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_1965fbfe2a70fe7a).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextReaderIsEmptyElement`](../../docs/core_catalog/bindings/document.lm2#L119746)

  Проверьте, пуст ли текущий узел

  **Результат:** 1, если пусто, 0, если нет, и -1 в случае ошибки.

  **Форма вызова [`xmlTextReaderIsEmptyElement`](../../docs/core_catalog/bindings/document.lm2#L119746):**

  ```lm2
  document\xml\libxml2\xmlTextReaderIsEmptyElement(input_reader)
  ```

  **Реализация C:** [xmlreader.c:2994](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-2994)

  Источник: [xmlreader.c:2987](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-2987) · [xmlreader.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=ru#line-174) · [Адаптер LMX: document.lm2:119683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-119683)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_b6de7d4d9ccede08).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextReaderIsNamespaceDecl`](../../docs/core_catalog/bindings/document.lm2#L119754)

  Определите, является ли текущий узел объявлением namespace, а не обычным атрибутом.

  **Результат:** 1, если текущий узел является объявлением namespace, 0, если это обычный атрибут или узел другого type, или -1 в случае ошибки.

  **Форма вызова [`xmlTextReaderIsNamespaceDecl`](../../docs/core_catalog/bindings/document.lm2#L119754):**

  ```lm2
  document\xml\libxml2\xmlTextReaderIsNamespaceDecl(input_reader)
  ```

  **Реализация C:** [xmlreader.c:4380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-4380)

  Источник: [xmlreader.c:4370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-4370) · [xmlreader.h:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=ru#line-182) · [Адаптер LMX: document.lm2:119683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-119683)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_188048b0ab2ac138).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextReaderLocalName`](../../docs/core_catalog/bindings/document.lm2#L119959)

  Локальное имя узла.

  **Результат:** локальное имя или NULL, если оно недоступно, если оно не NULL, оно должно быть освобождено вызывающей стороной.

  **Форма вызова [`xmlTextReaderLocalName`](../../docs/core_catalog/bindings/document.lm2#L119959):**

  ```lm2
  document\xml\libxml2\xmlTextReaderLocalName(input_reader)
  ```

  **Реализация C:** [xmlreader.c:3022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-3022)

  Источник: [xmlreader.c:3014](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-3014) · [xmlreader.h:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=ru#line-209) · [Адаптер LMX: document.lm2:119945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-119945)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_37d3c9043bfd6690).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextReaderLocatorBaseURI`](../../docs/core_catalog/bindings/document.lm2#L121842)

  Получите базу URI для данного локатора.

  **Результат:** база URI или NULL в случае ошибки, если не NULL, она должна быть освобождена вызывающей стороной.

  **Форма вызова [`xmlTextReaderLocatorBaseURI`](../../docs/core_catalog/bindings/document.lm2#L121842):**

  ```lm2
  document\xml\libxml2\xmlTextReaderLocatorBaseURI(input_locator)
  ```

  **Реализация C:** [xmlreader.c:4493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-4493)

  Источник: [xmlreader.c:4485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-4485) · [xmlreader.h:424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=ru#line-424) · [Адаптер LMX: document.lm2:121835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-121835)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_e4ac6bd162875751).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: URI](https://ru.wikipedia.org/wiki/URI) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextReaderLocatorLineNumber`](../../docs/core_catalog/bindings/document.lm2#L121831)

  Получите номер строки для данного локатора.

  **Результат:** номер строки или -1 в случае ошибки.

  **Форма вызова [`xmlTextReaderLocatorLineNumber`](../../docs/core_catalog/bindings/document.lm2#L121831):**

  ```lm2
  document\xml\libxml2\xmlTextReaderLocatorLineNumber(input_locator)
  ```

  **Реализация C:** [xmlreader.c:4458](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-4458)

  Источник: [xmlreader.c:4451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-4451) · [xmlreader.h:422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=ru#line-422) · [Адаптер LMX: document.lm2:121824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-121824)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_c94ac256363115f9).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextReaderName`](../../docs/core_catalog/bindings/document.lm2#L119966)

  Полное имя узла, равное Prefix :LocalName.

  **Результат:** локальное имя или NULL, если оно недоступно, если оно не NULL, оно должно быть освобождено вызывающей стороной.

  **Форма вызова [`xmlTextReaderName`](../../docs/core_catalog/bindings/document.lm2#L119966):**

  ```lm2
  document\xml\libxml2\xmlTextReaderName(input_reader)
  ```

  **Реализация C:** [xmlreader.c:3080](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-3080)

  Источник: [xmlreader.c:3072](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-3072) · [xmlreader.h:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=ru#line-211) · [Адаптер LMX: document.lm2:119945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-119945)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_71e15eb09d5d0c29).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextReaderNamespaceUri`](../../docs/core_catalog/bindings/document.lm2#L119973)

  URI, определяющий namespace, связанное с узлом.

  **Результат:** namespace URI или NULL, если оно недоступно, если оно не NULL, оно должно быть освобождено вызывающей стороной.

  **Форма вызова [`xmlTextReaderNamespaceUri`](../../docs/core_catalog/bindings/document.lm2#L119973):**

  ```lm2
  document\xml\libxml2\xmlTextReaderNamespaceUri(input_reader)
  ```

  **Реализация C:** [xmlreader.c:3274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-3274)

  Источник: [xmlreader.c:3266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-3266) · [xmlreader.h:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=ru#line-213) · [Адаптер LMX: document.lm2:119945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-119945)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_f0b199f66e47e221).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: URI](https://ru.wikipedia.org/wiki/URI) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextReaderNodeType`](../../docs/core_catalog/bindings/document.lm2#L119805)

  Получить type текущего узла. Ссылка: http://www.gnu.org/software/dotgnu/pnetlib-doc/System/Xml/XmlNodeType.html.

  **Результат:** xmlReaderTypes текущего узла или -1 в случае ошибки.

  **Форма вызова [`xmlTextReaderNodeType`](../../docs/core_catalog/bindings/document.lm2#L119805):**

  ```lm2
  document\xml\libxml2\xmlTextReaderNodeType(input_reader)
  ```

  **Реализация C:** [xmlreader.c:2927](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-2927)

  Источник: [xmlreader.c:2918](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-2918) · [xmlreader.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=ru#line-176) · [Адаптер LMX: document.lm2:119683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-119683)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_cc9dbacb0efd79aa).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextReaderNormalization`](../../docs/core_catalog/bindings/document.lm2#L119814)

  Значение, указывающее, следует ли нормализовать значения пробелов и атрибутов. Поскольку значение атрибута и нормализация конца строки являются обязательными в спецификации XML, принимается только значение true. Нарушенное поведение при принятии символов вне диапазона, таких как &\#0; конечно, тоже не поддерживается.

  **Результат:** 1 или -1 в случае ошибки.

  **Форма вызова [`xmlTextReaderNormalization`](../../docs/core_catalog/bindings/document.lm2#L119814):**

  ```lm2
  document\xml\libxml2\xmlTextReaderNormalization(input_reader)
  ```

  **Реализация C:** [xmlreader.c:3644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-3644)

  Источник: [xmlreader.c:3633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-3633) · [xmlreader.h:258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=ru#line-258) · [Адаптер LMX: document.lm2:119683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-119683)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_d4c9bffb62e94c23).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextReaderPrefix`](../../docs/core_catalog/bindings/document.lm2#L119980)

  Сокращенная ссылка на namespace, связанное с узлом.

  **Результат:** префикс или NULL, если он недоступен, если он не NULL, он должен быть освобожден вызывающей стороной.

  **Форма вызова [`xmlTextReaderPrefix`](../../docs/core_catalog/bindings/document.lm2#L119980):**

  ```lm2
  document\xml\libxml2\xmlTextReaderPrefix(input_reader)
  ```

  **Реализация C:** [xmlreader.c:3214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-3214)

  Источник: [xmlreader.c:3206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-3206) · [xmlreader.h:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=ru#line-215) · [Адаптер LMX: document.lm2:119945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-119945)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_e785c28f5a1a4a7e).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextReaderQuoteChar`](../../docs/core_catalog/bindings/document.lm2#L119821)

  Символ кавычки, используемый для заключения значения атрибута.

  **Результат:** " или ' и -1 в случае ошибки

  **Форма вызова [`xmlTextReaderQuoteChar`](../../docs/core_catalog/bindings/document.lm2#L119821):**

  ```lm2
  document\xml\libxml2\xmlTextReaderQuoteChar(input_reader)
  ```

  **Реализация C:** [xmlreader.c:3571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-3571)

  Источник: [xmlreader.c:3564](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-3564) · [xmlreader.h:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=ru#line-178) · [Адаптер LMX: document.lm2:119683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-119683)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_36dbeadc5fde4f1b).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextReaderReadAttributeValue`](../../docs/core_catalog/bindings/document.lm2#L119836)

  Анализирует значение атрибута в один или несколько узлов Text и EntityReference.

  **Результат:** 1 в случае успеха, 0, если считыватель не был расположен на узле атрибута или все значения атрибута были прочитаны, или -1 в случае ошибки.

  **Форма вызова [`xmlTextReaderReadAttributeValue`](../../docs/core_catalog/bindings/document.lm2#L119836):**

  ```lm2
  document\xml\libxml2\xmlTextReaderReadAttributeValue(input_reader)
  ```

  **Реализация C:** [xmlreader.c:2803](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-2803)

  Источник: [xmlreader.c:2794](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-2794) · [xmlreader.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=ru#line-158) · [Адаптер LMX: document.lm2:119683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-119683)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_d888c7f193acd9ed).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextReaderReadInnerXml`](../../docs/core_catalog/bindings/document.lm2#L119988)

  Считывает содержимое текущего узла, включая дочерние узлы и разметку.

  **Результат:** string, содержащая содержимое XML, или NULL, если текущий узел не является ни элементом, ни атрибутом или не имеет дочерних узлов. string должна быть освобождена вызывающей стороной.

  **Форма вызова [`xmlTextReaderReadInnerXml`](../../docs/core_catalog/bindings/document.lm2#L119988):**

  ```lm2
  document\xml\libxml2\xmlTextReaderReadInnerXml(input_reader)
  ```

  **Реализация C:** [xmlreader.c:1656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-1656)

  Источник: [xmlreader.c:1647](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-1647) · [xmlreader.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=ru#line-149) · [Адаптер LMX: document.lm2:119945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-119945)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_d81186ad51696860).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextReaderReadOuterXml`](../../docs/core_catalog/bindings/document.lm2#L119996)

  Считывает содержимое текущего узла, включая дочерние узлы и разметку.

  **Результат:** string, содержащая узел и любое содержимое XML, или NULL, если текущий узел не может быть сериализован. string должна быть освобождена вызывающей стороной.

  **Форма вызова [`xmlTextReaderReadOuterXml`](../../docs/core_catalog/bindings/document.lm2#L119996):**

  ```lm2
  document\xml\libxml2\xmlTextReaderReadOuterXml(input_reader)
  ```

  **Реализация C:** [xmlreader.c:1695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-1695)

  Источник: [xmlreader.c:1686](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-1686) · [xmlreader.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=ru#line-152) · [Адаптер LMX: document.lm2:119945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-119945)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_ea802f0ff28c124a).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextReaderReadState`](../../docs/core_catalog/bindings/document.lm2#L119843)

  Получает состояние чтения средства чтения.

  **Результат:** значение состояния или -1 в случае ошибки

  **Форма вызова [`xmlTextReaderReadState`](../../docs/core_catalog/bindings/document.lm2#L119843):**

  ```lm2
  document\xml\libxml2\xmlTextReaderReadState(input_reader)
  ```

  **Реализация C:** [xmlreader.c:1557](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-1557)

  Источник: [xmlreader.c:1550](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-1550) · [xmlreader.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=ru#line-180) · [Адаптер LMX: document.lm2:119683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-119683)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_4ff90bad5fc2b34c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextReaderReadString`](../../docs/core_catalog/bindings/document.lm2#L120004)

  Считывает содержимое элемента или текстового узла в виде string.

  **Результат:** string, содержащая содержимое непустого узла «Элемент» или «Текст» (включая разделы CDATA) или NULL, если считыватель расположен на узле любого другого type.
  string должна быть освобождена вызывающей стороной.

  **Форма вызова [`xmlTextReaderReadString`](../../docs/core_catalog/bindings/document.lm2#L120004):**

  ```lm2
  document\xml\libxml2\xmlTextReaderReadString(input_reader)
  ```

  **Реализация C:** [xmlreader.c:1735](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-1735)

  Источник: [xmlreader.c:1725](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-1725) · [xmlreader.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=ru#line-156) · [Адаптер LMX: document.lm2:119945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-119945)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_29660bdde63088d2).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextReaderRelaxNGSetSchema`](../../docs/core_catalog/bindings/document.lm2#L115310)

  Используйте RelaxNG для проверки документа во время его обработки. Активация возможна только до первого Read(). если `schema` равен NULL, то проверка RelaxNG деактивируется. `schema` не следует освобождать до тех пор, пока устройство чтения не будет освобождено или его использование не будет деактивировано.

  **Результат:** 0 в случае, если проверка RelaxNG может быть (де)активирована, и -1 в случае ошибки.

  **Форма вызова [`xmlTextReaderRelaxNGSetSchema`](../../docs/core_catalog/bindings/document.lm2#L115310):**

  ```lm2
  document\xml\libxml2\xmlTextReaderRelaxNGSetSchema(input_reader input_schema)
  ```

  **Реализация C:** [xmlreader.c:3923](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-3923)

  Источник: [xmlreader.c:3910](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-3910) · [xmlreader.h:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=ru#line-309) · [Адаптер LMX: document.lm2:115299](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-115299)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_bff3d6b4f7118ab4).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: RELAX NG](https://ru.wikipedia.org/wiki/RELAX_NG) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextReaderSetErrorHandler`](../../docs/core_catalog/bindings/document.lm2#L115452)

  Зарегистрируйте callback, которая будет вызываться при ошибках и предупреждениях.

  **Форма вызова [`xmlTextReaderSetErrorHandler`](../../docs/core_catalog/bindings/document.lm2#L115452):**

  ```lm2
  document\xml\libxml2\xmlTextReaderSetErrorHandler(input_reader input_f input_arg)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарел: используйте #xmlTextReaderSetStructuredErrorHandler.

  Если `f` равен NULL, восстанавливаются обработчики ошибок и предупреждений по умолчанию.

  </details>

  **Реализация C:** [xmlreader.c:4532](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-4532)

  Источник: [xmlreader.c:4520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-4520) · [xmlreader.h:426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=ru#line-426) · [Адаптер LMX: document.lm2:115443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-115443)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_2dc5796d4ff40c7f).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextReaderSetMaxAmplification`](../../docs/core_catalog/bindings/document.lm2#L115386)

  Установите максимальный коэффициент усиления. См. #xmlCtxtSetMaxAmplification.

  **Форма вызова [`xmlTextReaderSetMaxAmplification`](../../docs/core_catalog/bindings/document.lm2#L115386):**

  ```lm2
  document\xml\libxml2\xmlTextReaderSetMaxAmplification(input_reader input_maxAmpl)
  ```

  **Реализация C:** [xmlreader.c:4902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-4902)

  Источник: [xmlreader.c:4895](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-4895) · [xmlreader.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=ru#line-136) · [Адаптер LMX: document.lm2:115379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-115379)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_4c8caf40f02c4320).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextReaderSetParserProp`](../../docs/core_catalog/bindings/document.lm2#L115138)

  Расширения

  **Результат:** 0, если вызов прошел успешно, или -1 в случае ошибки.

  **Форма вызова [`xmlTextReaderSetParserProp`](../../docs/core_catalog/bindings/document.lm2#L115138):**

  ```lm2
  document\xml\libxml2\xmlTextReaderSetParserProp(input_reader input_prop input_value)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Измените поведение обработки parser, изменив некоторые его внутренние свойства. Обратите внимание, что некоторые свойства можно изменить только до завершения чтения.

  </details>

  **Реализация C:** [xmlreader.c:3667](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-3667)

  Источник: [xmlreader.c:3656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-3656) · [xmlreader.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=ru#line-262) · [Адаптер LMX: document.lm2:115128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-115128)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_c638187005cafcf2).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextReaderSetResourceLoader`](../../docs/core_catalog/bindings/document.lm2#L115424)

  Зарегистрируйте callback, которая будет вызываться для загрузки внешних ресурсов, таких как сущности.

  **Форма вызова [`xmlTextReaderSetResourceLoader`](../../docs/core_catalog/bindings/document.lm2#L115424):**

  ```lm2
  document\xml\libxml2\xmlTextReaderSetResourceLoader(input_reader input_loader input_data)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  с: 2.14.0

  </details>

  **Реализация C:** [xmlreader.c:4661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-4661)

  Источник: [xmlreader.c:4651](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-4651) · [xmlreader.h:439](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=ru#line-439) · [Адаптер LMX: document.lm2:115415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-115415)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_f7043ddb08c55413).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextReaderSetSchema`](../../docs/core_catalog/bindings/document.lm2#L115343)

  Используйте схему XSD для проверки документа во время его обработки. Активация возможна только до первого Read(). если `schema` равен NULL, то проверка схемы деактивируется. `schema` не следует освобождать до тех пор, пока устройство чтения не будет освобождено или его использование не будет деактивировано.

  **Результат:** 0 в случае, если проверка схемы может быть (де)активирована, и -1 в случае ошибки.

  **Форма вызова [`xmlTextReaderSetSchema`](../../docs/core_catalog/bindings/document.lm2#L115343):**

  ```lm2
  document\xml\libxml2\xmlTextReaderSetSchema(input_reader input_schema)
  ```

  **Реализация C:** [xmlreader.c:4030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-4030)

  Источник: [xmlreader.c:4017](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-4017) · [xmlreader.h:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=ru#line-321) · [Адаптер LMX: document.lm2:115332](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-115332)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_8dde85702bae6b2a).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML Schema (W3C)](https://ru.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextReaderSetStructuredErrorHandler`](../../docs/core_catalog/bindings/document.lm2#L115438)

  xmlTextReaderSetStructuredErrorHandler:

  **Форма вызова [`xmlTextReaderSetStructuredErrorHandler`](../../docs/core_catalog/bindings/document.lm2#L115438):**

  ```lm2
  document\xml\libxml2\xmlTextReaderSetStructuredErrorHandler(input_reader input_f input_arg)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Зарегистрируйте callback, которая будет вызываться при ошибках и предупреждениях.

  Если `f` равен NULL, восстанавливаются обработчики ошибок и предупреждений по умолчанию.

  </details>

  **Реализация C:** [xmlreader.c:4589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-4589)

  Источник: [xmlreader.c:4577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-4577) · [xmlreader.h:430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=ru#line-430) · [Адаптер LMX: document.lm2:115429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-115429)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_7d6bddeb4191631c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextReaderStandalone`](../../docs/core_catalog/bindings/document.lm2#L119851)

  Определить автономный статус читаемого документа.

  **Результат:** 1, если документ был объявлен автономным, 0, если он был объявлен неавтономным, или -1, если в документе не указан его автономный статус или в случае ошибки.

  **Форма вызова [`xmlTextReaderStandalone`](../../docs/core_catalog/bindings/document.lm2#L119851):**

  ```lm2
  document\xml\libxml2\xmlTextReaderStandalone(input_reader)
  ```

  **Реализация C:** [xmlreader.c:4431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-4431)

  Источник: [xmlreader.c:4422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-4422) · [xmlreader.h:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=ru#line-327) · [Адаптер LMX: document.lm2:119683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-119683)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_60159fb48fbc0958).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextReaderValue`](../../docs/core_catalog/bindings/document.lm2#L120011)

  Предоставляет текстовое значение узла, если оно присутствует.

  **Результат:** string или NULL, если она недоступна. Результат должен быть освобожден с помощью #xmlFree.

  **Форма вызова [`xmlTextReaderValue`](../../docs/core_catalog/bindings/document.lm2#L120011):**

  ```lm2
  document\xml\libxml2\xmlTextReaderValue(input_reader)
  ```

  **Реализация C:** [xmlreader.c:3451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-3451)

  Источник: [xmlreader.c:3443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-3443) · [xmlreader.h:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=ru#line-219) · [Адаптер LMX: document.lm2:119945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-119945)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_86c412253caaab7b).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextReaderXmlLang`](../../docs/core_catalog/bindings/document.lm2#L120018)

  Область xml:lang, в которой находится узел.

  **Результат:** Значение xml:lang либо NULL, если оно отсутствует.,
  если значение не NULL, вызывающий должен его освободить.

  **Форма вызова [`xmlTextReaderXmlLang`](../../docs/core_catalog/bindings/document.lm2#L120018):**

  ```lm2
  document\xml\libxml2\xmlTextReaderXmlLang(input_reader)
  ```

  **Реализация C:** [xmlreader.c:3586](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-3586)

  Источник: [xmlreader.c:3578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-3578) · [xmlreader.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=ru#line-217) · [Адаптер LMX: document.lm2:119945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-119945)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_0a51de87459e8fac).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

[Все группы операторов](../operators.ru.md) · [Документы XML](document-xml.ru.md)
