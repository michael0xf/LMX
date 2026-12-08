# Разметка документов

Разметка документов — библиотеки Expat, ezXML, Gumbo, MD4C и yxml.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\markup`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| ezXML | [Справка](../../docs/core_catalog/bindings/documents_ezxml.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L68138) | Разбор XML в деревья с заимствованными строками атрибутов и текста. |
| Gumbo | [Справка](../../docs/core_catalog/bindings/documents_gumbo.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L68408) | Разбор HTML5 и операции над ограниченными строками и векторами. |
| MD4C | [Справка](../../docs/core_catalog/bindings/documents_md4c.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L68660) | Разбор Markdown через синхронные обработчики блоков, фрагментов и текста. |
| yxml | [Справка](../../docs/core_catalog/bindings/documents_yxml.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L68745) | Побайтовый разбор XML с парсером и стеком в памяти вызывающего. |
| Expat | [Справка](../../docs/core_catalog/bindings/xlsxio_expat.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L66771) | Потоковый разбор XML: обработчики получают элементы с атрибутами и текст. |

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

- [`document\markup\XML_ExternalEntityParserCreate`](../../docs/core_catalog/bindings/document.lm2#L67868)

  **Форма вызова [`XML_ExternalEntityParserCreate`](../../docs/core_catalog/bindings/document.lm2#L67868):**

  ```lm2
  document\markup\expat\XML_ExternalEntityParserCreate(input_parser input_context input_encoding)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlparse.c:1719](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-1719)

  Источник: [expat.h:887](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L887)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_c0746902cd2ae0dd).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_Parse`](../../docs/core_catalog/bindings/document.lm2#L67589)

  **Форма вызова [`XML_Parse`](../../docs/core_catalog/bindings/document.lm2#L67589):**

  ```lm2
  document\markup\expat\XML_Parse(input_parser input_s input_len input_isFinal)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlparse.c:2346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2346)

  Источник: [expat.h:786](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L786)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_05824a9ffe42e3ee).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_Parse64`](../../docs/core_catalog/bindings/document.lm2#L67605)

  **Форма вызова [`XML_Parse64`](../../docs/core_catalog/bindings/document.lm2#L67605):**

  ```lm2
  document\markup\expat\XML_Parse64(input_parser input_s input_len input_isFinal)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlparse.c:2357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2357)

  Источник: [expat.h:790](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L790)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_5e8706ef1c7c4a01).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_ParseBuffer`](../../docs/core_catalog/bindings/document.lm2#L67767)

  **Форма вызова [`XML_ParseBuffer`](../../docs/core_catalog/bindings/document.lm2#L67767):**

  ```lm2
  document\markup\expat\XML_ParseBuffer(input_parser input_len input_isFinal)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlparse.c:2606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2606)

  Источник: [expat.h:800](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L800)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_0b4f821583baddb2).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_ParseBuffer64`](../../docs/core_catalog/bindings/document.lm2#L67908)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT (библиотека); для файлов CMake авторы указывают лицензию KDE BSD для системы сборки. Пример не запускался (NOT_RUN). Условия запуска: XML в stdin.

  **Форма вызова [`XML_ParseBuffer64`](../../docs/core_catalog/bindings/document.lm2#L67908):**

  ```lm2
  document\markup\expat\XML_ParseBuffer64(input_parser input_len input_isFinal)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlparse.c:2619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2619)

  Источник: [expat.h:804](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L804) · [elements.c:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/expat/examples/elements.c#L107)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_49d7a904d935c5d9).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_ParserCreate`](../../docs/core_catalog/bindings/document.lm2#L67987)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT (библиотека); для файлов CMake авторы указывают лицензию KDE BSD для системы сборки. Пример не запускался (NOT_RUN). Условия запуска: XML в stdin.

  **Форма вызова [`XML_ParserCreate`](../../docs/core_catalog/bindings/document.lm2#L67987):**

  ```lm2
  document\markup\expat\XML_ParserCreate(input_encoding)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlparse.c:1083](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-1083)

  Источник: [expat.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L262) · [elements.c:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/expat/examples/elements.c#L77)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_4ee9f74c4d42665e).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_ParserCreateNS`](../../docs/core_catalog/bindings/document.lm2#L67938)

  **Форма вызова [`XML_ParserCreateNS`](../../docs/core_catalog/bindings/document.lm2#L67938):**

  ```lm2
  document\markup\expat\XML_ParserCreateNS(input_encoding input_namespaceSeparator)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlparse.c:1088](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-1088)

  Источник: [expat.h:287](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L287)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_86661bd30cfac284).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_ParserCreate_MM`](../../docs/core_catalog/bindings/document.lm2#L67952)

  **Форма вызова [`XML_ParserCreate_MM`](../../docs/core_catalog/bindings/document.lm2#L67952):**

  ```lm2
  document\markup\expat\XML_ParserCreate_MM(input_encoding input_memsuite input_namespaceSeparator)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlparse.c:1313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-1313)

  Источник: [expat.h:299](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L299)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_62bc54b9f78c93c4).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_ParserFree`](../../docs/core_catalog/bindings/document.lm2#L67032)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT (библиотека); для файлов CMake авторы указывают лицензию KDE BSD для системы сборки. Пример не запускался (NOT_RUN). Условия запуска: XML в stdin.

  **Форма вызова [`XML_ParserFree`](../../docs/core_catalog/bindings/document.lm2#L67032):**

  ```lm2
  document\markup\expat\XML_ParserFree(input_parser)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlparse.c:1904](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-1904)

  Источник: [expat.h:1031](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L1031) · [elements.c:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/expat/examples/elements.c#L93)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_f0c0f3421de2450d).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_ParserReset`](../../docs/core_catalog/bindings/document.lm2#L67843)

  **Форма вызова [`XML_ParserReset`](../../docs/core_catalog/bindings/document.lm2#L67843):**

  ```lm2
  document\markup\expat\XML_ParserReset(input_parser input_encoding)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlparse.c:1626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-1626)

  Источник: [expat.h:313](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L313)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_4d8855cb3ef63ed4).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_ResumeParser`](../../docs/core_catalog/bindings/document.lm2#L66968)

  **Форма вызова [`XML_ResumeParser`](../../docs/core_catalog/bindings/document.lm2#L66968):**

  ```lm2
  document\markup\expat\XML_ResumeParser(input_parser)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlparse.c:2881](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2881)

  Источник: [expat.h:853](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L853)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_fb0a37ff6a66a134).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetReparseDeferralEnabled`](../../docs/core_catalog/bindings/document.lm2#L67260)

  **Форма вызова [`XML_SetReparseDeferralEnabled`](../../docs/core_catalog/bindings/document.lm2#L67260):**

  ```lm2
  document\markup\expat\XML_SetReparseDeferralEnabled(input_parser input_enabled)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlparse.c:3440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-3440)

  Источник: [expat.h:1151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L1151)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_8bf773e1af9d9c4d).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetUnparsedEntityDeclHandler`](../../docs/core_catalog/bindings/document.lm2#L67562)

  **Форма вызова [`XML_SetUnparsedEntityDeclHandler`](../../docs/core_catalog/bindings/document.lm2#L67562):**

  ```lm2
  document\markup\expat\XML_SetUnparsedEntityDeclHandler(input_parser input_handler)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlparse.c:2164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2164)

  Источник: [expat.h:637](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L637)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_5ea75af69220e706).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_StopParser`](../../docs/core_catalog/bindings/document.lm2#L67271)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT (библиотека); для файлов CMake авторы указывают лицензию KDE BSD для системы сборки. Пример не запускался (NOT_RUN). Условия запуска: XML в stdin.

  **Форма вызова [`XML_StopParser`](../../docs/core_catalog/bindings/document.lm2#L67271):**

  ```lm2
  document\markup\expat\XML_StopParser(input_parser input_resumable)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlparse.c:2845](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2845)

  Источник: [expat.h:838](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L838) · [element_declarations.c:185](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/expat/examples/element_declarations.c#L185)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_0295af201fc02376).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_UseParserAsHandlerArg`](../../docs/core_catalog/bindings/document.lm2#L67037)

  **Форма вызова [`XML_UseParserAsHandlerArg`](../../docs/core_catalog/bindings/document.lm2#L67037):**

  ```lm2
  document\markup\expat\XML_UseParserAsHandlerArg(input_parser)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlparse.c:1984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-1984)

  Источник: [expat.h:725](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L725)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_e8720628062353ae).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\ezxml_parse_fd`](../../docs/core_catalog/bindings/document.lm2#L68219)

  Обертка для ezxml_parse_str(), принимающая file descriptor. Первые попытки сопоставить файл с memory. В противном случае файл считывается в memory. Возвращает NULL в случае сбоя.

  **Форма вызова [`ezxml_parse_fd`](../../docs/core_catalog/bindings/document.lm2#L68219):**

  ```lm2
  document\markup\ezxml\ezxml_parse_fd(input_fd)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ezxml.c:626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=ru#line-626)

  Источник: [ezxml.c:623](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.c#L623) · [ezxml.h:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L62)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_ezxml.ru.md#method-capi_e05c0ef009c8dde9).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML](https://ru.wikipedia.org/wiki/XML) · [Исходники автора: ezxml](https://sourceforge.net/projects/ezxml/files/)

- [`document\markup\ezxml_parse_file`](../../docs/core_catalog/bindings/document.lm2#L68147)

  оболочка для ezxml_parse_fd(), которая принимает имя файла

  **Форма вызова [`ezxml_parse_file`](../../docs/core_catalog/bindings/document.lm2#L68147):**

  ```lm2
  document\markup\ezxml\ezxml_parse_file(input_file)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ezxml.c:656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=ru#line-656)

  Источник: [ezxml.c:655](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.c#L655) · [ezxml.h:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L67)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_ezxml.ru.md#method-capi_465a455d60beba97).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML](https://ru.wikipedia.org/wiki/XML) · [Исходники автора: ezxml](https://sourceforge.net/projects/ezxml/files/)

- [`document\markup\ezxml_parse_fp`](../../docs/core_catalog/bindings/document.lm2#L68369)

  Обертка для ezxml_parse_str(), принимающая файловый stream. Считывает весь stream в memory, а затем анализирует его. Для файлов XML используйте ezxml_parse_file() или ezxml_parse_fd().

  **Форма вызова [`ezxml_parse_fp`](../../docs/core_catalog/bindings/document.lm2#L68369):**

  ```lm2
  document\markup\ezxml\ezxml_parse_fp(input_fp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ezxml.c:605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=ru#line-605)

  Источник: [ezxml.c:602](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.c#L602) · [ezxml.h:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L70)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_ezxml.ru.md#method-capi_1db9d26b8a0fa878).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML](https://ru.wikipedia.org/wiki/XML) · [Исходники автора: ezxml](https://sourceforge.net/projects/ezxml/files/)

- [`document\markup\ezxml_parse_str`](../../docs/core_catalog/bindings/document.lm2#L68357)

  Учитывая string данных XML и ее длину, анализирует ее и создает structure ezxml. Для повышения эффективности изменяет данные, добавляя нулевые терминаторы и декодируя последовательности амперсандов. Если вы этого не хотите, скопируйте данные и передайте копию. Возвращает NULL в случае ошибки.

  **Форма вызова [`ezxml_parse_str`](../../docs/core_catalog/bindings/document.lm2#L68357):**

  ```lm2
  document\markup\ezxml\ezxml_parse_str(input_s input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ezxml.c:470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=ru#line-470)

  Источник: [ezxml.c:469](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.c#L469) · [ezxml.h:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L56)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_ezxml.ru.md#method-capi_fda3a8e750816438).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML](https://ru.wikipedia.org/wiki/XML) · [Исходники автора: ezxml](https://sourceforge.net/projects/ezxml/files/)

- [`document\markup\gumbo_parse`](../../docs/core_catalog/bindings/document.lm2#L68510)

  Анализирует buffer текста UTF8 в дерево разбора GumboNode. buffer должен существовать по крайней мере столько же, сколько дерево синтаксического анализа, поскольку некоторые field (например, original_text) указывают непосредственно на исходный buffer.

  **Форма вызова [`gumbo_parse`](../../docs/core_catalog/bindings/document.lm2#L68510):**

  ```lm2
  document\markup\gumbo\gumbo_parse(input_buffer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [parser.c:4066](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Fparser.c&lang=ru#line-4066)

  Источник: [gumbo.h:648](https://github.com/google/gumbo-parser/blob/3973c58d759574f2899528d2b3379e17d66dbcad/src/gumbo.h#L648) · [gumbo.h:655](https://github.com/google/gumbo-parser/blob/3973c58d759574f2899528d2b3379e17d66dbcad/src/gumbo.h#L655)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_gumbo.ru.md#method-capi_c9ebbb232ddc24bc).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Репозиторий: gumbo: gumbo_parse](https://github.com/google/gumbo-parser/blob/3973c58d759574f2899528d2b3379e17d66dbcad/src/gumbo.h#L655)

- [`document\markup\gumbo_parse_with_options`](../../docs/core_catalog/bindings/document.lm2#L68562)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: Apache-2.0. Пример не запускался (NOT_RUN). Условия запуска: HTML-файл пользователя.

  **Форма вызова [`gumbo_parse_with_options`](../../docs/core_catalog/bindings/document.lm2#L68562):**

  ```lm2
  document\markup\gumbo\gumbo_parse_with_options(input_options input_buffer input_buffer_length)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [parser.c:4071](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Fparser.c&lang=ru#line-4071)

  Источник: [gumbo.h:657](https://github.com/google/gumbo-parser/blob/3973c58d759574f2899528d2b3379e17d66dbcad/src/gumbo.h#L657) · [gumbo.h:661](https://github.com/google/gumbo-parser/blob/3973c58d759574f2899528d2b3379e17d66dbcad/src/gumbo.h#L661)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_gumbo.ru.md#method-capi_53d532c4109be566).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Репозиторий: gumbo: gumbo_parse_with_options](https://github.com/google/gumbo-parser/blob/3973c58d759574f2899528d2b3379e17d66dbcad/src/gumbo.h#L661)

- [`document\markup\md_parse`](../../docs/core_catalog/bindings/document.lm2#L68738)

  Проанализируйте документ Markdown, хранящийся в string 'text' размера 'size'. Синтаксический анализатор предоставляет callback, которые необходимо вызывать во время анализа, чтобы вызывающая сторона могла отобразить документ на экране или преобразовать Markdown в другой format.

  **Форма вызова [`md_parse`](../../docs/core_catalog/bindings/document.lm2#L68738):**

  ```lm2
  document\markup\md4c\md_parse(input_text input_size input_parser input_userdata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [md4c.c:7339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmd4c%2Fsrc%2Fmd4c.c&lang=ru#line-7339)

  Источник: [md4c.c:7334](https://github.com/mity/md4c/blob/7fc1815a5eeba2af7d6120a76202bf59f3b6e6e4/src/md4c.c#L7334) · [md4c.h:479](https://github.com/mity/md4c/blob/7fc1815a5eeba2af7d6120a76202bf59f3b6e6e4/src/md4c.h#L479)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_md4c.ru.md#method-capi_30bf1b1fd3228f1f).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Markdown](https://ru.wikipedia.org/wiki/Markdown) · [Репозиторий: md4c: md_parse](https://github.com/mity/md4c/blob/7fc1815a5eeba2af7d6120a76202bf59f3b6e6e4/src/md4c.h#L488)

- [`document\markup\yxml_parse`](../../docs/core_catalog/bindings/document.lm2#L68770)

  **Форма вызова [`yxml_parse`](../../docs/core_catalog/bindings/document.lm2#L68770):**

  ```lm2
  document\markup\yxml\yxml_parse(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [yxml.c:335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fyxml%2Fyxml.c&lang=ru#line-335)

  Источник: [yxml.h:134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/yxml/yxml.h#L134) · [yxml.c:335](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/yxml/yxml.c#L335)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_yxml.ru.md#method-capi_97192bcdb93d77e2).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML](https://ru.wikipedia.org/wiki/XML) · [Репозиторий: yxml](https://g.blicky.net/yxml.git/)

<a id="example-capi_30bf1b1fd3228f1f"></a>
### Шаблон вызова: `document\markup\md_parse`

Разбор трёхбайтового заголовка Markdown # H с обработчиками, принимающими каждое событие.

Для этого вызова вызывающий код подготавливает значения DATA, описанные ниже. Шаблон использует уже созданные нативные ресурсы и буферы; их время жизни охватывает вызов.

```lm2
Examples:
    usage:
        @document\markup\md4c\const_MD_CHAR: text
        document\markup\md4c\MD_SIZE: size
        @document\markup\md4c\const_MD_PARSER: parser
        @: userdata
        return: int
        run:
            return: document\markup\md_parse(text size parser userdata)
```

Нативные входы этого примера:

| Аргумент | Значение и смысл |
| --- | --- |
| `text` | `"# H"` — A readable three-byte Markdown source. |
| `size` | `3` — Source byte length. |
| `parser` | An MD_PARSER with abi_version = 0, flags = 0 and valid synchronous callbacks that return 0 for every event. |
| `userdata` | A live callback collector recording block/span/text events. |

Условия этого примера:

- Register all required callbacks for the entire parse; they may collect events but cannot substitute asynchronous Message for a required immediate C status return.

Проверка ожидает нативный результат: `0`.

Проверка наблюдает результат и выходные данные:

| Наблюдение | Ожидается |
| --- | --- |
| Read the number of recorded parser callbacks for this parse. | `5` |
| Read the level of the single entered MD_BLOCK_H event. | `1` |
| Read the concatenated MD_TEXT_NORMAL bytes inside the heading. Return exactly these published output bytes as a live LMX []u8 array; comparison is performed by the LMX check. | `[72]` |
| Return 1 only for this recorded order: enter DOC, enter H, text NORMAL, leave H, leave DOC. Observe the callback log, not a prefilled success flag. | `1` |

[Пример LMX](../../docs/core_catalog/bindings/documents_md4c.help.lm2#L69) · [Проверка LMX](../../docs/core_catalog/bindings/documents_md4c.help.lm2#L109)

Статус исполнения проверок: `NOT_RUN`.

<a id="purpose-nodes"></a>
## Узлы и обход

Дерево ezXML позволяет найти дочерний элемент или добавить новый. Expat сообщает объявления атрибутов обработчику и предоставляет описание возможностей парсера.

| Аргументы | Назначение и использование |
| --- | --- |
| `xml`, `parser` | Парсер или разобранный документ выбранной библиотеки. Options задаёт конфигурацию Gumbo; её же используют при освобождении output. |
| `name`, `off` | Имя/значение элемента или атрибута ezXML, индекс одноимённого ребёнка и место вставки; off задаёт позицию текста при вставке. |

- [`document\markup\XML_GetFeatureList`](../../docs/core_catalog/bindings/document.lm2#L67969)

  **Форма вызова [`XML_GetFeatureList`](../../docs/core_catalog/bindings/document.lm2#L67969):**

  ```lm2
  document\markup\expat\XML_GetFeatureList()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [xmlparse.c:3272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-3272)

  Источник: [expat.h:1088](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L1088)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_11b025eec4a97283).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetAttlistDeclHandler`](../../docs/core_catalog/bindings/document.lm2#L67248)

  **Форма вызова [`XML_SetAttlistDeclHandler`](../../docs/core_catalog/bindings/document.lm2#L67248):**

  ```lm2
  document\markup\expat\XML_SetAttlistDeclHandler(input_parser input_attdecl)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlparse.c:2247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2247)

  Источник: [expat.h:234](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L234)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_e8787e17092ed803).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\ezxml_add_child`](../../docs/core_catalog/bindings/document.lm2#L68300)

  Добавляет дочерний тег. off — это offset дочернего тега относительно начала символьного содержимого родительского тега. Возвращает дочерний тег.

  **Форма вызова [`ezxml_add_child`](../../docs/core_catalog/bindings/document.lm2#L68300):**

  ```lm2
  document\markup\ezxml\ezxml_add_child(input_xml input_name input_off)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ezxml.c:892](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=ru#line-892)

  Источник: [ezxml.c:890](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.c#L890) · [ezxml.h:124](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L124)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_ezxml.ru.md#method-capi_5e5993d402406093).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML](https://ru.wikipedia.org/wiki/XML) · [Исходники автора: ezxml](https://sourceforge.net/projects/ezxml/files/)

- [`document\markup\ezxml_child`](../../docs/core_catalog/bindings/document.lm2#L68244)

  возвращает первый дочерний тег (на один уровень глубже) с заданным именем или NULL, если не найден

  **Форма вызова [`ezxml_child`](../../docs/core_catalog/bindings/document.lm2#L68244):**

  ```lm2
  document\markup\ezxml\ezxml_child(input_xml input_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ezxml.c:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=ru#line-60)

  Источник: [ezxml.h:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L75) · [ezxml.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L77)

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

- [`document\markup\XML_DefaultCurrent`](../../docs/core_catalog/bindings/document.lm2#L67027)

  **Форма вызова [`XML_DefaultCurrent`](../../docs/core_catalog/bindings/document.lm2#L67027):**

  ```lm2
  document\markup\expat\XML_DefaultCurrent(input_parser)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlparse.c:3119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-3119)

  Источник: [expat.h:685](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L685)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_5e236de9a4cbdf48).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetAllocTrackerActivationThreshold`](../../docs/core_catalog/bindings/document.lm2#L67920)

  **Форма вызова [`XML_SetAllocTrackerActivationThreshold`](../../docs/core_catalog/bindings/document.lm2#L67920):**

  ```lm2
  document\markup\expat\XML_SetAllocTrackerActivationThreshold(input_parser input_activationThresholdBytes)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlparse.c:3417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-3417)

  Источник: [expat.h:1145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L1145)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_a767b61602670e98).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetAllocTrackerMaximumAmplification`](../../docs/core_catalog/bindings/document.lm2#L67725)

  **Форма вызова [`XML_SetAllocTrackerMaximumAmplification`](../../docs/core_catalog/bindings/document.lm2#L67725):**

  ```lm2
  document\markup\expat\XML_SetAllocTrackerMaximumAmplification(input_parser input_maximumAmplificationFactor)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlparse.c:3393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-3393)

  Источник: [expat.h:1140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L1140)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_2592bf059f378030).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetBase`](../../docs/core_catalog/bindings/document.lm2#L67832)

  **Форма вызова [`XML_SetBase`](../../docs/core_catalog/bindings/document.lm2#L67832):**

  ```lm2
  document\markup\expat\XML_SetBase(input_parser input_base)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlparse.c:2026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2026)

  Источник: [expat.h:758](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L758)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_aaffce21d516dc3e).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetBillionLaughsAttackProtectionActivationThreshold`](../../docs/core_catalog/bindings/document.lm2#L67926)

  **Форма вызова [`XML_SetBillionLaughsAttackProtectionActivationThreshold`](../../docs/core_catalog/bindings/document.lm2#L67926):**

  ```lm2
  document\markup\expat\XML_SetBillionLaughsAttackProtectionActivationThreshold(input_parser input_activationThresholdBytes)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlparse.c:3365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-3365)

  Источник: [expat.h:1135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L1135)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_48901735b112caa2).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetBillionLaughsAttackProtectionMaximumAmplification`](../../docs/core_catalog/bindings/document.lm2#L67731)

  **Форма вызова [`XML_SetBillionLaughsAttackProtectionMaximumAmplification`](../../docs/core_catalog/bindings/document.lm2#L67731):**

  ```lm2
  document\markup\expat\XML_SetBillionLaughsAttackProtectionMaximumAmplification(input_parser input_maximumAmplificationFactor)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlparse.c:3341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-3341)

  Источник: [expat.h:1129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L1129)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_40989275a185221d).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetCdataSectionHandler`](../../docs/core_catalog/bindings/document.lm2#L67466)

  **Форма вызова [`XML_SetCdataSectionHandler`](../../docs/core_catalog/bindings/document.lm2#L67466):**

  ```lm2
  document\markup\expat\XML_SetCdataSectionHandler(input_parser input_start input_end)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlparse.c:2102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2102)

  Источник: [expat.h:599](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L599)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_728d60d2550eb950).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetCharacterDataHandler`](../../docs/core_catalog/bindings/document.lm2#L67293)

  **Форма вызова [`XML_SetCharacterDataHandler`](../../docs/core_catalog/bindings/document.lm2#L67293):**

  ```lm2
  document\markup\expat\XML_SetCharacterDataHandler(input_parser input_handler)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlparse.c:2082](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2082)

  Источник: [expat.h:589](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L589)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_c6799fae3f8c5fa1).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetCommentHandler`](../../docs/core_catalog/bindings/document.lm2#L67304)

  **Форма вызова [`XML_SetCommentHandler`](../../docs/core_catalog/bindings/document.lm2#L67304):**

  ```lm2
  document\markup\expat\XML_SetCommentHandler(input_parser input_handler)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlparse.c:2096](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2096)

  Источник: [expat.h:596](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L596)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_be0afb9d2301c46f).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetDefaultHandler`](../../docs/core_catalog/bindings/document.lm2#L67315)

  **Форма вызова [`XML_SetDefaultHandler`](../../docs/core_catalog/bindings/document.lm2#L67315):**

  ```lm2
  document\markup\expat\XML_SetDefaultHandler(input_parser input_handler)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlparse.c:2126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2126)

  Источник: [expat.h:616](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L616)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_dd25818782d71bf5).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetDefaultHandlerExpand`](../../docs/core_catalog/bindings/document.lm2#L67321)

  **Форма вызова [`XML_SetDefaultHandlerExpand`](../../docs/core_catalog/bindings/document.lm2#L67321):**

  ```lm2
  document\markup\expat\XML_SetDefaultHandlerExpand(input_parser input_handler)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlparse.c:2134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2134)

  Источник: [expat.h:623](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L623)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_1336f1937a8971c3).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetDoctypeDeclHandler`](../../docs/core_catalog/bindings/document.lm2#L67490)

  **Форма вызова [`XML_SetDoctypeDeclHandler`](../../docs/core_catalog/bindings/document.lm2#L67490):**

  ```lm2
  document\markup\expat\XML_SetDoctypeDeclHandler(input_parser input_start input_end)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlparse.c:2142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2142)

  Источник: [expat.h:626](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L626)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_7ebb3ba4a5a246bc).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetElementDeclHandler`](../../docs/core_catalog/bindings/document.lm2#L67332)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT (библиотека); для файлов CMake авторы указывают лицензию KDE BSD для системы сборки. Пример не запускался (NOT_RUN). Условия запуска: XML в stdin.

  **Форма вызова [`XML_SetElementDeclHandler`](../../docs/core_catalog/bindings/document.lm2#L67332):**

  ```lm2
  document\markup\expat\XML_SetElementDeclHandler(input_parser input_eldecl)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlparse.c:2241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2241)

  Источник: [expat.h:219](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L219) · [element_declarations.c:200](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/expat/examples/element_declarations.c#L200)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_3bfa2aea74fd02d2).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetElementHandler`](../../docs/core_catalog/bindings/document.lm2#L67514)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT (библиотека); для файлов CMake авторы указывают лицензию KDE BSD для системы сборки. Пример не запускался (NOT_RUN). Условия запуска: XML в stdin.

  **Форма вызова [`XML_SetElementHandler`](../../docs/core_catalog/bindings/document.lm2#L67514):**

  ```lm2
  document\markup\expat\XML_SetElementHandler(input_parser input_start input_end)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlparse.c:2061](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2061)

  Источник: [expat.h:579](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L579) · [elements.c:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/expat/examples/elements.c#L87)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_2e2aa41854eb3787).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetEncoding`](../../docs/core_catalog/bindings/document.lm2#L67854)

  **Форма вызова [`XML_SetEncoding`](../../docs/core_catalog/bindings/document.lm2#L67854):**

  ```lm2
  document\markup\expat\XML_SetEncoding(input_parser input_encoding)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlparse.c:1693](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-1693)

  Источник: [expat.h:718](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L718)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_f6690b77df546973).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetEndCdataSectionHandler`](../../docs/core_catalog/bindings/document.lm2#L67343)

  **Форма вызова [`XML_SetEndCdataSectionHandler`](../../docs/core_catalog/bindings/document.lm2#L67343):**

  ```lm2
  document\markup\expat\XML_SetEndCdataSectionHandler(input_parser input_end)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlparse.c:2119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2119)

  Источник: [expat.h:608](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L608)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_dee98d1c89ec874d).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetEndDoctypeDeclHandler`](../../docs/core_catalog/bindings/document.lm2#L67354)

  **Форма вызова [`XML_SetEndDoctypeDeclHandler`](../../docs/core_catalog/bindings/document.lm2#L67354):**

  ```lm2
  document\markup\expat\XML_SetEndDoctypeDeclHandler(input_parser input_end)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlparse.c:2158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2158)

  Источник: [expat.h:634](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L634)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_a6c38536e31815c5).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetEndElementHandler`](../../docs/core_catalog/bindings/document.lm2#L67365)

  **Форма вызова [`XML_SetEndElementHandler`](../../docs/core_catalog/bindings/document.lm2#L67365):**

  ```lm2
  document\markup\expat\XML_SetEndElementHandler(input_parser input_handler)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlparse.c:2076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2076)

  Источник: [expat.h:586](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L586)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_0d0ec409060bdff5).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetEndNamespaceDeclHandler`](../../docs/core_catalog/bindings/document.lm2#L67376)

  **Форма вызова [`XML_SetEndNamespaceDeclHandler`](../../docs/core_catalog/bindings/document.lm2#L67376):**

  ```lm2
  document\markup\expat\XML_SetEndNamespaceDeclHandler(input_parser input_end)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlparse.c:2194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2194)

  Источник: [expat.h:653](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L653)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_484ddf04e0aaf05d).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetEntityDeclHandler`](../../docs/core_catalog/bindings/document.lm2#L67387)

  **Форма вызова [`XML_SetEntityDeclHandler`](../../docs/core_catalog/bindings/document.lm2#L67387):**

  ```lm2
  document\markup\expat\XML_SetEntityDeclHandler(input_parser input_handler)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlparse.c:2253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2253)

  Источник: [expat.h:396](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L396)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_965075ee6f9785fd).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetExternalEntityRefHandler`](../../docs/core_catalog/bindings/document.lm2#L67398)

  **Форма вызова [`XML_SetExternalEntityRefHandler`](../../docs/core_catalog/bindings/document.lm2#L67398):**

  ```lm2
  document\markup\expat\XML_SetExternalEntityRefHandler(input_parser input_handler)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlparse.c:2208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2208)

  Источник: [expat.h:661](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L661)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_b25eff3919e44acf).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetExternalEntityRefHandlerArg`](../../docs/core_catalog/bindings/document.lm2#L67778)

  **Форма вызова [`XML_SetExternalEntityRefHandlerArg`](../../docs/core_catalog/bindings/document.lm2#L67778):**

  ```lm2
  document\markup\expat\XML_SetExternalEntityRefHandlerArg(input_parser input_arg)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlparse.c:2215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2215)

  Источник: [expat.h:669](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L669)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_1c22ae0285a72254).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetHashSalt`](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_e3adcb4782dc1a7e)

  устарел с Expat 2.8.0.

  **Форма вызова `XML_SetHashSalt`:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

  **Реализация C:** [xmlparse.c:2311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2311)

  Источник: [xmlparse.c:2309](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/xmlparse.c#L2309) · [expat.h:934](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L934)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_e3adcb4782dc1a7e).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetHashSalt16Bytes`](../../docs/core_catalog/bindings/document.lm2#L67617)

  **Форма вызова [`XML_SetHashSalt16Bytes`](../../docs/core_catalog/bindings/document.lm2#L67617):**

  ```lm2
  document\markup\expat\XML_SetHashSalt16Bytes(input_parser input_entropy)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlparse.c:2316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2316)

  Источник: [expat.h:944](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L944)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_b6cc821d0286eb16).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetNamespaceDeclHandler`](../../docs/core_catalog/bindings/document.lm2#L67538)

  **Форма вызова [`XML_SetNamespaceDeclHandler`](../../docs/core_catalog/bindings/document.lm2#L67538):**

  ```lm2
  document\markup\expat\XML_SetNamespaceDeclHandler(input_parser input_start input_end)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlparse.c:2177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2177)

  Источник: [expat.h:644](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L644)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_b250b4e07ab4975a).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetNotStandaloneHandler`](../../docs/core_catalog/bindings/document.lm2#L67409)

  **Форма вызова [`XML_SetNotStandaloneHandler`](../../docs/core_catalog/bindings/document.lm2#L67409):**

  ```lm2
  document\markup\expat\XML_SetNotStandaloneHandler(input_parser input_handler)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlparse.c:2201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2201)

  Источник: [expat.h:657](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L657)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_efdc3dc869b1a84d).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetNotationDeclHandler`](../../docs/core_catalog/bindings/document.lm2#L67420)

  **Форма вызова [`XML_SetNotationDeclHandler`](../../docs/core_catalog/bindings/document.lm2#L67420):**

  ```lm2
  document\markup\expat\XML_SetNotationDeclHandler(input_parser input_handler)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlparse.c:2171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2171)

  Источник: [expat.h:641](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L641)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_ce7de13d8d9cda3a).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetParamEntityParsing`](../../docs/core_catalog/bindings/document.lm2#L67629)

  **Форма вызова [`XML_SetParamEntityParsing`](../../docs/core_catalog/bindings/document.lm2#L67629):**

  ```lm2
  document\markup\expat\XML_SetParamEntityParsing(input_parser input_parsing)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlparse.c:2265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2265)

  Источник: [expat.h:921](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L921)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_62c9b326f1331e78).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetProcessingInstructionHandler`](../../docs/core_catalog/bindings/document.lm2#L67431)

  **Форма вызова [`XML_SetProcessingInstructionHandler`](../../docs/core_catalog/bindings/document.lm2#L67431):**

  ```lm2
  document\markup\expat\XML_SetProcessingInstructionHandler(input_parser input_handler)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlparse.c:2089](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2089)

  Источник: [expat.h:593](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L593)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_eabd178e02e3e11f).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetPropertyBool`](../../docs/core_catalog/bindings/document.lm2#L67643)

  **Форма вызова [`XML_SetPropertyBool`](../../docs/core_catalog/bindings/document.lm2#L67643):**

  ```lm2
  document\markup\expat\XML_SetPropertyBool(input_parser input_property input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlparse.c:3447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-3447)

  Источник: [expat.h:1116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L1116)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_f7993c84d3164ab8).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetPropertyDouble`](../../docs/core_catalog/bindings/document.lm2#L67657)

  **Форма вызова [`XML_SetPropertyDouble`](../../docs/core_catalog/bindings/document.lm2#L67657):**

  ```lm2
  document\markup\expat\XML_SetPropertyDouble(input_parser input_property input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlparse.c:3470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-3470)

  Источник: [expat.h:1119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L1119)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_47372c1b3b48b66b).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetPropertyUInt64`](../../docs/core_catalog/bindings/document.lm2#L67713)

  **Форма вызова [`XML_SetPropertyUInt64`](../../docs/core_catalog/bindings/document.lm2#L67713):**

  ```lm2
  document\markup\expat\XML_SetPropertyUInt64(input_parser input_property input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlparse.c:3499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-3499)

  Источник: [expat.h:1122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L1122)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_b64ff9a5959b8413).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetReturnNSTriplet`](../../docs/core_catalog/bindings/document.lm2#L67742)

  **Форма вызова [`XML_SetReturnNSTriplet`](../../docs/core_catalog/bindings/document.lm2#L67742):**

  ```lm2
  document\markup\expat\XML_SetReturnNSTriplet(input_parser input_do_nst)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlparse.c:2006](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2006)

  Источник: [expat.h:702](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L702)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_1eeb86dc0a90d0ba).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetSkippedEntityHandler`](../../docs/core_catalog/bindings/document.lm2#L67442)

  **Форма вызова [`XML_SetSkippedEntityHandler`](../../docs/core_catalog/bindings/document.lm2#L67442):**

  ```lm2
  document\markup\expat\XML_SetSkippedEntityHandler(input_parser input_handler)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlparse.c:2225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2225)

  Источник: [expat.h:672](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L672)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_ffeabc04a4a77d5b).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetStartCdataSectionHandler`](../../docs/core_catalog/bindings/document.lm2#L67453)

  **Форма вызова [`XML_SetStartCdataSectionHandler`](../../docs/core_catalog/bindings/document.lm2#L67453):**

  ```lm2
  document\markup\expat\XML_SetStartCdataSectionHandler(input_parser input_start)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlparse.c:2112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2112)

  Источник: [expat.h:604](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L604)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_08500afb4606471b).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetStartDoctypeDeclHandler`](../../docs/core_catalog/bindings/document.lm2#L67477)

  **Форма вызова [`XML_SetStartDoctypeDeclHandler`](../../docs/core_catalog/bindings/document.lm2#L67477):**

  ```lm2
  document\markup\expat\XML_SetStartDoctypeDeclHandler(input_parser input_start)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlparse.c:2151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2151)

  Источник: [expat.h:630](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L630)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_854408799efbcc16).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetStartElementHandler`](../../docs/core_catalog/bindings/document.lm2#L67501)

  **Форма вызова [`XML_SetStartElementHandler`](../../docs/core_catalog/bindings/document.lm2#L67501):**

  ```lm2
  document\markup\expat\XML_SetStartElementHandler(input_parser input_handler)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlparse.c:2070](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2070)

  Источник: [expat.h:583](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L583)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_28d1d33903a48ba3).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetStartNamespaceDeclHandler`](../../docs/core_catalog/bindings/document.lm2#L67525)

  **Форма вызова [`XML_SetStartNamespaceDeclHandler`](../../docs/core_catalog/bindings/document.lm2#L67525):**

  ```lm2
  document\markup\expat\XML_SetStartNamespaceDeclHandler(input_parser input_start)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlparse.c:2187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2187)

  Источник: [expat.h:649](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L649)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_a8d752857e97365f).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetUnknownEncodingHandler`](../../docs/core_catalog/bindings/document.lm2#L67551)

  **Форма вызова [`XML_SetUnknownEncodingHandler`](../../docs/core_catalog/bindings/document.lm2#L67551):**

  ```lm2
  document\markup\expat\XML_SetUnknownEncodingHandler(input_parser input_handler input_encodingHandlerData)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlparse.c:2232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2232)

  Источник: [expat.h:676](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L676)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_ffa691af2a3a42cc).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetUserData`](../../docs/core_catalog/bindings/document.lm2#L67798)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT (библиотека); для файлов CMake авторы указывают лицензию KDE BSD для системы сборки. Пример не запускался (NOT_RUN). Условия запуска: XML в stdin.

  **Форма вызова [`XML_SetUserData`](../../docs/core_catalog/bindings/document.lm2#L67798):**

  ```lm2
  document\markup\expat\XML_SetUserData(input_parser input_userData)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlparse.c:2016](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2016)

  Источник: [expat.h:706](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L706) · [elements.c:86](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/expat/examples/elements.c#L86)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_80fe0daacd35fea2).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetXmlDeclHandler`](../../docs/core_catalog/bindings/document.lm2#L67573)

  **Форма вызова [`XML_SetXmlDeclHandler`](../../docs/core_catalog/bindings/document.lm2#L67573):**

  ```lm2
  document\markup\expat\XML_SetXmlDeclHandler(input_parser input_xmldecl)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlparse.c:2259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2259)

  Источник: [expat.h:250](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L250)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_ef0ebe7d44df20aa).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_UseForeignDTD`](../../docs/core_catalog/bindings/document.lm2#L67282)

  **Форма вызова [`XML_UseForeignDTD`](../../docs/core_catalog/bindings/document.lm2#L67282):**

  ```lm2
  document\markup\expat\XML_UseForeignDTD(input_parser input_useDTD)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlparse.c:1990](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-1990)

  Источник: [expat.h:747](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L747)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_b343026eaf45adf0).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

### Позиции, ошибки и состояние разбора

| Аргументы | Назначение и использование |
| --- | --- |
| `parser` | Парсер или разобранный документ выбранной библиотеки. Options задаёт конфигурацию Gumbo; её же используют при освобождении output. |
| `code`, `status` | Код ошибки для текстового описания либо место для текущего XML_ParsingStatus. |

- [`document\markup\XML_ErrorString`](../../docs/core_catalog/bindings/document.lm2#L67197)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT (библиотека); для файлов CMake авторы указывают лицензию KDE BSD для системы сборки. Пример не запускался (NOT_RUN). Условия запуска: XML в stdin.

  **Форма вызова [`XML_ErrorString`](../../docs/core_catalog/bindings/document.lm2#L67197):**

  ```lm2
  document\markup\expat\XML_ErrorString(input_code)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlparse.c:3134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-3134)

  Источник: [expat.h:1035](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L1035) · [elements.c:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/expat/examples/elements.c#L110)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_47aa5b7890ac2eb4).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_ExpatVersion`](../../docs/core_catalog/bindings/document.lm2#L67977)

  **Форма вызова [`XML_ExpatVersion`](../../docs/core_catalog/bindings/document.lm2#L67977):**

  ```lm2
  document\markup\expat\XML_ExpatVersion()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [xmlparse.c:3242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-3242)

  Источник: [expat.h:1039](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L1039)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_580f9c57f65d092f).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_ExpatVersionInfo`](../../docs/core_catalog/bindings/document.lm2#L67961)

  **Форма вызова [`XML_ExpatVersionInfo`](../../docs/core_catalog/bindings/document.lm2#L67961):**

  ```lm2
  document\markup\expat\XML_ExpatVersionInfo()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [xmlparse.c:3261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-3261)

  Источник: [expat.h:1051](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L1051)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_0206c199f66d1c0f).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_GetCurrentByteCount`](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_3c8b73831a16ce0a)

  устарел с Expat 2.9.0.

  **Форма вызова `XML_GetCurrentByteCount`:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

  **Реализация C:** [xmlparse.c:2971](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2971)

  Источник: [xmlparse.c:2969](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/xmlparse.c#L2969) · [expat.h:987](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L987)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_3c8b73831a16ce0a).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_GetCurrentByteCount64`](../../docs/core_catalog/bindings/document.lm2#L67009)

  **Форма вызова [`XML_GetCurrentByteCount64`](../../docs/core_catalog/bindings/document.lm2#L67009):**

  ```lm2
  document\markup\expat\XML_GetCurrentByteCount64(input_parser)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlparse.c:2960](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2960)

  Источник: [expat.h:989](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L989)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_fa19884b4c447a37).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_GetCurrentByteIndex`](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_2e5126f02e2cb4ea)

  устарел с Expat 2.9.0.

  **Форма вызова `XML_GetCurrentByteIndex`:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

  **Реализация C:** [xmlparse.c:2950](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2950)

  Источник: [xmlparse.c:2948](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/xmlparse.c#L2948) · [expat.h:979](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L979)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_2e5126f02e2cb4ea).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_GetCurrentByteIndex64`](../../docs/core_catalog/bindings/document.lm2#L66991)

  **Форма вызова [`XML_GetCurrentByteIndex64`](../../docs/core_catalog/bindings/document.lm2#L66991):**

  ```lm2
  document\markup\expat\XML_GetCurrentByteIndex64(input_parser)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlparse.c:2938](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2938)

  Источник: [expat.h:980](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L980)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_dd08d162f8255bfd).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_GetCurrentColumnNumber`](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_8f61b7318e3fdeca)

  устарел с Expat 2.9.0.

  **Форма вызова `XML_GetCurrentColumnNumber`:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

  **Реализация C:** [xmlparse.c:3068](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-3068)

  Источник: [xmlparse.c:3066](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/xmlparse.c#L3066) · [expat.h:976](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L976)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_8f61b7318e3fdeca).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_GetCurrentColumnNumber64`](../../docs/core_catalog/bindings/document.lm2#L67014)

  **Форма вызова [`XML_GetCurrentColumnNumber64`](../../docs/core_catalog/bindings/document.lm2#L67014):**

  ```lm2
  document\markup\expat\XML_GetCurrentColumnNumber64(input_parser)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlparse.c:3055](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-3055)

  Источник: [expat.h:977](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L977)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_c03f745c58a8484e).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_GetCurrentLineNumber`](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_1ad544854b5b006b)

  устарел с Expat 2.9.0.

  **Форма вызова `XML_GetCurrentLineNumber`:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

  **Реализация C:** [xmlparse.c:3045](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-3045)

  Источник: [xmlparse.c:3043](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/xmlparse.c#L3043) · [expat.h:973](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L973)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_1ad544854b5b006b).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_GetCurrentLineNumber64`](../../docs/core_catalog/bindings/document.lm2#L67019)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT (библиотека); для файлов CMake авторы указывают лицензию KDE BSD для системы сборки. Пример не запускался (NOT_RUN). Условия запуска: XML в stdin.

  **Форма вызова [`XML_GetCurrentLineNumber64`](../../docs/core_catalog/bindings/document.lm2#L67019):**

  ```lm2
  document\markup\expat\XML_GetCurrentLineNumber64(input_parser)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlparse.c:3032](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-3032)

  Источник: [expat.h:974](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L974) · [elements.c:109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/expat/examples/elements.c#L109)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_34b7ef32abb4b031).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_GetErrorCode`](../../docs/core_catalog/bindings/document.lm2#L66959)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT (библиотека); для файлов CMake авторы указывают лицензию KDE BSD для системы сборки. Пример не запускался (NOT_RUN). Условия запуска: XML в stdin.

  **Форма вызова [`XML_GetErrorCode`](../../docs/core_catalog/bindings/document.lm2#L66959):**

  ```lm2
  document\markup\expat\XML_GetErrorCode(input_parser)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlparse.c:2931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2931)

  Источник: [expat.h:950](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L950) · [elements.c:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/expat/examples/elements.c#L110)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_73a8f7b613882994).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_GetParsingStatus`](../../docs/core_catalog/bindings/document.lm2#L67820)

  **Форма вызова [`XML_GetParsingStatus`](../../docs/core_catalog/bindings/document.lm2#L67820):**

  ```lm2
  document\markup\expat\XML_GetParsingStatus(input_parser input_status)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlparse.c:2923](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2923)

  Источник: [expat.h:868](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L868)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_e4b7490eea144f01).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

<a id="example-capi_34b7ef32abb4b031"></a>
#### Шаблон вызова: `document\markup\XML_GetCurrentLineNumber64`

Разбор трёхстрочного XML-документа и чтение конечного номера строки с нумерацией от 1.

Для этого вызова вызывающий код подготавливает значения DATA, описанные ниже. Шаблон использует уже созданные нативные ресурсы и буферы; их время жизни охватывает вызов.

```lm2
Examples:
    usage:
        document\markup\expat\XML_Parser: parser
        return: uint64_t
        run:
            return: document\markup\XML_GetCurrentLineNumber64(parser)
```

Нативные входы этого примера:

| Аргумент | Значение и смысл |
| --- | --- |
| `parser` | A live XML_Parser after a successful complete XML_Parse of <root>, newline, <item/>, newline, </root>, with no trailing newline. |

Условия этого примера:

- Check parsing succeeded and keep the parser live. Use the retained XML_GetCurrentLineNumber64 API; the older accessor can truncate on some platforms.
- The fixture owns the parser and frees it with XML_ParserFree after the query. Any callbacks complete during the parse.

Проверка ожидает нативный результат: `3`.

[Пример LMX](../../docs/core_catalog/bindings/xlsxio_expat.help.lm2#L48) · [Проверка LMX](../../docs/core_catalog/bindings/xlsxio_expat.help.lm2#L61)

Статус исполнения проверок: `NOT_RUN`.

### Буферы и данные парсера

| Аргументы | Назначение и использование |
| --- | --- |
| `parser` | Парсер или разобранный документ выбранной библиотеки. Options задаёт конфигурацию Gumbo; её же используют при освобождении output. |
| `size`, `len` | Порция исходного текста и её длина в байтах; isFinal завершает поток Expat. MD4C передаёт готовые порции HTML в process_output с userdata. |
| `property`, `value`, `ptr`, `offset`, `model` | Память/модель содержимого, выделенная парсером, либо запрашиваемое свойство. Offset получает смещение текущего участка входного контекста. |

- [`document\markup\XML_FreeContentModel`](../../docs/core_catalog/bindings/document.lm2#L67809)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT (библиотека); для файлов CMake авторы указывают лицензию KDE BSD для системы сборки. Пример не запускался (NOT_RUN). Условия запуска: XML в stdin.

  **Форма вызова [`XML_FreeContentModel`](../../docs/core_catalog/bindings/document.lm2#L67809):**

  ```lm2
  document\markup\expat\XML_FreeContentModel(input_parser input_model)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlparse.c:3078](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-3078)

  Источник: [expat.h:1014](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L1014) · [element_declarations.c:183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/expat/examples/element_declarations.c#L183)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_87474315b2bf15c3).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_GetBase`](../../docs/core_catalog/bindings/document.lm2#L67000)

  **Форма вызова [`XML_GetBase`](../../docs/core_catalog/bindings/document.lm2#L67000):**

  ```lm2
  document\markup\expat\XML_GetBase(input_parser)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlparse.c:2040](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2040)

  Источник: [expat.h:761](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L761)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_373d980f444c88ae).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_GetBuffer`](../../docs/core_catalog/bindings/document.lm2#L67753)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT (библиотека); для файлов CMake авторы указывают лицензию KDE BSD для системы сборки. Пример не запускался (NOT_RUN). Условия запуска: XML в stdin.

  **Форма вызова [`XML_GetBuffer`](../../docs/core_catalog/bindings/document.lm2#L67753):**

  ```lm2
  document\markup\expat\XML_GetBuffer(input_parser input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlparse.c:2725](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2725)

  Источник: [expat.h:793](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L793) · [elements.c:90](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/expat/examples/elements.c#L90)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_bb3ecd4e78be4eec).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_GetBuffer64`](../../docs/core_catalog/bindings/document.lm2#L67894)

  **Форма вызова [`XML_GetBuffer64`](../../docs/core_catalog/bindings/document.lm2#L67894):**

  ```lm2
  document\markup\expat\XML_GetBuffer64(input_parser input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlparse.c:2738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2738)

  Источник: [expat.h:797](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L797)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_98c2d91e795620fc).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_GetIdAttributeIndex`](../../docs/core_catalog/bindings/document.lm2#L66977)

  **Форма вызова [`XML_GetIdAttributeIndex`](../../docs/core_catalog/bindings/document.lm2#L66977):**

  ```lm2
  document\markup\expat\XML_GetIdAttributeIndex(input_parser)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlparse.c:2054](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2054)

  Источник: [expat.h:779](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L779)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_85a480f05b1d394b).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_GetInputContext`](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_bac70aff323f748c)

  устарел с Expat 2.9.0.

  **Форма вызова `XML_GetInputContext`:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

  **Реализация C:** [xmlparse.c:3000](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-3000)

  Источник: [xmlparse.c:2998](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/xmlparse.c#L2998) · [expat.h:1003](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L1003)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_bac70aff323f748c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_GetInputContext64`](../../docs/core_catalog/bindings/document.lm2#L67882)

  **Форма вызова [`XML_GetInputContext64`](../../docs/core_catalog/bindings/document.lm2#L67882):**

  ```lm2
  document\markup\expat\XML_GetInputContext64(input_parser input_offset input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlparse.c:2979](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2979)

  Источник: [expat.h:1005](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L1005)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_dd8288bf54fed455).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_GetPropertyBool`](../../docs/core_catalog/bindings/document.lm2#L67671)

  **Форма вызова [`XML_GetPropertyBool`](../../docs/core_catalog/bindings/document.lm2#L67671):**

  ```lm2
  document\markup\expat\XML_GetPropertyBool(input_parser input_property input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlparse.c:3529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-3529)

  Источник: [expat.h:1107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L1107)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_714bed509313ae45).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_GetPropertyDouble`](../../docs/core_catalog/bindings/document.lm2#L67685)

  **Форма вызова [`XML_GetPropertyDouble`](../../docs/core_catalog/bindings/document.lm2#L67685):**

  ```lm2
  document\markup\expat\XML_GetPropertyDouble(input_parser input_property input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlparse.c:3556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-3556)

  Источник: [expat.h:1110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L1110)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_10a19c4c3251c35f).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_GetPropertyUInt64`](../../docs/core_catalog/bindings/document.lm2#L67699)

  **Форма вызова [`XML_GetPropertyUInt64`](../../docs/core_catalog/bindings/document.lm2#L67699):**

  ```lm2
  document\markup\expat\XML_GetPropertyUInt64(input_parser input_property input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlparse.c:3585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-3585)

  Источник: [expat.h:1113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L1113)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_165a7bd9809470a1).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_GetSpecifiedAttributeCount`](../../docs/core_catalog/bindings/document.lm2#L66982)

  **Форма вызова [`XML_GetSpecifiedAttributeCount`](../../docs/core_catalog/bindings/document.lm2#L66982):**

  ```lm2
  document\markup\expat\XML_GetSpecifiedAttributeCount(input_parser)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlparse.c:2047](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2047)

  Источник: [expat.h:770](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L770)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_7ecae66ef4559ba7).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_MemFree`](../../docs/core_catalog/bindings/document.lm2#L67788)

  **Форма вызова [`XML_MemFree`](../../docs/core_catalog/bindings/document.lm2#L67788):**

  ```lm2
  document\markup\expat\XML_MemFree(input_parser input_ptr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlparse.c:3108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-3108)

  Источник: [expat.h:1027](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L1027)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_7704fc04908fea29).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_MemMalloc`](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_d7a9b4b51bc49ae8)

  **Форма вызова `XML_MemMalloc`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [xmlparse.c:3088](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-3088)

  Источник: [expat.h:1020](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L1020)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_d7a9b4b51bc49ae8).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_MemRealloc`](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_7bd378b9cde779d8)

  **Форма вызова `XML_MemRealloc`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [xmlparse.c:3098](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-3098)

  Источник: [expat.h:1024](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L1024)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#method-capi_7bd378b9cde779d8).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

### Текст, имена и операции над деревом

| Аргументы | Назначение и использование |
| --- | --- |
| `xml`, `x` | Парсер или разобранный документ выбранной библиотеки. Options задаёт конфигурацию Gumbo; её же используют при освобождении output. |
| `s`, `input`, `input_size`, `userdata`, `process_output` | Порция исходного текста и её длина в байтах; isFinal завершает поток Expat. MD4C передаёт готовые порции HTML в process_output с userdata. |
| `name`, `attr`, `value`, `txt`, `idx`, `off`, `dest`, `target` | Имя/значение элемента или атрибута ezXML, индекс одноимённого ребёнка и место вставки; off задаёт позицию текста при вставке. |

- [`document\markup\ezxml_attr`](../../docs/core_catalog/bindings/document.lm2#L68232)

  возвращает значение запрошенного атрибута тега или NULL, если не найдено

  **Форма вызова [`ezxml_attr`](../../docs/core_catalog/bindings/document.lm2#L68232):**

  ```lm2
  document\markup\ezxml\ezxml_attr(input_xml input_attr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ezxml.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=ru#line-76)

  Источник: [ezxml.c:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.c#L75) · [ezxml.h:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L93)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_ezxml.ru.md#method-capi_d40db43917262b03).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML](https://ru.wikipedia.org/wiki/XML) · [Исходники автора: ezxml](https://sourceforge.net/projects/ezxml/files/)

- [`document\markup\ezxml_cut`](../../docs/core_catalog/bindings/document.lm2#L68178)

  удаляет тег вместе с его подтегами, не освобождая его memory

  **Форма вызова [`ezxml_cut`](../../docs/core_catalog/bindings/document.lm2#L68178):**

  ```lm2
  document\markup\ezxml\ezxml_cut(input_xml)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ezxml.c:966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=ru#line-966)

  Источник: [ezxml.c:965](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.c#L965) · [ezxml.h:150](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L150)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_ezxml.ru.md#method-capi_23e3cb58bf89e52b).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML](https://ru.wikipedia.org/wiki/XML) · [Исходники автора: ezxml](https://sourceforge.net/projects/ezxml/files/)

- [`document\markup\ezxml_error`](../../docs/core_catalog/bindings/document.lm2#L68188)

  возвращает сообщение об ошибке parser или пустую string, если ее нет

  **Форма вызова [`ezxml_error`](../../docs/core_catalog/bindings/document.lm2#L68188):**

  ```lm2
  document\markup\ezxml\ezxml_error(input_xml)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ezxml.c:827](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=ru#line-827)

  Источник: [ezxml.c:826](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.c#L826) · [ezxml.h:115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L115)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_ezxml.ru.md#method-capi_faee904cba24c597).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML](https://ru.wikipedia.org/wiki/XML) · [Исходники автора: ezxml](https://sourceforge.net/projects/ezxml/files/)

- [`document\markup\ezxml_free`](../../docs/core_catalog/bindings/document.lm2#L68207)

  освобождает memory, выделенную для structure ezxml

  **Форма вызова [`ezxml_free`](../../docs/core_catalog/bindings/document.lm2#L68207):**

  ```lm2
  document\markup\ezxml\ezxml_free(input_xml)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ezxml.c:784](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=ru#line-784)

  Источник: [ezxml.c:783](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.c#L783) · [ezxml.h:112](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L112)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_ezxml.ru.md#method-capi_29727c81456c35c2).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: XML](https://ru.wikipedia.org/wiki/XML) · [Исходники автора: ezxml](https://sourceforge.net/projects/ezxml/files/)

- [`document\markup\ezxml_get`](../../docs/core_catalog/bindings/help/documents_ezxml.md#method-capi_e15635c914c8e95e)

  Обходит структуру ezxml для получения определенного вложенного тега. Принимает список имен и index тегов переменной длины. Список argument должен завершаться либо index -1, либо именем пустого строкового тега. Пример: title = ezxml_get(library, "shelf", 0, "book", 2, "title", -1); . Возвращает название третьей книги на первой полке библиотеки. Возвращает NULL, если не найдено.

  **Форма вызова `ezxml_get`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [ezxml.c:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=ru#line-111)

  Источник: [ezxml.h:96](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L96) · [ezxml.h:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L102)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_ezxml.ru.md#method-capi_e15635c914c8e95e).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML](https://ru.wikipedia.org/wiki/XML) · [Исходники автора: ezxml](https://sourceforge.net/projects/ezxml/files/)

- [`document\markup\ezxml_idx`](../../docs/core_catalog/bindings/document.lm2#L68329)

  Возвращает N-й тег с тем же именем в том же разделе на той же глубине или NULL, если он не найден. index 0 возвращает указанный тег.

  **Форма вызова [`ezxml_idx`](../../docs/core_catalog/bindings/document.lm2#L68329):**

  ```lm2
  document\markup\ezxml\ezxml_idx(input_xml input_idx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ezxml.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=ru#line-69)

  Источник: [ezxml.c:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.c#L67) · [ezxml.h:83](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L83)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_ezxml.ru.md#method-capi_e808c9fb7010b0a3).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML](https://ru.wikipedia.org/wiki/XML) · [Исходники автора: ezxml](https://sourceforge.net/projects/ezxml/files/)

- [`document\markup\ezxml_insert`](../../docs/core_catalog/bindings/document.lm2#L68315)

  вставляет существующий тег в structure ezxml

  **Форма вызова [`ezxml_insert`](../../docs/core_catalog/bindings/document.lm2#L68315):**

  ```lm2
  document\markup\ezxml\ezxml_insert(input_xml input_dest input_off)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ezxml.c:849](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=ru#line-849)

  Источник: [ezxml.c:848](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.c#L848) · [ezxml.h:153](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L153)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_ezxml.ru.md#method-capi_6f2046823b043242).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML](https://ru.wikipedia.org/wiki/XML) · [Исходники автора: ezxml](https://sourceforge.net/projects/ezxml/files/)

- [`document\markup\ezxml_new`](../../docs/core_catalog/bindings/document.lm2#L68157)

  возвращает новую пустую structure ezxml с заданным именем корневого тега

  **Форма вызова [`ezxml_new`](../../docs/core_catalog/bindings/document.lm2#L68157):**

  ```lm2
  document\markup\ezxml\ezxml_new(input_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ezxml.c:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=ru#line-834)

  Источник: [ezxml.c:833](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.c#L833) · [ezxml.h:118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L118)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_ezxml.ru.md#method-capi_9bc2d779acaa09fb).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: XML](https://ru.wikipedia.org/wiki/XML) · [Исходники автора: ezxml](https://sourceforge.net/projects/ezxml/files/)

- [`document\markup\ezxml_pi`](../../docs/core_catalog/bindings/document.lm2#L68256)

  возвращает завершенный array инструкций обработки NULL для заданной цели

  **Форма вызова [`ezxml_pi`](../../docs/core_catalog/bindings/document.lm2#L68256):**

  ```lm2
  document\markup\ezxml\ezxml_pi(input_xml input_target)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ezxml.c:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=ru#line-124)

  Источник: [ezxml.c:122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.c#L122) · [ezxml.h:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L108)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_ezxml.ru.md#method-capi_98090be0e798bf9f).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML](https://ru.wikipedia.org/wiki/XML) · [Исходники автора: ezxml](https://sourceforge.net/projects/ezxml/files/)

- [`document\markup\ezxml_set_attr`](../../docs/core_catalog/bindings/document.lm2#L68284)

  Устанавливает данный атрибут тега или добавляет новый атрибут, если он не найден. Значение NULL удалит указанный атрибут. Возвращает указанный тег.

  **Форма вызова [`ezxml_set_attr`](../../docs/core_catalog/bindings/document.lm2#L68284):**

  ```lm2
  document\markup\ezxml\ezxml_set_attr(input_xml input_name input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ezxml.c:918](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=ru#line-918)

  Источник: [ezxml.c:916](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.c#L916) · [ezxml.h:139](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L139)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_ezxml.ru.md#method-capi_de5b4a1fa60dd301).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML](https://ru.wikipedia.org/wiki/XML) · [Исходники автора: ezxml](https://sourceforge.net/projects/ezxml/files/)

- [`document\markup\ezxml_set_flag`](../../docs/core_catalog/bindings/document.lm2#L68342)

  устанавливает flag для данного тега и возвращает тег

  **Форма вызова [`ezxml_set_flag`](../../docs/core_catalog/bindings/document.lm2#L68342):**

  ```lm2
  document\markup\ezxml\ezxml_set_flag(input_xml input_flag)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ezxml.c:959](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=ru#line-959)

  Источник: [ezxml.c:958](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.c#L958) · [ezxml.h:147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L147)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_ezxml.ru.md#method-capi_bbe2b58e6c125af7).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML](https://ru.wikipedia.org/wiki/XML) · [Исходники автора: ezxml](https://sourceforge.net/projects/ezxml/files/)

- [`document\markup\ezxml_set_txt`](../../docs/core_catalog/bindings/document.lm2#L68268)

  устанавливает символьное содержимое для данного тега и возвращает тег

  **Форма вызова [`ezxml_set_txt`](../../docs/core_catalog/bindings/document.lm2#L68268):**

  ```lm2
  document\markup\ezxml\ezxml_set_txt(input_xml input_txt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ezxml.c:907](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=ru#line-907)

  Источник: [ezxml.c:906](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.c#L906) · [ezxml.h:132](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L132)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_ezxml.ru.md#method-capi_d1e703225cac16c7).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML](https://ru.wikipedia.org/wiki/XML) · [Исходники автора: ezxml](https://sourceforge.net/projects/ezxml/files/)

- [`document\markup\ezxml_toxml`](../../docs/core_catalog/bindings/document.lm2#L68198)

  Преобразует structure ezxml обратно в xml. Возвращает string данных XML, которую необходимо освободить.

  **Форма вызова [`ezxml_toxml`](../../docs/core_catalog/bindings/document.lm2#L68198):**

  ```lm2
  document\markup\ezxml\ezxml_toxml(input_xml)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ezxml.c:745](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=ru#line-745)

  Источник: [ezxml.c:743](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.c#L743) · [ezxml.h:104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L104)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_ezxml.ru.md#method-capi_3f78ca0b18a71760).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML](https://ru.wikipedia.org/wiki/XML) · [Исходники автора: ezxml](https://sourceforge.net/projects/ezxml/files/)

- [`document\markup\md_html`](../../docs/core_catalog/bindings/document.lm2#L68719)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN). Условия запуска: Markdown из stdin или указанного файла.

  **Форма вызова [`md_html`](../../docs/core_catalog/bindings/document.lm2#L68719):**

  ```lm2
  document\markup\md4c\md_html(input_input input_input_size input_process_output input_userdata input_parser_flags input_renderer_flags)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [md4c-html.c:618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmd4c%2Fsrc%2Fmd4c-html.c&lang=ru#line-618)

  Источник: [md4c-html.h:43](https://github.com/mity/md4c/blob/7fc1815a5eeba2af7d6120a76202bf59f3b6e6e4/src/md4c-html.h#L43) · [md4c-html.h:59](https://github.com/mity/md4c/blob/7fc1815a5eeba2af7d6120a76202bf59f3b6e6e4/src/md4c-html.h#L59)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_md4c.ru.md#method-capi_cc00007eea7cd145).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Markdown](https://ru.wikipedia.org/wiki/Markdown) · [Репозиторий: md4c: md_html](https://github.com/mity/md4c/blob/7fc1815a5eeba2af7d6120a76202bf59f3b6e6e4/src/md4c-html.h#L59)

- [`document\markup\yxml_eof`](../../docs/core_catalog/bindings/document.lm2#L68797)

  Может вызываться после того, как в yxml_parse() был передан последний символ. Возвращает YXML_OK, если документ XML действителен, и YXML_EEOF в противном случае. Использование этой function на самом деле не обязательно, но ее можно использовать для обнаружения документов, которые заканчиваются неправильно. В частности, возвращается ошибка, когда документ XML не содержит (полный) корневой элемент или когда документ заканчивается в комментарии или инструкции обработки.

  **Форма вызова [`yxml_eof`](../../docs/core_catalog/bindings/document.lm2#L68797):**

  ```lm2
  document\markup\yxml\yxml_eof(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [yxml.c:1053](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fyxml%2Fyxml.c&lang=ru#line-1053)

  Источник: [yxml.h:137](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/yxml/yxml.h#L137) · [yxml.h:143](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/yxml/yxml.h#L143)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_yxml.ru.md#method-capi_23a6863cfadd7c26).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML](https://ru.wikipedia.org/wiki/XML) · [Репозиторий: yxml](https://g.blicky.net/yxml.git/)

- [`document\markup\yxml_init`](../../docs/core_catalog/bindings/document.lm2#L68783)

  **Форма вызова [`yxml_init`](../../docs/core_catalog/bindings/document.lm2#L68783):**

  ```lm2
  document\markup\yxml\yxml_init(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [yxml.c:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fyxml%2Fyxml.c&lang=ru#line-324)

  Источник: [yxml.h:131](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/yxml/yxml.h#L131) · [yxml.c:324](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/yxml/yxml.c#L324)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_yxml.ru.md#method-capi_9ebfdf3b6695c6fa).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML](https://ru.wikipedia.org/wiki/XML) · [Репозиторий: yxml](https://g.blicky.net/yxml.git/)

- [`document\markup\yxml_symlen`](../../docs/core_catalog/bindings/document.lm2#L68758)

  Возвращает длину имени элемента (x->elem), имени атрибута (x->attr) или имени PI (x->pi). Эту function следует использовать только непосредственно после того, как token YXML_ELEMSTART, YXML_ATTRSTART  или YXML_PISTART (соответственно) были возвращены function yxml_parse(), вызов ее в любое другое время может не дать правильных результатов. Эту function также не следует использовать для string, отличных от x->elem, x->attr или x->pi.

  **Форма вызова [`yxml_symlen`](../../docs/core_catalog/bindings/document.lm2#L68758):**

  ```lm2
  document\markup\yxml\yxml_symlen(input_x input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [yxml.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fyxml%2Fyxml.h&lang=ru#line-156)

  Источник: [yxml.h:150](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/yxml/yxml.h#L150) · [yxml.h:156](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/yxml/yxml.h#L156)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_yxml.ru.md#method-capi_0a12629201f8dfec).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML](https://ru.wikipedia.org/wiki/XML) · [Репозиторий: yxml](https://g.blicky.net/yxml.git/)

<a id="example-capi_d40db43917262b03"></a>
#### Шаблон вызова: `document\markup\ezxml_attr`

Поиск отсутствующего атрибута id у корня без атрибутов и значений по умолчанию из DTD.

Для этого вызова вызывающий код подготавливает значения DATA, описанные ниже. Шаблон использует уже созданные нативные ресурсы и буферы; их время жизни охватывает вызов.

```lm2
Examples:
    usage:
        document\markup\ezxml\ezxml_t: xml
        const_char_ptr: attr
        return: const_char_ptr
        run:
            return: document\markup\ezxml_attr(xml attr)
```

Нативные входы этого примера:

| Аргумент | Значение и смысл |
| --- | --- |
| `xml` | A live ezxml root parsed from the exact writable XML buffer <root/>; keep the backing buffer and root alive. |
| `attr` | `"id"` — The absent attribute name. |

Проверка ожидает нативный результат: `NULL`.

[Пример LMX](../../docs/core_catalog/bindings/documents_ezxml.help.lm2#L51) · [Проверка LMX](../../docs/core_catalog/bindings/documents_ezxml.help.lm2#L65)

Статус исполнения проверок: `NOT_RUN`.

<a id="example-capi_0a12629201f8dfec"></a>
#### Шаблон вызова: `document\markup\yxml_symlen`

Измерение длины имени корневого элемента сразу после разбора <root>.

Для этого вызова вызывающий код подготавливает значения DATA, описанные ниже. Шаблон использует уже созданные нативные ресурсы и буферы; их время жизни охватывает вызов.

```lm2
Examples:
    usage:
        @document\markup\yxml\yxml_t: x
        const_char_ptr: s
        return: size_t
        run:
            return: document\markup\yxml_symlen(x s)
```

Нативные входы этого примера:

| Аргумент | Значение и смысл |
| --- | --- |
| `x` | Live yxml_t initialized with a stack large enough for the document and stopped immediately after YXML_ELEMSTART for <root>. |
| `s` | Exactly x->elem from that parser event, not a separately allocated copy of the name. |

Условия этого примера:

- Do not advance or destroy the parser before measuring this borrowed symbol.

Проверка ожидает нативный результат: `4`.

[Пример LMX](../../docs/core_catalog/bindings/documents_yxml.help.lm2#L51) · [Проверка LMX](../../docs/core_catalog/bindings/documents_yxml.help.lm2#L65)

Статус исполнения проверок: `NOT_RUN`.

<a id="purpose-configuration"></a>
## Расширения, параметры и ресурсы

Gumbo различает исходное написание тега и нормализованное имя. Срезы строк указывают на байты исходника; результат разбора освобождают с теми настройками, с которыми он создавался.

| Аргументы | Назначение и использование |
| --- | --- |
| `options`, `output` | Парсер или разобранный документ выбранной библиотеки. Options задаёт конфигурацию Gumbo; её же используют при освобождении output. |
| `tagname`, `str1`, `str2`, `tag`, `name`, `attrs`, `text`, `length` | Имя тега/атрибута или строковый диапазон Gumbo. Вектор содержит элементы разобранного дерева; element выбирает искомое вхождение. |

- [`document\markup\gumbo_destroy_output`](../../docs/core_catalog/bindings/document.lm2#L68574)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: Apache-2.0. Пример не запускался (NOT_RUN). Условия запуска: HTML-файл пользователя.

  **Форма вызова [`gumbo_destroy_output`](../../docs/core_catalog/bindings/document.lm2#L68574):**

  ```lm2
  document\markup\gumbo\gumbo_destroy_output(input_options input_output)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [parser.c:4177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Fparser.c&lang=ru#line-4177)

  Источник: [gumbo.h:664](https://github.com/google/gumbo-parser/blob/3973c58d759574f2899528d2b3379e17d66dbcad/src/gumbo.h#L664) · [gumbo.h:665](https://github.com/google/gumbo-parser/blob/3973c58d759574f2899528d2b3379e17d66dbcad/src/gumbo.h#L665)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_gumbo.ru.md#method-capi_be734616003b04fd).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Репозиторий: gumbo: gumbo_destroy_output](https://github.com/google/gumbo-parser/blob/3973c58d759574f2899528d2b3379e17d66dbcad/src/gumbo.h#L665)

- [`document\markup\gumbo_get_attribute`](../../docs/core_catalog/bindings/document.lm2#L68588)

  Учитывая вектор GumboAttributes, найдите тот, который имеет указанное имя, и верните его или NULL, если такого атрибута не существует. При этом используется совпадение без учета регистра, поскольку HTML не учитывает регистр.

  **Форма вызова [`gumbo_get_attribute`](../../docs/core_catalog/bindings/document.lm2#L68588):**

  ```lm2
  document\markup\gumbo\gumbo_get_attribute(input_attrs input_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [attribute.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Fattribute.c&lang=ru#line-28)

  Источник: [gumbo.h:280](https://github.com/google/gumbo-parser/blob/3973c58d759574f2899528d2b3379e17d66dbcad/src/gumbo.h#L280) · [gumbo.h:285](https://github.com/google/gumbo-parser/blob/3973c58d759574f2899528d2b3379e17d66dbcad/src/gumbo.h#L285)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_gumbo.ru.md#method-capi_ae6679635bb5e163).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Репозиторий: gumbo: gumbo_get_attribute](https://github.com/google/gumbo-parser/blob/3973c58d759574f2899528d2b3379e17d66dbcad/src/gumbo.h#L285)

- [`document\markup\gumbo_normalize_svg_tagname`](../../docs/core_catalog/bindings/document.lm2#L68634)

  Исправляет регистр элементов SVG, которые не все написаны строчными буквами. http://www.whatwg.org/specs/web-apps/current-work/multipage/tree-construction.html#parsing-main-inforeign Это не делается во время анализа, поскольку нет места для хранения измененного имени тега. tag_name — это перечисление (которое будет TAG_UNKNOWN для большинства тегов SVG без специальной обработки), а original_tag_name — pointer на исходный buffer. Вместо этого мы предоставляем эту вспомогательную function, которую клиенты могут использовать для переименования тегов SVG по мере необходимости. Возвращает тэг SVG с нормализацией регистра, если найдена замена, или NULL, если нормализация не требуется. return value — это статические данные, принадлежащие библиотеке.

  **Форма вызова [`gumbo_normalize_svg_tagname`](../../docs/core_catalog/bindings/document.lm2#L68634):**

  ```lm2
  document\markup\gumbo\gumbo_normalize_svg_tagname(input_tagname)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [parser.c:1671](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Fparser.c&lang=ru#line-1671)

  Источник: [gumbo.h:186](https://github.com/google/gumbo-parser/blob/3973c58d759574f2899528d2b3379e17d66dbcad/src/gumbo.h#L186) · [gumbo.h:198](https://github.com/google/gumbo-parser/blob/3973c58d759574f2899528d2b3379e17d66dbcad/src/gumbo.h#L198)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_gumbo.ru.md#method-capi_dd70a688154d68a9).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Репозиторий: gumbo: gumbo_normalize_svg_tagname](https://github.com/google/gumbo-parser/blob/3973c58d759574f2899528d2b3379e17d66dbcad/src/gumbo.h#L198)

- [`document\markup\gumbo_normalized_tagname`](../../docs/core_catalog/bindings/document.lm2#L68458)

  Возвращает нормализованное имя тега (обычно в нижнем регистре, за исключением внешнего контента) для перечисления GumboTag. return value — это статические данные, принадлежащие библиотеке.

  **Форма вызова [`gumbo_normalized_tagname`](../../docs/core_catalog/bindings/document.lm2#L68458):**

  ```lm2
  document\markup\gumbo\gumbo_normalized_tagname(input_tag)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [tag.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Ftag.c&lang=ru#line-35)

  Источник: [gumbo.h:167](https://github.com/google/gumbo-parser/blob/3973c58d759574f2899528d2b3379e17d66dbcad/src/gumbo.h#L167) · [gumbo.h:172](https://github.com/google/gumbo-parser/blob/3973c58d759574f2899528d2b3379e17d66dbcad/src/gumbo.h#L172)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_gumbo.ru.md#method-capi_0e1e4b31c44256f7).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Репозиторий: gumbo: gumbo_normalized_tagname](https://github.com/google/gumbo-parser/blob/3973c58d759574f2899528d2b3379e17d66dbcad/src/gumbo.h#L172)

- [`document\markup\gumbo_string_equals`](../../docs/core_catalog/bindings/document.lm2#L68614)

  Сравнивает два GumboStringPieces и возвращает true, если они равны, или false в противном случае.

  **Форма вызова [`gumbo_string_equals`](../../docs/core_catalog/bindings/document.lm2#L68614):**

  ```lm2
  document\markup\gumbo\gumbo_string_equals(input_str1 input_str2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [string_piece.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Fstring_piece.c&lang=ru#line-30)

  Источник: [gumbo.h:99](https://github.com/google/gumbo-parser/blob/3973c58d759574f2899528d2b3379e17d66dbcad/src/gumbo.h#L99) · [gumbo.h:103](https://github.com/google/gumbo-parser/blob/3973c58d759574f2899528d2b3379e17d66dbcad/src/gumbo.h#L103)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_gumbo.ru.md#method-capi_cafcbfab56552dae).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Репозиторий: gumbo: gumbo_string_equals](https://github.com/google/gumbo-parser/blob/3973c58d759574f2899528d2b3379e17d66dbcad/src/gumbo.h#L103)

- [`document\markup\gumbo_string_equals_ignore_case`](../../docs/core_catalog/bindings/document.lm2#L68621)

  Сравнивает два GumboStringPieces, игнорируя регистр, и возвращает true, если они равны, или false в противном случае.

  **Форма вызова [`gumbo_string_equals_ignore_case`](../../docs/core_catalog/bindings/document.lm2#L68621):**

  ```lm2
  document\markup\gumbo\gumbo_string_equals_ignore_case(input_str1 input_str2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [string_piece.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Fstring_piece.c&lang=ru#line-36)

  Источник: [gumbo.h:106](https://github.com/google/gumbo-parser/blob/3973c58d759574f2899528d2b3379e17d66dbcad/src/gumbo.h#L106) · [gumbo.h:110](https://github.com/google/gumbo-parser/blob/3973c58d759574f2899528d2b3379e17d66dbcad/src/gumbo.h#L110)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_gumbo.ru.md#method-capi_b28737df7f011191).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Репозиторий: gumbo: gumbo_string_equals_ignore_case](https://github.com/google/gumbo-parser/blob/3973c58d759574f2899528d2b3379e17d66dbcad/src/gumbo.h#L110)

- [`document\markup\gumbo_tag_enum`](../../docs/core_catalog/bindings/document.lm2#L68521)

  Преобразует string имени тега (которая может быть в верхнем или смешанном регистре) в перечисление тегов. Версия `tag` предполагает, что `tagname` будет завершаться NULL.

  **Форма вызова [`gumbo_tag_enum`](../../docs/core_catalog/bindings/document.lm2#L68521):**

  ```lm2
  document\markup\gumbo\gumbo_tag_enum(input_tagname)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [tag.c:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Ftag.c&lang=ru#line-93)

  Источник: [gumbo.h:200](https://github.com/google/gumbo-parser/blob/3973c58d759574f2899528d2b3379e17d66dbcad/src/gumbo.h#L200) · [gumbo.h:204](https://github.com/google/gumbo-parser/blob/3973c58d759574f2899528d2b3379e17d66dbcad/src/gumbo.h#L204)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_gumbo.ru.md#method-capi_1e16ec3fea535930).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Репозиторий: gumbo: gumbo_tag_enum](https://github.com/google/gumbo-parser/blob/3973c58d759574f2899528d2b3379e17d66dbcad/src/gumbo.h#L204)

- [`document\markup\gumbo_tag_from_original_text`](../../docs/core_catalog/bindings/document.lm2#L68601)

  Извлекает имя тега из field original_text элемента или token, удаляя символы </> и атрибуты и соответствующим образом корректируя переданный GumboStringPiece. Имя тега указано в исходном регистре и использует общий buffer с исходным текстом, чтобы упростить управление memory. Поведение не определено, если передается фрагмент string, который не представляет тег HTML (<tagname> или </tagname>). Если фрагмент string полностью пуст (pointer данных NULL), то эта function успешно завершится как недействующая.

  **Форма вызова [`gumbo_tag_from_original_text`](../../docs/core_catalog/bindings/document.lm2#L68601):**

  ```lm2
  document\markup\gumbo\gumbo_tag_from_original_text(input_text)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [tag.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Ftag.c&lang=ru#line-40)

  Источник: [gumbo.h:174](https://github.com/google/gumbo-parser/blob/3973c58d759574f2899528d2b3379e17d66dbcad/src/gumbo.h#L174) · [gumbo.h:184](https://github.com/google/gumbo-parser/blob/3973c58d759574f2899528d2b3379e17d66dbcad/src/gumbo.h#L184)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_gumbo.ru.md#method-capi_7888b70b8f37675f).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Репозиторий: gumbo: gumbo_tag_from_original_text](https://github.com/google/gumbo-parser/blob/3973c58d759574f2899528d2b3379e17d66dbcad/src/gumbo.h#L184)

- [`document\markup\gumbo_tagn_enum`](../../docs/core_catalog/bindings/document.lm2#L68533)

  **Форма вызова [`gumbo_tagn_enum`](../../docs/core_catalog/bindings/document.lm2#L68533):**

  ```lm2
  document\markup\gumbo\gumbo_tagn_enum(input_tagname input_length)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [tag.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Ftag.c&lang=ru#line-80)

  Источник: [gumbo.h:205](https://github.com/google/gumbo-parser/blob/3973c58d759574f2899528d2b3379e17d66dbcad/src/gumbo.h#L205)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_gumbo.ru.md#method-capi_b63b50c074d02711).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Репозиторий: gumbo: gumbo_tagn_enum](https://github.com/google/gumbo-parser/blob/3973c58d759574f2899528d2b3379e17d66dbcad/src/gumbo.h#L205)

- [`document\markup\gumbo_vector_index_of`](../../docs/core_catalog/bindings/document.lm2#L68547)

  Возвращает первый index, по которому элемент появляется в этом векторе (проверка на равенство pointer), или -1, если он никогда не появляется.

  **Форма вызова [`gumbo_vector_index_of`](../../docs/core_catalog/bindings/document.lm2#L68547):**

  ```lm2
  document\markup\gumbo\gumbo_vector_index_of(input_vector input_element)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [vector.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Fvector.c&lang=ru#line-85)

  Источник: [gumbo.h:138](https://github.com/google/gumbo-parser/blob/3973c58d759574f2899528d2b3379e17d66dbcad/src/gumbo.h#L138) · [gumbo.h:142](https://github.com/google/gumbo-parser/blob/3973c58d759574f2899528d2b3379e17d66dbcad/src/gumbo.h#L142)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_gumbo.ru.md#method-capi_2671948aec07e0bd).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Репозиторий: gumbo: gumbo_vector_index_of](https://github.com/google/gumbo-parser/blob/3973c58d759574f2899528d2b3379e17d66dbcad/src/gumbo.h#L142)

<a id="example-capi_cafcbfab56552dae"></a>
### Шаблон вызова: `document\markup\gumbo_string_equals`

Сравнение двух независимых трёхбайтовых срезов с содержимым abc.

Для этого вызова вызывающий код подготавливает значения DATA, описанные ниже. Шаблон использует уже созданные нативные ресурсы и буферы; их время жизни охватывает вызов.

```lm2
Examples:
    usage:
        @document\markup\gumbo\const_GumboStringPiece: str1
        @document\markup\gumbo\const_GumboStringPiece: str2
        return: native_bool
        run:
            return: document\markup\gumbo_string_equals(str1 str2)
```

Нативные входы этого примера:

| Аргумент | Значение и смысл |
| --- | --- |
| `str1` | A GumboStringPiece with length 3 and readable bytes abc. |
| `str2` | A second GumboStringPiece with length 3 and readable bytes abc at a different allocation. |

Проверка ожидает нативный результат: `1`.

[Пример LMX](../../docs/core_catalog/bindings/documents_gumbo.help.lm2#L50) · [Проверка LMX](../../docs/core_catalog/bindings/documents_gumbo.help.lm2#L64)

Статус исполнения проверок: `NOT_RUN`.
