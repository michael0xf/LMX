# Потоковая запись и сериализация

Потоковая запись и сериализация — библиотека libxml2.

[Все группы операторов](../operators.ru.md) · [Документы XML](document-xml.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\xml`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| libxml2 | [Справка](../../docs/core_catalog/bindings/scientific_formats_libxml2.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L107329) | Разбор, создание и изменение XML, поиск XPath и проверка документов. |

<a id="purpose-write"></a>
## Потоковая запись и сериализация

Writer последовательно открывает и закрывает элементы, записывает атрибуты и текст. Сохранение готового дерева и канонизация — отдельные способы вывода с собственными настройками.

### Последовательная запись XML

| Аргументы | Назначение и использование |
| --- | --- |
| `writer`, `doc`, `ctxt`, `node` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `format`, `name`, `content`, `varargs`, `argptr`, `prefix`, `namespaceURI`, `len` | Имя/namespace элемента или атрибута, текст и его длина; format получает значения форматирования. Indent/quotechar/standalone задают форму XML-вывода. |

- [`document\xml\xmlFreeTextWriter`](../../docs/core_catalog/bindings/document.lm2#L120304)

  Освободить все ресурсы, связанные с автором

  **Форма вызова [`xmlFreeTextWriter`](../../docs/core_catalog/bindings/document.lm2#L120304):**

  ```lm2
  document\xml\libxml2\xmlFreeTextWriter(input_writer)
  ```

  **Реализация C:** [xmlwriter.c:447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=ru#line-447)

  Источник: [xmlwriter.c:441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=ru#line-441) · [xmlwriter.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=ru#line-49) · [Адаптер LMX: document.lm2:120299](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-120299)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_6f964c6f06adf350).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNewTextWriter`](../../docs/core_catalog/bindings/document.lm2#L119030)

  Конструкторы и деструктор

  **Результат:** новый xmlTextWriter или NULL в случае ошибки

  **Форма вызова [`xmlNewTextWriter`](../../docs/core_catalog/bindings/document.lm2#L119030):**

  ```lm2
  document\xml\libxml2\xmlNewTextWriter(input_out)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Создайте новую structure xmlTextWriter, используя xmlOutputBuffer.
  примечание: parameter `out` будет освобожден при закрытии средства записи (если вызов успешен).

  </details>

  **Реализация C:** [xmlwriter.c:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=ru#line-166)

  Источник: [xmlwriter.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=ru#line-157) · [xmlwriter.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=ru#line-33) · [Адаптер LMX: document.lm2:119023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-119023)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_a366f744942abbe8).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNewTextWriterDoc`](../../docs/core_catalog/bindings/document.lm2#L110448)

  Создайте новую structure xmlTextWriter с `doc` в качестве вывода.

  **Результат:** новый xmlTextWriter или NULL в случае ошибки

  **Форма вызова [`xmlNewTextWriterDoc`](../../docs/core_catalog/bindings/document.lm2#L110448):**

  ```lm2
  document\xml\libxml2\xmlNewTextWriterDoc(input_doc input_compression)
  ```

  **Реализация C:** [xmlwriter.c:337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=ru#line-337)

  Источник: [xmlwriter.c:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=ru#line-329) · [xmlwriter.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=ru#line-45) · [Адаптер LMX: document.lm2:110439](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-110439)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_322d9762552e0acb).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNewTextWriterFilename`](../../docs/core_catalog/bindings/document.lm2#L108502)

  Создайте новую structure xmlTextWriter с `uri` в качестве вывода.

  **Результат:** новый xmlTextWriter или NULL в случае ошибки

  **Форма вызова [`xmlNewTextWriterFilename`](../../docs/core_catalog/bindings/document.lm2#L108502):**

  ```lm2
  document\xml\libxml2\xmlNewTextWriterFilename(input_uri input_compression)
  ```

  <a id="worked-capi_f300d6ea54c56519"></a>
  **Пример на LMX · `xmlNewTextWriterFilename`**

  Сохраним адрес, возвращённый `xmlNewTextWriterFilename`, и проверим его перед обращением к данным.

  ```lm2
  @document\xml\libxml2\xmlTextWriter: address := document\xml\libxml2\xmlNewTextWriterFilename(uri compression)
  int: hasAddress := address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация C:** [xmlwriter.c:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=ru#line-225)

  Источник: [xmlwriter.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=ru#line-217) · [xmlwriter.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=ru#line-39) · [Адаптер LMX: document.lm2:108493](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-108493)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_f300d6ea54c56519).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNewTextWriterMemory`](../../docs/core_catalog/bindings/document.lm2#L110830)

  **Форма вызова [`xmlNewTextWriterMemory`](../../docs/core_catalog/bindings/document.lm2#L110830):**

  ```lm2
  document\xml\libxml2\xmlNewTextWriterMemory(input_buf input_compression)
  ```

  **Реализация C:** [xmlwriter.c:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=ru#line-259)

  Источник: [xmlwriter.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=ru#line-41) · [Адаптер LMX: document.lm2:110823](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-110823)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_f440a3c1dcc377db).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNewTextWriterPushParser`](../../docs/core_catalog/bindings/document.lm2#L113665)

  **Форма вызова [`xmlNewTextWriterPushParser`](../../docs/core_catalog/bindings/document.lm2#L113665):**

  ```lm2
  document\xml\libxml2\xmlNewTextWriterPushParser(input_ctxt input_compression)
  ```

  **Реализация C:** [xmlwriter.c:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=ru#line-295)

  Источник: [xmlwriter.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=ru#line-43) · [Адаптер LMX: document.lm2:113657](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-113657)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_9e86eef5c6dd226d).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNewTextWriterTree`](../../docs/core_catalog/bindings/document.lm2#L112067)

  Создайте новую structure xmlTextWriter с `doc` в качестве выходных данных, начиная с `node`.

  **Результат:** новый xmlTextWriter или NULL в случае ошибки

  **Форма вызова [`xmlNewTextWriterTree`](../../docs/core_catalog/bindings/document.lm2#L112067):**

  ```lm2
  document\xml\libxml2\xmlNewTextWriterTree(input_doc input_node input_compression)
  ```

  **Реализация C:** [xmlwriter.c:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=ru#line-396)

  Источник: [xmlwriter.c:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=ru#line-386) · [xmlwriter.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=ru#line-47) · [Адаптер LMX: document.lm2:112056](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-112056)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_12b9cc3105653c08).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterClose`](../../docs/core_catalog/bindings/document.lm2#L120197)

  Очищает и закрывает output buffer.

  **Результат:** код xmlParserErrors.

  **Форма вызова [`xmlTextWriterClose`](../../docs/core_catalog/bindings/document.lm2#L120197):**

  ```lm2
  document\xml\libxml2\xmlTextWriterClose(input_writer)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  с: 2.13.0

  </details>

  **Реализация C:** [xmlwriter.c:4098](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=ru#line-4098)

  Источник: [xmlwriter.c:4089](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=ru#line-4089) · [xmlwriter.h:481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=ru#line-481) · [Адаптер LMX: document.lm2:120190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-120190)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_bf1b107c2a55d00c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterEndAttribute`](../../docs/core_catalog/bindings/document.lm2#L120204)

  Завершите текущий элемент XML.

  **Результат:** записанные byte (может быть 0 из-за буферизации) или -1 в случае ошибки

  **Форма вызова [`xmlTextWriterEndAttribute`](../../docs/core_catalog/bindings/document.lm2#L120204):**

  ```lm2
  document\xml\libxml2\xmlTextWriterEndAttribute(input_writer)
  ```

  **Реализация C:** [xmlwriter.c:1854](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=ru#line-1854)

  Источник: [xmlwriter.c:1847](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=ru#line-1847) · [xmlwriter.h:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=ru#line-200) · [Адаптер LMX: document.lm2:120190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-120190)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_a7b219363f4f15c0).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterEndCDATA`](../../docs/core_catalog/bindings/document.lm2#L120211)

  Завершите раздел xml CDATA.

  **Результат:** записанные byte (может быть 0 из-за буферизации) или -1 в случае ошибки

  **Форма вызова [`xmlTextWriterEndCDATA`](../../docs/core_catalog/bindings/document.lm2#L120211):**

  ```lm2
  document\xml\libxml2\xmlTextWriterEndCDATA(input_writer)
  ```

  **Реализация C:** [xmlwriter.c:2593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=ru#line-2593)

  Источник: [xmlwriter.c:2586](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=ru#line-2586) · [xmlwriter.h:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=ru#line-283) · [Адаптер LMX: document.lm2:120190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-120190)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_efff81943ea33e80).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterEndComment`](../../docs/core_catalog/bindings/document.lm2#L120218)

  Завершить текущий комментарий XML.

  **Результат:** записанные byte (может быть 0 из-за буферизации) или -1 в случае ошибки

  **Форма вызова [`xmlTextWriterEndComment`](../../docs/core_catalog/bindings/document.lm2#L120218):**

  ```lm2
  document\xml\libxml2\xmlTextWriterEndComment(input_writer)
  ```

  **Реализация C:** [xmlwriter.c:775](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=ru#line-775)

  Источник: [xmlwriter.c:768](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=ru#line-768) · [xmlwriter.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=ru#line-72) · [Адаптер LMX: document.lm2:120190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-120190)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_4d72d942b01a0c37).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterEndDocument`](../../docs/core_catalog/bindings/document.lm2#L120253)

  Завершить XML-документ. Все открытые элементы закрываются, а содержимое сбрасывается на выход.

  **Результат:** записанные byte или -1 в случае ошибки

  **Форма вызова [`xmlTextWriterEndDocument`](../../docs/core_catalog/bindings/document.lm2#L120253):**

  ```lm2
  document\xml\libxml2\xmlTextWriterEndDocument(input_writer)
  ```

  **Реализация C:** [xmlwriter.c:605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=ru#line-605)

  Источник: [xmlwriter.c:597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=ru#line-597) · [xmlwriter.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=ru#line-64) · [Адаптер LMX: document.lm2:120190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-120190)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_c2aa374913e5915f).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterEndElement`](../../docs/core_catalog/bindings/document.lm2#L120260)

  Завершите текущий элемент XML.

  **Результат:** записанные byte (может быть 0 из-за буферизации) или -1 в случае ошибки

  **Форма вызова [`xmlTextWriterEndElement`](../../docs/core_catalog/bindings/document.lm2#L120260):**

  ```lm2
  document\xml\libxml2\xmlTextWriterEndElement(input_writer)
  ```

  **Реализация C:** [xmlwriter.c:1073](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=ru#line-1073)

  Источник: [xmlwriter.c:1066](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=ru#line-1066) · [xmlwriter.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=ru#line-100) · [Адаптер LMX: document.lm2:120190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-120190)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_dbcd6bd04f5d285b).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterEndPI`](../../docs/core_catalog/bindings/document.lm2#L120267)

  Завершите текущий XML PI.

  **Результат:** записанные byte (может быть 0 из-за буферизации) или -1 в случае ошибки

  **Форма вызова [`xmlTextWriterEndPI`](../../docs/core_catalog/bindings/document.lm2#L120267):**

  ```lm2
  document\xml\libxml2\xmlTextWriterEndPI(input_writer)
  ```

  **Реализация C:** [xmlwriter.c:2379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=ru#line-2379)

  Источник: [xmlwriter.c:2372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=ru#line-2372) · [xmlwriter.h:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=ru#line-254) · [Адаптер LMX: document.lm2:120190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-120190)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_1c1cfc730847821d).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterFlush`](../../docs/core_catalog/bindings/document.lm2#L120274)

  разное

  **Результат:** записанные byte (может быть 0 из-за буферизации) или -1 в случае ошибки

  **Форма вызова [`xmlTextWriterFlush`](../../docs/core_catalog/bindings/document.lm2#L120274):**

  ```lm2
  document\xml\libxml2\xmlTextWriterFlush(input_writer)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Очистите output buffer.

  </details>

  **Реализация C:** [xmlwriter.c:4074](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=ru#line-4074)

  Источник: [xmlwriter.c:4067](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=ru#line-4067) · [xmlwriter.h:477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=ru#line-477) · [Адаптер LMX: document.lm2:120190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-120190)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_4dd08a59b906a586).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterFullEndElement`](../../docs/core_catalog/bindings/document.lm2#L120281)

  Завершите текущий элемент XML. Записывает закрывающий тег, даже если элемент пуст.

  **Результат:** записанные byte (может быть 0 из-за буферизации) или -1 в случае ошибки

  **Форма вызова [`xmlTextWriterFullEndElement`](../../docs/core_catalog/bindings/document.lm2#L120281):**

  ```lm2
  document\xml\libxml2\xmlTextWriterFullEndElement(input_writer)
  ```

  **Реализация C:** [xmlwriter.c:1163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=ru#line-1163)

  Источник: [xmlwriter.c:1156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=ru#line-1156) · [xmlwriter.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=ru#line-101) · [Адаптер LMX: document.lm2:120190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-120190)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_cf5620fb7538f0fd).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterSetIndent`](../../docs/core_catalog/bindings/document.lm2#L115603)

  Отступ

  **Результат:** -1 при ошибке или 0 в противном случае.

  **Форма вызова [`xmlTextWriterSetIndent`](../../docs/core_catalog/bindings/document.lm2#L115603):**

  ```lm2
  document\xml\libxml2\xmlTextWriterSetIndent(input_writer input_indent)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Установите вывод отступа. indent = 0 не делать отступов. отступ > 0 сделать отступ.

  </details>

  **Реализация C:** [xmlwriter.c:4425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=ru#line-4425)

  Источник: [xmlwriter.c:4417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=ru#line-4417) · [xmlwriter.h:464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=ru#line-464) · [Адаптер LMX: document.lm2:115594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-115594)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_dba8415bb8a9a184).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterSetIndentString`](../../docs/core_catalog/bindings/document.lm2#L115791)

  Установить отступ string.

  **Результат:** -1 при ошибке или 0 в противном случае.

  **Форма вызова [`xmlTextWriterSetIndentString`](../../docs/core_catalog/bindings/document.lm2#L115791):**

  ```lm2
  document\xml\libxml2\xmlTextWriterSetIndentString(input_writer input_str)
  ```

  **Реализация C:** [xmlwriter.c:4444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=ru#line-4444)

  Источник: [xmlwriter.c:4436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=ru#line-4436) · [xmlwriter.h:470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=ru#line-470) · [Адаптер LMX: document.lm2:115782](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-115782)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_e7400c859c4f0b15).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterSetQuoteChar`](../../docs/core_catalog/bindings/document.lm2#L116134)

  Установите символ, используемый для цитирования атрибутов.

  **Результат:** -1 при ошибке или 0 в противном случае.

  **Форма вызова [`xmlTextWriterSetQuoteChar`](../../docs/core_catalog/bindings/document.lm2#L116134):**

  ```lm2
  document\xml\libxml2\xmlTextWriterSetQuoteChar(input_writer input_quotechar)
  ```

  **Реализация C:** [xmlwriter.c:4467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=ru#line-4467)

  Источник: [xmlwriter.c:4459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=ru#line-4459) · [xmlwriter.h:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=ru#line-474) · [Адаптер LMX: document.lm2:116125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-116125)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_c76b122887941fe7).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterStartAttribute`](../../docs/core_catalog/bindings/document.lm2#L115754)

  Атрибуты

  **Результат:** записанные byte (может быть 0 из-за буферизации) или -1 в случае ошибки

  **Форма вызова [`xmlTextWriterStartAttribute`](../../docs/core_catalog/bindings/document.lm2#L115754):**

  ```lm2
  document\xml\libxml2\xmlTextWriterStartAttribute(input_writer input_name)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Запустите атрибут xml.

  </details>

  **Реализация C:** [xmlwriter.c:1694](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=ru#line-1694)

  Источник: [xmlwriter.c:1686](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=ru#line-1686) · [xmlwriter.h:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=ru#line-186) · [Адаптер LMX: document.lm2:115745](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-115745)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_c4c1b9751481adc7).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterStartAttributeNS`](../../docs/core_catalog/bindings/document.lm2#L116093)

  Запустите атрибут xml с поддержкой namespace.

  **Результат:** записанные byte (может быть 0 из-за буферизации) или -1 в случае ошибки

  **Форма вызова [`xmlTextWriterStartAttributeNS`](../../docs/core_catalog/bindings/document.lm2#L116093):**

  ```lm2
  document\xml\libxml2\xmlTextWriterStartAttributeNS(input_writer input_prefix input_name input_namespaceURI)
  ```

  **Реализация C:** [xmlwriter.c:1758](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=ru#line-1758)

  Источник: [xmlwriter.c:1748](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=ru#line-1748) · [xmlwriter.h:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=ru#line-192) · [Адаптер LMX: document.lm2:116080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-116080)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_51d6c54f1f9dc74c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterStartCDATA`](../../docs/core_catalog/bindings/document.lm2#L120288)

  CDATA

  **Результат:** записанные byte (может быть 0 из-за буферизации) или -1 в случае ошибки

  **Форма вызова [`xmlTextWriterStartCDATA`](../../docs/core_catalog/bindings/document.lm2#L120288):**

  ```lm2
  document\xml\libxml2\xmlTextWriterStartCDATA(input_writer)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Запустите раздел xml CDATA.

  </details>

  **Реализация C:** [xmlwriter.c:2516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=ru#line-2516)

  Источник: [xmlwriter.c:2509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=ru#line-2509) · [xmlwriter.h:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=ru#line-279) · [Адаптер LMX: document.lm2:120190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-120190)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_445775d7c72902ae).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterStartComment`](../../docs/core_catalog/bindings/document.lm2#L120295)

  Комментарии

  **Результат:** записанные byte (может быть 0 из-за буферизации) или -1 в случае ошибки

  **Форма вызова [`xmlTextWriterStartComment`](../../docs/core_catalog/bindings/document.lm2#L120295):**

  ```lm2
  document\xml\libxml2\xmlTextWriterStartComment(input_writer)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Создайте комментарий в формате XML.

  </details>

  **Реализация C:** [xmlwriter.c:693](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=ru#line-693)

  Источник: [xmlwriter.c:686](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=ru#line-686) · [xmlwriter.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=ru#line-67) · [Адаптер LMX: document.lm2:120190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-120190)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_42df5c5263484510).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterStartDocument`](../../docs/core_catalog/bindings/document.lm2#L115516)

  Документ

  **Результат:** записанные byte (может быть 0 из-за буферизации) или -1 в случае ошибки

  **Форма вызова [`xmlTextWriterStartDocument`](../../docs/core_catalog/bindings/document.lm2#L115516):**

  ```lm2
  document\xml\libxml2\xmlTextWriterStartDocument(input_writer input_version input_encoding input_standalone)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Начать новый XML-документ

  </details>

  **Реализация C:** [xmlwriter.c:487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=ru#line-487)

  Источник: [xmlwriter.c:477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=ru#line-477) · [xmlwriter.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=ru#line-56) · [Адаптер LMX: document.lm2:115503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-115503)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_6f1ad92701837bd4).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterStartElement`](../../docs/core_catalog/bindings/document.lm2#L115778)

  Элементы

  **Результат:** записанные byte (может быть 0 из-за буферизации) или -1 в случае ошибки

  **Форма вызова [`xmlTextWriterStartElement`](../../docs/core_catalog/bindings/document.lm2#L115778):**

  ```lm2
  document\xml\libxml2\xmlTextWriterStartElement(input_writer input_name)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Запустите элемент XML.

  </details>

  **Реализация C:** [xmlwriter.c:914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=ru#line-914)

  Источник: [xmlwriter.c:906](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=ru#line-906) · [xmlwriter.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=ru#line-87) · [Адаптер LMX: document.lm2:115745](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-115745)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_d70c0ea22e04b775).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterStartElementNS`](../../docs/core_catalog/bindings/document.lm2#L116103)

  Запустите элемент xml с поддержкой namespace.

  **Результат:** записанные byte (может быть 0 из-за буферизации) или -1 в случае ошибки

  **Форма вызова [`xmlTextWriterStartElementNS`](../../docs/core_catalog/bindings/document.lm2#L116103):**

  ```lm2
  document\xml\libxml2\xmlTextWriterStartElementNS(input_writer input_prefix input_name input_namespaceURI)
  ```

  **Реализация C:** [xmlwriter.c:1009](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=ru#line-1009)

  Источник: [xmlwriter.c:999](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=ru#line-999) · [xmlwriter.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=ru#line-93) · [Адаптер LMX: document.lm2:116080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-116080)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_8ec99a7302cd4bec).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterStartPI`](../../docs/core_catalog/bindings/document.lm2#L115804)

  PI's

  **Результат:** записанные byte (может быть 0 из-за буферизации) или -1 в случае ошибки

  **Форма вызова [`xmlTextWriterStartPI`](../../docs/core_catalog/bindings/document.lm2#L115804):**

  ```lm2
  document\xml\libxml2\xmlTextWriterStartPI(input_writer input_target)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Запустите XML-файл PI.

  </details>

  **Реализация C:** [xmlwriter.c:2285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=ru#line-2285)

  Источник: [xmlwriter.c:2277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=ru#line-2277) · [xmlwriter.h:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=ru#line-248) · [Адаптер LMX: document.lm2:115795](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-115795)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_70f43218b35103d1).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterWriteAttribute`](../../docs/core_catalog/bindings/document.lm2#L115901)

  Напишите атрибут xml.

  **Результат:** записанные byte (может быть 0 из-за буферизации) или -1 в случае ошибки

  **Форма вызова [`xmlTextWriterWriteAttribute`](../../docs/core_catalog/bindings/document.lm2#L115901):**

  ```lm2
  document\xml\libxml2\xmlTextWriterWriteAttribute(input_writer input_name input_content)
  ```

  **Реализация C:** [xmlwriter.c:1956](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=ru#line-1956)

  Источник: [xmlwriter.c:1947](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=ru#line-1947) · [xmlwriter.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=ru#line-217) · [Адаптер LMX: document.lm2:115890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-115890)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_12394be7de5ff0c8).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterWriteAttributeNS`](../../docs/core_catalog/bindings/document.lm2#L116037)

  Напишите атрибут xml.

  **Результат:** записанные byte (может быть 0 из-за буферизации) или -1 в случае ошибки

  **Форма вызова [`xmlTextWriterWriteAttributeNS`](../../docs/core_catalog/bindings/document.lm2#L116037):**

  ```lm2
  document\xml\libxml2\xmlTextWriterWriteAttributeNS(input_writer input_prefix input_name input_namespaceURI input_content)
  ```

  **Реализация C:** [xmlwriter.c:2055](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=ru#line-2055)

  Источник: [xmlwriter.c:2044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=ru#line-2044) · [xmlwriter.h:237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=ru#line-237) · [Адаптер LMX: document.lm2:116022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-116022)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_bd79abee99e49b98).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterWriteBase64`](../../docs/core_catalog/bindings/document.lm2#L115536)

  Напишите XML-текст в кодировке base64.

  **Результат:** записанные byte (может быть 0 из-за буферизации) или -1 в случае ошибки

  Примечание. Никакая проверка безопасности длины данных не производится. Эта проверка должна происходить вне этого вызова: вызывающая сторона должна лучше знать фактические данные и то, достигли ли они конца buffer или нет.

  **Форма вызова [`xmlTextWriterWriteBase64`](../../docs/core_catalog/bindings/document.lm2#L115536):**

  ```lm2
  document\xml\libxml2\xmlTextWriterWriteBase64(input_writer input_data input_start input_len)
  ```

  **Реализация C:** [xmlwriter.c:1562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=ru#line-1562)

  Источник: [xmlwriter.c:1547](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=ru#line-1547) · [xmlwriter.h:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=ru#line-179) · [Адаптер LMX: document.lm2:115521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-115521)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_0409ee84414de91d).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterWriteBinHex`](../../docs/core_catalog/bindings/document.lm2#L115546)

  Напишите XML-текст в кодировке BinHex.

  **Результат:** записанные byte (может быть 0 из-за буферизации) или -1 в случае ошибки

  **Форма вызова [`xmlTextWriterWriteBinHex`](../../docs/core_catalog/bindings/document.lm2#L115546):**

  ```lm2
  document\xml\libxml2\xmlTextWriterWriteBinHex(input_writer input_data input_start input_len)
  ```

  **Реализация C:** [xmlwriter.c:1650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=ru#line-1650)

  Источник: [xmlwriter.c:1640](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=ru#line-1640) · [xmlwriter.h:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=ru#line-182) · [Адаптер LMX: document.lm2:115521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-115521)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_60469bf6ec859a17).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterWriteCDATA`](../../docs/core_catalog/bindings/document.lm2#L115717)

  Напишите XML CDATA.

  **Результат:** записанные byte (может быть 0 из-за буферизации) или -1 в случае ошибки

  **Форма вызова [`xmlTextWriterWriteCDATA`](../../docs/core_catalog/bindings/document.lm2#L115717):**

  ```lm2
  document\xml\libxml2\xmlTextWriterWriteCDATA(input_writer input_content)
  ```

  **Реализация C:** [xmlwriter.c:2686](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=ru#line-2686)

  Источник: [xmlwriter.c:2678](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=ru#line-2678) · [xmlwriter.h:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=ru#line-297) · [Адаптер LMX: document.lm2:115708](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-115708)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_08e95ffd135b1431).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterWriteComment`](../../docs/core_catalog/bindings/document.lm2#L115725)

  Напишите комментарий в формате XML.

  **Результат:** записанные byte (может быть 0 из-за буферизации) или -1 в случае ошибки

  **Форма вызова [`xmlTextWriterWriteComment`](../../docs/core_catalog/bindings/document.lm2#L115725):**

  ```lm2
  document\xml\libxml2\xmlTextWriterWriteComment(input_writer input_content)
  ```

  **Реализация C:** [xmlwriter.c:884](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=ru#line-884)

  Источник: [xmlwriter.c:876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=ru#line-876) · [xmlwriter.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=ru#line-82) · [Адаптер LMX: document.lm2:115708](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-115708)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_2f4f947d61970eda).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterWriteElement`](../../docs/core_catalog/bindings/document.lm2#L115928)

  Напишите элемент XML.

  **Результат:** записанные byte (может быть 0 из-за буферизации) или -1 в случае ошибки

  **Форма вызова [`xmlTextWriterWriteElement`](../../docs/core_catalog/bindings/document.lm2#L115928):**

  ```lm2
  document\xml\libxml2\xmlTextWriterWriteElement(input_writer input_name input_content)
  ```

  **Реализация C:** [xmlwriter.c:2147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=ru#line-2147)

  Источник: [xmlwriter.c:2138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=ru#line-2138) · [xmlwriter.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=ru#line-118) · [Адаптер LMX: document.lm2:115890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-115890)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_2a47cbc874f0db43).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterWriteElementNS`](../../docs/core_catalog/bindings/document.lm2#L116048)

  Напишите элемент xml с поддержкой namespace.

  **Результат:** записанные byte (может быть 0 из-за буферизации) или -1 в случае ошибки

  **Форма вызова [`xmlTextWriterWriteElementNS`](../../docs/core_catalog/bindings/document.lm2#L116048):**

  ```lm2
  document\xml\libxml2\xmlTextWriterWriteElementNS(input_writer input_prefix input_name input_namespaceURI input_content)
  ```

  **Реализация C:** [xmlwriter.c:2248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=ru#line-2248)

  Источник: [xmlwriter.c:2237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=ru#line-2237) · [xmlwriter.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=ru#line-138) · [Адаптер LMX: document.lm2:116022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-116022)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_e5c0476d3b338007).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterWriteFormatAttribute`](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_4209693626ab5d74)

  Атрибуты удобных function

  **Форма вызова `xmlTextWriterWriteFormatAttribute`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [xmlwriter.c:1902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=ru#line-1902)

  Источник: [xmlwriter.h:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=ru#line-203) · [Описание LMX: scientific_formats_libxml2.lmx:1419](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fscientific_formats_libxml2.lmx&lang=ru#line-1419) · [xmlwriter.h:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=ru#line-207) · [Описание LMX: scientific_formats_libxml2.lmx:1419](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fscientific_formats_libxml2.lmx&lang=ru#line-1419)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_4209693626ab5d74).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterWriteFormatAttributeNS`](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_f4bb53c15b801076)

  **Форма вызова `xmlTextWriterWriteFormatAttributeNS`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [xmlwriter.c:1991](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=ru#line-1991)

  Источник: [xmlwriter.h:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=ru#line-223) · [Описание LMX: scientific_formats_libxml2.lmx:1420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fscientific_formats_libxml2.lmx&lang=ru#line-1420) · [xmlwriter.c:1986](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=ru#line-1986)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_f4bb53c15b801076).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterWriteFormatCDATA`](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_f810a9ca559ef992)

  CDATA удобные function

  **Форма вызова `xmlTextWriterWriteFormatCDATA`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [xmlwriter.c:2636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=ru#line-2636)

  Источник: [xmlwriter.h:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=ru#line-285) · [Описание LMX: scientific_formats_libxml2.lmx:1421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fscientific_formats_libxml2.lmx&lang=ru#line-1421) · [xmlwriter.h:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=ru#line-289) · [Описание LMX: scientific_formats_libxml2.lmx:1421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fscientific_formats_libxml2.lmx&lang=ru#line-1421)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_f810a9ca559ef992).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterWriteFormatComment`](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_c2766b5505befa70)

  **Форма вызова `xmlTextWriterWriteFormatComment`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [xmlwriter.c:831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=ru#line-831)

  Источник: [xmlwriter.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=ru#line-74) · [Описание LMX: scientific_formats_libxml2.lmx:1422](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fscientific_formats_libxml2.lmx&lang=ru#line-1422) · [xmlwriter.c:826](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=ru#line-826)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_c2766b5505befa70).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterWriteFormatElement`](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_d643f76b34902ffc)

  Удобные function элементов

  **Форма вызова `xmlTextWriterWriteFormatElement`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [xmlwriter.c:2093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=ru#line-2093)

  Источник: [xmlwriter.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=ru#line-104) · [Описание LMX: scientific_formats_libxml2.lmx:1427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fscientific_formats_libxml2.lmx&lang=ru#line-1427) · [xmlwriter.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=ru#line-108) · [Описание LMX: scientific_formats_libxml2.lmx:1427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fscientific_formats_libxml2.lmx&lang=ru#line-1427)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_d643f76b34902ffc).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterWriteFormatElementNS`](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_b81ec6489c863e6f)

  **Форма вызова `xmlTextWriterWriteFormatElementNS`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [xmlwriter.c:2184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=ru#line-2184)

  Источник: [xmlwriter.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=ru#line-124) · [Описание LMX: scientific_formats_libxml2.lmx:1428](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fscientific_formats_libxml2.lmx&lang=ru#line-1428) · [xmlwriter.c:2179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=ru#line-2179)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_b81ec6489c863e6f).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterWriteFormatPI`](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_081eaaf6ea14dce5)

  PI удобные function

  **Форма вызова `xmlTextWriterWriteFormatPI`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [xmlwriter.c:2431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=ru#line-2431)

  Источник: [xmlwriter.h:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=ru#line-256) · [Описание LMX: scientific_formats_libxml2.lmx:1429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fscientific_formats_libxml2.lmx&lang=ru#line-1429) · [xmlwriter.h:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=ru#line-260) · [Описание LMX: scientific_formats_libxml2.lmx:1429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fscientific_formats_libxml2.lmx&lang=ru#line-1429)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_081eaaf6ea14dce5).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterWriteFormatRaw`](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_2f85729d097a805b)

  Текст

  **Форма вызова `xmlTextWriterWriteFormatRaw`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [xmlwriter.c:1246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=ru#line-1246)

  Источник: [xmlwriter.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=ru#line-148) · [Описание LMX: scientific_formats_libxml2.lmx:1430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fscientific_formats_libxml2.lmx&lang=ru#line-1430) · [xmlwriter.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=ru#line-152) · [Описание LMX: scientific_formats_libxml2.lmx:1430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fscientific_formats_libxml2.lmx&lang=ru#line-1430)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_2f85729d097a805b).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterWriteFormatString`](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_d658fc9a698e6d2c)

  **Форма вызова `xmlTextWriterWriteFormatString`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [xmlwriter.c:1364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=ru#line-1364)

  Источник: [xmlwriter.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=ru#line-165) · [Описание LMX: scientific_formats_libxml2.lmx:1431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fscientific_formats_libxml2.lmx&lang=ru#line-1431) · [xmlwriter.c:1359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=ru#line-1359)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_d658fc9a698e6d2c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterWritePI`](../../docs/core_catalog/bindings/document.lm2#L115943)

  Напишите XML PI.

  **Результат:** записанные byte (может быть 0 из-за буферизации) или -1 в случае ошибки

  **Форма вызова [`xmlTextWriterWritePI`](../../docs/core_catalog/bindings/document.lm2#L115943):**

  ```lm2
  document\xml\libxml2\xmlTextWriterWritePI(input_writer input_target input_content)
  ```

  **Реализация C:** [xmlwriter.c:2484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=ru#line-2484)

  Источник: [xmlwriter.c:2475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=ru#line-2475) · [xmlwriter.h:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=ru#line-270) · [Адаптер LMX: document.lm2:115932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-115932)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_ed5c3f84f146df1e).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterWriteRaw`](../../docs/core_catalog/bindings/document.lm2#L115733)

  Напишите необработанный текст XML.

  **Результат:** записанные byte (может быть 0 из-за буферизации) или -1 в случае ошибки

  **Форма вызова [`xmlTextWriterWriteRaw`](../../docs/core_catalog/bindings/document.lm2#L115733):**

  ```lm2
  document\xml\libxml2\xmlTextWriterWriteRaw(input_writer input_content)
  ```

  **Реализация C:** [xmlwriter.c:1350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=ru#line-1350)

  Источник: [xmlwriter.c:1342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=ru#line-1342) · [xmlwriter.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=ru#line-163) · [Адаптер LMX: document.lm2:115708](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-115708)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_001db19dfc4ffded).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterWriteRawLen`](../../docs/core_catalog/bindings/document.lm2#L115885)

  Напишите XML-текст. TODO: а как насчет сущностей и специальных символов??

  **Результат:** записанные byte (может быть 0 из-за буферизации) или -1 в случае ошибки

  **Форма вызова [`xmlTextWriterWriteRawLen`](../../docs/core_catalog/bindings/document.lm2#L115885):**

  ```lm2
  document\xml\libxml2\xmlTextWriterWriteRawLen(input_writer input_content input_len)
  ```

  **Реализация C:** [xmlwriter.c:1298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=ru#line-1298)

  Источник: [xmlwriter.c:1288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=ru#line-1288) · [xmlwriter.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=ru#line-160) · [Адаптер LMX: document.lm2:115874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-115874)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_384f8b7fd1dd37dc).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterWriteString`](../../docs/core_catalog/bindings/document.lm2#L115741)

  Напишите XML-текст.

  **Результат:** записанные byte (может быть 0 из-за буферизации) или -1 в случае ошибки

  **Форма вызова [`xmlTextWriterWriteString`](../../docs/core_catalog/bindings/document.lm2#L115741):**

  ```lm2
  document\xml\libxml2\xmlTextWriterWriteString(input_writer input_content)
  ```

  **Реализация C:** [xmlwriter.c:1417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=ru#line-1417)

  Источник: [xmlwriter.c:1409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=ru#line-1409) · [xmlwriter.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=ru#line-176) · [Адаптер LMX: document.lm2:115708](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-115708)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_eb5942106a8fce7c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterWriteVFormatAttribute`](../../docs/core_catalog/bindings/document.lm2#L115822)

  Напишите форматированный атрибут xml.

  **Результат:** записанные byte (может быть 0 из-за буферизации) или -1 в случае ошибки

  **Форма вызова [`xmlTextWriterWriteVFormatAttribute`](../../docs/core_catalog/bindings/document.lm2#L115822):**

  ```lm2
  document\xml\libxml2\xmlTextWriterWriteVFormatAttribute(input_writer input_name input_format input_argptr)
  ```

  **Реализация C:** [xmlwriter.c:1927](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=ru#line-1927)

  Источник: [xmlwriter.c:1917](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=ru#line-1917) · [xmlwriter.h:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=ru#line-212) · [Адаптер LMX: document.lm2:115809](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-115809)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_c0612086db41bb0d).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterWriteVFormatAttributeNS`](../../docs/core_catalog/bindings/document.lm2#L115986)

  Напишите отформатированный атрибут xml с поддержкой namespace.

  **Результат:** записанные byte (может быть 0 из-за буферизации) или -1 в случае ошибки

  **Форма вызова [`xmlTextWriterWriteVFormatAttributeNS`](../../docs/core_catalog/bindings/document.lm2#L115986):**

  ```lm2
  document\xml\libxml2\xmlTextWriterWriteVFormatAttributeNS(input_writer input_prefix input_name input_namespaceURI input_format input_argptr)
  ```

  **Реализация C:** [xmlwriter.c:2021](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=ru#line-2021)

  Источник: [xmlwriter.c:2009](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=ru#line-2009) · [xmlwriter.h:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=ru#line-230) · [Адаптер LMX: document.lm2:115969](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-115969)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_21c51a6288be8c15).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterWriteVFormatCDATA`](../../docs/core_catalog/bindings/document.lm2#L115562)

  Напишите XML-файл в формате CDATA.

  **Результат:** записанные byte (может быть 0 из-за буферизации) или -1 в случае ошибки

  **Форма вызова [`xmlTextWriterWriteVFormatCDATA`](../../docs/core_catalog/bindings/document.lm2#L115562):**

  ```lm2
  document\xml\libxml2\xmlTextWriterWriteVFormatCDATA(input_writer input_format input_argptr)
  ```

  **Реализация C:** [xmlwriter.c:2659](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=ru#line-2659)

  Источник: [xmlwriter.c:2650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=ru#line-2650) · [xmlwriter.h:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=ru#line-293) · [Адаптер LMX: document.lm2:115551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-115551)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_34ad78704ab11f1b).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterWriteVFormatComment`](../../docs/core_catalog/bindings/document.lm2#L115571)

  Напишите комментарий в формате XML.

  **Результат:** записанные byte (может быть 0 из-за буферизации) или -1 в случае ошибки

  **Форма вызова [`xmlTextWriterWriteVFormatComment`](../../docs/core_catalog/bindings/document.lm2#L115571):**

  ```lm2
  document\xml\libxml2\xmlTextWriterWriteVFormatComment(input_writer input_format input_argptr)
  ```

  **Реализация C:** [xmlwriter.c:854](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=ru#line-854)

  Источник: [xmlwriter.c:845](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=ru#line-845) · [xmlwriter.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=ru#line-78) · [Адаптер LMX: document.lm2:115551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-115551)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_154ae328099b0bc9).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterWriteVFormatElement`](../../docs/core_catalog/bindings/document.lm2#L115852)

  Напишите отформатированный элемент XML.

  **Результат:** записанные byte (может быть 0 из-за буферизации) или -1 в случае ошибки

  **Форма вызова [`xmlTextWriterWriteVFormatElement`](../../docs/core_catalog/bindings/document.lm2#L115852):**

  ```lm2
  document\xml\libxml2\xmlTextWriterWriteVFormatElement(input_writer input_name input_format input_argptr)
  ```

  **Реализация C:** [xmlwriter.c:2118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=ru#line-2118)

  Источник: [xmlwriter.c:2108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=ru#line-2108) · [xmlwriter.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=ru#line-113) · [Адаптер LMX: document.lm2:115809](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-115809)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_f1716460a78ed5bd).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterWriteVFormatElementNS`](../../docs/core_catalog/bindings/document.lm2#L115998)

  Напишите отформатированный элемент XML с поддержкой namespace.

  **Результат:** записанные byte (может быть 0 из-за буферизации) или -1 в случае ошибки

  **Форма вызова [`xmlTextWriterWriteVFormatElementNS`](../../docs/core_catalog/bindings/document.lm2#L115998):**

  ```lm2
  document\xml\libxml2\xmlTextWriterWriteVFormatElementNS(input_writer input_prefix input_name input_namespaceURI input_format input_argptr)
  ```

  **Реализация C:** [xmlwriter.c:2214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=ru#line-2214)

  Источник: [xmlwriter.c:2202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=ru#line-2202) · [xmlwriter.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=ru#line-131) · [Адаптер LMX: document.lm2:115969](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-115969)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_85f6b6be13e9579e).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterWriteVFormatPI`](../../docs/core_catalog/bindings/document.lm2#L115869)

  Напишите XML-файл в формате PI.

  **Результат:** записанные byte (может быть 0 из-за буферизации) или -1 в случае ошибки

  **Форма вызова [`xmlTextWriterWriteVFormatPI`](../../docs/core_catalog/bindings/document.lm2#L115869):**

  ```lm2
  document\xml\libxml2\xmlTextWriterWriteVFormatPI(input_writer input_target input_format input_argptr)
  ```

  **Реализация C:** [xmlwriter.c:2455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=ru#line-2455)

  Источник: [xmlwriter.c:2445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=ru#line-2445) · [xmlwriter.h:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=ru#line-265) · [Адаптер LMX: document.lm2:115856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-115856)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_a417bac402a16d81).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterWriteVFormatRaw`](../../docs/core_catalog/bindings/document.lm2#L115580)

  Напишите форматированный необработанный текст XML.

  **Результат:** записанные byte (может быть 0 из-за буферизации) или -1 в случае ошибки

  **Форма вызова [`xmlTextWriterWriteVFormatRaw`](../../docs/core_catalog/bindings/document.lm2#L115580):**

  ```lm2
  document\xml\libxml2\xmlTextWriterWriteVFormatRaw(input_writer input_format input_argptr)
  ```

  **Реализация C:** [xmlwriter.c:1269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=ru#line-1269)

  Источник: [xmlwriter.c:1260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=ru#line-1260) · [xmlwriter.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=ru#line-156) · [Адаптер LMX: document.lm2:115551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-115551)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_4b35e4024f4f4262).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterWriteVFormatString`](../../docs/core_catalog/bindings/document.lm2#L115589)

  Напишите форматированный текст XML.

  **Результат:** записанные byte (может быть 0 из-за буферизации) или -1 в случае ошибки

  **Форма вызова [`xmlTextWriterWriteVFormatString`](../../docs/core_catalog/bindings/document.lm2#L115589):**

  ```lm2
  document\xml\libxml2\xmlTextWriterWriteVFormatString(input_writer input_format input_argptr)
  ```

  **Реализация C:** [xmlwriter.c:1390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=ru#line-1390)

  Источник: [xmlwriter.c:1381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=ru#line-1381) · [xmlwriter.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=ru#line-170) · [Адаптер LMX: document.lm2:115551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-115551)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_99312b0b5c0d0b41).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

### Каноническое представление

| Аргументы | Назначение и использование |
| --- | --- |
| `doc` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `mode`, `inclusive_ns_prefixes`, `with_comments`, `nodes`, `buf`, `is_visible_callback`, `user_data`, `doc_txt_ptr` | Режим канонизации, список включаемых namespace-префиксов и признак комментариев. Nodes/callback выбирают видимые узлы; buf/doc_txt_ptr получает результат. |

- [`document\xml\xmlC14NDocDumpMemory`](../../docs/core_catalog/bindings/document.lm2#L112025)

  Сбрасывает канонизированное изображение данного документа XML в memory. Подробности см. в "Canonical XML" (http://www.w3.org/TR/xml-c14n)  или "Exclusive XML Canonicalization" (http://www.w3.org/TR/xml-exc-c14n).

  **Результат:** количество byte, записанных в случае успеха, или отрицательное значение в случае неудачи.

  **Форма вызова [`xmlC14NDocDumpMemory`](../../docs/core_catalog/bindings/document.lm2#L112025):**

  ```lm2
  document\xml\libxml2\xmlC14NDocDumpMemory(input_doc input_nodes input_mode input_inclusive_ns_prefixes input_with_comments input_doc_txt_ptr)
  ```

  **Реализация C:** [c14n.c:1949](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fc14n.c&lang=ru#line-1949)

  Источник: [c14n.c:1929](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fc14n.c&lang=ru#line-1929) · [c14n.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fc14n.h&lang=ru#line-69) · [Адаптер LMX: document.lm2:112004](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-112004)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_b99d2abfcb89f538).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Canonical XML (англ.)](https://en.wikipedia.org/wiki/Canonical_XML) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Википедия: XML](https://ru.wikipedia.org/wiki/XML) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlC14NDocSave`](../../docs/core_catalog/bindings/document.lm2#L111999)

  Сбрасывает канонизированное изображение данного документа XML в файл. Подробности см. в "Canonical XML" (http://www.w3.org/TR/xml-c14n)  или "Exclusive XML Canonicalization" (http://www.w3.org/TR/xml-exc-c14n).

  **Результат:** количество byte записанного успеха или отрицательное значение в случае неудачи

  **Форма вызова [`xmlC14NDocSave`](../../docs/core_catalog/bindings/document.lm2#L111999):**

  ```lm2
  document\xml\libxml2\xmlC14NDocSave(input_doc input_nodes input_mode input_inclusive_ns_prefixes input_with_comments input_filename input_compression)
  ```

  **Реализация C:** [c14n.c:2017](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fc14n.c&lang=ru#line-2017)

  Источник: [c14n.c:1995](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fc14n.c&lang=ru#line-1995) · [c14n.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fc14n.h&lang=ru#line-77) · [Адаптер LMX: document.lm2:111976](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-111976)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_ef50975a63be125a).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Canonical XML (англ.)](https://en.wikipedia.org/wiki/Canonical_XML) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Википедия: XML](https://ru.wikipedia.org/wiki/XML) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlC14NDocSaveTo`](../../docs/core_catalog/bindings/document.lm2#L112051)

  Сбрасывает канонизированное изображение данного документа XML в предоставленный buffer. Подробности см. в "Canonical XML" (http://www.w3.org/TR/xml-c14n)  или "Exclusive XML Canonicalization" (http://www.w3.org/TR/xml-exc-c14n).

  **Результат:** неотрицательное значение в случае успеха или отрицательное значение в случае неудачи

  **Форма вызова [`xmlC14NDocSaveTo`](../../docs/core_catalog/bindings/document.lm2#L112051):**

  ```lm2
  document\xml\libxml2\xmlC14NDocSaveTo(input_doc input_nodes input_mode input_inclusive_ns_prefixes input_with_comments input_buf)
  ```

  <a id="worked-capi_dea37c9eaf9b2cb1"></a>
  **Пример на LMX · `xmlC14NDocSaveTo`**

  Сверим ответ `xmlC14NDocSaveTo` с контрольным значением `expected` того же типа.

  ```lm2
  int: observed := document\xml\libxml2\xmlC14NDocSaveTo(doc nodes mode inclusive_ns_prefixes with_comments buf)
  int: matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация C:** [c14n.c:1916](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fc14n.c&lang=ru#line-1916)

  Источник: [c14n.c:1896](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fc14n.c&lang=ru#line-1896) · [c14n.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fc14n.h&lang=ru#line-61) · [Адаптер LMX: document.lm2:112030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-112030)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_dea37c9eaf9b2cb1).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Canonical XML (англ.)](https://en.wikipedia.org/wiki/Canonical_XML) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Википедия: XML](https://ru.wikipedia.org/wiki/XML) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlC14NExecute`](../../docs/core_catalog/bindings/document.lm2#L112308)

  Сбрасывает канонизированное изображение данного документа XML в предоставленный buffer. Подробности см. в "Canonical XML" (http://www.w3.org/TR/xml-c14n)  или "Exclusive XML Canonicalization" (http://www.w3.org/TR/xml-exc-c14n).

  **Результат:** неотрицательное значение в случае успеха или отрицательное значение в случае неудачи

  **Форма вызова [`xmlC14NExecute`](../../docs/core_catalog/bindings/document.lm2#L112308):**

  ```lm2
  document\xml\libxml2\xmlC14NExecute(input_doc input_is_visible_callback input_user_data input_mode input_inclusive_ns_prefixes input_with_comments input_buf)
  ```

  **Реализация C:** [c14n.c:1817](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fc14n.c&lang=ru#line-1817)

  Источник: [c14n.c:1795](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fc14n.c&lang=ru#line-1795) · [c14n.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fc14n.h&lang=ru#line-102) · [Адаптер LMX: document.lm2:112286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-112286)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_1298cc12afd044f4).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Canonical XML (англ.)](https://en.wikipedia.org/wiki/Canonical_XML) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Википедия: XML](https://ru.wikipedia.org/wiki/XML) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

### Сохранение дерева и вывод узла

| Аргументы | Назначение и использование |
| --- | --- |
| `cur`, `ctxt`, `doc`, `node` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `encoding`, `format`, `output`, `buf`, `filename`, `depth`, `options`, `f` | Назначение сериализации: файл, поток или получаемый буфер с длиной. Encoding/format/options задают запись, depth — начальный уровень вывода узла. |

- [`document\xml\xmlBufNodeDump`](../../docs/core_catalog/bindings/document.lm2#L110763)

  Сериализуйте узел XML в узел xmlBuf.

  **Результат:** количество byte, записанных в buffer, в случае ошибки возвращается 0 или `buf` сохраняет ошибку

  **Форма вызова [`xmlBufNodeDump`](../../docs/core_catalog/bindings/document.lm2#L110763):**

  ```lm2
  document\xml\libxml2\xmlBufNodeDump(input_buf input_doc input_cur input_level input_format)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Использует кодировку документа. Если документ не имеет кодировки, используется ASCII без объявления кодировки.

  Обратите внимание, что `format` работает только в том случае, если документ был проанализирован с помощью XML_PARSE_NOBLANKS.

  </details>

  **Реализация C:** [xmlsave.c:2237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlsave.c&lang=ru#line-2237)

  Источник: [xmlsave.c:2218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlsave.c&lang=ru#line-2218) · [tree.h:1366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-1366) · [Адаптер LMX: document.lm2:110748](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-110748)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_5a4ac688324c4399).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlBufferDump`](../../docs/core_catalog/bindings/document.lm2#L109063)

  Дамп buffer в `FILE`.

  **Результат:** количество записанных byte

  **Форма вызова [`xmlBufferDump`](../../docs/core_catalog/bindings/document.lm2#L109063):**

  ```lm2
  document\xml\libxml2\xmlBufferDump(input_file input_buf)
  ```

  **Реализация C:** [buf.c:918](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fbuf.c&lang=ru#line-918)

  Источник: [buf.c:910](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fbuf.c&lang=ru#line-910) · [tree.h:1515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-1515) · [Адаптер LMX: document.lm2:109054](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-109054)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_569cdf7d61562147).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlDebugDumpAttr`](../../docs/core_catalog/bindings/document.lm2#L109041)

  Выводит отладочную информацию для атрибута.

  **Форма вызова [`xmlDebugDumpAttr`](../../docs/core_catalog/bindings/document.lm2#L109041):**

  ```lm2
  document\xml\libxml2\xmlDebugDumpAttr(input_output input_attr input_depth)
  ```

  **Реализация C:** [debugXML.c:1322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FdebugXML.c&lang=ru#line-1322)

  Источник: [debugXML.c:1314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FdebugXML.c&lang=ru#line-1314) · [debugXML.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FdebugXML.h&lang=ru#line-35) · [Адаптер LMX: document.lm2:109032](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-109032)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_62fe382e38060088).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlDebugDumpAttrList`](../../docs/core_catalog/bindings/document.lm2#L109049)

  Выводит отладочную информацию для списка атрибутов.

  **Форма вызова [`xmlDebugDumpAttrList`](../../docs/core_catalog/bindings/document.lm2#L109049):**

  ```lm2
  document\xml\libxml2\xmlDebugDumpAttrList(input_output input_attr input_depth)
  ```

  **Реализация C:** [debugXML.c:1360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FdebugXML.c&lang=ru#line-1360)

  Источник: [debugXML.c:1352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FdebugXML.c&lang=ru#line-1352) · [debugXML.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FdebugXML.h&lang=ru#line-39) · [Адаптер LMX: document.lm2:109032](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-109032)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_1281cf3974d1b511).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlDebugDumpDocument`](../../docs/core_catalog/bindings/document.lm2#L109116)

  Сбрасывает отладочную информацию для документа, она рекурсивная.

  **Форма вызова [`xmlDebugDumpDocument`](../../docs/core_catalog/bindings/document.lm2#L109116):**

  ```lm2
  document\xml\libxml2\xmlDebugDumpDocument(input_output input_doc)
  ```

  **Реализация C:** [debugXML.c:1461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FdebugXML.c&lang=ru#line-1461)

  Источник: [debugXML.c:1454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FdebugXML.c&lang=ru#line-1454) · [debugXML.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FdebugXML.h&lang=ru#line-58) · [Адаптер LMX: document.lm2:109109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-109109)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_5804733e2d982c49).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlDebugDumpDocumentHead`](../../docs/core_catalog/bindings/document.lm2#L109123)

  Сбрасывает отладочную информацию, касающуюся документа, не рекурсивно.

  **Форма вызова [`xmlDebugDumpDocumentHead`](../../docs/core_catalog/bindings/document.lm2#L109123):**

  ```lm2
  document\xml\libxml2\xmlDebugDumpDocumentHead(input_output input_doc)
  ```

  **Реализация C:** [debugXML.c:1441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FdebugXML.c&lang=ru#line-1441)

  Источник: [debugXML.c:1434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FdebugXML.c&lang=ru#line-1434) · [debugXML.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FdebugXML.h&lang=ru#line-55) · [Адаптер LMX: document.lm2:109109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-109109)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_8499191bfa6a5041).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlDebugDumpNode`](../../docs/core_catalog/bindings/document.lm2#L109186)

  Сбрасывает отладочную информацию для узла элемента, это рекурсивно.

  **Форма вызова [`xmlDebugDumpNode`](../../docs/core_catalog/bindings/document.lm2#L109186):**

  ```lm2
  document\xml\libxml2\xmlDebugDumpNode(input_output input_node input_depth)
  ```

  **Реализация C:** [debugXML.c:1400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FdebugXML.c&lang=ru#line-1400)

  Источник: [debugXML.c:1392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FdebugXML.c&lang=ru#line-1392) · [debugXML.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FdebugXML.h&lang=ru#line-47) · [Адаптер LMX: document.lm2:109177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-109177)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_0ca8cca5ccff6143).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlDebugDumpNodeList`](../../docs/core_catalog/bindings/document.lm2#L109194)

  Сбрасывает отладочную информацию для списка узлов элемента, это рекурсивно

  **Форма вызова [`xmlDebugDumpNodeList`](../../docs/core_catalog/bindings/document.lm2#L109194):**

  ```lm2
  document\xml\libxml2\xmlDebugDumpNodeList(input_output input_node input_depth)
  ```

  **Реализация C:** [debugXML.c:1421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FdebugXML.c&lang=ru#line-1421)

  Источник: [debugXML.c:1413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FdebugXML.c&lang=ru#line-1413) · [debugXML.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FdebugXML.h&lang=ru#line-51) · [Адаптер LMX: document.lm2:109177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-109177)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_10fd7f3a7f3b55bb).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlDebugDumpOneNode`](../../docs/core_catalog/bindings/document.lm2#L109202)

  Сбрасывает отладочную информацию для узла элемента, она не является рекурсивной.

  **Форма вызова [`xmlDebugDumpOneNode`](../../docs/core_catalog/bindings/document.lm2#L109202):**

  ```lm2
  document\xml\libxml2\xmlDebugDumpOneNode(input_output input_node input_depth)
  ```

  **Реализация C:** [debugXML.c:1380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FdebugXML.c&lang=ru#line-1380)

  Источник: [debugXML.c:1372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FdebugXML.c&lang=ru#line-1372) · [debugXML.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FdebugXML.h&lang=ru#line-43) · [Адаптер LMX: document.lm2:109177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-109177)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_d326aa55083b7c46).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlDebugDumpString`](../../docs/core_catalog/bindings/document.lm2#L109027)

  Стандартные процедуры дампа.

  **Форма вызова [`xmlDebugDumpString`](../../docs/core_catalog/bindings/document.lm2#L109027):**

  ```lm2
  document\xml\libxml2\xmlDebugDumpString(input_output input_str)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Сбрасывает информацию о string, при необходимости укорачивает ее

  </details>

  **Реализация C:** [debugXML.c:1292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FdebugXML.c&lang=ru#line-1292)

  Источник: [debugXML.c:1285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FdebugXML.c&lang=ru#line-1285) · [debugXML.h:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FdebugXML.h&lang=ru#line-28) · [Адаптер LMX: document.lm2:109020](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-109020)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_9278adc48fe1e69e).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlDocDump`](../../docs/core_catalog/bindings/document.lm2#L109091)

  Сериализуйте документ XML в `FILE`.

  **Результат:** количество записанных byte или -1 в случае сбоя.

  **Форма вызова [`xmlDocDump`](../../docs/core_catalog/bindings/document.lm2#L109091):**

  ```lm2
  document\xml\libxml2\xmlDocDump(input_f input_cur)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Использует кодировку документа. Если документ не имеет кодировки, используется ASCII без объявления кодировки.

  </details>

  **Реализация C:** [xmlsave.c:2545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlsave.c&lang=ru#line-2545)

  Источник: [xmlsave.c:2534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlsave.c&lang=ru#line-2534) · [tree.h:1352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-1352) · [Адаптер LMX: document.lm2:109082](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-109082)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_10457cc8f1ff0594).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlDocDumpFormatMemory`](../../docs/core_catalog/bindings/document.lm2#L111864)

  Экономия.

  **Форма вызова [`xmlDocDumpFormatMemory`](../../docs/core_catalog/bindings/document.lm2#L111864):**

  ```lm2
  document\xml\libxml2\xmlDocDumpFormatMemory(input_cur input_mem input_size input_format)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  То же, что #xmlDocDumpFormatMemoryEnc с `encoding`, установленным на NULL.

  </details>

  **Реализация C:** [xmlsave.c:2484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlsave.c&lang=ru#line-2484)

  Источник: [xmlsave.c:2474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlsave.c&lang=ru#line-2474) · [tree.h:1324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-1324) · [Адаптер LMX: document.lm2:111853](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-111853)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_55568629a1123f38).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlDocDumpFormatMemoryEnc`](../../docs/core_catalog/bindings/document.lm2#L111848)

  Сериализуйте документ XML в memory.

  **Форма вызова [`xmlDocDumpFormatMemoryEnc`](../../docs/core_catalog/bindings/document.lm2#L111848):**

  ```lm2
  document\xml\libxml2\xmlDocDumpFormatMemoryEnc(input_out_doc input_doc_txt_ptr input_doc_txt_len input_txt_encoding input_format)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если `encoding` — NULL, используется кодировка документа. Если документ не имеет кодировки, он сериализуется как ASCII без объявления кодировки.

  Вызвавший эту function должен освободить возвращаемую memory с помощью #xmlFree.

  Обратите внимание, что `format` работает только в том случае, если документ был проанализирован с помощью XML_PARSE_NOBLANKS.

  </details>

  **Реализация C:** [xmlsave.c:2427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlsave.c&lang=ru#line-2427)

  Источник: [xmlsave.c:2406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlsave.c&lang=ru#line-2406) · [tree.h:1342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-1342) · [Адаптер LMX: document.lm2:111835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-111835)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_b92e08624b4ddde3).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlDocDumpMemory`](../../docs/core_catalog/bindings/document.lm2#L111814)

  То же, что #xmlDocDumpFormatMemoryEnc, где для `encoding` установлено значение NULL, а для `format` установлено значение 0.

  **Форма вызова [`xmlDocDumpMemory`](../../docs/core_catalog/bindings/document.lm2#L111814):**

  ```lm2
  document\xml\libxml2\xmlDocDumpMemory(input_cur input_mem input_size)
  ```

  **Реализация C:** [xmlsave.c:2470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlsave.c&lang=ru#line-2470)

  Источник: [xmlsave.c:2461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlsave.c&lang=ru#line-2461) · [tree.h:1333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-1333) · [Адаптер LMX: document.lm2:111805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-111805)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_222a2d00e72756f3).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlDocDumpMemoryEnc`](../../docs/core_catalog/bindings/document.lm2#L111830)

  То же, что #xmlDocDumpFormatMemoryEnc с `format`, установленным на 0.

  **Форма вызова [`xmlDocDumpMemoryEnc`](../../docs/core_catalog/bindings/document.lm2#L111830):**

  ```lm2
  document\xml\libxml2\xmlDocDumpMemoryEnc(input_out_doc input_doc_txt_ptr input_doc_txt_len input_txt_encoding)
  ```

  **Реализация C:** [xmlsave.c:2498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlsave.c&lang=ru#line-2498)

  Источник: [xmlsave.c:2488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlsave.c&lang=ru#line-2488) · [tree.h:1337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-1337) · [Адаптер LMX: document.lm2:111819](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-111819)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_b5c48b4fa67bf984).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlDocFormatDump`](../../docs/core_catalog/bindings/document.lm2#L109146)

  Сериализуйте документ XML в `FILE`.

  **Результат:** количество записанных byte или -1 в случае сбоя.

  **Форма вызова [`xmlDocFormatDump`](../../docs/core_catalog/bindings/document.lm2#L109146):**

  ```lm2
  document\xml\libxml2\xmlDocFormatDump(input_f input_cur input_format)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Использует кодировку документа. Если документ не имеет кодировки, используется ASCII без объявления кодировки.

  Обратите внимание, что `format` работает только в том случае, если документ был проанализирован с помощью XML_PARSE_NOBLANKS.

  </details>

  **Реализация C:** [xmlsave.c:2519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlsave.c&lang=ru#line-2519)

  Источник: [xmlsave.c:2504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlsave.c&lang=ru#line-2504) · [tree.h:1348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-1348) · [Адаптер LMX: document.lm2:109135](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-109135)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_aa5faef366f0e075).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlElemDump`](../../docs/core_catalog/bindings/document.lm2#L109160)

  Сериализуйте узел XML в узел `FILE`.

  **Форма вызова [`xmlElemDump`](../../docs/core_catalog/bindings/document.lm2#L109160):**

  ```lm2
  document\xml\libxml2\xmlElemDump(input_f input_doc input_cur)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Использует кодировку документа. Если документ не имеет кодировки, используется ASCII без объявления кодировки.

  </details>

  **Реализация C:** [xmlsave.c:2286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlsave.c&lang=ru#line-2286)

  Источник: [xmlsave.c:2275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlsave.c&lang=ru#line-2275) · [tree.h:1355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-1355) · [Адаптер LMX: document.lm2:109151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-109151)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_a9268995096e8c44).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlMemoryDump`](../../docs/core_catalog/bindings/document.lm2#L116937)

  **Форма вызова [`xmlMemoryDump`](../../docs/core_catalog/bindings/document.lm2#L116937):**

  ```lm2
  document\xml\libxml2\xmlMemoryDump()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарела: эта функция была удалена.

  </details>

  **Реализация C:** [xmlmemory.c:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlmemory.c&lang=ru#line-342)

  Источник: [xmlmemory.c:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlmemory.c&lang=ru#line-338) · [xmlmemory.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlmemory.h&lang=ru#line-176) · [Адаптер LMX: document.lm2:116874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-116874)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_d20656f54fc31940).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNodeDump`](../../docs/core_catalog/bindings/document.lm2#L110977)

  Сериализуйте узел XML в узел xmlBuffer.

  **Результат:** количество byte записанных в buffer или -1 в случае ошибки

  **Форма вызова [`xmlNodeDump`](../../docs/core_catalog/bindings/document.lm2#L110977):**

  ```lm2
  document\xml\libxml2\xmlNodeDump(input_buf input_doc input_cur input_level input_format)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Использует кодировку документа. Если документ не имеет кодировки, используется ASCII без объявления кодировки.

  Обратите внимание, что `format` работает только в том случае, если документ был проанализирован с помощью XML_PARSE_NOBLANKS.

  Поскольку здесь используются structure xmlBuffer, они ограничены 2 ГБ и несколько устарели, вместо этого используйте #xmlNodeDumpOutput.

  </details>

  **Реализация C:** [xmlsave.c:2195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlsave.c&lang=ru#line-2195)

  Источник: [xmlsave.c:2175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlsave.c&lang=ru#line-2175) · [tree.h:1372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-1372) · [Адаптер LMX: document.lm2:110962](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-110962)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_f1031107e374fdf2).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNodeDumpOutput`](../../docs/core_catalog/bindings/document.lm2#L113535)

  Сериализуйте узел XML в output buffer.

  **Форма вызова [`xmlNodeDumpOutput`](../../docs/core_catalog/bindings/document.lm2#L113535):**

  ```lm2
  document\xml\libxml2\xmlNodeDumpOutput(input_buf input_doc input_cur input_level input_format input_encoding)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если `encoding` — NULL, используется кодировка документа. Если документ не имеет кодировки, он сериализуется как ASCII без объявления кодировки.

  Обратите внимание, что `format` работает только в том случае, если документ был проанализирован с помощью XML_PARSE_NOBLANKS.

  </details>

  **Реализация C:** [xmlsave.c:2332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlsave.c&lang=ru#line-2332)

  Источник: [xmlsave.c:2314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlsave.c&lang=ru#line-2314) · [tree.h:1388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-1388) · [Адаптер LMX: document.lm2:113520](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-113520)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_e0753e9d235098bf).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSaveClose`](../../docs/core_catalog/bindings/document.lm2#L119735)

  Закройте context сохранения документа, т. е. убедитесь, что весь буферизованный ввод обработан, и освободите структуру context.

  **Результат:** количество записанных byte или -1 в случае ошибки.

  **Форма вызова [`xmlSaveClose`](../../docs/core_catalog/bindings/document.lm2#L119735):**

  ```lm2
  document\xml\libxml2\xmlSaveClose(input_ctxt)
  ```

  **Реализация C:** [xmlsave.c:2053](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlsave.c&lang=ru#line-2053)

  Источник: [xmlsave.c:2045](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlsave.c&lang=ru#line-2045) · [xmlsave.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlsave.h&lang=ru#line-124) · [Адаптер LMX: document.lm2:119727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-119727)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_c841f1c4e5deccbd).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSaveDoc`](../../docs/core_catalog/bindings/document.lm2#L114945)

  Сериализовать документ.

  **Результат:** 0 в случае успеха или -1 в случае ошибки.

  **Форма вызова [`xmlSaveDoc`](../../docs/core_catalog/bindings/document.lm2#L114945):**

  ```lm2
  document\xml\libxml2\xmlSaveDoc(input_ctxt input_doc)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если context сохранения не имеет кодировки, используется кодировка документа. Если документ не имеет кодировки, используется ASCII без объявления кодировки.

  </details>

  **Реализация C:** [xmlsave.c:1958](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlsave.c&lang=ru#line-1958)

  Источник: [xmlsave.c:1946](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlsave.c&lang=ru#line-1946) · [xmlsave.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlsave.h&lang=ru#line-115) · [Адаптер LMX: document.lm2:114936](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-114936)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_0860dfe99e9ce1f8).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSaveFile`](../../docs/core_catalog/bindings/document.lm2#L108690)

  То же, что #xmlSaveFormatFileEnc, где для `encoding` установлено значение NULL, а для `format` установлено значение 0.

  **Результат:** количество записанных byte или -1 в случае сбоя.

  **Форма вызова [`xmlSaveFile`](../../docs/core_catalog/bindings/document.lm2#L108690):**

  ```lm2
  document\xml\libxml2\xmlSaveFile(input_filename input_cur)
  ```

  **Реализация C:** [xmlsave.c:2676](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlsave.c&lang=ru#line-2676)

  Источник: [xmlsave.c:2667](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlsave.c&lang=ru#line-2667) · [tree.h:1359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-1359) · [Адаптер LMX: document.lm2:108681](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-108681)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_e417947c678b84e7).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSaveFileEnc`](../../docs/core_catalog/bindings/document.lm2#L108706)

  То же, что #xmlSaveFormatFileEnc с `format`, установленным на 0.

  **Результат:** количество записанных byte или -1 в случае сбоя.

  **Форма вызова [`xmlSaveFileEnc`](../../docs/core_catalog/bindings/document.lm2#L108706):**

  ```lm2
  document\xml\libxml2\xmlSaveFileEnc(input_filename input_cur input_encoding)
  ```

  **Реализация C:** [xmlsave.c:2650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlsave.c&lang=ru#line-2650)

  Источник: [xmlsave.c:2641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlsave.c&lang=ru#line-2641) · [tree.h:1402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-1402) · [Адаптер LMX: document.lm2:108695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-108695)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_1f7221852e4dbe1f).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSaveFileTo`](../../docs/core_catalog/bindings/document.lm2#L113497)

  То же, что #xmlSaveFormatFileTo с `format`, установленным на 0.

  **Результат:** количество записанных byte или -1 в случае сбоя.

  **Форма вызова [`xmlSaveFileTo`](../../docs/core_catalog/bindings/document.lm2#L113497):**

  ```lm2
  document\xml\libxml2\xmlSaveFileTo(input_buf input_cur input_encoding)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  предупреждение: это вызывает #xmlOutputBufferClose и освобождает `buf`.

  </details>

  **Реализация C:** [xmlsave.c:2560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlsave.c&lang=ru#line-2560)

  Источник: [xmlsave.c:2549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlsave.c&lang=ru#line-2549) · [tree.h:1379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-1379) · [Адаптер LMX: document.lm2:113486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-113486)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_b8fcfc7bcf1b268e).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSaveFinish`](../../docs/core_catalog/bindings/document.lm2#L119754)

  Закройте context сохранения документа, т. е. убедитесь, что весь буферизованный ввод обработан, и освободите структуру context.

  **Результат:** код xmlParserErrors.

  **Форма вызова [`xmlSaveFinish`](../../docs/core_catalog/bindings/document.lm2#L119754):**

  ```lm2
  document\xml\libxml2\xmlSaveFinish(input_ctxt)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  с: 2.13.0

  </details>

  **Реализация C:** [xmlsave.c:2073](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlsave.c&lang=ru#line-2073)

  Источник: [xmlsave.c:2063](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlsave.c&lang=ru#line-2063) · [xmlsave.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlsave.h&lang=ru#line-126) · [Адаптер LMX: document.lm2:119746](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-119746)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_9cbd0f4e2ef75c21).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSaveFlush`](../../docs/core_catalog/bindings/document.lm2#L119742)

  Очистите context сохранения документа, т. е. убедитесь, что весь буферизованный ввод был обработан.

  **Результат:** количество записанных byte или -1 в случае ошибки.

  **Форма вызова [`xmlSaveFlush`](../../docs/core_catalog/bindings/document.lm2#L119742):**

  ```lm2
  document\xml\libxml2\xmlSaveFlush(input_ctxt)
  ```

  **Реализация C:** [xmlsave.c:2038](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlsave.c&lang=ru#line-2038)

  Источник: [xmlsave.c:2030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlsave.c&lang=ru#line-2030) · [xmlsave.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlsave.h&lang=ru#line-122) · [Адаптер LMX: document.lm2:119727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-119727)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_2b2ad0aba5e8f3dd).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSaveFormatFile`](../../docs/core_catalog/bindings/document.lm2#L108741)

  То же, что #xmlSaveFormatFileEnc с `encoding`, установленным на NULL.

  **Результат:** количество записанных byte или -1 в случае сбоя.

  **Форма вызова [`xmlSaveFormatFile`](../../docs/core_catalog/bindings/document.lm2#L108741):**

  ```lm2
  document\xml\libxml2\xmlSaveFormatFile(input_filename input_cur input_format)
  ```

  **Реализация C:** [xmlsave.c:2663](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlsave.c&lang=ru#line-2663)

  Источник: [xmlsave.c:2654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlsave.c&lang=ru#line-2654) · [tree.h:1362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-1362) · [Адаптер LMX: document.lm2:108730](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-108730)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_bed783019d5354bf).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSaveFormatFileEnc`](../../docs/core_catalog/bindings/document.lm2#L108725)

  Сериализуйте документ XML в файл, используя заданную кодировку. Если `filename` равен `"-"`, используется стандартный вывод. Это потенциально небезопасно и может быть изменено в будущей версии.

  **Результат:** количество записанных byte или -1 в случае ошибки.

  **Форма вызова [`xmlSaveFormatFileEnc`](../../docs/core_catalog/bindings/document.lm2#L108725):**

  ```lm2
  document\xml\libxml2\xmlSaveFormatFileEnc(input_filename input_cur input_encoding input_format)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если `encoding` — NULL, используется кодировка документа. Если документ не имеет кодировки, он сериализуется как ASCII без объявления кодировки.

  Обратите внимание, что `format` работает только в том случае, если документ был проанализирован с помощью XML_PARSE_NOBLANKS.

  </details>

  **Реализация C:** [xmlsave.c:2619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlsave.c&lang=ru#line-2619)

  Источник: [xmlsave.c:2600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlsave.c&lang=ru#line-2600) · [tree.h:1396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-1396) · [Адаптер LMX: document.lm2:108711](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-108711)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_a8d941351233f38e).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSaveFormatFileTo`](../../docs/core_catalog/bindings/document.lm2#L113515)

  Сериализуйте документ XML в output buffer.

  **Результат:** количество записанных byte или -1 в случае сбоя.

  **Форма вызова [`xmlSaveFormatFileTo`](../../docs/core_catalog/bindings/document.lm2#L113515):**

  ```lm2
  document\xml\libxml2\xmlSaveFormatFileTo(input_buf input_cur input_encoding input_format)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если output buffer уже использует кодировку (не по умолчанию), `encoding` игнорируется. Если output buffer не имеет кодировки и `encoding` — NULL, используется кодировка документа или ASCII без объявления кодировки.

  Обратите внимание, что `format` работает только в том случае, если документ был проанализирован с помощью XML_PARSE_NOBLANKS.

  предупреждение: это вызывает #xmlOutputBufferClose и освобождает `buf`.

  </details>

  **Реализация C:** [xmlsave.c:2584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlsave.c&lang=ru#line-2584)

  Источник: [xmlsave.c:2564](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlsave.c&lang=ru#line-2564) · [tree.h:1383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-1383) · [Адаптер LMX: document.lm2:113502](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-113502)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_f1e1acc8ab5f5dda).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSaveSetAttrEscape`](../../docs/core_catalog/bindings/document.lm2#L114971)

  **Форма вызова [`xmlSaveSetAttrEscape`](../../docs/core_catalog/bindings/document.lm2#L114971):**

  ```lm2
  document\xml\libxml2\xmlSaveSetAttrEscape(input_ctxt input_escape)
  ```

  **Реализация C:** [xmlsave.c:2119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlsave.c&lang=ru#line-2119)

  Источник: [xmlsave.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlsave.h&lang=ru#line-136) · [Адаптер LMX: document.lm2:114964](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-114964)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_415120cae7ab856c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSaveSetEscape`](../../docs/core_catalog/bindings/document.lm2#L114979)

  Установите пользовательскую function экранирования, которая будет использоваться для текста в содержимом элемента.

  **Результат:** 0 в случае успеха или -1 в случае ошибки.

  **Форма вызова [`xmlSaveSetEscape`](../../docs/core_catalog/bindings/document.lm2#L114979):**

  ```lm2
  document\xml\libxml2\xmlSaveSetEscape(input_ctxt input_escape)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарело: не использовать.

  </details>

  **Реализация C:** [xmlsave.c:2102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlsave.c&lang=ru#line-2102)

  Источник: [xmlsave.c:2091](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlsave.c&lang=ru#line-2091) · [xmlsave.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlsave.h&lang=ru#line-132) · [Адаптер LMX: document.lm2:114964](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-114964)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_93d699c67bc6b0e0).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSaveSetIndentString`](../../docs/core_catalog/bindings/document.lm2#L114931)

  Устанавливает string отступа.

  **Результат:** 0 в случае успеха, -1, если string NULL пуста или слишком длинна.

  **Форма вызова [`xmlSaveSetIndentString`](../../docs/core_catalog/bindings/document.lm2#L114931):**

  ```lm2
  document\xml\libxml2\xmlSaveSetIndentString(input_ctxt input_indent)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  с: 2.14.0

  </details>

  **Реализация C:** [xmlsave.c:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlsave.c&lang=ru#line-126)

  Источник: [xmlsave.c:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlsave.c&lang=ru#line-116) · [xmlsave.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlsave.h&lang=ru#line-128) · [Адаптер LMX: document.lm2:114922](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-114922)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_180810aff79fbe27).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSaveToBuffer`](../../docs/core_catalog/bindings/document.lm2#L110818)

  Создайте документ, сохраняющий context, сериализуемый в buffer с заданной кодировкой и параметрами.

  **Результат:** новый context сериализации или NULL в случае ошибки.

  **Форма вызова [`xmlSaveToBuffer`](../../docs/core_catalog/bindings/document.lm2#L110818):**

  ```lm2
  document\xml\libxml2\xmlSaveToBuffer(input_buffer input_encoding input_options)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если `encoding` — NULL, #xmlSaveDoc использует кодировку документа, а #xmlSaveTree использует UTF-8.

  . Эта function не позволяет отличить неподдерживаемые ошибки кодирования от неудачного выделения memory.

  </details>

  **Реализация C:** [xmlsave.c:1896](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlsave.c&lang=ru#line-1896)

  Источник: [xmlsave.c:1879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlsave.c&lang=ru#line-1879) · [xmlsave.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlsave.h&lang=ru#line-103) · [Адаптер LMX: document.lm2:110807](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-110807)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_8b07baa831618539).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSaveToFd`](../../docs/core_catalog/bindings/document.lm2#L108934)

  Создайте документ, сохраняя context, сериализуя его в file descriptor с заданной кодировкой и параметрами.

  **Результат:** новый context сериализации или NULL в случае ошибки.

  **Форма вызова [`xmlSaveToFd`](../../docs/core_catalog/bindings/document.lm2#L108934):**

  ```lm2
  document\xml\libxml2\xmlSaveToFd(input_fd input_encoding input_options)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если `encoding` — NULL, #xmlSaveDoc использует кодировку документа, а #xmlSaveTree использует UTF-8.

  . Эта function не позволяет отличить неподдерживаемые ошибки кодирования от неудачного выделения memory.

  </details>

  **Реализация C:** [xmlsave.c:1831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlsave.c&lang=ru#line-1831)

  Источник: [xmlsave.c:1815](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlsave.c&lang=ru#line-1815) · [xmlsave.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlsave.h&lang=ru#line-94) · [Адаптер LMX: document.lm2:108923](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-108923)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_52656886fb11136a).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSaveToFilename`](../../docs/core_catalog/bindings/document.lm2#L108271)

  Создайте документ, сохраняющий context, сериализующий имя файла с указанной кодировкой и параметрами.

  **Результат:** новый context сериализации или NULL в случае ошибки.

  **Форма вызова [`xmlSaveToFilename`](../../docs/core_catalog/bindings/document.lm2#L108271):**

  ```lm2
  document\xml\libxml2\xmlSaveToFilename(input_filename input_encoding input_options)
  ```

  <a id="worked-capi_a38d72ab1a75df72"></a>
  **Пример на LMX · `xmlSaveToFilename`**

  Сохраним адрес, возвращённый `xmlSaveToFilename`, и проверим его перед обращением к данным.

  ```lm2
  @document\xml\libxml2\xmlSaveCtxt: address := document\xml\libxml2\xmlSaveToFilename(filename encoding options)
  int: hasAddress := address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если `encoding` — NULL, #xmlSaveDoc использует кодировку документа, а #xmlSaveTree использует UTF-8.

  . Эта function не позволяет отличить неподдерживаемые ошибки кодирования от неудачного выделения memory.

  </details>

  **Реализация C:** [xmlsave.c:1862](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlsave.c&lang=ru#line-1862)

  Источник: [xmlsave.c:1846](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlsave.c&lang=ru#line-1846) · [xmlsave.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlsave.h&lang=ru#line-98) · [Адаптер LMX: document.lm2:108260](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-108260)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_a38d72ab1a75df72).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSaveToIO`](../../docs/core_catalog/bindings/document.lm2#L116821)

  Создайте документ, сохраняющий context, сериализуемый в file descriptor с заданной кодировкой и параметрами.

  **Результат:** новый context сериализации или NULL в случае ошибки.

  **Форма вызова [`xmlSaveToIO`](../../docs/core_catalog/bindings/document.lm2#L116821):**

  ```lm2
  document\xml\libxml2\xmlSaveToIO(input_iowrite input_ioclose input_ioctx input_encoding input_options)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если `encoding` — NULL, #xmlSaveDoc использует кодировку документа, а #xmlSaveTree использует UTF-8.

  . Эта function не позволяет отличить неподдерживаемые ошибки кодирования от неудачного выделения memory.

  </details>

  **Реализация C:** [xmlsave.c:1929](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlsave.c&lang=ru#line-1929)

  Источник: [xmlsave.c:1911](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlsave.c&lang=ru#line-1911) · [xmlsave.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlsave.h&lang=ru#line-108) · [Адаптер LMX: document.lm2:116806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-116806)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_37b5b089d6a2777c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSaveTree`](../../docs/core_catalog/bindings/document.lm2#L114959)

  Сериализация поддерева начинается.

  **Результат:** 0 в случае успеха или -1 в случае ошибки.

  **Форма вызова [`xmlSaveTree`](../../docs/core_catalog/bindings/document.lm2#L114959):**

  ```lm2
  document\xml\libxml2\xmlSaveTree(input_ctxt input_node)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если context сохранения не имеет кодировки, используется UTF-8..

  </details>

  **Реализация C:** [xmlsave.c:1978](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlsave.c&lang=ru#line-1978)

  Источник: [xmlsave.c:1968](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlsave.c&lang=ru#line-1968) · [xmlsave.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlsave.h&lang=ru#line-118) · [Адаптер LMX: document.lm2:114950](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-114950)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_261239023c73e34b).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSaveUri`](../../docs/core_catalog/bindings/document.lm2#L120316)

  Сохраните URI как экранированную string.

  **Результат:** новая string (которая будет освобождена вызывающим абонентом)

  **Форма вызова [`xmlSaveUri`](../../docs/core_catalog/bindings/document.lm2#L120316):**

  ```lm2
  document\xml\libxml2\xmlSaveUri(input_uri)
  ```

  **Реализация C:** [uri.c:1095](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Furi.c&lang=ru#line-1095)

  Источник: [uri.c:1088](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Furi.c&lang=ru#line-1088) · [uri.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Furi.h&lang=ru#line-80) · [Адаптер LMX: document.lm2:120309](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-120309)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_cb287e5237da073a).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: URI](https://ru.wikipedia.org/wiki/URI) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

### Выходные буферы и обработчики

| Аргументы | Назначение и использование |
| --- | --- |
| `ioctx`, `URI`, `fd`, `file`, `buffer`, `len`, `matchFunc`, `openFunc` | Ресурс ввода-вывода и callbacks его открытия, чтения/записи и закрытия. Буфер сопровождается длиной, context/ioctx связывает вызовы одного ресурса. |
| `out`, `encoder`, `str`, `func`, `buf`, `compression`, `escaping` | Выходной XML-буфер, преобразователь кодировки и текст; escaping/func выбирает обработку специальных символов, compression — уровень сжатия файлового вывода. |

- [`document\xml\xmlAllocOutputBuffer`](../../docs/core_catalog/bindings/document.lm2#L118313)

  Создайте буферизованный вывод синтаксического анализатора

  **Результат:** новый вывод parser или NULL

  **Форма вызова [`xmlAllocOutputBuffer`](../../docs/core_catalog/bindings/document.lm2#L118313):**

  ```lm2
  document\xml\libxml2\xmlAllocOutputBuffer(input_encoder)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Потребляет `encoder`, но не в случае ошибки.

  </details>

  **Реализация C:** [xmlIO.c:1367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=ru#line-1367)

  Источник: [xmlIO.c:1358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=ru#line-1358) · [xmlIO.h:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxmlIO.h&lang=ru#line-260) · [Адаптер LMX: document.lm2:118306](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-118306)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_73b04a39def6ae26).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCleanupOutputCallbacks`](../../docs/core_catalog/bindings/document.lm2#L117152)

  Интерфейсы вывода

  **Форма вызова [`xmlCleanupOutputCallbacks`](../../docs/core_catalog/bindings/document.lm2#L117152):**

  ```lm2
  document\xml\libxml2\xmlCleanupOutputCallbacks()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  очищает всю выходную таблицу callback. сюда входят встроенные callback ввода-вывода.

  </details>

  **Реализация C:** [xmlIO.c:2916](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=ru#line-2916)

  Источник: [xmlIO.c:2911](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=ru#line-2911) · [xmlIO.h:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxmlIO.h&lang=ru#line-250) · [Адаптер LMX: document.lm2:117135](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-117135)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_f4e97c1d4329d480).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlOutputBufferClose`](../../docs/core_catalog/bindings/document.lm2#L119001)

  очищает и закрывает выходной канал ввода-вывода и освобождает все связанные ресурсы

  **Результат:** количество записанных byte или отрицательный код xmlParserErrors в случае ошибки.

  **Форма вызова [`xmlOutputBufferClose`](../../docs/core_catalog/bindings/document.lm2#L119001):**

  ```lm2
  document\xml\libxml2\xmlOutputBufferClose(input_out)
  ```

  **Реализация C:** [xmlIO.c:1442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=ru#line-1442)

  Источник: [xmlIO.c:1433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=ru#line-1433) · [xmlIO.h:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxmlIO.h&lang=ru#line-306) · [Адаптер LMX: document.lm2:118994](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-118994)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_db934eeb98f96844).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlOutputBufferCreateBuffer`](../../docs/core_catalog/bindings/document.lm2#L110942)

  Создайте буферизованный вывод для постепенного сохранения в xmlBuffer.

  **Результат:** новый вывод parser или NULL

  **Форма вызова [`xmlOutputBufferCreateBuffer`](../../docs/core_catalog/bindings/document.lm2#L110942):**

  ```lm2
  document\xml\libxml2\xmlOutputBufferCreateBuffer(input_buffer input_encoder)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Потребляет `encoder`, но не в случае ошибки.

  </details>

  **Реализация C:** [xmlIO.c:1805](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=ru#line-1805)

  Источник: [xmlIO.c:1795](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=ru#line-1795) · [xmlIO.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxmlIO.h&lang=ru#line-272) · [Адаптер LMX: document.lm2:110933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-110933)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_7f75335fb3259095).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlOutputBufferCreateFd`](../../docs/core_catalog/bindings/document.lm2#L108948)

  Создайте буферизованный вывод для постепенного сохранения в file descriptor.

  **Результат:** новый вывод parser или NULL

  **Форма вызова [`xmlOutputBufferCreateFd`](../../docs/core_catalog/bindings/document.lm2#L108948):**

  ```lm2
  document\xml\libxml2\xmlOutputBufferCreateFd(input_fd input_encoder)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Потребляет `encoder`, но не в случае ошибки.

  </details>

  **Реализация C:** [xmlIO.c:2072](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=ru#line-2072)

  Источник: [xmlIO.c:2061](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=ru#line-2061) · [xmlIO.h:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxmlIO.h&lang=ru#line-276) · [Адаптер LMX: document.lm2:108939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-108939)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_fded63219b9b0f2c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlOutputBufferCreateFile`](../../docs/core_catalog/bindings/document.lm2#L109077)

  Создайте буферизованный вывод для постепенного сохранения в буферизованный ввод-вывод C `FILE *`.

  **Результат:** новый вывод parser или NULL

  **Форма вызова [`xmlOutputBufferCreateFile`](../../docs/core_catalog/bindings/document.lm2#L109077):**

  ```lm2
  document\xml\libxml2\xmlOutputBufferCreateFile(input_file input_encoder)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Потребляет `encoder`, но не в случае ошибки.

  </details>

  **Реализация C:** [xmlIO.c:1778](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=ru#line-1778)

  Источник: [xmlIO.c:1767](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=ru#line-1767) · [xmlIO.h:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxmlIO.h&lang=ru#line-268) · [Адаптер LMX: document.lm2:109068](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-109068)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_d854bcf78f18bcfe).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlOutputBufferCreateFilename`](../../docs/core_catalog/bindings/document.lm2#L108676)

  **Форма вызова [`xmlOutputBufferCreateFilename`](../../docs/core_catalog/bindings/document.lm2#L108676):**

  ```lm2
  document\xml\libxml2\xmlOutputBufferCreateFilename(input_URI input_encoder input_compression)
  ```

  **Реализация C:** [xmlIO.c:1726](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=ru#line-1726)

  Источник: [xmlIO.h:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxmlIO.h&lang=ru#line-263) · [Адаптер LMX: document.lm2:108667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-108667)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_34743bbdecfaf56c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlOutputBufferCreateFilenameDefault`](../../docs/core_catalog/bindings/document.lm2#L121293)

  Регистрирует callback для обработки выходного файла URI.

  **Результат:** старое значение function регистрации

  **Форма вызова [`xmlOutputBufferCreateFilenameDefault`](../../docs/core_catalog/bindings/document.lm2#L121293):**

  ```lm2
  document\xml\libxml2\xmlOutputBufferCreateFilenameDefault(input_func)
  ```

  **Реализация C:** [xmlIO.c:2196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=ru#line-2196)

  Источник: [xmlIO.c:2189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=ru#line-2189) · [xmlIO.h:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxmlIO.h&lang=ru#line-386) · [Адаптер LMX: document.lm2:121286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-121286)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_4ea57ec8c5cc7171).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlOutputBufferCreateIO`](../../docs/core_catalog/bindings/document.lm2#L116839)

  Создайте буферизованный вывод для постепенного сохранения в обработчике ввода-вывода.

  **Результат:** новый вывод parser или NULL

  **Форма вызова [`xmlOutputBufferCreateIO`](../../docs/core_catalog/bindings/document.lm2#L116839):**

  ```lm2
  document\xml\libxml2\xmlOutputBufferCreateIO(input_iowrite input_ioclose input_ioctx input_encoder)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Потребляет `encoder`, но не в случае ошибки.

  </details>

  **Реализация C:** [xmlIO.c:2145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=ru#line-2145)

  Источник: [xmlIO.c:2132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=ru#line-2132) · [xmlIO.h:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxmlIO.h&lang=ru#line-280) · [Адаптер LMX: document.lm2:116826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-116826)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_3ca4fc0a24c76870).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlOutputBufferFlush`](../../docs/core_catalog/bindings/document.lm2#L119008)

  очищает выходной канал ввода-вывода

  **Результат:** количество записанных byte или -1 в случае ошибки.

  **Форма вызова [`xmlOutputBufferFlush`](../../docs/core_catalog/bindings/document.lm2#L119008):**

  ```lm2
  document\xml\libxml2\xmlOutputBufferFlush(input_out)
  ```

  **Реализация C:** [xmlIO.c:2647](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=ru#line-2647)

  Источник: [xmlIO.c:2640](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=ru#line-2640) · [xmlIO.h:304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxmlIO.h&lang=ru#line-304) · [Адаптер LMX: document.lm2:118994](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-118994)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_13b82fdb17174b15).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlOutputBufferGetContent`](../../docs/core_catalog/bindings/document.lm2#L119019)

  Пара API для получения результатов, не копаясь в buffer

  **Результат:** pointer на данные или NULL в случае ошибки

  **Форма вызова [`xmlOutputBufferGetContent`](../../docs/core_catalog/bindings/document.lm2#L119019):**

  ```lm2
  document\xml\libxml2\xmlOutputBufferGetContent(input_out)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Дает pointer на данные, которые в данный момент хранятся в output buffer.

  </details>

  **Реализация C:** [xmlIO.c:1826](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=ru#line-1826)

  Источник: [xmlIO.c:1819](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=ru#line-1819) · [xmlIO.h:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxmlIO.h&lang=ru#line-285) · [Адаптер LMX: document.lm2:119012](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-119012)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_36fa4478a7f839b4).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlOutputBufferGetSize`](../../docs/core_catalog/bindings/document.lm2#L119041)

  Возвращает длину данных, которые в данный момент хранятся в output buffer.

  **Результат:** 0 в случае ошибки или отсутствия данных, в противном случае — размер.

  **Форма вызова [`xmlOutputBufferGetSize`](../../docs/core_catalog/bindings/document.lm2#L119041):**

  ```lm2
  document\xml\libxml2\xmlOutputBufferGetSize(input_out)
  ```

  <a id="worked-capi_b0acfb2bbc0c99d1"></a>
  **Пример на LMX · `xmlOutputBufferGetSize`**

  Сравним результат `xmlOutputBufferGetSize` с порогом 16, включая саму границу.

  ```lm2
  size_t: measured := document\xml\libxml2\xmlOutputBufferGetSize(givenOut)
  int: atLeast16 := measured >= 16
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  **Реализация C:** [xmlIO.c:1843](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=ru#line-1843)

  Источник: [xmlIO.c:1836](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=ru#line-1836) · [xmlIO.h:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxmlIO.h&lang=ru#line-289) · [Адаптер LMX: document.lm2:119034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-119034)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_b0acfb2bbc0c99d1).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlOutputBufferWrite`](../../docs/core_catalog/bindings/document.lm2#L113463)

  Запись содержимого array в выходной buffer ввода-вывода. Эта процедура обрабатывает перекодирование I18N из внутреннего UTF-8 . buffer работает без потерь, т. е. будет сохраняться в случае частичной или отложенной записи.

  **Результат:** количество записываемых сразу символов или -1 в случае ошибки.

  **Форма вызова [`xmlOutputBufferWrite`](../../docs/core_catalog/bindings/document.lm2#L113463):**

  ```lm2
  document\xml\libxml2\xmlOutputBufferWrite(input_out input_len input_buf)
  ```

  **Реализация C:** [xmlIO.c:2395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=ru#line-2395)

  Источник: [xmlIO.c:2382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=ru#line-2382) · [xmlIO.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxmlIO.h&lang=ru#line-292) · [Адаптер LMX: document.lm2:113451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-113451)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_2f6d0793594d4e3a).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlOutputBufferWriteEscape`](../../docs/core_catalog/bindings/document.lm2#L113481)

  Запись содержимого string в выходной buffer ввода-вывода. Эта процедура экранирует символы, а затем обрабатывает транскодирование I18N из внутреннего UTF-8 . buffer работает без потерь, т. е. будет сохраняться в случае частичной или отложенной записи.

  **Результат:** количество записываемых сразу символов или -1 в случае ошибки.

  **Форма вызова [`xmlOutputBufferWriteEscape`](../../docs/core_catalog/bindings/document.lm2#L113481):**

  ```lm2
  document\xml\libxml2\xmlOutputBufferWriteEscape(input_out input_str input_escaping)
  ```

  **Реализация C:** [xmlIO.c:2500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=ru#line-2500)

  Источник: [xmlIO.c:2486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=ru#line-2486) · [xmlIO.h:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxmlIO.h&lang=ru#line-299) · [Адаптер LMX: document.lm2:113468](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-113468)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_d4fc24572133ff98).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlOutputBufferWriteString`](../../docs/core_catalog/bindings/document.lm2#L113446)

  Запись содержимого string в выходной buffer ввода-вывода. Эта процедура обрабатывает перекодирование I18N из внутреннего UTF-8 . buffer работает без потерь, т. е. будет сохраняться в случае частичной или отложенной записи.

  **Результат:** количество записываемых сразу символов или -1 в случае ошибки.

  **Форма вызова [`xmlOutputBufferWriteString`](../../docs/core_catalog/bindings/document.lm2#L113446):**

  ```lm2
  document\xml\libxml2\xmlOutputBufferWriteString(input_out input_str)
  ```

  **Реализация C:** [xmlIO.c:2572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=ru#line-2572)

  Источник: [xmlIO.c:2560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=ru#line-2560) · [xmlIO.h:296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxmlIO.h&lang=ru#line-296) · [Адаптер LMX: document.lm2:113436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-113436)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_8817d99457424eef).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlPopOutputCallbacks`](../../docs/core_catalog/bindings/document.lm2#L117011)

  Удалите верхние выходные callback из выходного stack. Это включает в себя скомпилированный ввод-вывод.

  **Результат:** номер зарегистрированного выходного callback или -1 в случае ошибки.

  **Форма вызова [`xmlPopOutputCallbacks`](../../docs/core_catalog/bindings/document.lm2#L117011):**

  ```lm2
  document\xml\libxml2\xmlPopOutputCallbacks()
  ```

  **Реализация C:** [xmlIO.c:2899](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=ru#line-2899)

  Источник: [xmlIO.c:2892](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=ru#line-2892) · [xmlIO.h:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxmlIO.h&lang=ru#line-256) · [Адаптер LMX: document.lm2:116975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-116975)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_597b58c48751e0e5).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlRegisterDefaultOutputCallbacks`](../../docs/core_catalog/bindings/document.lm2#L117188)

  Регистрирует скомпилированные обработчики ввода-вывода по умолчанию.

  **Форма вызова [`xmlRegisterDefaultOutputCallbacks`](../../docs/core_catalog/bindings/document.lm2#L117188):**

  ```lm2
  document\xml\libxml2\xmlRegisterDefaultOutputCallbacks()
  ```

  **Реализация C:** [xmlIO.c:2888](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=ru#line-2888)

  Источник: [xmlIO.c:2884](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=ru#line-2884) · [xmlIO.h:258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxmlIO.h&lang=ru#line-258) · [Адаптер LMX: document.lm2:117135](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-117135)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_5c6005aa2e9838ad).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlRegisterOutputCallbacks`](../../docs/core_catalog/bindings/document.lm2#L116801)

  Зарегистрируйте новый набор callback ввода-вывода для обработки вывода.

  **Результат:** зарегистрированный номер обработчика или -1 в случае ошибки

  **Форма вызова [`xmlRegisterOutputCallbacks`](../../docs/core_catalog/bindings/document.lm2#L116801):**

  ```lm2
  document\xml\libxml2\xmlRegisterOutputCallbacks(input_matchFunc input_openFunc input_writeFunc input_closeFunc)
  ```

  **Реализация C:** [xmlIO.c:2869](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=ru#line-2869)

  Источник: [xmlIO.c:2859](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=ru#line-2859) · [xmlIO.h:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxmlIO.h&lang=ru#line-309) · [Адаптер LMX: document.lm2:116788](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-116788)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_d4f6ddc2648ac69f).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlThrDefIndentTreeOutput`](../../docs/core_catalog/bindings/document.lm2#L108091)

  Установите значение по умолчанию для каждого thread.

  **Результат:** старое значение

  **Форма вызова [`xmlThrDefIndentTreeOutput`](../../docs/core_catalog/bindings/document.lm2#L108091):**

  ```lm2
  document\xml\libxml2\xmlThrDefIndentTreeOutput(input_v)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарело: отступы включены по умолчанию. Используйте файлы xmlsave.h API и xmlSaveOption XML_SAVE_NO_INDENT , чтобы отключить отступы.

  </details>

  **Реализация C:** [globals.c:936](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fglobals.c&lang=ru#line-936)

  Источник: [globals.c:927](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fglobals.c&lang=ru#line-927) · [xmlsave.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlsave.h&lang=ru#line-141) · [Адаптер LMX: document.lm2:108070](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-108070)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_0364f717beb39877).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlThrDefOutputBufferCreateFilenameDefault`](../../docs/core_catalog/bindings/document.lm2#L121304)

  Установите значение по умолчанию для каждого thread.

  **Результат:** старое значение

  **Форма вызова [`xmlThrDefOutputBufferCreateFilenameDefault`](../../docs/core_catalog/bindings/document.lm2#L121304):**

  ```lm2
  document\xml\libxml2\xmlThrDefOutputBufferCreateFilenameDefault(input_func)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарело: вызовите #xmlOutputBufferCreateFilenameDefault в каждом thread.

  </details>

  **Реализация C:** [globals.c:1143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fglobals.c&lang=ru#line-1143)

  Источник: [globals.c:1133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fglobals.c&lang=ru#line-1133) · [xmlIO.h:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxmlIO.h&lang=ru#line-390) · [Адаптер LMX: document.lm2:121297](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-121297)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_c482a96539f60f02).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlThrDefSaveNoEmptyTags`](../../docs/core_catalog/bindings/document.lm2#L108124)

  Установите значение по умолчанию для каждого thread.

  **Результат:** старое значение

  **Форма вызова [`xmlThrDefSaveNoEmptyTags`](../../docs/core_catalog/bindings/document.lm2#L108124):**

  ```lm2
  document\xml\libxml2\xmlThrDefSaveNoEmptyTags(input_v)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарело: используйте xmlsave.h API и xmlSaveOption XML_SAVE_NO_EMPTY..

  </details>

  **Реализация C:** [globals.c:970](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fglobals.c&lang=ru#line-970)

  Источник: [globals.c:962](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fglobals.c&lang=ru#line-962) · [xmlsave.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlsave.h&lang=ru#line-147) · [Адаптер LMX: document.lm2:108070](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-108070)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_618b0caaca492424).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlThrDefTreeIndentString`](../../docs/core_catalog/bindings/document.lm2#L107996)

  Установите значение по умолчанию для каждого thread.

  **Результат:** старое значение

  **Форма вызова [`xmlThrDefTreeIndentString`](../../docs/core_catalog/bindings/document.lm2#L107996):**

  ```lm2
  document\xml\libxml2\xmlThrDefTreeIndentString(input_v)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарел: используйте xmlsave.h API и #xmlSaveSetIndentString.

  </details>

  **Реализация C:** [globals.c:953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fglobals.c&lang=ru#line-953)

  Источник: [globals.c:945](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fglobals.c&lang=ru#line-945) · [xmlsave.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlsave.h&lang=ru#line-144) · [Адаптер LMX: document.lm2:107989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-107989)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_d5698732d6328ba6).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

[Все группы операторов](../operators.ru.md) · [Документы XML](document-xml.ru.md)
