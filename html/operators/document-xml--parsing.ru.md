# Разбор XML и SAX

Разбор XML и SAX — библиотеки Apache APR-util и libxml2.

[Все группы операторов](../operators.ru.md) · [Документы XML](document-xml.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\xml`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L107068) | Дополнительные службы APR: кодирование, контейнеры, XML и доступ к данным. |
| libxml2 | [Справка](../../docs/core_catalog/bindings/scientific_formats_libxml2.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L107393) | Разбор, создание и изменение XML, поиск XPath и проверка документов. |

<a id="purpose-parsing"></a>
## Разбор XML и SAX

XML можно разобрать из файла, памяти или потока. Контекст хранит состояние разбора; push-вариант принимает порции, SAX сообщает события, а tree-вариант возвращает документ.

### Создание и настройка парсера

| Аргументы | Назначение и использование |
| --- | --- |
| `ctxt`, `parser`, `ctx`, `cur`, `vctxt`, `node` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `enc`, `options`, `size`, `len`, `encoding`, `filename`, `URL`, `fd` | Файл/URI, дескриптор или порция исходных байтов с длиной. Encoding задаёт кодировку, options — режим разбора; terminate завершает push-поток. |
| `sax`, `ioread`, `ioclose`, `ioctx`, `user_data`, `userData`, `handler` | SAX и I/O-обработчики с пользовательским состоянием. Err/warn/serror получают диагностику; ioread/ioclose обслуживают открытый источник. |

- [`document\xml\xml_parser_convert_doc`](../../docs/core_catalog/bindings/document.lm2#L107236)

  Преобразовать разобранное дерево в EBCDIC

  **Результат:** Любые ошибки, обнаруженные при конвертации.

  **Форма вызова [`apr_xml_parser_convert_doc`](../../docs/core_catalog/bindings/document.lm2#L107236):**

  ```lm2
  document\xml\apr_util\xml_parser_convert_doc(input_p input_pdoc input_convset)
  ```

  **Реализация C:** [apr_xml.c:1067](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fxml%2Fapr_xml.c&lang=ru#line-1067)

  Источник: [apr_xml.h:342](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xml.h#L342) · [apr_xml.h:349](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xml.h#L349)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_b6e55c2f95b75803).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: XML](https://ru.wikipedia.org/wiki/XML) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`document\xml\xml_parser_create`](../../docs/core_catalog/bindings/document.lm2#L107366)

  Создайте parser XML.

  **Результат:** Новый parser.

  **Форма вызова [`apr_xml_parser_create`](../../docs/core_catalog/bindings/document.lm2#L107366):**

  ```lm2
  document\xml\apr_util\xml_parser_create(input_pool)
  ```

  **Реализация C:** [apr_xml.c:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fxml%2Fapr_xml.c&lang=ru#line-403)

  Источник: [apr_xml.h:210](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xml.h#L210) · [apr_xml.h:215](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xml.h#L215)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_3692513054f2805c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: XML](https://ru.wikipedia.org/wiki/XML) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`document\xml\xml_parser_done`](../../docs/core_catalog/bindings/document.lm2#L107354)

  Завершите анализ и верните результат. Используйте apr_xml_parser_geterror(), чтобы получить дополнительную информацию об ошибках.

  **Результат:** Любые ошибки, обнаруженные на заключительном этапе синтаксического анализа.

  **Форма вызова [`apr_xml_parser_done`](../../docs/core_catalog/bindings/document.lm2#L107354):**

  ```lm2
  document\xml\apr_util\xml_parser_done(input_parser input_pdoc)
  ```

  **Реализация C:** [apr_xml.c:471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fxml%2Fapr_xml.c&lang=ru#line-471)

  Источник: [apr_xml.h:246](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xml.h#L246) · [apr_xml.h:254](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xml.h#L254)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_3281e187ff1818ce).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: XML](https://ru.wikipedia.org/wiki/XML) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`document\xml\xml_parser_feed`](../../docs/core_catalog/bindings/document.lm2#L107323)

  Подайте входные данные в анализатор. Используйте apr_xml_parser_geterror(), чтобы получить дополнительную информацию об ошибках.

  **Результат:** Любые ошибки, обнаруженные при разборе.

  **Форма вызова [`apr_xml_parser_feed`](../../docs/core_catalog/bindings/document.lm2#L107323):**

  ```lm2
  document\xml\apr_util\xml_parser_feed(input_parser input_data input_len)
  ```

  **Реализация C:** [apr_xml.c:464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fxml%2Fapr_xml.c&lang=ru#line-464)

  Источник: [apr_xml.h:234](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xml.h#L234) · [apr_xml.h:242](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xml.h#L242)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_df4075d3db8503a9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: XML](https://ru.wikipedia.org/wiki/XML) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`document\xml\xml_parser_geterror`](../../docs/core_catalog/bindings/document.lm2#L107339)

  Получите дополнительную информацию об ошибке от анализатора.

  **Результат:** buffer ошибок

  **Форма вызова [`apr_xml_parser_geterror`](../../docs/core_catalog/bindings/document.lm2#L107339):**

  ```lm2
  document\xml\apr_util\xml_parser_geterror(input_parser input_errbuf input_errbufsize)
  ```

  **Реализация C:** [apr_xml.c:487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fxml%2Fapr_xml.c&lang=ru#line-487)

  Источник: [apr_xml.h:257](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xml.h#L257) · [apr_xml.h:264](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xml.h#L264)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_d2bcfb720127f5a8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: XML](https://ru.wikipedia.org/wiki/XML) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`document\xml\xmlAllocParserInputBuffer`](../../docs/core_catalog/bindings/document.lm2#L120870)

  Создайте буферизованный вход синтаксического анализа для прогрессивного анализа.

  **Результат:** новый вход parser или NULL

  **Форма вызова [`xmlAllocParserInputBuffer`](../../docs/core_catalog/bindings/document.lm2#L120870):**

  ```lm2
  document\xml\libxml2\xmlAllocParserInputBuffer(input_enc)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарел: используйте xmlNewInputFrom*.

  argument кодировки устарел и должен иметь значение XML_CHAR_ENCODING_NONE. Кодировку можно изменить с помощью
  #xmlSwitchEncoding или #xmlSwitchEncodingName позже.

  </details>

  **Реализация C:** [xmlIO.c:1324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=ru#line-1324)

  Источник: [xmlIO.c:1311](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlIO.c#L1311) · [xmlIO.h:198](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlIO.h#L198)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_f74831ceff5d13b9).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlClearParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L119198)

  То же, что #xmlCtxtReset

  **Форма вызова [`xmlClearParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L119198):**

  ```lm2
  document\xml\libxml2\xmlClearParserCtxt(input_ctxt)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарело: используйте #xmlCtxtReset

  </details>

  **Реализация C:** [parserInternals.c:3499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-3499)

  Источник: [parserInternals.c:3491](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parserInternals.c#L3491) · [parser.h:1601](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1601)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_5fd554e0ee4b5d25).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCreateDocParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L117686)

  Создает context синтаксического анализатора для документа XML, находящегося в memory.

  **Результат:** новый context parser или NULL

  **Форма вызова [`xmlCreateDocParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L117686):**

  ```lm2
  document\xml\libxml2\xmlCreateDocParserCtxt(input_cur)
  ```

  **Реализация C:** [parser.c:12934](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-12934)

  Источник: [parser.c:12927](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L12927) · [parser.h:1612](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1612)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_f500708203c9a31f).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCreateFileParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L107969)

  context parser.

  **Результат:** новый context parser или NULL

  **Форма вызова [`xmlCreateFileParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L107969):**

  ```lm2
  document\xml\libxml2\xmlCreateFileParserCtxt(input_filename)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Создайте context синтаксического анализатора для содержимого файла.
  Автоматическая поддержка сжатых документов ZLIB/Compress предоставляется по умолчанию, если они обнаружены во время компиляции.

  устарел: используйте #xmlNewParserCtxt и #xmlCtxtReadFile.

  </details>

  **Реализация C:** [parser.c:12498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-12498)

  Источник: [parser.c:12487](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L12487) · [parserInternals.h:261](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L261)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_5717018a264b2a07).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCreateIOParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L114966)

  Специальный режим ввода-вывода.

  **Результат:** новый context parser или NULL

  **Форма вызова [`xmlCreateIOParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L114966):**

  ```lm2
  document\xml\libxml2\xmlCreateIOParserCtxt(input_sax input_user_data input_ioread input_ioclose input_ioctx input_enc)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Создайте context анализатора для использования анализатора XML с существующим stream ввода-вывода.

  </details>

  **Реализация C:** [parser.c:11461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-11461)

  Источник: [parser.c:11448](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L11448) · [parser.h:1631](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1631)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_6d4c7b864966de0d).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCreateMemoryParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L108553)

  Создайте context синтаксического анализатора для документа XML, находящегося в memory. input buffer не должен содержать null terminator.

  **Результат:** новый context parser или NULL

  **Форма вызова [`xmlCreateMemoryParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L108553):**

  ```lm2
  document\xml\libxml2\xmlCreateMemoryParserCtxt(input_buffer input_size)
  ```

  **Реализация C:** [parser.c:12737](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-12737)

  Источник: [parser.c:12728](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L12728) · [parserInternals.h:270](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L270)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_18acc4dbce286e2c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCreatePushParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L114944)

  Интерфейсы для режима Push.

  **Результат:** новый context синтаксического анализатора или NULL, если memory allocation не удалось.

  **Форма вызова [`xmlCreatePushParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L114944):**

  ```lm2
  document\xml\libxml2\xmlCreatePushParserCtxt(input_sax input_user_data input_chunk input_size input_filename)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Создайте context синтаксического анализатора для использования parser XML в режиме push.
  См. #xmlParseChunk.

  Передача начального фрагмента бесполезна и не рекомендуется.

  Push-parser не поддерживает режим восстановления или опцию XML_PARSE_NOBLANKS.

  `filename` используется в качестве базового URI для получения внешних объектов и отчетов об ошибках.

  </details>

  **Реализация C:** [parser.c:11395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-11395)

  Источник: [parser.c:11373](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L11373) · [parser.h:1615](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1615)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_2f7ab8f62b26e00b).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCreateURLParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L108591)

  Создайте context синтаксического анализатора для файла или содержимого URL. Автоматическая поддержка сжатого документа ZLIB/Compress предоставляется по умолчанию, если он обнаружен во время компиляции, а также для доступа к файлу.

  **Результат:** новый context parser или NULL

  **Форма вызова [`xmlCreateURLParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L108591):**

  ```lm2
  document\xml\libxml2\xmlCreateURLParserCtxt(input_filename input_options)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарел: используйте #xmlNewParserCtxt и #xmlCtxtReadFile.

  </details>

  **Реализация C:** [parser.c:12462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-12462)

  Источник: [parser.c:12450](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L12450) · [parserInternals.h:267](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L267)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_e910b7cc7d4b750d).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCtxtErrMemory`](../../docs/core_catalog/bindings/document.lm2#L119595)

  Обработка ошибки нехватки memory.

  **Форма вызова [`xmlCtxtErrMemory`](../../docs/core_catalog/bindings/document.lm2#L119595):**

  ```lm2
  document\xml\libxml2\xmlCtxtErrMemory(input_ctxt)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  с: 2.13.0

  </details>

  **Реализация C:** [parserInternals.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-178)

  Источник: [parserInternals.c:171](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parserInternals.c#L171) · [parserInternals.h:278](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L278)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_613c6a6a63da9c12).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCtxtGetDict`](../../docs/core_catalog/bindings/document.lm2#L119526)

  **Результат:** словарь.

  **Форма вызова [`xmlCtxtGetDict`](../../docs/core_catalog/bindings/document.lm2#L119526):**

  ```lm2
  document\xml\libxml2\xmlCtxtGetDict(input_ctxt)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  с: 2.14.0

  </details>

  **Реализация C:** [parserInternals.c:3137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-3137)

  Источник: [parserInternals.c:3130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parserInternals.c#L3130) · [parser.h:1917](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1917)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_a50758b8e0351774).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCtxtGetDocTypeDecl`](../../docs/core_catalog/bindings/document.lm2#L114117)

  Возвращает данные из объявления типа документа.

  **Результат:** 0 в случае успеха, -1, если argument недействителен.

  **Форма вызова [`xmlCtxtGetDocTypeDecl`](../../docs/core_catalog/bindings/document.lm2#L114117):**

  ```lm2
  document\xml\libxml2\xmlCtxtGetDocTypeDecl(input_ctxt input_name input_systemId input_publicId)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Должен использоваться только callback SAX.

  с: 2.15.0

  </details>

  **Реализация C:** [parserInternals.c:3361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-3361)

  Источник: [parserInternals.c:3347](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parserInternals.c#L3347) · [parser.h:1951](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1951)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_fefb846e6ac5eb68).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCtxtGetDocument`](../../docs/core_catalog/bindings/document.lm2#L119537)

  **Результат:** разбираемый документ или NULL, если при разборе произошла фатальная ошибка. Документ должен быть освобожден вызывающим абонентом. Сбрасывает документ context на NULL.

  **Форма вызова [`xmlCtxtGetDocument`](../../docs/core_catalog/bindings/document.lm2#L119537):**

  ```lm2
  document\xml\libxml2\xmlCtxtGetDocument(input_ctxt)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  с: 2.14.0

  </details>

  **Реализация C:** [parserInternals.c:3209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-3209)

  Источник: [parserInternals.c:3200](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parserInternals.c#L3200) · [parser.h:1927](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1927)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_849f32c875a09f7d).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCtxtGetInputPosition`](../../docs/core_catalog/bindings/document.lm2#L113855)

  Вернуть позицию ввода.

  **Результат:** 0 в случае успеха, -1, если argument недействительны.

  **Форма вызова [`xmlCtxtGetInputPosition`](../../docs/core_catalog/bindings/document.lm2#L113855):**

  ```lm2
  document\xml\libxml2\xmlCtxtGetInputPosition(input_ctxt input_inputIndex input_filname input_line input_col input_bytePos)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Должен использоваться только обработчиками ошибок или callback SAX.

  Из-за сущностей входов может быть несколько. Неотрицательные значения `inputIndex` (0, 1, 2, ...)  выбирают входы, начиная с самого внешнего входа. Отрицательные значения (-1, -2, ...) выберите входы, начиная с самого внутреннего входа.

  Позиция byte учитывается в возможно декодированных UTF-8 byte, поэтому она не будет соответствовать позиции в необработанных входных данных.

  с: 2.15.0

  </details>

  **Реализация C:** [parserInternals.c:3402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-3402)

  Источник: [parserInternals.c:3378](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parserInternals.c#L3378) · [parser.h:1956](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1956)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_0d685ed4337277c6).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCtxtGetInputWindow`](../../docs/core_catalog/bindings/document.lm2#L113875)

  Окно возврата во входные данные.

  **Результат:** 0 в случае успеха, -1, если argument недействительны.

  **Форма вызова [`xmlCtxtGetInputWindow`](../../docs/core_catalog/bindings/document.lm2#L113875):**

  ```lm2
  document\xml\libxml2\xmlCtxtGetInputWindow(input_ctxt input_inputIndex input_startOut input_sizeInOut input_offsetOut)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Должен использоваться только обработчиками ошибок или callback SAX.
  Возвращенный pointer действителен только до тех пор, пока не вернется callback.

  Из-за сущностей входов может быть несколько. Неотрицательные значения `inputIndex` (0, 1, 2, ...)  выбирают входы, начиная с самого внешнего входа. Отрицательные значения (-1, -2, ...) выберите входы, начиная с самого внутреннего входа.

  с: 2.15.0

  </details>

  **Реализация C:** [parserInternals.c:3461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-3461)

  Источник: [parserInternals.c:3438](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parserInternals.c#L3438) · [parser.h:1963](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1963)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_9ee50c18225d53ca).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCtxtGetLastError`](../../docs/core_catalog/bindings/document.lm2#L117466)

  Получите последнюю возникшую ошибку.

  **Результат:** NULL, если ошибки не произошло, или pointer на ошибку.

  **Форма вызова [`xmlCtxtGetLastError`](../../docs/core_catalog/bindings/document.lm2#L117466):**

  ```lm2
  document\xml\libxml2\xmlCtxtGetLastError(input_ctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Обратите внимание, что анализатор XML обычно не останавливается после обнаружения ошибки и часто сообщает о нескольких ошибках.
  В большинстве случаев последняя ошибка бесполезна. Будущие версии вместо этого могут возвращать первую ошибку синтаксического анализатора.

  </details>

  **Реализация C:** [parserInternals.c:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-141)

  Источник: [parserInternals.c:129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parserInternals.c#L129) · [xmlerror.h:1053](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlerror.h#L1053)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_08f3d75c26c62daf).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCtxtGetNode`](../../docs/core_catalog/bindings/document.lm2#L119548)

  Возвращает текущий анализируемый узел.

  **Результат:** текущий узел.

  **Форма вызова [`xmlCtxtGetNode`](../../docs/core_catalog/bindings/document.lm2#L119548):**

  ```lm2
  document\xml\libxml2\xmlCtxtGetNode(input_ctxt)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это полезно только в том случае, если перехватываются callback SAX по умолчанию, которые создают дерево документа. Этот режим работы является хрупким и обескураживающим.

  Возвращает текущий узел элемента или узел документа, если ни один элемент еще не анализировался.

  с: 2.15.0

  </details>

  **Реализация C:** [parserInternals.c:3338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-3338)

  Источник: [parserInternals.c:3322](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parserInternals.c#L3322) · [parser.h:1949](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1949)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_2da1c0dc9e8f2a55).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCtxtGetOptions`](../../docs/core_catalog/bindings/document.lm2#L119323)

  Получите текущие параметры context parser.

  **Результат:** текущие параметры, установленные в context анализатора, или -1, если ctxt равен NULL.

  **Форма вызова [`xmlCtxtGetOptions`](../../docs/core_catalog/bindings/document.lm2#L119323):**

  ```lm2
  document\xml\libxml2\xmlCtxtGetOptions(input_ctxt)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  с: 2.14.0

  </details>

  **Реализация C:** [parser.c:13271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-13271)

  Источник: [parser.c:13262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L13262) · [parser.h:1899](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1899)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_bb6926f8f8195823).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCtxtGetPrivate`](../../docs/core_catalog/bindings/document.lm2#L119379)

  **Результат:** данные частного приложения.

  **Форма вызова [`xmlCtxtGetPrivate`](../../docs/core_catalog/bindings/document.lm2#L119379):**

  ```lm2
  document\xml\libxml2\xmlCtxtGetPrivate(input_ctxt)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  с: 2.14.0

  </details>

  **Реализация C:** [parserInternals.c:3077](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-3077)

  Источник: [parserInternals.c:3070](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parserInternals.c#L3070) · [parser.h:1907](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1907)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_2ab977c8c52a6600).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCtxtGetSaxHandler`](../../docs/core_catalog/bindings/document.lm2#L119576)

  **Результат:** структура обработчика SAX. Это не копия и ее нельзя освобождать. Обработчики можно обновлять.

  **Форма вызова [`xmlCtxtGetSaxHandler`](../../docs/core_catalog/bindings/document.lm2#L119576):**

  ```lm2
  document\xml\libxml2\xmlCtxtGetSaxHandler(input_ctxt)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  с: 2.14.0

  </details>

  **Реализация C:** [parserInternals.c:3173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-3173)

  Источник: [parserInternals.c:3165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parserInternals.c#L3165) · [parser.h:1922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1922)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_d47272a6d8696ef9).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: SAX](https://ru.wikipedia.org/wiki/SAX) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCtxtGetStandalone`](../../docs/core_catalog/bindings/document.lm2#L119329)

  **Результат:** значение из декларации отдельного документа.

  **Форма вызова [`xmlCtxtGetStandalone`](../../docs/core_catalog/bindings/document.lm2#L119329):**

  ```lm2
  document\xml\libxml2\xmlCtxtGetStandalone(input_ctxt)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  с: 2.14.0

  </details>

  **Реализация C:** [parser.c:10356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-10356)

  Источник: [parser.c:10349](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L10349) · [parser.h:1943](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1943)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_c376118e016a0b58).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCtxtGetStatus`](../../docs/core_catalog/bindings/document.lm2#L119632)

  Получите правильность формирования и статус проверки после анализа. Также сообщает о катастрофических ошибках, не связанных с синтаксическим анализом, таких как нехватка memory, ошибки ввода-вывода или другие ошибки.

  **Результат:** bitmask flag XML_STATUS_*, объединенных ИЛИ.

  **Форма вызова [`xmlCtxtGetStatus`](../../docs/core_catalog/bindings/document.lm2#L119632):**

  ```lm2
  document\xml\libxml2\xmlCtxtGetStatus(input_ctxt)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  с: 2.14.0

  </details>

  **Реализация C:** [parserInternals.c:449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-449)

  Источник: [parserInternals.c:438](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parserInternals.c#L438) · [parser.h:1945](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1945)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_c580973a04794514).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCtxtGetUserData`](../../docs/core_catalog/bindings/document.lm2#L119386)

  Возврат пользовательских данных.

  **Результат:** данные пользователя.

  **Форма вызова [`xmlCtxtGetUserData`](../../docs/core_catalog/bindings/document.lm2#L119386):**

  ```lm2
  document\xml\libxml2\xmlCtxtGetUserData(input_ctxt)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Возвращает пользовательские данные пользовательского parser SAX или сам context parser, если он не установлен.

  с: 2.15.0

  </details>

  **Реализация C:** [parserInternals.c:3315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-3315)

  Источник: [parserInternals.c:3303](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parserInternals.c#L3303) · [parser.h:1947](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1947)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_bfbb3bc77b52ed2b).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCtxtGetVersion`](../../docs/core_catalog/bindings/document.lm2#L119516)

  **Результат:** версия из декларации XML.

  **Форма вызова [`xmlCtxtGetVersion`](../../docs/core_catalog/bindings/document.lm2#L119516):**

  ```lm2
  document\xml\libxml2\xmlCtxtGetVersion(input_ctxt)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  с: 2.14.0

  </details>

  **Реализация C:** [parser.c:10342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-10342)

  Источник: [parser.c:10335](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L10335) · [parser.h:1939](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1939)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_52e247a5ea71ae38).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCtxtIsHtml`](../../docs/core_catalog/bindings/document.lm2#L119335)

  **Результат:** 1, если это context parser HTML, в противном случае 0.

  **Форма вызова [`xmlCtxtIsHtml`](../../docs/core_catalog/bindings/document.lm2#L119335):**

  ```lm2
  document\xml\libxml2\xmlCtxtIsHtml(input_ctxt)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  с: 2.14.0

  </details>

  **Реализация C:** [parserInternals.c:3237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-3237)

  Источник: [parserInternals.c:3230](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parserInternals.c#L3230) · [parser.h:1929](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1929)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_4c934f4a13dcf4d2).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCtxtIsInSubset`](../../docs/core_catalog/bindings/document.lm2#L119342)

  Проверьте, анализируется ли подмножество DTD.

  **Результат:** статус подмножества

  **Форма вызова [`xmlCtxtIsInSubset`](../../docs/core_catalog/bindings/document.lm2#L119342):**

  ```lm2
  document\xml\libxml2\xmlCtxtIsInSubset(input_ctxt)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Должен использоваться только callback SAX.

  return value

  - 0: нет во внутреннем подмножестве DTD
  - 1:  DTD.
  - 2: во внешнем подмножестве DTD

  с: 2.15.0

  </details>

  **Реализация C:** [parserInternals.c:3280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-3280)

  Источник: [parserInternals.c:3263](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parserInternals.c#L3263) · [parser.h:1933](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1933)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_3b448f701754bb5d).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCtxtIsStopped`](../../docs/core_catalog/bindings/document.lm2#L119349)

  Проверьте, остановлен ли parser.

  **Результат:** 1, если parser остановлен, 0 в противном случае.

  **Форма вызова [`xmlCtxtIsStopped`](../../docs/core_catalog/bindings/document.lm2#L119349):**

  ```lm2
  document\xml\libxml2\xmlCtxtIsStopped(input_ctxt)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Анализатор останавливается при фатальных (неправильных) ошибках или по запросу пользователя с #xmlStopParser.

  с: 2.14.0

  </details>

  **Реализация C:** [parserInternals.c:3256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-3256)

  Источник: [parserInternals.c:3244](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parserInternals.c#L3244) · [parser.h:1931](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1931)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_f5a4af22306ed91c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCtxtParseContent`](../../docs/core_catalog/bindings/document.lm2#L114399)

  Разберите хорошо сбалансированный фрагмент XML, соответствующий произведению 'content'.

  **Результат:** список узлов или NULL в случае ошибки.

  **Форма вызова [`xmlCtxtParseContent`](../../docs/core_catalog/bindings/document.lm2#L114399):**

  ```lm2
  document\xml\libxml2\xmlCtxtParseContent(input_ctxt input_input input_node input_hasTextDecl)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Распознаются namespace в области `node` и объекты документа `node`. При проверке используется DTD документа `node`.

  Всегда использует `input` даже в случае ошибки.

  с: 2.14.0

  </details>

  **Реализация C:** [parser.c:12043](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-12043)

  Источник: [parser.c:12026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L12026) · [parser.h:2014](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L2014)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_53d5997329a80b54).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCtxtParseDocument`](../../docs/core_catalog/bindings/document.lm2#L114320)

  Разберите документ XML и верните результирующее дерево документа. Становится владельцем входного object.

  **Результат:** результирующее дерево документов или NULL

  **Форма вызова [`xmlCtxtParseDocument`](../../docs/core_catalog/bindings/document.lm2#L114320):**

  ```lm2
  document\xml\libxml2\xmlCtxtParseDocument(input_ctxt input_input)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  с: 2.13.0

  </details>

  **Реализация C:** [parser.c:13363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-13363)

  Источник: [parser.c:13352](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L13352) · [parser.h:2011](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L2011)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_9d221095454d3ac0).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCtxtPopInput`](../../docs/core_catalog/bindings/document.lm2#L119559)

  Извлекает верхний ввод parser из входного stack

  **Результат:** ввод только что удален

  **Форма вызова [`xmlCtxtPopInput`](../../docs/core_catalog/bindings/document.lm2#L119559):**

  ```lm2
  document\xml\libxml2\xmlCtxtPopInput(input_ctxt)
  ```

  **Реализация C:** [parser.c:1996](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-1996)

  Источник: [parser.c:1989](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L1989) · [parserInternals.h:308](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L308)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_0cfcf022a81ed8e2).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCtxtPushInput`](../../docs/core_catalog/bindings/document.lm2#L114307)

  Помещает новый ввод parser поверх входного stack.

  **Результат:** -1 в случае ошибки, index в stack в противном случае

  **Форма вызова [`xmlCtxtPushInput`](../../docs/core_catalog/bindings/document.lm2#L114307):**

  ```lm2
  document\xml\libxml2\xmlCtxtPushInput(input_ctxt input_input)
  ```

  **Реализация C:** [parser.c:1928](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-1928)

  Источник: [parser.c:1920](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L1920) · [parserInternals.h:305](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L305)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_1723f9dc7448adf7).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCtxtReadDoc`](../../docs/core_catalog/bindings/document.lm2#L113948)

  Разберите документ XML в memory и постройте дерево.

  **Результат:** Полученное дерево документа.

  **Форма вызова [`xmlCtxtReadDoc`](../../docs/core_catalog/bindings/document.lm2#L113948):**

  ```lm2
  document\xml\libxml2\xmlCtxtReadDoc(input_ctxt input_cur input_URL input_encoding input_options)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  `URL` используется в качестве основы для разрешения внешних объектов и для отчетов об ошибках.

  </details>

  **Реализация C:** [parser.c:13602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-13602)

  Источник: [parser.c:13588](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L13588) · [parser.h:2019](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L2019)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_2ebaad8662ce443c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCtxtReadFd`](../../docs/core_catalog/bindings/document.lm2#L113833)

  Разберите документ XML по file descriptor и постройте дерево.

  **Результат:** Полученное дерево документа.

  **Форма вызова [`xmlCtxtReadFd`](../../docs/core_catalog/bindings/document.lm2#L113833):**

  ```lm2
  document\xml\libxml2\xmlCtxtReadFd(input_ctxt input_fd input_URL input_encoding input_options)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  обратите внимание, что file descriptor не будет закрыт при освобождении или сбросе context.

  `URL` используется в качестве основы для разрешения внешних объектов и для отчетов об ошибках.

  </details>

  **Реализация C:** [parser.c:13702](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-13702)

  Источник: [parser.c:13685](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L13685) · [parser.h:2037](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L2037)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_478082334d440701).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCtxtReadFile`](../../docs/core_catalog/bindings/document.lm2#L113686)

  Анализируйте файл XML из файловой системы или глобального loader ресурсов, определяемого пользователем.

  **Результат:** Полученное дерево документа.

  **Форма вызова [`xmlCtxtReadFile`](../../docs/core_catalog/bindings/document.lm2#L113686):**

  ```lm2
  document\xml\libxml2\xmlCtxtReadFile(input_ctxt input_filename input_encoding input_options)
  ```

  **Реализация C:** [parser.c:13632](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-13632)

  Источник: [parser.c:13621](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L13621) · [parser.h:2025](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L2025)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_49cbd5f98bbe2dfc).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCtxtReadIO`](../../docs/core_catalog/bindings/document.lm2#L114478)

  Разберите документ XML на основе function ввода-вывода, исходного кода и постройте дерево. При этом повторно используется существующий context parser `ctxt`.

  **Результат:** Полученное дерево документа.

  **Форма вызова [`xmlCtxtReadIO`](../../docs/core_catalog/bindings/document.lm2#L114478):**

  ```lm2
  document\xml\libxml2\xmlCtxtReadIO(input_ctxt input_ioread input_ioclose input_ioctx input_URL input_encoding input_options)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  `URL` используется в качестве основы для разрешения внешних объектов и для отчетов об ошибках.

  </details>

  **Реализация C:** [parser.c:13737](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-13737)

  Источник: [parser.c:13720](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L13720) · [parser.h:2043](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L2043)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_7464a7b7edbdd858).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCtxtReadMemory`](../../docs/core_catalog/bindings/document.lm2#L113728)

  Разобрать XML-документ из memory и построить дерево. input buffer не должен содержать null terminator.

  **Результат:** Полученное дерево документа.

  **Форма вызова [`xmlCtxtReadMemory`](../../docs/core_catalog/bindings/document.lm2#L113728):**

  ```lm2
  document\xml\libxml2\xmlCtxtReadMemory(input_ctxt input_buffer input_size input_URL input_encoding input_options)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  `URL` используется в качестве основы для разрешения внешних объектов и для отчетов об ошибках.

  </details>

  **Реализация C:** [parser.c:13666](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-13666)

  Источник: [parser.c:13650](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L13650) · [parser.h:2030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L2030)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_c7aab4296c07f3be).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCtxtReset`](../../docs/core_catalog/bindings/document.lm2#L119601)

  Сбросить context parser

  **Форма вызова [`xmlCtxtReset`](../../docs/core_catalog/bindings/document.lm2#L119601):**

  ```lm2
  document\xml\libxml2\xmlCtxtReset(input_ctxt)
  ```

  **Реализация C:** [parser.c:13035](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-13035)

  Источник: [parser.c:13029](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L13029) · [parser.h:1891](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1891)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_06c7e440dd579d4e).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCtxtResetLastError`](../../docs/core_catalog/bindings/document.lm2#L117475)

  Сбросить последнюю ошибку синтаксического анализатора до успеха. Это не меняет статуса правильности.

  **Форма вызова [`xmlCtxtResetLastError`](../../docs/core_catalog/bindings/document.lm2#L117475):**

  ```lm2
  document\xml\libxml2\xmlCtxtResetLastError(input_ctx)
  ```

  **Реализация C:** [parserInternals.c:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-159)

  Источник: [parserInternals.c:152](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parserInternals.c#L152) · [xmlerror.h:1055](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlerror.h#L1055)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_54b21f5b25ebb2f9).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCtxtResetPush`](../../docs/core_catalog/bindings/document.lm2#L113706)

  Сброс context push-parser

  **Результат:** 0 в случае успеха и 1 в случае ошибки.

  **Форма вызова [`xmlCtxtResetPush`](../../docs/core_catalog/bindings/document.lm2#L113706):**

  ```lm2
  document\xml\libxml2\xmlCtxtResetPush(input_ctxt input_chunk input_size input_filename input_encoding)
  ```

  **Реализация C:** [parser.c:13142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-13142)

  Источник: [parser.c:13131](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L13131) · [parser.h:1893](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1893)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_2d45873fb3b68933).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCtxtSetCharEncConvImpl`](../../docs/core_catalog/bindings/document.lm2#L114439)

  Устанавливает специальную реализацию для преобразования между кодировками символов.

  **Форма вызова [`xmlCtxtSetCharEncConvImpl`](../../docs/core_catalog/bindings/document.lm2#L114439):**

  ```lm2
  document\xml\libxml2\xmlCtxtSetCharEncConvImpl(input_ctxt input_impl input_vctxt)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это обходит устаревшие функции, такие как глобальные обработчики кодирования или псевдонимы кодирования.

  с: 2.14.0

  </details>

  **Реализация C:** [parserInternals.c:1158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-1158)

  Источник: [parserInternals.c:1145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parserInternals.c#L1145) · [parser.h:1977](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1977)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_758a2cd4807d45e0).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCtxtSetDict`](../../docs/core_catalog/bindings/document.lm2#L114222)

  Установите словарь. Это следует делать только сразу после создания context parser.

  **Форма вызова [`xmlCtxtSetDict`](../../docs/core_catalog/bindings/document.lm2#L114222):**

  ```lm2
  document\xml\libxml2\xmlCtxtSetDict(input_ctxt input_arg2)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  с: 2.14.0

  </details>

  **Реализация C:** [parserInternals.c:3154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-3154)

  Источник: [parserInternals.c:3144](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parserInternals.c#L3144) · [parser.h:1919](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1919)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_bdbb1d41447154f7).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCtxtSetErrorHandler`](../../docs/core_catalog/bindings/document.lm2#L114507)

  Зарегистрируйте callback, которая будет вызываться при ошибках и предупреждениях. Если обработчик — NULL, обработчик ошибок будет деактивирован.

  **Форма вызова [`xmlCtxtSetErrorHandler`](../../docs/core_catalog/bindings/document.lm2#L114507):**

  ```lm2
  document\xml\libxml2\xmlCtxtSetErrorHandler(input_ctxt input_handler input_data)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если вы хотите отключить вывод ошибок синтаксического анализатора в стандартный поток ошибок, используйте xmlParserOption XML_PARSE_NOERROR.

  . Это рекомендуемый способ сбора ошибок из синтаксического анализатора, который имеет приоритет над всеми другими механизмами отчетов об ошибках.
  Это (в порядке старшинства):

  - структурированный обработчик для каждого context (#xmlCtxtSetErrorHandler)
  - структурированный по context "serror" SAX handler
  - глобальный структурированный обработчик (#xmlSetStructuredErrorFunc)
  - универсальные обработчики "error" и "warning" SAX  для каждого context.
  - глобальный универсальный обработчик (#xmlSetGenericErrorFunc)
  - распечатать в stderr

  с: 2.13.0

  </details>

  **Реализация C:** [parserInternals.c:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-120)

  Источник: [parserInternals.c:96](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parserInternals.c#L96) · [parser.h:1969](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1969)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_d68fb219518e15ee).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCtxtSetMaxAmplification`](../../docs/core_catalog/bindings/document.lm2#L114425)

  Чтобы защититься от экспоненциального расширения объекта ("billion laughs"), размер сериализованного вывода (примерно) ограничивается размером ввода, умноженным на этот коэффициент. Значение по умолчанию — 5.

  **Форма вызова [`xmlCtxtSetMaxAmplification`](../../docs/core_catalog/bindings/document.lm2#L114425):**

  ```lm2
  document\xml\libxml2\xmlCtxtSetMaxAmplification(input_ctxt input_maxAmpl)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  При работе с документами, в которых интенсивно используется расширение сущности, может возникнуть необходимость увеличить значение. По соображениям безопасности это следует учитывать только при обработке доверенных входных данных.

  </details>

  **Реализация C:** [parser.c:13343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-13343)

  Источник: [parser.c:13330](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L13330) · [parser.h:1981](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1981)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_a75e4ad7a07c8844).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCtxtSetOptions`](../../docs/core_catalog/bindings/document.lm2#L113805)

  Применяет параметры к context синтаксического анализатора. Неустановленные параметры удаляются.

  **Результат:** 0 в случае успеха, набор неизвестных или нереализованных опций в случае ошибки.

  **Форма вызова [`xmlCtxtSetOptions`](../../docs/core_catalog/bindings/document.lm2#L113805):**

  ```lm2
  document\xml\libxml2\xmlCtxtSetOptions(input_ctxt input_options)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  поскольку: 2.13.0

  В более старых версиях вы можете использовать #xmlCtxtUseOptions.

  </details>

  **Реализация C:** [parser.c:13252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-13252)

  Источник: [parser.c:13238](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L13238) · [parser.h:1901](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1901)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_6be2e96d14fc783c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCtxtSetPrivate`](../../docs/core_catalog/bindings/document.lm2#L113898)

  Установите данные частного приложения.

  **Форма вызова [`xmlCtxtSetPrivate`](../../docs/core_catalog/bindings/document.lm2#L113898):**

  ```lm2
  document\xml\libxml2\xmlCtxtSetPrivate(input_ctxt input_priv)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  с: 2.14.0

  </details>

  **Реализация C:** [parserInternals.c:3093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-3093)

  Источник: [parserInternals.c:3084](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parserInternals.c#L3084) · [parser.h:1909](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1909)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_74d277b7a3ca2acd).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCtxtSetResourceLoader`](../../docs/core_catalog/bindings/document.lm2#L114492)

  Устанавливает пользовательский callback для загрузки документов, DTD или внешних объектов.

  **Форма вызова [`xmlCtxtSetResourceLoader`](../../docs/core_catalog/bindings/document.lm2#L114492):**

  ```lm2
  document\xml\libxml2\xmlCtxtSetResourceLoader(input_ctxt input_loader input_vctxt)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если `vctxt` равен NULL, будет передан context анализатора.

  с: 2.14.0

  </details>

  **Реализация C:** [parserInternals.c:2644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-2644)

  Источник: [parserInternals.c:2632](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parserInternals.c#L2632) · [parser.h:1973](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1973)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_175fc8ff2c72e261).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCtxtSetSaxHandler`](../../docs/core_catalog/bindings/document.lm2#L114085)

  Установите для структуры обработчика SAX копию `sax`.

  **Результат:** 0 в случае успеха или -1, если argument недопустимы или memory allocation не удалось.

  **Форма вызова [`xmlCtxtSetSaxHandler`](../../docs/core_catalog/bindings/document.lm2#L114085):**

  ```lm2
  document\xml\libxml2\xmlCtxtSetSaxHandler(input_ctxt input_sax)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  с: 2.14.0

  </details>

  **Реализация C:** [parserInternals.c:3191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-3191)

  Источник: [parserInternals.c:3180](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parserInternals.c#L3180) · [parser.h:1924](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1924)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_adde7f2dc3248436).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: SAX](https://ru.wikipedia.org/wiki/SAX) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCtxtUseOptions`](../../docs/core_catalog/bindings/document.lm2#L113813)

  Применяет параметры к context синтаксического анализатора. Следующие параметры никогда не сбрасываются и могут быть только включены:

  **Результат:** 0 в случае успеха, набор неизвестных или нереализованных опций в случае ошибки.

  **Форма вызова [`xmlCtxtUseOptions`](../../docs/core_catalog/bindings/document.lm2#L113813):**

  ```lm2
  document\xml\libxml2\xmlCtxtUseOptions(input_ctxt input_options)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  - XML_PARSE_NOERROR
  - XML_PARSE_NOWARNING
  - XML_PARSE_NONET
  - XML_PARSE_NSCLEAN
  - XML_PARSE_NOCDATA
  - XML_PARSE_COMPACT
  - XML_PARSE_OLD10
  - XML_PARSE_HUGE
  - XML_PARSE_OLDSAX
  - XML_PARSE_IGNORE_ENC
  - XML_PARSE_BIG_LINES

  устарел: используйте #xmlCtxtSetOptions.

  </details>

  **Реализация C:** [parser.c:13303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-13303)

  Источник: [parser.c:13279](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L13279) · [parser.h:1904](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1904)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_16f0e945c2a0db54).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlFreeParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L119607)

  Освободите всю memory, используемую context анализатора. Однако проанализированный документ в ctxt->myDoc не освобождается.

  **Форма вызова [`xmlFreeParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L119607):**

  ```lm2
  document\xml\libxml2\xmlFreeParserCtxt(input_ctxt)
  ```

  **Реализация C:** [parserInternals.c:2946](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-2946)

  Источник: [parserInternals.c:2938](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parserInternals.c#L2938) · [parser.h:1603](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1603)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_5b0080da7067e19d).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlFreeParserInputBuffer`](../../docs/core_catalog/bindings/document.lm2#L119662)

  Освободите memory, используемую буферизованным вводом анализатора.

  **Форма вызова [`xmlFreeParserInputBuffer`](../../docs/core_catalog/bindings/document.lm2#L119662):**

  ```lm2
  document\xml\libxml2\xmlFreeParserInputBuffer(input_in)
  ```

  **Реализация C:** [xmlIO.c:1411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=ru#line-1411)

  Источник: [xmlIO.c:1405](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlIO.c#L1405) · [xmlIO.h:235](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlIO.h#L235)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_d9f8f8272aa7b02e).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlInitGlobals`](../../docs/core_catalog/bindings/document.lm2#L117024)

  **Форма вызова [`xmlInitGlobals`](../../docs/core_catalog/bindings/document.lm2#L117024):**

  ```lm2
  document\xml\libxml2\xmlInitGlobals()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарел: псевдоним #xmlInitParser.

  </details>

  **Реализация C:** [globals.c:350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fglobals.c&lang=ru#line-350)

  Источник: [globals.c:347](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/globals.c#L347) · [parser.h:1385](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1385)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_f43fea9cd3c6ae31).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlInitNodeInfoSeq`](../../docs/core_catalog/bindings/document.lm2#L119679)

  Инициализировать (установить в исходное состояние) последовательность информации об узле

  **Форма вызова [`xmlInitNodeInfoSeq`](../../docs/core_catalog/bindings/document.lm2#L119679):**

  ```lm2
  document\xml\libxml2\xmlInitNodeInfoSeq(input_seq)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарело: не использовать.

  </details>

  **Реализация C:** [parserInternals.c:3539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-3539)

  Источник: [parserInternals.c:3531](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parserInternals.c#L3531) · [parser.h:1657](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1657)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_dd24c7a025727aa7).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlInitParser`](../../docs/core_catalog/bindings/document.lm2#L117262)

  Инициализация/Очистка

  **Форма вызова [`xmlInitParser`](../../docs/core_catalog/bindings/document.lm2#L117262):**

  ```lm2
  document\xml\libxml2\xmlInitParser()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  function инициализации parser XML.

  В более старых версиях рекомендуется вызывать эту function один раз из main thread перед использованием библиотеки в многопоточных программах.

  Начиная с 2.14.0,  нет различия между thread. Нет необходимости вызывать эту function.

  </details>

  **Реализация C:** [threads.c:404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fthreads.c&lang=ru#line-404)

  Источник: [threads.c:393](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/threads.c#L393) · [parser.h:1376](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1376)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_3beece5f01d404ee).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlInitParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L119356)

  Инициализировать context parser

  **Результат:** 0 в случае успеха и -1 в случае ошибки.

  **Форма вызова [`xmlInitParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L119356):**

  ```lm2
  document\xml\libxml2\xmlInitParserCtxt(input_ctxt)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарела: внутренняя function, которая в будущей версии станет частной.

  </details>

  **Реализация C:** [parserInternals.c:2933](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-2933)

  Источник: [parserInternals.c:2922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parserInternals.c#L2922) · [parser.h:1598](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1598)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_c17c453176d76ac7).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlInitThreads`](../../docs/core_catalog/bindings/document.lm2#L117030)

  API всей библиотеки.

  **Форма вызова [`xmlInitThreads`](../../docs/core_catalog/bindings/document.lm2#L117030):**

  ```lm2
  document\xml\libxml2\xmlInitThreads()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарел: псевдоним #xmlInitParser.

  </details>

  **Реализация C:** [threads.c:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fthreads.c&lang=ru#line-313)

  Источник: [threads.c:309](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/threads.c#L309) · [threads.h:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/threads.h#L52)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_23330fa059ce8c0e).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNewParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L117199)

  Работа с context parser.

  **Результат:** xmlParserCtxt или NULL.

  **Форма вызова [`xmlNewParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L117199):**

  ```lm2
  document\xml\libxml2\xmlNewParserCtxt()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Выделить и инициализировать новый context parser.

  </details>

  **Реализация C:** [parserInternals.c:3032](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-3032)

  Источник: [parserInternals.c:3025](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parserInternals.c#L3025) · [parser.h:1589](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1589)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_ed3204719edbb5d0).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNewSAXParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L110544)

  Выделите и инициализируйте новый context анализатора SAX. Если userData равен NULL, context анализатора будет передан как пользовательские данные.

  **Результат:** xmlParserCtxt или NULL, если memory allocation не удалось.

  **Форма вызова [`xmlNewSAXParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L110544):**

  ```lm2
  document\xml\libxml2\xmlNewSAXParserCtxt(input_sax input_userData)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  поскольку: 2.11.0

  Если вы хотите поддерживать более старые версии, лучше всего вызвать #xmlNewParserCtxt и установить ctxt->sax с присвоением структуры.

  </details>

  **Реализация C:** [parserInternals.c:3053](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-3053)

  Источник: [parserInternals.c:3037](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parserInternals.c#L3037) · [parser.h:1595](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1595)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_a77459f22857fce7).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: SAX](https://ru.wikipedia.org/wiki/SAX) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParserInputBufferCreateFd`](../../docs/core_catalog/bindings/document.lm2#L109112)

  Создайте буферизованный вход синтаксического анализатора для прогрессивного анализа входных данных из file descriptor.

  **Результат:** новый вход parser или NULL

  **Форма вызова [`xmlParserInputBufferCreateFd`](../../docs/core_catalog/bindings/document.lm2#L109112):**

  ```lm2
  document\xml\libxml2\xmlParserInputBufferCreateFd(input_fd input_enc)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарел: используйте #xmlNewInputFromFd.

  argument кодирования устарел и должен иметь значение XML_CHAR_ENCODING_NONE. Кодировку можно изменить с помощью
  #xmlSwitchEncoding или #xmlSwitchEncodingName позже.

  </details>

  **Реализация C:** [xmlIO.c:1871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=ru#line-1871)

  Источник: [xmlIO.c:1856](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlIO.c#L1856) · [xmlIO.h:208](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlIO.h#L208)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_7ce094dd649808e5).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParserInputBufferCreateFile`](../../docs/core_catalog/bindings/document.lm2#L109361)

  Создайте буферизованный ввод синтаксического анализатора для прогрессивного анализа FILE * буферизованного ввода-вывода C.

  **Результат:** новый вход parser или NULL

  **Форма вызова [`xmlParserInputBufferCreateFile`](../../docs/core_catalog/bindings/document.lm2#L109361):**

  ```lm2
  document\xml\libxml2\xmlParserInputBufferCreateFile(input_file input_enc)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарело: не использовать.

  argument кодировки устарел и должен иметь значение XML_CHAR_ENCODING_NONE. Кодировку можно изменить с помощью
  #xmlSwitchEncoding или #xmlSwitchEncodingName позже.

  </details>

  **Реализация C:** [xmlIO.c:1751](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=ru#line-1751)

  Источник: [xmlIO.c:1736](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlIO.c#L1736) · [xmlIO.h:205](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlIO.h#L205)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_17c3038d03c1ae06).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParserInputBufferCreateFilename`](../../docs/core_catalog/bindings/document.lm2#L108922)

  Создание буферизованных входных данных синтаксического анализатора для прогрессивного анализа файла. Автоматическая поддержка сжатых документов ZLIB/Compress предоставляется по умолчанию, если они обнаружены во время компиляции. Выполните проверку кодировки, если enc == XML_CHAR_ENCODING_NONE

  **Результат:** новый вход parser или NULL

  **Форма вызова [`xmlParserInputBufferCreateFilename`](../../docs/core_catalog/bindings/document.lm2#L108922):**

  ```lm2
  document\xml\libxml2\xmlParserInputBufferCreateFilename(input_URI input_enc)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Позволяет переопределить фактическую function с помощью
  #xmlParserInputBufferCreateFilenameDefault.

  устарел: используйте #xmlNewInputFromUrl.

  </details>

  **Реализация C:** [xmlIO.c:1595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=ru#line-1595)

  Источник: [xmlIO.c:1579](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlIO.c#L1579) · [xmlIO.h:201](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlIO.h#L201)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_f6e2fb028737d565).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParserInputBufferCreateFilenameDefault`](../../docs/core_catalog/bindings/document.lm2#L121486)

  Регистрирует callback для обработки входного файла URI.

  **Результат:** старое значение function регистрации

  **Форма вызова [`xmlParserInputBufferCreateFilenameDefault`](../../docs/core_catalog/bindings/document.lm2#L121486):**

  ```lm2
  document\xml\libxml2\xmlParserInputBufferCreateFilenameDefault(input_func)
  ```

  <a id="worked-capi_029187799f4659ad"></a>
  **Пример на LMX · `xmlParserInputBufferCreateFilenameDefault`**

  Соберём входные данные для `xmlParserInputBufferCreateFilenameDefault` в одном описании метода.

  ```lm2
  ReadXmlParserInputBufferCreateFilenameDefault:
      document\xml\libxml2\xmlParserInputBufferCreateFilenameFunc: func
      return: document\xml\libxml2\xmlParserInputBufferCreateFilenameFunc
      run:
          return: document\xml\libxml2\xmlParserInputBufferCreateFilenameDefault(func)
  ```

  При вызове `run` получим значение типа `xmlParserInputBufferCreateFilenameFunc`. Его можно передать следующему методу с таким же типом входа.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарело: используйте #xmlCtxtSetResourceLoader или аналогичные function.

  </details>

  **Реализация C:** [xmlIO.c:2174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=ru#line-2174)

  Источник: [xmlIO.c:2165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlIO.c#L2165) · [xmlIO.h:383](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlIO.h#L383)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_029187799f4659ad).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParserInputBufferCreateIO`](../../docs/core_catalog/bindings/document.lm2#L116867)

  Создайте буферизованный ввод синтаксического анализатора для прогрессивного анализа ввода от обработчика ввода-вывода.

  **Результат:** новый вход parser или NULL

  **Форма вызова [`xmlParserInputBufferCreateIO`](../../docs/core_catalog/bindings/document.lm2#L116867):**

  ```lm2
  document\xml\libxml2\xmlParserInputBufferCreateIO(input_ioread input_ioclose input_ioctx input_enc)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарел: используйте #xmlNewInputFromIO.

  argument кодирования устарел и должен иметь значение XML_CHAR_ENCODING_NONE. Кодировку можно изменить с помощью
  #xmlSwitchEncoding или #xmlSwitchEncodingName позже.

  </details>

  **Реализация C:** [xmlIO.c:2115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=ru#line-2115)

  Источник: [xmlIO.c:2098](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlIO.c#L2098) · [xmlIO.h:217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlIO.h#L217)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_255bf2c48dd7641e).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParserInputBufferCreateMem`](../../docs/core_catalog/bindings/document.lm2#L108718)

  Создайте input buffer анализатора для анализа из области memory.

  **Результат:** новый вход parser или NULL в случае ошибки.

  **Форма вызова [`xmlParserInputBufferCreateMem`](../../docs/core_catalog/bindings/document.lm2#L108718):**

  ```lm2
  document\xml\libxml2\xmlParserInputBufferCreateMem(input_mem input_size input_enc)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарел: используйте #xmlNewInputFromMemory.

  Эта function создает копию всего input buffer. Если вы уверены, что содержимое buffer останется действительным до тех пор, пока документ не будет проанализирован, вы можете избежать копирования, используя
  #xmlParserInputBufferCreateStatic.

  argument кодировки устарел и должен иметь значение XML_CHAR_ENCODING_NONE. Кодировку можно изменить с помощью
  #xmlSwitchEncoding или #xmlSwitchEncodingName позже.

  </details>

  **Реализация C:** [xmlIO.c:1997](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=ru#line-1997)

  Источник: [xmlIO.c:1977](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlIO.c#L1977) · [xmlIO.h:211](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlIO.h#L211)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_c326af8f7db16ae3).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParserInputBufferCreateStatic`](../../docs/core_catalog/bindings/document.lm2#L108727)

  Создайте input buffer анализатора для анализа из области memory.

  **Результат:** новый вход parser или NULL в случае ошибки.

  **Форма вызова [`xmlParserInputBufferCreateStatic`](../../docs/core_catalog/bindings/document.lm2#L108727):**

  ```lm2
  document\xml\libxml2\xmlParserInputBufferCreateStatic(input_mem input_size input_enc)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарел: используйте #xmlNewInputFromMemory.

  Эта function предполагает, что содержимое input buffer остается действительным до тех пор, пока документ не будет проанализирован. В противном случае используйте #xmlParserInputBufferCreateMem.

  argument кодировки устарел и должен иметь значение XML_CHAR_ENCODING_NONE. Кодировку можно изменить с помощью
  #xmlSwitchEncoding или #xmlSwitchEncodingName позже.

  </details>

  **Реализация C:** [xmlIO.c:2023](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=ru#line-2023)

  Источник: [xmlIO.c:2004](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlIO.c#L2004) · [xmlIO.h:214](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlIO.h#L214)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_91011754c7adca40).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParserInputBufferGrow`](../../docs/core_catalog/bindings/document.lm2#L114536)

  Увеличение содержимого input buffer, старые данные сохраняются. Эта процедура обрабатывает перекодирование I18N во внутренний UTF-8 . Эта процедура используется при работе анализатора в обычном (вытягивающем) режиме.

  **Результат:** количество символов, прочитанных и сохраненных в buffer, или -1 в случае ошибки.

  **Форма вызова [`xmlParserInputBufferGrow`](../../docs/core_catalog/bindings/document.lm2#L114536):**

  ```lm2
  document\xml\libxml2\xmlParserInputBufferGrow(input_in input_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  </details>

  **Реализация C:** [xmlIO.c:2290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=ru#line-2290)

  Источник: [xmlIO.c:2277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlIO.c#L2277) · [xmlIO.h:227](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlIO.h#L227)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_8ac8f86d4b9abbfb).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParserInputBufferPush`](../../docs/core_catalog/bindings/document.lm2#L114561)

  Поместить содержимое массива во input buffer. Эта процедура обрабатывает перекодирование I18N во внутренний UTF-8 . Это используется при работе анализатора в прогрессивном (push) режиме.

  **Результат:** количество символов, прочитанных и сохраненных в buffer, или -1 в случае ошибки.

  **Форма вызова [`xmlParserInputBufferPush`](../../docs/core_catalog/bindings/document.lm2#L114561):**

  ```lm2
  document\xml\libxml2\xmlParserInputBufferPush(input_in input_len input_buf)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  </details>

  **Реализация C:** [xmlIO.c:2222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=ru#line-2222)

  Источник: [xmlIO.c:2208](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlIO.c#L2208) · [xmlIO.h:231](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlIO.h#L231)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_773fe6fafe523cc9).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParserInputBufferRead`](../../docs/core_catalog/bindings/document.lm2#L114544)

  То же, что #xmlParserInputBufferGrow.

  **Результат:** количество символов, прочитанных и сохраненных в buffer, или -1 в случае ошибки.

  **Форма вызова [`xmlParserInputBufferRead`](../../docs/core_catalog/bindings/document.lm2#L114544):**

  ```lm2
  document\xml\libxml2\xmlParserInputBufferRead(input_in input_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  </details>

  **Реализация C:** [xmlIO.c:2377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=ru#line-2377)

  Источник: [xmlIO.c:2366](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlIO.c#L2366) · [xmlIO.h:223](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlIO.h#L223)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_2a23be77ad9709db).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParserInputGrow`](../../docs/core_catalog/bindings/document.lm2#L114588)

  Эта function увеличивает входные данные для анализатора. Он пытается сохранить pointer на input buffer и сохранить уже прочитанные данные.

  **Результат:** прочитанная сумма char или -1 в случае ошибки, 0 указывает конец этой сущности

  **Форма вызова [`xmlParserInputGrow`](../../docs/core_catalog/bindings/document.lm2#L114588):**

  ```lm2
  document\xml\libxml2\xmlParserInputGrow(input_in input_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарело: не использовать.

  </details>

  **Реализация C:** [parserInternals.c:710](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-710)

  Источник: [parserInternals.c:698](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parserInternals.c#L698) · [parser.h:1398](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1398)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_d91fccfdbad40026).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParserInputRead`](../../docs/core_catalog/bindings/document.lm2#L114574)

  function ввода

  **Форма вызова [`xmlParserInputRead`](../../docs/core_catalog/bindings/document.lm2#L114574):**

  ```lm2
  document\xml\libxml2\xmlParserInputRead(input_in input_len)
  ```

  **Реализация C:** [parserInternals.c:605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-605)

  Источник: [parser.h:1390](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1390) · [parser.h:1395](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1395)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_249ee86a49156b47).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParserInputShrink`](../../docs/core_catalog/bindings/document.lm2#L119643)

  Эта function удаляет использованные входные данные для синтаксического анализатора.

  **Форма вызова [`xmlParserInputShrink`](../../docs/core_catalog/bindings/document.lm2#L119643):**

  ```lm2
  document\xml\libxml2\xmlParserInputShrink(input_in)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарело: не использовать.

  </details>

  **Реализация C:** [parserInternals.c:779](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-779)

  Источник: [parserInternals.c:771](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parserInternals.c#L771) · [parserInternals.h:539](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L539)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_328781b95db59142).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlThrDefParserInputBufferCreateFilenameDefault`](../../docs/core_catalog/bindings/document.lm2#L121497)

  Установите значение по умолчанию для каждого thread.

  **Результат:** старое значение

  **Форма вызова [`xmlThrDefParserInputBufferCreateFilenameDefault`](../../docs/core_catalog/bindings/document.lm2#L121497):**

  ```lm2
  document\xml\libxml2\xmlThrDefParserInputBufferCreateFilenameDefault(input_func)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарело: вызовите #xmlParserInputBufferCreateFilenameDefault в каждом thread.

  </details>

  **Реализация C:** [globals.c:1117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fglobals.c&lang=ru#line-1117)

  Источник: [globals.c:1107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/globals.c#L1107) · [xmlIO.h:394](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlIO.h#L394)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_48a7c81387b4c0ad).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

### Разбор целого источника и порций

| Аргументы | Назначение и использование |
| --- | --- |
| `ctxt`, `doc`, `cur`, `parser` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `URL`, `encoding`, `options`, `size`, `buffer`, `filename`, `fd`, `chunk` | Файл/URI, дескриптор или порция исходных байтов с длиной. Encoding задаёт кодировку, options — режим разбора; terminate завершает push-поток. |
| `sax`, `user_data`, `ioread`, `ioclose`, `ioctx` | SAX и I/O-обработчики с пользовательским состоянием. Err/warn/serror получают диагностику; ioread/ioclose обслуживают открытый источник. |

- [`document\xml\xml_parse_file`](../../docs/core_catalog/bindings/document.lm2#L107307)

  Разобрать файл, создав xml_doc

  **Результат:** Любые ошибки, обнаруженные при разборе.

  **Форма вызова [`apr_xml_parse_file`](../../docs/core_catalog/bindings/document.lm2#L107307):**

  ```lm2
  document\xml\apr_util\xml_parse_file(input_p input_parser input_ppdoc input_xmlfd input_buffer_length)
  ```

  **Реализация C:** [apr_xml.c:534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fxml%2Fapr_xml.c&lang=ru#line-534)

  Источник: [apr_xml.h:217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xml.h#L217) · [apr_xml.h:227](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xml.h#L227)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_36e7bcad6e0d9fe8).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`document\xml\xmlParseBalancedChunkMemory`](../../docs/core_catalog/bindings/document.lm2#L112363)

  Разобрать хорошо сбалансированный фрагмент документа XML, вызываемый анализатором. Допустимая последовательность для хорошо сбалансированного фрагмента — это та, которая определяется созданием контента в грамматике XML:

  **Результат:** 0, если чанк хорошо сбалансирован, -1 в случае проблемы с аргументами и error code синтаксического анализатора в противном случае.

  **Форма вызова [`xmlParseBalancedChunkMemory`](../../docs/core_catalog/bindings/document.lm2#L112363):**

  ```lm2
  document\xml\libxml2\xmlParseBalancedChunkMemory(input_doc input_sax input_user_data input_depth input_string input_lst)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  [43] содержимое ::= (элемент | CharData | Ссылка | CDSect | PI |
  Комментарий)*

  Эта function использует устаревшие глобальные переменные для установки параметров синтаксического анализатора, которые по умолчанию равны XML_PARSE_NODICT.

  </details>

  **Реализация C:** [parser.c:12019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-12019)

  Источник: [parser.c:11996](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L11996) · [parser.h:1551](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1551)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_f8d6ee9c04d019c9).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParseBalancedChunkMemoryRecover`](../../docs/core_catalog/bindings/document.lm2#L112387)

  Разобрать хорошо сбалансированный фрагмент документа XML.

  **Результат:** 0, если чанк хорошо сбалансирован, или error code синтаксического анализатора в противном случае.

  **Форма вызова [`xmlParseBalancedChunkMemoryRecover`](../../docs/core_catalog/bindings/document.lm2#L112387):**

  ```lm2
  document\xml\libxml2\xmlParseBalancedChunkMemoryRecover(input_doc input_sax input_user_data input_depth input_string input_lst input_recover)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Разрешенная последовательность для хорошо сбалансированного блока — это та, которая определяется созданием контента в грамматике XML:

  [43] содержимое ::= (элемент | CharData | Ссылка | CDSect | PI |
  Комментарий)*

  Если для параметра восстановления установлено значение 1, список узлов не будет пустым, даже если анализируемый фрагмент не очень хорошо сбалансирован, при условии, что анализ в некоторой степени удался.

  Эта function использует устаревшие глобальные переменные для установки параметров синтаксического анализатора, которые по умолчанию равны XML_PARSE_NODICT.

  </details>

  **Реализация C:** [parser.c:12271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-12271)

  Источник: [parser.c:12244](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L12244) · [parser.h:1566](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1566)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_ceb9c5952b34456c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParseChunk`](../../docs/core_catalog/bindings/document.lm2#L113746)

  Разобрать фрагмент memory в режиме push-parser.

  **Результат:** код xmlParserErrors (0 в случае успеха).

  **Форма вызова [`xmlParseChunk`](../../docs/core_catalog/bindings/document.lm2#L113746):**

  ```lm2
  document\xml\libxml2\xmlParseChunk(input_ctxt input_chunk input_size input_terminate)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Предполагается, что context синтаксического анализатора был инициализирован с помощью
  #xmlCreatePushParserCtxt.

  Последний чанк, который часто бывает пустым, должен быть помечен flag `terminate`. При использовании callback SAX по умолчанию результирующий документ будет доступен в ctxt->myDoc. Этот pointer не будет освобожден при вызове #xmlFreeParserCtxt и должен быть освобожден вызывающей стороной. Если документ имеет неправильный формат, он все равно будет возвращен в ctxt->myDoc.

  В виде исключения #xmlCtxtResetPush освободит документ в ctxt->myDoc. Поэтому после извлечения документа для ctxt->myDoc должно быть установлено значение NULL.

  Поскольку 2.14.0, #xmlCtxtGetDocument можно использовать для получения результирующего документа.

  </details>

  **Реализация C:** [parser.c:11274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-11274)

  Источник: [parser.c:11247](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L11247) · [parser.h:1625](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1625)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_22319693fbff3cb5).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParseDoc`](../../docs/core_catalog/bindings/document.lm2#L117675)

  Базовые интерфейсы синтаксического анализа

  **Результат:** Полученное дерево документа.

  **Форма вызова [`xmlParseDoc`](../../docs/core_catalog/bindings/document.lm2#L117675):**

  ```lm2
  document\xml\libxml2\xmlParseDoc(input_cur)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Разберите документ XML в memory и постройте дерево.

  Эта function использует устаревшие глобальные переменные для установки параметров синтаксического анализатора, которые по умолчанию равны XML_PARSE_NODICT.

  устарел: используйте #xmlReadDoc.

  </details>

  **Реализация C:** [parser.c:13018](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-13018)

  Источник: [parser.c:13005](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L13005) · [parser.h:1401](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1401)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_18bc299459598d7a).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParseDocTypeDecl`](../../docs/core_catalog/bindings/document.lm2#L119228)

  Анализ объявления DOCTYPE

  **Форма вызова [`xmlParseDocTypeDecl`](../../docs/core_catalog/bindings/document.lm2#L119228):**

  ```lm2
  document\xml\libxml2\xmlParseDocTypeDecl(input_ctxt)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  [28] doctypedecl ::= '<!DOCTYPE' S Name (S ExternalID)? S?
  ('[' (markupdecl | PEReference | S)* ']' S?)? '>'

  [ VC: type корневого элемента ] Имя в объявлении type документа должно соответствовать type элемента корневого элемента.

  </details>

  **Реализация C:** [parser.c:7971](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-7971)

  Источник: [parser.c:7955](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L7955) · [parserInternals.h:434](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L434)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_3f6addf2fab354d6).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParseDocument`](../../docs/core_catalog/bindings/document.lm2#L119363)

  Менее распространенные процедуры и интерфейсы SAX.

  **Результат:** 0, -1  в случае ошибки.

  **Форма вызова [`xmlParseDocument`](../../docs/core_catalog/bindings/document.lm2#L119363):**

  ```lm2
  document\xml\libxml2\xmlParseDocument(input_ctxt)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Разберите документ XML и вызовите обработчики SAX. Это полезно, если вас интересуют только пользовательские callback SAX. Если вам нужно дерево документов, используйте #xmlCtxtParseDocument.

  </details>

  **Реализация C:** [parser.c:10418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-10418)

  Источник: [parser.c:10408](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L10408) · [parser.h:1465](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1465)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_288d421a26e79d05).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParseFile`](../../docs/core_catalog/bindings/document.lm2#L107958)

  Разберите файл XML и постройте дерево. Автоматическая поддержка сжатых документов ZLIB/Compress предоставляется по умолчанию, если они обнаружены во время компиляции.

  **Результат:** результирующее дерево документа, если файл был правильно сформирован, в противном случае NULL.

  **Форма вызова [`xmlParseFile`](../../docs/core_catalog/bindings/document.lm2#L107958):**

  ```lm2
  document\xml\libxml2\xmlParseFile(input_filename)
  ```

  <a id="worked-capi_a1d43ad08f523e3c"></a>
  **Пример на LMX · `xmlParseFile`**

  Сохраним адрес, возвращённый `xmlParseFile`, и проверим его перед обращением к данным.

  ```lm2
  @document\xml\libxml2\xmlDoc: address document\xml\libxml2\xmlParseFile(filename)
  int: hasAddress address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function использует устаревшие глобальные переменные для установки параметров синтаксического анализатора, которые по умолчанию равны XML_PARSE_NODICT.

  устарел: используйте #xmlReadFile.

  </details>

  **Реализация C:** [parser.c:12615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-12615)

  Источник: [parser.c:12600](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L12600) · [parser.h:1408](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1408)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_a1d43ad08f523e3c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParseMemory`](../../docs/core_catalog/bindings/document.lm2#L108539)

  Разберите блок memory XML и постройте дерево.

  **Результат:** Полученное дерево документа.

  **Форма вызова [`xmlParseMemory`](../../docs/core_catalog/bindings/document.lm2#L108539):**

  ```lm2
  document\xml\libxml2\xmlParseMemory(input_buffer input_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function использует устаревшие глобальные переменные для установки параметров синтаксического анализатора, которые по умолчанию равны XML_PARSE_NODICT.

  устарел: используйте #xmlReadMemory.

  </details>

  **Реализация C:** [parser.c:12853](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-12853)

  Источник: [parser.c:12840](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L12840) · [parser.h:1410](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1410)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_21d6a658ecffcfbd).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlReadDoc`](../../docs/core_catalog/bindings/document.lm2#L109909)

  Удобная function для анализа документа XML из string с нулевым завершением.

  **Результат:** Полученное дерево документа.

  **Форма вызова [`xmlReadDoc`](../../docs/core_catalog/bindings/document.lm2#L109909):**

  ```lm2
  document\xml\libxml2\xmlReadDoc(input_cur input_URL input_encoding input_options)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Подробнее см. #xmlCtxtReadDoc.

  </details>

  **Реализация C:** [parser.c:13406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-13406)

  Источник: [parser.c:13393](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L13393) · [parser.h:1984](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1984)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_45388286e6f224c8).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlReadFd`](../../docs/core_catalog/bindings/document.lm2#L109021)

  Проанализируйте XML из file descriptor и постройте дерево.

  **Результат:** Полученное дерево документа.

  **Форма вызова [`xmlReadFd`](../../docs/core_catalog/bindings/document.lm2#L109021):**

  ```lm2
  document\xml\libxml2\xmlReadFd(input_fd input_URL input_encoding input_options)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Подробнее см. #xmlCtxtReadFd.

  обратите внимание, что file descriptor не будет закрыт при освобождении или сбросе context.

  </details>

  **Реализация C:** [parser.c:13530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-13530)

  Источник: [parser.c:13515](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L13515) · [parser.h:1999](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1999)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_f47d8fafcd2f5c79).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlReadFile`](../../docs/core_catalog/bindings/document.lm2#L108386)

  Удобная function для анализа файла XML из файловой системы или глобального, определяемого пользователем loader ресурсов.

  **Результат:** Полученное дерево документа.

  **Форма вызова [`xmlReadFile`](../../docs/core_catalog/bindings/document.lm2#L108386):**

  ```lm2
  document\xml\libxml2\xmlReadFile(input_URL input_encoding input_options)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если передано имя файла "-", function будет читать из стандартного ввода.
  Эта function потенциально небезопасна и может быть удалена из более поздних версий.

  Подробнее см. #xmlCtxtReadFile.

  </details>

  **Реализация C:** [parser.c:13445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-13445)

  Источник: [parser.c:13429](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L13429) · [parser.h:1989](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1989)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_55e741b9a069731c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlReadIO`](../../docs/core_catalog/bindings/document.lm2#L116827)

  Разберите документ XML на основе function ввода-вывода и context и постройте дерево.

  **Результат:** Полученное дерево документа.

  **Форма вызова [`xmlReadIO`](../../docs/core_catalog/bindings/document.lm2#L116827):**

  ```lm2
  document\xml\libxml2\xmlReadIO(input_ioread input_ioclose input_ioctx input_URL input_encoding input_options)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Подробнее см. #xmlCtxtReadIO.

  </details>

  **Реализация C:** [parser.c:13565](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-13565)

  Источник: [parser.c:13551](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L13551) · [parser.h:2004](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L2004)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_1e07d333cda9bde2).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlReadMemory`](../../docs/core_catalog/bindings/document.lm2#L108648)

  Разобрать XML-документ из memory и построить дерево. input buffer не должен содержать null terminator.

  **Результат:** Полученное дерево документа.

  **Форма вызова [`xmlReadMemory`](../../docs/core_catalog/bindings/document.lm2#L108648):**

  ```lm2
  document\xml\libxml2\xmlReadMemory(input_buffer input_size input_URL input_encoding input_options)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Подробности см. в #xmlCtxtReadMemory.

  </details>

  **Реализация C:** [parser.c:13489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-13489)

  Источник: [parser.c:13475](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L13475) · [parser.h:1993](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1993)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_4fd3577d9439e6cd).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

  <a id="scenario-more_data_libxml_attribute"></a>
  **Прочитать атрибут XML из памяти**

  Разберём небольшой XML из ограниченного диапазона памяти и получим атрибут rate корневого sensor. XML_PARSE_NONET запрещает сетевую загрузку внешних ресурсов при разборе.

  ```lm3
  include: "../bindings/document.lm2"
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/scientific_formats_libxml2.lm2"

  LibxmlAttribute:
      return: int
      run:
          []char: input "<sensor rate='42'/>\0"
          @document\xml\libxml2\xmlDoc: xmlDocument document\xml\xmlReadMemory(@input[0], (cast: (int) Standard\strlen(@input[0])), "sensor.xml", 0, LibxmlNative\XML_PARSE_NONET())
          Standard\assert(xmlDocument != 0)
          @document\xml\libxml2\xmlNode: root document\xml\xmlDocGetRootElement(xmlDocument)
          Standard\assert(root != 0 && document\xml\xmlStrEqual(root\name, (cast: (@document\xml\libxml2\const_xmlChar) "sensor")))
          @document\xml\libxml2\xmlChar: rate document\xml\xmlGetProp(root, (cast: (@document\xml\libxml2\const_xmlChar) "rate"))
          Standard\assert(rate != 0 && document\xml\xmlStrEqual(rate, (cast: (@document\xml\libxml2\const_xmlChar) "42")))
          LibxmlNative\freeString(rate)
          document\xml\xmlFreeDoc(xmlDocument)
          Standard\puts("XML sensor rate: 42")
          return: 0
  ```

  Проверим имя корня и значение 42. xmlGetProp возвращает отдельную выделенную строку: освободим её, затем дерево документа.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_libxml_attribute.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_libxml_attribute.lm3&lang=ru&ref=main#line-1)

### События SAX

| Аргументы | Назначение и использование |
| --- | --- |
| `ctx`, `cur`, `elem` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `filename`, `buffer`, `size`, `len`, `URI` | Файл/URI, дескриптор или порция исходных байтов с длиной. Encoding задаёт кодировку, options — режим разбора; terminate завершает push-поток. |
| `sax`, `user_data` | SAX и I/O-обработчики с пользовательским состоянием. Err/warn/serror получают диагностику; ioread/ioclose обслуживают открытый источник. |
| `name`, `data`, `len`, `localname`, `prefix`, `URI`, `publicId`, `systemId` | Данные синтаксического события: имя/namespace, текст и длина либо массив атрибутов/пространств имён с числом элементов. |

- [`document\xml\xmlDefaultSAXHandlerInit`](../../docs/core_catalog/bindings/document.lm2#L117007)

  Инициализируйте обработчик SAX2 по умолчанию.

  **Форма вызова [`xmlDefaultSAXHandlerInit`](../../docs/core_catalog/bindings/document.lm2#L117007):**

  ```lm2
  document\xml\libxml2\xmlDefaultSAXHandlerInit()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарела: эта function не используется. Вызовите #xmlInitParser, чтобы инициализировать библиотеку.

  </details>

  **Реализация C:** [SAX2.c:2785](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=ru#line-2785)

  Источник: [SAX2.c:2777](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/SAX2.c#L2777) · [SAX2.h:169](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/SAX2.h#L169)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_9cdd0b2fd2e71cef).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: SAX](https://ru.wikipedia.org/wiki/SAX) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSAX2AttributeDecl`](../../docs/core_catalog/bindings/document.lm2#L109636)

  Определение атрибута было проанализировано

  **Форма вызова [`xmlSAX2AttributeDecl`](../../docs/core_catalog/bindings/document.lm2#L109636):**

  ```lm2
  document\xml\libxml2\xmlSAX2AttributeDecl(input_ctx input_elem input_fullname input_type input_def input_defaultValue input_tree)
  ```

  **Реализация C:** [SAX2.c:614](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=ru#line-614)

  Источник: [SAX2.c:602](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/SAX2.c#L602) · [SAX2.h:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/SAX2.h#L73)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_c84f8c462134ce35).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: SAX](https://ru.wikipedia.org/wiki/SAX) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSAX2CDataBlock`](../../docs/core_catalog/bindings/document.lm2#L109534)

  вызывается, когда блок pcdata был проанализирован

  **Форма вызова [`xmlSAX2CDataBlock`](../../docs/core_catalog/bindings/document.lm2#L109534):**

  ```lm2
  document\xml\libxml2\xmlSAX2CDataBlock(input_ctx input_value input_len)
  ```

  **Реализация C:** [SAX2.c:2679](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=ru#line-2679)

  Источник: [SAX2.c:2671](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/SAX2.c#L2671) · [SAX2.h:144](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/SAX2.h#L144)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_16ca3f2e3cc30747).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: SAX](https://ru.wikipedia.org/wiki/SAX) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSAX2Characters`](../../docs/core_catalog/bindings/document.lm2#L109514)

  получение некоторых символов от parser.

  **Форма вызова [`xmlSAX2Characters`](../../docs/core_catalog/bindings/document.lm2#L109514):**

  ```lm2
  document\xml\libxml2\xmlSAX2Characters(input_ctx input_ch input_len)
  ```

  **Реализация C:** [SAX2.c:2605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=ru#line-2605)

  Источник: [SAX2.c:2597](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/SAX2.c#L2597) · [SAX2.h:129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/SAX2.h#L129)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_2884f0b5e6900a03).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: SAX](https://ru.wikipedia.org/wiki/SAX) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSAX2Comment`](../../docs/core_catalog/bindings/document.lm2#L109490)

  #xmlSAX2Comment был проанализирован.

  **Форма вызова [`xmlSAX2Comment`](../../docs/core_catalog/bindings/document.lm2#L109490):**

  ```lm2
  document\xml\libxml2\xmlSAX2Comment(input_ctx input_value)
  ```

  **Реализация C:** [SAX2.c:2655](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=ru#line-2655)

  Источник: [SAX2.c:2648](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/SAX2.c#L2648) · [SAX2.h:141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/SAX2.h#L141)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_9bd299b46488aa61).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: SAX](https://ru.wikipedia.org/wiki/SAX) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSAX2ElementDecl`](../../docs/core_catalog/bindings/document.lm2#L109570)

  Определение элемента было проанализировано

  **Форма вызова [`xmlSAX2ElementDecl`](../../docs/core_catalog/bindings/document.lm2#L109570):**

  ```lm2
  document\xml\libxml2\xmlSAX2ElementDecl(input_ctx input_name input_type input_content)
  ```

  **Реализация C:** [SAX2.c:675](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=ru#line-675)

  Источник: [SAX2.c:666](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/SAX2.c#L666) · [SAX2.h:81](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/SAX2.h#L81)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_4a15997001572432).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: SAX](https://ru.wikipedia.org/wiki/SAX) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSAX2EndDocument`](../../docs/core_catalog/bindings/document.lm2#L117481)

  вызывается, когда обнаружен конец документа.

  **Форма вызова [`xmlSAX2EndDocument`](../../docs/core_catalog/bindings/document.lm2#L117481):**

  ```lm2
  document\xml\libxml2\xmlSAX2EndDocument(input_ctx)
  ```

  **Реализация C:** [SAX2.c:842](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=ru#line-842)

  Источник: [SAX2.c:836](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/SAX2.c#L836) · [SAX2.h:100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/SAX2.h#L100)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_2773a702b8ac3fb3).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: SAX](https://ru.wikipedia.org/wiki/SAX) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSAX2EndElement`](../../docs/core_catalog/bindings/document.lm2#L109447)

  **Форма вызова [`xmlSAX2EndElement`](../../docs/core_catalog/bindings/document.lm2#L109447):**

  ```lm2
  document\xml\libxml2\xmlSAX2EndElement(input_ctx input_name)
  ```

  **Реализация C:** [SAX2.c:1747](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=ru#line-1747)

  Источник: [SAX2.h:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/SAX2.h#L108)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_462ad1d6b0014bd8).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: SAX](https://ru.wikipedia.org/wiki/SAX) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSAX2EndElementNs`](../../docs/core_catalog/bindings/document.lm2#L109651)

  **Форма вызова [`xmlSAX2EndElementNs`](../../docs/core_catalog/bindings/document.lm2#L109651):**

  ```lm2
  document\xml\libxml2\xmlSAX2EndElementNs(input_ctx input_localname input_prefix input_URI)
  ```

  **Реализация C:** [SAX2.c:2417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=ru#line-2417)

  Источник: [SAX2.h:121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/SAX2.h#L121)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_c2c95ba77a451601).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: SAX](https://ru.wikipedia.org/wiki/SAX) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSAX2ExternalSubset`](../../docs/core_catalog/bindings/document.lm2#L109666)

  callback при объявлении внешнего подмножества.

  **Форма вызова [`xmlSAX2ExternalSubset`](../../docs/core_catalog/bindings/document.lm2#L109666):**

  ```lm2
  document\xml\libxml2\xmlSAX2ExternalSubset(input_ctx input_name input_publicId input_systemId)
  ```

  **Реализация C:** [SAX2.c:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=ru#line-272)

  Источник: [SAX2.c:263](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/SAX2.c#L263) · [SAX2.h:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/SAX2.h#L50)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_4fe867711b829aee).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: SAX](https://ru.wikipedia.org/wiki/SAX) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSAX2GetColumnNumber`](../../docs/core_catalog/bindings/document.lm2#L117387)

  Укажите номер столбца текущей точки синтаксического анализа.

  **Результат:** int

  **Форма вызова [`xmlSAX2GetColumnNumber`](../../docs/core_catalog/bindings/document.lm2#L117387):**

  ```lm2
  document\xml\libxml2\xmlSAX2GetColumnNumber(input_ctx)
  ```

  **Реализация C:** [SAX2.c:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=ru#line-182)

  Источник: [SAX2.c:175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/SAX2.c#L175) · [SAX2.h:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/SAX2.h#L35)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_3590593f0b3691eb).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: SAX](https://ru.wikipedia.org/wiki/SAX) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSAX2GetLineNumber`](../../docs/core_catalog/bindings/document.lm2#L117394)

  Укажите номер строки текущей точки синтаксического анализа.

  **Результат:** int

  **Форма вызова [`xmlSAX2GetLineNumber`](../../docs/core_catalog/bindings/document.lm2#L117394):**

  ```lm2
  document\xml\libxml2\xmlSAX2GetLineNumber(input_ctx)
  ```

  <a id="worked-capi_bce850cf11405c1f"></a>
  **Пример на LMX · `xmlSAX2GetLineNumber`**

  Сравним результат `xmlSAX2GetLineNumber` с порогом 16, включая саму границу.

  ```lm2
  int: measured document\xml\libxml2\xmlSAX2GetLineNumber(ctx)
  int: atLeast16 measured >= 16
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  **Реализация C:** [SAX2.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=ru#line-168)

  Источник: [SAX2.c:161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/SAX2.c#L161) · [SAX2.h:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/SAX2.h#L33)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_bce850cf11405c1f).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: SAX](https://ru.wikipedia.org/wiki/SAX) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSAX2GetPublicId`](../../docs/core_catalog/bindings/document.lm2#L117448)

  **Форма вызова [`xmlSAX2GetPublicId`](../../docs/core_catalog/bindings/document.lm2#L117448):**

  ```lm2
  document\xml\libxml2\xmlSAX2GetPublicId(input_ctx)
  ```

  **Реализация C:** [SAX2.c:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=ru#line-140)

  Источник: [SAX2.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/SAX2.h#L25)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_5aa9728af4370530).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: SAX](https://ru.wikipedia.org/wiki/SAX) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSAX2GetSystemId`](../../docs/core_catalog/bindings/document.lm2#L117455)

  Предоставляет систему ID, в основном URL или имя файла, например. http://www.sgmlsource.com/dtds/memo.dtd

  **Результат:** а xmlChar *

  **Форма вызова [`xmlSAX2GetSystemId`](../../docs/core_catalog/bindings/document.lm2#L117455):**

  ```lm2
  document\xml\libxml2\xmlSAX2GetSystemId(input_ctx)
  ```

  **Реализация C:** [SAX2.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=ru#line-154)

  Источник: [SAX2.c:146](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/SAX2.c#L146) · [SAX2.h:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/SAX2.h#L27)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_46fae306a6c4655c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: SAX](https://ru.wikipedia.org/wiki/SAX) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSAX2HasExternalSubset`](../../docs/core_catalog/bindings/document.lm2#L117401)

  Есть ли у этого документа внешнее подмножество?

  **Результат:** 1, если правда

  **Форма вызова [`xmlSAX2HasExternalSubset`](../../docs/core_catalog/bindings/document.lm2#L117401):**

  ```lm2
  document\xml\libxml2\xmlSAX2HasExternalSubset(input_ctx)
  ```

  **Реализация C:** [SAX2.c:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=ru#line-224)

  Источник: [SAX2.c:217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/SAX2.c#L217) · [SAX2.h:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/SAX2.h#L42)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_eb076e4e487e916c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: SAX](https://ru.wikipedia.org/wiki/SAX) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSAX2HasInternalSubset`](../../docs/core_catalog/bindings/document.lm2#L117408)

  Есть ли у этого документа внутреннее подмножество

  **Результат:** 1, если правда

  **Форма вызова [`xmlSAX2HasInternalSubset`](../../docs/core_catalog/bindings/document.lm2#L117408):**

  ```lm2
  document\xml\libxml2\xmlSAX2HasInternalSubset(input_ctx)
  ```

  **Реализация C:** [SAX2.c:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=ru#line-210)

  Источник: [SAX2.c:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/SAX2.c#L203) · [SAX2.h:40](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/SAX2.h#L40)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_8e12b6f8a12e3152).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: SAX](https://ru.wikipedia.org/wiki/SAX) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSAX2IgnorableWhitespace`](../../docs/core_catalog/bindings/document.lm2#L109521)

  **Форма вызова [`xmlSAX2IgnorableWhitespace`](../../docs/core_catalog/bindings/document.lm2#L109521):**

  ```lm2
  document\xml\libxml2\xmlSAX2IgnorableWhitespace(input_ctx input_ch input_len)
  ```

  **Реализация C:** [SAX2.c:2619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=ru#line-2619)

  Источник: [SAX2.h:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/SAX2.h#L133)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_76703f33439477a9).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: SAX](https://ru.wikipedia.org/wiki/SAX) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSAX2InitDefaultSAXHandler`](../../docs/core_catalog/bindings/document.lm2#L114889)

  Инициализируйте обработчик XML SAX2 handler по умолчанию.

  **Форма вызова [`xmlSAX2InitDefaultSAXHandler`](../../docs/core_catalog/bindings/document.lm2#L114889):**

  ```lm2
  document\xml\libxml2\xmlSAX2InitDefaultSAXHandler(input_hdlr input_warning)
  ```

  **Реализация C:** [SAX2.c:2767](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=ru#line-2767)

  Источник: [SAX2.c:2760](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/SAX2.c#L2760) · [SAX2.h:158](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/SAX2.h#L158)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_5a1ab7585f579948).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: SAX](https://ru.wikipedia.org/wiki/SAX) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSAX2InitHtmlDefaultSAXHandler`](../../docs/core_catalog/bindings/document.lm2#L119812)

  Инициализируйте обработчик HTML SAX2 handler по умолчанию.

  **Форма вызова [`xmlSAX2InitHtmlDefaultSAXHandler`](../../docs/core_catalog/bindings/document.lm2#L119812):**

  ```lm2
  document\xml\libxml2\xmlSAX2InitHtmlDefaultSAXHandler(input_hdlr)
  ```

  **Реализация C:** [SAX2.c:2797](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=ru#line-2797)

  Источник: [SAX2.c:2791](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/SAX2.c#L2791) · [SAX2.h:162](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/SAX2.h#L162)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_2bebeb4124c5b1a4).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSAX2InternalSubset`](../../docs/core_catalog/bindings/document.lm2#L109675)

  callback при объявлении внутреннего подмножества.

  **Форма вызова [`xmlSAX2InternalSubset`](../../docs/core_catalog/bindings/document.lm2#L109675):**

  ```lm2
  document\xml\libxml2\xmlSAX2InternalSubset(input_ctx input_name input_publicId input_systemId)
  ```

  **Реализация C:** [SAX2.c:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=ru#line-240)

  Источник: [SAX2.c:231](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/SAX2.c#L231) · [SAX2.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/SAX2.h#L45)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_702faf2738add466).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: SAX](https://ru.wikipedia.org/wiki/SAX) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSAX2IsStandalone`](../../docs/core_catalog/bindings/document.lm2#L117415)

  Этот документ помечен как автономный?

  **Результат:** 1, если правда

  **Форма вызова [`xmlSAX2IsStandalone`](../../docs/core_catalog/bindings/document.lm2#L117415):**

  ```lm2
  document\xml\libxml2\xmlSAX2IsStandalone(input_ctx)
  ```

  **Реализация C:** [SAX2.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=ru#line-196)

  Источник: [SAX2.c:189](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/SAX2.c#L189) · [SAX2.h:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/SAX2.h#L38)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_ef1057aa326b2232).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: SAX](https://ru.wikipedia.org/wiki/SAX) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSAX2ProcessingInstruction`](../../docs/core_catalog/bindings/document.lm2#L109614)

  Инструкция обработки была проанализирована.

  **Форма вызова [`xmlSAX2ProcessingInstruction`](../../docs/core_catalog/bindings/document.lm2#L109614):**

  ```lm2
  document\xml\libxml2\xmlSAX2ProcessingInstruction(input_ctx input_target input_data)
  ```

  **Реализация C:** [SAX2.c:2631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=ru#line-2631)

  Источник: [SAX2.c:2623](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/SAX2.c#L2623) · [SAX2.h:137](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/SAX2.h#L137)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_b860efe2f0ee57dc).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: SAX](https://ru.wikipedia.org/wiki/SAX) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSAX2Reference`](../../docs/core_catalog/bindings/document.lm2#L109479)

  вызывается при обнаружении объекта #xmlSAX2Reference.

  **Форма вызова [`xmlSAX2Reference`](../../docs/core_catalog/bindings/document.lm2#L109479):**

  ```lm2
  document\xml\libxml2\xmlSAX2Reference(input_ctx input_name)
  ```

  **Реализация C:** [SAX2.c:2447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=ru#line-2447)

  Источник: [SAX2.c:2440](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/SAX2.c#L2440) · [SAX2.h:126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/SAX2.h#L126)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_79a068aaa8f11012).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: SAX](https://ru.wikipedia.org/wiki/SAX) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSAX2SetDocumentLocator`](../../docs/core_catalog/bindings/document.lm2#L109755)

  **Форма вызова [`xmlSAX2SetDocumentLocator`](../../docs/core_catalog/bindings/document.lm2#L109755):**

  ```lm2
  document\xml\libxml2\xmlSAX2SetDocumentLocator(input_ctx input_loc)
  ```

  **Реализация C:** [SAX2.c:782](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=ru#line-782)

  Источник: [SAX2.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/SAX2.h#L29)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_ade1896d5c42f194).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: SAX](https://ru.wikipedia.org/wiki/SAX) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSAX2StartDocument`](../../docs/core_catalog/bindings/document.lm2#L117487)

  вызывается, когда документ начинает обрабатываться.

  **Форма вызова [`xmlSAX2StartDocument`](../../docs/core_catalog/bindings/document.lm2#L117487):**

  ```lm2
  document\xml\libxml2\xmlSAX2StartDocument(input_ctx)
  ```

  **Реализация C:** [SAX2.c:792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=ru#line-792)

  Источник: [SAX2.c:786](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/SAX2.c#L786) · [SAX2.h:98](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/SAX2.h#L98)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_ad97a0ad3060c042).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: SAX](https://ru.wikipedia.org/wiki/SAX) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSAX2StartElement`](../../docs/core_catalog/bindings/document.lm2#L109744)

  Вызывается при обработке открывающего тега.

  **Форма вызова [`xmlSAX2StartElement`](../../docs/core_catalog/bindings/document.lm2#L109744):**

  ```lm2
  document\xml\libxml2\xmlSAX2StartElement(input_ctx input_fullname input_atts)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарело: не вызывайте эту function напрямую.

  Используется для HTML и SAX1.

  </details>

  **Реализация C:** [SAX2.c:1713](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=ru#line-1713)

  Источник: [SAX2.c:1701](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/SAX2.c#L1701) · [SAX2.h:103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/SAX2.h#L103)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_3778c790fea0841a).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: SAX](https://ru.wikipedia.org/wiki/SAX) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSAX2StartElementNs`](../../docs/core_catalog/bindings/document.lm2#L109711)

  callback SAX2, когда синтаксический анализатор обнаружил начало элемента. Он предоставляет информацию о namespace для элемента, а также новые объявления namespace для элемента.

  **Форма вызова [`xmlSAX2StartElementNs`](../../docs/core_catalog/bindings/document.lm2#L109711):**

  ```lm2
  document\xml\libxml2\xmlSAX2StartElementNs(input_ctx input_localname input_prefix input_URI input_nb_namespaces input_namespaces input_nb_attributes input_nb_defaulted input_attributes)
  ```

  **Реализация C:** [SAX2.c:2146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=ru#line-2146)

  Источник: [SAX2.c:2129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/SAX2.c#L2129) · [SAX2.h:111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/SAX2.h#L111)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_c83bdf06a4b8eaf3).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: SAX](https://ru.wikipedia.org/wiki/SAX) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSAXDefaultVersion`](../../docs/core_catalog/bindings/document.lm2#L108319)

  Не имеет никакого эффекта.

  **Результат:** 2 в случае успеха и -1 в случае ошибки.

  **Форма вызова [`xmlSAXDefaultVersion`](../../docs/core_catalog/bindings/document.lm2#L108319):**

  ```lm2
  document\xml\libxml2\xmlSAXDefaultVersion(input_version)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарело: используйте опцию parser XML_PARSE_SAX1.

  </details>

  **Реализация C:** [SAX2.c:2694](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=ru#line-2694)

  Источник: [SAX2.c:2685](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/SAX2.c#L2685) · [SAX2.h:151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/SAX2.h#L151)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_0f70771d833b558a).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: SAX](https://ru.wikipedia.org/wiki/SAX) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSAXParseDoc`](../../docs/core_catalog/bindings/document.lm2#L114983)

  Разберите документ XML в memory и постройте дерево. Он использует данный функциональный блок SAX для обработки callback синтаксического анализа. Если sax — NULL, вернитесь к процедурам построения дерева по умолчанию DOM.

  **Результат:** Полученное дерево документа.

  **Форма вызова [`xmlSAXParseDoc`](../../docs/core_catalog/bindings/document.lm2#L114983):**

  ```lm2
  document\xml\libxml2\xmlSAXParseDoc(input_sax input_cur input_recovery)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function использует устаревшие глобальные переменные для установки параметров синтаксического анализатора, которые по умолчанию равны XML_PARSE_NODICT.

  устарел: используйте #xmlNewSAXParserCtxt и #xmlCtxtReadDoc.

  </details>

  **Реализация C:** [parser.c:12975](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-12975)

  Источник: [parser.c:12957](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L12957) · [parser.h:1487](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1487)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_340bdafd4a3aa3a3).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: SAX](https://ru.wikipedia.org/wiki/SAX) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSAXParseFile`](../../docs/core_catalog/bindings/document.lm2#L114804)

  Разберите файл XML и постройте дерево. Автоматическая поддержка сжатых документов ZLIB/Compress предоставляется по умолчанию, если они обнаружены во время компиляции. Он использует данный функциональный блок SAX для обработки callback синтаксического анализа. Если sax — NULL, вернитесь к процедурам построения дерева по умолчанию DOM.

  **Результат:** Полученное дерево документа.

  **Форма вызова [`xmlSAXParseFile`](../../docs/core_catalog/bindings/document.lm2#L114804):**

  ```lm2
  document\xml\libxml2\xmlSAXParseFile(input_sax input_filename input_recovery)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function использует устаревшие глобальные переменные для установки параметров синтаксического анализатора, которые по умолчанию равны XML_PARSE_NODICT.

  устарел: используйте #xmlNewSAXParserCtxt и #xmlCtxtReadFile.

  </details>

  **Реализация C:** [parser.c:12576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-12576)

  Источник: [parser.c:12557](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L12557) · [parser.h:1505](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1505)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_958dfeeeb90f4e54).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: SAX](https://ru.wikipedia.org/wiki/SAX) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSAXParseFileWithData`](../../docs/core_catalog/bindings/document.lm2#L114864)

  Разберите файл XML и постройте дерево. Автоматическая поддержка сжатых документов ZLIB/Compress предоставляется по умолчанию, если они обнаружены во время компиляции. Он использует данный функциональный блок SAX для обработки callback синтаксического анализа. Если sax — NULL, вернитесь к процедурам построения дерева по умолчанию DOM.

  **Результат:** Полученное дерево документа.

  **Форма вызова [`xmlSAXParseFileWithData`](../../docs/core_catalog/bindings/document.lm2#L114864):**

  ```lm2
  document\xml\libxml2\xmlSAXParseFileWithData(input_sax input_filename input_recovery input_data)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function использует устаревшие глобальные переменные для установки параметров синтаксического анализатора, которые по умолчанию равны XML_PARSE_NODICT.

  устарел: используйте #xmlNewSAXParserCtxt и #xmlCtxtReadFile.

  Пользовательские данные (void *) хранятся в context синтаксического анализатора в элементе _private context, поэтому они доступны практически везде в libxml.

  </details>

  **Реализация C:** [parser.c:12527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-12527)

  Источник: [parser.c:12504](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L12504) · [parser.h:1510](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1510)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_37a81fd77de5657e).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: SAX](https://ru.wikipedia.org/wiki/SAX) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSAXParseMemory`](../../docs/core_catalog/bindings/document.lm2#L114823)

  Проанализируйте блок XML в memory и используйте данный функциональный блок SAX для обработки callback синтаксического анализа. Если sax — NULL, вернитесь к процедурам построения дерева по умолчанию DOM.

  **Результат:** Полученное дерево документа.

  **Форма вызова [`xmlSAXParseMemory`](../../docs/core_catalog/bindings/document.lm2#L114823):**

  ```lm2
  document\xml\libxml2\xmlSAXParseMemory(input_sax input_buffer input_size input_recovery)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function использует устаревшие глобальные переменные для установки параметров синтаксического анализатора, которые по умолчанию равны XML_PARSE_NODICT.

  устарел: используйте #xmlNewSAXParserCtxt и #xmlCtxtReadMemory.

  </details>

  **Реализация C:** [parser.c:12835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-12835)

  Источник: [parser.c:12817](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L12817) · [parser.h:1492](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1492)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_c723d5ae2aaf4b37).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: SAX](https://ru.wikipedia.org/wiki/SAX) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSAXParseMemoryWithData`](../../docs/core_catalog/bindings/document.lm2#L114844)

  Проанализируйте блок XML в memory и используйте данный функциональный блок SAX для обработки callback синтаксического анализа. Если sax — NULL, вернитесь к процедурам построения дерева по умолчанию DOM.

  **Результат:** Полученное дерево документа.

  **Форма вызова [`xmlSAXParseMemoryWithData`](../../docs/core_catalog/bindings/document.lm2#L114844):**

  ```lm2
  document\xml\libxml2\xmlSAXParseMemoryWithData(input_sax input_buffer input_size input_recovery input_data)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function использует устаревшие глобальные переменные для установки параметров синтаксического анализатора, которые по умолчанию равны XML_PARSE_NODICT.

  устарел: используйте #xmlNewSAXParserCtxt и #xmlCtxtReadMemory.

  Пользовательские данные (void *) хранятся в context анализатора в элементе _private context, поэтому они доступны почти везде в libxml.

  </details>

  **Реализация C:** [parser.c:12786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-12786)

  Источник: [parser.c:12763](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L12763) · [parser.h:1498](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1498)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_51d15bb60bc44508).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: SAX](https://ru.wikipedia.org/wiki/SAX) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSAXUserParseFile`](../../docs/core_catalog/bindings/document.lm2#L114906)

  Разберите файл XML и вызовите заданные процедуры-обработчики SAX. Обеспечена автоматическая поддержка сжатых документов ZLIB/Compress.

  **Результат:** 0 в случае успеха или номер ошибки в противном случае

  **Форма вызова [`xmlSAXUserParseFile`](../../docs/core_catalog/bindings/document.lm2#L114906):**

  ```lm2
  document\xml\libxml2\xmlSAXUserParseFile(input_sax input_user_data input_filename)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function использует устаревшие глобальные переменные для установки параметров синтаксического анализатора, которые по умолчанию равны XML_PARSE_NODICT.

  устарел: используйте #xmlNewSAXParserCtxt и #xmlCtxtReadFile.

  </details>

  **Реализация C:** [parser.c:12685](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-12685)

  Источник: [parser.c:12670](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L12670) · [parser.h:1476](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1476)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_fd33c78b4fa9750f).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: SAX](https://ru.wikipedia.org/wiki/SAX) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSAXUserParseMemory`](../../docs/core_catalog/bindings/document.lm2#L114924)

  Проанализируйте buffer XML в memory и вызовите заданные процедуры-обработчики SAX.

  **Результат:** 0 в случае успеха или номер ошибки в противном случае

  **Форма вызова [`xmlSAXUserParseMemory`](../../docs/core_catalog/bindings/document.lm2#L114924):**

  ```lm2
  document\xml\libxml2\xmlSAXUserParseMemory(input_sax input_user_data input_buffer input_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function использует устаревшие глобальные переменные для установки параметров синтаксического анализатора, которые по умолчанию равны XML_PARSE_NODICT.

  устарел: используйте #xmlNewSAXParserCtxt и #xmlCtxtReadMemory.

  </details>

  **Реализация C:** [parser.c:12890](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-12890)

  Источник: [parser.c:12876](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L12876) · [parser.h:1481](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1481)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_12c51bd54b9b3a4a).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: SAX](https://ru.wikipedia.org/wiki/SAX) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSAXVersion`](../../docs/core_catalog/bindings/document.lm2#L114878)

  Инициализируйте обработчик XML SAX handler по умолчанию в соответствии с версией.

  **Результат:** 0 в случае успеха и -1 в случае ошибки.

  **Форма вызова [`xmlSAXVersion`](../../docs/core_catalog/bindings/document.lm2#L114878):**

  ```lm2
  document\xml\libxml2\xmlSAXVersion(input_hdlr input_version)
  ```

  **Реализация C:** [SAX2.c:2710](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=ru#line-2710)

  Источник: [SAX2.c:2702](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/SAX2.c#L2702) · [SAX2.h:155](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/SAX2.h#L155)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_03fa19314b0c7737).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: SAX](https://ru.wikipedia.org/wiki/SAX) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

### Разбор частей синтаксиса XML

| Аргументы | Назначение и использование |
| --- | --- |
| `ctxt`, `node`, `ctx`, `cur` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `len`, `filename`, `options` | Файл/URI, дескриптор или порция исходных байтов с длиной. Encoding задаёт кодировку, options — режим разбора; terminate завершает push-поток. |
| `name`, `publicId`, `value`, `len`, `systemId`, `data` | Данные синтаксического события: имя/namespace, текст и длина либо массив атрибутов/пространств имён с числом элементов. |

- [`document\xml\xmlCurrentChar`](../../docs/core_catalog/bindings/document.lm2#L114099)

  Действительно основная function, общая с parser HTML.

  **Результат:** текущее значение char и его длина

  **Форма вызова [`xmlCurrentChar`](../../docs/core_catalog/bindings/document.lm2#L114099):**

  ```lm2
  document\xml\libxml2\xmlCurrentChar(input_ctxt input_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Текущее значение char, если используется UTF-8 , может фактически занимать несколько byte во input buffer. Реализовать нормализацию конца строки:

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  2.11 Обработка конечной линии

  Если внешний анализируемый объект или буквальное значение объекта внутреннего анализируемого объекта содержит литеральную двухсимвольную последовательность "#xD#xA" или отдельный литерал \#xD, процессор XML должен передать приложению один символ \#xA.
  Такое поведение можно легко реализовать, нормализуя все разрывы строк на \#xA на входе перед синтаксическим анализом.)

  </details>

  **Реализация C:** [parserInternals.c:924](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-924)

  Источник: [parserInternals.c:903](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parserInternals.c#L903) · [parserInternals.h:523](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L523)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_b77e1fd73bedeb4e).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNextChar`](../../docs/core_catalog/bindings/document.lm2#L119204)

  Перейдите к следующему входу char char.

  **Форма вызова [`xmlNextChar`](../../docs/core_catalog/bindings/document.lm2#L119204):**

  ```lm2
  document\xml\libxml2\xmlNextChar(input_ctxt)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  </details>

  **Реализация C:** [parserInternals.c:817](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-817)

  Источник: [parserInternals.c:808](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parserInternals.c#L808) · [parserInternals.h:537](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L537)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_68acf4430ea3d35d).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParseAttValue`](../../docs/core_catalog/bindings/document.lm2#L119430)

  Анализ значения атрибута. Примечание. Синтаксический анализатор не будет выполнять здесь замену сущностей, это будет обработано позже в #xmlStringGetNodeList.

  **Результат:** проанализированное AttValue или NULL. Значение должно быть освобождено вызывающей стороной.

  **Форма вызова [`xmlParseAttValue`](../../docs/core_catalog/bindings/document.lm2#L119430):**

  ```lm2
  document\xml\libxml2\xmlParseAttValue(input_ctxt)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  [10] AttValue ::= '"' ([^<&"] | Reference)* '"' |
  "'" ([^<&'] | Ссылка)* "'"

  3.3.3 Нормализация значения атрибута:

  Прежде чем значение атрибута будет передано приложению или проверено на достоверность, процессор XML должен нормализовать его следующим образом:

  - ссылка на символ обрабатывается путем добавления символа, на который указывает ссылка, к значению атрибута.
  - ссылка на сущность обрабатывается путем рекурсивной обработки заменяющего текста сущности
  - символ пробела (\#x20, \#xD, \#xA, \#x9) обрабатывается путем добавления \#x20 к нормализованному значению, за исключением того, что только один \#x20 добавляется для последовательности "#xD#xA", которая является частью внешнего анализируемого объекта или буквального значения объекта внутреннего анализируемого объекта.
  - другие символы обрабатываются путем добавления их к нормализованному значению

  Если объявленное значение не CDATA, то процессор XML должен дополнительно обработать нормализованное значение атрибута, отбрасывая все начальные и конечные символы пробела (\#x20) и заменяя последовательности символов пробела (\#x20) одним символом пробела (\#x20).
  Все атрибуты, для которых не было прочитано объявление, должны обрабатываться непроверяющим анализатором так, как если бы они были объявлены CDATA.

  </details>

  **Реализация C:** [parser.c:4333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-4333)

  Источник: [parser.c:4296](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L4296) · [parserInternals.h:347](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L347)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_032d802dcc9febf4).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParseAttribute`](../../docs/core_catalog/bindings/document.lm2#L114157)

  Анализ атрибута

  **Результат:** имя атрибута и значение в *value.

  **Форма вызова [`xmlParseAttribute`](../../docs/core_catalog/bindings/document.lm2#L114157):**

  ```lm2
  document\xml\libxml2\xmlParseAttribute(input_ctxt input_value)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  [41] Атрибут ::= Имя Eq AttValue

  [ WFC: Нет ссылок на внешние сущности ] Значения атрибутов не могут содержать прямые или косвенные ссылки на внешние сущности.

  [ WFC: Нет < в значениях атрибутов ] Замещающий текст любого объекта, прямо или косвенно упомянутого в значении атрибута (кроме "<"), не должен содержать символ <.

  [ VC: type значения атрибута ] Атрибут должен быть объявлен; значение должно иметь объявленный для него type.

  [25] Eq ::= S? '=' С?

  С namespace:

  [NS 11] Attribute ::= QName Eq AttValue

  Также имеет место QName == xmlns:??? обрабатывается независимо как определение namespace.

  </details>

  **Реализация C:** [parser.c:8127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-8127)

  Источник: [parser.c:8093](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L8093) · [parserInternals.h:438](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L438)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_aebcccbcb0fbaf5b).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParseAttributeListDecl`](../../docs/core_catalog/bindings/document.lm2#L119210)

  Разберите объявление списка атрибутов для элемента. Всегда потребляет '<!'.

  **Форма вызова [`xmlParseAttributeListDecl`](../../docs/core_catalog/bindings/document.lm2#L119210):**

  ```lm2
  document\xml\libxml2\xmlParseAttributeListDecl(input_ctxt)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  [52] AttlistDecl ::= '<!ATTLIST' S Имя AttDef* S? '>'

  [53] AttDef ::= S Имя S AttType S DefaultDecl

  </details>

  **Реализация C:** [parser.c:5999](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-5999)

  Источник: [parser.c:5988](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L5988) · [parserInternals.h:398](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L398)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_a473602a9e6a58a0).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParseAttributeType`](../../docs/core_catalog/bindings/document.lm2#L114188)

  Разобрать список атрибутов def для элемента

  **Результат:** type атрибута

  **Форма вызова [`xmlParseAttributeType`](../../docs/core_catalog/bindings/document.lm2#L114188):**

  ```lm2
  document\xml\libxml2\xmlParseAttributeType(input_ctxt input_tree)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  [54] AttType ::= StringType | TokenizedType | EnumeratedType

  [55] StringType ::= 'CDATA'

  [56] TokenizedType ::= 'ID' | 'IDREF' | 'IDREFS' | 'ENTITY' |
  'ENTITIES' | 'NMTOKEN' | 'NMTOKENS'

  Ограничения действительности для синтаксиса значений атрибутов проверены.
  #xmlValidateAttributeValue

  [ VC: ID ]
  Значения type ID должны соответствовать производному имени. Имя не должно появляться более одного раза в документе XML как значение этого type; т. е. значения ID должны однозначно идентифицировать элементы, которые их содержат.

  [ VC: один ID для каждого type элемента ] Ни для одного type элемента не может быть указано более одного атрибута ID.

  [ VC: ID Attribute Default ] Атрибут ID должен иметь объявленное значение по умолчанию \#IMPLIED или \#REQUIRED.

  [ VC: IDREF ]
  . Значения type IDREF должны соответствовать производству имени, а значения type IDREFS должны соответствовать именам; каждое Имя IDREF должно соответствовать значению атрибута ID некоторого элемента в документе XML; т. е. значения IDREF должны соответствовать значению некоторого атрибута ID.

  [ VC: Имя сущности ] Значения type ENTITY должны соответствовать продукционному имени, значения type ENTITIES должны соответствовать именам; каждое имя объекта должно соответствовать имени неанализируемого объекта, объявленного в token DTD.

  [ VC: Name.] Значения type NMTOKEN должны соответствовать производству Nmtoken; значения type NMTOKENS должны соответствовать Nmtokens.

  </details>

  **Реализация C:** [parser.c:5959](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-5959)

  Источник: [parser.c:5913](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L5913) · [parserInternals.h:394](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L394)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_c8d0103028b3ac22).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParseCDSect`](../../docs/core_catalog/bindings/document.lm2#L119216)

  Parse избегает чистого необработанного содержимого. Всегда использует '<!['.

  **Форма вызова [`xmlParseCDSect`](../../docs/core_catalog/bindings/document.lm2#L119216):**

  ```lm2
  document\xml\libxml2\xmlParseCDSect(input_ctxt)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  [18] CDSect ::= CDStart CData CDEnd

  [19] CDStart ::= '<![CDATA['

  [20] Данные ::= (Char* - (Char* ']]>' Char*))

  [21] CDEnd ::= ']]>'

  </details>

  **Реализация C:** [parser.c:9480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-9480)

  Источник: [parser.c:9465](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L9465) · [parserInternals.h:449](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L449)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_b2e9c2dc953020b0).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParseCharData`](../../docs/core_catalog/bindings/document.lm2#L113758)

  **Форма вызова [`xmlParseCharData`](../../docs/core_catalog/bindings/document.lm2#L113758):**

  ```lm2
  document\xml\libxml2\xmlParseCharData(input_ctxt input_cdata)
  ```

  **Реализация C:** [parser.c:4765](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-4765)

  Источник: [parserInternals.h:356](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L356)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_4afd56e0d682b836).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParseCharEncoding`](../../docs/core_catalog/bindings/document.lm2#L108005)

  Сравните string с уже известными схемами кодирования. Обратите внимание, что сравнение нечувствительно к регистру в соответствии с разделом [XML] 4.3.3 Кодировка символов в сущностях.

  **Результат:** одно из значений xmlCharEncoding или XML_CHAR_ENCODING_NONE, если оно не распознано.

  **Форма вызова [`xmlParseCharEncoding`](../../docs/core_catalog/bindings/document.lm2#L108005):**

  ```lm2
  document\xml\libxml2\xmlParseCharEncoding(input_name)
  ```

  **Реализация C:** [encoding.c:643](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fencoding.c&lang=ru#line-643)

  Источник: [encoding.c:633](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/encoding.c#L633) · [encoding.h:292](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/encoding.h#L292)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_5dd23f32443260f6).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParseCharRef`](../../docs/core_catalog/bindings/document.lm2#L119143)

  Разобрать числовую ссылку на символ. Всегда потребляет '&'.

  **Результат:** анализируемое значение (как int), 0  в случае ошибки)

  **Форма вызова [`xmlParseCharRef`](../../docs/core_catalog/bindings/document.lm2#L119143):**

  ```lm2
  document\xml\libxml2\xmlParseCharRef(input_ctxt)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  [66] CharRef ::= '&#' [0-9]+ ';' |
  '&#x' [0-9a-fA-F]+ ';'

  [ WFC: Legal Символ ] Символы, на которые ссылаются ссылки на символы, должны соответствовать произведению Char.

  </details>

  **Реализация C:** [parser.c:2566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-2566)

  Источник: [parser.c:2550](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L2550) · [parserInternals.h:422](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L422)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_53c56ad7fe277fbf).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParseComment`](../../docs/core_catalog/bindings/document.lm2#L119222)

  Разберите комментарий XML (SGML) . Всегда потребляет '<!'.

  **Форма вызова [`xmlParseComment`](../../docs/core_catalog/bindings/document.lm2#L119222):**

  ```lm2
  document\xml\libxml2\xmlParseComment(input_ctxt)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  В спецификации сказано, что "For compatibility, the string "--" (double-дефис) не должно встречаться в комментариях. "

  [15] Комментарий ::= '<!--' ((Char - '-') | ('-' (Char - '-')))* '-->'

  </details>

  **Реализация C:** [parser.c:4969](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-4969)

  Источник: [parser.c:4957](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L4957) · [parserInternals.h:365](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L365)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_71764fbb3bf78f73).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParseContent`](../../docs/core_catalog/bindings/document.lm2#L119614)

  Разобрать содержимое элемента XML. Это полезно, если вас интересуют только пользовательские callback SAX. Если вам нужен список узлов, используйте #xmlCtxtParseContent.

  **Форма вызова [`xmlParseContent`](../../docs/core_catalog/bindings/document.lm2#L119614):**

  ```lm2
  document\xml\libxml2\xmlParseContent(input_ctxt)
  ```

  **Реализация C:** [parser.c:9681](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-9681)

  Источник: [parser.c:9673](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L9673) · [parserInternals.h:451](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L451)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_0c464709cb411a9b).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParseDefaultDecl`](../../docs/core_catalog/bindings/document.lm2#L114144)

  Анализ объявления атрибута по умолчанию

  **Результат:** XML_ATTRIBUTE_NONE, XML_ATTRIBUTE_REQUIRED, XML_ATTRIBUTE_IMPLIED
   или XML_ATTRIBUTE_FIXED.

  **Форма вызова [`xmlParseDefaultDecl`](../../docs/core_catalog/bindings/document.lm2#L114144):**

  ```lm2
  document\xml\libxml2\xmlParseDefaultDecl(input_ctxt input_value)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  [60] DefaultDecl ::= '#REQUIRED' | '#IMPLIED' | (('#FIXED' S)? AttValue)

  [ VC: Обязательный атрибут ] Если объявлением по умолчанию является ключевое слово \#REQUIRED, то атрибут должен быть указан для всех элементов type в объявлении списка атрибутов.

  [ VC: Допустимое значение атрибута по умолчанию ] Объявленное значение по умолчанию должно соответствовать лексическим ограничениям объявленного type атрибута, см. #xmlValidateAttributeDecl

  [ VC: Fixed Attribute Default ] если атрибут имеет значение по умолчанию, объявленное с помощью ключевого слова \#FIXED, instance этого атрибута должны соответствовать значению по умолчанию.

  [ WFC: Нет < в значениях атрибута ] обрабатывается в #xmlParseAttValue

  </details>

  **Реализация C:** [parser.c:5699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-5699)

  Источник: [parser.c:5669](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L5669) · [parserInternals.h:380](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L380)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_db49f1411306e706).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParseElement`](../../docs/core_catalog/bindings/document.lm2#L119234)

  Разобрать элемент XML

  **Форма вызова [`xmlParseElement`](../../docs/core_catalog/bindings/document.lm2#L119234):**

  ```lm2
  document\xml\libxml2\xmlParseElement(input_ctxt)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  [39] element ::= EmptyElemTag | STag content ETag

  [ WFC: Соответствие type элемента ] Имя в конечном теге элемента должно соответствовать type элемента в начальном теге.

  </details>

  **Реализация C:** [parser.c:9707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-9707)

  Источник: [parser.c:9692](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L9692) · [parserInternals.h:454](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L454)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_b65a0fe961ca346a).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParseElementChildrenContentDecl`](../../docs/core_catalog/bindings/document.lm2#L113783)

  Анализ объявления на наличие содержимого смешанного элемента. Начальный '(' и пробелы пропущены в #xmlParseElementContentDecl.

  **Результат:** дерево xmlElementContent, описывающее иерархию элементов.

  **Форма вызова [`xmlParseElementChildrenContentDecl`](../../docs/core_catalog/bindings/document.lm2#L113783):**

  ```lm2
  document\xml\libxml2\xmlParseElementChildrenContentDecl(input_ctxt input_inputchk)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  [47] дети ::= (выбор | последовательность) ('?' | '*' | '+')?

  [48] cp ::= (Имя | выбор | последовательность) ('?' | '*' | '+')?

  [49] выбор ::= '(' S? cp ( S? '|' S? cp )* S? ')'

  [50] seq ::= '(' S? cp ( S? ',' S? cp )* S? ')'

  [ VC: Proper Group/PE Nesting ] применяется к [49] и [50]
  TODO Текст замены объекта parameter должен быть правильно вложен в группы в скобках. То есть, если какая-либо из открывающих или закрывающих скобок в конструкции choice, seq или Mixed содержится в замещающем тексте для объекта parameter, обе они должны содержаться в одном и том же замещающем тексте. В целях совместимости, если ссылка на объект parameter появляется в конструкции choice, seq или Mixed, ее текст замены не должен быть пустым, и ни первый, ни последний непустой символ текста замены не должен быть соединителем (| или ,).

  </details>

  **Реализация C:** [parser.c:6608](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-6608)

  Источник: [parser.c:6577](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L6577) · [parserInternals.h:406](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L406)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_489b4babbd741b4b).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParseElementContentDecl`](../../docs/core_catalog/bindings/document.lm2#L114071)

  Разберите объявление для содержимого элемента, смешанного или дочернего, случаи EMPTY и ANY обрабатываются непосредственно в #xmlParseElementDecl.

  **Результат:** значение xmlElementTypeVal или -1 в случае ошибки

  **Форма вызова [`xmlParseElementContentDecl`](../../docs/core_catalog/bindings/document.lm2#L114071):**

  ```lm2
  document\xml\libxml2\xmlParseElementContentDecl(input_ctxt input_name input_result)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  [46] спецификация содержимого ::= 'EMPTY' | 'ANY' | Mixed | дети

  </details>

  **Реализация C:** [parser.c:6628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-6628)

  Источник: [parser.c:6613](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L6613) · [parserInternals.h:411](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L411)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_8ba2bc5fd8a25fab).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParseElementDecl`](../../docs/core_catalog/bindings/document.lm2#L119150)

  Разберите объявление элемента. Всегда потребляет '<!'.

  **Результат:** type элемента или -1 в случае ошибки

  **Форма вызова [`xmlParseElementDecl`](../../docs/core_catalog/bindings/document.lm2#L119150):**

  ```lm2
  document\xml\libxml2\xmlParseElementDecl(input_ctxt)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  [45] elementdecl ::= '<!ELEMENT' S Name S contentspec S? '>'

  [ VC: Unique Объявление type элемента] Ни один type элемента не может быть объявлен более одного раза.

  </details>

  **Реализация C:** [parser.c:6672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-6672)

  Источник: [parser.c:6658](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L6658) · [parserInternals.h:416](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L416)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_4ae2a2568e96dbcb).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParseElementMixedContentDecl`](../../docs/core_catalog/bindings/document.lm2#L113792)

  Анализ объявления на наличие содержимого смешанного элемента. Начальный '(' и пробелы пропущены в #xmlParseElementContentDecl.

  **Результат:** список xmlElementContent с описанием выбора элемента

  **Форма вызова [`xmlParseElementMixedContentDecl`](../../docs/core_catalog/bindings/document.lm2#L113792):**

  ```lm2
  document\xml\libxml2\xmlParseElementMixedContentDecl(input_ctxt input_inputchk)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  [51] Смешанный ::= '(' S? '#PCDATA' (S? '|' S? Имя)* S? ')*' |
  '(' С? '#PCDATA' S? ')'

  [ VC: Proper Group/PE Nesting ] также применимо к [51] (см. [49])

  [ VC: No Dupetitive Types] Одно и то же имя не должно появляться более одного раза в одном объявлении смешанного содержимого.

  </details>

  **Реализация C:** [parser.c:6179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-6179)

  Источник: [parser.c:6158](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L6158) · [parserInternals.h:401](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L401)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_d94fac5839a88bda).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParseEncName`](../../docs/core_catalog/bindings/document.lm2#L119437)

  Разберите имя кодировки XML.

  **Результат:** значение имени кодировки или NULL

  **Форма вызова [`xmlParseEncName`](../../docs/core_catalog/bindings/document.lm2#L119437):**

  ```lm2
  document\xml\libxml2\xmlParseEncName(input_ctxt)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  [81] EncName ::= [A-Za-z] ([A-Za-z0-9._] | '-')*

  </details>

  **Реализация C:** [parser.c:10020](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-10020)

  Источник: [parser.c:10009](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L10009) · [parserInternals.h:463](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L463)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_89128a469397e2b9).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParseEncodingDecl`](../../docs/core_catalog/bindings/document.lm2#L119397)

  Разберите объявление кодировки XML.

  **Результат:** значение кодировки или NULL

  **Форма вызова [`xmlParseEncodingDecl`](../../docs/core_catalog/bindings/document.lm2#L119397):**

  ```lm2
  document\xml\libxml2\xmlParseEncodingDecl(input_ctxt)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  [80] EncodingDecl ::= S 'encoding' Eq ('"' EncName '"' |
  "'" EncName "'")

  это настраивает фильтры преобразования.

  </details>

  **Реализация C:** [parser.c:10091](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-10091)

  Источник: [parser.c:10076](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L10076) · [parserInternals.h:466](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L466)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_4dd603e72adefd47).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParseEndTag`](../../docs/core_catalog/bindings/document.lm2#L119240)

  Разобрать конец тега

  **Форма вызова [`xmlParseEndTag`](../../docs/core_catalog/bindings/document.lm2#L119240):**

  ```lm2
  document\xml\libxml2\xmlParseEndTag(input_ctxt)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  [42] ETag ::= '</' Имя S? '>'

  С namespace

  [NS 9] ETag ::= '</' QName S? '>'

  </details>

  **Реализация C:** [parser.c:8405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-8405)

  Источник: [parser.c:8391](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L8391) · [parserInternals.h:445](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L445)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_4713b08e7cd6d1eb).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParseEnumeratedType`](../../docs/core_catalog/bindings/document.lm2#L114196)

  Разберите перечислимый type атрибута.

  **Результат:** XML_ATTRIBUTE_ENUMERATION или XML_ATTRIBUTE_NOTATION

  **Форма вызова [`xmlParseEnumeratedType`](../../docs/core_catalog/bindings/document.lm2#L114196):**

  ```lm2
  document\xml\libxml2\xmlParseEnumeratedType(input_ctxt input_tree)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  [57] EnumeratedType ::= NotationType | Enumeration

  [58] NotationType ::= 'NOTATION' S '(' S? Name (S? '|' S? Name)* S? ')'

  </details>

  **Реализация C:** [parser.c:5896](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-5896)

  Источник: [parser.c:5881](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L5881) · [parserInternals.h:390](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L390)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_b618041504fa622e).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParseEnumerationType`](../../docs/core_catalog/bindings/document.lm2#L119493)

  Анализ type атрибута перечисления.

  **Результат:** дерево атрибутов перечисления, построенное при анализе

  **Форма вызова [`xmlParseEnumerationType`](../../docs/core_catalog/bindings/document.lm2#L119493):**

  ```lm2
  document\xml\libxml2\xmlParseEnumerationType(input_ctxt)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  [59] Перечисление ::= '(' S? Nmtoken (S? '|' S? Nmtoken)* S? ')'

  [ VC: Enumeration ] Значения этого type должны соответствовать одному из token Nmtoken в объявлении.

  </details>

  **Реализация C:** [parser.c:5823](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-5823)

  Источник: [parser.c:5807](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L5807) · [parserInternals.h:387](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L387)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_78126ec950c7b238).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParseExtParsedEnt`](../../docs/core_catalog/bindings/document.lm2#L119158)

  Анализ общего анализируемого объекта Внешний общий анализируемый объект считается правильно сформированным, если он соответствует продукту, помеченному extParsedEnt.

  **Результат:** 0, -1  в случае ошибки. context синтаксического анализатора расширяется в результате синтаксического анализа.

  **Форма вызова [`xmlParseExtParsedEnt`](../../docs/core_catalog/bindings/document.lm2#L119158):**

  ```lm2
  document\xml\libxml2\xmlParseExtParsedEnt(input_ctxt)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  [78] extParsedEnt ::= TextDecl? содержание

  </details>

  **Реализация C:** [parser.c:10543](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-10543)

  Источник: [parser.c:10528](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L10528) · [parser.h:1472](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1472)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_7474414f5607ec3c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParseExternalID`](../../docs/core_catalog/bindings/document.lm2#L114174)

  Анализ внешнего ID или общедоступного ID

  **Результат:** function возвращает SystemLiteral, а во втором случае publicID получает PubidLiteral, если строгий выключен, можно вернуть NULL и установить publicID.

  **Форма вызова [`xmlParseExternalID`](../../docs/core_catalog/bindings/document.lm2#L114174):**

  ```lm2
  document\xml\libxml2\xmlParseExternalID(input_ctxt input_publicId input_strict)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  примечание: продукты [75] и [83] плохо взаимодействуют, поскольку [75] может генерировать `'PUBLIC' S PubidLiteral S SystemLiteral`

  [75] ExternalID ::= 'SYSTEM' S SystemLiteral
  | 'PUBLIC' S PubidLiteral S SystemLiteral

  [83] PublicID ::= 'PUBLIC' S PubidLiteral

  </details>

  **Реализация C:** [parser.c:4792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-4792)

  Источник: [parser.c:4769](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L4769) · [parserInternals.h:360](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L360)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_7ccd9ecf3ffbdb4a).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParseExternalSubset`](../../docs/core_catalog/bindings/document.lm2#L114005)

  Анализ объявлений разметки из внешнего подмножества

  **Форма вызова [`xmlParseExternalSubset`](../../docs/core_catalog/bindings/document.lm2#L114005):**

  ```lm2
  document\xml\libxml2\xmlParseExternalSubset(input_ctxt input_publicId input_systemId)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  [30] extSubset ::= textDecl? extSubsetDecl

  [31] extSubsetDecl ::= (markupdecl | conditionalSect |
  PEReference | S) *

  </details>

  **Реализация C:** [parser.c:7064](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-7064)

  Источник: [parser.c:7050](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L7050) · [parserInternals.h:481](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L481)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_5abdfa982f86a8b4).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParseInNodeContext`](../../docs/core_catalog/bindings/document.lm2#L113108)

  Разобрать хорошо сбалансированный фрагмент документа XML в context (DTD, namespace и т. д.) данного узла.

  **Результат:** XML_ERR_OK, если чанк хорошо сбалансирован, и error code parser в противном случае.

  **Форма вызова [`xmlParseInNodeContext`](../../docs/core_catalog/bindings/document.lm2#L113108):**

  ```lm2
  document\xml\libxml2\xmlParseInNodeContext(input_node input_data input_datalen input_options input_lst)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Разрешенной последовательностью данных является хорошо сбалансированный блок, определенный созданием контента в грамматике XML:

  [43] содержимое ::= (элемент | CharData | Ссылка | CDSect | PI |
  Комментарий)*

  Эта function предполагает кодировку документа `node`, которая обычно не соответствует вашим ожиданиям. Лучшей альтернативой является
  #xmlCtxtParseContent.

  </details>

  **Реализация C:** [parser.c:12187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-12187)

  Источник: [parser.c:12164](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L12164) · [parser.h:1559](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1559)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_39e2cca0473bb1e1).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParseMarkupDecl`](../../docs/core_catalog/bindings/document.lm2#L119252)

  Анализ объявлений разметки. Всегда потребляет '<!' или '<?'.

  **Форма вызова [`xmlParseMarkupDecl`](../../docs/core_catalog/bindings/document.lm2#L119252):**

  ```lm2
  document\xml\libxml2\xmlParseMarkupDecl(input_ctxt)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  [29] markupdecl ::= elementdecl | AttlistDecl | EntityDecl |
  NotationDecl | PI | Comment

  [ VC: Правильное объявление/PE Вложение ] Текст замены сущности parameter должен быть правильно вложен в объявления разметки. То есть, если первый или последний символ объявления разметки (markupdecl выше) содержится в замещающем тексте для ссылки на объект parameter, оба должны содержаться в одном и том же замещающем тексте.

  [ WFC: PE во внутреннем подмножестве ] Во внутреннем подмножестве DTD ссылки на объекты parameter могут встречаться только там, где могут встречаться объявления разметки, а не внутри объявлений разметки.
  (Это не относится к ссылкам, которые встречаются во внешних объектах parameter или во внешнем подмножестве.)

  </details>

  **Реализация C:** [parser.c:6943](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-6943)

  Источник: [parser.c:6919](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L6919) · [parserInternals.h:419](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L419)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_98d5d52a9734365d).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParseMisc`](../../docs/core_catalog/bindings/document.lm2#L119258)

  Анализ дополнительного field XML Misc*.

  **Форма вызова [`xmlParseMisc`](../../docs/core_catalog/bindings/document.lm2#L119258):**

  ```lm2
  document\xml\libxml2\xmlParseMisc(input_ctxt)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  [27] Разное ::= Комментарий | PI |  С

  </details>

  **Реализация C:** [parser.c:10373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-10373)

  Источник: [parser.c:10363](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L10363) · [parserInternals.h:478](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L478)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_df034e26eb42f4c9).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParseName`](../../docs/core_catalog/bindings/document.lm2#L119404)

  Общие правила производства.

  **Результат:** Имя анализируется или NULL

  **Форма вызова [`xmlParseName`](../../docs/core_catalog/bindings/document.lm2#L119404):**

  ```lm2
  document\xml\libxml2\xmlParseName(input_ctxt)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Разберите имя XML.

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  [4] NameChar ::= Буква | цифра | '.' | '-' | '_' | ':' |
  CombiningChar | Расширитель

  [5] Имя ::= (Буква | '_' | ':') (NameChar)*

  [6] Имена ::= Имя (#x20 Имя)*

  </details>

  **Реализация C:** [parser.c:3187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-3187)

  Источник: [parser.c:3170](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L3170) · [parserInternals.h:332](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L332)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_aa3b781e9da20c74).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParseNmtoken`](../../docs/core_catalog/bindings/document.lm2#L119444)

  Разберите Nmтокен XML.

  **Результат:** проанализированный Nmtoken или NULL

  **Форма вызова [`xmlParseNmtoken`](../../docs/core_catalog/bindings/document.lm2#L119444):**

  ```lm2
  document\xml\libxml2\xmlParseNmtoken(input_ctxt)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  [7] Nmtoken ::= (NameChar)+

  [8] Nmtokens ::= Nmtoken (#x20 Nmtoken)*

  </details>

  **Реализация C:** [parser.c:3417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-3417)

  Источник: [parser.c:3403](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L3403) · [parserInternals.h:340](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L340)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_99a8cea03c7e5938).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParsePEReference`](../../docs/core_catalog/bindings/document.lm2#L119270)

  Анализ ссылки на объект parameter.

  **Форма вызова [`xmlParsePEReference`](../../docs/core_catalog/bindings/document.lm2#L119270):**

  ```lm2
  document\xml\libxml2\xmlParsePEReference(input_ctxt)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  </details>

  **Реализация C:** [parser.c:7723](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-7723)

  Источник: [parser.c:7715](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L7715) · [parserInternals.h:431](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L431)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_2825f360ba645a5e).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParsePI`](../../docs/core_catalog/bindings/document.lm2#L119276)

  Разберите инструкцию обработки XML.

  **Форма вызова [`xmlParsePI`](../../docs/core_catalog/bindings/document.lm2#L119276):**

  ```lm2
  document\xml\libxml2\xmlParsePI(input_ctxt)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  [16] PI ::= '<?' PITarget (S (Char* - (Char* '?>' Char*)))? '?>'

  После анализа обработка передается в SAX.

  </details>

  **Реализация C:** [parser.c:5235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-5235)

  Источник: [parser.c:5222](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L5222) · [parserInternals.h:371](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L371)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_d7d5b1b0965e04ca).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParsePITarget`](../../docs/core_catalog/bindings/document.lm2#L119411)

  Разобрать имя PI

  **Результат:** имя PITarget или NULL

  **Форма вызова [`xmlParsePITarget`](../../docs/core_catalog/bindings/document.lm2#L119411):**

  ```lm2
  document\xml\libxml2\xmlParsePITarget(input_ctxt)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  [17] PITarget ::= Имя - (('X' | 'x') ('M' | 'm') ('L' | 'l'))

  </details>

  **Реализация C:** [parser.c:5121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-5121)

  Источник: [parser.c:5109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L5109) · [parserInternals.h:368](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L368)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_02577243029ec963).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParsePubidLiteral`](../../docs/core_catalog/bindings/document.lm2#L119451)

  Разобрать публичный литерал XML

  **Результат:** проанализированный PubidLiteral или NULL.

  **Форма вызова [`xmlParsePubidLiteral`](../../docs/core_catalog/bindings/document.lm2#L119451):**

  ```lm2
  document\xml\libxml2\xmlParsePubidLiteral(input_ctxt)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  [12] PubidLiteral ::= '"' PubidChar* '"' | "'" (PubidChar - "'")* "'"

  </details>

  **Реализация C:** [parser.c:4422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-4422)

  Источник: [parser.c:4410](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L4410) · [parserInternals.h:353](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L353)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_4d87fba215a57bfb).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParseReference`](../../docs/core_catalog/bindings/document.lm2#L119284)

  Анализируйте и обрабатывайте ссылки на сущности в содержимом, в зависимости от интерфейса SAX, это может закончиться вызовом символа(), если это CharRef, предопределенный объект, если нет callback reference(). или если parser было предложено переключиться в этот режим.

  **Форма вызова [`xmlParseReference`](../../docs/core_catalog/bindings/document.lm2#L119284):**

  ```lm2
  document\xml\libxml2\xmlParseReference(input_ctxt)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  Всегда поглощает '&'.

  [67] Reference ::= EntityRef | CharRef

  </details>

  **Реализация C:** [parser.c:7133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-7133)

  Источник: [parser.c:7119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L7119) · [parserInternals.h:428](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L428)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_0239f065fada6152).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParseSDDecl`](../../docs/core_catalog/bindings/document.lm2#L119167)

  Анализ автономного объявления XML

  **Результат:** 1 if standalone="yes"
  0 if standalone="no"
  -2 если автономный атрибут отсутствует или недействителен (отдельное значение -2 означает, что объявление XML найдено, но для автономного атрибута не указано значение).

  **Форма вызова [`xmlParseSDDecl`](../../docs/core_catalog/bindings/document.lm2#L119167):**

  ```lm2
  document\xml\libxml2\xmlParseSDDecl(input_ctxt)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  [32] SDDecl ::= S 'standalone' Eq (("'" ('yes' | 'no') "'") | ('"' ('yes' | 'no')'"'))

  [ VC:  Автономное объявление документа ] TODO Автономное объявление документа должно иметь значение "no", если какие-либо внешние объявления разметки содержат объявления:
  - атрибуты со значениями по умолчанию, если элементы, к которым применяются эти атрибуты, присутствуют в документе без указания значений этих атрибутов, или
  - объекты (кроме amp, lt, gt, apos, quot), если ссылки на эти объекты присутствуют в документе, или
  - атрибуты со значениями, подлежащими нормализации, когда атрибут появляется в документе со значением, которое изменится в результате нормализации, или
  - type элементов с содержимым элемента, если пробелы встречаются непосредственно в любом instance этих type.

  </details>

  **Реализация C:** [parser.c:10168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-10168)

  Источник: [parser.c:10136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L10136) · [parserInternals.h:469](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L469)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_2db342054f4fbacf).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParseStartTag`](../../docs/core_catalog/bindings/document.lm2#L119418)

  Разобрать начальный тег. Всегда потребляет '<'.

  **Результат:** имя элемента проанализировано

  **Форма вызова [`xmlParseStartTag`](../../docs/core_catalog/bindings/document.lm2#L119418):**

  ```lm2
  document\xml\libxml2\xmlParseStartTag(input_ctxt)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  [40] STag ::= '<' Name (S Attribute)* S? '>'

  [ WFC: Unique Att Spec ] Никакое имя атрибута не может появляться более одного раза в одном и том же начальном теге или теге пустого элемента.

  [44] EmptyElemTag ::= '<' Name (S Attribute)* S? '/>'

  [ WFC: Уникальная спецификация атрибута ] Никакое имя атрибута не может появляться более одного раза в одном и том же начальном теге или теге пустого элемента.

  С namespace:

  [NS 8] STag ::= '<' QName (S Attribute)* S? '>'

  [NS 10] EmptyElement ::= '<' QName (S Attribute)* S? '/>'

  </details>

  **Реализация C:** [parser.c:8214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-8214)

  Источник: [parser.c:8186](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L8186) · [parserInternals.h:442](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L442)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_c44e30a3c7322a88).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParseSystemLiteral`](../../docs/core_catalog/bindings/document.lm2#L119458)

  Разобрать литерал XML

  **Результат:** Разобранный SystemLiteral или NULL.

  **Форма вызова [`xmlParseSystemLiteral`](../../docs/core_catalog/bindings/document.lm2#L119458):**

  ```lm2
  document\xml\libxml2\xmlParseSystemLiteral(input_ctxt)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  [11] SystemLiteral ::= ('"' [^"]* '"') | ("'" [^']* "'")

  </details>

  **Реализация C:** [parser.c:4350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-4350)

  Источник: [parser.c:4338](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L4338) · [parserInternals.h:350](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L350)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_76f7f38a71eb7349).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParseTextDecl`](../../docs/core_catalog/bindings/document.lm2#L119290)

  Анализ заголовка объявления XML на наличие внешних объектов.

  **Форма вызова [`xmlParseTextDecl`](../../docs/core_catalog/bindings/document.lm2#L119290):**

  ```lm2
  document\xml\libxml2\xmlParseTextDecl(input_ctxt)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  [77] TextDecl ::= '<?xml' VersionInfo? EncodingDecl S? '?>'

  </details>

  **Реализация C:** [parser.c:6990](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-6990)

  Источник: [parser.c:6980](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L6980) · [parserInternals.h:475](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L475)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_529a9e6de7e49d0f).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParseURI`](../../docs/core_catalog/bindings/document.lm2#L108048)

  Разобрать URI на основе RFC 3986

  **Результат:** недавно построенный xmlURI или NULL в случае ошибки

  **Форма вызова [`xmlParseURI`](../../docs/core_catalog/bindings/document.lm2#L108048):**

  ```lm2
  document\xml\libxml2\xmlParseURI(input_str)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  URI-ссылка = [ absoluteURI | relativeURI ] [ "\#" фрагмент ]

  </details>

  **Реализация C:** [uri.c:995](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Furi.c&lang=ru#line-995)

  Источник: [uri.c:986](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/uri.c#L986) · [uri.h:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/uri.h#L69)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_dc7c0a78eb767e32).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: URI](https://ru.wikipedia.org/wiki/URI) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParseURIRaw`](../../docs/core_catalog/bindings/document.lm2#L108615)

  Разберите URI, но сохраните исходные фрагменты.

  **Результат:** недавно построенный xmlURI или NULL в случае ошибки

  **Форма вызова [`xmlParseURIRaw`](../../docs/core_catalog/bindings/document.lm2#L108615):**

  ```lm2
  document\xml\libxml2\xmlParseURIRaw(input_str input_raw)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  URI-ссылка = URI / относительная-ссылка

  </details>

  **Реализация C:** [uri.c:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Furi.c&lang=ru#line-1026)

  Источник: [uri.c:1016](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/uri.c#L1016) · [uri.h:74](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/uri.h#L74)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_53a5a65b2479f27b).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: URI](https://ru.wikipedia.org/wiki/URI) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParseURIReference`](../../docs/core_catalog/bindings/document.lm2#L116246)

  Разобрать ссылочную string URI на основе RFC 3986  и заполнить соответствующие field structure `uri`.

  **Результат:** 0 или error code

  **Форма вызова [`xmlParseURIReference`](../../docs/core_catalog/bindings/document.lm2#L116246):**

  ```lm2
  document\xml\libxml2\xmlParseURIReference(input_uri input_str)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  URI-ссылка = URI / относительная-ссылка

  </details>

  **Реализация C:** [uri.c:1012](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Furi.c&lang=ru#line-1012)

  Источник: [uri.c:1001](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/uri.c#L1001) · [uri.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/uri.h#L77)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_3aa055129c004ca6).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: URI](https://ru.wikipedia.org/wiki/URI) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParseURISafe`](../../docs/core_catalog/bindings/document.lm2#L108783)

  Разобрать URI на основе RFC 3986

  **Результат:** 0 в случае успеха, error code (обычно 1), если URI недействителен, или -1, если memory allocation не удалось.

  **Форма вызова [`xmlParseURISafe`](../../docs/core_catalog/bindings/document.lm2#L108783):**

  ```lm2
  document\xml\libxml2\xmlParseURISafe(input_str input_uri)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  URI-ссылка = [ absoluteURI | relativeURI ] [ "\#" фрагмент ]

  с: 2.13.0

  </details>

  **Реализация C:** [uri.c:962](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Furi.c&lang=ru#line-962)

  Источник: [uri.c:949](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/uri.c#L949) · [uri.h:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/uri.h#L71)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_65aa8b3144281e62).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: URI](https://ru.wikipedia.org/wiki/URI) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParseVersionInfo`](../../docs/core_catalog/bindings/document.lm2#L119465)

  Разберите версию XML.

  **Результат:** string версии, например. "1.0"

  **Форма вызова [`xmlParseVersionInfo`](../../docs/core_catalog/bindings/document.lm2#L119465):**

  ```lm2
  document\xml\libxml2\xmlParseVersionInfo(input_ctxt)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  [24] VersionInfo ::= S 'version' Eq (' VersionNum ' | " VersionNum ")

  [25] Eq ::= S? '=' S?

  </details>

  **Реализация C:** [parser.c:9976](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-9976)

  Источник: [parser.c:9962](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L9962) · [parserInternals.h:460](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L460)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_2cf8e15e7ded02b1).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParseVersionNum`](../../docs/core_catalog/bindings/document.lm2#L119472)

  Проанализируйте значение версии XML.

  **Результат:** string, дающая номер версии XML или NULL

  **Форма вызова [`xmlParseVersionNum`](../../docs/core_catalog/bindings/document.lm2#L119472):**

  ```lm2
  document\xml\libxml2\xmlParseVersionNum(input_ctxt)
  ```

  <a id="worked-capi_88f00d0f2121579f"></a>
  **Пример на LMX · `xmlParseVersionNum`**

  Сохраним адрес, возвращённый `xmlParseVersionNum`, и проверим его перед обращением к данным.

  ```lm2
  @document\xml\libxml2\XML_DEPRECATED_xmlChar: address document\xml\libxml2\xmlParseVersionNum(ctxt)
  int: hasAddress address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  [26] VersionNum ::= '1.' [0-9]+

  На практике допускается [0-9].[0-9]+  на этом уровне

  </details>

  **Реализация C:** [parser.c:9905](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-9905)

  Источник: [parser.c:9892](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L9892) · [parserInternals.h:457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L457)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_88f00d0f2121579f).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParseXMLDecl`](../../docs/core_catalog/bindings/document.lm2#L119296)

  Анализ заголовка объявления XML

  **Форма вызова [`xmlParseXMLDecl`](../../docs/core_catalog/bindings/document.lm2#L119296):**

  ```lm2
  document\xml\libxml2\xmlParseXMLDecl(input_ctxt)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  [23] XMLDecl ::= '<?xml' VersionInfo EncodingDecl? SDDecl? S? '?>'

  </details>

  **Реализация C:** [parser.c:10230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-10230)

  Источник: [parser.c:10220](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L10220) · [parserInternals.h:472](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L472)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_e464c6d035d88b68).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParserAddNodeInfo`](../../docs/core_catalog/bindings/document.lm2#L114412)

  Вставить информационную record узла в отсортированную последовательность

  **Форма вызова [`xmlParserAddNodeInfo`](../../docs/core_catalog/bindings/document.lm2#L114412):**

  ```lm2
  document\xml\libxml2\xmlParserAddNodeInfo(input_ctxt input_info)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарело: не использовать.

  </details>

  **Реализация C:** [parserInternals.c:3616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-3616)

  Источник: [parserInternals.c:3607](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parserInternals.c#L3607) · [parser.h:1667](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1667)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_d2952b3bd1a9e6eb).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParserError`](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_ac47c1e73e01d28e)

  Устаревшие обработчики ошибок.

  **Форма вызова `xmlParserError`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [error.c:841](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ferror.c&lang=ru#line-841)

  Источник: [xmlerror.h:1016](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlerror.h#L1016) · [xmlerror.h:1020](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlerror.h#L1020)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_ac47c1e73e01d28e).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParserFindNodeInfo`](../../docs/core_catalog/bindings/document.lm2#L114280)

  Информация об узлах.

  **Результат:** pointer блока xmlParserNodeInfo или NULL

  **Форма вызова [`xmlParserFindNodeInfo`](../../docs/core_catalog/bindings/document.lm2#L114280):**

  ```lm2
  document\xml\libxml2\xmlParserFindNodeInfo(input_ctxt input_node)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Найдите информационную структуру узла синтаксического анализатора для данного узла.

  устарело: не использовать.

  </details>

  **Реализация C:** [parserInternals.c:3515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-3515)

  Источник: [parserInternals.c:3505](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parserInternals.c#L3505) · [parser.h:1648](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1648)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_00c4de00582d642c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParserFindNodeInfoIndex`](../../docs/core_catalog/bindings/document.lm2#L114616)

  Найдите index, по которому находится или должна находиться информационная record для данного узла в отсортированной последовательности.

  **Результат:** длинный, указывающий положение record

  **Форма вызова [`xmlParserFindNodeInfoIndex`](../../docs/core_catalog/bindings/document.lm2#L114616):**

  ```lm2
  document\xml\libxml2\xmlParserFindNodeInfoIndex(input_seq input_node)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарело: не использовать.

  </details>

  **Реализация C:** [parserInternals.c:3576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-3576)

  Источник: [parserInternals.c:3565](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parserInternals.c#L3565) · [parser.h:1663](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1663)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_1e2b46f1ad5c948c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParserGetDirectory`](../../docs/core_catalog/bindings/document.lm2#L107946)

  найдите каталог для этого файла

  **Результат:** новая выделенная string, содержащая каталог, или NULL.

  **Форма вызова [`xmlParserGetDirectory`](../../docs/core_catalog/bindings/document.lm2#L107946):**

  ```lm2
  document\xml\libxml2\xmlParserGetDirectory(input_filename)
  ```

  **Реализация C:** [xmlIO.c:2712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=ru#line-2712)

  Источник: [xmlIO.c:2705](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlIO.c#L2705) · [xmlIO.h:237](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlIO.h#L237)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_7cf98ca3553ff1ea).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParserHandlePEReference`](../../docs/core_catalog/bindings/document.lm2#L119302)

  [69] PEReference ::= '%' Имя ';'

  **Форма вызова [`xmlParserHandlePEReference`](../../docs/core_catalog/bindings/document.lm2#L119302):**

  ```lm2
  document\xml\libxml2\xmlParserHandlePEReference(input_ctxt)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  [ WFC: No Recursion ] Анализируемая сущность не должна содержать рекурсивную ссылку на себя ни прямо, ни косвенно.

  [ WFC: Объявленный объект ] В документе без DTD документ только с внутренним подмножеством DTD, который не содержит ссылок на объект parameter, или документ с "standalone='yes'", ... ... объявление объекта parameter должно предшествовать любой ссылке на него...

  [ VC: Объект объявлен ]
  В документе с внешним подмножеством или объектами внешних parameter с "standalone='no'", ... ... объявление объекта parameter должно предшествовать любой ссылке на него...

  [ WFC: В DTD ] Ссылки на объекты parameter могут появляться только в DTD.
  примечание: вводящее в заблуждение, но это решено.

  В текущем input stream может быть обнаружен PEReference, обработка выполняется в соответствии с http://www.w3.org/TR/REC-xml#entproc, т.е.
  - Включено в литералы значений объекта.
  - Включено в качестве ссылки на объект parameter в DTD.

  </details>

  **Реализация C:** [parser.c:2779](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-2779)

  Источник: [parser.c:2746](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L2746) · [parserInternals.h:519](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L519)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_1ff42efb51dbfc52).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParserPrintFileContext`](../../docs/core_catalog/bindings/document.lm2#L118195)

  Отображает текущий context во входном содержимом для отчета об ошибках.

  **Форма вызова [`xmlParserPrintFileContext`](../../docs/core_catalog/bindings/document.lm2#L118195):**

  ```lm2
  document\xml\libxml2\xmlParserPrintFileContext(input_input)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарел: используйте #xmlFormatError.

  </details>

  **Реализация C:** [error.c:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ferror.c&lang=ru#line-396)

  Источник: [error.c:387](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/error.c#L387) · [xmlerror.h:1039](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlerror.h#L1039)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_551a7e16045e4909).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParserPrintFileInfo`](../../docs/core_catalog/bindings/document.lm2#L118201)

  Отображает связанную информацию о файле и строке для текущего ввода.

  **Форма вызова [`xmlParserPrintFileInfo`](../../docs/core_catalog/bindings/document.lm2#L118201):**

  ```lm2
  document\xml\libxml2\xmlParserPrintFileInfo(input_input)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарел: используйте #xmlFormatError.

  </details>

  **Реализация C:** [error.c:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ferror.c&lang=ru#line-339)

  Источник: [error.c:329](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/error.c#L329) · [xmlerror.h:1037](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlerror.h#L1037)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_509b64add39e734a).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParserWarning`](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_761414720c44c260)

  **Форма вызова `xmlParserWarning`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [error.c:865](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ferror.c&lang=ru#line-865)

  Источник: [xmlerror.h:1024](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlerror.h#L1024)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_761414720c44c260).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlPopInput`](../../docs/core_catalog/bindings/document.lm2#L119312)

  **Результат:** текущий xmlChar в context parser

  **Форма вызова [`xmlPopInput`](../../docs/core_catalog/bindings/document.lm2#L119312):**

  ```lm2
  document\xml\libxml2\xmlPopInput(input_ctxt)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  </details>

  **Реализация C:** [parser.c:2517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-2517)

  Источник: [parser.c:2510](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L2510) · [parserInternals.h:315](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L315)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_74de7ac24dc91bc4).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlPushInput`](../../docs/core_catalog/bindings/document.lm2#L114294)

  Поместите input stream в stack.

  **Результат:** -1 в случае ошибки или index во входном stack

  **Форма вызова [`xmlPushInput`](../../docs/core_catalog/bindings/document.lm2#L114294):**

  ```lm2
  document\xml\libxml2\xmlPushInput(input_ctxt input_input)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  </details>

  **Реализация C:** [parser.c:2538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-2538)

  Источник: [parser.c:2528](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L2528) · [parserInternals.h:311](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L311)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_24a3a0894360b599).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSkipBlankChars`](../../docs/core_catalog/bindings/document.lm2#L119174)

  другие товары, используемые parser.c и parserInternals.

  **Результат:** количество пропущенных пробелов

  **Форма вызова [`xmlSkipBlankChars`](../../docs/core_catalog/bindings/document.lm2#L119174):**

  ```lm2
  document\xml\libxml2\xmlSkipBlankChars(input_ctxt)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Пропустить пробелы во input stream.

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  </details>

  **Реализация C:** [parser.c:2355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-2355)

  Источник: [parser.c:2346](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L2346) · [parserInternals.h:509](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L509)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_4422bd515303a3cd).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlStringCurrentChar`](../../docs/core_catalog/bindings/document.lm2#L114038)

  **Форма вызова [`xmlStringCurrentChar`](../../docs/core_catalog/bindings/document.lm2#L114038):**

  ```lm2
  document\xml\libxml2\xmlStringCurrentChar(input_ctxt input_cur input_len)
  ```

  **Реализация C:** [parserInternals.c:1062](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-1062)

  Источник: [parserInternals.h:515](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L515)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_7a0b98516e33ee23).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

### Кодировки, входные буферы и параметры

| Аргументы | Назначение и использование |
| --- | --- |
| `ctxt`, `cur` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `filename`, `buffer`, `size`, `enc`, `fd`, `len`, `encoding` | Файл/URI, дескриптор или порция исходных байтов с длиной. Encoding задаёт кодировку, options — режим разбора; terminate завершает push-поток. |
| `handler` | SAX и I/O-обработчики с пользовательским состоянием. Err/warn/serror получают диагностику; ioread/ioclose обслуживают открытый источник. |
| `flags`, `input`, `out`, `handler`, `size`, `enc`, `len`, `encoding` | Входной буфер, преобразователь кодировки и настройки парсера. Flags/feature выбирают возможность, limit задаёт соответствующий предел обработки. |

- [`document\xml\xmlByteConsumed`](../../docs/core_catalog/bindings/document.lm2#L119188)

  Эта function предоставляет текущий index parser относительно начала текущего объекта. Эта function вычисляется в byte, начиная с нуля и заканчивая размером файла в byte при анализе файла. function имеет постоянную стоимость, если вход UTF-8 , но может быть дорогостоящей, если выполняется на входе, отличном от UTF-8 .

  **Результат:** index в byte от начала объекта или -1, если index не удалось вычислить.

  **Форма вызова [`xmlByteConsumed`](../../docs/core_catalog/bindings/document.lm2#L119188):**

  ```lm2
  document\xml\libxml2\xmlByteConsumed(input_ctxt)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарело: не использовать.

  </details>

  **Реализация C:** [encoding.c:2223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fencoding.c&lang=ru#line-2223)

  Источник: [encoding.c:2208](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/encoding.c#L2208) · [parser.h:1685](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1685)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_5124a013d336b311).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCheckLanguageID`](../../docs/core_catalog/bindings/document.lm2#L117697)

  Проверяет, что значение соответствует продукции LanguageID:

  **Результат:** 1, если правильно, 0, в противном случае.

  **Форма вызова [`xmlCheckLanguageID`](../../docs/core_catalog/bindings/document.lm2#L117697):**

  ```lm2
  document\xml\libxml2\xmlCheckLanguageID(input_lang)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  примечание: это несколько устарело, эти правила грамматики были удалены из второго издания XML.

  [33] LanguageID ::= Langcode ('-' Subcode)*
  [34] Langcode ::= ISO639Code |  IanaCode |  UserCode
  [35] ISO639Code ::= ([a-z] | [A-Z]) ([a-z] | [A-Z])
  [36] IanaCode ::= ('i' | 'I') '-' ([a-z] | [A-Z])+
  [37] UserCode ::= ('x' | 'X') '-' ([a-z] | [A-Z])+
  [38] Subcode ::= ([a-z] | [A-Z])+

  Текущий REC ссылается на преемников RFC 1766, , в настоящее время 5646

  http://www.rfc-editor.org/rfc/rfc5646.txt

  langtag       = language
  ["-" script]
  ["-" region]
  *("-" variant)
  *("-" extension)
  ["-" privateuse]
  language      = 2*3ALPHA            ; shortest ISO 639 code
  ["-" extlang]       ; sometimes followed by
  ; extended language subtags
  / 4ALPHA              ; or reserved for future use
  / 5*8ALPHA            ; or registered language subtag

  extlang       = 3ALPHA              ; selected ISO 639 codes
  *2("-" 3ALPHA)      ; permanently reserved

  script        = 4ALPHA              ; ISO 15924 code

  region        = 2ALPHA              ; ISO 3166-1 code
  / 3DIGIT              ; UN M.49 code

  variant       = 5*8alphanum         ; registered variants
  / (DIGIT 3alphanum)

  extension     = singleton 1*("-" (2*8alphanum))

  ; Single alphanumerics
  ; "x" reserved for private use
  singleton     = DIGIT               ; 0 - 9
  / %x41-57             ; A - W
  / %x59-5A             ; Y - Z
  / %x61-77             ; a - w
  / %x79-7A             ; y - z

  звучит правильно, все еще разрешать нерегулярные i-xxx IANA и коды пользователей. Анализатор ниже не пытается справиться с расширением или частным использованием, которые могут быть добавлены, но в любом случае они несовместимы.

  </details>

  **Реализация C:** [parser.c:1303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-1303)

  Источник: [parser.c:1243](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L1243) · [parserInternals.h:521](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L521)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_9078109d94fd1820).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCheckThreadLocalStorage`](../../docs/core_catalog/bindings/document.lm2#L117081)

  Проверьте, можно ли выделить thread-local storage.

  **Результат:** 0 в случае успеха или -1, если memory allocation не удалось. Неудачное распределение сигнализирует о типично фатальной и невосстановимой ситуации нехватки memory. В этом случае не вызывайте никаких библиотечных function.

  **Форма вызова [`xmlCheckThreadLocalStorage`](../../docs/core_catalog/bindings/document.lm2#L117081):**

  ```lm2
  document\xml\libxml2\xmlCheckThreadLocalStorage()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  В кроссплатформенном коде, работающем в многопоточных средах, эту function следует вызывать один раз в каждом thread перед вызовом других библиотечных function, чтобы убедиться, что локальная память thread выделена правильно.

  с: 2.12.0

  </details>

  **Реализация C:** [globals.c:773](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fglobals.c&lang=ru#line-773)

  Источник: [globals.c:759](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/globals.c#L759) · [threads.h:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/threads.h#L32)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_cdeb5dc85cc14de9).

  **По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCleanupGlobals`](../../docs/core_catalog/bindings/document.lm2#L116990)

  **Форма вызова [`xmlCleanupGlobals`](../../docs/core_catalog/bindings/document.lm2#L116990):**

  ```lm2
  document\xml\libxml2\xmlCleanupGlobals()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарела: эта function не используется. Вызовите #xmlCleanupParser, чтобы освободить глобальное состояние, но увидите там предупреждения. #xmlCleanupParser следует вызывать только один раз при выходе из программы. В большинстве случаев у вас вообще нет function очистки вызовов.

  </details>

  **Реализация C:** [globals.c:378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fglobals.c&lang=ru#line-378)

  Источник: [globals.c:372](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/globals.c#L372) · [parser.h:1388](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1388)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_2821737dc28b3c8a).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCleanupParser`](../../docs/core_catalog/bindings/document.lm2#L117256)

  Свободное распределение глобальной memory.

  **Форма вызова [`xmlCleanupParser`](../../docs/core_catalog/bindings/document.lm2#L117256):**

  ```lm2
  document\xml\libxml2\xmlCleanupParser()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function названа несколько ошибочно. Он не очищает состояние parser, но освобождает глобальную memory, выделенную различными компонентами библиотеки.

  Поскольку очистка 2.9.11,  выполняется автоматически на большинстве платформ, ручная очистка вообще не требуется. Сюда входят все compiler и платформы, поддерживающие атрибуты деструктора в стиле GCC, а также библиотеки DLL Windows.

  Эту function следует использовать только во избежание ложных срабатываний от
  средства проверки утечек memory, если автоматическая очистка невозможна, например, со статическими сборками на MSVC.

  предупреждение: xmlCleanupParser не является thread-safe. Если эта function вызывается и все thread, которые могут вызывать libxml2, все еще выполняются, вероятно, произойдет повреждение memory.

  После вызова этой function не должно выполняться никаких вызовов библиотеки (из любого thread). В общем, *эту function следует вызывать только непосредственно перед завершением всего процесса.* Слишком ранний вызов этой function
  приведет к повреждению memory.

  </details>

  **Реализация C:** [threads.c:443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fthreads.c&lang=ru#line-443)

  Источник: [threads.c:417](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/threads.c#L417) · [parser.h:1382](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1382)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_5dae972afa3af06b).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCleanupThreads`](../../docs/core_catalog/bindings/document.lm2#L117001)

  **Форма вызова [`xmlCleanupThreads`](../../docs/core_catalog/bindings/document.lm2#L117001):**

  ```lm2
  document\xml\libxml2\xmlCleanupThreads()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарела: эта function не используется. Вызовите #xmlCleanupParser, чтобы освободить глобальное состояние, но увидите там предупреждения. #xmlCleanupParser следует вызывать только один раз при выходе из программы. В большинстве случаев у вас вообще нет function очистки вызовов.

  </details>

  **Реализация C:** [threads.c:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fthreads.c&lang=ru#line-325)

  Источник: [threads.c:318](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/threads.c#L318) · [threads.h:64](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/threads.h#L64)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_dc1b3059b331af7f).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlClearNodeInfoSeq`](../../docs/core_catalog/bindings/document.lm2#L119673)

  Очистить (освободить memory и повторно инициализировать) последовательность информации об узле.

  **Форма вызова [`xmlClearNodeInfoSeq`](../../docs/core_catalog/bindings/document.lm2#L119673):**

  ```lm2
  document\xml\libxml2\xmlClearNodeInfoSeq(input_seq)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарело: не использовать.

  </details>

  **Реализация C:** [parserInternals.c:3556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-3556)

  Источник: [parserInternals.c:3548](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parserInternals.c#L3548) · [parser.h:1660](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1660)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_9dbc16cd9df1dd90).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCopyChar`](../../docs/core_catalog/bindings/document.lm2#L109083)

  **Форма вызова [`xmlCopyChar`](../../docs/core_catalog/bindings/document.lm2#L109083):**

  ```lm2
  document\xml\libxml2\xmlCopyChar(input_len input_out input_val)
  ```

  **Реализация C:** [parserInternals.c:1129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-1129)

  Источник: [parserInternals.h:533](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L533)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_eb38d2c96f982aee).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCopyCharMultiByte`](../../docs/core_catalog/bindings/document.lm2#L111364)

  добавить значение char в array

  **Результат:** записано число xmlChar

  **Форма вызова [`xmlCopyCharMultiByte`](../../docs/core_catalog/bindings/document.lm2#L111364):**

  ```lm2
  document\xml\libxml2\xmlCopyCharMultiByte(input_out input_val)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  </details>

  **Реализация C:** [parserInternals.c:1086](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-1086)

  Источник: [parserInternals.c:1076](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parserInternals.c#L1076) · [parserInternals.h:530](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L530)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_685c16ae92e5f2e8).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlDOMWrapFreeCtxt`](../../docs/core_catalog/bindings/document.lm2#L118434)

  Освобождает context оболочки DOM.

  **Форма вызова [`xmlDOMWrapFreeCtxt`](../../docs/core_catalog/bindings/document.lm2#L118434):**

  ```lm2
  document\xml\libxml2\xmlDOMWrapFreeCtxt(input_ctxt)
  ```

  **Реализация C:** [tree.c:6950](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-6950)

  Источник: [tree.c:6944](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L6944) · [tree.h:1435](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1435)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_fc08511190d7549c).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlDOMWrapNewCtxt`](../../docs/core_catalog/bindings/document.lm2#L117169)

  DOM-вспомогательные function-обертки.

  **Результат:** xmlDOMWrapCtxt или NULL в случае внутренней ошибки.

  **Форма вызова [`xmlDOMWrapNewCtxt`](../../docs/core_catalog/bindings/document.lm2#L117169):**

  ```lm2
  document\xml\libxml2\xmlDOMWrapNewCtxt()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Выделяет и инициализирует новый context-оболочки DOM.

  </details>

  **Реализация C:** [tree.c:6933](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-6933)

  Источник: [tree.c:6927](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L6927) · [tree.h:1429](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1429)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_15b14901d93f568f).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlDllMain`](../../docs/core_catalog/bindings/document.lm2#L109812)

  **Форма вызова [`xmlDllMain`](../../docs/core_catalog/bindings/document.lm2#L109812):**

  ```lm2
  document\xml\libxml2\xmlDllMain(input_hinstDLL input_fdwReason input_lpvReserved)
  ```

  Источник: [threads.h:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/threads.h#L70)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_d610fbd39738b99e).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlFreeInputStream`](../../docs/core_catalog/bindings/document.lm2#L119652)

  Освободите input stream.

  **Форма вызова [`xmlFreeInputStream`](../../docs/core_catalog/bindings/document.lm2#L119652):**

  ```lm2
  document\xml\libxml2\xmlFreeInputStream(input_input)
  ```

  **Реализация C:** [parserInternals.c:1768](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-1768)

  Источник: [parserInternals.c:1762](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parserInternals.c#L1762) · [parserInternals.h:317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L317)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_ba50164d1a5d0705).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlFreeMutex`](../../docs/core_catalog/bindings/document.lm2#L118843)

  Освободите mutex.

  **Форма вызова [`xmlFreeMutex`](../../docs/core_catalog/bindings/document.lm2#L118843):**

  ```lm2
  document\xml\libxml2\xmlFreeMutex(input_tok)
  ```

  **Реализация C:** [threads.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fthreads.c&lang=ru#line-108)

  Источник: [threads.c:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/threads.c#L102) · [threads.h:41](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/threads.h#L41)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_896f6b2835214e7d).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlFreeRMutex`](../../docs/core_catalog/bindings/document.lm2#L119748)

  Используется для освобождения ресурсов, связанных с реентерабельным mutex.

  **Форма вызова [`xmlFreeRMutex`](../../docs/core_catalog/bindings/document.lm2#L119748):**

  ```lm2
  document\xml\libxml2\xmlFreeRMutex(input_tok)
  ```

  **Реализация C:** [threads.c:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fthreads.c&lang=ru#line-219)

  Источник: [threads.c:212](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/threads.c#L212) · [threads.h:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/threads.h#L50)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_26549aeba6394ce6).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlHasFeature`](../../docs/core_catalog/bindings/document.lm2#L121081)

  Проверяет, была ли скомпилирована библиотека с заданной функцией.

  **Результат:** ноль (0), если функция не существует или запрошена неизвестная функция, в противном случае ненулевое значение.

  **Форма вызова [`xmlHasFeature`](../../docs/core_catalog/bindings/document.lm2#L121081):**

  ```lm2
  document\xml\libxml2\xmlHasFeature(input_feature)
  ```

  <a id="worked-capi_526e0055397c2431"></a>
  **Пример на LMX · `xmlHasFeature`**

  Сверим ответ `xmlHasFeature` с контрольным значением `expected` того же типа.

  ```lm2
  int: observed document\xml\libxml2\xmlHasFeature(feature)
  int: matches observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация C:** [parser.c:495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-495)

  Источник: [parser.c:487](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L487) · [parser.h:2156](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L2156)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_526e0055397c2431).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlInputSetEncodingHandler`](../../docs/core_catalog/bindings/document.lm2#L114602)

  Используйте обработчик кодирования для декодирования входных данных.

  **Результат:** код xmlParserErrors.

  **Форма вызова [`xmlInputSetEncodingHandler`](../../docs/core_catalog/bindings/document.lm2#L114602):**

  ```lm2
  document\xml\libxml2\xmlInputSetEncodingHandler(input_input input_handler)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Закрывает обработчик при ошибке.

  </details>

  **Реализация C:** [parserInternals.c:1352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-1352)

  Источник: [parserInternals.c:1342](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parserInternals.c#L1342) · [parser.h:2071](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L2071)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_41a104c4b967de4a).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlIsLetter`](../../docs/core_catalog/bindings/document.lm2#L108166)

  Проверьте, разрешен ли персонаж постановкой

  **Результат:** 0, если нет, в противном случае ненулевое значение

  **Форма вызова [`xmlIsLetter`](../../docs/core_catalog/bindings/document.lm2#L108166):**

  ```lm2
  document\xml\libxml2\xmlIsLetter(input_c)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  ```
  [84] Letter ::= BaseChar | Ideographic
  ```

  </details>

  **Реализация C:** [parserInternals.c:584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-584)

  Источник: [parserInternals.c:571](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parserInternals.c#L571) · [parserInternals.h:256](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L256)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_0dc151dc35bd3404).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlKeepBlanksDefault`](../../docs/core_catalog/bindings/document.lm2#L108285)

  Установите и верните предыдущее значение для поддержки текстовых узлов с пробелами по умолчанию.

  **Результат:** последнее значение 0 для отсутствия замены, 1 для замены.

  **Форма вызова [`xmlKeepBlanksDefault`](../../docs/core_catalog/bindings/document.lm2#L108285):**

  ```lm2
  document\xml\libxml2\xmlKeepBlanksDefault(input_val)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарело: используйте современные параметры API с XML_PARSE_NOBLANKS.

  </details>

  **Реализация C:** [parserInternals.c:3731](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-3731)

  Источник: [parserInternals.c:3721](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parserInternals.c#L3721) · [parser.h:1417](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1417)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_1f0b12d39cc8555e).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlLineNumbersDefault`](../../docs/core_catalog/bindings/document.lm2#L108294)

  **Форма вызова [`xmlLineNumbersDefault`](../../docs/core_catalog/bindings/document.lm2#L108294):**

  ```lm2
  document\xml\libxml2\xmlLineNumbersDefault(input_val)
  ```

  **Реализация C:** [parserInternals.c:3700](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-3700)

  Источник: [parser.h:1425](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1425)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_e4e559cb414fb609).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlLockLibrary`](../../docs/core_catalog/bindings/document.lm2#L117274)

  #xmlLockLibrary используется для снятия повторной lock библиотеки libxml2.

  **Форма вызова [`xmlLockLibrary`](../../docs/core_catalog/bindings/document.lm2#L117274):**

  ```lm2
  document\xml\libxml2\xmlLockLibrary()
  ```

  **Реализация C:** [threads.c:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fthreads.c&lang=ru#line-294)

  Источник: [threads.c:289](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/threads.c#L289) · [threads.h:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/threads.h#L59)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_423cc3f828f6f46f).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlMutexLock`](../../docs/core_catalog/bindings/document.lm2#L118849)

  #xmlMutexLock используется для lock token libxml2.

  **Форма вызова [`xmlMutexLock`](../../docs/core_catalog/bindings/document.lm2#L118849):**

  ```lm2
  document\xml\libxml2\xmlMutexLock(input_tok)
  ```

  **Реализация C:** [threads.c:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fthreads.c&lang=ru#line-123)

  Источник: [threads.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/threads.c#L117) · [threads.h:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/threads.h#L37)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_44c9f078d73c74f5).

  **По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlMutexUnlock`](../../docs/core_catalog/bindings/document.lm2#L118855)

  #xmlMutexUnlock используется для разблокировки token libxml2.

  **Форма вызова [`xmlMutexUnlock`](../../docs/core_catalog/bindings/document.lm2#L118855):**

  ```lm2
  document\xml\libxml2\xmlMutexUnlock(input_tok)
  ```

  **Реализация C:** [threads.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fthreads.c&lang=ru#line-145)

  Источник: [threads.c:139](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/threads.c#L139) · [threads.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/threads.h#L39)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_ffd88a243a1e107b).

  **По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNewIOInputStream`](../../docs/core_catalog/bindings/document.lm2#L114347)

  Создайте новую structure input stream, инкапсулирующую `input` в stream, подходящий для анализатора.

  **Результат:** новый input stream или NULL

  **Форма вызова [`xmlNewIOInputStream`](../../docs/core_catalog/bindings/document.lm2#L114347):**

  ```lm2
  document\xml\libxml2\xmlNewIOInputStream(input_ctxt input_input input_enc)
  ```

  **Реализация C:** [parserInternals.c:2193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-2193)

  Источник: [parserInternals.c:2183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parserInternals.c#L2183) · [parser.h:1644](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1644)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_2fe969ac4644c1b8).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNewInputFromFd`](../../docs/core_catalog/bindings/document.lm2#L108743)

  Создает новый ввод синтаксического анализатора для чтения из file descriptor.

  **Результат:** новый ввод синтаксического анализатора или NULL, если memory allocation не удалось.

  **Форма вызова [`xmlNewInputFromFd`](../../docs/core_catalog/bindings/document.lm2#L108743):**

  ```lm2
  document\xml\libxml2\xmlNewInputFromFd(input_url input_fd input_flags)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  `url` используется в качестве основы для разрешения внешних объектов и для отчетов об ошибках.

  `fd` закрывается после завершения анализа.

  Поддерживаемые `flags` — XML_INPUT_UNZIP для автоматического распаковывания данных. Эта функция устарела и будет удалена в будущем выпуске.

  с: 2.14.0

  </details>

  **Реализация C:** [parserInternals.c:2016](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-2016)

  Источник: [parserInternals.c:1996](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parserInternals.c#L1996) · [parser.h:2065](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L2065)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_52b9a3e59feae6fa).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNewInputFromFile`](../../docs/core_catalog/bindings/document.lm2#L113668)

  Создайте новый input stream на основе файла или URL.

  **Результат:** новый input stream или NULL в случае ошибки

  **Форма вызова [`xmlNewInputFromFile`](../../docs/core_catalog/bindings/document.lm2#L113668):**

  ```lm2
  document\xml\libxml2\xmlNewInputFromFile(input_ctxt input_filename)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  В отличие от внешнего loader объектов по умолчанию, эта function не использует каталоги XML.

  устарел: используйте #xmlNewInputFromUrl.

  </details>

  **Реализация C:** [parserInternals.c:2505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-2505)

  Источник: [parserInternals.c:2492](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parserInternals.c#L2492) · [parserInternals.h:319](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L319)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_21aae1c35d76d07a).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNewInputFromIO`](../../docs/core_catalog/bindings/document.lm2#L108956)

  **Форма вызова [`xmlNewInputFromIO`](../../docs/core_catalog/bindings/document.lm2#L108956):**

  ```lm2
  document\xml\libxml2\xmlNewInputFromIO(input_url input_ioRead input_ioClose input_ioCtxt input_flags)
  ```

  **Реализация C:** [parserInternals.c:2091](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-2091)

  Источник: [parser.h:2067](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L2067)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_3f0b56fbcb92f06e).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNewInputFromMemory`](../../docs/core_catalog/bindings/document.lm2#L108511)

  Создает новый ввод синтаксического анализатора для чтения из области memory.

  **Результат:** новый ввод синтаксического анализатора или NULL, если memory allocation не удалось.

  **Форма вызова [`xmlNewInputFromMemory`](../../docs/core_catalog/bindings/document.lm2#L108511):**

  ```lm2
  document\xml\libxml2\xmlNewInputFromMemory(input_url input_mem input_size input_flags)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  `url` используется в качестве основы для разрешения внешних объектов и для отчетов об ошибках.

  Если установлен flag XML_INPUT_BUF_STATIC, область memory должна оставаться неизменной до завершения синтаксического анализа. Это позволит избежать временных копий.

  Если установлен flag XML_INPUT_BUF_ZERO_TERMINATED, область memory должна содержать нулевой byte после buffer в позиции `size`.
  Это позволит избежать временных копий.

  с: 2.14.0

  </details>

  **Реализация C:** [parserInternals.c:1891](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-1891)

  Источник: [parserInternals.c:1868](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parserInternals.c#L1868) · [parser.h:2059](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L2059)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_25694607fddf3ebe).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNewInputFromString`](../../docs/core_catalog/bindings/document.lm2#L108493)

  Создает новый вход синтаксического анализатора для чтения из string с нулевым завершением.

  **Результат:** новый ввод синтаксического анализатора или NULL, если memory allocation не удалось.

  **Форма вызова [`xmlNewInputFromString`](../../docs/core_catalog/bindings/document.lm2#L108493):**

  ```lm2
  document\xml\libxml2\xmlNewInputFromString(input_url input_str input_flags)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  `url` используется в качестве основы для разрешения внешних объектов и для отчетов об ошибках.

  Если установлен flag XML_INPUT_BUF_STATIC, string должна оставаться неизменной до завершения анализа. Это позволит избежать временных копий.

  с: 2.14.0

  </details>

  **Реализация C:** [parserInternals.c:1953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-1953)

  Источник: [parserInternals.c:1935](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parserInternals.c#L1935) · [parser.h:2062](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L2062)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_2935db306355da34).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNewInputFromUrl`](../../docs/core_catalog/bindings/document.lm2#L108972)

  Новый вход API

  **Результат:** код xmlParserErrors.

  **Форма вызова [`xmlNewInputFromUrl`](../../docs/core_catalog/bindings/document.lm2#L108972):**

  ```lm2
  document\xml\libxml2\xmlNewInputFromUrl(input_url input_flags input_out)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Создайте новый input stream на основе файла или URL.

  flag XML_INPUT_UNZIP разрешает распаковку.

  flag XML_INPUT_NETWORK разрешает доступ к сети.

  Следующие loader ресурсов будут вызваны, если они были зарегистрированы (в порядке приоритета):

  - набор #xmlParserInputBufferCreateFilenameFunc для каждой нити с
  #xmlParserInputBufferCreateFilenameDefault (устарело)
  - loader по умолчанию, который вернет
  - результат соответствующего глобального входного callback, установленного с помощью
  #xmlRegisterInputCallbacks (устарело)
  - файл, открытый из файловой системы, с автоматическим обнаружением сжатых файлов, если встроена поддержка.

  с: 2.14.0

  </details>

  **Реализация C:** [parserInternals.c:2446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-2446)

  Источник: [parserInternals.c:2420](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parserInternals.c#L2420) · [parser.h:2051](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L2051)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_8f05b17feba362f1).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNewInputStream`](../../docs/core_catalog/bindings/document.lm2#L119566)

  Создайте новую structure input stream.

  **Результат:** новый input stream или NULL

  **Форма вызова [`xmlNewInputStream`](../../docs/core_catalog/bindings/document.lm2#L119566):**

  ```lm2
  document\xml\libxml2\xmlNewInputStream(input_ctxt)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарело: используйте #xmlNewInputFromUrl или аналогичные function.

  </details>

  **Реализация C:** [parserInternals.c:1789](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-1789)

  Источник: [parserInternals.c:1780](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parserInternals.c#L1780) · [parserInternals.h:322](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L322)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_e92b5e6dc0cced36).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNewMutex`](../../docs/core_catalog/bindings/document.lm2#L117189)

  #xmlNewMutex используется для выделения структуры token libxml2 для использования при синхронизации доступа к данным.

  **Результат:** новый простой pointer mutex или NULL в случае ошибки

  **Форма вызова [`xmlNewMutex`](../../docs/core_catalog/bindings/document.lm2#L117189):**

  ```lm2
  document\xml\libxml2\xmlNewMutex()
  ```

  **Реализация C:** [threads.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fthreads.c&lang=ru#line-74)

  Источник: [threads.c:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/threads.c#L67) · [threads.h:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/threads.h#L35)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_bfc634087b6dd4c5).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNewRMutex`](../../docs/core_catalog/bindings/document.lm2#L117210)

  Используется для выделения реентерабельного mutex для использования при синхронизации доступа к данным. token_r — это повторная lock, поэтому она полезна для синхронизации доступа к structure данных, которыми можно манипулировать рекурсивно.

  **Результат:** новый реентерабельный pointer mutex или NULL в случае ошибки

  **Форма вызова [`xmlNewRMutex`](../../docs/core_catalog/bindings/document.lm2#L117210):**

  ```lm2
  document\xml\libxml2\xmlNewRMutex()
  ```

  **Реализация C:** [threads.c:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fthreads.c&lang=ru#line-184)

  Источник: [threads.c:175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/threads.c#L175) · [threads.h:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/threads.h#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_95f615d08066fd90).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNewStringInputStream`](../../docs/core_catalog/bindings/document.lm2#L113912)

  input stream.

  **Результат:** новый input stream

  **Форма вызова [`xmlNewStringInputStream`](../../docs/core_catalog/bindings/document.lm2#L113912):**

  ```lm2
  document\xml\libxml2\xmlNewStringInputStream(input_ctxt input_buffer)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Создайте новый input stream на основе buffer memory.

  устарел: используйте #xmlNewInputFromString.

  </details>

  **Реализация C:** [parserInternals.c:2265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-2265)

  Источник: [parserInternals.c:2255](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parserInternals.c#L2255) · [parserInternals.h:294](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L294)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_d09217854fd86464).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlPedanticParserDefault`](../../docs/core_catalog/bindings/document.lm2#L108301)

  Установите и верните предыдущее значение для включения педантичных предупреждений.

  **Результат:** последнее значение 0 для отсутствия замены, 1 для замены.

  **Форма вызова [`xmlPedanticParserDefault`](../../docs/core_catalog/bindings/document.lm2#L108301):**

  ```lm2
  document\xml\libxml2\xmlPedanticParserDefault(input_val)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарело: используйте современные параметры API с XML_PARSE_PEDANTIC.

  </details>

  **Реализация C:** [parserInternals.c:3683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-3683)

  Источник: [parserInternals.c:3673](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parserInternals.c#L3673) · [parser.h:1422](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1422)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_9cf527b7bee86fd6).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlRMutexLock`](../../docs/core_catalog/bindings/document.lm2#L119754)

  #xmlRMutexLock используется для lock libxml2 token_r.

  **Форма вызова [`xmlRMutexLock`](../../docs/core_catalog/bindings/document.lm2#L119754):**

  ```lm2
  document\xml\libxml2\xmlRMutexLock(input_tok)
  ```

  **Реализация C:** [threads.c:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fthreads.c&lang=ru#line-233)

  Источник: [threads.c:227](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/threads.c#L227) · [threads.h:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/threads.h#L46)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_ef2b5f08ed853ab0).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlRMutexUnlock`](../../docs/core_catalog/bindings/document.lm2#L119759)

  **Форма вызова [`xmlRMutexUnlock`](../../docs/core_catalog/bindings/document.lm2#L119759):**

  ```lm2
  document\xml\libxml2\xmlRMutexUnlock(input_tok)
  ```

  **Реализация C:** [threads.c:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fthreads.c&lang=ru#line-265)

  Источник: [threads.h:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/threads.h#L48)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_4e2146339002990b).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlRecoverDoc`](../../docs/core_catalog/bindings/document.lm2#L117653)

  Режим восстановления

  **Результат:** результирующее дерево документов или NULL в случае неудачи

  **Форма вызова [`xmlRecoverDoc`](../../docs/core_catalog/bindings/document.lm2#L117653):**

  ```lm2
  document\xml\libxml2\xmlRecoverDoc(input_cur)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Разберите документ XML в memory и постройте дерево.
  В случае, если документ имеет некорректный формат, в любом случае предпринимается попытка построить дерево.

  Эта function использует устаревшие глобальные переменные для установки параметров синтаксического анализатора, которые по умолчанию равны XML_PARSE_NODICT | XML_PARSE_RECOVER..

  устарел: используйте #xmlReadDoc с XML_PARSE_RECOVER.

  </details>

  **Реализация C:** [parser.c:12596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-12596)

  Источник: [parser.c:12581](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L12581) · [parser.h:1450](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1450)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_632eac82877d0a2a).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlRecoverFile`](../../docs/core_catalog/bindings/document.lm2#L107935)

  Разберите файл XML и постройте дерево. Автоматическая поддержка сжатых документов ZLIB/Compress предоставляется по умолчанию, если они обнаружены во время компиляции. В случае, если документ некорректно сформирован, он все равно пытается построить дерево.

  **Результат:** результирующее дерево документов или NULL в случае неудачи

  **Форма вызова [`xmlRecoverFile`](../../docs/core_catalog/bindings/document.lm2#L107935):**

  ```lm2
  document\xml\libxml2\xmlRecoverFile(input_filename)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function использует устаревшие глобальные переменные для установки параметров синтаксического анализатора, которые по умолчанию равны XML_PARSE_NODICT | XML_PARSE_RECOVER..

  устарел: используйте #xmlReadFile с XML_PARSE_RECOVER.

  </details>

  **Реализация C:** [parser.c:12635](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-12635)

  Источник: [parser.c:12619](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L12619) · [parser.h:1462](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1462)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_00f00a466db71651).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlRecoverMemory`](../../docs/core_catalog/bindings/document.lm2#L108526)

  Разберите блок memory XML и постройте дерево. В случае, если документ имеет некорректный формат, в любом случае предпринимается попытка построить дерево.

  **Результат:** результирующее дерево документа или NULL в случае ошибки

  **Форма вызова [`xmlRecoverMemory`](../../docs/core_catalog/bindings/document.lm2#L108526):**

  ```lm2
  document\xml\libxml2\xmlRecoverMemory(input_buffer input_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function использует устаревшие глобальные переменные для установки параметров синтаксического анализатора, которые по умолчанию равны XML_PARSE_NODICT | XML_PARSE_RECOVER..

  устарел: используйте #xmlReadMemory с XML_PARSE_RECOVER.

  </details>

  **Реализация C:** [parser.c:12872](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-12872)

  Источник: [parser.c:12857](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L12857) · [parser.h:1458](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1458)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_4b162ca49abbb20e).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlRelaxParserSetFlag`](../../docs/core_catalog/bindings/document.lm2#L114757)

  Полуприватная function, используемая для передачи информации в context синтаксического анализатора, который представляет собой комбинацию xmlRelaxNGParserFlag.

  **Результат:** 0 в случае успеха и -1 в случае ошибки.

  **Форма вызова [`xmlRelaxParserSetFlag`](../../docs/core_catalog/bindings/document.lm2#L114757):**

  ```lm2
  document\xml\libxml2\xmlRelaxParserSetFlag(input_ctxt input_flag)
  ```

  **Реализация C:** [relaxng.c:1328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Frelaxng.c&lang=ru#line-1328)

  Источник: [relaxng.c:1319](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/relaxng.c#L1319) · [relaxng.h:136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/relaxng.h#L136)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_67f025d4bf08c1c7).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlRelaxParserSetIncLImit`](../../docs/core_catalog/bindings/document.lm2#L114771)

  Полуприватная function, используемая для установки ограничения рекурсии включения в context синтаксического анализатора. Установите значение 0, чтобы использовать значение по умолчанию.

  **Результат:** 0 в случае успеха и -1 в случае ошибки.

  **Форма вызова [`xmlRelaxParserSetIncLImit`](../../docs/core_catalog/bindings/document.lm2#L114771):**

  ```lm2
  document\xml\libxml2\xmlRelaxParserSetIncLImit(input_ctxt input_limit)
  ```

  **Реализация C:** [relaxng.c:1352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Frelaxng.c&lang=ru#line-1352)

  Источник: [relaxng.c:1343](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/relaxng.c#L1343) · [relaxng.h:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/relaxng.h#L140)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_33ef8fdb03454863).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSetupParserForBuffer`](../../docs/core_catalog/bindings/document.lm2#L113928)

  Настройте context синтаксического анализатора для анализа нового buffer; Удаляет любое предыдущее содержимое из context синтаксического анализатора. parameter buffer не должен быть NULL, но parameter имени файла может быть

  **Форма вызова [`xmlSetupParserForBuffer`](../../docs/core_catalog/bindings/document.lm2#L113928):**

  ```lm2
  document\xml\libxml2\xmlSetupParserForBuffer(input_ctxt input_buffer input_filename)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарело: не использовать.

  </details>

  **Реализация C:** [parser.c:12652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-12652)

  Источник: [parser.c:12640](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L12640) · [parser.h:1607](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1607)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_4898bab4ef050ac4).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSplitQName`](../../docs/core_catalog/bindings/document.lm2#L114054)

  namespace.

  **Результат:** локальная часть и префикс обновляются, чтобы получить префикс, если таковой имеется.

  **Форма вызова [`xmlSplitQName`](../../docs/core_catalog/bindings/document.lm2#L114054):**

  ```lm2
  document\xml\libxml2\xmlSplitQName(input_ctxt input_name input_prefix)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Анализ string полного имени UTF8, закодированной XML

  устарело: не использовать.

  </details>

  **Реализация C:** [parser.c:2940](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-2940)

  Источник: [parser.c:2927](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L2927) · [parserInternals.h:324](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L324)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_8cf0e59fb9025e1b).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlStopParser`](../../docs/core_catalog/bindings/document.lm2#L119620)

  Блокирует дальнейшую обработку parser

  **Форма вызова [`xmlStopParser`](../../docs/core_catalog/bindings/document.lm2#L119620):**

  ```lm2
  document\xml\libxml2\xmlStopParser(input_ctxt)
  ```

  **Реализация C:** [parser.c:11428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-11428)

  Источник: [parser.c:11422](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L11422) · [parser.h:1419](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1419)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_0e8c5be95fbc6b98).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSwitchEncoding`](../../docs/core_catalog/bindings/document.lm2#L114453)

  Используйте кодировку, указанную в перечислении, для декодирования входных данных. Это переопределяет кодировку, указанную в объявлении XML.

  **Результат:** 0 в случае успеха, -1 в противном случае.

  **Форма вызова [`xmlSwitchEncoding`](../../docs/core_catalog/bindings/document.lm2#L114453):**

  ```lm2
  document\xml\libxml2\xmlSwitchEncoding(input_ctxt input_enc)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эту function также можно использовать для переопределения кодировки фрагментов, передаваемых в #xmlParseChunk.

  </details>

  **Реализация C:** [parserInternals.c:1262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-1262)

  Источник: [parserInternals.c:1250](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parserInternals.c#L1250) · [parserInternals.h:280](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L280)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_f1bf4fbe0fabbcf1).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSwitchEncodingName`](../../docs/core_catalog/bindings/document.lm2#L113655)

  Используйте указанную кодировку для декодирования входных данных. Это переопределяет кодировку, указанную в объявлении XML.

  **Результат:** 0 в случае успеха, -1 в противном случае.

  **Форма вызова [`xmlSwitchEncodingName`](../../docs/core_catalog/bindings/document.lm2#L113655):**

  ```lm2
  document\xml\libxml2\xmlSwitchEncodingName(input_ctxt input_encoding)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эту function также можно использовать для переопределения кодировки фрагментов, передаваемых в #xmlParseChunk.

  с: 2.13.0

  </details>

  **Реализация C:** [parserInternals.c:1335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-1335)

  Источник: [parserInternals.c:1321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parserInternals.c#L1321) · [parserInternals.h:283](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L283)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_2a113b931bab5b3e).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSwitchInputEncoding`](../../docs/core_catalog/bindings/document.lm2#L114381)

  Используйте обработчик кодирования для декодирования входных данных.

  **Результат:** 0 в случае успеха, -1 в противном случае.

  **Форма вызова [`xmlSwitchInputEncoding`](../../docs/core_catalog/bindings/document.lm2#L114381):**

  ```lm2
  document\xml\libxml2\xmlSwitchInputEncoding(input_ctxt input_input input_handler)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  </details>

  **Реализация C:** [parserInternals.c:1451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-1451)

  Источник: [parserInternals.c:1440](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parserInternals.c#L1440) · [parserInternals.h:290](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L290)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_27b3b1a426557c90).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSwitchToEncoding`](../../docs/core_catalog/bindings/document.lm2#L114210)

  Используйте обработчик кодирования для декодирования входных данных.

  **Результат:** 0 в случае успеха, -1 в противном случае.

  **Форма вызова [`xmlSwitchToEncoding`](../../docs/core_catalog/bindings/document.lm2#L114210):**

  ```lm2
  document\xml\libxml2\xmlSwitchToEncoding(input_ctxt input_handler)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эту function можно использовать для принудительного кодирования фрагментов, передаваемых в #xmlParseChunk.

  </details>

  **Реализация C:** [parserInternals.c:1474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-1474)

  Источник: [parserInternals.c:1463](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parserInternals.c#L1463) · [parserInternals.h:286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L286)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_59c955ebd940bd6a).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlThrDefGetWarningsDefaultValue`](../../docs/core_catalog/bindings/document.lm2#L108227)

  Установите значение по умолчанию для каждого thread.

  **Результат:** старое значение

  **Форма вызова [`xmlThrDefGetWarningsDefaultValue`](../../docs/core_catalog/bindings/document.lm2#L108227):**

  ```lm2
  document\xml\libxml2\xmlThrDefGetWarningsDefaultValue(input_v)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарело: используйте xmlParserOption XML_PARSE_NOWARNING.

  </details>

  **Реализация C:** [globals.c:917](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fglobals.c&lang=ru#line-917)

  Источник: [globals.c:909](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/globals.c#L909) · [parser.h:1444](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1444)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_455a5058a4b89c65).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlThrDefKeepBlanksDefaultValue`](../../docs/core_catalog/bindings/document.lm2#L108241)

  Установите значение по умолчанию для каждого thread.

  **Результат:** старое значение

  **Форма вызова [`xmlThrDefKeepBlanksDefaultValue`](../../docs/core_catalog/bindings/document.lm2#L108241):**

  ```lm2
  document\xml\libxml2\xmlThrDefKeepBlanksDefaultValue(input_v)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарело: пробелы сохраняются по умолчанию. Используйте xmlParserOption
  XML_PARSE_NOBLANKS , чтобы удалить пробелы.

  </details>

  **Реализация C:** [globals.c:989](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fglobals.c&lang=ru#line-989)

  Источник: [globals.c:980](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/globals.c#L980) · [parser.h:1432](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1432)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_dc2e9659e030a648).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlThrDefLineNumbersDefaultValue`](../../docs/core_catalog/bindings/document.lm2#L108246)

  **Форма вызова [`xmlThrDefLineNumbersDefaultValue`](../../docs/core_catalog/bindings/document.lm2#L108246):**

  ```lm2
  document\xml\libxml2\xmlThrDefLineNumbersDefaultValue(input_v)
  ```

  **Реализация C:** [globals.c:1006](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fglobals.c&lang=ru#line-1006)

  Источник: [parser.h:1438](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1438)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_27a21dd02a1d7452).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlThrDefPedanticParserDefaultValue`](../../docs/core_catalog/bindings/document.lm2#L108260)

  Установите значение по умолчанию для каждого thread.

  **Результат:** старое значение

  **Форма вызова [`xmlThrDefPedanticParserDefaultValue`](../../docs/core_catalog/bindings/document.lm2#L108260):**

  ```lm2
  document\xml\libxml2\xmlThrDefPedanticParserDefaultValue(input_v)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарело: используйте xmlParserOption XML_PARSE_PEDANTIC.

  </details>

  **Реализация C:** [globals.c:1035](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fglobals.c&lang=ru#line-1035)

  Источник: [globals.c:1027](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/globals.c#L1027) · [parser.h:1435](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1435)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_cefbfbbfe618fab1).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlUnlockLibrary`](../../docs/core_catalog/bindings/document.lm2#L117298)

  #xmlUnlockLibrary используется для снятия повторной lock библиотеки libxml2.

  **Форма вызова [`xmlUnlockLibrary`](../../docs/core_catalog/bindings/document.lm2#L117298):**

  ```lm2
  document\xml\libxml2\xmlUnlockLibrary()
  ```

  **Реализация C:** [threads.c:304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fthreads.c&lang=ru#line-304)

  Источник: [threads.c:299](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/threads.c#L299) · [threads.h:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/threads.h#L61)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_d9a9b4bf6cb93e5b).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

[Все группы операторов](../operators.ru.md) · [Документы XML](document-xml.ru.md)
