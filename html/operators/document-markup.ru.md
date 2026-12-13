# Разметка документов

Разметка документов — библиотеки Expat, ezXML, Gumbo, MD4C и yxml.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\markup`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| ezXML | [Справка](../../docs/core_catalog/bindings/documents_ezxml.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/documents_ezxml.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L68201) | Разбор XML в деревья с заимствованными строками атрибутов и текста. |
| Gumbo | [Справка](../../docs/core_catalog/bindings/documents_gumbo.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/documents_gumbo.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L68471) | Разбор HTML5 и операции над ограниченными строками и векторами. |
| MD4C | [Справка](../../docs/core_catalog/bindings/documents_md4c.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/documents_md4c.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L68706) | Разбор Markdown через синхронные обработчики блоков, фрагментов и текста. |
| yxml | [Справка](../../docs/core_catalog/bindings/documents_yxml.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/documents_yxml.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L68793) | Побайтовый разбор XML с парсером и стеком в памяти вызывающего. |
| Expat | [Справка](../../docs/core_catalog/bindings/xlsxio_expat.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L66826) | Потоковый разбор XML: обработчики получают элементы с атрибутами и текст. |

## Содержание

- [Разбор разметки](#purpose-parsing)
- [Узлы и обход](#purpose-nodes)
- [Обработчики, текст и позиции](#purpose-rendering)
- [Расширения, параметры и ресурсы](#purpose-configuration)

<a id="purpose-parsing"></a>
## Разбор разметки

Expat и yxml разбирают XML, MD4C — Markdown, Gumbo — HTML. Потоковые обработчики получают события по мере чтения; интерфейсы, строящие дерево, возвращают отдельный объект документа.

| Аргументы | Назначение и использование |
| --- | --- |
| `parser`, `context`, `options` | Парсер или разобранный документ выбранной библиотеки. Options задаёт конфигурацию Gumbo; её же используют при освобождении output. |
| `len`, `isFinal`, `s`, `buffer`, `text`, `size`, `buffer_length`, `userdata` | Порция исходного текста и её длина в байтах; isFinal завершает поток Expat. MD4C передаёт готовые порции HTML в process_output с userdata. |
| `encoding`, `namespaceSeparator`, `handler`, `memsuite` | Callbacks событий и передаваемое им состояние, кодировка и разделитель namespace-имён Expat. Memsuite задаёт согласованные аллокаторы парсера. |

- [`document\markup\XML_ExternalEntityParserCreate`](../../docs/core_catalog/bindings/document.lm2#L67924)

  **Форма вызова [`XML_ExternalEntityParserCreate`](../../docs/core_catalog/bindings/document.lm2#L67924):**

  ```lm2
  document\markup\expat\XML_ExternalEntityParserCreate(input_parser input_context input_encoding)
  ```

  **Реализация C:** [xmlparse.c:1719](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-1719)

  Источник: [expat.h:887](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-887) · [Адаптер LMX: document.lm2:67913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-67913)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_c0746902cd2ae0dd).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_Parse`](../../docs/core_catalog/bindings/document.lm2#L67639)

  **Форма вызова [`XML_Parse`](../../docs/core_catalog/bindings/document.lm2#L67639):**

  ```lm2
  document\markup\expat\XML_Parse(input_parser input_s input_len input_isFinal)
  ```

  **Реализация C:** [xmlparse.c:2346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2346)

  Источник: [expat.h:786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-786) · [Адаптер LMX: document.lm2:67628](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-67628)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_05824a9ffe42e3ee).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

  <a id="scenario-more_data_expat_events"></a>
  **Читать XML событиями Expat**

  Передадим документ XML двумя частями. Обработчики считают открытые элементы и собирают текст; они сохраняют состояние между вызовами XML_Parse.

  ```lm3
  include: "../bindings/document.lm2"
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/xlsxio_expat.lm2"

  ExpatEvents:
      return: int
      run:
          document\markup\expat\XML_Parser: parser := document\markup\XML_ParserCreate(0)
          ExpatNative\Events: events
          Standard\memset(@events, 0, sizeof(events))
          Standard\assert(parser != 0)
          document\markup\XML_SetUserData(parser, @events)
          document\markup\XML_SetElementHandler(parser, ExpatNative\startCallback(), ExpatNative\endCallback())
          document\markup\XML_SetCharacterDataHandler(parser, ExpatNative\textCallback())
          Standard\assert(document\markup\XML_Parse(parser, "<root><value>4", 14, ExpatNative\XML_FALSE()) = ExpatNative\XML_STATUS_OK())
          Standard\assert(document\markup\XML_Parse(parser, "2</value></root>", 16, ExpatNative\XML_TRUE()) = ExpatNative\XML_STATUS_OK())
          Standard\assert(events\starts = 2 && events\depth = 0 && Standard\strcmp(@events\text[0], "42") = 0)
          document\markup\XML_ParserFree(parser)
          Standard\puts("Expat: 2 elements, text 42")
          return: 0
  ```

  После последней части прочитаны два элемента, глубина вернулась к нулю, а текст равен 42. Флаг последней части заставляет парсер проверить завершённость XML.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_expat_events.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_expat_events.lm3&lang=ru&ref=main#line-1)

- [`document\markup\XML_Parse64`](../../docs/core_catalog/bindings/document.lm2#L67655)

  **Форма вызова [`XML_Parse64`](../../docs/core_catalog/bindings/document.lm2#L67655):**

  ```lm2
  document\markup\expat\XML_Parse64(input_parser input_s input_len input_isFinal)
  ```

  **Реализация C:** [xmlparse.c:2357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2357)

  Источник: [expat.h:790](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-790) · [Адаптер LMX: document.lm2:67644](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-67644)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_5e8706ef1c7c4a01).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_ParseBuffer`](../../docs/core_catalog/bindings/document.lm2#L67819)

  **Форма вызова [`XML_ParseBuffer`](../../docs/core_catalog/bindings/document.lm2#L67819):**

  ```lm2
  document\markup\expat\XML_ParseBuffer(input_parser input_len input_isFinal)
  ```

  **Реализация C:** [xmlparse.c:2606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2606)

  Источник: [expat.h:800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-800) · [Адаптер LMX: document.lm2:67810](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-67810)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_0b4f821583baddb2).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_ParseBuffer64`](../../docs/core_catalog/bindings/document.lm2#L67964)

  **Фрагмент исходного примера:**

  ```c
      return 1;
    }

    done = feof(stdin) ? XML_TRUE : XML_FALSE;

    if (XML_ParseBuffer64(parser, len, done) == XML_STATUS_ERROR) {
      fprintf(stderr, "Parse error at line %" PRIu64 ":\n%" XML_FMT_STR "\n",
              XML_GetCurrentLineNumber64(parser),
              XML_ErrorString(XML_GetErrorCode(parser)));
      XML_ParserFree(parser);
      return 1;
    }
  } while (! done);
  ```

  Передайте XML через стандартный ввод. Лицензия примера — MIT (library); upstream-declared KDE BSD buildsystem license for CMake files.

  **Форма вызова [`XML_ParseBuffer64`](../../docs/core_catalog/bindings/document.lm2#L67964):**

  ```lm2
  document\markup\expat\XML_ParseBuffer64(input_parser input_len input_isFinal)
  ```

  **Реализация C:** [xmlparse.c:2619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2619)

  Источник: [expat.h:804](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-804) · [Адаптер LMX: document.lm2:67955](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-67955) · [elements.c:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fexpat%2Fexamples%2Felements.c&lang=ru#line-107)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_49d7a904d935c5d9).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_ParserCreate`](../../docs/core_catalog/bindings/document.lm2#L68050)

  **Фрагмент исходного примера:**

  ```c
    *depthPtr -= 1;
  }

  int
  main(void) {
    XML_Parser parser = XML_ParserCreate(NULL);
    XML_Bool done;
    size_t depth = 0;

    if (! parser) {
      fprintf(stderr, "Couldn't allocate memory for parser\n");
      return 1;
    }
  ```

  Передайте XML через стандартный ввод. Лицензия примера — MIT (library); upstream-declared KDE BSD buildsystem license for CMake files.

  **Форма вызова [`XML_ParserCreate`](../../docs/core_catalog/bindings/document.lm2#L68050):**

  ```lm2
  document\markup\expat\XML_ParserCreate(input_encoding)
  ```

  **Реализация C:** [xmlparse.c:1083](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-1083)

  Источник: [expat.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-262) · [Адаптер LMX: document.lm2:68044](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-68044) · [elements.c:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fexpat%2Fexamples%2Felements.c&lang=ru#line-77)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_4ee9f74c4d42665e).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_ParserCreateNS`](../../docs/core_catalog/bindings/document.lm2#L67998)

  **Форма вызова [`XML_ParserCreateNS`](../../docs/core_catalog/bindings/document.lm2#L67998):**

  ```lm2
  document\markup\expat\XML_ParserCreateNS(input_encoding input_namespaceSeparator)
  ```

  **Реализация C:** [xmlparse.c:1088](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-1088)

  Источник: [expat.h:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-287) · [Адаптер LMX: document.lm2:67989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-67989)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_86661bd30cfac284).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_ParserCreate_MM`](../../docs/core_catalog/bindings/document.lm2#L68014)

  **Форма вызова [`XML_ParserCreate_MM`](../../docs/core_catalog/bindings/document.lm2#L68014):**

  ```lm2
  document\markup\expat\XML_ParserCreate_MM(input_encoding input_memsuite input_namespaceSeparator)
  ```

  **Реализация C:** [xmlparse.c:1313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-1313)

  Источник: [expat.h:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-299) · [Адаптер LMX: document.lm2:68003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-68003)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_62bc54b9f78c93c4).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_ParserFree`](../../docs/core_catalog/bindings/document.lm2#L67117)

  **Фрагмент исходного примера:**

  ```c

  do {
    void *const buf = XML_GetBuffer(parser, BUFFER_SIZE);
    if (! buf) {
      fprintf(stderr, "Couldn't allocate memory for buffer\n");
      XML_ParserFree(parser);
      return 1;
    }

    const size_t len = fread(buf, 1, BUFFER_SIZE, stdin);

    if (ferror(stdin)) {
      fprintf(stderr, "Read error\n");
  ```

  Передайте XML через стандартный ввод. Лицензия примера — MIT (library); upstream-declared KDE BSD buildsystem license for CMake files.

  **Форма вызова [`XML_ParserFree`](../../docs/core_catalog/bindings/document.lm2#L67117):**

  ```lm2
  document\markup\expat\XML_ParserFree(input_parser)
  ```

  **Реализация C:** [xmlparse.c:1904](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-1904)

  Источник: [expat.h:1031](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-1031) · [Адаптер LMX: document.lm2:67108](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-67108) · [elements.c:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fexpat%2Fexamples%2Felements.c&lang=ru#line-93)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_f0c0f3421de2450d).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_ParserReset`](../../docs/core_catalog/bindings/document.lm2#L67896)

  **Форма вызова [`XML_ParserReset`](../../docs/core_catalog/bindings/document.lm2#L67896):**

  ```lm2
  document\markup\expat\XML_ParserReset(input_parser input_encoding)
  ```

  **Реализация C:** [xmlparse.c:1626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-1626)

  Источник: [expat.h:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-313) · [Адаптер LMX: document.lm2:67888](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-67888)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_4d8855cb3ef63ed4).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_ResumeParser`](../../docs/core_catalog/bindings/document.lm2#L67053)

  **Форма вызова [`XML_ResumeParser`](../../docs/core_catalog/bindings/document.lm2#L67053):**

  ```lm2
  document\markup\expat\XML_ResumeParser(input_parser)
  ```

  **Реализация C:** [xmlparse.c:2881](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2881)

  Источник: [expat.h:853](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-853) · [Адаптер LMX: document.lm2:67048](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-67048)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_fb0a37ff6a66a134).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetReparseDeferralEnabled`](../../docs/core_catalog/bindings/document.lm2#L67306)

  **Форма вызова [`XML_SetReparseDeferralEnabled`](../../docs/core_catalog/bindings/document.lm2#L67306):**

  ```lm2
  document\markup\expat\XML_SetReparseDeferralEnabled(input_parser input_enabled)
  ```

  **Реализация C:** [xmlparse.c:3440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-3440)

  Источник: [expat.h:1151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-1151) · [Адаптер LMX: document.lm2:67298](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-67298)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_8bf773e1af9d9c4d).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetUnparsedEntityDeclHandler`](../../docs/core_catalog/bindings/document.lm2#L67611)

  **Форма вызова [`XML_SetUnparsedEntityDeclHandler`](../../docs/core_catalog/bindings/document.lm2#L67611):**

  ```lm2
  document\markup\expat\XML_SetUnparsedEntityDeclHandler(input_parser input_handler)
  ```

  **Реализация C:** [xmlparse.c:2164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2164)

  Источник: [expat.h:637](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-637) · [Адаптер LMX: document.lm2:67605](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-67605)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_5ea75af69220e706).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_StopParser`](../../docs/core_catalog/bindings/document.lm2#L67317)

  **Фрагмент исходного примера:**

  ```c
                           XML_Content *model) {
    XML_Parser parser = userData;
    const bool success = dumpContentModel(name, model);
    XML_FreeContentModel(parser, model);
    if (! success) {
      XML_StopParser(parser, /* resumable= */ XML_FALSE);
    }
  }

  int
  main(void) {
    XML_Parser parser = XML_ParserCreate(NULL);
    XML_Bool done;
  ```

  Передайте XML через стандартный ввод. Лицензия примера — MIT (library); upstream-declared KDE BSD buildsystem license for CMake files.

  **Форма вызова [`XML_StopParser`](../../docs/core_catalog/bindings/document.lm2#L67317):**

  ```lm2
  document\markup\expat\XML_StopParser(input_parser input_resumable)
  ```

  **Реализация C:** [xmlparse.c:2845](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2845)

  Источник: [expat.h:838](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-838) · [Адаптер LMX: document.lm2:67310](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-67310) · [element_declarations.c:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fexpat%2Fexamples%2Felement_declarations.c&lang=ru#line-185)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_0295af201fc02376).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_UseParserAsHandlerArg`](../../docs/core_catalog/bindings/document.lm2#L67122)

  **Форма вызова [`XML_UseParserAsHandlerArg`](../../docs/core_catalog/bindings/document.lm2#L67122):**

  ```lm2
  document\markup\expat\XML_UseParserAsHandlerArg(input_parser)
  ```

  **Реализация C:** [xmlparse.c:1984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-1984)

  Источник: [expat.h:725](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-725) · [Адаптер LMX: document.lm2:67108](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-67108)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_e8720628062353ae).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\ezxml_parse_fd`](../../docs/core_catalog/bindings/document.lm2#L68282)

  Обертка для ezxml_parse_str(), принимающая file descriptor. Первые попытки сопоставить файл с memory. В противном случае файл считывается в memory. Возвращает NULL в случае сбоя.

  **Форма вызова [`ezxml_parse_fd`](../../docs/core_catalog/bindings/document.lm2#L68282):**

  ```lm2
  document\markup\ezxml\ezxml_parse_fd(input_fd)
  ```

  **Реализация C:** [ezxml.c:626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=ru#line-626)

  Источник: [ezxml.c:623](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=ru#line-623) · [ezxml.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.h&lang=ru#line-62) · [Адаптер LMX: document.lm2:68275](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-68275)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_ezxml.ru.md#method-capi_e05c0ef009c8dde9).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML](https://ru.wikipedia.org/wiki/XML) · [Исходники автора: ezxml](https://sourceforge.net/projects/ezxml/files/)

- [`document\markup\ezxml_parse_file`](../../docs/core_catalog/bindings/document.lm2#L68210)

  оболочка для ezxml_parse_fd(), которая принимает имя файла

  **Форма вызова [`ezxml_parse_file`](../../docs/core_catalog/bindings/document.lm2#L68210):**

  ```lm2
  document\markup\ezxml\ezxml_parse_file(input_file)
  ```

  <a id="worked-capi_465a455d60beba97"></a>
  **Пример на LMX · `ezxml_parse_file`**

  Соберём входные данные для `ezxml_parse_file` в одном описании метода.

  ```lm2
  ReadEzxmlParseFile:
      const: @char: file
      return: document\markup\ezxml\ezxml_t
      run:
          return: document\markup\ezxml\ezxml_parse_file(file)
  ```

  При вызове `run` получим значение типа `ezxml_t`. Его можно передать следующему методу с таким же типом входа.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  оболочка для ezxml_parse_fd, принимающая имя файла

  </details>

  **Реализация C:** [ezxml.c:656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=ru#line-656)

  Источник: [ezxml.c:655](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=ru#line-655) · [ezxml.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.h&lang=ru#line-67) · [Адаптер LMX: document.lm2:68204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-68204)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_ezxml.ru.md#method-capi_465a455d60beba97).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML](https://ru.wikipedia.org/wiki/XML) · [Исходники автора: ezxml](https://sourceforge.net/projects/ezxml/files/)

- [`document\markup\ezxml_parse_fp`](../../docs/core_catalog/bindings/document.lm2#L68432)

  Обертка для ezxml_parse_str(), принимающая файловый stream. Считывает весь stream в memory, а затем анализирует его. Для файлов XML используйте ezxml_parse_file() или ezxml_parse_fd().

  **Форма вызова [`ezxml_parse_fp`](../../docs/core_catalog/bindings/document.lm2#L68432):**

  ```lm2
  document\markup\ezxml\ezxml_parse_fp(input_fp)
  ```

  **Реализация C:** [ezxml.c:605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=ru#line-605)

  Источник: [ezxml.c:602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=ru#line-602) · [ezxml.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.h&lang=ru#line-70) · [Адаптер LMX: document.lm2:68425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-68425)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_ezxml.ru.md#method-capi_1db9d26b8a0fa878).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML](https://ru.wikipedia.org/wiki/XML) · [Исходники автора: ezxml](https://sourceforge.net/projects/ezxml/files/)

- [`document\markup\ezxml_parse_str`](../../docs/core_catalog/bindings/document.lm2#L68420)

  Учитывая string данных XML и ее длину, анализирует ее и создает structure ezxml. Для повышения эффективности изменяет данные, добавляя нулевые терминаторы и декодируя последовательности амперсандов. Если вы этого не хотите, скопируйте данные и передайте копию. Возвращает NULL в случае ошибки.

  **Форма вызова [`ezxml_parse_str`](../../docs/core_catalog/bindings/document.lm2#L68420):**

  ```lm2
  document\markup\ezxml\ezxml_parse_str(input_s input_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  проанализировать данную string XML и вернуть structure ezxml

  </details>

  **Реализация C:** [ezxml.c:470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=ru#line-470)

  Источник: [ezxml.c:469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=ru#line-469) · [ezxml.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.h&lang=ru#line-56) · [Адаптер LMX: document.lm2:68410](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-68410)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_ezxml.ru.md#method-capi_fda3a8e750816438).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML](https://ru.wikipedia.org/wiki/XML) · [Исходники автора: ezxml](https://sourceforge.net/projects/ezxml/files/)

- [`document\markup\gumbo_parse`](../../docs/core_catalog/bindings/document.lm2#L68553)

  Анализирует buffer текста UTF8 в дерево разбора GumboNode. buffer должен существовать по крайней мере столько же, сколько дерево синтаксического анализа, поскольку некоторые field (например, original_text) указывают непосредственно на исходный buffer.

  **Форма вызова [`gumbo_parse`](../../docs/core_catalog/bindings/document.lm2#L68553):**

  ```lm2
  document\markup\gumbo\gumbo_parse(input_buffer)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это не поддерживает buffer длиной более 4 гигабайт.

  </details>

  **Реализация C:** [parser.c:4066](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Fparser.c&lang=ru#line-4066)

  Источник: [gumbo.h:648](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Fgumbo.h&lang=ru#line-648) · [Адаптер LMX: document.lm2:68546](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-68546) · [gumbo.h:655](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Fgumbo.h&lang=ru#line-655) · [Адаптер LMX: document.lm2:68546](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-68546)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_gumbo.ru.md#method-capi_c9ebbb232ddc24bc).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Исходник C: gumbo.h:655 (gumbo: gumbo_parse)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Fgumbo.h&lang=ru#line-655) · [Адаптер LMX: document.lm2:68546](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-68546)

  <a id="scenario-more_data_gumbo_html"></a>
  **Получить атрибут из восстановленного HTML**

  Разберём HTML без явно написанных html и body. Gumbo добавляет эти элементы по правилам HTML, а затем позволяет читать атрибуты полученного дерева.

  ```lm3
  include: "../bindings/document.lm2"
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/documents_gumbo.lm2"

  GumboHtml:
      return: int
      run:
          @document\markup\gumbo\GumboOutput: output := document\markup\gumbo_parse("<p id='notice'>A&amp;B</p>")
          Standard\assert(output != 0 && output\root\v\element\tag = GumboNative\GUMBO_TAG_HTML())
          @GumboNative\Node: body := (cast: (@GumboNative\Node) output\root\v\element\children\data[1])
          @GumboNative\Node: paragraph := (cast: (@GumboNative\Node) body\v\element\children\data[0])
          @GumboNative\Node: text := (cast: (@GumboNative\Node) paragraph\v\element\children\data[0])
          Standard\assert(body\v\element\tag = GumboNative\GUMBO_TAG_BODY() && paragraph\v\element\tag = GumboNative\GUMBO_TAG_P())
          @document\markup\gumbo\GumboAttribute: id := document\markup\gumbo_get_attribute(@paragraph\v\element\attributes, "id")
          Standard\assert(id != 0 && Standard\strcmp(id\value, "notice") = 0)
          Standard\assert(text\type = GumboNative\GUMBO_NODE_TEXT() && Standard\strcmp(text\v\text\text, "A&B") = 0)
          document\markup\gumbo_destroy_output(GumboNative\defaultOptions(), output)
          Standard\puts("paragraph notice: A&B")
          return: 0
  ```

  Найдём абзац, проверим id=notice и текст A&B после раскрытия &amp;. Выходное дерево и все принадлежащие ему строки освобождаются вместе.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_gumbo_html.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_gumbo_html.lm3&lang=ru&ref=main#line-1)

- [`document\markup\gumbo_parse_with_options`](../../docs/core_catalog/bindings/document.lm2#L68606)

  Расширенная версия gumbo_parse, которая принимает явную structure параметров, buffer и длину.

  **Фрагмент исходного примера:**

  ```c
    }

    char* input;
    int input_length;
    read_file(fp, &input, &input_length);
    GumboOutput* output = gumbo_parse_with_options(
        &kGumboDefaultOptions, input, input_length);
    const char* title = find_title(output->root);
    printf("%s\n", title);
    gumbo_destroy_output(&kGumboDefaultOptions, output);
    free(input);
  }
  ```

  Передайте исходный файл HTML. Лицензия примера — Apache-2.0.

  **Форма вызова [`gumbo_parse_with_options`](../../docs/core_catalog/bindings/document.lm2#L68606):**

  ```lm2
  document\markup\gumbo\gumbo_parse_with_options(input_options input_buffer input_buffer_length)
  ```

  **Реализация C:** [parser.c:4071](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Fparser.c&lang=ru#line-4071)

  Источник: [gumbo.h:657](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Fgumbo.h&lang=ru#line-657) · [Адаптер LMX: document.lm2:68595](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-68595) · [gumbo.h:661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Fgumbo.h&lang=ru#line-661) · [Адаптер LMX: document.lm2:68595](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-68595)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_gumbo.ru.md#method-capi_53d532c4109be566).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Исходник C: gumbo.h:661 (gumbo: gumbo_parse_with_options)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Fgumbo.h&lang=ru#line-661) · [Адаптер LMX: document.lm2:68595](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-68595)

- [`document\markup\md_parse`](../../docs/core_catalog/bindings/document.lm2#L68786)

  Проанализируйте документ Markdown, хранящийся в string 'text' размера 'size'. Синтаксический анализатор предоставляет callback, которые необходимо вызывать во время анализа, чтобы вызывающая сторона могла отобразить документ на экране или преобразовать Markdown в другой format.

  **Форма вызова [`md_parse`](../../docs/core_catalog/bindings/document.lm2#L68786):**

  ```lm2
  document\markup\md4c\md_parse(input_text input_size input_parser input_userdata)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Ноль возвращается в случае успеха. Если возникает ошибка во время выполнения (например, сбой memory), возвращается -1. Если обработка прерывается из-за того, что какой-либо callback возвращает ненулевое значение, возвращается return value callback.

  *****************
  ** Публичный API ***
  ******************

  </details>

  **Реализация C:** [md4c.c:7339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmd4c%2Fsrc%2Fmd4c.c&lang=ru#line-7339)

  Источник: [md4c.c:7334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmd4c%2Fsrc%2Fmd4c.c&lang=ru#line-7334) · [md4c.h:479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmd4c%2Fsrc%2Fmd4c.h&lang=ru#line-479) · [Адаптер LMX: document.lm2:68771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-68771)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_md4c.ru.md#method-capi_30bf1b1fd3228f1f).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Markdown](https://ru.wikipedia.org/wiki/Markdown) · [Исходник C: md4c.h:488 (md4c: md_parse)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmd4c%2Fsrc%2Fmd4c.h&lang=ru#line-488) · [Адаптер LMX: document.lm2:68771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-68771)

- [`document\markup\yxml_parse`](../../docs/core_catalog/bindings/document.lm2#L68819)

  **Форма вызова [`yxml_parse`](../../docs/core_catalog/bindings/document.lm2#L68819):**

  ```lm2
  document\markup\yxml\yxml_parse(input_arg1 input_arg2)
  ```

  **Реализация C:** [yxml.c:335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fyxml%2Fyxml.c&lang=ru#line-335)

  Источник: [yxml.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fyxml%2Fyxml.h&lang=ru#line-134) · [Адаптер LMX: document.lm2:68811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-68811) · [yxml.c:335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fyxml%2Fyxml.c&lang=ru#line-335)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_yxml.ru.md#method-capi_97192bcdb93d77e2).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML](https://ru.wikipedia.org/wiki/XML) · [Репозиторий: yxml](https://g.blicky.net/yxml.git/)

  <a id="scenario-data_yxml_stream"></a>
  **Читать события XML по одному байту**

  Передадим XML последовательно и посчитаем события открытия и закрытия элементов. После последнего байта явно проверим завершённость документа, затем тем же парсером проверим ошибочное закрытие тега.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/document.lm2"
  include: "../bindings/extensions/yxml.lm2"

  YxmlStream:
      return: int
      run:
          []char: inputBytes := "<shelf><book/><book/></shelf>\0"
          const: @char: input := @inputBytes[0]
          []char: invalidBytes := "<a></b>\0"
          const: @char: invalid := @invalidBytes[0]
          @char: stack := Standard\malloc(512)
          document\markup\yxml\yxml_t: parser
          document\markup\yxml\yxml_ret_t: event
          int: starts := 0
          int: ends := 0
          int: rejected := 0
          size_t: i := 0
          Standard\assert(stack != 0)
          document\markup\yxml_init(@parser, stack, 512)
          while: input[i] != 0
              event := document\markup\yxml_parse(@parser, input[i])
              Standard\assert(event >= 0)
              if: event = YxmlNative\YXML_ELEMSTART()
                  starts := starts + 1
              if: event = YxmlNative\YXML_ELEMEND()
                  ends := ends + 1
              i := i + 1
          Standard\assert(document\markup\yxml_eof(@parser) = YxmlNative\YXML_OK())
          Standard\assert(starts = 3 && ends = 3)
          document\markup\yxml_init(@parser, stack, 512)
          i := 0
          while: invalid[i] != 0
              event := document\markup\yxml_parse(@parser, invalid[i])
              if: event < 0
                  rejected := 1
                  break
              i := i + 1
          Standard\assert(rejected)
          Standard\free(stack)
          Standard\puts("elements: 3, malformed XML rejected")
          return: 0
  ```

  Для shelf с двумя пустыми book получаем по три открытия и закрытия. Строка `<a></b>` отвергается; рабочий стек освобождаем после обоих разборов.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_yxml_stream.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_yxml_stream.lm3&lang=ru&ref=main#line-1)

<a id="example-capi_30bf1b1fd3228f1f"></a>
### Пример на LMX · `md_parse`

Передадим MD4C три байта `# H`. Обработчики разборщика `parser` собирают события в `events` и возвращают 0, разрешая продолжить чтение.

```lm2
ReadHeading:
    const: @document\markup\md4c\MD_CHAR: markdown
    const: @document\markup\md4c\MD_PARSER: parser
    @: events
    return: int
    run:
        document\markup\md4c\MD_SIZE: length := 3
        return: document\markup\md4c\md_parse(markdown length parser events)
```

Код 0 означает успешное завершение. Пять событий открывают документ и заголовок, передают текст H и закрывают обе структуры.

[`md_parse`](../../docs/core_catalog/bindings/help/documents_md4c.ru.md#method-capi_30bf1b1fd3228f1f) · [Исходные данные](../../docs/core_catalog/bindings/documents_md4c.help.lm2#L69) · [Проверка вызова](../../docs/core_catalog/bindings/documents_md4c.help.lm2#L109)

**Практические примеры**

- [Преобразовать Markdown в HTML](../../docs/core_catalog/bindings/help/documents_md4c.ru.md#scenario-more_data_md4c_html)

<a id="purpose-nodes"></a>
## Узлы и обход

Дерево ezXML позволяет найти дочерний элемент или добавить новый. Expat сообщает объявления атрибутов обработчику и предоставляет описание возможностей парсера.

| Аргументы | Назначение и использование |
| --- | --- |
| `xml`, `parser` | Парсер или разобранный документ выбранной библиотеки. Options задаёт конфигурацию Gumbo; её же используют при освобождении output. |
| `name`, `off` | Имя/значение элемента или атрибута ezXML, индекс одноимённого ребёнка и место вставки; off задаёт позицию текста при вставке. |

- [`document\markup\XML_GetFeatureList`](../../docs/core_catalog/bindings/document.lm2#L68031)

  **Форма вызова [`XML_GetFeatureList`](../../docs/core_catalog/bindings/document.lm2#L68031):**

  ```lm2
  document\markup\expat\XML_GetFeatureList()
  ```

  **Реализация C:** [xmlparse.c:3272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-3272)

  Источник: [expat.h:1088](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-1088) · [Адаптер LMX: document.lm2:68026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-68026)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_11b025eec4a97283).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetAttlistDeclHandler`](../../docs/core_catalog/bindings/document.lm2#L67293)

  **Форма вызова [`XML_SetAttlistDeclHandler`](../../docs/core_catalog/bindings/document.lm2#L67293):**

  ```lm2
  document\markup\expat\XML_SetAttlistDeclHandler(input_parser input_attdecl)
  ```

  **Реализация C:** [xmlparse.c:2247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2247)

  Источник: [expat.h:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-234) · [Адаптер LMX: document.lm2:67287](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-67287)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_e8787e17092ed803).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\ezxml_add_child`](../../docs/core_catalog/bindings/document.lm2#L68363)

  Добавляет дочерний тег. off — это offset дочернего тега относительно начала символьного содержимого родительского тега. Возвращает дочерний тег.

  **Форма вызова [`ezxml_add_child`](../../docs/core_catalog/bindings/document.lm2#L68363):**

  ```lm2
  document\markup\ezxml\ezxml_add_child(input_xml input_name input_off)
  ```

  **Реализация C:** [ezxml.c:892](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=ru#line-892)

  Источник: [ezxml.c:890](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=ru#line-890) · [ezxml.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.h&lang=ru#line-124) · [Адаптер LMX: document.lm2:68352](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-68352)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_ezxml.ru.md#method-capi_5e5993d402406093).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML](https://ru.wikipedia.org/wiki/XML) · [Исходники автора: ezxml](https://sourceforge.net/projects/ezxml/files/)

  <a id="scenario-data_ezxml_roundtrip"></a>
  **Собрать XML-дерево и сохранить текст**

  Создадим элемент note с атрибутом и дочерним title. При сериализации амперсанд внутри текста превращается в XML-последовательность `&amp;`; повторный разбор и вывод должны сохранить тот же документ.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/document.lm2"

  EzxmlRoundtrip:
      return: int
      run:
          []char: rootName := "note\0"
          []char: idKey := "id\0"
          []char: idValue := "7\0"
          []char: titleName := "title\0"
          []char: titleText := "A & B\0"
          []char: expectedBytes := "<note id=\"7\"><title>A &amp; B</title></note>\0"
          const: @char: expected := @expectedBytes[0]
          document\markup\ezxml\ezxml_t: root := document\markup\ezxml_new(@rootName[0])
          Standard\assert(root != 0)
          Standard\assert(document\markup\ezxml_set_attr(root, @idKey[0], @idValue[0]) = root)
          document\markup\ezxml\ezxml_t: title := document\markup\ezxml_add_child(root, @titleName[0], 0)
          Standard\assert(title != 0)
          Standard\assert(document\markup\ezxml_set_txt(title, @titleText[0]) = title)
          @char: encoded := document\markup\ezxml_toxml(root)
          Standard\assert(encoded != 0 && Standard\strcmp(encoded, expected) = 0)
          document\markup\ezxml\ezxml_t: restored := document\markup\ezxml_parse_str(encoded, Standard\strlen(encoded))
          Standard\assert(restored != 0)
          const: @char: error := document\markup\ezxml_error(restored)
          Standard\assert(error[0] = 0)
          Standard\assert(Standard\strcmp(document\markup\ezxml_attr(restored, @idKey[0]), "7") = 0)
          @char: again := document\markup\ezxml_toxml(restored)
          Standard\assert(again != 0 && Standard\strcmp(again, expected) = 0)
          Standard\puts(again)
          Standard\free(again)
          document\markup\ezxml_free(restored)
          Standard\free(encoded)
          document\markup\ezxml_free(root)
          return: 0
  ```

  Восстановленный атрибут id равен 7, а повторно записанный документ полностью совпадает с ожидаемым XML. Буфер, который парсер использует на месте, освобождаем после дерева.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_ezxml_roundtrip.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_ezxml_roundtrip.lm3&lang=ru&ref=main#line-1)

- [`document\markup\ezxml_child`](../../docs/core_catalog/bindings/document.lm2#L68307)

  возвращает первый дочерний тег (на один уровень глубже) с заданным именем или NULL, если не найден

  **Форма вызова [`ezxml_child`](../../docs/core_catalog/bindings/document.lm2#L68307):**

  ```lm2
  document\markup\ezxml\ezxml_child(input_xml input_name)
  ```

  <a id="worked-capi_992928b90745f64e"></a>
  **Пример на LMX · `ezxml_child`**

  Соберём входные данные для `ezxml_child` в одном описании метода.

  ```lm2
  ReadEzxmlChild:
      document\markup\ezxml\ezxml_t: xml
      const: @char: name
      return: document\markup\ezxml\ezxml_t
      run:
          return: document\markup\ezxml\ezxml_child(xml name)
  ```

  При вызове `run` получим значение типа `ezxml_t`. Его можно передать следующему методу с таким же типом входа.

  **Реализация C:** [ezxml.c:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=ru#line-60)

  Источник: [ezxml.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.h&lang=ru#line-75) · [Адаптер LMX: document.lm2:68299](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-68299) · [ezxml.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.h&lang=ru#line-77) · [Адаптер LMX: document.lm2:68299](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-68299)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_ezxml.ru.md#method-capi_992928b90745f64e).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML](https://ru.wikipedia.org/wiki/XML) · [Исходники автора: ezxml](https://sourceforge.net/projects/ezxml/files/)

<a id="purpose-rendering"></a>
## Обработчики, текст и позиции

Обработчики Expat получают события разбора, а запросы позиции и ошибок описывают состояние парсера. ezXML позволяет читать и изменять дерево и выводить XML; md_html преобразует Markdown в HTML.

### Обработчики событий и настройки парсера

| Аргументы | Назначение и использование |
| --- | --- |
| `parser` | Парсер или разобранный документ выбранной библиотеки. Options задаёт конфигурацию Gumbo; её же используют при освобождении output. |
| `handler`, `start`, `end`, `userData`, `encodingHandlerData`, `arg`, `encoding` | Callbacks событий и передаваемое им состояние, кодировка и разделитель namespace-имён Expat. Memsuite задаёт согласованные аллокаторы парсера. |
| `property`, `value`, `activationThresholdBytes`, `maximumAmplificationFactor`, `hash_salt`, `entropy`, `parsing`, `do_nst` | Свойство парсера и его значение, предел усиления данных, hash salt и настройки DTD/пространств имён. ThresholdBytes измеряется в байтах входа. |

- [`document\markup\XML_DefaultCurrent`](../../docs/core_catalog/bindings/document.lm2#L67112)

  **Форма вызова [`XML_DefaultCurrent`](../../docs/core_catalog/bindings/document.lm2#L67112):**

  ```lm2
  document\markup\expat\XML_DefaultCurrent(input_parser)
  ```

  **Реализация C:** [xmlparse.c:3119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-3119)

  Источник: [expat.h:685](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-685) · [Адаптер LMX: document.lm2:67108](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-67108)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_5e236de9a4cbdf48).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetAllocTrackerActivationThreshold`](../../docs/core_catalog/bindings/document.lm2#L67977)

  **Форма вызова [`XML_SetAllocTrackerActivationThreshold`](../../docs/core_catalog/bindings/document.lm2#L67977):**

  ```lm2
  document\markup\expat\XML_SetAllocTrackerActivationThreshold(input_parser input_activationThresholdBytes)
  ```

  **Реализация C:** [xmlparse.c:3417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-3417)

  Источник: [expat.h:1145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-1145) · [Адаптер LMX: document.lm2:67969](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-67969)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_a767b61602670e98).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetAllocTrackerMaximumAmplification`](../../docs/core_catalog/bindings/document.lm2#L67777)

  **Форма вызова [`XML_SetAllocTrackerMaximumAmplification`](../../docs/core_catalog/bindings/document.lm2#L67777):**

  ```lm2
  document\markup\expat\XML_SetAllocTrackerMaximumAmplification(input_parser input_maximumAmplificationFactor)
  ```

  **Реализация C:** [xmlparse.c:3393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-3393)

  Источник: [expat.h:1140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-1140) · [Адаптер LMX: document.lm2:67769](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-67769)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_2592bf059f378030).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetBase`](../../docs/core_catalog/bindings/document.lm2#L67884)

  **Форма вызова [`XML_SetBase`](../../docs/core_catalog/bindings/document.lm2#L67884):**

  ```lm2
  document\markup\expat\XML_SetBase(input_parser input_base)
  ```

  **Реализация C:** [xmlparse.c:2026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2026)

  Источник: [expat.h:758](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-758) · [Адаптер LMX: document.lm2:67877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-67877)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_aaffce21d516dc3e).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetBillionLaughsAttackProtectionActivationThreshold`](../../docs/core_catalog/bindings/document.lm2#L67984)

  **Форма вызова [`XML_SetBillionLaughsAttackProtectionActivationThreshold`](../../docs/core_catalog/bindings/document.lm2#L67984):**

  ```lm2
  document\markup\expat\XML_SetBillionLaughsAttackProtectionActivationThreshold(input_parser input_activationThresholdBytes)
  ```

  **Реализация C:** [xmlparse.c:3365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-3365)

  Источник: [expat.h:1135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-1135) · [Адаптер LMX: document.lm2:67969](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-67969)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_48901735b112caa2).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetBillionLaughsAttackProtectionMaximumAmplification`](../../docs/core_catalog/bindings/document.lm2#L67783)

  **Форма вызова [`XML_SetBillionLaughsAttackProtectionMaximumAmplification`](../../docs/core_catalog/bindings/document.lm2#L67783):**

  ```lm2
  document\markup\expat\XML_SetBillionLaughsAttackProtectionMaximumAmplification(input_parser input_maximumAmplificationFactor)
  ```

  **Реализация C:** [xmlparse.c:3341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-3341)

  Источник: [expat.h:1129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-1129) · [Адаптер LMX: document.lm2:67769](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-67769)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_40989275a185221d).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetCdataSectionHandler`](../../docs/core_catalog/bindings/document.lm2#L67514)

  **Форма вызова [`XML_SetCdataSectionHandler`](../../docs/core_catalog/bindings/document.lm2#L67514):**

  ```lm2
  document\markup\expat\XML_SetCdataSectionHandler(input_parser input_start input_end)
  ```

  **Реализация C:** [xmlparse.c:2102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2102)

  Источник: [expat.h:599](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-599) · [Адаптер LMX: document.lm2:67506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-67506)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_728d60d2550eb950).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetCharacterDataHandler`](../../docs/core_catalog/bindings/document.lm2#L67340)

  **Форма вызова [`XML_SetCharacterDataHandler`](../../docs/core_catalog/bindings/document.lm2#L67340):**

  ```lm2
  document\markup\expat\XML_SetCharacterDataHandler(input_parser input_handler)
  ```

  **Реализация C:** [xmlparse.c:2082](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2082)

  Источник: [expat.h:589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-589) · [Адаптер LMX: document.lm2:67334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-67334)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_c6799fae3f8c5fa1).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetCommentHandler`](../../docs/core_catalog/bindings/document.lm2#L67351)

  **Форма вызова [`XML_SetCommentHandler`](../../docs/core_catalog/bindings/document.lm2#L67351):**

  ```lm2
  document\markup\expat\XML_SetCommentHandler(input_parser input_handler)
  ```

  **Реализация C:** [xmlparse.c:2096](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2096)

  Источник: [expat.h:596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-596) · [Адаптер LMX: document.lm2:67345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-67345)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_be0afb9d2301c46f).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetDefaultHandler`](../../docs/core_catalog/bindings/document.lm2#L67362)

  **Форма вызова [`XML_SetDefaultHandler`](../../docs/core_catalog/bindings/document.lm2#L67362):**

  ```lm2
  document\markup\expat\XML_SetDefaultHandler(input_parser input_handler)
  ```

  **Реализация C:** [xmlparse.c:2126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2126)

  Источник: [expat.h:616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-616) · [Адаптер LMX: document.lm2:67356](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-67356)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_dd25818782d71bf5).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetDefaultHandlerExpand`](../../docs/core_catalog/bindings/document.lm2#L67368)

  **Форма вызова [`XML_SetDefaultHandlerExpand`](../../docs/core_catalog/bindings/document.lm2#L67368):**

  ```lm2
  document\markup\expat\XML_SetDefaultHandlerExpand(input_parser input_handler)
  ```

  **Реализация C:** [xmlparse.c:2134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2134)

  Источник: [expat.h:623](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-623) · [Адаптер LMX: document.lm2:67356](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-67356)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_1336f1937a8971c3).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetDoctypeDeclHandler`](../../docs/core_catalog/bindings/document.lm2#L67538)

  **Форма вызова [`XML_SetDoctypeDeclHandler`](../../docs/core_catalog/bindings/document.lm2#L67538):**

  ```lm2
  document\markup\expat\XML_SetDoctypeDeclHandler(input_parser input_start input_end)
  ```

  **Реализация C:** [xmlparse.c:2142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2142)

  Источник: [expat.h:626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-626) · [Адаптер LMX: document.lm2:67530](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-67530)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_7ebb3ba4a5a246bc).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetElementDeclHandler`](../../docs/core_catalog/bindings/document.lm2#L67379)

  **Фрагмент исходного примера:**

  ```c
    fprintf(stderr, "Couldn't allocate memory for parser\n");
    return 1;
  }

  XML_SetUserData(parser, parser);
  XML_SetElementDeclHandler(parser, handleElementDeclaration);

  do {
    void *const buf = XML_GetBuffer(parser, BUFFER_SIZE);
    if (! buf) {
      fprintf(stderr, "Couldn't allocate memory for buffer\n");
      XML_ParserFree(parser);
      return 1;
  ```

  Передайте XML через стандартный ввод. Лицензия примера — MIT (library); upstream-declared KDE BSD buildsystem license for CMake files.

  **Форма вызова [`XML_SetElementDeclHandler`](../../docs/core_catalog/bindings/document.lm2#L67379):**

  ```lm2
  document\markup\expat\XML_SetElementDeclHandler(input_parser input_eldecl)
  ```

  **Реализация C:** [xmlparse.c:2241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2241)

  Источник: [expat.h:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-219) · [Адаптер LMX: document.lm2:67373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-67373) · [element_declarations.c:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fexpat%2Fexamples%2Felement_declarations.c&lang=ru#line-200)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_3bfa2aea74fd02d2).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetElementHandler`](../../docs/core_catalog/bindings/document.lm2#L67562)

  **Фрагмент исходного примера:**

  ```c
    fprintf(stderr, "Couldn't allocate memory for parser\n");
    return 1;
  }

  XML_SetUserData(parser, &depth);
  XML_SetElementHandler(parser, startElement, endElement);

  do {
    void *const buf = XML_GetBuffer(parser, BUFFER_SIZE);
    if (! buf) {
      fprintf(stderr, "Couldn't allocate memory for buffer\n");
      XML_ParserFree(parser);
      return 1;
  ```

  Передайте XML через стандартный ввод. Лицензия примера — MIT (library); upstream-declared KDE BSD buildsystem license for CMake files.

  **Форма вызова [`XML_SetElementHandler`](../../docs/core_catalog/bindings/document.lm2#L67562):**

  ```lm2
  document\markup\expat\XML_SetElementHandler(input_parser input_start input_end)
  ```

  **Реализация C:** [xmlparse.c:2061](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2061)

  Источник: [expat.h:579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-579) · [Адаптер LMX: document.lm2:67554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-67554) · [elements.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fexpat%2Fexamples%2Felements.c&lang=ru#line-87)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_2e2aa41854eb3787).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetEncoding`](../../docs/core_catalog/bindings/document.lm2#L67908)

  **Форма вызова [`XML_SetEncoding`](../../docs/core_catalog/bindings/document.lm2#L67908):**

  ```lm2
  document\markup\expat\XML_SetEncoding(input_parser input_encoding)
  ```

  **Реализация C:** [xmlparse.c:1693](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-1693)

  Источник: [expat.h:718](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-718) · [Адаптер LMX: document.lm2:67900](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-67900)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_f6690b77df546973).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetEndCdataSectionHandler`](../../docs/core_catalog/bindings/document.lm2#L67390)

  **Форма вызова [`XML_SetEndCdataSectionHandler`](../../docs/core_catalog/bindings/document.lm2#L67390):**

  ```lm2
  document\markup\expat\XML_SetEndCdataSectionHandler(input_parser input_end)
  ```

  **Реализация C:** [xmlparse.c:2119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2119)

  Источник: [expat.h:608](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-608) · [Адаптер LMX: document.lm2:67384](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-67384)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_dee98d1c89ec874d).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetEndDoctypeDeclHandler`](../../docs/core_catalog/bindings/document.lm2#L67401)

  **Форма вызова [`XML_SetEndDoctypeDeclHandler`](../../docs/core_catalog/bindings/document.lm2#L67401):**

  ```lm2
  document\markup\expat\XML_SetEndDoctypeDeclHandler(input_parser input_end)
  ```

  **Реализация C:** [xmlparse.c:2158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2158)

  Источник: [expat.h:634](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-634) · [Адаптер LMX: document.lm2:67395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-67395)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_a6c38536e31815c5).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetEndElementHandler`](../../docs/core_catalog/bindings/document.lm2#L67412)

  **Форма вызова [`XML_SetEndElementHandler`](../../docs/core_catalog/bindings/document.lm2#L67412):**

  ```lm2
  document\markup\expat\XML_SetEndElementHandler(input_parser input_handler)
  ```

  **Реализация C:** [xmlparse.c:2076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2076)

  Источник: [expat.h:586](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-586) · [Адаптер LMX: document.lm2:67406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-67406)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_0d0ec409060bdff5).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetEndNamespaceDeclHandler`](../../docs/core_catalog/bindings/document.lm2#L67423)

  **Форма вызова [`XML_SetEndNamespaceDeclHandler`](../../docs/core_catalog/bindings/document.lm2#L67423):**

  ```lm2
  document\markup\expat\XML_SetEndNamespaceDeclHandler(input_parser input_end)
  ```

  **Реализация C:** [xmlparse.c:2194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2194)

  Источник: [expat.h:653](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-653) · [Адаптер LMX: document.lm2:67417](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-67417)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_484ddf04e0aaf05d).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetEntityDeclHandler`](../../docs/core_catalog/bindings/document.lm2#L67434)

  **Форма вызова [`XML_SetEntityDeclHandler`](../../docs/core_catalog/bindings/document.lm2#L67434):**

  ```lm2
  document\markup\expat\XML_SetEntityDeclHandler(input_parser input_handler)
  ```

  **Реализация C:** [xmlparse.c:2253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2253)

  Источник: [expat.h:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-396) · [Адаптер LMX: document.lm2:67428](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-67428)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_965075ee6f9785fd).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetExternalEntityRefHandler`](../../docs/core_catalog/bindings/document.lm2#L67445)

  **Форма вызова [`XML_SetExternalEntityRefHandler`](../../docs/core_catalog/bindings/document.lm2#L67445):**

  ```lm2
  document\markup\expat\XML_SetExternalEntityRefHandler(input_parser input_handler)
  ```

  **Реализация C:** [xmlparse.c:2208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2208)

  Источник: [expat.h:661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-661) · [Адаптер LMX: document.lm2:67439](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-67439)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_b25eff3919e44acf).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetExternalEntityRefHandlerArg`](../../docs/core_catalog/bindings/document.lm2#L67830)

  **Форма вызова [`XML_SetExternalEntityRefHandlerArg`](../../docs/core_catalog/bindings/document.lm2#L67830):**

  ```lm2
  document\markup\expat\XML_SetExternalEntityRefHandlerArg(input_parser input_arg)
  ```

  **Реализация C:** [xmlparse.c:2215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2215)

  Источник: [expat.h:669](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-669) · [Адаптер LMX: document.lm2:67824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-67824)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_1c22ae0285a72254).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetHashSalt`](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_e3adcb4782dc1a7e)

  устарел с Expat 2.8.0.

  **Форма вызова `XML_SetHashSalt`:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

  **Реализация C:** [xmlparse.c:2311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2311)

  Источник: [xmlparse.c:2309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2309) · [expat.h:934](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-934) · [Описание LMX: xlsxio_expat.lmx:136](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fxlsxio_expat.lmx&lang=ru#line-136)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_e3adcb4782dc1a7e).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetHashSalt16Bytes`](../../docs/core_catalog/bindings/document.lm2#L67667)

  **Форма вызова [`XML_SetHashSalt16Bytes`](../../docs/core_catalog/bindings/document.lm2#L67667):**

  ```lm2
  document\markup\expat\XML_SetHashSalt16Bytes(input_parser input_entropy)
  ```

  <a id="worked-capi_b6cc821d0286eb16"></a>
  **Пример на LMX · `XML_SetHashSalt16Bytes`**

  Соберём входные данные для `XML_SetHashSalt16Bytes` в одном описании метода.

  ```lm2
  ReadXMLSetHashSalt16Bytes:
      document\markup\expat\XML_Parser: parser
      const: @[]uint8_t: entropy
      return: document\markup\expat\XML_Bool
      run:
          return: document\markup\expat\XML_SetHashSalt16Bytes(parser entropy)
  ```

  При вызове `run` получим значение типа `XML_Bool`. Его можно передать следующему методу с таким же типом входа.

  **Реализация C:** [xmlparse.c:2316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2316)

  Источник: [expat.h:944](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-944) · [Адаптер LMX: document.lm2:67660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-67660)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_b6cc821d0286eb16).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetNamespaceDeclHandler`](../../docs/core_catalog/bindings/document.lm2#L67586)

  **Форма вызова [`XML_SetNamespaceDeclHandler`](../../docs/core_catalog/bindings/document.lm2#L67586):**

  ```lm2
  document\markup\expat\XML_SetNamespaceDeclHandler(input_parser input_start input_end)
  ```

  **Реализация C:** [xmlparse.c:2177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2177)

  Источник: [expat.h:644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-644) · [Адаптер LMX: document.lm2:67578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-67578)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_b250b4e07ab4975a).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetNotStandaloneHandler`](../../docs/core_catalog/bindings/document.lm2#L67457)

  **Форма вызова [`XML_SetNotStandaloneHandler`](../../docs/core_catalog/bindings/document.lm2#L67457):**

  ```lm2
  document\markup\expat\XML_SetNotStandaloneHandler(input_parser input_handler)
  ```

  **Реализация C:** [xmlparse.c:2201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2201)

  Источник: [expat.h:657](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-657) · [Адаптер LMX: document.lm2:67450](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-67450)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_efdc3dc869b1a84d).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetNotationDeclHandler`](../../docs/core_catalog/bindings/document.lm2#L67468)

  **Форма вызова [`XML_SetNotationDeclHandler`](../../docs/core_catalog/bindings/document.lm2#L67468):**

  ```lm2
  document\markup\expat\XML_SetNotationDeclHandler(input_parser input_handler)
  ```

  **Реализация C:** [xmlparse.c:2171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2171)

  Источник: [expat.h:641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-641) · [Адаптер LMX: document.lm2:67462](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-67462)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_ce7de13d8d9cda3a).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetParamEntityParsing`](../../docs/core_catalog/bindings/document.lm2#L67680)

  **Форма вызова [`XML_SetParamEntityParsing`](../../docs/core_catalog/bindings/document.lm2#L67680):**

  ```lm2
  document\markup\expat\XML_SetParamEntityParsing(input_parser input_parsing)
  ```

  **Реализация C:** [xmlparse.c:2265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2265)

  Источник: [expat.h:921](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-921) · [Адаптер LMX: document.lm2:67672](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-67672)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_62c9b326f1331e78).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetProcessingInstructionHandler`](../../docs/core_catalog/bindings/document.lm2#L67479)

  **Форма вызова [`XML_SetProcessingInstructionHandler`](../../docs/core_catalog/bindings/document.lm2#L67479):**

  ```lm2
  document\markup\expat\XML_SetProcessingInstructionHandler(input_parser input_handler)
  ```

  **Реализация C:** [xmlparse.c:2089](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2089)

  Источник: [expat.h:593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-593) · [Адаптер LMX: document.lm2:67473](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-67473)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_eabd178e02e3e11f).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetPropertyBool`](../../docs/core_catalog/bindings/document.lm2#L67694)

  **Форма вызова [`XML_SetPropertyBool`](../../docs/core_catalog/bindings/document.lm2#L67694):**

  ```lm2
  document\markup\expat\XML_SetPropertyBool(input_parser input_property input_value)
  ```

  **Реализация C:** [xmlparse.c:3447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-3447)

  Источник: [expat.h:1116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-1116) · [Адаптер LMX: document.lm2:67685](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-67685)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_f7993c84d3164ab8).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetPropertyDouble`](../../docs/core_catalog/bindings/document.lm2#L67708)

  **Форма вызова [`XML_SetPropertyDouble`](../../docs/core_catalog/bindings/document.lm2#L67708):**

  ```lm2
  document\markup\expat\XML_SetPropertyDouble(input_parser input_property input_value)
  ```

  **Реализация C:** [xmlparse.c:3470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-3470)

  Источник: [expat.h:1119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-1119) · [Адаптер LMX: document.lm2:67699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-67699)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_47372c1b3b48b66b).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetPropertyUInt64`](../../docs/core_catalog/bindings/document.lm2#L67764)

  **Форма вызова [`XML_SetPropertyUInt64`](../../docs/core_catalog/bindings/document.lm2#L67764):**

  ```lm2
  document\markup\expat\XML_SetPropertyUInt64(input_parser input_property input_value)
  ```

  **Реализация C:** [xmlparse.c:3499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-3499)

  Источник: [expat.h:1122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-1122) · [Адаптер LMX: document.lm2:67755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-67755)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_b64ff9a5959b8413).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetReturnNSTriplet`](../../docs/core_catalog/bindings/document.lm2#L67794)

  **Форма вызова [`XML_SetReturnNSTriplet`](../../docs/core_catalog/bindings/document.lm2#L67794):**

  ```lm2
  document\markup\expat\XML_SetReturnNSTriplet(input_parser input_do_nst)
  ```

  **Реализация C:** [xmlparse.c:2006](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2006)

  Источник: [expat.h:702](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-702) · [Адаптер LMX: document.lm2:67788](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-67788)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_1eeb86dc0a90d0ba).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetSkippedEntityHandler`](../../docs/core_catalog/bindings/document.lm2#L67490)

  **Форма вызова [`XML_SetSkippedEntityHandler`](../../docs/core_catalog/bindings/document.lm2#L67490):**

  ```lm2
  document\markup\expat\XML_SetSkippedEntityHandler(input_parser input_handler)
  ```

  **Реализация C:** [xmlparse.c:2225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2225)

  Источник: [expat.h:672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-672) · [Адаптер LMX: document.lm2:67484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-67484)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_ffeabc04a4a77d5b).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetStartCdataSectionHandler`](../../docs/core_catalog/bindings/document.lm2#L67501)

  **Форма вызова [`XML_SetStartCdataSectionHandler`](../../docs/core_catalog/bindings/document.lm2#L67501):**

  ```lm2
  document\markup\expat\XML_SetStartCdataSectionHandler(input_parser input_start)
  ```

  **Реализация C:** [xmlparse.c:2112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2112)

  Источник: [expat.h:604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-604) · [Адаптер LMX: document.lm2:67495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-67495)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_08500afb4606471b).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetStartDoctypeDeclHandler`](../../docs/core_catalog/bindings/document.lm2#L67525)

  **Форма вызова [`XML_SetStartDoctypeDeclHandler`](../../docs/core_catalog/bindings/document.lm2#L67525):**

  ```lm2
  document\markup\expat\XML_SetStartDoctypeDeclHandler(input_parser input_start)
  ```

  **Реализация C:** [xmlparse.c:2151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2151)

  Источник: [expat.h:630](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-630) · [Адаптер LMX: document.lm2:67519](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-67519)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_854408799efbcc16).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetStartElementHandler`](../../docs/core_catalog/bindings/document.lm2#L67549)

  **Форма вызова [`XML_SetStartElementHandler`](../../docs/core_catalog/bindings/document.lm2#L67549):**

  ```lm2
  document\markup\expat\XML_SetStartElementHandler(input_parser input_handler)
  ```

  **Реализация C:** [xmlparse.c:2070](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2070)

  Источник: [expat.h:583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-583) · [Адаптер LMX: document.lm2:67543](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-67543)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_28d1d33903a48ba3).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetStartNamespaceDeclHandler`](../../docs/core_catalog/bindings/document.lm2#L67573)

  **Форма вызова [`XML_SetStartNamespaceDeclHandler`](../../docs/core_catalog/bindings/document.lm2#L67573):**

  ```lm2
  document\markup\expat\XML_SetStartNamespaceDeclHandler(input_parser input_start)
  ```

  **Реализация C:** [xmlparse.c:2187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2187)

  Источник: [expat.h:649](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-649) · [Адаптер LMX: document.lm2:67567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-67567)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_a8d752857e97365f).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetUnknownEncodingHandler`](../../docs/core_catalog/bindings/document.lm2#L67600)

  **Форма вызова [`XML_SetUnknownEncodingHandler`](../../docs/core_catalog/bindings/document.lm2#L67600):**

  ```lm2
  document\markup\expat\XML_SetUnknownEncodingHandler(input_parser input_handler input_encodingHandlerData)
  ```

  **Реализация C:** [xmlparse.c:2232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2232)

  Источник: [expat.h:676](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-676) · [Адаптер LMX: document.lm2:67591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-67591)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_ffa691af2a3a42cc).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetUserData`](../../docs/core_catalog/bindings/document.lm2#L67850)

  **Фрагмент исходного примера:**

  ```c
  if (! parser) {
    fprintf(stderr, "Couldn't allocate memory for parser\n");
    return 1;
  }

  XML_SetUserData(parser, &depth);
  XML_SetElementHandler(parser, startElement, endElement);

  do {
    void *const buf = XML_GetBuffer(parser, BUFFER_SIZE);
    if (! buf) {
      fprintf(stderr, "Couldn't allocate memory for buffer\n");
      XML_ParserFree(parser);
  ```

  Передайте XML через стандартный ввод. Лицензия примера — MIT (library); upstream-declared KDE BSD buildsystem license for CMake files.

  **Форма вызова [`XML_SetUserData`](../../docs/core_catalog/bindings/document.lm2#L67850):**

  ```lm2
  document\markup\expat\XML_SetUserData(input_parser input_userData)
  ```

  **Реализация C:** [xmlparse.c:2016](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2016)

  Источник: [expat.h:706](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-706) · [Адаптер LMX: document.lm2:67844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-67844) · [elements.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fexpat%2Fexamples%2Felements.c&lang=ru#line-86)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_80fe0daacd35fea2).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetXmlDeclHandler`](../../docs/core_catalog/bindings/document.lm2#L67623)

  **Форма вызова [`XML_SetXmlDeclHandler`](../../docs/core_catalog/bindings/document.lm2#L67623):**

  ```lm2
  document\markup\expat\XML_SetXmlDeclHandler(input_parser input_xmldecl)
  ```

  **Реализация C:** [xmlparse.c:2259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2259)

  Источник: [expat.h:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-250) · [Адаптер LMX: document.lm2:67616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-67616)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_ef0ebe7d44df20aa).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_UseForeignDTD`](../../docs/core_catalog/bindings/document.lm2#L67329)

  **Форма вызова [`XML_UseForeignDTD`](../../docs/core_catalog/bindings/document.lm2#L67329):**

  ```lm2
  document\markup\expat\XML_UseForeignDTD(input_parser input_useDTD)
  ```

  **Реализация C:** [xmlparse.c:1990](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-1990)

  Источник: [expat.h:747](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-747) · [Адаптер LMX: document.lm2:67321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-67321)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_b343026eaf45adf0).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

### Позиции, ошибки и состояние разбора

| Аргументы | Назначение и использование |
| --- | --- |
| `parser` | Парсер или разобранный документ выбранной библиотеки. Options задаёт конфигурацию Gumbo; её же используют при освобождении output. |
| `code`, `status` | Код ошибки для текстового описания либо место для текущего XML_ParsingStatus. |

- [`document\markup\XML_ErrorString`](../../docs/core_catalog/bindings/document.lm2#L67242)

  **Фрагмент исходного примера:**

  ```c
    done = feof(stdin) ? XML_TRUE : XML_FALSE;

    if (XML_ParseBuffer64(parser, len, done) == XML_STATUS_ERROR) {
      fprintf(stderr, "Parse error at line %" PRIu64 ":\n%" XML_FMT_STR "\n",
              XML_GetCurrentLineNumber64(parser),
              XML_ErrorString(XML_GetErrorCode(parser)));
      XML_ParserFree(parser);
      return 1;
    }
  } while (! done);

  XML_ParserFree(parser);
  return 0;
  ```

  Передайте XML через стандартный ввод. Лицензия примера — MIT (library); upstream-declared KDE BSD buildsystem license for CMake files.

  **Форма вызова [`XML_ErrorString`](../../docs/core_catalog/bindings/document.lm2#L67242):**

  ```lm2
  document\markup\expat\XML_ErrorString(input_code)
  ```

  **Реализация C:** [xmlparse.c:3134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-3134)

  Источник: [expat.h:1035](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-1035) · [Адаптер LMX: document.lm2:67237](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-67237) · [elements.c:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fexpat%2Fexamples%2Felements.c&lang=ru#line-110)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_47aa5b7890ac2eb4).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_ExpatVersion`](../../docs/core_catalog/bindings/document.lm2#L68039)

  **Форма вызова [`XML_ExpatVersion`](../../docs/core_catalog/bindings/document.lm2#L68039):**

  ```lm2
  document\markup\expat\XML_ExpatVersion()
  ```

  **Реализация C:** [xmlparse.c:3242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-3242)

  Источник: [expat.h:1039](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-1039) · [Адаптер LMX: document.lm2:68034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-68034)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_580f9c57f65d092f).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_ExpatVersionInfo`](../../docs/core_catalog/bindings/document.lm2#L68023)

  **Форма вызова [`XML_ExpatVersionInfo`](../../docs/core_catalog/bindings/document.lm2#L68023):**

  ```lm2
  document\markup\expat\XML_ExpatVersionInfo()
  ```

  **Реализация C:** [xmlparse.c:3261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-3261)

  Источник: [expat.h:1051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-1051) · [Адаптер LMX: document.lm2:68018](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-68018)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_0206c199f66d1c0f).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_GetCurrentByteCount`](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_3c8b73831a16ce0a)

  устарел с Expat 2.9.0.

  **Форма вызова `XML_GetCurrentByteCount`:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

  **Реализация C:** [xmlparse.c:2971](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2971)

  Источник: [xmlparse.c:2969](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2969) · [expat.h:987](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-987) · [Описание LMX: xlsxio_expat.lmx:76](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fxlsxio_expat.lmx&lang=ru#line-76)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_3c8b73831a16ce0a).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_GetCurrentByteCount64`](../../docs/core_catalog/bindings/document.lm2#L67094)

  **Форма вызова [`XML_GetCurrentByteCount64`](../../docs/core_catalog/bindings/document.lm2#L67094):**

  ```lm2
  document\markup\expat\XML_GetCurrentByteCount64(input_parser)
  ```

  <a id="worked-capi_fa19884b4c447a37"></a>
  **Пример на LMX · `XML_GetCurrentByteCount64`**

  Сравним результат `XML_GetCurrentByteCount64` с порогом 16, включая саму границу.

  ```lm2
  uint64_t: measured := document\markup\expat\XML_GetCurrentByteCount64(parser)
  int: atLeast16 := measured >= 16
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  **Реализация C:** [xmlparse.c:2960](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2960)

  Источник: [expat.h:989](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-989) · [Адаптер LMX: document.lm2:67089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-67089)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_fa19884b4c447a37).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_GetCurrentByteIndex`](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_2e5126f02e2cb4ea)

  устарел с Expat 2.9.0.

  **Форма вызова `XML_GetCurrentByteIndex`:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

  **Реализация C:** [xmlparse.c:2950](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2950)

  Источник: [xmlparse.c:2948](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2948) · [expat.h:979](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-979) · [Описание LMX: xlsxio_expat.lmx:78](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fxlsxio_expat.lmx&lang=ru#line-78)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_2e5126f02e2cb4ea).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_GetCurrentByteIndex64`](../../docs/core_catalog/bindings/document.lm2#L67076)

  **Форма вызова [`XML_GetCurrentByteIndex64`](../../docs/core_catalog/bindings/document.lm2#L67076):**

  ```lm2
  document\markup\expat\XML_GetCurrentByteIndex64(input_parser)
  ```

  **Реализация C:** [xmlparse.c:2938](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2938)

  Источник: [expat.h:980](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-980) · [Адаптер LMX: document.lm2:67071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-67071)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_dd08d162f8255bfd).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_GetCurrentColumnNumber`](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_8f61b7318e3fdeca)

  устарел с Expat 2.9.0.

  **Форма вызова `XML_GetCurrentColumnNumber`:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

  **Реализация C:** [xmlparse.c:3068](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-3068)

  Источник: [xmlparse.c:3066](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-3066) · [expat.h:976](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-976) · [Описание LMX: xlsxio_expat.lmx:80](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fxlsxio_expat.lmx&lang=ru#line-80)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_8f61b7318e3fdeca).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_GetCurrentColumnNumber64`](../../docs/core_catalog/bindings/document.lm2#L67099)

  **Форма вызова [`XML_GetCurrentColumnNumber64`](../../docs/core_catalog/bindings/document.lm2#L67099):**

  ```lm2
  document\markup\expat\XML_GetCurrentColumnNumber64(input_parser)
  ```

  **Реализация C:** [xmlparse.c:3055](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-3055)

  Источник: [expat.h:977](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-977) · [Адаптер LMX: document.lm2:67089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-67089)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_c03f745c58a8484e).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_GetCurrentLineNumber`](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_1ad544854b5b006b)

  устарел с Expat 2.9.0.

  **Форма вызова `XML_GetCurrentLineNumber`:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

  **Реализация C:** [xmlparse.c:3045](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-3045)

  Источник: [xmlparse.c:3043](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-3043) · [expat.h:973](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-973) · [Описание LMX: xlsxio_expat.lmx:82](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fxlsxio_expat.lmx&lang=ru#line-82)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_1ad544854b5b006b).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_GetCurrentLineNumber64`](../../docs/core_catalog/bindings/document.lm2#L67104)

  **Фрагмент исходного примера:**

  ```c

    done = feof(stdin) ? XML_TRUE : XML_FALSE;

    if (XML_ParseBuffer64(parser, len, done) == XML_STATUS_ERROR) {
      fprintf(stderr, "Parse error at line %" PRIu64 ":\n%" XML_FMT_STR "\n",
              XML_GetCurrentLineNumber64(parser),
              XML_ErrorString(XML_GetErrorCode(parser)));
      XML_ParserFree(parser);
      return 1;
    }
  } while (! done);

  XML_ParserFree(parser);
  ```

  Передайте XML через стандартный ввод. Лицензия примера — MIT (library); upstream-declared KDE BSD buildsystem license for CMake files.

  **Форма вызова [`XML_GetCurrentLineNumber64`](../../docs/core_catalog/bindings/document.lm2#L67104):**

  ```lm2
  document\markup\expat\XML_GetCurrentLineNumber64(input_parser)
  ```

  **Реализация C:** [xmlparse.c:3032](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-3032)

  Источник: [expat.h:974](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-974) · [Адаптер LMX: document.lm2:67089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-67089) · [elements.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fexpat%2Fexamples%2Felements.c&lang=ru#line-109)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_34b7ef32abb4b031).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_GetErrorCode`](../../docs/core_catalog/bindings/document.lm2#L67044)

  **Фрагмент исходного примера:**

  ```c
    done = feof(stdin) ? XML_TRUE : XML_FALSE;

    if (XML_ParseBuffer64(parser, len, done) == XML_STATUS_ERROR) {
      fprintf(stderr, "Parse error at line %" PRIu64 ":\n%" XML_FMT_STR "\n",
              XML_GetCurrentLineNumber64(parser),
              XML_ErrorString(XML_GetErrorCode(parser)));
      XML_ParserFree(parser);
      return 1;
    }
  } while (! done);

  XML_ParserFree(parser);
  return 0;
  ```

  Передайте XML через стандартный ввод. Лицензия примера — MIT (library); upstream-declared KDE BSD buildsystem license for CMake files.

  **Форма вызова [`XML_GetErrorCode`](../../docs/core_catalog/bindings/document.lm2#L67044):**

  ```lm2
  document\markup\expat\XML_GetErrorCode(input_parser)
  ```

  **Реализация C:** [xmlparse.c:2931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2931)

  Источник: [expat.h:950](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-950) · [Адаптер LMX: document.lm2:67039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-67039) · [elements.c:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fexpat%2Fexamples%2Felements.c&lang=ru#line-110)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_73a8f7b613882994).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_GetParsingStatus`](../../docs/core_catalog/bindings/document.lm2#L67872)

  **Форма вызова [`XML_GetParsingStatus`](../../docs/core_catalog/bindings/document.lm2#L67872):**

  ```lm2
  document\markup\expat\XML_GetParsingStatus(input_parser input_status)
  ```

  **Реализация C:** [xmlparse.c:2923](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2923)

  Источник: [expat.h:868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-868) · [Адаптер LMX: document.lm2:67866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-67866)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_e4b7490eea144f01).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

<a id="example-capi_34b7ef32abb4b031"></a>
#### Пример на LMX · `XML_GetCurrentLineNumber64`

В XML запишем `<root>`, `<item/>` и `</root>` на трёх строках без переноса после последней. Запросим позицию Expat по окончании разбора.

```lm2
XmlLine:
    document\markup\expat\XML_Parser: parser
    return: uint64_t
    run:
        return: document\markup\expat\XML_GetCurrentLineNumber64(parser)
```

Нумерация начинается с единицы. После закрывающего тега текущей остаётся строка 3.

[`XML_GetCurrentLineNumber64`](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_34b7ef32abb4b031) · [Исходные данные](../../docs/core_catalog/bindings/xlsxio_expat.help.lm2#L48) · [Проверка вызова](../../docs/core_catalog/bindings/xlsxio_expat.help.lm2#L61)

**Практические примеры**

- [Читать XML событиями Expat](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#scenario-more_data_expat_events)

### Буферы и данные парсера

| Аргументы | Назначение и использование |
| --- | --- |
| `parser` | Парсер или разобранный документ выбранной библиотеки. Options задаёт конфигурацию Gumbo; её же используют при освобождении output. |
| `size`, `len` | Порция исходного текста и её длина в байтах; isFinal завершает поток Expat. MD4C передаёт готовые порции HTML в process_output с userdata. |
| `property`, `value`, `ptr`, `offset`, `model` | Память/модель содержимого, выделенная парсером, либо запрашиваемое свойство. Offset получает смещение текущего участка входного контекста. |

- [`document\markup\XML_FreeContentModel`](../../docs/core_catalog/bindings/document.lm2#L67861)

  **Фрагмент исходного примера:**

  ```c
  static void XMLCALL
  handleElementDeclaration(void *userData, const XML_Char *name,
                           XML_Content *model) {
    XML_Parser parser = userData;
    const bool success = dumpContentModel(name, model);
    XML_FreeContentModel(parser, model);
    if (! success) {
      XML_StopParser(parser, /* resumable= */ XML_FALSE);
    }
  }

  int
  main(void) {
  ```

  Передайте XML через стандартный ввод. Лицензия примера — MIT (library); upstream-declared KDE BSD buildsystem license for CMake files.

  **Форма вызова [`XML_FreeContentModel`](../../docs/core_catalog/bindings/document.lm2#L67861):**

  ```lm2
  document\markup\expat\XML_FreeContentModel(input_parser input_model)
  ```

  **Реализация C:** [xmlparse.c:3078](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-3078)

  Источник: [expat.h:1014](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-1014) · [Адаптер LMX: document.lm2:67855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-67855) · [element_declarations.c:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fexpat%2Fexamples%2Felement_declarations.c&lang=ru#line-183)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_87474315b2bf15c3).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_GetBase`](../../docs/core_catalog/bindings/document.lm2#L67085)

  **Форма вызова [`XML_GetBase`](../../docs/core_catalog/bindings/document.lm2#L67085):**

  ```lm2
  document\markup\expat\XML_GetBase(input_parser)
  ```

  **Реализация C:** [xmlparse.c:2040](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2040)

  Источник: [expat.h:761](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-761) · [Адаптер LMX: document.lm2:67080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-67080)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_373d980f444c88ae).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_GetBuffer`](../../docs/core_catalog/bindings/document.lm2#L67805)

  **Фрагмент исходного примера:**

  ```c

  XML_SetUserData(parser, &depth);
  XML_SetElementHandler(parser, startElement, endElement);

  do {
    void *const buf = XML_GetBuffer(parser, BUFFER_SIZE);
    if (! buf) {
      fprintf(stderr, "Couldn't allocate memory for buffer\n");
      XML_ParserFree(parser);
      return 1;
    }

    const size_t len = fread(buf, 1, BUFFER_SIZE, stdin);
  ```

  Передайте XML через стандартный ввод. Лицензия примера — MIT (library); upstream-declared KDE BSD buildsystem license for CMake files.

  **Форма вызова [`XML_GetBuffer`](../../docs/core_catalog/bindings/document.lm2#L67805):**

  ```lm2
  document\markup\expat\XML_GetBuffer(input_parser input_len)
  ```

  **Реализация C:** [xmlparse.c:2725](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2725)

  Источник: [expat.h:793](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-793) · [Адаптер LMX: document.lm2:67798](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-67798) · [elements.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fexpat%2Fexamples%2Felements.c&lang=ru#line-90)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_bb3ecd4e78be4eec).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_GetBuffer64`](../../docs/core_catalog/bindings/document.lm2#L67950)

  **Форма вызова [`XML_GetBuffer64`](../../docs/core_catalog/bindings/document.lm2#L67950):**

  ```lm2
  document\markup\expat\XML_GetBuffer64(input_parser input_len)
  ```

  **Реализация C:** [xmlparse.c:2738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2738)

  Источник: [expat.h:797](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-797) · [Адаптер LMX: document.lm2:67943](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-67943)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_98c2d91e795620fc).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_GetIdAttributeIndex`](../../docs/core_catalog/bindings/document.lm2#L67062)

  **Форма вызова [`XML_GetIdAttributeIndex`](../../docs/core_catalog/bindings/document.lm2#L67062):**

  ```lm2
  document\markup\expat\XML_GetIdAttributeIndex(input_parser)
  ```

  **Реализация C:** [xmlparse.c:2054](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2054)

  Источник: [expat.h:779](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-779) · [Адаптер LMX: document.lm2:67057](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-67057)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_85a480f05b1d394b).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_GetInputContext`](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_bac70aff323f748c)

  устарел с Expat 2.9.0.

  **Форма вызова `XML_GetInputContext`:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

  **Реализация C:** [xmlparse.c:3000](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-3000)

  Источник: [xmlparse.c:2998](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2998) · [expat.h:1003](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-1003) · [Описание LMX: xlsxio_expat.lmx:90](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fxlsxio_expat.lmx&lang=ru#line-90)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_bac70aff323f748c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_GetInputContext64`](../../docs/core_catalog/bindings/document.lm2#L67938)

  **Форма вызова [`XML_GetInputContext64`](../../docs/core_catalog/bindings/document.lm2#L67938):**

  ```lm2
  document\markup\expat\XML_GetInputContext64(input_parser input_offset input_size)
  ```

  **Реализация C:** [xmlparse.c:2979](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2979)

  Источник: [expat.h:1005](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-1005) · [Адаптер LMX: document.lm2:67929](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-67929)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_dd8288bf54fed455).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_GetPropertyBool`](../../docs/core_catalog/bindings/document.lm2#L67722)

  **Форма вызова [`XML_GetPropertyBool`](../../docs/core_catalog/bindings/document.lm2#L67722):**

  ```lm2
  document\markup\expat\XML_GetPropertyBool(input_parser input_property input_value)
  ```

  **Реализация C:** [xmlparse.c:3529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-3529)

  Источник: [expat.h:1107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-1107) · [Адаптер LMX: document.lm2:67713](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-67713)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_714bed509313ae45).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_GetPropertyDouble`](../../docs/core_catalog/bindings/document.lm2#L67736)

  **Форма вызова [`XML_GetPropertyDouble`](../../docs/core_catalog/bindings/document.lm2#L67736):**

  ```lm2
  document\markup\expat\XML_GetPropertyDouble(input_parser input_property input_value)
  ```

  **Реализация C:** [xmlparse.c:3556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-3556)

  Источник: [expat.h:1110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-1110) · [Адаптер LMX: document.lm2:67727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-67727)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_10a19c4c3251c35f).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_GetPropertyUInt64`](../../docs/core_catalog/bindings/document.lm2#L67750)

  **Форма вызова [`XML_GetPropertyUInt64`](../../docs/core_catalog/bindings/document.lm2#L67750):**

  ```lm2
  document\markup\expat\XML_GetPropertyUInt64(input_parser input_property input_value)
  ```

  **Реализация C:** [xmlparse.c:3585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-3585)

  Источник: [expat.h:1113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-1113) · [Адаптер LMX: document.lm2:67741](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-67741)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_165a7bd9809470a1).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_GetSpecifiedAttributeCount`](../../docs/core_catalog/bindings/document.lm2#L67067)

  **Форма вызова [`XML_GetSpecifiedAttributeCount`](../../docs/core_catalog/bindings/document.lm2#L67067):**

  ```lm2
  document\markup\expat\XML_GetSpecifiedAttributeCount(input_parser)
  ```

  <a id="worked-capi_7ecae66ef4559ba7"></a>
  **Пример на LMX · `XML_GetSpecifiedAttributeCount`**

  Сравним результат `XML_GetSpecifiedAttributeCount` с порогом 16, включая саму границу.

  ```lm2
  int: measured := document\markup\expat\XML_GetSpecifiedAttributeCount(parser)
  int: atLeast16 := measured >= 16
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  **Реализация C:** [xmlparse.c:2047](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2047)

  Источник: [expat.h:770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-770) · [Адаптер LMX: document.lm2:67057](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-67057)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_7ecae66ef4559ba7).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_MemFree`](../../docs/core_catalog/bindings/document.lm2#L67840)

  **Форма вызова [`XML_MemFree`](../../docs/core_catalog/bindings/document.lm2#L67840):**

  ```lm2
  document\markup\expat\XML_MemFree(input_parser input_ptr)
  ```

  **Реализация C:** [xmlparse.c:3108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-3108)

  Источник: [expat.h:1027](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-1027) · [Адаптер LMX: document.lm2:67834](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-67834)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_7704fc04908fea29).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_MemMalloc`](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_d7a9b4b51bc49ae8)

  **Форма вызова `XML_MemMalloc`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [xmlparse.c:3088](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-3088)

  Источник: [expat.h:1020](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-1020) · [Описание LMX: xlsxio_expat.lmx:99](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fxlsxio_expat.lmx&lang=ru#line-99)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_d7a9b4b51bc49ae8).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_MemRealloc`](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_7bd378b9cde779d8)

  **Форма вызова `XML_MemRealloc`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [xmlparse.c:3098](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-3098)

  Источник: [expat.h:1024](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-1024) · [Описание LMX: xlsxio_expat.lmx:100](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fxlsxio_expat.lmx&lang=ru#line-100)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_7bd378b9cde779d8).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

### Текст, имена и операции над деревом

| Аргументы | Назначение и использование |
| --- | --- |
| `xml`, `x` | Парсер или разобранный документ выбранной библиотеки. Options задаёт конфигурацию Gumbo; её же используют при освобождении output. |
| `s`, `input`, `input_size`, `userdata`, `process_output` | Порция исходного текста и её длина в байтах; isFinal завершает поток Expat. MD4C передаёт готовые порции HTML в process_output с userdata. |
| `name`, `attr`, `value`, `txt`, `idx`, `off`, `dest`, `target` | Имя/значение элемента или атрибута ezXML, индекс одноимённого ребёнка и место вставки; off задаёт позицию текста при вставке. |

- [`document\markup\ezxml_attr`](../../docs/core_catalog/bindings/document.lm2#L68295)

  возвращает значение запрошенного атрибута тега или NULL, если не найдено

  **Форма вызова [`ezxml_attr`](../../docs/core_catalog/bindings/document.lm2#L68295):**

  ```lm2
  document\markup\ezxml\ezxml_attr(input_xml input_attr)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  возвращает значение запрошенного атрибута тега или NULL, если не найдено

  </details>

  **Реализация C:** [ezxml.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=ru#line-76)

  Источник: [ezxml.c:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=ru#line-75) · [ezxml.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.h&lang=ru#line-93) · [Адаптер LMX: document.lm2:68287](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-68287)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_ezxml.ru.md#method-capi_d40db43917262b03).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML](https://ru.wikipedia.org/wiki/XML) · [Исходники автора: ezxml](https://sourceforge.net/projects/ezxml/files/)

- [`document\markup\ezxml_cut`](../../docs/core_catalog/bindings/document.lm2#L68241)

  удаляет тег вместе с его подтегами, не освобождая его memory

  **Форма вызова [`ezxml_cut`](../../docs/core_catalog/bindings/document.lm2#L68241):**

  ```lm2
  document\markup\ezxml\ezxml_cut(input_xml)
  ```

  <a id="worked-capi_23e3cb58bf89e52b"></a>
  **Пример на LMX · `ezxml_cut`**

  Соберём входные данные для `ezxml_cut` в одном описании метода.

  ```lm2
  ReadEzxmlCut:
      document\markup\ezxml\ezxml_t: xml
      return: document\markup\ezxml\ezxml_t
      run:
          return: document\markup\ezxml\ezxml_cut(xml)
  ```

  При вызове `run` получим значение типа `ezxml_t`. Его можно передать следующему методу с таким же типом входа.

  **Реализация C:** [ezxml.c:966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=ru#line-966)

  Источник: [ezxml.c:965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=ru#line-965) · [ezxml.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.h&lang=ru#line-150) · [Адаптер LMX: document.lm2:68235](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-68235)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_ezxml.ru.md#method-capi_23e3cb58bf89e52b).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML](https://ru.wikipedia.org/wiki/XML) · [Исходники автора: ezxml](https://sourceforge.net/projects/ezxml/files/)

- [`document\markup\ezxml_error`](../../docs/core_catalog/bindings/document.lm2#L68251)

  возвращает сообщение об ошибке parser или пустую string, если ее нет

  **Форма вызова [`ezxml_error`](../../docs/core_catalog/bindings/document.lm2#L68251):**

  ```lm2
  document\markup\ezxml\ezxml_error(input_xml)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  вернуть сообщение об ошибке parser или пустую string, если ее нет

  </details>

  **Реализация C:** [ezxml.c:827](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=ru#line-827)

  Источник: [ezxml.c:826](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=ru#line-826) · [ezxml.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.h&lang=ru#line-115) · [Адаптер LMX: document.lm2:68245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-68245)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_ezxml.ru.md#method-capi_faee904cba24c597).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML](https://ru.wikipedia.org/wiki/XML) · [Исходники автора: ezxml](https://sourceforge.net/projects/ezxml/files/)

- [`document\markup\ezxml_free`](../../docs/core_catalog/bindings/document.lm2#L68270)

  освобождает memory, выделенную для structure ezxml

  **Форма вызова [`ezxml_free`](../../docs/core_catalog/bindings/document.lm2#L68270):**

  ```lm2
  document\markup\ezxml\ezxml_free(input_xml)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  освободить memory, выделенную для structure ezxml

  </details>

  **Реализация C:** [ezxml.c:784](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=ru#line-784)

  Источник: [ezxml.c:783](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=ru#line-783) · [ezxml.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.h&lang=ru#line-112) · [Адаптер LMX: document.lm2:68265](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-68265)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_ezxml.ru.md#method-capi_29727c81456c35c2).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: XML](https://ru.wikipedia.org/wiki/XML) · [Исходники автора: ezxml](https://sourceforge.net/projects/ezxml/files/)

- [`document\markup\ezxml_get`](../../docs/core_catalog/bindings/help/documents_ezxml.md#method-capi_e15635c914c8e95e)

  Обходит структуру ezxml для получения определенного вложенного тега. Принимает список имен и index тегов переменной длины. Список argument должен завершаться либо index -1, либо именем пустого строкового тега. Пример: title = ezxml_get(library, "shelf", 0, "book", 2, "title", -1); . Возвращает название третьей книги на первой полке библиотеки. Возвращает NULL, если не найдено.

  **Форма вызова `ezxml_get`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [ezxml.c:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=ru#line-111)

  Источник: [ezxml.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.h&lang=ru#line-96) · [Описание LMX: documents_ezxml.lmx:48](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdocuments_ezxml.lmx&lang=ru#line-48) · [ezxml.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.h&lang=ru#line-102) · [Описание LMX: documents_ezxml.lmx:48](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdocuments_ezxml.lmx&lang=ru#line-48)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_ezxml.ru.md#method-capi_e15635c914c8e95e).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML](https://ru.wikipedia.org/wiki/XML) · [Исходники автора: ezxml](https://sourceforge.net/projects/ezxml/files/)

- [`document\markup\ezxml_idx`](../../docs/core_catalog/bindings/document.lm2#L68392)

  Возвращает N-й тег с тем же именем в том же разделе на той же глубине или NULL, если он не найден. index 0 возвращает указанный тег.

  **Форма вызова [`ezxml_idx`](../../docs/core_catalog/bindings/document.lm2#L68392):**

  ```lm2
  document\markup\ezxml\ezxml_idx(input_xml input_idx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  возвращает N-й тег с тем же именем в том же подразделе или NULL, если не найден

  </details>

  **Реализация C:** [ezxml.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=ru#line-69)

  Источник: [ezxml.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=ru#line-67) · [ezxml.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.h&lang=ru#line-83) · [Адаптер LMX: document.lm2:68383](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-68383)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_ezxml.ru.md#method-capi_e808c9fb7010b0a3).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML](https://ru.wikipedia.org/wiki/XML) · [Исходники автора: ezxml](https://sourceforge.net/projects/ezxml/files/)

- [`document\markup\ezxml_insert`](../../docs/core_catalog/bindings/document.lm2#L68378)

  вставляет существующий тег в structure ezxml

  **Форма вызова [`ezxml_insert`](../../docs/core_catalog/bindings/document.lm2#L68378):**

  ```lm2
  document\markup\ezxml\ezxml_insert(input_xml input_dest input_off)
  ```

  **Реализация C:** [ezxml.c:849](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=ru#line-849)

  Источник: [ezxml.c:848](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=ru#line-848) · [ezxml.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.h&lang=ru#line-153) · [Адаптер LMX: document.lm2:68368](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-68368)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_ezxml.ru.md#method-capi_6f2046823b043242).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML](https://ru.wikipedia.org/wiki/XML) · [Исходники автора: ezxml](https://sourceforge.net/projects/ezxml/files/)

- [`document\markup\ezxml_new`](../../docs/core_catalog/bindings/document.lm2#L68220)

  возвращает новую пустую structure ezxml с заданным именем корневого тега

  **Форма вызова [`ezxml_new`](../../docs/core_catalog/bindings/document.lm2#L68220):**

  ```lm2
  document\markup\ezxml\ezxml_new(input_name)
  ```

  **Реализация C:** [ezxml.c:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=ru#line-834)

  Источник: [ezxml.c:833](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=ru#line-833) · [ezxml.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.h&lang=ru#line-118) · [Адаптер LMX: document.lm2:68214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-68214)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_ezxml.ru.md#method-capi_9bc2d779acaa09fb).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: XML](https://ru.wikipedia.org/wiki/XML) · [Исходники автора: ezxml](https://sourceforge.net/projects/ezxml/files/)

- [`document\markup\ezxml_pi`](../../docs/core_catalog/bindings/document.lm2#L68319)

  возвращает завершенный array инструкций обработки NULL для заданной цели

  **Форма вызова [`ezxml_pi`](../../docs/core_catalog/bindings/document.lm2#L68319):**

  ```lm2
  document\markup\ezxml\ezxml_pi(input_xml input_target)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  возвращает array инструкций обработки с нулевым завершением для заданной цели

  </details>

  **Реализация C:** [ezxml.c:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=ru#line-124)

  Источник: [ezxml.c:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=ru#line-122) · [ezxml.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.h&lang=ru#line-108) · [Адаптер LMX: document.lm2:68311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-68311)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_ezxml.ru.md#method-capi_98090be0e798bf9f).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML](https://ru.wikipedia.org/wiki/XML) · [Исходники автора: ezxml](https://sourceforge.net/projects/ezxml/files/)

- [`document\markup\ezxml_set_attr`](../../docs/core_catalog/bindings/document.lm2#L68347)

  Устанавливает данный атрибут тега или добавляет новый атрибут, если он не найден. Значение NULL удалит указанный атрибут. Возвращает указанный тег.

  **Форма вызова [`ezxml_set_attr`](../../docs/core_catalog/bindings/document.lm2#L68347):**

  ```lm2
  document\markup\ezxml\ezxml_set_attr(input_xml input_name input_value)
  ```

  **Реализация C:** [ezxml.c:918](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=ru#line-918)

  Источник: [ezxml.c:916](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=ru#line-916) · [ezxml.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.h&lang=ru#line-139) · [Адаптер LMX: document.lm2:68336](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-68336)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_ezxml.ru.md#method-capi_de5b4a1fa60dd301).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML](https://ru.wikipedia.org/wiki/XML) · [Исходники автора: ezxml](https://sourceforge.net/projects/ezxml/files/)

- [`document\markup\ezxml_set_flag`](../../docs/core_catalog/bindings/document.lm2#L68405)

  устанавливает flag для данного тега и возвращает тег

  **Форма вызова [`ezxml_set_flag`](../../docs/core_catalog/bindings/document.lm2#L68405):**

  ```lm2
  document\markup\ezxml\ezxml_set_flag(input_xml input_flag)
  ```

  **Реализация C:** [ezxml.c:959](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=ru#line-959)

  Источник: [ezxml.c:958](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=ru#line-958) · [ezxml.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.h&lang=ru#line-147) · [Адаптер LMX: document.lm2:68397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-68397)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_ezxml.ru.md#method-capi_bbe2b58e6c125af7).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML](https://ru.wikipedia.org/wiki/XML) · [Исходники автора: ezxml](https://sourceforge.net/projects/ezxml/files/)

- [`document\markup\ezxml_set_txt`](../../docs/core_catalog/bindings/document.lm2#L68331)

  устанавливает символьное содержимое для данного тега и возвращает тег

  **Форма вызова [`ezxml_set_txt`](../../docs/core_catalog/bindings/document.lm2#L68331):**

  ```lm2
  document\markup\ezxml\ezxml_set_txt(input_xml input_txt)
  ```

  **Реализация C:** [ezxml.c:907](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=ru#line-907)

  Источник: [ezxml.c:906](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=ru#line-906) · [ezxml.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.h&lang=ru#line-132) · [Адаптер LMX: document.lm2:68323](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-68323)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_ezxml.ru.md#method-capi_d1e703225cac16c7).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML](https://ru.wikipedia.org/wiki/XML) · [Исходники автора: ezxml](https://sourceforge.net/projects/ezxml/files/)

- [`document\markup\ezxml_toxml`](../../docs/core_catalog/bindings/document.lm2#L68261)

  Преобразует structure ezxml обратно в xml. Возвращает string данных XML, которую необходимо освободить.

  **Форма вызова [`ezxml_toxml`](../../docs/core_catalog/bindings/document.lm2#L68261):**

  ```lm2
  document\markup\ezxml\ezxml_toxml(input_xml)
  ```

  **Реализация C:** [ezxml.c:745](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=ru#line-745)

  Источник: [ezxml.c:743](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=ru#line-743) · [ezxml.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.h&lang=ru#line-104) · [Адаптер LMX: document.lm2:68255](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-68255)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_ezxml.ru.md#method-capi_3f78ca0b18a71760).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML](https://ru.wikipedia.org/wiki/XML) · [Исходники автора: ezxml](https://sourceforge.net/projects/ezxml/files/)

- [`document\markup\md_html`](../../docs/core_catalog/bindings/document.lm2#L68766)

  Преобразуйте Markdown в HTML.

  **Фрагмент исходного примера:**

  ```c

  /* Parse the document. This shall call our callbacks provided via the
   * md_renderer_t structure. */
  t0 = clock();

  ret = md_html(buf_in.data, (MD_SIZE)buf_in.size, process_output,
              (void*) &buf_out, p_flags, r_flags);

  t1 = clock();
  if(ret != 0) {
      fprintf(stderr, "Parsing failed.\n");
      goto out;
  }
  ```

  Текст Markdown поступает из указанного файла или со стандартного ввода. Лицензия примера — MIT.

  **Форма вызова [`md_html`](../../docs/core_catalog/bindings/document.lm2#L68766):**

  ```lm2
  document\markup\md4c\md_html(input_input input_input_size input_process_output input_userdata input_parser_flags input_renderer_flags)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Обратите внимание: генерируется только содержимое тега. Вызывающая сторона должна вручную сгенерировать верхний/нижний колонтитул HTML до/после вызова md_html().

  Ввод Params и input_size определяют ввод Markdown.
  callback process_output() вызывается с фрагментами вывода HTML.
  (Типичная реализация может просто выводить byte в файл или добавлять их в какой-либо buffer).
  Пользовательские данные Param просто передаются обратно в callback process_output().
  Параметр parser_flags — это flag из md4c.h, передаваемые в md_parse().
  Параметр render_flags — это bitmask MD_HTML_FLAG_xxxx.

  Возвращает -1 в случае ошибки (если md_parse() завершается неудачно.) Возвращает 0 в случае успеха.

  </details>

  **Реализация C:** [md4c-html.c:618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmd4c%2Fsrc%2Fmd4c-html.c&lang=ru#line-618)

  Источник: [md4c-html.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmd4c%2Fsrc%2Fmd4c-html.h&lang=ru#line-43) · [Адаптер LMX: document.lm2:68749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-68749) · [md4c-html.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmd4c%2Fsrc%2Fmd4c-html.h&lang=ru#line-59) · [Адаптер LMX: document.lm2:68749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-68749)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_md4c.ru.md#method-capi_cc00007eea7cd145).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Markdown](https://ru.wikipedia.org/wiki/Markdown) · [Исходник C: md4c-html.h:59 (md4c: md_html)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmd4c%2Fsrc%2Fmd4c-html.h&lang=ru#line-59) · [Адаптер LMX: document.lm2:68749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-68749)

  <a id="scenario-more_data_md4c_html"></a>
  **Преобразовать Markdown в HTML**

  Преобразуем абзац с выделением и амперсандом. Обработчик вывода собирает поступающие части HTML в ограниченный буфер и проверяет запас перед каждым копированием.

  ```lm3
  include: "../bindings/document.lm2"
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/documents_md4c.lm2"

  Md4CHtml:
      return: int
      run:
          []char: markdown := "Hello **world** & friends.\n\0"
          Md4cNative\OutputBuffer: output
          Standard\memset(@output, 0, sizeof(output))
          Standard\assert(document\markup\md_html(@markdown[0], (cast: (document\markup\md4c\MD_SIZE) Standard\strlen(@markdown[0])), Md4cNative\outputCallback(), @output, 0, 0) = 0)
          Standard\assert(Standard\strcmp(@output\text[0], "<p>Hello <strong>world</strong> &amp; friends.</p>\n") = 0)
          Standard\puts("<p>Hello <strong>world</strong> &amp; friends.</p>")
          return: 0
  ```

  Результат содержит strong для выделения и &amp; для амперсанда. Сравнение полной строки проверяет также перенос строки в конце абзаца.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_md4c_html.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_md4c_html.lm3&lang=ru&ref=main#line-1)

- [`document\markup\yxml_eof`](../../docs/core_catalog/bindings/document.lm2#L68848)

  Может вызываться после того, как в yxml_parse() был передан последний символ. Возвращает YXML_OK, если документ XML действителен, и YXML_EEOF в противном случае. Использование этой function на самом деле не обязательно, но ее можно использовать для обнаружения документов, которые заканчиваются неправильно. В частности, возвращается ошибка, когда документ XML не содержит (полный) корневой элемент или когда документ заканчивается в комментарии или инструкции обработки.

  **Форма вызова [`yxml_eof`](../../docs/core_catalog/bindings/document.lm2#L68848):**

  ```lm2
  document\markup\yxml\yxml_eof(input_arg1)
  ```

  **Реализация C:** [yxml.c:1053](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fyxml%2Fyxml.c&lang=ru#line-1053)

  Источник: [yxml.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fyxml%2Fyxml.h&lang=ru#line-137) · [Адаптер LMX: document.lm2:68838](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-68838) · [yxml.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fyxml%2Fyxml.h&lang=ru#line-143) · [Адаптер LMX: document.lm2:68838](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-68838)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_yxml.ru.md#method-capi_23a6863cfadd7c26).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML](https://ru.wikipedia.org/wiki/XML) · [Репозиторий: yxml](https://g.blicky.net/yxml.git/)

- [`document\markup\yxml_init`](../../docs/core_catalog/bindings/document.lm2#L68833)

  **Форма вызова [`yxml_init`](../../docs/core_catalog/bindings/document.lm2#L68833):**

  ```lm2
  document\markup\yxml\yxml_init(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [yxml.c:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fyxml%2Fyxml.c&lang=ru#line-324)

  Источник: [yxml.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fyxml%2Fyxml.h&lang=ru#line-131) · [Адаптер LMX: document.lm2:68824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-68824) · [yxml.c:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fyxml%2Fyxml.c&lang=ru#line-324)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_yxml.ru.md#method-capi_9ebfdf3b6695c6fa).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML](https://ru.wikipedia.org/wiki/XML) · [Репозиторий: yxml](https://g.blicky.net/yxml.git/)

- [`document\markup\yxml_symlen`](../../docs/core_catalog/bindings/document.lm2#L68806)

  Возвращает длину имени элемента (x->elem), имени атрибута (x->attr) или имени PI (x->pi). Эту function следует использовать только непосредственно после того, как token YXML_ELEMSTART, YXML_ATTRSTART  или YXML_PISTART (соответственно) были возвращены function yxml_parse(), вызов ее в любое другое время может не дать правильных результатов. Эту function также не следует использовать для string, отличных от x->elem, x->attr или x->pi.

  **Форма вызова [`yxml_symlen`](../../docs/core_catalog/bindings/document.lm2#L68806):**

  ```lm2
  document\markup\yxml\yxml_symlen(input_x input_s)
  ```

  **Реализация в заголовке:** [yxml.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fyxml%2Fyxml.h&lang=ru#line-156) · [Адаптер LMX: document.lm2:68796](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-68796)

  Источник: [yxml.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fyxml%2Fyxml.h&lang=ru#line-150) · [Адаптер LMX: document.lm2:68796](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-68796) · [yxml.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fyxml%2Fyxml.h&lang=ru#line-156) · [Адаптер LMX: document.lm2:68796](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-68796)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_yxml.ru.md#method-capi_0a12629201f8dfec).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML](https://ru.wikipedia.org/wiki/XML) · [Репозиторий: yxml](https://g.blicky.net/yxml.git/)

<a id="example-capi_d40db43917262b03"></a>
#### Пример на LMX · `ezxml_attr`

Найдём атрибут `id` у элемента `<root/>`. Передадим имя как строку C. В документе нет значений атрибутов по умолчанию.

```lm2
OptionalIdentifier:
    document\markup\ezxml\ezxml_t: root
    const: @char: attribute
    return: const: @char
    run:
        return: document\markup\ezxml\ezxml_attr(root attribute)
```

Получим пустой указатель. По этому признаку можно отличить отсутствие атрибута от записанной пустой строки.

[`ezxml_attr`](../../docs/core_catalog/bindings/help/documents_ezxml.ru.md#method-capi_d40db43917262b03) · [Исходные данные](../../docs/core_catalog/bindings/documents_ezxml.help.lm2#L51) · [Проверка вызова](../../docs/core_catalog/bindings/documents_ezxml.help.lm2#L65)

**Практические примеры**

- [Собрать XML-дерево и сохранить текст](../../docs/core_catalog/bindings/help/documents_ezxml.ru.md#scenario-data_ezxml_roundtrip)

<a id="example-capi_0a12629201f8dfec"></a>
#### Пример на LMX · `yxml_symlen`

Остановим разбор XML на событии открытия `<root>`. В `elementName` передадим указатель `elem` из этого события.

```lm2
RootNameLength:
    @document\markup\yxml\yxml_t: parser
    const: @char: elementName
    return: size_t
    run:
        return: document\markup\yxml\yxml_symlen(parser elementName)
```

Имя `root` занимает 4 байта. Измерить его нужно до того, как разборщик перейдёт к следующему событию.

[`yxml_symlen`](../../docs/core_catalog/bindings/help/documents_yxml.ru.md#method-capi_0a12629201f8dfec) · [Исходные данные](../../docs/core_catalog/bindings/documents_yxml.help.lm2#L51) · [Проверка вызова](../../docs/core_catalog/bindings/documents_yxml.help.lm2#L65)

**Практические примеры**

- [Читать события XML по одному байту](../../docs/core_catalog/bindings/help/documents_yxml.ru.md#scenario-data_yxml_stream)

<a id="purpose-configuration"></a>
## Расширения, параметры и ресурсы

Gumbo различает исходное написание тега и нормализованное имя. Срезы строк указывают на байты исходника; результат разбора освобождают с теми настройками, с которыми он создавался.

| Аргументы | Назначение и использование |
| --- | --- |
| `options`, `output` | Парсер или разобранный документ выбранной библиотеки. Options задаёт конфигурацию Gumbo; её же используют при освобождении output. |
| `tagname`, `str1`, `str2`, `tag`, `name`, `attrs`, `text`, `length` | Имя тега/атрибута или строковый диапазон Gumbo. Вектор содержит элементы разобранного дерева; element выбирает искомое вхождение. |

- [`document\markup\gumbo_destroy_output`](../../docs/core_catalog/bindings/document.lm2#L68619)

  Освободите memory, используемую для дерева разбора и ошибок синтаксического анализа.

  **Фрагмент исходного примера:**

  ```c
    read_file(fp, &input, &input_length);
    GumboOutput* output = gumbo_parse_with_options(
        &kGumboDefaultOptions, input, input_length);
    const char* title = find_title(output->root);
    printf("%s\n", title);
    gumbo_destroy_output(&kGumboDefaultOptions, output);
    free(input);
  }
  ```

  Передайте исходный файл HTML. Лицензия примера — Apache-2.0.

  **Форма вызова [`gumbo_destroy_output`](../../docs/core_catalog/bindings/document.lm2#L68619):**

  ```lm2
  document\markup\gumbo\gumbo_destroy_output(input_options input_output)
  ```

  **Реализация C:** [parser.c:4177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Fparser.c&lang=ru#line-4177)

  Источник: [gumbo.h:664](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Fgumbo.h&lang=ru#line-664) · [Адаптер LMX: document.lm2:68611](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-68611) · [gumbo.h:665](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Fgumbo.h&lang=ru#line-665) · [Адаптер LMX: document.lm2:68611](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-68611)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_gumbo.ru.md#method-capi_be734616003b04fd).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Исходник C: gumbo.h:665 (gumbo: gumbo_destroy_output)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Fgumbo.h&lang=ru#line-665) · [Адаптер LMX: document.lm2:68611](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-68611)

- [`document\markup\gumbo_get_attribute`](../../docs/core_catalog/bindings/document.lm2#L68633)

  Учитывая вектор GumboAttributes, найдите тот, который имеет указанное имя, и верните его или NULL, если такого атрибута не существует. При этом используется совпадение без учета регистра, поскольку HTML не учитывает регистр.

  **Форма вызова [`gumbo_get_attribute`](../../docs/core_catalog/bindings/document.lm2#L68633):**

  ```lm2
  document\markup\gumbo\gumbo_get_attribute(input_attrs input_name)
  ```

  **Реализация C:** [attribute.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Fattribute.c&lang=ru#line-28)

  Источник: [gumbo.h:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Fgumbo.h&lang=ru#line-280) · [Адаптер LMX: document.lm2:68624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-68624) · [gumbo.h:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Fgumbo.h&lang=ru#line-285) · [Адаптер LMX: document.lm2:68624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-68624)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_gumbo.ru.md#method-capi_ae6679635bb5e163).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Исходник C: gumbo.h:285 (gumbo: gumbo_get_attribute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Fgumbo.h&lang=ru#line-285) · [Адаптер LMX: document.lm2:68624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-68624)

- [`document\markup\gumbo_normalize_svg_tagname`](../../docs/core_catalog/bindings/document.lm2#L68680)

  Исправляет регистр элементов SVG, которые не все написаны строчными буквами. http://www.whatwg.org/specs/web-apps/current-work/multipage/tree-construction.html#parsing-main-inforeign Это не делается во время анализа, поскольку нет места для хранения измененного имени тега. tag_name — это перечисление (которое будет TAG_UNKNOWN для большинства тегов SVG без специальной обработки), а original_tag_name — pointer на исходный buffer. Вместо этого мы предоставляем эту вспомогательную function, которую клиенты могут использовать для переименования тегов SVG по мере необходимости.

  **Форма вызова [`gumbo_normalize_svg_tagname`](../../docs/core_catalog/bindings/document.lm2#L68680):**

  ```lm2
  document\markup\gumbo\gumbo_normalize_svg_tagname(input_tagname)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Исправляет регистр элементов SVG, которые не все написаны строчными буквами. http://www.whatwg.org/specs/web-apps/current-work/multipage/tree-construction.html#parsing-main-inforeign Это не делается во время анализа, поскольку нет места для хранения измененного имени тега. tag_name — это перечисление (которое будет TAG_UNKNOWN для большинства тегов SVG без специальной обработки), а original_tag_name — pointer на исходный buffer. Вместо этого мы предоставляем эту вспомогательную function, которую клиенты могут использовать для переименования тегов SVG по мере необходимости.

  Возвращает тэг SVG с нормализацией регистра, если найдена замена, или NULL, если нормализация не требуется. return value — это статические данные, принадлежащие библиотеке.

  </details>

  **Реализация C:** [parser.c:1671](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Fparser.c&lang=ru#line-1671)

  Источник: [gumbo.h:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Fgumbo.h&lang=ru#line-186) · [Адаптер LMX: document.lm2:68670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-68670) · [gumbo.h:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Fgumbo.h&lang=ru#line-198) · [Адаптер LMX: document.lm2:68670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-68670)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_gumbo.ru.md#method-capi_dd70a688154d68a9).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Исходник C: gumbo.h:198 (gumbo: gumbo_normalize_svg_tagname)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Fgumbo.h&lang=ru#line-198) · [Адаптер LMX: document.lm2:68670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-68670)

- [`document\markup\gumbo_normalized_tagname`](../../docs/core_catalog/bindings/document.lm2#L68531)

  Возвращает нормализованное имя тега (обычно в нижнем регистре, за исключением внешнего контента) для перечисления GumboTag. return value — это статические данные, принадлежащие библиотеке.

  **Форма вызова [`gumbo_normalized_tagname`](../../docs/core_catalog/bindings/document.lm2#L68531):**

  ```lm2
  document\markup\gumbo\gumbo_normalized_tagname(input_tag)
  ```

  **Реализация C:** [tag.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Ftag.c&lang=ru#line-35)

  Источник: [gumbo.h:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Fgumbo.h&lang=ru#line-167) · [Адаптер LMX: document.lm2:68524](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-68524) · [gumbo.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Fgumbo.h&lang=ru#line-172) · [Адаптер LMX: document.lm2:68524](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-68524)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_gumbo.ru.md#method-capi_0e1e4b31c44256f7).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Исходник C: gumbo.h:172 (gumbo: gumbo_normalized_tagname)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Fgumbo.h&lang=ru#line-172) · [Адаптер LMX: document.lm2:68524](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-68524)

- [`document\markup\gumbo_string_equals`](../../docs/core_catalog/bindings/document.lm2#L68659)

  Сравнивает два GumboStringPieces и возвращает true, если они равны, или false в противном случае.

  **Форма вызова [`gumbo_string_equals`](../../docs/core_catalog/bindings/document.lm2#L68659):**

  ```lm2
  document\markup\gumbo\gumbo_string_equals(input_str1 input_str2)
  ```

  **Реализация C:** [string_piece.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Fstring_piece.c&lang=ru#line-30)

  Источник: [gumbo.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Fgumbo.h&lang=ru#line-99) · [Адаптер LMX: document.lm2:68651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-68651) · [gumbo.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Fgumbo.h&lang=ru#line-103) · [Адаптер LMX: document.lm2:68651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-68651)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_gumbo.ru.md#method-capi_cafcbfab56552dae).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Исходник C: gumbo.h:103 (gumbo: gumbo_string_equals)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Fgumbo.h&lang=ru#line-103) · [Адаптер LMX: document.lm2:68651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-68651)

- [`document\markup\gumbo_string_equals_ignore_case`](../../docs/core_catalog/bindings/document.lm2#L68666)

  Сравнивает два GumboStringPieces, игнорируя регистр, и возвращает true, если они равны, или false в противном случае.

  **Форма вызова [`gumbo_string_equals_ignore_case`](../../docs/core_catalog/bindings/document.lm2#L68666):**

  ```lm2
  document\markup\gumbo\gumbo_string_equals_ignore_case(input_str1 input_str2)
  ```

  **Реализация C:** [string_piece.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Fstring_piece.c&lang=ru#line-36)

  Источник: [gumbo.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Fgumbo.h&lang=ru#line-106) · [Адаптер LMX: document.lm2:68651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-68651) · [gumbo.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Fgumbo.h&lang=ru#line-110) · [Адаптер LMX: document.lm2:68651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-68651)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_gumbo.ru.md#method-capi_b28737df7f011191).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Исходник C: gumbo.h:110 (gumbo: gumbo_string_equals_ignore_case)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Fgumbo.h&lang=ru#line-110) · [Адаптер LMX: document.lm2:68651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-68651)

- [`document\markup\gumbo_tag_enum`](../../docs/core_catalog/bindings/document.lm2#L68564)

  Преобразует string имени тега (которая может быть в верхнем или смешанном регистре) в перечисление тегов. Версия `tag` предполагает, что `tagname` будет завершаться NULL.

  **Форма вызова [`gumbo_tag_enum`](../../docs/core_catalog/bindings/document.lm2#L68564):**

  ```lm2
  document\markup\gumbo\gumbo_tag_enum(input_tagname)
  ```

  <a id="worked-capi_1e16ec3fea535930"></a>
  **Пример на LMX · `gumbo_tag_enum`**

  Соберём входные данные для `gumbo_tag_enum` в одном описании метода.

  ```lm2
  ReadGumboTagEnum:
      const: @char: tagname
      return: document\markup\gumbo\GumboTag
      run:
          return: document\markup\gumbo\gumbo_tag_enum(tagname)
  ```

  При вызове `run` получим значение типа `GumboTag`. Его можно передать следующему методу с таким же типом входа.

  **Реализация C:** [tag.c:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Ftag.c&lang=ru#line-93)

  Источник: [gumbo.h:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Fgumbo.h&lang=ru#line-200) · [Адаптер LMX: document.lm2:68557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-68557) · [gumbo.h:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Fgumbo.h&lang=ru#line-204) · [Адаптер LMX: document.lm2:68557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-68557)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_gumbo.ru.md#method-capi_1e16ec3fea535930).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Исходник C: gumbo.h:204 (gumbo: gumbo_tag_enum)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Fgumbo.h&lang=ru#line-204) · [Адаптер LMX: document.lm2:68557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-68557)

- [`document\markup\gumbo_tag_from_original_text`](../../docs/core_catalog/bindings/document.lm2#L68646)

  Извлекает имя тега из field original_text элемента или token, удаляя символы </> и атрибуты и соответствующим образом корректируя переданный GumboStringPiece. Имя тега указано в исходном регистре и использует общий buffer с исходным текстом, чтобы упростить управление memory. Поведение не определено, если передается фрагмент string, который не представляет тег HTML (<tagname> или </tagname>). Если фрагмент string полностью пуст (pointer данных NULL), то эта function успешно завершится как недействующая.

  **Форма вызова [`gumbo_tag_from_original_text`](../../docs/core_catalog/bindings/document.lm2#L68646):**

  ```lm2
  document\markup\gumbo\gumbo_tag_from_original_text(input_text)
  ```

  **Реализация C:** [tag.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Ftag.c&lang=ru#line-40)

  Источник: [gumbo.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Fgumbo.h&lang=ru#line-174) · [Адаптер LMX: document.lm2:68638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-68638) · [gumbo.h:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Fgumbo.h&lang=ru#line-184) · [Адаптер LMX: document.lm2:68638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-68638)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_gumbo.ru.md#method-capi_7888b70b8f37675f).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Исходник C: gumbo.h:184 (gumbo: gumbo_tag_from_original_text)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Fgumbo.h&lang=ru#line-184) · [Адаптер LMX: document.lm2:68638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-68638)

- [`document\markup\gumbo_tagn_enum`](../../docs/core_catalog/bindings/document.lm2#L68576)

  **Форма вызова [`gumbo_tagn_enum`](../../docs/core_catalog/bindings/document.lm2#L68576):**

  ```lm2
  document\markup\gumbo\gumbo_tagn_enum(input_tagname input_length)
  ```

  **Реализация C:** [tag.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Ftag.c&lang=ru#line-80)

  Источник: [gumbo.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Fgumbo.h&lang=ru#line-205) · [Адаптер LMX: document.lm2:68569](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-68569)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_gumbo.ru.md#method-capi_b63b50c074d02711).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Исходник C: gumbo.h:205 (gumbo: gumbo_tagn_enum)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Fgumbo.h&lang=ru#line-205) · [Адаптер LMX: document.lm2:68569](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-68569)

- [`document\markup\gumbo_vector_index_of`](../../docs/core_catalog/bindings/document.lm2#L68590)

  Возвращает первый index, по которому элемент появляется в этом векторе (проверка на равенство pointer), или -1, если он никогда не появляется.

  **Форма вызова [`gumbo_vector_index_of`](../../docs/core_catalog/bindings/document.lm2#L68590):**

  ```lm2
  document\markup\gumbo\gumbo_vector_index_of(input_vector input_element)
  ```

  **Реализация C:** [vector.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Fvector.c&lang=ru#line-85)

  Источник: [gumbo.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Fgumbo.h&lang=ru#line-138) · [Адаптер LMX: document.lm2:68581](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-68581) · [gumbo.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Fgumbo.h&lang=ru#line-142) · [Адаптер LMX: document.lm2:68581](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-68581)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_gumbo.ru.md#method-capi_2671948aec07e0bd).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Исходник C: gumbo.h:142 (gumbo: gumbo_vector_index_of)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Fgumbo.h&lang=ru#line-142) · [Адаптер LMX: document.lm2:68581](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-68581)

<a id="example-capi_cafcbfab56552dae"></a>
### Пример на LMX · `gumbo_string_equals`

Два фрагмента текста хранятся по разным адресам. Оба содержат три байта `abc`. В каждом описании `GumboStringPiece` укажем длину 3.

```lm2
SameText:
    const: @document\markup\gumbo\GumboStringPiece: first
    const: @document\markup\gumbo\GumboStringPiece: second
    return: native_bool
    run:
        return: document\markup\gumbo\gumbo_string_equals(first second)
```

Сравнение возвращает истину, поскольку совпадают длина и содержимое фрагментов.

[`gumbo_string_equals`](../../docs/core_catalog/bindings/help/documents_gumbo.ru.md#method-capi_cafcbfab56552dae) · [Исходные данные](../../docs/core_catalog/bindings/documents_gumbo.help.lm2#L50) · [Проверка вызова](../../docs/core_catalog/bindings/documents_gumbo.help.lm2#L64)

**Практические примеры**

- [Получить атрибут из восстановленного HTML](../../docs/core_catalog/bindings/help/documents_gumbo.ru.md#scenario-more_data_gumbo_html)
