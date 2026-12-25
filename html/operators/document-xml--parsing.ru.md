# Разбор XML и SAX

Разбор XML и SAX — библиотеки Apache APR-util и libxml2.

[Все группы операторов](../operators.ru.md) · [Документы XML](document-xml.ru.md)

**Adapter** — метод LMX, который передаёт аргументы функции внешней библиотеки. Таблицы используют имена её параметров. [Имена полей LMX, вызов и результат adapter](../operators.ru.md#adapter-use).

Группа: `document.xml`.

| Библиотека | Справка | Adapters | Что делает |
| --- | --- | --- | --- |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L104660) | Дополнительные службы APR: кодирование, контейнеры, XML и доступ к данным. |
| libxml2 | [Справка](../../docs/core_catalog/bindings/scientific_formats_libxml2.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L104976) | Разбор, создание и изменение XML, поиск XPath и проверка документов. |

<a id="purpose-parsing"></a>
## Разбор XML и SAX

XML можно разобрать из файла, памяти или потока. Контекст хранит состояние разбора; push-вариант принимает порции, SAX сообщает события, а tree-вариант возвращает документ.

### Создание и настройка парсера

| Аргументы | Назначение и использование |
| --- | --- |
| `ctxt`, `parser`, `ctx`, `cur`, `vctxt`, `node` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `enc`, `options`, `size`, `len`, `encoding`, `filename`, `URL`, `fd` | Файл/URI, дескриптор или порция исходных байтов с длиной. Encoding задаёт кодировку, options — режим разбора; terminate завершает push-поток. |
| `sax`, `ioread`, `ioclose`, `ioctx`, `user_data`, `userData`, `handler` | SAX и I/O-обработчики с пользовательским состоянием. Err/warn/serror получают диагностику; ioread/ioclose обслуживают открытый источник. |

- [`document.xml\xml_parser_convert_doc`](../../docs/core_catalog/bindings/document.lm2#L104819)

  Преобразовать разобранное дерево в EBCDIC

  **Результат:** Любые ошибки, обнаруженные при конвертации.

  **Форма вызова [`apr_xml_parser_convert_doc`](../../docs/core_catalog/bindings/document.lm2#L104819):**

  ```lm2
  document.xml\apr_util\xml_parser_convert_doc(input_p input_pdoc input_convset)
  ```

  **Реализация C:** [apr_xml.c:1067](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fxml%2Fapr_xml.c&lang=ru#line-1067)

  Источник: [apr_xml.h:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_xml.h&lang=ru#line-342) · [LMX adapter: document.lm2:104808](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-104808) · [apr_xml.h:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_xml.h&lang=ru#line-349) · [LMX adapter: document.lm2:104808](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-104808)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_b6e55c2f95b75803).

  <a id="reading-method-capi_b6e55c2f95b75803"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xml_parser_create`](../../docs/core_catalog/bindings/document.lm2#L104949)

  Создайте parser XML.

  **Результат:** Новый parser.

  **Форма вызова [`apr_xml_parser_create`](../../docs/core_catalog/bindings/document.lm2#L104949):**

  ```lm2
  document.xml\apr_util\xml_parser_create(input_pool)
  ```

  **Реализация C:** [apr_xml.c:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fxml%2Fapr_xml.c&lang=ru#line-403)

  Источник: [apr_xml.h:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_xml.h&lang=ru#line-210) · [LMX adapter: document.lm2:104942](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-104942) · [apr_xml.h:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_xml.h&lang=ru#line-215) · [LMX adapter: document.lm2:104942](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-104942)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_3692513054f2805c).

  <a id="reading-method-capi_3692513054f2805c"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xml_parser_done`](../../docs/core_catalog/bindings/document.lm2#L104937)

  Завершите анализ и верните результат. Используйте apr_xml_parser_geterror(), чтобы получить дополнительную информацию об ошибках.

  **Результат:** Любые ошибки, обнаруженные на заключительном этапе синтаксического анализа.

  **Форма вызова [`apr_xml_parser_done`](../../docs/core_catalog/bindings/document.lm2#L104937):**

  ```lm2
  document.xml\apr_util\xml_parser_done(input_parser input_pdoc)
  ```

  **Реализация C:** [apr_xml.c:471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fxml%2Fapr_xml.c&lang=ru#line-471)

  Источник: [apr_xml.h:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_xml.h&lang=ru#line-246) · [LMX adapter: document.lm2:104927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-104927) · [apr_xml.h:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_xml.h&lang=ru#line-254) · [LMX adapter: document.lm2:104927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-104927)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_3281e187ff1818ce).

  <a id="reading-method-capi_3281e187ff1818ce"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xml_parser_feed`](../../docs/core_catalog/bindings/document.lm2#L104906)

  Подайте входные данные в анализатор. Используйте apr_xml_parser_geterror(), чтобы получить дополнительную информацию об ошибках.

  **Результат:** Любые ошибки, обнаруженные при разборе.

  **Форма вызова [`apr_xml_parser_feed`](../../docs/core_catalog/bindings/document.lm2#L104906):**

  ```lm2
  document.xml\apr_util\xml_parser_feed(input_parser input_data input_len)
  ```

  **Реализация C:** [apr_xml.c:464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fxml%2Fapr_xml.c&lang=ru#line-464)

  Источник: [apr_xml.h:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_xml.h&lang=ru#line-234) · [LMX adapter: document.lm2:104895](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-104895) · [apr_xml.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_xml.h&lang=ru#line-242) · [LMX adapter: document.lm2:104895](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-104895)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_df4075d3db8503a9).

  <a id="reading-method-capi_df4075d3db8503a9"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xml_parser_geterror`](../../docs/core_catalog/bindings/document.lm2#L104922)

  Получите дополнительную информацию об ошибке от анализатора.

  **Результат:** buffer ошибок

  **Форма вызова [`apr_xml_parser_geterror`](../../docs/core_catalog/bindings/document.lm2#L104922):**

  ```lm2
  document.xml\apr_util\xml_parser_geterror(input_parser input_errbuf input_errbufsize)
  ```

  **Реализация C:** [apr_xml.c:487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fxml%2Fapr_xml.c&lang=ru#line-487)

  Источник: [apr_xml.h:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_xml.h&lang=ru#line-257) · [LMX adapter: document.lm2:104911](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-104911) · [apr_xml.h:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_xml.h&lang=ru#line-264) · [LMX adapter: document.lm2:104911](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-104911)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_d2bcfb720127f5a8).

  <a id="reading-method-capi_d2bcfb720127f5a8"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlAllocParserInputBuffer`](../../docs/core_catalog/bindings/document.lm2#L117944)

  Создайте буферизованный вход синтаксического анализа для прогрессивного анализа.

  **Результат:** новый вход parser или NULL

  **Форма вызова [`xmlAllocParserInputBuffer`](../../docs/core_catalog/bindings/document.lm2#L117944):**

  ```lm2
  document.xml\libxml2\xmlAllocParserInputBuffer(input_enc)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарел: используйте xmlNewInputFrom*.

  argument кодировки устарел и должен иметь значение XML_CHAR_ENCODING_NONE. Кодировку можно изменить с помощью
  #xmlSwitchEncoding или #xmlSwitchEncodingName позже.

  </details>

  **Реализация C:** [xmlIO.c:1324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=ru#line-1324)

  Источник: [xmlIO.c:1311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=ru#line-1311) · [xmlIO.h:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxmlIO.h&lang=ru#line-198) · [LMX adapter: document.lm2:117937](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-117937)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_f74831ceff5d13b9).

  <a id="reading-method-capi_f74831ceff5d13b9"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlClearParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L116542)

  То же, что #xmlCtxtReset

  **Форма вызова [`xmlClearParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L116542):**

  ```lm2
  document.xml\libxml2\xmlClearParserCtxt(input_ctxt)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарело: используйте #xmlCtxtReset

  </details>

  **Реализация C:** [parserInternals.c:3499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-3499)

  Источник: [parserInternals.c:3491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-3491) · [parser.h:1601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=ru#line-1601) · [LMX adapter: document.lm2:116536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-116536)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_5fd554e0ee4b5d25).

  <a id="reading-method-capi_5fd554e0ee4b5d25"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlCreateDocParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L115049)

  Создает context синтаксического анализатора для документа XML, находящегося в memory.

  **Результат:** новый context parser или NULL

  **Форма вызова [`xmlCreateDocParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L115049):**

  ```lm2
  document.xml\libxml2\xmlCreateDocParserCtxt(input_cur)
  ```

  **Реализация C:** [parser.c:12934](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-12934)

  Источник: [parser.c:12927](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-12927) · [parser.h:1612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=ru#line-1612) · [LMX adapter: document.lm2:115042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-115042)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_f500708203c9a31f).

  <a id="reading-method-capi_f500708203c9a31f"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlCreateFileParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L105554)

  context parser.

  **Результат:** новый context parser или NULL

  **Форма вызова [`xmlCreateFileParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L105554):**

  ```lm2
  document.xml\libxml2\xmlCreateFileParserCtxt(input_filename)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Создайте context синтаксического анализатора для содержимого файла.
  Автоматическая поддержка сжатых документов ZLIB/Compress предоставляется по умолчанию, если они обнаружены во время компиляции.

  устарел: используйте #xmlNewParserCtxt и #xmlCtxtReadFile.

  </details>

  **Реализация C:** [parser.c:12498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-12498)

  Источник: [parser.c:12487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-12487) · [parserInternals.h:261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FparserInternals.h&lang=ru#line-261) · [LMX adapter: document.lm2:105547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105547)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_5717018a264b2a07).

  <a id="reading-method-capi_5717018a264b2a07"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlCreateIOParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L112373)

  Специальный режим ввода-вывода.

  **Результат:** новый context parser или NULL

  **Форма вызова [`xmlCreateIOParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L112373):**

  ```lm2
  document.xml\libxml2\xmlCreateIOParserCtxt(input_sax input_user_data input_ioread input_ioclose input_ioctx input_enc)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Создайте context анализатора для использования анализатора XML с существующим stream ввода-вывода.

  </details>

  **Реализация C:** [parser.c:11461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-11461)

  Источник: [parser.c:11448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-11448) · [parser.h:1631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=ru#line-1631) · [LMX adapter: document.lm2:112356](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-112356)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_6d4c7b864966de0d).

  <a id="reading-method-capi_6d4c7b864966de0d"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlCreateMemoryParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L106059)

  Создайте context синтаксического анализатора для документа XML, находящегося в memory. input buffer не должен содержать null terminator.

  **Результат:** новый context parser или NULL

  **Форма вызова [`xmlCreateMemoryParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L106059):**

  ```lm2
  document.xml\libxml2\xmlCreateMemoryParserCtxt(input_buffer input_size)
  ```

  **Реализация C:** [parser.c:12737](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-12737)

  Источник: [parser.c:12728](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-12728) · [parserInternals.h:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FparserInternals.h&lang=ru#line-270) · [LMX adapter: document.lm2:106049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-106049)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_18acc4dbce286e2c).

  <a id="reading-method-capi_18acc4dbce286e2c"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlCreatePushParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L112351)

  Интерфейсы для режима Push.

  **Результат:** новый context синтаксического анализатора или NULL, если memory allocation не удалось.

  **Форма вызова [`xmlCreatePushParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L112351):**

  ```lm2
  document.xml\libxml2\xmlCreatePushParserCtxt(input_sax input_user_data input_chunk input_size input_filename)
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

  Источник: [parser.c:11373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-11373) · [parser.h:1615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=ru#line-1615) · [LMX adapter: document.lm2:112336](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-112336)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_2f7ab8f62b26e00b).

  <a id="reading-method-capi_2f7ab8f62b26e00b"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlCreateURLParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L106097)

  Создайте context синтаксического анализатора для файла или содержимого URL. Автоматическая поддержка сжатого документа ZLIB/Compress предоставляется по умолчанию, если он обнаружен во время компиляции, а также для доступа к файлу.

  **Результат:** новый context parser или NULL

  **Форма вызова [`xmlCreateURLParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L106097):**

  ```lm2
  document.xml\libxml2\xmlCreateURLParserCtxt(input_filename input_options)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарел: используйте #xmlNewParserCtxt и #xmlCtxtReadFile.

  </details>

  **Реализация C:** [parser.c:12462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-12462)

  Источник: [parser.c:12450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-12450) · [parserInternals.h:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FparserInternals.h&lang=ru#line-267) · [LMX adapter: document.lm2:106087](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-106087)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_e910b7cc7d4b750d).

  <a id="reading-method-capi_e910b7cc7d4b750d"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlCtxtErrMemory`](../../docs/core_catalog/bindings/document.lm2#L116939)

  Обработка ошибки нехватки memory.

  **Форма вызова [`xmlCtxtErrMemory`](../../docs/core_catalog/bindings/document.lm2#L116939):**

  ```lm2
  document.xml\libxml2\xmlCtxtErrMemory(input_ctxt)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  с: 2.13.0

  </details>

  **Реализация C:** [parserInternals.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-178)

  Источник: [parserInternals.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-171) · [parserInternals.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FparserInternals.h&lang=ru#line-278) · [LMX adapter: document.lm2:116934](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-116934)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_613c6a6a63da9c12).

  <a id="reading-method-capi_613c6a6a63da9c12"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlCtxtGetDict`](../../docs/core_catalog/bindings/document.lm2#L116870)

  **Результат:** словарь.

  **Форма вызова [`xmlCtxtGetDict`](../../docs/core_catalog/bindings/document.lm2#L116870):**

  ```lm2
  document.xml\libxml2\xmlCtxtGetDict(input_ctxt)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  с: 2.14.0

  </details>

  **Реализация C:** [parserInternals.c:3137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-3137)

  Источник: [parserInternals.c:3130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-3130) · [parser.h:1917](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=ru#line-1917) · [LMX adapter: document.lm2:116864](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-116864)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_a50758b8e0351774).

  <a id="reading-method-capi_a50758b8e0351774"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlCtxtGetDocTypeDecl`](../../docs/core_catalog/bindings/document.lm2#L111528)

  Возвращает данные из объявления типа документа.

  **Результат:** 0 в случае успеха, -1, если argument недействителен.

  **Форма вызова [`xmlCtxtGetDocTypeDecl`](../../docs/core_catalog/bindings/document.lm2#L111528):**

  ```lm2
  document.xml\libxml2\xmlCtxtGetDocTypeDecl(input_ctxt input_name input_systemId input_publicId)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Должен использоваться только callback SAX.

  с: 2.15.0

  </details>

  **Реализация C:** [parserInternals.c:3361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-3361)

  Источник: [parserInternals.c:3347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-3347) · [parser.h:1951](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=ru#line-1951) · [LMX adapter: document.lm2:111517](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-111517)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_fefb846e6ac5eb68).

  <a id="reading-method-capi_fefb846e6ac5eb68"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlCtxtGetDocument`](../../docs/core_catalog/bindings/document.lm2#L116881)

  **Результат:** разбираемый документ или NULL, если при разборе произошла фатальная ошибка. Документ должен быть освобожден вызывающим абонентом. Сбрасывает документ context на NULL.

  **Форма вызова [`xmlCtxtGetDocument`](../../docs/core_catalog/bindings/document.lm2#L116881):**

  ```lm2
  document.xml\libxml2\xmlCtxtGetDocument(input_ctxt)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  с: 2.14.0

  </details>

  **Реализация C:** [parserInternals.c:3209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-3209)

  Источник: [parserInternals.c:3200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-3200) · [parser.h:1927](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=ru#line-1927) · [LMX adapter: document.lm2:116874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-116874)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_849f32c875a09f7d).

  <a id="reading-method-capi_849f32c875a09f7d"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlCtxtGetInputPosition`](../../docs/core_catalog/bindings/document.lm2#L111274)

  Вернуть позицию ввода.

  **Результат:** 0 в случае успеха, -1, если argument недействительны.

  **Форма вызова [`xmlCtxtGetInputPosition`](../../docs/core_catalog/bindings/document.lm2#L111274):**

  ```lm2
  document.xml\libxml2\xmlCtxtGetInputPosition(input_ctxt input_inputIndex input_filname input_line input_col input_bytePos)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Должен использоваться только обработчиками ошибок или callback SAX.

  Из-за сущностей входов может быть несколько. Неотрицательные значения `inputIndex` (0, 1, 2, ...)  выбирают входы, начиная с самого внешнего входа. Отрицательные значения (-1, -2, ...) выберите входы, начиная с самого внутреннего входа.

  Позиция byte учитывается в возможно декодированных UTF-8 byte, поэтому она не будет соответствовать позиции в необработанных входных данных.

  с: 2.15.0

  </details>

  **Реализация C:** [parserInternals.c:3402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-3402)

  Источник: [parserInternals.c:3378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-3378) · [parser.h:1956](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=ru#line-1956) · [LMX adapter: document.lm2:111258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-111258)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_0d685ed4337277c6).

  <a id="reading-method-capi_0d685ed4337277c6"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlCtxtGetInputWindow`](../../docs/core_catalog/bindings/document.lm2#L111293)

  Окно возврата во входные данные.

  **Результат:** 0 в случае успеха, -1, если argument недействительны.

  **Форма вызова [`xmlCtxtGetInputWindow`](../../docs/core_catalog/bindings/document.lm2#L111293):**

  ```lm2
  document.xml\libxml2\xmlCtxtGetInputWindow(input_ctxt input_inputIndex input_startOut input_sizeInOut input_offsetOut)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Должен использоваться только обработчиками ошибок или callback SAX.
  Возвращенный pointer действителен только до тех пор, пока не вернется callback.

  Из-за сущностей входов может быть несколько. Неотрицательные значения `inputIndex` (0, 1, 2, ...)  выбирают входы, начиная с самого внешнего входа. Отрицательные значения (-1, -2, ...) выберите входы, начиная с самого внутреннего входа.

  с: 2.15.0

  </details>

  **Реализация C:** [parserInternals.c:3461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-3461)

  Источник: [parserInternals.c:3438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-3438) · [parser.h:1963](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=ru#line-1963) · [LMX adapter: document.lm2:111279](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-111279)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_9ee50c18225d53ca).

  <a id="reading-method-capi_9ee50c18225d53ca"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlCtxtGetLastError`](../../docs/core_catalog/bindings/document.lm2#L114832)

  Получите последнюю возникшую ошибку.

  **Результат:** NULL, если ошибки не произошло, или pointer на ошибку.

  **Форма вызова [`xmlCtxtGetLastError`](../../docs/core_catalog/bindings/document.lm2#L114832):**

  ```lm2
  document.xml\libxml2\xmlCtxtGetLastError(input_ctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Обратите внимание, что анализатор XML обычно не останавливается после обнаружения ошибки и часто сообщает о нескольких ошибках.
  В большинстве случаев последняя ошибка бесполезна. Будущие версии вместо этого могут возвращать первую ошибку синтаксического анализатора.

  </details>

  **Реализация C:** [parserInternals.c:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-141)

  Источник: [parserInternals.c:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-129) · [xmlerror.h:1053](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlerror.h&lang=ru#line-1053) · [LMX adapter: document.lm2:114825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-114825)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_08f3d75c26c62daf).

  <a id="reading-method-capi_08f3d75c26c62daf"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlCtxtGetNode`](../../docs/core_catalog/bindings/document.lm2#L116892)

  Возвращает текущий анализируемый узел.

  **Результат:** текущий узел.

  **Форма вызова [`xmlCtxtGetNode`](../../docs/core_catalog/bindings/document.lm2#L116892):**

  ```lm2
  document.xml\libxml2\xmlCtxtGetNode(input_ctxt)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это полезно только в том случае, если перехватываются callback SAX по умолчанию, которые создают дерево документа. Этот режим работы является хрупким и обескураживающим.

  Возвращает текущий узел элемента или узел документа, если ни один элемент еще не анализировался.

  с: 2.15.0

  </details>

  **Реализация C:** [parserInternals.c:3338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-3338)

  Источник: [parserInternals.c:3322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-3322) · [parser.h:1949](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=ru#line-1949) · [LMX adapter: document.lm2:116885](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-116885)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_2da1c0dc9e8f2a55).

  <a id="reading-method-capi_2da1c0dc9e8f2a55"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlCtxtGetOptions`](../../docs/core_catalog/bindings/document.lm2#L116667)

  Получите текущие параметры context parser.

  **Результат:** текущие параметры, установленные в context анализатора, или -1, если ctxt равен NULL.

  **Форма вызова [`xmlCtxtGetOptions`](../../docs/core_catalog/bindings/document.lm2#L116667):**

  ```lm2
  document.xml\libxml2\xmlCtxtGetOptions(input_ctxt)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  с: 2.14.0

  </details>

  **Реализация C:** [parser.c:13271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-13271)

  Источник: [parser.c:13262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-13262) · [parser.h:1899](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=ru#line-1899) · [LMX adapter: document.lm2:116660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-116660)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_bb6926f8f8195823).

  <a id="reading-method-capi_bb6926f8f8195823"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlCtxtGetPrivate`](../../docs/core_catalog/bindings/document.lm2#L116723)

  **Результат:** данные частного приложения.

  **Форма вызова [`xmlCtxtGetPrivate`](../../docs/core_catalog/bindings/document.lm2#L116723):**

  ```lm2
  document.xml\libxml2\xmlCtxtGetPrivate(input_ctxt)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  с: 2.14.0

  </details>

  **Реализация C:** [parserInternals.c:3077](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-3077)

  Источник: [parserInternals.c:3070](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-3070) · [parser.h:1907](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=ru#line-1907) · [LMX adapter: document.lm2:116711](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-116711)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_2ab977c8c52a6600).

  <a id="reading-method-capi_2ab977c8c52a6600"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlCtxtGetSaxHandler`](../../docs/core_catalog/bindings/document.lm2#L116920)

  **Результат:** структура обработчика SAX. Это не копия и ее нельзя освобождать. Обработчики можно обновлять.

  **Форма вызова [`xmlCtxtGetSaxHandler`](../../docs/core_catalog/bindings/document.lm2#L116920):**

  ```lm2
  document.xml\libxml2\xmlCtxtGetSaxHandler(input_ctxt)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  с: 2.14.0

  </details>

  **Реализация C:** [parserInternals.c:3173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-3173)

  Источник: [parserInternals.c:3165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-3165) · [parser.h:1922](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=ru#line-1922) · [LMX adapter: document.lm2:116914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-116914)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_d47272a6d8696ef9).

  <a id="reading-method-capi_d47272a6d8696ef9"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlCtxtGetStandalone`](../../docs/core_catalog/bindings/document.lm2#L116673)

  **Результат:** значение из декларации отдельного документа.

  **Форма вызова [`xmlCtxtGetStandalone`](../../docs/core_catalog/bindings/document.lm2#L116673):**

  ```lm2
  document.xml\libxml2\xmlCtxtGetStandalone(input_ctxt)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  с: 2.14.0

  </details>

  **Реализация C:** [parser.c:10356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-10356)

  Источник: [parser.c:10349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-10349) · [parser.h:1943](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=ru#line-1943) · [LMX adapter: document.lm2:116660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-116660)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_c376118e016a0b58).

  <a id="reading-method-capi_c376118e016a0b58"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlCtxtGetStatus`](../../docs/core_catalog/bindings/document.lm2#L116976)

  Получите правильность формирования и статус проверки после анализа. Также сообщает о катастрофических ошибках, не связанных с синтаксическим анализом, таких как нехватка memory, ошибки ввода-вывода или другие ошибки.

  **Результат:** bitmask flag XML_STATUS_*, объединенных ИЛИ.

  **Форма вызова [`xmlCtxtGetStatus`](../../docs/core_catalog/bindings/document.lm2#L116976):**

  ```lm2
  document.xml\libxml2\xmlCtxtGetStatus(input_ctxt)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  с: 2.14.0

  </details>

  **Реализация C:** [parserInternals.c:449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-449)

  Источник: [parserInternals.c:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-438) · [parser.h:1945](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=ru#line-1945) · [LMX adapter: document.lm2:116968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-116968)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_c580973a04794514).

  <a id="reading-method-capi_c580973a04794514"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlCtxtGetUserData`](../../docs/core_catalog/bindings/document.lm2#L116730)

  Возврат пользовательских данных.

  **Результат:** данные пользователя.

  **Форма вызова [`xmlCtxtGetUserData`](../../docs/core_catalog/bindings/document.lm2#L116730):**

  ```lm2
  document.xml\libxml2\xmlCtxtGetUserData(input_ctxt)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Возвращает пользовательские данные пользовательского parser SAX или сам context parser, если он не установлен.

  с: 2.15.0

  </details>

  **Реализация C:** [parserInternals.c:3315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-3315)

  Источник: [parserInternals.c:3303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-3303) · [parser.h:1947](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=ru#line-1947) · [LMX adapter: document.lm2:116711](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-116711)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_bfbb3bc77b52ed2b).

  <a id="reading-method-capi_bfbb3bc77b52ed2b"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlCtxtGetVersion`](../../docs/core_catalog/bindings/document.lm2#L116860)

  **Результат:** версия из декларации XML.

  **Форма вызова [`xmlCtxtGetVersion`](../../docs/core_catalog/bindings/document.lm2#L116860):**

  ```lm2
  document.xml\libxml2\xmlCtxtGetVersion(input_ctxt)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  с: 2.14.0

  </details>

  **Реализация C:** [parser.c:10342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-10342)

  Источник: [parser.c:10335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-10335) · [parser.h:1939](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=ru#line-1939) · [LMX adapter: document.lm2:116848](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-116848)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_52e247a5ea71ae38).

  <a id="reading-method-capi_52e247a5ea71ae38"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlCtxtIsHtml`](../../docs/core_catalog/bindings/document.lm2#L116679)

  **Результат:** 1, если это context parser HTML, в противном случае 0.

  **Форма вызова [`xmlCtxtIsHtml`](../../docs/core_catalog/bindings/document.lm2#L116679):**

  ```lm2
  document.xml\libxml2\xmlCtxtIsHtml(input_ctxt)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  с: 2.14.0

  </details>

  **Реализация C:** [parserInternals.c:3237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-3237)

  Источник: [parserInternals.c:3230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-3230) · [parser.h:1929](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=ru#line-1929) · [LMX adapter: document.lm2:116660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-116660)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_4c934f4a13dcf4d2).

  <a id="reading-method-capi_4c934f4a13dcf4d2"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.xml\xmlCtxtIsInSubset`](../../docs/core_catalog/bindings/document.lm2#L116686)

  Проверьте, анализируется ли подмножество DTD.

  **Результат:** статус подмножества

  **Форма вызова [`xmlCtxtIsInSubset`](../../docs/core_catalog/bindings/document.lm2#L116686):**

  ```lm2
  document.xml\libxml2\xmlCtxtIsInSubset(input_ctxt)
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

  Источник: [parserInternals.c:3263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-3263) · [parser.h:1933](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=ru#line-1933) · [LMX adapter: document.lm2:116660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-116660)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_3b448f701754bb5d).

  <a id="reading-method-capi_3b448f701754bb5d"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlCtxtIsStopped`](../../docs/core_catalog/bindings/document.lm2#L116693)

  Проверьте, остановлен ли parser.

  **Результат:** 1, если parser остановлен, 0 в противном случае.

  **Форма вызова [`xmlCtxtIsStopped`](../../docs/core_catalog/bindings/document.lm2#L116693):**

  ```lm2
  document.xml\libxml2\xmlCtxtIsStopped(input_ctxt)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Анализатор останавливается при фатальных (неправильных) ошибках или по запросу пользователя с #xmlStopParser.

  с: 2.14.0

  </details>

  **Реализация C:** [parserInternals.c:3256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-3256)

  Источник: [parserInternals.c:3244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-3244) · [parser.h:1931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=ru#line-1931) · [LMX adapter: document.lm2:116660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-116660)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_f5a4af22306ed91c).

  <a id="reading-method-capi_f5a4af22306ed91c"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlCtxtParseContent`](../../docs/core_catalog/bindings/document.lm2#L111811)

  Разберите хорошо сбалансированный фрагмент XML, соответствующий произведению 'content'.

  **Результат:** список узлов или NULL в случае ошибки.

  **Форма вызова [`xmlCtxtParseContent`](../../docs/core_catalog/bindings/document.lm2#L111811):**

  ```lm2
  document.xml\libxml2\xmlCtxtParseContent(input_ctxt input_input input_node input_hasTextDecl)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Распознаются namespace в области `node` и объекты документа `node`. При проверке используется DTD документа `node`.

  Всегда использует `input` даже в случае ошибки.

  с: 2.14.0

  </details>

  **Реализация C:** [parser.c:12043](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-12043)

  Источник: [parser.c:12026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-12026) · [parser.h:2014](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=ru#line-2014) · [LMX adapter: document.lm2:111798](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-111798)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_53d5997329a80b54).

  <a id="reading-method-capi_53d5997329a80b54"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlCtxtParseDocument`](../../docs/core_catalog/bindings/document.lm2#L111731)

  Разберите документ XML и верните результирующее дерево документа. Становится владельцем входного object.

  **Результат:** результирующее дерево документов или NULL

  **Форма вызова [`xmlCtxtParseDocument`](../../docs/core_catalog/bindings/document.lm2#L111731):**

  ```lm2
  document.xml\libxml2\xmlCtxtParseDocument(input_ctxt input_input)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  с: 2.13.0

  </details>

  **Реализация C:** [parser.c:13363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-13363)

  Источник: [parser.c:13352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-13352) · [parser.h:2011](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=ru#line-2011) · [LMX adapter: document.lm2:111722](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-111722)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_9d221095454d3ac0).

  <a id="reading-method-capi_9d221095454d3ac0"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlCtxtPopInput`](../../docs/core_catalog/bindings/document.lm2#L116903)

  Извлекает верхний ввод parser из входного stack

  **Результат:** ввод только что удален

  **Форма вызова [`xmlCtxtPopInput`](../../docs/core_catalog/bindings/document.lm2#L116903):**

  ```lm2
  document.xml\libxml2\xmlCtxtPopInput(input_ctxt)
  ```

  **Реализация C:** [parser.c:1996](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-1996)

  Источник: [parser.c:1989](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-1989) · [parserInternals.h:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FparserInternals.h&lang=ru#line-308) · [LMX adapter: document.lm2:116896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-116896)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_0cfcf022a81ed8e2).

  <a id="reading-method-capi_0cfcf022a81ed8e2"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlCtxtPushInput`](../../docs/core_catalog/bindings/document.lm2#L111718)

  Помещает новый ввод parser поверх входного stack.

  **Результат:** -1 в случае ошибки, index в stack в противном случае

  **Форма вызова [`xmlCtxtPushInput`](../../docs/core_catalog/bindings/document.lm2#L111718):**

  ```lm2
  document.xml\libxml2\xmlCtxtPushInput(input_ctxt input_input)
  ```

  **Реализация C:** [parser.c:1928](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-1928)

  Источник: [parser.c:1920](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-1920) · [parserInternals.h:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FparserInternals.h&lang=ru#line-305) · [LMX adapter: document.lm2:111709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-111709)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_1723f9dc7448adf7).

  <a id="reading-method-capi_1723f9dc7448adf7"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlCtxtReadDoc`](../../docs/core_catalog/bindings/document.lm2#L111365)

  Разберите документ XML в memory и постройте дерево.

  **Результат:** Полученное дерево документа.

  **Форма вызова [`xmlCtxtReadDoc`](../../docs/core_catalog/bindings/document.lm2#L111365):**

  ```lm2
  document.xml\libxml2\xmlCtxtReadDoc(input_ctxt input_cur input_URL input_encoding input_options)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  `URL` используется в качестве основы для разрешения внешних объектов и для отчетов об ошибках.

  </details>

  **Реализация C:** [parser.c:13602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-13602)

  Источник: [parser.c:13588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-13588) · [parser.h:2019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=ru#line-2019) · [LMX adapter: document.lm2:111351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-111351)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_2ebaad8662ce443c).

  <a id="reading-method-capi_2ebaad8662ce443c"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlCtxtReadFd`](../../docs/core_catalog/bindings/document.lm2#L111253)

  Разберите документ XML по file descriptor и постройте дерево.

  **Результат:** Полученное дерево документа.

  **Форма вызова [`xmlCtxtReadFd`](../../docs/core_catalog/bindings/document.lm2#L111253):**

  ```lm2
  document.xml\libxml2\xmlCtxtReadFd(input_ctxt input_fd input_URL input_encoding input_options)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  обратите внимание, что file descriptor не будет закрыт при освобождении или сбросе context.

  `URL` используется в качестве основы для разрешения внешних объектов и для отчетов об ошибках.

  </details>

  **Реализация C:** [parser.c:13702](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-13702)

  Источник: [parser.c:13685](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-13685) · [parser.h:2037](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=ru#line-2037) · [LMX adapter: document.lm2:111239](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-111239)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_478082334d440701).

  <a id="reading-method-capi_478082334d440701"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlCtxtReadFile`](../../docs/core_catalog/bindings/document.lm2#L111108)

  Анализируйте файл XML из файловой системы или глобального loader ресурсов, определяемого пользователем.

  **Результат:** Полученное дерево документа.

  **Форма вызова [`xmlCtxtReadFile`](../../docs/core_catalog/bindings/document.lm2#L111108):**

  ```lm2
  document.xml\libxml2\xmlCtxtReadFile(input_ctxt input_filename input_encoding input_options)
  ```

  **Реализация C:** [parser.c:13632](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-13632)

  Источник: [parser.c:13621](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-13621) · [parser.h:2025](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=ru#line-2025) · [LMX adapter: document.lm2:111096](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-111096)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_49cbd5f98bbe2dfc).

  <a id="reading-method-capi_49cbd5f98bbe2dfc"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlCtxtReadIO`](../../docs/core_catalog/bindings/document.lm2#L111889)

  Разберите документ XML на основе function ввода-вывода, исходного кода и постройте дерево. При этом повторно используется существующий context parser `ctxt`.

  **Результат:** Полученное дерево документа.

  **Форма вызова [`xmlCtxtReadIO`](../../docs/core_catalog/bindings/document.lm2#L111889):**

  ```lm2
  document.xml\libxml2\xmlCtxtReadIO(input_ctxt input_ioread input_ioclose input_ioctx input_URL input_encoding input_options)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  `URL` используется в качестве основы для разрешения внешних объектов и для отчетов об ошибках.

  </details>

  **Реализация C:** [parser.c:13737](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-13737)

  Источник: [parser.c:13720](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-13720) · [parser.h:2043](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=ru#line-2043) · [LMX adapter: document.lm2:111870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-111870)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_7464a7b7edbdd858).

  <a id="reading-method-capi_7464a7b7edbdd858"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlCtxtReadMemory`](../../docs/core_catalog/bindings/document.lm2#L111148)

  Разобрать XML-документ из memory и построить дерево. input buffer не должен содержать null terminator.

  **Результат:** Полученное дерево документа.

  **Форма вызова [`xmlCtxtReadMemory`](../../docs/core_catalog/bindings/document.lm2#L111148):**

  ```lm2
  document.xml\libxml2\xmlCtxtReadMemory(input_ctxt input_buffer input_size input_URL input_encoding input_options)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  `URL` используется в качестве основы для разрешения внешних объектов и для отчетов об ошибках.

  </details>

  **Реализация C:** [parser.c:13666](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-13666)

  Источник: [parser.c:13650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-13650) · [parser.h:2030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=ru#line-2030) · [LMX adapter: document.lm2:111132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-111132)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_c7aab4296c07f3be).

  <a id="reading-method-capi_c7aab4296c07f3be"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlCtxtReset`](../../docs/core_catalog/bindings/document.lm2#L116945)

  Сбросить context parser

  **Форма вызова [`xmlCtxtReset`](../../docs/core_catalog/bindings/document.lm2#L116945):**

  ```lm2
  document.xml\libxml2\xmlCtxtReset(input_ctxt)
  ```

  **Реализация C:** [parser.c:13035](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-13035)

  Источник: [parser.c:13029](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-13029) · [parser.h:1891](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=ru#line-1891) · [LMX adapter: document.lm2:116934](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-116934)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_06c7e440dd579d4e).

  <a id="reading-method-capi_06c7e440dd579d4e"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlCtxtResetLastError`](../../docs/core_catalog/bindings/document.lm2#L114841)

  Сбросить последнюю ошибку синтаксического анализатора до успеха. Это не меняет статуса правильности.

  **Форма вызова [`xmlCtxtResetLastError`](../../docs/core_catalog/bindings/document.lm2#L114841):**

  ```lm2
  document.xml\libxml2\xmlCtxtResetLastError(input_ctx)
  ```

  **Реализация C:** [parserInternals.c:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-159)

  Источник: [parserInternals.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-152) · [xmlerror.h:1055](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlerror.h&lang=ru#line-1055) · [LMX adapter: document.lm2:114836](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-114836)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_54b21f5b25ebb2f9).

  <a id="reading-method-capi_54b21f5b25ebb2f9"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlCtxtResetPush`](../../docs/core_catalog/bindings/document.lm2#L111127)

  Сброс context push-parser

  **Результат:** 0 в случае успеха и 1 в случае ошибки.

  **Форма вызова [`xmlCtxtResetPush`](../../docs/core_catalog/bindings/document.lm2#L111127):**

  ```lm2
  document.xml\libxml2\xmlCtxtResetPush(input_ctxt input_chunk input_size input_filename input_encoding)
  ```

  **Реализация C:** [parser.c:13142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-13142)

  Источник: [parser.c:13131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-13131) · [parser.h:1893](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=ru#line-1893) · [LMX adapter: document.lm2:111113](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-111113)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_2d45873fb3b68933).

  <a id="reading-method-capi_2d45873fb3b68933"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlCtxtSetCharEncConvImpl`](../../docs/core_catalog/bindings/document.lm2#L111851)

  Устанавливает специальную реализацию для преобразования между кодировками символов.

  **Форма вызова [`xmlCtxtSetCharEncConvImpl`](../../docs/core_catalog/bindings/document.lm2#L111851):**

  ```lm2
  document.xml\libxml2\xmlCtxtSetCharEncConvImpl(input_ctxt input_impl input_vctxt)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это обходит устаревшие функции, такие как глобальные обработчики кодирования или псевдонимы кодирования.

  с: 2.14.0

  </details>

  **Реализация C:** [parserInternals.c:1158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-1158)

  Источник: [parserInternals.c:1145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-1145) · [parser.h:1977](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=ru#line-1977) · [LMX adapter: document.lm2:111842](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-111842)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_758a2cd4807d45e0).

  <a id="reading-method-capi_758a2cd4807d45e0"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlCtxtSetDict`](../../docs/core_catalog/bindings/document.lm2#L111633)

  Установите словарь. Это следует делать только сразу после создания context parser.

  **Форма вызова [`xmlCtxtSetDict`](../../docs/core_catalog/bindings/document.lm2#L111633):**

  ```lm2
  document.xml\libxml2\xmlCtxtSetDict(input_ctxt input_arg2)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  с: 2.14.0

  </details>

  **Реализация C:** [parserInternals.c:3154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-3154)

  Источник: [parserInternals.c:3144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-3144) · [parser.h:1919](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=ru#line-1919) · [LMX adapter: document.lm2:111626](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-111626)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_bdbb1d41447154f7).

  <a id="reading-method-capi_bdbb1d41447154f7"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlCtxtSetErrorHandler`](../../docs/core_catalog/bindings/document.lm2#L111918)

  Зарегистрируйте callback, которая будет вызываться при ошибках и предупреждениях. Если обработчик — NULL, обработчик ошибок будет деактивирован.

  **Форма вызова [`xmlCtxtSetErrorHandler`](../../docs/core_catalog/bindings/document.lm2#L111918):**

  ```lm2
  document.xml\libxml2\xmlCtxtSetErrorHandler(input_ctxt input_handler input_data)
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

  Источник: [parserInternals.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-96) · [parser.h:1969](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=ru#line-1969) · [LMX adapter: document.lm2:111908](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-111908)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_d68fb219518e15ee).

  <a id="reading-method-capi_d68fb219518e15ee"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlCtxtSetMaxAmplification`](../../docs/core_catalog/bindings/document.lm2#L111837)

  Чтобы защититься от экспоненциального расширения объекта ("billion laughs"), размер сериализованного вывода (примерно) ограничивается размером ввода, умноженным на этот коэффициент. Значение по умолчанию — 5.

  **Форма вызова [`xmlCtxtSetMaxAmplification`](../../docs/core_catalog/bindings/document.lm2#L111837):**

  ```lm2
  document.xml\libxml2\xmlCtxtSetMaxAmplification(input_ctxt input_maxAmpl)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  При работе с документами, в которых интенсивно используется расширение сущности, может возникнуть необходимость увеличить значение. По соображениям безопасности это следует учитывать только при обработке доверенных входных данных.

  </details>

  **Реализация C:** [parser.c:13343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-13343)

  Источник: [parser.c:13330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-13330) · [parser.h:1981](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=ru#line-1981) · [LMX adapter: document.lm2:111829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-111829)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_a75e4ad7a07c8844).

  <a id="reading-method-capi_a75e4ad7a07c8844"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlCtxtSetOptions`](../../docs/core_catalog/bindings/document.lm2#L111226)

  Применяет параметры к context синтаксического анализатора. Неустановленные параметры удаляются.

  **Результат:** 0 в случае успеха, набор неизвестных или нереализованных опций в случае ошибки.

  **Форма вызова [`xmlCtxtSetOptions`](../../docs/core_catalog/bindings/document.lm2#L111226):**

  ```lm2
  document.xml\libxml2\xmlCtxtSetOptions(input_ctxt input_options)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  поскольку: 2.13.0

  В более старых версиях вы можете использовать #xmlCtxtUseOptions.

  </details>

  **Реализация C:** [parser.c:13252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-13252)

  Источник: [parser.c:13238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-13238) · [parser.h:1901](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=ru#line-1901) · [LMX adapter: document.lm2:111217](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-111217)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_6be2e96d14fc783c).

  <a id="reading-method-capi_6be2e96d14fc783c"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlCtxtSetPrivate`](../../docs/core_catalog/bindings/document.lm2#L111316)

  Установите данные частного приложения.

  **Форма вызова [`xmlCtxtSetPrivate`](../../docs/core_catalog/bindings/document.lm2#L111316):**

  ```lm2
  document.xml\libxml2\xmlCtxtSetPrivate(input_ctxt input_priv)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  с: 2.14.0

  </details>

  **Реализация C:** [parserInternals.c:3093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-3093)

  Источник: [parserInternals.c:3084](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-3084) · [parser.h:1909](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=ru#line-1909) · [LMX adapter: document.lm2:111309](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-111309)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_74d277b7a3ca2acd).

  <a id="reading-method-capi_74d277b7a3ca2acd"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlCtxtSetResourceLoader`](../../docs/core_catalog/bindings/document.lm2#L111903)

  Устанавливает пользовательский callback для загрузки документов, DTD или внешних объектов.

  **Форма вызова [`xmlCtxtSetResourceLoader`](../../docs/core_catalog/bindings/document.lm2#L111903):**

  ```lm2
  document.xml\libxml2\xmlCtxtSetResourceLoader(input_ctxt input_loader input_vctxt)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если `vctxt` равен NULL, будет передан context анализатора.

  с: 2.14.0

  </details>

  **Реализация C:** [parserInternals.c:2644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-2644)

  Источник: [parserInternals.c:2632](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-2632) · [parser.h:1973](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=ru#line-1973) · [LMX adapter: document.lm2:111894](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-111894)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_175fc8ff2c72e261).

  <a id="reading-method-capi_175fc8ff2c72e261"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlCtxtSetSaxHandler`](../../docs/core_catalog/bindings/document.lm2#L111498)

  Установите для структуры обработчика SAX копию `sax`.

  **Результат:** 0 в случае успеха или -1, если argument недопустимы или memory allocation не удалось.

  **Форма вызова [`xmlCtxtSetSaxHandler`](../../docs/core_catalog/bindings/document.lm2#L111498):**

  ```lm2
  document.xml\libxml2\xmlCtxtSetSaxHandler(input_ctxt input_sax)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  с: 2.14.0

  </details>

  **Реализация C:** [parserInternals.c:3191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-3191)

  Источник: [parserInternals.c:3180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-3180) · [parser.h:1924](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=ru#line-1924) · [LMX adapter: document.lm2:111489](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-111489)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_adde7f2dc3248436).

  <a id="reading-method-capi_adde7f2dc3248436"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlCtxtUseOptions`](../../docs/core_catalog/bindings/document.lm2#L111234)

  Применяет параметры к context синтаксического анализатора. Следующие параметры никогда не сбрасываются и могут быть только включены:

  **Результат:** 0 в случае успеха, набор неизвестных или нереализованных опций в случае ошибки.

  **Форма вызова [`xmlCtxtUseOptions`](../../docs/core_catalog/bindings/document.lm2#L111234):**

  ```lm2
  document.xml\libxml2\xmlCtxtUseOptions(input_ctxt input_options)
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

  Источник: [parser.c:13279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-13279) · [parser.h:1904](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=ru#line-1904) · [LMX adapter: document.lm2:111217](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-111217)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_16f0e945c2a0db54).

  <a id="reading-method-capi_16f0e945c2a0db54"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlFreeParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L116951)

  Освободите всю memory, используемую context анализатора. Однако проанализированный документ в ctxt->myDoc не освобождается.

  **Форма вызова [`xmlFreeParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L116951):**

  ```lm2
  document.xml\libxml2\xmlFreeParserCtxt(input_ctxt)
  ```

  **Реализация C:** [parserInternals.c:2946](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-2946)

  Источник: [parserInternals.c:2938](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-2938) · [parser.h:1603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=ru#line-1603) · [LMX adapter: document.lm2:116934](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-116934)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_5b0080da7067e19d).

  <a id="reading-method-capi_5b0080da7067e19d"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlFreeParserInputBuffer`](../../docs/core_catalog/bindings/document.lm2#L117006)

  Освободите memory, используемую буферизованным вводом анализатора.

  **Форма вызова [`xmlFreeParserInputBuffer`](../../docs/core_catalog/bindings/document.lm2#L117006):**

  ```lm2
  document.xml\libxml2\xmlFreeParserInputBuffer(input_in)
  ```

  **Реализация C:** [xmlIO.c:1411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=ru#line-1411)

  Источник: [xmlIO.c:1405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=ru#line-1405) · [xmlIO.h:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxmlIO.h&lang=ru#line-235) · [LMX adapter: document.lm2:117001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-117001)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_d9f8f8272aa7b02e).

  <a id="reading-method-capi_d9f8f8272aa7b02e"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlInitGlobals`](../../docs/core_catalog/bindings/document.lm2#L114382)

  **Форма вызова [`xmlInitGlobals`](../../docs/core_catalog/bindings/document.lm2#L114382):**

  ```lm2
  document.xml\libxml2\xmlInitGlobals()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарел: псевдоним #xmlInitParser.

  </details>

  **Реализация C:** [globals.c:350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fglobals.c&lang=ru#line-350)

  Источник: [globals.c:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fglobals.c&lang=ru#line-347) · [parser.h:1385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=ru#line-1385) · [LMX adapter: document.lm2:114330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-114330)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_f43fea9cd3c6ae31).

  <a id="reading-method-capi_f43fea9cd3c6ae31"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlInitNodeInfoSeq`](../../docs/core_catalog/bindings/document.lm2#L117023)

  Инициализировать (установить в исходное состояние) последовательность информации об узле

  **Форма вызова [`xmlInitNodeInfoSeq`](../../docs/core_catalog/bindings/document.lm2#L117023):**

  ```lm2
  document.xml\libxml2\xmlInitNodeInfoSeq(input_seq)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарело: не использовать.

  </details>

  **Реализация C:** [parserInternals.c:3539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-3539)

  Источник: [parserInternals.c:3531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-3531) · [parser.h:1657](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=ru#line-1657) · [LMX adapter: document.lm2:117011](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-117011)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_dd24c7a025727aa7).

  <a id="reading-method-capi_dd24c7a025727aa7"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlInitParser`](../../docs/core_catalog/bindings/document.lm2#L114620)

  Инициализация/Очистка

  **Форма вызова [`xmlInitParser`](../../docs/core_catalog/bindings/document.lm2#L114620):**

  ```lm2
  document.xml\libxml2\xmlInitParser()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  function инициализации parser XML.

  В более старых версиях рекомендуется вызывать эту function один раз из main thread перед использованием библиотеки в многопоточных программах.

  Начиная с 2.14.0,  нет различия между thread. Нет необходимости вызывать эту function.

  </details>

  **Реализация C:** [threads.c:404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fthreads.c&lang=ru#line-404)

  Источник: [threads.c:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fthreads.c&lang=ru#line-393) · [parser.h:1376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=ru#line-1376) · [LMX adapter: document.lm2:114591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-114591)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_3beece5f01d404ee).

  <a id="reading-method-capi_3beece5f01d404ee"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlInitParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L116700)

  Инициализировать context parser

  **Результат:** 0 в случае успеха и -1 в случае ошибки.

  **Форма вызова [`xmlInitParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L116700):**

  ```lm2
  document.xml\libxml2\xmlInitParserCtxt(input_ctxt)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарела: внутренняя function, которая в будущей версии станет частной.

  </details>

  **Реализация C:** [parserInternals.c:2933](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-2933)

  Источник: [parserInternals.c:2922](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-2922) · [parser.h:1598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=ru#line-1598) · [LMX adapter: document.lm2:116660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-116660)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_c17c453176d76ac7).

  <a id="reading-method-capi_c17c453176d76ac7"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlInitThreads`](../../docs/core_catalog/bindings/document.lm2#L114388)

  API всей библиотеки.

  **Форма вызова [`xmlInitThreads`](../../docs/core_catalog/bindings/document.lm2#L114388):**

  ```lm2
  document.xml\libxml2\xmlInitThreads()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарел: псевдоним #xmlInitParser.

  </details>

  **Реализация C:** [threads.c:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fthreads.c&lang=ru#line-313)

  Источник: [threads.c:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fthreads.c&lang=ru#line-309) · [threads.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fthreads.h&lang=ru#line-52) · [LMX adapter: document.lm2:114330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-114330)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_23330fa059ce8c0e).

  <a id="reading-method-capi_23330fa059ce8c0e"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlNewParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L114557)

  Работа с context parser.

  **Результат:** xmlParserCtxt или NULL.

  **Форма вызова [`xmlNewParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L114557):**

  ```lm2
  document.xml\libxml2\xmlNewParserCtxt()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Выделить и инициализировать новый context parser.

  </details>

  **Реализация C:** [parserInternals.c:3032](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-3032)

  Источник: [parserInternals.c:3025](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-3025) · [parser.h:1589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=ru#line-1589) · [LMX adapter: document.lm2:114550](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-114550)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_ed3204719edbb5d0).

  <a id="reading-method-capi_ed3204719edbb5d0"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlNewSAXParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L108033)

  Выделите и инициализируйте новый context анализатора SAX. Если userData равен NULL, context анализатора будет передан как пользовательские данные.

  **Результат:** xmlParserCtxt или NULL, если memory allocation не удалось.

  **Форма вызова [`xmlNewSAXParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L108033):**

  ```lm2
  document.xml\libxml2\xmlNewSAXParserCtxt(input_sax input_userData)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  поскольку: 2.11.0

  Если вы хотите поддерживать более старые версии, лучше всего вызвать #xmlNewParserCtxt и установить ctxt->sax с присвоением структуры.

  </details>

  **Реализация C:** [parserInternals.c:3053](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-3053)

  Источник: [parserInternals.c:3037](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-3037) · [parser.h:1595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=ru#line-1595) · [LMX adapter: document.lm2:108023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-108023)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_a77459f22857fce7).

  <a id="reading-method-capi_a77459f22857fce7"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlParserInputBufferCreateFd`](../../docs/core_catalog/bindings/document.lm2#L106618)

  Создайте буферизованный вход синтаксического анализатора для прогрессивного анализа входных данных из file descriptor.

  **Результат:** новый вход parser или NULL

  **Форма вызова [`xmlParserInputBufferCreateFd`](../../docs/core_catalog/bindings/document.lm2#L106618):**

  ```lm2
  document.xml\libxml2\xmlParserInputBufferCreateFd(input_fd input_enc)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарел: используйте #xmlNewInputFromFd.

  argument кодирования устарел и должен иметь значение XML_CHAR_ENCODING_NONE. Кодировку можно изменить с помощью
  #xmlSwitchEncoding или #xmlSwitchEncodingName позже.

  </details>

  **Реализация C:** [xmlIO.c:1871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=ru#line-1871)

  Источник: [xmlIO.c:1856](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=ru#line-1856) · [xmlIO.h:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxmlIO.h&lang=ru#line-208) · [LMX adapter: document.lm2:106609](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-106609)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_7ce094dd649808e5).

  <a id="reading-method-capi_7ce094dd649808e5"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlParserInputBufferCreateFile`](../../docs/core_catalog/bindings/document.lm2#L106867)

  Создайте буферизованный ввод синтаксического анализатора для прогрессивного анализа FILE * буферизованного ввода-вывода C.

  **Результат:** новый вход parser или NULL

  **Форма вызова [`xmlParserInputBufferCreateFile`](../../docs/core_catalog/bindings/document.lm2#L106867):**

  ```lm2
  document.xml\libxml2\xmlParserInputBufferCreateFile(input_file input_enc)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарело: не использовать.

  argument кодировки устарел и должен иметь значение XML_CHAR_ENCODING_NONE. Кодировку можно изменить с помощью
  #xmlSwitchEncoding или #xmlSwitchEncodingName позже.

  </details>

  **Реализация C:** [xmlIO.c:1751](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=ru#line-1751)

  Источник: [xmlIO.c:1736](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=ru#line-1736) · [xmlIO.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxmlIO.h&lang=ru#line-205) · [LMX adapter: document.lm2:106858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-106858)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_17c3038d03c1ae06).

  <a id="reading-method-capi_17c3038d03c1ae06"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlParserInputBufferCreateFilename`](../../docs/core_catalog/bindings/document.lm2#L106430)

  Создание буферизованных входных данных синтаксического анализатора для прогрессивного анализа файла. Автоматическая поддержка сжатых документов ZLIB/Compress предоставляется по умолчанию, если они обнаружены во время компиляции. Выполните проверку кодировки, если enc == XML_CHAR_ENCODING_NONE

  **Результат:** новый вход parser или NULL

  **Форма вызова [`xmlParserInputBufferCreateFilename`](../../docs/core_catalog/bindings/document.lm2#L106430):**

  ```lm2
  document.xml\libxml2\xmlParserInputBufferCreateFilename(input_URI input_enc)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Позволяет переопределить фактическую function с помощью
  #xmlParserInputBufferCreateFilenameDefault.

  устарел: используйте #xmlNewInputFromUrl.

  </details>

  **Реализация C:** [xmlIO.c:1595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=ru#line-1595)

  Источник: [xmlIO.c:1579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=ru#line-1579) · [xmlIO.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxmlIO.h&lang=ru#line-201) · [LMX adapter: document.lm2:106419](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-106419)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_f6e2fb028737d565).

  <a id="reading-method-capi_f6e2fb028737d565"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlParserInputBufferCreateFilenameDefault`](../../docs/core_catalog/bindings/document.lm2#L118020)

  Регистрирует callback для обработки входного файла URI.

  **Результат:** старое значение function регистрации

  **Форма вызова [`xmlParserInputBufferCreateFilenameDefault`](../../docs/core_catalog/bindings/document.lm2#L118020):**

  ```lm2
  document.xml\libxml2\xmlParserInputBufferCreateFilenameDefault(input_func)
  ```

  <a id="worked-capi_029187799f4659ad"></a>
  **Пример на LMX · `xmlParserInputBufferCreateFilenameDefault`**

  Соберём входные данные для `xmlParserInputBufferCreateFilenameDefault` в одном описании метода.

  ```lm2
  ReadXmlParserInputBufferCreateFilenameDefault:
      func :document.xml\libxml2\xmlParserInputBufferCreateFilenameFunc
      return: document.xml\libxml2\xmlParserInputBufferCreateFilenameFunc
      run:
          return: document.xml\libxml2\xmlParserInputBufferCreateFilenameDefault(func)
  ```

  При вызове `run` получим значение типа `xmlParserInputBufferCreateFilenameFunc`. Его можно передать следующему методу с таким же типом входа.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарело: используйте #xmlCtxtSetResourceLoader или аналогичные function.

  </details>

  **Реализация C:** [xmlIO.c:2174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=ru#line-2174)

  Источник: [xmlIO.c:2165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=ru#line-2165) · [xmlIO.h:383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxmlIO.h&lang=ru#line-383) · [LMX adapter: document.lm2:118013](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-118013)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_029187799f4659ad).

  <a id="reading-method-capi_029187799f4659ad"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlParserInputBufferCreateIO`](../../docs/core_catalog/bindings/document.lm2#L114225)

  Создайте буферизованный ввод синтаксического анализатора для прогрессивного анализа ввода от обработчика ввода-вывода.

  **Результат:** новый вход parser или NULL

  **Форма вызова [`xmlParserInputBufferCreateIO`](../../docs/core_catalog/bindings/document.lm2#L114225):**

  ```lm2
  document.xml\libxml2\xmlParserInputBufferCreateIO(input_ioread input_ioclose input_ioctx input_enc)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарел: используйте #xmlNewInputFromIO.

  argument кодирования устарел и должен иметь значение XML_CHAR_ENCODING_NONE. Кодировку можно изменить с помощью
  #xmlSwitchEncoding или #xmlSwitchEncodingName позже.

  </details>

  **Реализация C:** [xmlIO.c:2115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=ru#line-2115)

  Источник: [xmlIO.c:2098](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=ru#line-2098) · [xmlIO.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxmlIO.h&lang=ru#line-217) · [LMX adapter: document.lm2:114212](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-114212)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_255bf2c48dd7641e).

  <a id="reading-method-capi_255bf2c48dd7641e"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlParserInputBufferCreateMem`](../../docs/core_catalog/bindings/document.lm2#L106224)

  Создайте input buffer анализатора для анализа из области memory.

  **Результат:** новый вход parser или NULL в случае ошибки.

  **Форма вызова [`xmlParserInputBufferCreateMem`](../../docs/core_catalog/bindings/document.lm2#L106224):**

  ```lm2
  document.xml\libxml2\xmlParserInputBufferCreateMem(input_mem input_size input_enc)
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

  Источник: [xmlIO.c:1977](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=ru#line-1977) · [xmlIO.h:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxmlIO.h&lang=ru#line-211) · [LMX adapter: document.lm2:106213](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-106213)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_c326af8f7db16ae3).

  <a id="reading-method-capi_c326af8f7db16ae3"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlParserInputBufferCreateStatic`](../../docs/core_catalog/bindings/document.lm2#L106233)

  Создайте input buffer анализатора для анализа из области memory.

  **Результат:** новый вход parser или NULL в случае ошибки.

  **Форма вызова [`xmlParserInputBufferCreateStatic`](../../docs/core_catalog/bindings/document.lm2#L106233):**

  ```lm2
  document.xml\libxml2\xmlParserInputBufferCreateStatic(input_mem input_size input_enc)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарел: используйте #xmlNewInputFromMemory.

  Эта function предполагает, что содержимое input buffer остается действительным до тех пор, пока документ не будет проанализирован. В противном случае используйте #xmlParserInputBufferCreateMem.

  argument кодировки устарел и должен иметь значение XML_CHAR_ENCODING_NONE. Кодировку можно изменить с помощью
  #xmlSwitchEncoding или #xmlSwitchEncodingName позже.

  </details>

  **Реализация C:** [xmlIO.c:2023](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=ru#line-2023)

  Источник: [xmlIO.c:2004](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=ru#line-2004) · [xmlIO.h:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxmlIO.h&lang=ru#line-214) · [LMX adapter: document.lm2:106213](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-106213)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_91011754c7adca40).

  <a id="reading-method-capi_91011754c7adca40"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlParserInputBufferGrow`](../../docs/core_catalog/bindings/document.lm2#L111947)

  Увеличение содержимого input buffer, старые данные сохраняются. Эта процедура обрабатывает перекодирование I18N во внутренний UTF-8 . Эта процедура используется при работе анализатора в обычном (вытягивающем) режиме.

  **Результат:** количество символов, прочитанных и сохраненных в buffer, или -1 в случае ошибки.

  **Форма вызова [`xmlParserInputBufferGrow`](../../docs/core_catalog/bindings/document.lm2#L111947):**

  ```lm2
  document.xml\libxml2\xmlParserInputBufferGrow(input_in input_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  </details>

  **Реализация C:** [xmlIO.c:2290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=ru#line-2290)

  Источник: [xmlIO.c:2277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=ru#line-2277) · [xmlIO.h:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxmlIO.h&lang=ru#line-227) · [LMX adapter: document.lm2:111937](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-111937)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_8ac8f86d4b9abbfb).

  <a id="reading-method-capi_8ac8f86d4b9abbfb"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlParserInputBufferPush`](../../docs/core_catalog/bindings/document.lm2#L111972)

  Поместить содержимое массива во input buffer. Эта процедура обрабатывает перекодирование I18N во внутренний UTF-8 . Это используется при работе анализатора в прогрессивном (push) режиме.

  **Результат:** количество символов, прочитанных и сохраненных в buffer, или -1 в случае ошибки.

  **Форма вызова [`xmlParserInputBufferPush`](../../docs/core_catalog/bindings/document.lm2#L111972):**

  ```lm2
  document.xml\libxml2\xmlParserInputBufferPush(input_in input_len input_buf)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  </details>

  **Реализация C:** [xmlIO.c:2222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=ru#line-2222)

  Источник: [xmlIO.c:2208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=ru#line-2208) · [xmlIO.h:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxmlIO.h&lang=ru#line-231) · [LMX adapter: document.lm2:111960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-111960)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_773fe6fafe523cc9).

  <a id="reading-method-capi_773fe6fafe523cc9"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlParserInputBufferRead`](../../docs/core_catalog/bindings/document.lm2#L111955)

  То же, что #xmlParserInputBufferGrow.

  **Результат:** количество символов, прочитанных и сохраненных в buffer, или -1 в случае ошибки.

  **Форма вызова [`xmlParserInputBufferRead`](../../docs/core_catalog/bindings/document.lm2#L111955):**

  ```lm2
  document.xml\libxml2\xmlParserInputBufferRead(input_in input_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  </details>

  **Реализация C:** [xmlIO.c:2377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=ru#line-2377)

  Источник: [xmlIO.c:2366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=ru#line-2366) · [xmlIO.h:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxmlIO.h&lang=ru#line-223) · [LMX adapter: document.lm2:111937](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-111937)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_2a23be77ad9709db).

  <a id="reading-method-capi_2a23be77ad9709db"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlParserInputGrow`](../../docs/core_catalog/bindings/document.lm2#L112000)

  Эта function увеличивает входные данные для анализатора. Он пытается сохранить pointer на input buffer и сохранить уже прочитанные данные.

  **Результат:** прочитанная сумма char или -1 в случае ошибки, 0 указывает конец этой сущности

  **Форма вызова [`xmlParserInputGrow`](../../docs/core_catalog/bindings/document.lm2#L112000):**

  ```lm2
  document.xml\libxml2\xmlParserInputGrow(input_in input_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарело: не использовать.

  </details>

  **Реализация C:** [parserInternals.c:710](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-710)

  Источник: [parserInternals.c:698](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-698) · [parser.h:1398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=ru#line-1398) · [LMX adapter: document.lm2:111990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-111990)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_d91fccfdbad40026).

  <a id="reading-method-capi_d91fccfdbad40026"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlParserInputRead`](../../docs/core_catalog/bindings/document.lm2#L111986)

  function ввода

  **Форма вызова [`xmlParserInputRead`](../../docs/core_catalog/bindings/document.lm2#L111986):**

  ```lm2
  document.xml\libxml2\xmlParserInputRead(input_in input_len)
  ```

  **Реализация C:** [parserInternals.c:605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-605)

  Источник: [parser.h:1390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=ru#line-1390) · [LMX adapter: document.lm2:111977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-111977) · [parser.h:1395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=ru#line-1395) · [LMX adapter: document.lm2:111977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-111977)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_249ee86a49156b47).

  <a id="reading-method-capi_249ee86a49156b47"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlParserInputShrink`](../../docs/core_catalog/bindings/document.lm2#L116987)

  Эта function удаляет использованные входные данные для синтаксического анализатора.

  **Форма вызова [`xmlParserInputShrink`](../../docs/core_catalog/bindings/document.lm2#L116987):**

  ```lm2
  document.xml\libxml2\xmlParserInputShrink(input_in)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарело: не использовать.

  </details>

  **Реализация C:** [parserInternals.c:779](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-779)

  Источник: [parserInternals.c:771](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-771) · [parserInternals.h:539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FparserInternals.h&lang=ru#line-539) · [LMX adapter: document.lm2:116981](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-116981)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_328781b95db59142).

  <a id="reading-method-capi_328781b95db59142"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlThrDefParserInputBufferCreateFilenameDefault`](../../docs/core_catalog/bindings/document.lm2#L118031)

  Установите значение по умолчанию для каждого thread.

  **Результат:** старое значение

  **Форма вызова [`xmlThrDefParserInputBufferCreateFilenameDefault`](../../docs/core_catalog/bindings/document.lm2#L118031):**

  ```lm2
  document.xml\libxml2\xmlThrDefParserInputBufferCreateFilenameDefault(input_func)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарело: вызовите #xmlParserInputBufferCreateFilenameDefault в каждом thread.

  </details>

  **Реализация C:** [globals.c:1117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fglobals.c&lang=ru#line-1117)

  Источник: [globals.c:1107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fglobals.c&lang=ru#line-1107) · [xmlIO.h:394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxmlIO.h&lang=ru#line-394) · [LMX adapter: document.lm2:118024](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-118024)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_48a7c81387b4c0ad).

  <a id="reading-method-capi_48a7c81387b4c0ad"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

### Разбор целого источника и порций

| Аргументы | Назначение и использование |
| --- | --- |
| `ctxt`, `doc`, `cur`, `parser` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `URL`, `encoding`, `options`, `size`, `buffer`, `filename`, `fd`, `chunk` | Файл/URI, дескриптор или порция исходных байтов с длиной. Encoding задаёт кодировку, options — режим разбора; terminate завершает push-поток. |
| `sax`, `user_data`, `ioread`, `ioclose`, `ioctx` | SAX и I/O-обработчики с пользовательским состоянием. Err/warn/serror получают диагностику; ioread/ioclose обслуживают открытый источник. |

- [`document.xml\xml_parse_file`](../../docs/core_catalog/bindings/document.lm2#L104890)

  Разобрать файл, создав xml_doc

  **Результат:** Любые ошибки, обнаруженные при разборе.

  **Форма вызова [`apr_xml_parse_file`](../../docs/core_catalog/bindings/document.lm2#L104890):**

  ```lm2
  document.xml\apr_util\xml_parse_file(input_p input_parser input_ppdoc input_xmlfd input_buffer_length)
  ```

  **Реализация C:** [apr_xml.c:534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fxml%2Fapr_xml.c&lang=ru#line-534)

  Источник: [apr_xml.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_xml.h&lang=ru#line-217) · [LMX adapter: document.lm2:104874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-104874) · [apr_xml.h:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_xml.h&lang=ru#line-227) · [LMX adapter: document.lm2:104874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-104874)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_36e7bcad6e0d9fe8).

  <a id="reading-method-capi_36e7bcad6e0d9fe8"></a>

  [По теме: Как path, file handle и filesystem связывают имя с хранилищем](../read.html?doc=html/reading/files-paths.ru.md&lang=ru)

- [`document.xml\xmlParseBalancedChunkMemory`](../../docs/core_catalog/bindings/document.lm2#L109823)

  Разобрать хорошо сбалансированный фрагмент документа XML, вызываемый анализатором. Допустимая последовательность для хорошо сбалансированного фрагмента — это та, которая определяется созданием контента в грамматике XML:

  **Результат:** 0, если чанк хорошо сбалансирован, -1 в случае проблемы с аргументами и error code синтаксического анализатора в противном случае.

  **Форма вызова [`xmlParseBalancedChunkMemory`](../../docs/core_catalog/bindings/document.lm2#L109823):**

  ```lm2
  document.xml\libxml2\xmlParseBalancedChunkMemory(input_doc input_sax input_user_data input_depth input_string input_lst)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  [43] содержимое ::= (элемент | CharData | Ссылка | CDSect | PI |
  Комментарий)*

  Эта function использует устаревшие глобальные переменные для установки параметров синтаксического анализатора, которые по умолчанию равны XML_PARSE_NODICT.

  </details>

  **Реализация C:** [parser.c:12019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-12019)

  Источник: [parser.c:11996](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-11996) · [parser.h:1551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=ru#line-1551) · [LMX adapter: document.lm2:109805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-109805)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_f8d6ee9c04d019c9).

  <a id="reading-method-capi_f8d6ee9c04d019c9"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlParseBalancedChunkMemoryRecover`](../../docs/core_catalog/bindings/document.lm2#L109847)

  Разобрать хорошо сбалансированный фрагмент документа XML.

  **Результат:** 0, если чанк хорошо сбалансирован, или error code синтаксического анализатора в противном случае.

  **Форма вызова [`xmlParseBalancedChunkMemoryRecover`](../../docs/core_catalog/bindings/document.lm2#L109847):**

  ```lm2
  document.xml\libxml2\xmlParseBalancedChunkMemoryRecover(input_doc input_sax input_user_data input_depth input_string input_lst input_recover)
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

  Источник: [parser.c:12244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-12244) · [parser.h:1566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=ru#line-1566) · [LMX adapter: document.lm2:109828](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-109828)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_ceb9c5952b34456c).

  <a id="reading-method-capi_ceb9c5952b34456c"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlParseChunk`](../../docs/core_catalog/bindings/document.lm2#L111165)

  Разобрать фрагмент memory в режиме push-parser.

  **Результат:** код xmlParserErrors (0 в случае успеха).

  **Форма вызова [`xmlParseChunk`](../../docs/core_catalog/bindings/document.lm2#L111165):**

  ```lm2
  document.xml\libxml2\xmlParseChunk(input_ctxt input_chunk input_size input_terminate)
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

  Источник: [parser.c:11247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-11247) · [parser.h:1625](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=ru#line-1625) · [LMX adapter: document.lm2:111153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-111153)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_22319693fbff3cb5).

  <a id="reading-method-capi_22319693fbff3cb5"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlParseDoc`](../../docs/core_catalog/bindings/document.lm2#L115038)

  Базовые интерфейсы синтаксического анализа

  **Результат:** Полученное дерево документа.

  **Форма вызова [`xmlParseDoc`](../../docs/core_catalog/bindings/document.lm2#L115038):**

  ```lm2
  document.xml\libxml2\xmlParseDoc(input_cur)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Разберите документ XML в memory и постройте дерево.

  Эта function использует устаревшие глобальные переменные для установки параметров синтаксического анализатора, которые по умолчанию равны XML_PARSE_NODICT.

  устарел: используйте #xmlReadDoc.

  </details>

  **Реализация C:** [parser.c:13018](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-13018)

  Источник: [parser.c:13005](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-13005) · [parser.h:1401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=ru#line-1401) · [LMX adapter: document.lm2:115031](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-115031)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_18bc299459598d7a).

  <a id="reading-method-capi_18bc299459598d7a"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlParseDocTypeDecl`](../../docs/core_catalog/bindings/document.lm2#L116572)

  Анализ объявления DOCTYPE

  **Форма вызова [`xmlParseDocTypeDecl`](../../docs/core_catalog/bindings/document.lm2#L116572):**

  ```lm2
  document.xml\libxml2\xmlParseDocTypeDecl(input_ctxt)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  [28] doctypedecl ::= '<!DOCTYPE' S Name (S ExternalID)? S?
  ('[' (markupdecl | PEReference | S)* ']' S?)? '>'

  [ VC: type корневого элемента ] Имя в объявлении type документа должно соответствовать type элемента корневого элемента.

  </details>

  **Реализация C:** [parser.c:7971](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-7971)

  Источник: [parser.c:7955](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-7955) · [parserInternals.h:434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FparserInternals.h&lang=ru#line-434) · [LMX adapter: document.lm2:116536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-116536)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_3f6addf2fab354d6).

  <a id="reading-method-capi_3f6addf2fab354d6"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlParseDocument`](../../docs/core_catalog/bindings/document.lm2#L116707)

  Менее распространенные процедуры и интерфейсы SAX.

  **Результат:** 0, -1  в случае ошибки.

  **Форма вызова [`xmlParseDocument`](../../docs/core_catalog/bindings/document.lm2#L116707):**

  ```lm2
  document.xml\libxml2\xmlParseDocument(input_ctxt)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Разберите документ XML и вызовите обработчики SAX. Это полезно, если вас интересуют только пользовательские callback SAX. Если вам нужно дерево документов, используйте #xmlCtxtParseDocument.

  </details>

  **Реализация C:** [parser.c:10418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-10418)

  Источник: [parser.c:10408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-10408) · [parser.h:1465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=ru#line-1465) · [LMX adapter: document.lm2:116660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-116660)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_288d421a26e79d05).

  <a id="reading-method-capi_288d421a26e79d05"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlParseFile`](../../docs/core_catalog/bindings/document.lm2#L105543)

  Разберите файл XML и постройте дерево. Автоматическая поддержка сжатых документов ZLIB/Compress предоставляется по умолчанию, если они обнаружены во время компиляции.

  **Результат:** результирующее дерево документа, если файл был правильно сформирован, в противном случае NULL.

  **Форма вызова [`xmlParseFile`](../../docs/core_catalog/bindings/document.lm2#L105543):**

  ```lm2
  document.xml\libxml2\xmlParseFile(input_filename)
  ```

  <a id="worked-capi_a1d43ad08f523e3c"></a>
  **Пример на LMX · `xmlParseFile`**

  Сохраним адрес, возвращённый `xmlParseFile`, и проверим его перед обращением к данным.

  ```lm2
  address :@document.xml\libxml2\xmlDoc document.xml\libxml2\xmlParseFile(filename)
  hasAddress :int (address != 0)
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function использует устаревшие глобальные переменные для установки параметров синтаксического анализатора, которые по умолчанию равны XML_PARSE_NODICT.

  устарел: используйте #xmlReadFile.

  </details>

  **Реализация C:** [parser.c:12615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-12615)

  Источник: [parser.c:12600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-12600) · [parser.h:1408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=ru#line-1408) · [LMX adapter: document.lm2:105535](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105535)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_a1d43ad08f523e3c).

  <a id="reading-method-capi_a1d43ad08f523e3c"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlParseMemory`](../../docs/core_catalog/bindings/document.lm2#L106045)

  Разберите блок memory XML и постройте дерево.

  **Результат:** Полученное дерево документа.

  **Форма вызова [`xmlParseMemory`](../../docs/core_catalog/bindings/document.lm2#L106045):**

  ```lm2
  document.xml\libxml2\xmlParseMemory(input_buffer input_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function использует устаревшие глобальные переменные для установки параметров синтаксического анализатора, которые по умолчанию равны XML_PARSE_NODICT.

  устарел: используйте #xmlReadMemory.

  </details>

  **Реализация C:** [parser.c:12853](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-12853)

  Источник: [parser.c:12840](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-12840) · [parser.h:1410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=ru#line-1410) · [LMX adapter: document.lm2:106036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-106036)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_21d6a658ecffcfbd).

  <a id="reading-method-capi_21d6a658ecffcfbd"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlReadDoc`](../../docs/core_catalog/bindings/document.lm2#L107406)

  Удобная function для анализа документа XML из string с нулевым завершением.

  **Результат:** Полученное дерево документа.

  **Форма вызова [`xmlReadDoc`](../../docs/core_catalog/bindings/document.lm2#L107406):**

  ```lm2
  document.xml\libxml2\xmlReadDoc(input_cur input_URL input_encoding input_options)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Подробнее см. #xmlCtxtReadDoc.

  </details>

  **Реализация C:** [parser.c:13406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-13406)

  Источник: [parser.c:13393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-13393) · [parser.h:1984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=ru#line-1984) · [LMX adapter: document.lm2:107394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-107394)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_45388286e6f224c8).

  <a id="reading-method-capi_45388286e6f224c8"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlReadFd`](../../docs/core_catalog/bindings/document.lm2#L106528)

  Проанализируйте XML из file descriptor и постройте дерево.

  **Результат:** Полученное дерево документа.

  **Форма вызова [`xmlReadFd`](../../docs/core_catalog/bindings/document.lm2#L106528):**

  ```lm2
  document.xml\libxml2\xmlReadFd(input_fd input_URL input_encoding input_options)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Подробнее см. #xmlCtxtReadFd.

  обратите внимание, что file descriptor не будет закрыт при освобождении или сбросе context.

  </details>

  **Реализация C:** [parser.c:13530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-13530)

  Источник: [parser.c:13515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-13515) · [parser.h:1999](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=ru#line-1999) · [LMX adapter: document.lm2:106516](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-106516)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_f47d8fafcd2f5c79).

  <a id="reading-method-capi_f47d8fafcd2f5c79"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlReadFile`](../../docs/core_catalog/bindings/document.lm2#L105897)

  Удобная function для анализа файла XML из файловой системы или глобального, определяемого пользователем loader ресурсов.

  **Результат:** Полученное дерево документа.

  **Форма вызова [`xmlReadFile`](../../docs/core_catalog/bindings/document.lm2#L105897):**

  ```lm2
  document.xml\libxml2\xmlReadFile(input_URL input_encoding input_options)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если передано имя файла "-", function будет читать из стандартного ввода.
  Эта function потенциально небезопасна и может быть удалена из более поздних версий.

  Подробнее см. #xmlCtxtReadFile.

  </details>

  **Реализация C:** [parser.c:13445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-13445)

  Источник: [parser.c:13429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-13429) · [parser.h:1989](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=ru#line-1989) · [LMX adapter: document.lm2:105887](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105887)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_55e741b9a069731c).

  <a id="reading-method-capi_55e741b9a069731c"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlReadIO`](../../docs/core_catalog/bindings/document.lm2#L114186)

  Разберите документ XML на основе function ввода-вывода и context и постройте дерево.

  **Результат:** Полученное дерево документа.

  **Форма вызова [`xmlReadIO`](../../docs/core_catalog/bindings/document.lm2#L114186):**

  ```lm2
  document.xml\libxml2\xmlReadIO(input_ioread input_ioclose input_ioctx input_URL input_encoding input_options)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Подробнее см. #xmlCtxtReadIO.

  </details>

  **Реализация C:** [parser.c:13565](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-13565)

  Источник: [parser.c:13551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-13551) · [parser.h:2004](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=ru#line-2004) · [LMX adapter: document.lm2:114170](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-114170)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_1e07d333cda9bde2).

  <a id="reading-method-capi_1e07d333cda9bde2"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlReadMemory`](../../docs/core_catalog/bindings/document.lm2#L106155)

  Разобрать XML-документ из memory и построить дерево. input buffer не должен содержать null terminator.

  **Результат:** Полученное дерево документа.

  **Форма вызова [`xmlReadMemory`](../../docs/core_catalog/bindings/document.lm2#L106155):**

  ```lm2
  document.xml\libxml2\xmlReadMemory(input_buffer input_size input_URL input_encoding input_options)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Подробности см. в #xmlCtxtReadMemory.

  </details>

  **Реализация C:** [parser.c:13489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-13489)

  Источник: [parser.c:13475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-13475) · [parser.h:1993](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=ru#line-1993) · [LMX adapter: document.lm2:106141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-106141)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_4fd3577d9439e6cd).

  <a id="reading-method-capi_4fd3577d9439e6cd"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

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
          input :[]char "<sensor rate='42'/>\0"
          xmlDocument :@document.xml\libxml2\xmlDoc document.xml\xmlReadMemory(@input[0], (cast: (int) standard.strlen(@input[0])), "sensor.xml", 0, scientific_formats_libxml2.XML_PARSE_NONET())
          standard.assert(xmlDocument != 0)
          root :@document.xml\libxml2\xmlNode document.xml\xmlDocGetRootElement(xmlDocument)
          standard.assert(root != 0 && document.xml\xmlStrEqual(root\name, (cast: (const: @(document.xml\libxml2\xmlChar)) "sensor")))
          rate :@document.xml\libxml2\xmlChar document.xml\xmlGetProp(root, (cast: (const: @(document.xml\libxml2\xmlChar)) "rate"))
          standard.assert(rate != 0 && document.xml\xmlStrEqual(rate, (cast: (const: @(document.xml\libxml2\xmlChar)) "42")))
          scientific_formats_libxml2.freeString(rate)
          document.xml\xmlFreeDoc(xmlDocument)
          standard.puts("XML sensor rate: 42")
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

- [`document.xml\xmlDefaultSAXHandlerInit`](../../docs/core_catalog/bindings/document.lm2#L114365)

  Инициализируйте обработчик SAX2 по умолчанию.

  **Форма вызова [`xmlDefaultSAXHandlerInit`](../../docs/core_catalog/bindings/document.lm2#L114365):**

  ```lm2
  document.xml\libxml2\xmlDefaultSAXHandlerInit()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарела: эта function не используется. Вызовите #xmlInitParser, чтобы инициализировать библиотеку.

  </details>

  **Реализация C:** [SAX2.c:2785](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=ru#line-2785)

  Источник: [SAX2.c:2777](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=ru#line-2777) · [SAX2.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FSAX2.h&lang=ru#line-169) · [LMX adapter: document.lm2:114330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-114330)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_9cdd0b2fd2e71cef).

  <a id="reading-method-capi_9cdd0b2fd2e71cef"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlSAX2AttributeDecl`](../../docs/core_catalog/bindings/document.lm2#L107141)

  Определение атрибута было проанализировано

  **Форма вызова [`xmlSAX2AttributeDecl`](../../docs/core_catalog/bindings/document.lm2#L107141):**

  ```lm2
  document.xml\libxml2\xmlSAX2AttributeDecl(input_ctx input_elem input_fullname input_type input_def input_defaultValue input_tree)
  ```

  **Реализация C:** [SAX2.c:614](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=ru#line-614)

  Источник: [SAX2.c:602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=ru#line-602) · [SAX2.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FSAX2.h&lang=ru#line-73) · [LMX adapter: document.lm2:107126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-107126)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_c84f8c462134ce35).

  <a id="reading-method-capi_c84f8c462134ce35"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlSAX2CDataBlock`](../../docs/core_catalog/bindings/document.lm2#L107045)

  вызывается, когда блок pcdata был проанализирован

  **Форма вызова [`xmlSAX2CDataBlock`](../../docs/core_catalog/bindings/document.lm2#L107045):**

  ```lm2
  document.xml\libxml2\xmlSAX2CDataBlock(input_ctx input_value input_len)
  ```

  **Реализация C:** [SAX2.c:2679](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=ru#line-2679)

  Источник: [SAX2.c:2671](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=ru#line-2671) · [SAX2.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FSAX2.h&lang=ru#line-144) · [LMX adapter: document.lm2:107036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-107036)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_16ca3f2e3cc30747).

  <a id="reading-method-capi_16ca3f2e3cc30747"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlSAX2Characters`](../../docs/core_catalog/bindings/document.lm2#L107025)

  получение некоторых символов от parser.

  **Форма вызова [`xmlSAX2Characters`](../../docs/core_catalog/bindings/document.lm2#L107025):**

  ```lm2
  document.xml\libxml2\xmlSAX2Characters(input_ctx input_ch input_len)
  ```

  **Реализация C:** [SAX2.c:2605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=ru#line-2605)

  Источник: [SAX2.c:2597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=ru#line-2597) · [SAX2.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FSAX2.h&lang=ru#line-129) · [LMX adapter: document.lm2:107016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-107016)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_2884f0b5e6900a03).

  <a id="reading-method-capi_2884f0b5e6900a03"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlSAX2Comment`](../../docs/core_catalog/bindings/document.lm2#L107001)

  #xmlSAX2Comment был проанализирован.

  **Форма вызова [`xmlSAX2Comment`](../../docs/core_catalog/bindings/document.lm2#L107001):**

  ```lm2
  document.xml\libxml2\xmlSAX2Comment(input_ctx input_value)
  ```

  **Реализация C:** [SAX2.c:2655](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=ru#line-2655)

  Источник: [SAX2.c:2648](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=ru#line-2648) · [SAX2.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FSAX2.h&lang=ru#line-141) · [LMX adapter: document.lm2:106994](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-106994)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_9bd299b46488aa61).

  <a id="reading-method-capi_9bd299b46488aa61"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlSAX2ElementDecl`](../../docs/core_catalog/bindings/document.lm2#L107080)

  Определение элемента было проанализировано

  **Форма вызова [`xmlSAX2ElementDecl`](../../docs/core_catalog/bindings/document.lm2#L107080):**

  ```lm2
  document.xml\libxml2\xmlSAX2ElementDecl(input_ctx input_name input_type input_content)
  ```

  **Реализация C:** [SAX2.c:675](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=ru#line-675)

  Источник: [SAX2.c:666](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=ru#line-666) · [SAX2.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FSAX2.h&lang=ru#line-81) · [LMX adapter: document.lm2:107069](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-107069)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_4a15997001572432).

  <a id="reading-method-capi_4a15997001572432"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlSAX2EndDocument`](../../docs/core_catalog/bindings/document.lm2#L114847)

  вызывается, когда обнаружен конец документа.

  **Форма вызова [`xmlSAX2EndDocument`](../../docs/core_catalog/bindings/document.lm2#L114847):**

  ```lm2
  document.xml\libxml2\xmlSAX2EndDocument(input_ctx)
  ```

  **Реализация C:** [SAX2.c:842](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=ru#line-842)

  Источник: [SAX2.c:836](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=ru#line-836) · [SAX2.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FSAX2.h&lang=ru#line-100) · [LMX adapter: document.lm2:114836](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-114836)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_2773a702b8ac3fb3).

  <a id="reading-method-capi_2773a702b8ac3fb3"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlSAX2EndElement`](../../docs/core_catalog/bindings/document.lm2#L106958)

  **Форма вызова [`xmlSAX2EndElement`](../../docs/core_catalog/bindings/document.lm2#L106958):**

  ```lm2
  document.xml\libxml2\xmlSAX2EndElement(input_ctx input_name)
  ```

  **Реализация C:** [SAX2.c:1747](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=ru#line-1747)

  Источник: [SAX2.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FSAX2.h&lang=ru#line-108) · [LMX adapter: document.lm2:106951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-106951)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_462ad1d6b0014bd8).

  <a id="reading-method-capi_462ad1d6b0014bd8"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlSAX2EndElementNs`](../../docs/core_catalog/bindings/document.lm2#L107154)

  **Форма вызова [`xmlSAX2EndElementNs`](../../docs/core_catalog/bindings/document.lm2#L107154):**

  ```lm2
  document.xml\libxml2\xmlSAX2EndElementNs(input_ctx input_localname input_prefix input_URI)
  ```

  **Реализация C:** [SAX2.c:2417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=ru#line-2417)

  Источник: [SAX2.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FSAX2.h&lang=ru#line-121) · [LMX adapter: document.lm2:107146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-107146)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_c2c95ba77a451601).

  <a id="reading-method-capi_c2c95ba77a451601"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlSAX2ExternalSubset`](../../docs/core_catalog/bindings/document.lm2#L107167)

  callback при объявлении внешнего подмножества.

  **Форма вызова [`xmlSAX2ExternalSubset`](../../docs/core_catalog/bindings/document.lm2#L107167):**

  ```lm2
  document.xml\libxml2\xmlSAX2ExternalSubset(input_ctx input_name input_publicId input_systemId)
  ```

  **Реализация C:** [SAX2.c:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=ru#line-272)

  Источник: [SAX2.c:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=ru#line-263) · [SAX2.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FSAX2.h&lang=ru#line-50) · [LMX adapter: document.lm2:107158](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-107158)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_4fe867711b829aee).

  <a id="reading-method-capi_4fe867711b829aee"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlSAX2GetColumnNumber`](../../docs/core_catalog/bindings/document.lm2#L114749)

  Укажите номер столбца текущей точки синтаксического анализа.

  **Результат:** int

  **Форма вызова [`xmlSAX2GetColumnNumber`](../../docs/core_catalog/bindings/document.lm2#L114749):**

  ```lm2
  document.xml\libxml2\xmlSAX2GetColumnNumber(input_ctx)
  ```

  **Реализация C:** [SAX2.c:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=ru#line-182)

  Источник: [SAX2.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=ru#line-175) · [SAX2.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FSAX2.h&lang=ru#line-35) · [LMX adapter: document.lm2:114742](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-114742)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_3590593f0b3691eb).

  <a id="reading-method-capi_3590593f0b3691eb"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlSAX2GetLineNumber`](../../docs/core_catalog/bindings/document.lm2#L114756)

  Укажите номер строки текущей точки синтаксического анализа.

  **Результат:** int

  **Форма вызова [`xmlSAX2GetLineNumber`](../../docs/core_catalog/bindings/document.lm2#L114756):**

  ```lm2
  document.xml\libxml2\xmlSAX2GetLineNumber(input_ctx)
  ```

  <a id="worked-capi_bce850cf11405c1f"></a>
  **Пример на LMX · `xmlSAX2GetLineNumber`**

  Сравним результат `xmlSAX2GetLineNumber` с порогом 16, включая саму границу.

  ```lm2
  int:
      measured := document.xml\libxml2\xmlSAX2GetLineNumber(ctx)
      atLeast16 := measured >= 16
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  **Реализация C:** [SAX2.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=ru#line-168)

  Источник: [SAX2.c:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=ru#line-161) · [SAX2.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FSAX2.h&lang=ru#line-33) · [LMX adapter: document.lm2:114742](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-114742)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_bce850cf11405c1f).

  <a id="reading-method-capi_bce850cf11405c1f"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlSAX2GetPublicId`](../../docs/core_catalog/bindings/document.lm2#L114814)

  **Форма вызова [`xmlSAX2GetPublicId`](../../docs/core_catalog/bindings/document.lm2#L114814):**

  ```lm2
  document.xml\libxml2\xmlSAX2GetPublicId(input_ctx)
  ```

  **Реализация C:** [SAX2.c:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=ru#line-140)

  Источник: [SAX2.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FSAX2.h&lang=ru#line-25) · [LMX adapter: document.lm2:114809](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-114809)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_5aa9728af4370530).

  <a id="reading-method-capi_5aa9728af4370530"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlSAX2GetSystemId`](../../docs/core_catalog/bindings/document.lm2#L114821)

  Предоставляет систему ID, в основном URL или имя файла, например. http://www.sgmlsource.com/dtds/memo.dtd

  **Результат:** а xmlChar *

  **Форма вызова [`xmlSAX2GetSystemId`](../../docs/core_catalog/bindings/document.lm2#L114821):**

  ```lm2
  document.xml\libxml2\xmlSAX2GetSystemId(input_ctx)
  ```

  **Реализация C:** [SAX2.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=ru#line-154)

  Источник: [SAX2.c:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=ru#line-146) · [SAX2.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FSAX2.h&lang=ru#line-27) · [LMX adapter: document.lm2:114809](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-114809)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_46fae306a6c4655c).

  <a id="reading-method-capi_46fae306a6c4655c"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlSAX2HasExternalSubset`](../../docs/core_catalog/bindings/document.lm2#L114763)

  Есть ли у этого документа внешнее подмножество?

  **Результат:** 1, если правда

  **Форма вызова [`xmlSAX2HasExternalSubset`](../../docs/core_catalog/bindings/document.lm2#L114763):**

  ```lm2
  document.xml\libxml2\xmlSAX2HasExternalSubset(input_ctx)
  ```

  **Реализация C:** [SAX2.c:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=ru#line-224)

  Источник: [SAX2.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=ru#line-217) · [SAX2.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FSAX2.h&lang=ru#line-42) · [LMX adapter: document.lm2:114742](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-114742)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_eb076e4e487e916c).

  <a id="reading-method-capi_eb076e4e487e916c"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlSAX2HasInternalSubset`](../../docs/core_catalog/bindings/document.lm2#L114770)

  Есть ли у этого документа внутреннее подмножество

  **Результат:** 1, если правда

  **Форма вызова [`xmlSAX2HasInternalSubset`](../../docs/core_catalog/bindings/document.lm2#L114770):**

  ```lm2
  document.xml\libxml2\xmlSAX2HasInternalSubset(input_ctx)
  ```

  **Реализация C:** [SAX2.c:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=ru#line-210)

  Источник: [SAX2.c:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=ru#line-203) · [SAX2.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FSAX2.h&lang=ru#line-40) · [LMX adapter: document.lm2:114742](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-114742)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_8e12b6f8a12e3152).

  <a id="reading-method-capi_8e12b6f8a12e3152"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlSAX2IgnorableWhitespace`](../../docs/core_catalog/bindings/document.lm2#L107032)

  **Форма вызова [`xmlSAX2IgnorableWhitespace`](../../docs/core_catalog/bindings/document.lm2#L107032):**

  ```lm2
  document.xml\libxml2\xmlSAX2IgnorableWhitespace(input_ctx input_ch input_len)
  ```

  **Реализация C:** [SAX2.c:2619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=ru#line-2619)

  Источник: [SAX2.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FSAX2.h&lang=ru#line-133) · [LMX adapter: document.lm2:107016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-107016)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_76703f33439477a9).

  <a id="reading-method-capi_76703f33439477a9"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlSAX2InitDefaultSAXHandler`](../../docs/core_catalog/bindings/document.lm2#L112296)

  Инициализируйте обработчик XML SAX2 handler по умолчанию.

  **Форма вызова [`xmlSAX2InitDefaultSAXHandler`](../../docs/core_catalog/bindings/document.lm2#L112296):**

  ```lm2
  document.xml\libxml2\xmlSAX2InitDefaultSAXHandler(input_hdlr input_warning)
  ```

  **Реализация C:** [SAX2.c:2767](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=ru#line-2767)

  Источник: [SAX2.c:2760](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=ru#line-2760) · [SAX2.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FSAX2.h&lang=ru#line-158) · [LMX adapter: document.lm2:112289](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-112289)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_5a1ab7585f579948).

  <a id="reading-method-capi_5a1ab7585f579948"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlSAX2InitHtmlDefaultSAXHandler`](../../docs/core_catalog/bindings/document.lm2#L117156)

  Инициализируйте обработчик HTML SAX2 handler по умолчанию.

  **Форма вызова [`xmlSAX2InitHtmlDefaultSAXHandler`](../../docs/core_catalog/bindings/document.lm2#L117156):**

  ```lm2
  document.xml\libxml2\xmlSAX2InitHtmlDefaultSAXHandler(input_hdlr)
  ```

  **Реализация C:** [SAX2.c:2797](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=ru#line-2797)

  Источник: [SAX2.c:2791](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=ru#line-2791) · [SAX2.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FSAX2.h&lang=ru#line-162) · [LMX adapter: document.lm2:117151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-117151)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_2bebeb4124c5b1a4).

  <a id="reading-method-capi_2bebeb4124c5b1a4"></a>

  [По теме: Как HTML, DOM и CSS создают web page](../read.html?doc=html/reading/html-dom.ru.md&lang=ru)

- [`document.xml\xmlSAX2InternalSubset`](../../docs/core_catalog/bindings/document.lm2#L107176)

  callback при объявлении внутреннего подмножества.

  **Форма вызова [`xmlSAX2InternalSubset`](../../docs/core_catalog/bindings/document.lm2#L107176):**

  ```lm2
  document.xml\libxml2\xmlSAX2InternalSubset(input_ctx input_name input_publicId input_systemId)
  ```

  **Реализация C:** [SAX2.c:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=ru#line-240)

  Источник: [SAX2.c:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=ru#line-231) · [SAX2.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FSAX2.h&lang=ru#line-45) · [LMX adapter: document.lm2:107158](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-107158)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_702faf2738add466).

  <a id="reading-method-capi_702faf2738add466"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlSAX2IsStandalone`](../../docs/core_catalog/bindings/document.lm2#L114777)

  Этот документ помечен как автономный?

  **Результат:** 1, если правда

  **Форма вызова [`xmlSAX2IsStandalone`](../../docs/core_catalog/bindings/document.lm2#L114777):**

  ```lm2
  document.xml\libxml2\xmlSAX2IsStandalone(input_ctx)
  ```

  **Реализация C:** [SAX2.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=ru#line-196)

  Источник: [SAX2.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=ru#line-189) · [SAX2.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FSAX2.h&lang=ru#line-38) · [LMX adapter: document.lm2:114742](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-114742)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_ef1057aa326b2232).

  <a id="reading-method-capi_ef1057aa326b2232"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlSAX2ProcessingInstruction`](../../docs/core_catalog/bindings/document.lm2#L107121)

  Инструкция обработки была проанализирована.

  **Форма вызова [`xmlSAX2ProcessingInstruction`](../../docs/core_catalog/bindings/document.lm2#L107121):**

  ```lm2
  document.xml\libxml2\xmlSAX2ProcessingInstruction(input_ctx input_target input_data)
  ```

  **Реализация C:** [SAX2.c:2631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=ru#line-2631)

  Источник: [SAX2.c:2623](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=ru#line-2623) · [SAX2.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FSAX2.h&lang=ru#line-137) · [LMX adapter: document.lm2:107113](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-107113)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_b860efe2f0ee57dc).

  <a id="reading-method-capi_b860efe2f0ee57dc"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlSAX2Reference`](../../docs/core_catalog/bindings/document.lm2#L106990)

  вызывается при обнаружении объекта #xmlSAX2Reference.

  **Форма вызова [`xmlSAX2Reference`](../../docs/core_catalog/bindings/document.lm2#L106990):**

  ```lm2
  document.xml\libxml2\xmlSAX2Reference(input_ctx input_name)
  ```

  **Реализация C:** [SAX2.c:2447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=ru#line-2447)

  Источник: [SAX2.c:2440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=ru#line-2440) · [SAX2.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FSAX2.h&lang=ru#line-126) · [LMX adapter: document.lm2:106983](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-106983)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_79a068aaa8f11012).

  <a id="reading-method-capi_79a068aaa8f11012"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlSAX2SetDocumentLocator`](../../docs/core_catalog/bindings/document.lm2#L107250)

  **Форма вызова [`xmlSAX2SetDocumentLocator`](../../docs/core_catalog/bindings/document.lm2#L107250):**

  ```lm2
  document.xml\libxml2\xmlSAX2SetDocumentLocator(input_ctx input_loc)
  ```

  **Реализация C:** [SAX2.c:782](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=ru#line-782)

  Источник: [SAX2.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FSAX2.h&lang=ru#line-29) · [LMX adapter: document.lm2:107244](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-107244)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_ade1896d5c42f194).

  <a id="reading-method-capi_ade1896d5c42f194"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlSAX2StartDocument`](../../docs/core_catalog/bindings/document.lm2#L114853)

  вызывается, когда документ начинает обрабатываться.

  **Форма вызова [`xmlSAX2StartDocument`](../../docs/core_catalog/bindings/document.lm2#L114853):**

  ```lm2
  document.xml\libxml2\xmlSAX2StartDocument(input_ctx)
  ```

  **Реализация C:** [SAX2.c:792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=ru#line-792)

  Источник: [SAX2.c:786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=ru#line-786) · [SAX2.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FSAX2.h&lang=ru#line-98) · [LMX adapter: document.lm2:114836](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-114836)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_ad97a0ad3060c042).

  <a id="reading-method-capi_ad97a0ad3060c042"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlSAX2StartElement`](../../docs/core_catalog/bindings/document.lm2#L107239)

  Вызывается при обработке открывающего тега.

  **Форма вызова [`xmlSAX2StartElement`](../../docs/core_catalog/bindings/document.lm2#L107239):**

  ```lm2
  document.xml\libxml2\xmlSAX2StartElement(input_ctx input_fullname input_atts)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарело: не вызывайте эту function напрямую.

  Используется для HTML и SAX1.

  </details>

  **Реализация C:** [SAX2.c:1713](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=ru#line-1713)

  Источник: [SAX2.c:1701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=ru#line-1701) · [SAX2.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FSAX2.h&lang=ru#line-103) · [LMX adapter: document.lm2:107229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-107229)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_3778c790fea0841a).

  <a id="reading-method-capi_3778c790fea0841a"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlSAX2StartElementNs`](../../docs/core_catalog/bindings/document.lm2#L107209)

  callback SAX2, когда синтаксический анализатор обнаружил начало элемента. Он предоставляет информацию о namespace для элемента, а также новые объявления namespace для элемента.

  **Форма вызова [`xmlSAX2StartElementNs`](../../docs/core_catalog/bindings/document.lm2#L107209):**

  ```lm2
  document.xml\libxml2\xmlSAX2StartElementNs(input_ctx input_localname input_prefix input_URI input_nb_namespaces input_namespaces input_nb_attributes input_nb_defaulted input_attributes)
  ```

  **Реализация C:** [SAX2.c:2146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=ru#line-2146)

  Источник: [SAX2.c:2129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=ru#line-2129) · [SAX2.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FSAX2.h&lang=ru#line-111) · [LMX adapter: document.lm2:107190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-107190)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_c83bdf06a4b8eaf3).

  <a id="reading-method-capi_c83bdf06a4b8eaf3"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlSAXDefaultVersion`](../../docs/core_catalog/bindings/document.lm2#L105823)

  Не имеет никакого эффекта.

  **Результат:** 2 в случае успеха и -1 в случае ошибки.

  **Форма вызова [`xmlSAXDefaultVersion`](../../docs/core_catalog/bindings/document.lm2#L105823):**

  ```lm2
  document.xml\libxml2\xmlSAXDefaultVersion(input_version)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарело: используйте опцию parser XML_PARSE_SAX1.

  </details>

  **Реализация C:** [SAX2.c:2694](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=ru#line-2694)

  Источник: [SAX2.c:2685](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=ru#line-2685) · [SAX2.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FSAX2.h&lang=ru#line-151) · [LMX adapter: document.lm2:105816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105816)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_0f70771d833b558a).

  <a id="reading-method-capi_0f70771d833b558a"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlSAXParseDoc`](../../docs/core_catalog/bindings/document.lm2#L112390)

  Разберите документ XML в memory и постройте дерево. Он использует данный функциональный блок SAX для обработки callback синтаксического анализа. Если sax — NULL, вернитесь к процедурам построения дерева по умолчанию DOM.

  **Результат:** Полученное дерево документа.

  **Форма вызова [`xmlSAXParseDoc`](../../docs/core_catalog/bindings/document.lm2#L112390):**

  ```lm2
  document.xml\libxml2\xmlSAXParseDoc(input_sax input_cur input_recovery)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function использует устаревшие глобальные переменные для установки параметров синтаксического анализатора, которые по умолчанию равны XML_PARSE_NODICT.

  устарел: используйте #xmlNewSAXParserCtxt и #xmlCtxtReadDoc.

  </details>

  **Реализация C:** [parser.c:12975](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-12975)

  Источник: [parser.c:12957](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-12957) · [parser.h:1487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=ru#line-1487) · [LMX adapter: document.lm2:112378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-112378)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_340bdafd4a3aa3a3).

  <a id="reading-method-capi_340bdafd4a3aa3a3"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlSAXParseFile`](../../docs/core_catalog/bindings/document.lm2#L112213)

  Разберите файл XML и постройте дерево. Автоматическая поддержка сжатых документов ZLIB/Compress предоставляется по умолчанию, если они обнаружены во время компиляции. Он использует данный функциональный блок SAX для обработки callback синтаксического анализа. Если sax — NULL, вернитесь к процедурам построения дерева по умолчанию DOM.

  **Результат:** Полученное дерево документа.

  **Форма вызова [`xmlSAXParseFile`](../../docs/core_catalog/bindings/document.lm2#L112213):**

  ```lm2
  document.xml\libxml2\xmlSAXParseFile(input_sax input_filename input_recovery)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function использует устаревшие глобальные переменные для установки параметров синтаксического анализатора, которые по умолчанию равны XML_PARSE_NODICT.

  устарел: используйте #xmlNewSAXParserCtxt и #xmlCtxtReadFile.

  </details>

  **Реализация C:** [parser.c:12576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-12576)

  Источник: [parser.c:12557](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-12557) · [parser.h:1505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=ru#line-1505) · [LMX adapter: document.lm2:112200](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-112200)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_958dfeeeb90f4e54).

  <a id="reading-method-capi_958dfeeeb90f4e54"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlSAXParseFileWithData`](../../docs/core_catalog/bindings/document.lm2#L112271)

  Разберите файл XML и постройте дерево. Автоматическая поддержка сжатых документов ZLIB/Compress предоставляется по умолчанию, если они обнаружены во время компиляции. Он использует данный функциональный блок SAX для обработки callback синтаксического анализа. Если sax — NULL, вернитесь к процедурам построения дерева по умолчанию DOM.

  **Результат:** Полученное дерево документа.

  **Форма вызова [`xmlSAXParseFileWithData`](../../docs/core_catalog/bindings/document.lm2#L112271):**

  ```lm2
  document.xml\libxml2\xmlSAXParseFileWithData(input_sax input_filename input_recovery input_data)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function использует устаревшие глобальные переменные для установки параметров синтаксического анализатора, которые по умолчанию равны XML_PARSE_NODICT.

  устарел: используйте #xmlNewSAXParserCtxt и #xmlCtxtReadFile.

  Пользовательские данные (void *) хранятся в context синтаксического анализатора в элементе _private context, поэтому они доступны практически везде в libxml.

  </details>

  **Реализация C:** [parser.c:12527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-12527)

  Источник: [parser.c:12504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-12504) · [parser.h:1510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=ru#line-1510) · [LMX adapter: document.lm2:112256](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-112256)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_37a81fd77de5657e).

  <a id="reading-method-capi_37a81fd77de5657e"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlSAXParseMemory`](../../docs/core_catalog/bindings/document.lm2#L112231)

  Проанализируйте блок XML в memory и используйте данный функциональный блок SAX для обработки callback синтаксического анализа. Если sax — NULL, вернитесь к процедурам построения дерева по умолчанию DOM.

  **Результат:** Полученное дерево документа.

  **Форма вызова [`xmlSAXParseMemory`](../../docs/core_catalog/bindings/document.lm2#L112231):**

  ```lm2
  document.xml\libxml2\xmlSAXParseMemory(input_sax input_buffer input_size input_recovery)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function использует устаревшие глобальные переменные для установки параметров синтаксического анализатора, которые по умолчанию равны XML_PARSE_NODICT.

  устарел: используйте #xmlNewSAXParserCtxt и #xmlCtxtReadMemory.

  </details>

  **Реализация C:** [parser.c:12835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-12835)

  Источник: [parser.c:12817](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-12817) · [parser.h:1492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=ru#line-1492) · [LMX adapter: document.lm2:112218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-112218)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_c723d5ae2aaf4b37).

  <a id="reading-method-capi_c723d5ae2aaf4b37"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlSAXParseMemoryWithData`](../../docs/core_catalog/bindings/document.lm2#L112251)

  Проанализируйте блок XML в memory и используйте данный функциональный блок SAX для обработки callback синтаксического анализа. Если sax — NULL, вернитесь к процедурам построения дерева по умолчанию DOM.

  **Результат:** Полученное дерево документа.

  **Форма вызова [`xmlSAXParseMemoryWithData`](../../docs/core_catalog/bindings/document.lm2#L112251):**

  ```lm2
  document.xml\libxml2\xmlSAXParseMemoryWithData(input_sax input_buffer input_size input_recovery input_data)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function использует устаревшие глобальные переменные для установки параметров синтаксического анализатора, которые по умолчанию равны XML_PARSE_NODICT.

  устарел: используйте #xmlNewSAXParserCtxt и #xmlCtxtReadMemory.

  Пользовательские данные (void *) хранятся в context анализатора в элементе _private context, поэтому они доступны почти везде в libxml.

  </details>

  **Реализация C:** [parser.c:12786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-12786)

  Источник: [parser.c:12763](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-12763) · [parser.h:1498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=ru#line-1498) · [LMX adapter: document.lm2:112236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-112236)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_51d15bb60bc44508).

  <a id="reading-method-capi_51d15bb60bc44508"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlSAXUserParseFile`](../../docs/core_catalog/bindings/document.lm2#L112313)

  Разберите файл XML и вызовите заданные процедуры-обработчики SAX. Обеспечена автоматическая поддержка сжатых документов ZLIB/Compress.

  **Результат:** 0 в случае успеха или номер ошибки в противном случае

  **Форма вызова [`xmlSAXUserParseFile`](../../docs/core_catalog/bindings/document.lm2#L112313):**

  ```lm2
  document.xml\libxml2\xmlSAXUserParseFile(input_sax input_user_data input_filename)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function использует устаревшие глобальные переменные для установки параметров синтаксического анализатора, которые по умолчанию равны XML_PARSE_NODICT.

  устарел: используйте #xmlNewSAXParserCtxt и #xmlCtxtReadFile.

  </details>

  **Реализация C:** [parser.c:12685](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-12685)

  Источник: [parser.c:12670](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-12670) · [parser.h:1476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=ru#line-1476) · [LMX adapter: document.lm2:112301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-112301)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_fd33c78b4fa9750f).

  <a id="reading-method-capi_fd33c78b4fa9750f"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlSAXUserParseMemory`](../../docs/core_catalog/bindings/document.lm2#L112331)

  Проанализируйте buffer XML в memory и вызовите заданные процедуры-обработчики SAX.

  **Результат:** 0 в случае успеха или номер ошибки в противном случае

  **Форма вызова [`xmlSAXUserParseMemory`](../../docs/core_catalog/bindings/document.lm2#L112331):**

  ```lm2
  document.xml\libxml2\xmlSAXUserParseMemory(input_sax input_user_data input_buffer input_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function использует устаревшие глобальные переменные для установки параметров синтаксического анализатора, которые по умолчанию равны XML_PARSE_NODICT.

  устарел: используйте #xmlNewSAXParserCtxt и #xmlCtxtReadMemory.

  </details>

  **Реализация C:** [parser.c:12890](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-12890)

  Источник: [parser.c:12876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-12876) · [parser.h:1481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=ru#line-1481) · [LMX adapter: document.lm2:112318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-112318)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_12c51bd54b9b3a4a).

  <a id="reading-method-capi_12c51bd54b9b3a4a"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlSAXVersion`](../../docs/core_catalog/bindings/document.lm2#L112285)

  Инициализируйте обработчик XML SAX handler по умолчанию в соответствии с версией.

  **Результат:** 0 в случае успеха и -1 в случае ошибки.

  **Форма вызова [`xmlSAXVersion`](../../docs/core_catalog/bindings/document.lm2#L112285):**

  ```lm2
  document.xml\libxml2\xmlSAXVersion(input_hdlr input_version)
  ```

  **Реализация C:** [SAX2.c:2710](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=ru#line-2710)

  Источник: [SAX2.c:2702](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=ru#line-2702) · [SAX2.h:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FSAX2.h&lang=ru#line-155) · [LMX adapter: document.lm2:112276](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-112276)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_03fa19314b0c7737).

  <a id="reading-method-capi_03fa19314b0c7737"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

### Разбор частей синтаксиса XML

| Аргументы | Назначение и использование |
| --- | --- |
| `ctxt`, `node`, `ctx`, `cur` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `len`, `filename`, `options` | Файл/URI, дескриптор или порция исходных байтов с длиной. Encoding задаёт кодировку, options — режим разбора; terminate завершает push-поток. |
| `name`, `publicId`, `value`, `len`, `systemId`, `data` | Данные синтаксического события: имя/namespace, текст и длина либо массив атрибутов/пространств имён с числом элементов. |

- [`document.xml\xmlCurrentChar`](../../docs/core_catalog/bindings/document.lm2#L111512)

  Действительно основная function, общая с parser HTML.

  **Результат:** текущее значение char и его длина

  **Форма вызова [`xmlCurrentChar`](../../docs/core_catalog/bindings/document.lm2#L111512):**

  ```lm2
  document.xml\libxml2\xmlCurrentChar(input_ctxt input_len)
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

  Источник: [parserInternals.c:903](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-903) · [parserInternals.h:523](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FparserInternals.h&lang=ru#line-523) · [LMX adapter: document.lm2:111503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-111503)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_b77e1fd73bedeb4e).

  <a id="reading-method-capi_b77e1fd73bedeb4e"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlNextChar`](../../docs/core_catalog/bindings/document.lm2#L116548)

  Перейдите к следующему входу char char.

  **Форма вызова [`xmlNextChar`](../../docs/core_catalog/bindings/document.lm2#L116548):**

  ```lm2
  document.xml\libxml2\xmlNextChar(input_ctxt)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  </details>

  **Реализация C:** [parserInternals.c:817](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-817)

  Источник: [parserInternals.c:808](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-808) · [parserInternals.h:537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FparserInternals.h&lang=ru#line-537) · [LMX adapter: document.lm2:116536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-116536)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_68acf4430ea3d35d).

  <a id="reading-method-capi_68acf4430ea3d35d"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlParseAttValue`](../../docs/core_catalog/bindings/document.lm2#L116774)

  Анализ значения атрибута. Примечание. Синтаксический анализатор не будет выполнять здесь замену сущностей, это будет обработано позже в #xmlStringGetNodeList.

  **Результат:** проанализированное AttValue или NULL. Значение должно быть освобождено вызывающей стороной.

  **Форма вызова [`xmlParseAttValue`](../../docs/core_catalog/bindings/document.lm2#L116774):**

  ```lm2
  document.xml\libxml2\xmlParseAttValue(input_ctxt)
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

  Источник: [parser.c:4296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-4296) · [parserInternals.h:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FparserInternals.h&lang=ru#line-347) · [LMX adapter: document.lm2:116766](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-116766)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_032d802dcc9febf4).

  <a id="reading-method-capi_032d802dcc9febf4"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlParseAttribute`](../../docs/core_catalog/bindings/document.lm2#L111568)

  Анализ атрибута

  **Результат:** имя атрибута и значение в *value.

  **Форма вызова [`xmlParseAttribute`](../../docs/core_catalog/bindings/document.lm2#L111568):**

  ```lm2
  document.xml\libxml2\xmlParseAttribute(input_ctxt input_value)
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

  Источник: [parser.c:8093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-8093) · [parserInternals.h:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FparserInternals.h&lang=ru#line-438) · [LMX adapter: document.lm2:111559](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-111559)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_aebcccbcb0fbaf5b).

  <a id="reading-method-capi_aebcccbcb0fbaf5b"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlParseAttributeListDecl`](../../docs/core_catalog/bindings/document.lm2#L116554)

  Разберите объявление списка атрибутов для элемента. Всегда потребляет '<!'.

  **Форма вызова [`xmlParseAttributeListDecl`](../../docs/core_catalog/bindings/document.lm2#L116554):**

  ```lm2
  document.xml\libxml2\xmlParseAttributeListDecl(input_ctxt)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  [52] AttlistDecl ::= '<!ATTLIST' S Имя AttDef* S? '>'

  [53] AttDef ::= S Имя S AttType S DefaultDecl

  </details>

  **Реализация C:** [parser.c:5999](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-5999)

  Источник: [parser.c:5988](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-5988) · [parserInternals.h:398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FparserInternals.h&lang=ru#line-398) · [LMX adapter: document.lm2:116536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-116536)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_a473602a9e6a58a0).

  <a id="reading-method-capi_a473602a9e6a58a0"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlParseAttributeType`](../../docs/core_catalog/bindings/document.lm2#L111599)

  Разобрать список атрибутов def для элемента

  **Результат:** type атрибута

  **Форма вызова [`xmlParseAttributeType`](../../docs/core_catalog/bindings/document.lm2#L111599):**

  ```lm2
  document.xml\libxml2\xmlParseAttributeType(input_ctxt input_tree)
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

  Источник: [parser.c:5913](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-5913) · [parserInternals.h:394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FparserInternals.h&lang=ru#line-394) · [LMX adapter: document.lm2:111590](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-111590)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_c8d0103028b3ac22).

  <a id="reading-method-capi_c8d0103028b3ac22"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlParseCDSect`](../../docs/core_catalog/bindings/document.lm2#L116560)

  Parse избегает чистого необработанного содержимого. Всегда использует '<!['.

  **Форма вызова [`xmlParseCDSect`](../../docs/core_catalog/bindings/document.lm2#L116560):**

  ```lm2
  document.xml\libxml2\xmlParseCDSect(input_ctxt)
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

  Источник: [parser.c:9465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-9465) · [parserInternals.h:449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FparserInternals.h&lang=ru#line-449) · [LMX adapter: document.lm2:116536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-116536)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_b2e9c2dc953020b0).

  <a id="reading-method-capi_b2e9c2dc953020b0"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlParseCharData`](../../docs/core_catalog/bindings/document.lm2#L111178)

  **Форма вызова [`xmlParseCharData`](../../docs/core_catalog/bindings/document.lm2#L111178):**

  ```lm2
  document.xml\libxml2\xmlParseCharData(input_ctxt input_cdata)
  ```

  **Реализация C:** [parser.c:4765](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-4765)

  Источник: [parserInternals.h:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FparserInternals.h&lang=ru#line-356) · [LMX adapter: document.lm2:111170](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-111170)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_4afd56e0d682b836).

  <a id="reading-method-capi_4afd56e0d682b836"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlParseCharEncoding`](../../docs/core_catalog/bindings/document.lm2#L105589)

  Сравните string с уже известными схемами кодирования. Обратите внимание, что сравнение нечувствительно к регистру в соответствии с разделом [XML] 4.3.3 Кодировка символов в сущностях.

  **Результат:** одно из значений xmlCharEncoding или XML_CHAR_ENCODING_NONE, если оно не распознано.

  **Форма вызова [`xmlParseCharEncoding`](../../docs/core_catalog/bindings/document.lm2#L105589):**

  ```lm2
  document.xml\libxml2\xmlParseCharEncoding(input_name)
  ```

  **Реализация C:** [encoding.c:643](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fencoding.c&lang=ru#line-643)

  Источник: [encoding.c:633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fencoding.c&lang=ru#line-633) · [encoding.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fencoding.h&lang=ru#line-292) · [LMX adapter: document.lm2:105581](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105581)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_5dd23f32443260f6).

  <a id="reading-method-capi_5dd23f32443260f6"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlParseCharRef`](../../docs/core_catalog/bindings/document.lm2#L116487)

  Разобрать числовую ссылку на символ. Всегда потребляет '&'.

  **Результат:** анализируемое значение (как int), 0  в случае ошибки)

  **Форма вызова [`xmlParseCharRef`](../../docs/core_catalog/bindings/document.lm2#L116487):**

  ```lm2
  document.xml\libxml2\xmlParseCharRef(input_ctxt)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  [66] CharRef ::= '&#' [0-9]+ ';' |
  '&#x' [0-9a-fA-F]+ ';'

  [ WFC: Legal Символ ] Символы, на которые ссылаются ссылки на символы, должны соответствовать произведению Char.

  </details>

  **Реализация C:** [parser.c:2566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-2566)

  Источник: [parser.c:2550](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-2550) · [parserInternals.h:422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FparserInternals.h&lang=ru#line-422) · [LMX adapter: document.lm2:116480](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-116480)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_53c56ad7fe277fbf).

  <a id="reading-method-capi_53c56ad7fe277fbf"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlParseComment`](../../docs/core_catalog/bindings/document.lm2#L116566)

  Разберите комментарий XML (SGML) . Всегда потребляет '<!'.

  **Форма вызова [`xmlParseComment`](../../docs/core_catalog/bindings/document.lm2#L116566):**

  ```lm2
  document.xml\libxml2\xmlParseComment(input_ctxt)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  В спецификации сказано, что "For compatibility, the string "--" (double-дефис) не должно встречаться в комментариях. "

  [15] Комментарий ::= '<!--' ((Char - '-') | ('-' (Char - '-')))* '-->'

  </details>

  **Реализация C:** [parser.c:4969](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-4969)

  Источник: [parser.c:4957](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-4957) · [parserInternals.h:365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FparserInternals.h&lang=ru#line-365) · [LMX adapter: document.lm2:116536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-116536)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_71764fbb3bf78f73).

  <a id="reading-method-capi_71764fbb3bf78f73"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlParseContent`](../../docs/core_catalog/bindings/document.lm2#L116958)

  Разобрать содержимое элемента XML. Это полезно, если вас интересуют только пользовательские callback SAX. Если вам нужен список узлов, используйте #xmlCtxtParseContent.

  **Форма вызова [`xmlParseContent`](../../docs/core_catalog/bindings/document.lm2#L116958):**

  ```lm2
  document.xml\libxml2\xmlParseContent(input_ctxt)
  ```

  **Реализация C:** [parser.c:9681](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-9681)

  Источник: [parser.c:9673](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-9673) · [parserInternals.h:451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FparserInternals.h&lang=ru#line-451) · [LMX adapter: document.lm2:116934](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-116934)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_0c464709cb411a9b).

  <a id="reading-method-capi_0c464709cb411a9b"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlParseDefaultDecl`](../../docs/core_catalog/bindings/document.lm2#L111555)

  Анализ объявления атрибута по умолчанию

  **Результат:** XML_ATTRIBUTE_NONE, XML_ATTRIBUTE_REQUIRED, XML_ATTRIBUTE_IMPLIED
   или XML_ATTRIBUTE_FIXED.

  **Форма вызова [`xmlParseDefaultDecl`](../../docs/core_catalog/bindings/document.lm2#L111555):**

  ```lm2
  document.xml\libxml2\xmlParseDefaultDecl(input_ctxt input_value)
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

  Источник: [parser.c:5669](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-5669) · [parserInternals.h:380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FparserInternals.h&lang=ru#line-380) · [LMX adapter: document.lm2:111546](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-111546)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_db49f1411306e706).

  <a id="reading-method-capi_db49f1411306e706"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlParseElement`](../../docs/core_catalog/bindings/document.lm2#L116578)

  Разобрать элемент XML

  **Форма вызова [`xmlParseElement`](../../docs/core_catalog/bindings/document.lm2#L116578):**

  ```lm2
  document.xml\libxml2\xmlParseElement(input_ctxt)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  [39] element ::= EmptyElemTag | STag content ETag

  [ WFC: Соответствие type элемента ] Имя в конечном теге элемента должно соответствовать type элемента в начальном теге.

  </details>

  **Реализация C:** [parser.c:9707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-9707)

  Источник: [parser.c:9692](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-9692) · [parserInternals.h:454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FparserInternals.h&lang=ru#line-454) · [LMX adapter: document.lm2:116536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-116536)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_b65a0fe961ca346a).

  <a id="reading-method-capi_b65a0fe961ca346a"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlParseElementChildrenContentDecl`](../../docs/core_catalog/bindings/document.lm2#L111204)

  Анализ объявления на наличие содержимого смешанного элемента. Начальный '(' и пробелы пропущены в #xmlParseElementContentDecl.

  **Результат:** дерево xmlElementContent, описывающее иерархию элементов.

  **Форма вызова [`xmlParseElementChildrenContentDecl`](../../docs/core_catalog/bindings/document.lm2#L111204):**

  ```lm2
  document.xml\libxml2\xmlParseElementChildrenContentDecl(input_ctxt input_inputchk)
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

  Источник: [parser.c:6577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-6577) · [parserInternals.h:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FparserInternals.h&lang=ru#line-406) · [LMX adapter: document.lm2:111194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-111194)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_489b4babbd741b4b).

  <a id="reading-method-capi_489b4babbd741b4b"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlParseElementContentDecl`](../../docs/core_catalog/bindings/document.lm2#L111484)

  Разберите объявление для содержимого элемента, смешанного или дочернего, случаи EMPTY и ANY обрабатываются непосредственно в #xmlParseElementDecl.

  **Результат:** значение xmlElementTypeVal или -1 в случае ошибки

  **Форма вызова [`xmlParseElementContentDecl`](../../docs/core_catalog/bindings/document.lm2#L111484):**

  ```lm2
  document.xml\libxml2\xmlParseElementContentDecl(input_ctxt input_name input_result)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  [46] спецификация содержимого ::= 'EMPTY' | 'ANY' | Mixed | дети

  </details>

  **Реализация C:** [parser.c:6628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-6628)

  Источник: [parser.c:6613](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-6613) · [parserInternals.h:411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FparserInternals.h&lang=ru#line-411) · [LMX adapter: document.lm2:111472](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-111472)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_8ba2bc5fd8a25fab).

  <a id="reading-method-capi_8ba2bc5fd8a25fab"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlParseElementDecl`](../../docs/core_catalog/bindings/document.lm2#L116494)

  Разберите объявление элемента. Всегда потребляет '<!'.

  **Результат:** type элемента или -1 в случае ошибки

  **Форма вызова [`xmlParseElementDecl`](../../docs/core_catalog/bindings/document.lm2#L116494):**

  ```lm2
  document.xml\libxml2\xmlParseElementDecl(input_ctxt)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  [45] elementdecl ::= '<!ELEMENT' S Name S contentspec S? '>'

  [ VC: Unique Объявление type элемента] Ни один type элемента не может быть объявлен более одного раза.

  </details>

  **Реализация C:** [parser.c:6672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-6672)

  Источник: [parser.c:6658](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-6658) · [parserInternals.h:416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FparserInternals.h&lang=ru#line-416) · [LMX adapter: document.lm2:116480](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-116480)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_4ae2a2568e96dbcb).

  <a id="reading-method-capi_4ae2a2568e96dbcb"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlParseElementMixedContentDecl`](../../docs/core_catalog/bindings/document.lm2#L111213)

  Анализ объявления на наличие содержимого смешанного элемента. Начальный '(' и пробелы пропущены в #xmlParseElementContentDecl.

  **Результат:** список xmlElementContent с описанием выбора элемента

  **Форма вызова [`xmlParseElementMixedContentDecl`](../../docs/core_catalog/bindings/document.lm2#L111213):**

  ```lm2
  document.xml\libxml2\xmlParseElementMixedContentDecl(input_ctxt input_inputchk)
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

  Источник: [parser.c:6158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-6158) · [parserInternals.h:401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FparserInternals.h&lang=ru#line-401) · [LMX adapter: document.lm2:111194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-111194)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_d94fac5839a88bda).

  <a id="reading-method-capi_d94fac5839a88bda"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlParseEncName`](../../docs/core_catalog/bindings/document.lm2#L116781)

  Разберите имя кодировки XML.

  **Результат:** значение имени кодировки или NULL

  **Форма вызова [`xmlParseEncName`](../../docs/core_catalog/bindings/document.lm2#L116781):**

  ```lm2
  document.xml\libxml2\xmlParseEncName(input_ctxt)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  [81] EncName ::= [A-Za-z] ([A-Za-z0-9._] | '-')*

  </details>

  **Реализация C:** [parser.c:10020](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-10020)

  Источник: [parser.c:10009](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-10009) · [parserInternals.h:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FparserInternals.h&lang=ru#line-463) · [LMX adapter: document.lm2:116766](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-116766)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_89128a469397e2b9).

  <a id="reading-method-capi_89128a469397e2b9"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlParseEncodingDecl`](../../docs/core_catalog/bindings/document.lm2#L116741)

  Разберите объявление кодировки XML.

  **Результат:** значение кодировки или NULL

  **Форма вызова [`xmlParseEncodingDecl`](../../docs/core_catalog/bindings/document.lm2#L116741):**

  ```lm2
  document.xml\libxml2\xmlParseEncodingDecl(input_ctxt)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  [80] EncodingDecl ::= S 'encoding' Eq ('"' EncName '"' |
  "'" EncName "'")

  это настраивает фильтры преобразования.

  </details>

  **Реализация C:** [parser.c:10091](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-10091)

  Источник: [parser.c:10076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-10076) · [parserInternals.h:466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FparserInternals.h&lang=ru#line-466) · [LMX adapter: document.lm2:116734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-116734)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_4dd603e72adefd47).

  <a id="reading-method-capi_4dd603e72adefd47"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlParseEndTag`](../../docs/core_catalog/bindings/document.lm2#L116584)

  Разобрать конец тега

  **Форма вызова [`xmlParseEndTag`](../../docs/core_catalog/bindings/document.lm2#L116584):**

  ```lm2
  document.xml\libxml2\xmlParseEndTag(input_ctxt)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  [42] ETag ::= '</' Имя S? '>'

  С namespace

  [NS 9] ETag ::= '</' QName S? '>'

  </details>

  **Реализация C:** [parser.c:8405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-8405)

  Источник: [parser.c:8391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-8391) · [parserInternals.h:445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FparserInternals.h&lang=ru#line-445) · [LMX adapter: document.lm2:116536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-116536)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_4713b08e7cd6d1eb).

  <a id="reading-method-capi_4713b08e7cd6d1eb"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlParseEnumeratedType`](../../docs/core_catalog/bindings/document.lm2#L111607)

  Разберите перечислимый type атрибута.

  **Результат:** XML_ATTRIBUTE_ENUMERATION или XML_ATTRIBUTE_NOTATION

  **Форма вызова [`xmlParseEnumeratedType`](../../docs/core_catalog/bindings/document.lm2#L111607):**

  ```lm2
  document.xml\libxml2\xmlParseEnumeratedType(input_ctxt input_tree)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  [57] EnumeratedType ::= NotationType | Enumeration

  [58] NotationType ::= 'NOTATION' S '(' S? Name (S? '|' S? Name)* S? ')'

  </details>

  **Реализация C:** [parser.c:5896](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-5896)

  Источник: [parser.c:5881](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-5881) · [parserInternals.h:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FparserInternals.h&lang=ru#line-390) · [LMX adapter: document.lm2:111590](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-111590)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_b618041504fa622e).

  <a id="reading-method-capi_b618041504fa622e"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlParseEnumerationType`](../../docs/core_catalog/bindings/document.lm2#L116837)

  Анализ type атрибута перечисления.

  **Результат:** дерево атрибутов перечисления, построенное при анализе

  **Форма вызова [`xmlParseEnumerationType`](../../docs/core_catalog/bindings/document.lm2#L116837):**

  ```lm2
  document.xml\libxml2\xmlParseEnumerationType(input_ctxt)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  [59] Перечисление ::= '(' S? Nmtoken (S? '|' S? Nmtoken)* S? ')'

  [ VC: Enumeration ] Значения этого type должны соответствовать одному из token Nmtoken в объявлении.

  </details>

  **Реализация C:** [parser.c:5823](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-5823)

  Источник: [parser.c:5807](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-5807) · [parserInternals.h:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FparserInternals.h&lang=ru#line-387) · [LMX adapter: document.lm2:116830](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-116830)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_78126ec950c7b238).

  <a id="reading-method-capi_78126ec950c7b238"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlParseExtParsedEnt`](../../docs/core_catalog/bindings/document.lm2#L116502)

  Анализ общего анализируемого объекта Внешний общий анализируемый объект считается правильно сформированным, если он соответствует продукту, помеченному extParsedEnt.

  **Результат:** 0, -1  в случае ошибки. context синтаксического анализатора расширяется в результате синтаксического анализа.

  **Форма вызова [`xmlParseExtParsedEnt`](../../docs/core_catalog/bindings/document.lm2#L116502):**

  ```lm2
  document.xml\libxml2\xmlParseExtParsedEnt(input_ctxt)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  [78] extParsedEnt ::= TextDecl? содержание

  </details>

  **Реализация C:** [parser.c:10543](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-10543)

  Источник: [parser.c:10528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-10528) · [parser.h:1472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=ru#line-1472) · [LMX adapter: document.lm2:116480](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-116480)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_7474414f5607ec3c).

  <a id="reading-method-capi_7474414f5607ec3c"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlParseExternalID`](../../docs/core_catalog/bindings/document.lm2#L111585)

  Анализ внешнего ID или общедоступного ID

  **Результат:** function возвращает SystemLiteral, а во втором случае publicID получает PubidLiteral, если строгий выключен, можно вернуть NULL и установить publicID.

  **Форма вызова [`xmlParseExternalID`](../../docs/core_catalog/bindings/document.lm2#L111585):**

  ```lm2
  document.xml\libxml2\xmlParseExternalID(input_ctxt input_publicId input_strict)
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

  Источник: [parser.c:4769](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-4769) · [parserInternals.h:360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FparserInternals.h&lang=ru#line-360) · [LMX adapter: document.lm2:111573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-111573)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_7ccd9ecf3ffbdb4a).

  <a id="reading-method-capi_7ccd9ecf3ffbdb4a"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlParseExternalSubset`](../../docs/core_catalog/bindings/document.lm2#L111418)

  Анализ объявлений разметки из внешнего подмножества

  **Форма вызова [`xmlParseExternalSubset`](../../docs/core_catalog/bindings/document.lm2#L111418):**

  ```lm2
  document.xml\libxml2\xmlParseExternalSubset(input_ctxt input_publicId input_systemId)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  [30] extSubset ::= textDecl? extSubsetDecl

  [31] extSubsetDecl ::= (markupdecl | conditionalSect |
  PEReference | S) *

  </details>

  **Реализация C:** [parser.c:7064](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-7064)

  Источник: [parser.c:7050](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-7050) · [parserInternals.h:481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FparserInternals.h&lang=ru#line-481) · [LMX adapter: document.lm2:111409](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-111409)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_5abdfa982f86a8b4).

  <a id="reading-method-capi_5abdfa982f86a8b4"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlParseInNodeContext`](../../docs/core_catalog/bindings/document.lm2#L110537)

  Разобрать хорошо сбалансированный фрагмент документа XML в context (DTD, namespace и т. д.) данного узла.

  **Результат:** XML_ERR_OK, если чанк хорошо сбалансирован, и error code parser в противном случае.

  **Форма вызова [`xmlParseInNodeContext`](../../docs/core_catalog/bindings/document.lm2#L110537):**

  ```lm2
  document.xml\libxml2\xmlParseInNodeContext(input_node input_data input_datalen input_options input_lst)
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

  Источник: [parser.c:12164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-12164) · [parser.h:1559](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=ru#line-1559) · [LMX adapter: document.lm2:110523](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-110523)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_39e2cca0473bb1e1).

  <a id="reading-method-capi_39e2cca0473bb1e1"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlParseMarkupDecl`](../../docs/core_catalog/bindings/document.lm2#L116596)

  Анализ объявлений разметки. Всегда потребляет '<!' или '<?'.

  **Форма вызова [`xmlParseMarkupDecl`](../../docs/core_catalog/bindings/document.lm2#L116596):**

  ```lm2
  document.xml\libxml2\xmlParseMarkupDecl(input_ctxt)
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

  Источник: [parser.c:6919](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-6919) · [parserInternals.h:419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FparserInternals.h&lang=ru#line-419) · [LMX adapter: document.lm2:116536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-116536)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_98d5d52a9734365d).

  <a id="reading-method-capi_98d5d52a9734365d"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlParseMisc`](../../docs/core_catalog/bindings/document.lm2#L116602)

  Анализ дополнительного field XML Misc*.

  **Форма вызова [`xmlParseMisc`](../../docs/core_catalog/bindings/document.lm2#L116602):**

  ```lm2
  document.xml\libxml2\xmlParseMisc(input_ctxt)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  [27] Разное ::= Комментарий | PI |  С

  </details>

  **Реализация C:** [parser.c:10373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-10373)

  Источник: [parser.c:10363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-10363) · [parserInternals.h:478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FparserInternals.h&lang=ru#line-478) · [LMX adapter: document.lm2:116536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-116536)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_df034e26eb42f4c9).

  <a id="reading-method-capi_df034e26eb42f4c9"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlParseName`](../../docs/core_catalog/bindings/document.lm2#L116748)

  Общие правила производства.

  **Результат:** Имя анализируется или NULL

  **Форма вызова [`xmlParseName`](../../docs/core_catalog/bindings/document.lm2#L116748):**

  ```lm2
  document.xml\libxml2\xmlParseName(input_ctxt)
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

  Источник: [parser.c:3170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-3170) · [parserInternals.h:332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FparserInternals.h&lang=ru#line-332) · [LMX adapter: document.lm2:116734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-116734)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_aa3b781e9da20c74).

  <a id="reading-method-capi_aa3b781e9da20c74"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlParseNmtoken`](../../docs/core_catalog/bindings/document.lm2#L116788)

  Разберите Nmтокен XML.

  **Результат:** проанализированный Nmtoken или NULL

  **Форма вызова [`xmlParseNmtoken`](../../docs/core_catalog/bindings/document.lm2#L116788):**

  ```lm2
  document.xml\libxml2\xmlParseNmtoken(input_ctxt)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  [7] Nmtoken ::= (NameChar)+

  [8] Nmtokens ::= Nmtoken (#x20 Nmtoken)*

  </details>

  **Реализация C:** [parser.c:3417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-3417)

  Источник: [parser.c:3403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-3403) · [parserInternals.h:340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FparserInternals.h&lang=ru#line-340) · [LMX adapter: document.lm2:116766](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-116766)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_99a8cea03c7e5938).

  <a id="reading-method-capi_99a8cea03c7e5938"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlParsePEReference`](../../docs/core_catalog/bindings/document.lm2#L116614)

  Анализ ссылки на объект parameter.

  **Форма вызова [`xmlParsePEReference`](../../docs/core_catalog/bindings/document.lm2#L116614):**

  ```lm2
  document.xml\libxml2\xmlParsePEReference(input_ctxt)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  </details>

  **Реализация C:** [parser.c:7723](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-7723)

  Источник: [parser.c:7715](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-7715) · [parserInternals.h:431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FparserInternals.h&lang=ru#line-431) · [LMX adapter: document.lm2:116536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-116536)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_2825f360ba645a5e).

  <a id="reading-method-capi_2825f360ba645a5e"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlParsePI`](../../docs/core_catalog/bindings/document.lm2#L116620)

  Разберите инструкцию обработки XML.

  **Форма вызова [`xmlParsePI`](../../docs/core_catalog/bindings/document.lm2#L116620):**

  ```lm2
  document.xml\libxml2\xmlParsePI(input_ctxt)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  [16] PI ::= '<?' PITarget (S (Char* - (Char* '?>' Char*)))? '?>'

  После анализа обработка передается в SAX.

  </details>

  **Реализация C:** [parser.c:5235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-5235)

  Источник: [parser.c:5222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-5222) · [parserInternals.h:371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FparserInternals.h&lang=ru#line-371) · [LMX adapter: document.lm2:116536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-116536)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_d7d5b1b0965e04ca).

  <a id="reading-method-capi_d7d5b1b0965e04ca"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlParsePITarget`](../../docs/core_catalog/bindings/document.lm2#L116755)

  Разобрать имя PI

  **Результат:** имя PITarget или NULL

  **Форма вызова [`xmlParsePITarget`](../../docs/core_catalog/bindings/document.lm2#L116755):**

  ```lm2
  document.xml\libxml2\xmlParsePITarget(input_ctxt)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  [17] PITarget ::= Имя - (('X' | 'x') ('M' | 'm') ('L' | 'l'))

  </details>

  **Реализация C:** [parser.c:5121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-5121)

  Источник: [parser.c:5109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-5109) · [parserInternals.h:368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FparserInternals.h&lang=ru#line-368) · [LMX adapter: document.lm2:116734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-116734)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_02577243029ec963).

  <a id="reading-method-capi_02577243029ec963"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlParsePubidLiteral`](../../docs/core_catalog/bindings/document.lm2#L116795)

  Разобрать публичный литерал XML

  **Результат:** проанализированный PubidLiteral или NULL.

  **Форма вызова [`xmlParsePubidLiteral`](../../docs/core_catalog/bindings/document.lm2#L116795):**

  ```lm2
  document.xml\libxml2\xmlParsePubidLiteral(input_ctxt)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  [12] PubidLiteral ::= '"' PubidChar* '"' | "'" (PubidChar - "'")* "'"

  </details>

  **Реализация C:** [parser.c:4422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-4422)

  Источник: [parser.c:4410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-4410) · [parserInternals.h:353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FparserInternals.h&lang=ru#line-353) · [LMX adapter: document.lm2:116766](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-116766)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_4d87fba215a57bfb).

  <a id="reading-method-capi_4d87fba215a57bfb"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlParseReference`](../../docs/core_catalog/bindings/document.lm2#L116628)

  Анализируйте и обрабатывайте ссылки на сущности в содержимом, в зависимости от интерфейса SAX, это может закончиться вызовом символа(), если это CharRef, предопределенный объект, если нет callback reference(). или если parser было предложено переключиться в этот режим.

  **Форма вызова [`xmlParseReference`](../../docs/core_catalog/bindings/document.lm2#L116628):**

  ```lm2
  document.xml\libxml2\xmlParseReference(input_ctxt)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  Всегда поглощает '&'.

  [67] Reference ::= EntityRef | CharRef

  </details>

  **Реализация C:** [parser.c:7133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-7133)

  Источник: [parser.c:7119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-7119) · [parserInternals.h:428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FparserInternals.h&lang=ru#line-428) · [LMX adapter: document.lm2:116536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-116536)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_0239f065fada6152).

  <a id="reading-method-capi_0239f065fada6152"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlParseSDDecl`](../../docs/core_catalog/bindings/document.lm2#L116511)

  Анализ автономного объявления XML

  **Результат:** 1 if standalone="yes"
  0 if standalone="no"
  -2 если автономный атрибут отсутствует или недействителен (отдельное значение -2 означает, что объявление XML найдено, но для автономного атрибута не указано значение).

  **Форма вызова [`xmlParseSDDecl`](../../docs/core_catalog/bindings/document.lm2#L116511):**

  ```lm2
  document.xml\libxml2\xmlParseSDDecl(input_ctxt)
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

  Источник: [parser.c:10136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-10136) · [parserInternals.h:469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FparserInternals.h&lang=ru#line-469) · [LMX adapter: document.lm2:116480](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-116480)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_2db342054f4fbacf).

  <a id="reading-method-capi_2db342054f4fbacf"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlParseStartTag`](../../docs/core_catalog/bindings/document.lm2#L116762)

  Разобрать начальный тег. Всегда потребляет '<'.

  **Результат:** имя элемента проанализировано

  **Форма вызова [`xmlParseStartTag`](../../docs/core_catalog/bindings/document.lm2#L116762):**

  ```lm2
  document.xml\libxml2\xmlParseStartTag(input_ctxt)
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

  Источник: [parser.c:8186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-8186) · [parserInternals.h:442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FparserInternals.h&lang=ru#line-442) · [LMX adapter: document.lm2:116734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-116734)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_c44e30a3c7322a88).

  <a id="reading-method-capi_c44e30a3c7322a88"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlParseSystemLiteral`](../../docs/core_catalog/bindings/document.lm2#L116802)

  Разобрать литерал XML

  **Результат:** Разобранный SystemLiteral или NULL.

  **Форма вызова [`xmlParseSystemLiteral`](../../docs/core_catalog/bindings/document.lm2#L116802):**

  ```lm2
  document.xml\libxml2\xmlParseSystemLiteral(input_ctxt)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  [11] SystemLiteral ::= ('"' [^"]* '"') | ("'" [^']* "'")

  </details>

  **Реализация C:** [parser.c:4350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-4350)

  Источник: [parser.c:4338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-4338) · [parserInternals.h:350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FparserInternals.h&lang=ru#line-350) · [LMX adapter: document.lm2:116766](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-116766)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_76f7f38a71eb7349).

  <a id="reading-method-capi_76f7f38a71eb7349"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlParseTextDecl`](../../docs/core_catalog/bindings/document.lm2#L116634)

  Анализ заголовка объявления XML на наличие внешних объектов.

  **Форма вызова [`xmlParseTextDecl`](../../docs/core_catalog/bindings/document.lm2#L116634):**

  ```lm2
  document.xml\libxml2\xmlParseTextDecl(input_ctxt)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  [77] TextDecl ::= '<?xml' VersionInfo? EncodingDecl S? '?>'

  </details>

  **Реализация C:** [parser.c:6990](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-6990)

  Источник: [parser.c:6980](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-6980) · [parserInternals.h:475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FparserInternals.h&lang=ru#line-475) · [LMX adapter: document.lm2:116536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-116536)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_529a9e6de7e49d0f).

  <a id="reading-method-capi_529a9e6de7e49d0f"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlParseURI`](../../docs/core_catalog/bindings/document.lm2#L105632)

  Разобрать URI на основе RFC 3986

  **Результат:** недавно построенный xmlURI или NULL в случае ошибки

  **Форма вызова [`xmlParseURI`](../../docs/core_catalog/bindings/document.lm2#L105632):**

  ```lm2
  document.xml\libxml2\xmlParseURI(input_str)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  URI-ссылка = [ absoluteURI | relativeURI ] [ "\#" фрагмент ]

  </details>

  **Реализация C:** [uri.c:995](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Furi.c&lang=ru#line-995)

  Источник: [uri.c:986](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Furi.c&lang=ru#line-986) · [uri.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Furi.h&lang=ru#line-69) · [LMX adapter: document.lm2:105625](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105625)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_dc7c0a78eb767e32).

  <a id="reading-method-capi_dc7c0a78eb767e32"></a>

  [По теме: Как DNS и mDNS связывают имена, addresses и services](../read.html?doc=html/reading/names-addresses.ru.md&lang=ru)

- [`document.xml\xmlParseURIRaw`](../../docs/core_catalog/bindings/document.lm2#L106123)

  Разберите URI, но сохраните исходные фрагменты.

  **Результат:** недавно построенный xmlURI или NULL в случае ошибки

  **Форма вызова [`xmlParseURIRaw`](../../docs/core_catalog/bindings/document.lm2#L106123):**

  ```lm2
  document.xml\libxml2\xmlParseURIRaw(input_str input_raw)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  URI-ссылка = URI / относительная-ссылка

  </details>

  **Реализация C:** [uri.c:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Furi.c&lang=ru#line-1026)

  Источник: [uri.c:1016](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Furi.c&lang=ru#line-1016) · [uri.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Furi.h&lang=ru#line-74) · [LMX adapter: document.lm2:106114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-106114)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_53a5a65b2479f27b).

  <a id="reading-method-capi_53a5a65b2479f27b"></a>

  [По теме: Как DNS и mDNS связывают имена, addresses и services](../read.html?doc=html/reading/names-addresses.ru.md&lang=ru)

- [`document.xml\xmlParseURIReference`](../../docs/core_catalog/bindings/document.lm2#L113612)

  Разобрать ссылочную string URI на основе RFC 3986  и заполнить соответствующие field structure `uri`.

  **Результат:** 0 или error code

  **Форма вызова [`xmlParseURIReference`](../../docs/core_catalog/bindings/document.lm2#L113612):**

  ```lm2
  document.xml\libxml2\xmlParseURIReference(input_uri input_str)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  URI-ссылка = URI / относительная-ссылка

  </details>

  **Реализация C:** [uri.c:1012](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Furi.c&lang=ru#line-1012)

  Источник: [uri.c:1001](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Furi.c&lang=ru#line-1001) · [uri.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Furi.h&lang=ru#line-77) · [LMX adapter: document.lm2:113603](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-113603)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_3aa055129c004ca6).

  <a id="reading-method-capi_3aa055129c004ca6"></a>

  [По теме: Как DNS и mDNS связывают имена, addresses и services](../read.html?doc=html/reading/names-addresses.ru.md&lang=ru)

- [`document.xml\xmlParseURISafe`](../../docs/core_catalog/bindings/document.lm2#L106293)

  Разобрать URI на основе RFC 3986

  **Результат:** 0 в случае успеха, error code (обычно 1), если URI недействителен, или -1, если memory allocation не удалось.

  **Форма вызова [`xmlParseURISafe`](../../docs/core_catalog/bindings/document.lm2#L106293):**

  ```lm2
  document.xml\libxml2\xmlParseURISafe(input_str input_uri)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  URI-ссылка = [ absoluteURI | relativeURI ] [ "\#" фрагмент ]

  с: 2.13.0

  </details>

  **Реализация C:** [uri.c:962](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Furi.c&lang=ru#line-962)

  Источник: [uri.c:949](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Furi.c&lang=ru#line-949) · [uri.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Furi.h&lang=ru#line-71) · [LMX adapter: document.lm2:106284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-106284)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_65aa8b3144281e62).

  <a id="reading-method-capi_65aa8b3144281e62"></a>

  [По теме: Как DNS и mDNS связывают имена, addresses и services](../read.html?doc=html/reading/names-addresses.ru.md&lang=ru)

- [`document.xml\xmlParseVersionInfo`](../../docs/core_catalog/bindings/document.lm2#L116809)

  Разберите версию XML.

  **Результат:** string версии, например. "1.0"

  **Форма вызова [`xmlParseVersionInfo`](../../docs/core_catalog/bindings/document.lm2#L116809):**

  ```lm2
  document.xml\libxml2\xmlParseVersionInfo(input_ctxt)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  [24] VersionInfo ::= S 'version' Eq (' VersionNum ' | " VersionNum ")

  [25] Eq ::= S? '=' S?

  </details>

  **Реализация C:** [parser.c:9976](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-9976)

  Источник: [parser.c:9962](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-9962) · [parserInternals.h:460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FparserInternals.h&lang=ru#line-460) · [LMX adapter: document.lm2:116766](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-116766)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_2cf8e15e7ded02b1).

  <a id="reading-method-capi_2cf8e15e7ded02b1"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlParseVersionNum`](../../docs/core_catalog/bindings/document.lm2#L116816)

  Проанализируйте значение версии XML.

  **Результат:** string, дающая номер версии XML или NULL

  **Форма вызова [`xmlParseVersionNum`](../../docs/core_catalog/bindings/document.lm2#L116816):**

  ```lm2
  document.xml\libxml2\xmlParseVersionNum(input_ctxt)
  ```

  <a id="worked-capi_88f00d0f2121579f"></a>
  **Пример на LMX · `xmlParseVersionNum`**

  Сохраним адрес, возвращённый `xmlParseVersionNum`, и проверим его перед обращением к данным.

  ```lm2
  address :@document.xml\libxml2\XML_DEPRECATED_xmlChar document.xml\libxml2\xmlParseVersionNum(ctxt)
  hasAddress :int (address != 0)
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  [26] VersionNum ::= '1.' [0-9]+

  На практике допускается [0-9].[0-9]+  на этом уровне

  </details>

  **Реализация C:** [parser.c:9905](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-9905)

  Источник: [parser.c:9892](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-9892) · [parserInternals.h:457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FparserInternals.h&lang=ru#line-457) · [LMX adapter: document.lm2:116766](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-116766)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_88f00d0f2121579f).

  <a id="reading-method-capi_88f00d0f2121579f"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlParseXMLDecl`](../../docs/core_catalog/bindings/document.lm2#L116640)

  Анализ заголовка объявления XML

  **Форма вызова [`xmlParseXMLDecl`](../../docs/core_catalog/bindings/document.lm2#L116640):**

  ```lm2
  document.xml\libxml2\xmlParseXMLDecl(input_ctxt)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  [23] XMLDecl ::= '<?xml' VersionInfo EncodingDecl? SDDecl? S? '?>'

  </details>

  **Реализация C:** [parser.c:10230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-10230)

  Источник: [parser.c:10220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-10220) · [parserInternals.h:472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FparserInternals.h&lang=ru#line-472) · [LMX adapter: document.lm2:116536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-116536)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_e464c6d035d88b68).

  <a id="reading-method-capi_e464c6d035d88b68"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlParserAddNodeInfo`](../../docs/core_catalog/bindings/document.lm2#L111824)

  Вставить информационную record узла в отсортированную последовательность

  **Форма вызова [`xmlParserAddNodeInfo`](../../docs/core_catalog/bindings/document.lm2#L111824):**

  ```lm2
  document.xml\libxml2\xmlParserAddNodeInfo(input_ctxt input_info)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарело: не использовать.

  </details>

  **Реализация C:** [parserInternals.c:3616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-3616)

  Источник: [parserInternals.c:3607](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-3607) · [parser.h:1667](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=ru#line-1667) · [LMX adapter: document.lm2:111816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-111816)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_d2952b3bd1a9e6eb).

  <a id="reading-method-capi_d2952b3bd1a9e6eb"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlParserError`](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_ac47c1e73e01d28e)

  Устаревшие обработчики ошибок.

  **Форма вызова `xmlParserError`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [error.c:841](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ferror.c&lang=ru#line-841)

  Источник: [xmlerror.h:1016](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlerror.h&lang=ru#line-1016) · [Описание LMX: scientific_formats_libxml2.lmx:978](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fscientific_formats_libxml2.lmx&lang=ru#line-978) · [xmlerror.h:1020](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlerror.h&lang=ru#line-1020) · [Описание LMX: scientific_formats_libxml2.lmx:978](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fscientific_formats_libxml2.lmx&lang=ru#line-978)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_ac47c1e73e01d28e).

  <a id="reading-method-capi_ac47c1e73e01d28e"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlParserFindNodeInfo`](../../docs/core_catalog/bindings/document.lm2#L111691)

  Информация об узлах.

  **Результат:** pointer блока xmlParserNodeInfo или NULL

  **Форма вызова [`xmlParserFindNodeInfo`](../../docs/core_catalog/bindings/document.lm2#L111691):**

  ```lm2
  document.xml\libxml2\xmlParserFindNodeInfo(input_ctxt input_node)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Найдите информационную структуру узла синтаксического анализатора для данного узла.

  устарело: не использовать.

  </details>

  **Реализация C:** [parserInternals.c:3515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-3515)

  Источник: [parserInternals.c:3505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-3505) · [parser.h:1648](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=ru#line-1648) · [LMX adapter: document.lm2:111682](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-111682)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_00c4de00582d642c).

  <a id="reading-method-capi_00c4de00582d642c"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlParserFindNodeInfoIndex`](../../docs/core_catalog/bindings/document.lm2#L112028)

  Найдите index, по которому находится или должна находиться информационная record для данного узла в отсортированной последовательности.

  **Результат:** длинный, указывающий положение record

  **Форма вызова [`xmlParserFindNodeInfoIndex`](../../docs/core_catalog/bindings/document.lm2#L112028):**

  ```lm2
  document.xml\libxml2\xmlParserFindNodeInfoIndex(input_seq input_node)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарело: не использовать.

  </details>

  **Реализация C:** [parserInternals.c:3576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-3576)

  Источник: [parserInternals.c:3565](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-3565) · [parser.h:1663](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=ru#line-1663) · [LMX adapter: document.lm2:112019](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-112019)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_1e2b46f1ad5c948c).

  <a id="reading-method-capi_1e2b46f1ad5c948c"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlParserGetDirectory`](../../docs/core_catalog/bindings/document.lm2#L105531)

  найдите каталог для этого файла

  **Результат:** новая выделенная string, содержащая каталог, или NULL.

  **Форма вызова [`xmlParserGetDirectory`](../../docs/core_catalog/bindings/document.lm2#L105531):**

  ```lm2
  document.xml\libxml2\xmlParserGetDirectory(input_filename)
  ```

  **Реализация C:** [xmlIO.c:2712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=ru#line-2712)

  Источник: [xmlIO.c:2705](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=ru#line-2705) · [xmlIO.h:237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxmlIO.h&lang=ru#line-237) · [LMX adapter: document.lm2:105524](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105524)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_7cf98ca3553ff1ea).

  <a id="reading-method-capi_7cf98ca3553ff1ea"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlParserHandlePEReference`](../../docs/core_catalog/bindings/document.lm2#L116646)

  [69] PEReference ::= '%' Имя ';'

  **Форма вызова [`xmlParserHandlePEReference`](../../docs/core_catalog/bindings/document.lm2#L116646):**

  ```lm2
  document.xml\libxml2\xmlParserHandlePEReference(input_ctxt)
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

  Источник: [parser.c:2746](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-2746) · [parserInternals.h:519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FparserInternals.h&lang=ru#line-519) · [LMX adapter: document.lm2:116536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-116536)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_1ff42efb51dbfc52).

  <a id="reading-method-capi_1ff42efb51dbfc52"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlParserPrintFileContext`](../../docs/core_catalog/bindings/document.lm2#L115545)

  Отображает текущий context во входном содержимом для отчета об ошибках.

  **Форма вызова [`xmlParserPrintFileContext`](../../docs/core_catalog/bindings/document.lm2#L115545):**

  ```lm2
  document.xml\libxml2\xmlParserPrintFileContext(input_input)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарел: используйте #xmlFormatError.

  </details>

  **Реализация C:** [error.c:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ferror.c&lang=ru#line-396)

  Источник: [error.c:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ferror.c&lang=ru#line-387) · [xmlerror.h:1039](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlerror.h&lang=ru#line-1039) · [LMX adapter: document.lm2:115540](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-115540)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_551a7e16045e4909).

  <a id="reading-method-capi_551a7e16045e4909"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlParserPrintFileInfo`](../../docs/core_catalog/bindings/document.lm2#L115551)

  Отображает связанную информацию о файле и строке для текущего ввода.

  **Форма вызова [`xmlParserPrintFileInfo`](../../docs/core_catalog/bindings/document.lm2#L115551):**

  ```lm2
  document.xml\libxml2\xmlParserPrintFileInfo(input_input)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарел: используйте #xmlFormatError.

  </details>

  **Реализация C:** [error.c:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ferror.c&lang=ru#line-339)

  Источник: [error.c:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ferror.c&lang=ru#line-329) · [xmlerror.h:1037](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlerror.h&lang=ru#line-1037) · [LMX adapter: document.lm2:115540](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-115540)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_509b64add39e734a).

  <a id="reading-method-capi_509b64add39e734a"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlParserWarning`](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_761414720c44c260)

  **Форма вызова `xmlParserWarning`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [error.c:865](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ferror.c&lang=ru#line-865)

  Источник: [xmlerror.h:1024](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlerror.h&lang=ru#line-1024) · [Описание LMX: scientific_formats_libxml2.lmx:1002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fscientific_formats_libxml2.lmx&lang=ru#line-1002)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_761414720c44c260).

  <a id="reading-method-capi_761414720c44c260"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlPopInput`](../../docs/core_catalog/bindings/document.lm2#L116656)

  **Результат:** текущий xmlChar в context parser

  **Форма вызова [`xmlPopInput`](../../docs/core_catalog/bindings/document.lm2#L116656):**

  ```lm2
  document.xml\libxml2\xmlPopInput(input_ctxt)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  </details>

  **Реализация C:** [parser.c:2517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-2517)

  Источник: [parser.c:2510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-2510) · [parserInternals.h:315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FparserInternals.h&lang=ru#line-315) · [LMX adapter: document.lm2:116650](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-116650)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_74de7ac24dc91bc4).

  <a id="reading-method-capi_74de7ac24dc91bc4"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlPushInput`](../../docs/core_catalog/bindings/document.lm2#L111705)

  Поместите input stream в stack.

  **Результат:** -1 в случае ошибки или index во входном stack

  **Форма вызова [`xmlPushInput`](../../docs/core_catalog/bindings/document.lm2#L111705):**

  ```lm2
  document.xml\libxml2\xmlPushInput(input_ctxt input_input)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  </details>

  **Реализация C:** [parser.c:2538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-2538)

  Источник: [parser.c:2528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-2528) · [parserInternals.h:311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FparserInternals.h&lang=ru#line-311) · [LMX adapter: document.lm2:111696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-111696)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_24a3a0894360b599).

  <a id="reading-method-capi_24a3a0894360b599"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlSkipBlankChars`](../../docs/core_catalog/bindings/document.lm2#L116518)

  другие товары, используемые parser.c и parserInternals.

  **Результат:** количество пропущенных пробелов

  **Форма вызова [`xmlSkipBlankChars`](../../docs/core_catalog/bindings/document.lm2#L116518):**

  ```lm2
  document.xml\libxml2\xmlSkipBlankChars(input_ctxt)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Пропустить пробелы во input stream.

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  </details>

  **Реализация C:** [parser.c:2355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-2355)

  Источник: [parser.c:2346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-2346) · [parserInternals.h:509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FparserInternals.h&lang=ru#line-509) · [LMX adapter: document.lm2:116480](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-116480)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_4422bd515303a3cd).

  <a id="reading-method-capi_4422bd515303a3cd"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlStringCurrentChar`](../../docs/core_catalog/bindings/document.lm2#L111451)

  **Форма вызова [`xmlStringCurrentChar`](../../docs/core_catalog/bindings/document.lm2#L111451):**

  ```lm2
  document.xml\libxml2\xmlStringCurrentChar(input_ctxt input_cur input_len)
  ```

  **Реализация C:** [parserInternals.c:1062](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-1062)

  Источник: [parserInternals.h:515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FparserInternals.h&lang=ru#line-515) · [LMX adapter: document.lm2:111441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-111441)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_7a0b98516e33ee23).

  <a id="reading-method-capi_7a0b98516e33ee23"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

### Кодировки, входные буферы и параметры

| Аргументы | Назначение и использование |
| --- | --- |
| `ctxt`, `cur` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `filename`, `buffer`, `size`, `enc`, `fd`, `len`, `encoding` | Файл/URI, дескриптор или порция исходных байтов с длиной. Encoding задаёт кодировку, options — режим разбора; terminate завершает push-поток. |
| `handler` | SAX и I/O-обработчики с пользовательским состоянием. Err/warn/serror получают диагностику; ioread/ioclose обслуживают открытый источник. |
| `flags`, `input`, `out`, `handler`, `size`, `enc`, `len`, `encoding` | Входной буфер, преобразователь кодировки и настройки парсера. Flags/feature выбирают возможность, limit задаёт соответствующий предел обработки. |

- [`document.xml\xmlByteConsumed`](../../docs/core_catalog/bindings/document.lm2#L116532)

  Эта function предоставляет текущий index parser относительно начала текущего объекта. Эта function вычисляется в byte, начиная с нуля и заканчивая размером файла в byte при анализе файла. function имеет постоянную стоимость, если вход UTF-8 , но может быть дорогостоящей, если выполняется на входе, отличном от UTF-8 .

  **Результат:** index в byte от начала объекта или -1, если index не удалось вычислить.

  **Форма вызова [`xmlByteConsumed`](../../docs/core_catalog/bindings/document.lm2#L116532):**

  ```lm2
  document.xml\libxml2\xmlByteConsumed(input_ctxt)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарело: не использовать.

  </details>

  **Реализация C:** [encoding.c:2223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fencoding.c&lang=ru#line-2223)

  Источник: [encoding.c:2208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fencoding.c&lang=ru#line-2208) · [parser.h:1685](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=ru#line-1685) · [LMX adapter: document.lm2:116522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-116522)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_5124a013d336b311).

  <a id="reading-method-capi_5124a013d336b311"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlCheckLanguageID`](../../docs/core_catalog/bindings/document.lm2#L115060)

  Проверяет, что значение соответствует продукции LanguageID:

  **Результат:** 1, если правильно, 0, в противном случае.

  **Форма вызова [`xmlCheckLanguageID`](../../docs/core_catalog/bindings/document.lm2#L115060):**

  ```lm2
  document.xml\libxml2\xmlCheckLanguageID(input_lang)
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

  Источник: [parser.c:1243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-1243) · [parserInternals.h:521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FparserInternals.h&lang=ru#line-521) · [LMX adapter: document.lm2:115053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-115053)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_9078109d94fd1820).

  <a id="reading-method-capi_9078109d94fd1820"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlCheckThreadLocalStorage`](../../docs/core_catalog/bindings/document.lm2#L114439)

  Проверьте, можно ли выделить thread-local storage.

  **Результат:** 0 в случае успеха или -1, если memory allocation не удалось. Неудачное распределение сигнализирует о типично фатальной и невосстановимой ситуации нехватки memory. В этом случае не вызывайте никаких библиотечных function.

  **Форма вызова [`xmlCheckThreadLocalStorage`](../../docs/core_catalog/bindings/document.lm2#L114439):**

  ```lm2
  document.xml\libxml2\xmlCheckThreadLocalStorage()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  В кроссплатформенном коде, работающем в многопоточных средах, эту function следует вызывать один раз в каждом thread перед вызовом других библиотечных function, чтобы убедиться, что локальная память thread выделена правильно.

  с: 2.12.0

  </details>

  **Реализация C:** [globals.c:773](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fglobals.c&lang=ru#line-773)

  Источник: [globals.c:759](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fglobals.c&lang=ru#line-759) · [threads.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fthreads.h&lang=ru#line-32) · [LMX adapter: document.lm2:114431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-114431)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_cdeb5dc85cc14de9).

  <a id="reading-method-capi_cdeb5dc85cc14de9"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlCleanupGlobals`](../../docs/core_catalog/bindings/document.lm2#L114348)

  **Форма вызова [`xmlCleanupGlobals`](../../docs/core_catalog/bindings/document.lm2#L114348):**

  ```lm2
  document.xml\libxml2\xmlCleanupGlobals()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарела: эта function не используется. Вызовите #xmlCleanupParser, чтобы освободить глобальное состояние, но увидите там предупреждения. #xmlCleanupParser следует вызывать только один раз при выходе из программы. В большинстве случаев у вас вообще нет function очистки вызовов.

  </details>

  **Реализация C:** [globals.c:378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fglobals.c&lang=ru#line-378)

  Источник: [globals.c:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fglobals.c&lang=ru#line-372) · [parser.h:1388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=ru#line-1388) · [LMX adapter: document.lm2:114330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-114330)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_2821737dc28b3c8a).

  <a id="reading-method-capi_2821737dc28b3c8a"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlCleanupParser`](../../docs/core_catalog/bindings/document.lm2#L114614)

  Свободное распределение глобальной memory.

  **Форма вызова [`xmlCleanupParser`](../../docs/core_catalog/bindings/document.lm2#L114614):**

  ```lm2
  document.xml\libxml2\xmlCleanupParser()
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

  Источник: [threads.c:417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fthreads.c&lang=ru#line-417) · [parser.h:1382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=ru#line-1382) · [LMX adapter: document.lm2:114591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-114591)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_5dae972afa3af06b).

  <a id="reading-method-capi_5dae972afa3af06b"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlCleanupThreads`](../../docs/core_catalog/bindings/document.lm2#L114359)

  **Форма вызова [`xmlCleanupThreads`](../../docs/core_catalog/bindings/document.lm2#L114359):**

  ```lm2
  document.xml\libxml2\xmlCleanupThreads()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарела: эта function не используется. Вызовите #xmlCleanupParser, чтобы освободить глобальное состояние, но увидите там предупреждения. #xmlCleanupParser следует вызывать только один раз при выходе из программы. В большинстве случаев у вас вообще нет function очистки вызовов.

  </details>

  **Реализация C:** [threads.c:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fthreads.c&lang=ru#line-325)

  Источник: [threads.c:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fthreads.c&lang=ru#line-318) · [threads.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fthreads.h&lang=ru#line-64) · [LMX adapter: document.lm2:114330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-114330)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_dc1b3059b331af7f).

  <a id="reading-method-capi_dc1b3059b331af7f"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlClearNodeInfoSeq`](../../docs/core_catalog/bindings/document.lm2#L117017)

  Очистить (освободить memory и повторно инициализировать) последовательность информации об узле.

  **Форма вызова [`xmlClearNodeInfoSeq`](../../docs/core_catalog/bindings/document.lm2#L117017):**

  ```lm2
  document.xml\libxml2\xmlClearNodeInfoSeq(input_seq)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарело: не использовать.

  </details>

  **Реализация C:** [parserInternals.c:3556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-3556)

  Источник: [parserInternals.c:3548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-3548) · [parser.h:1660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=ru#line-1660) · [LMX adapter: document.lm2:117011](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-117011)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_9dbc16cd9df1dd90).

  <a id="reading-method-capi_9dbc16cd9df1dd90"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlCopyChar`](../../docs/core_catalog/bindings/document.lm2#L106589)

  **Форма вызова [`xmlCopyChar`](../../docs/core_catalog/bindings/document.lm2#L106589):**

  ```lm2
  document.xml\libxml2\xmlCopyChar(input_len input_out input_val)
  ```

  **Реализация C:** [parserInternals.c:1129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-1129)

  Источник: [parserInternals.h:533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FparserInternals.h&lang=ru#line-533) · [LMX adapter: document.lm2:106580](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-106580)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_eb38d2c96f982aee).

  <a id="reading-method-capi_eb38d2c96f982aee"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlCopyCharMultiByte`](../../docs/core_catalog/bindings/document.lm2#L108834)

  добавить значение char в array

  **Результат:** записано число xmlChar

  **Форма вызова [`xmlCopyCharMultiByte`](../../docs/core_catalog/bindings/document.lm2#L108834):**

  ```lm2
  document.xml\libxml2\xmlCopyCharMultiByte(input_out input_val)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  </details>

  **Реализация C:** [parserInternals.c:1086](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-1086)

  Источник: [parserInternals.c:1076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-1076) · [parserInternals.h:530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FparserInternals.h&lang=ru#line-530) · [LMX adapter: document.lm2:108825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-108825)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_685c16ae92e5f2e8).

  <a id="reading-method-capi_685c16ae92e5f2e8"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlDOMWrapFreeCtxt`](../../docs/core_catalog/bindings/document.lm2#L115784)

  Освобождает context оболочки DOM.

  **Форма вызова [`xmlDOMWrapFreeCtxt`](../../docs/core_catalog/bindings/document.lm2#L115784):**

  ```lm2
  document.xml\libxml2\xmlDOMWrapFreeCtxt(input_ctxt)
  ```

  **Реализация C:** [tree.c:6950](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-6950)

  Источник: [tree.c:6944](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-6944) · [tree.h:1435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-1435) · [LMX adapter: document.lm2:115779](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-115779)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_fc08511190d7549c).

  <a id="reading-method-capi_fc08511190d7549c"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlDOMWrapNewCtxt`](../../docs/core_catalog/bindings/document.lm2#L114527)

  DOM-вспомогательные function-обертки.

  **Результат:** xmlDOMWrapCtxt или NULL в случае внутренней ошибки.

  **Форма вызова [`xmlDOMWrapNewCtxt`](../../docs/core_catalog/bindings/document.lm2#L114527):**

  ```lm2
  document.xml\libxml2\xmlDOMWrapNewCtxt()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Выделяет и инициализирует новый context-оболочки DOM.

  </details>

  **Реализация C:** [tree.c:6933](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-6933)

  Источник: [tree.c:6927](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-6927) · [tree.h:1429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-1429) · [LMX adapter: document.lm2:114520](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-114520)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_15b14901d93f568f).

  <a id="reading-method-capi_15b14901d93f568f"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlDllMain`](../../docs/core_catalog/bindings/document.lm2#L107307)

  **Форма вызова [`xmlDllMain`](../../docs/core_catalog/bindings/document.lm2#L107307):**

  ```lm2
  document.xml\libxml2\xmlDllMain(input_hinstDLL input_fdwReason input_lpvReserved)
  ```

  Источник: [threads.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fthreads.h&lang=ru#line-70) · [LMX adapter: document.lm2:107298](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-107298)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_d610fbd39738b99e).

  <a id="reading-method-capi_d610fbd39738b99e"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlFreeInputStream`](../../docs/core_catalog/bindings/document.lm2#L116996)

  Освободите input stream.

  **Форма вызова [`xmlFreeInputStream`](../../docs/core_catalog/bindings/document.lm2#L116996):**

  ```lm2
  document.xml\libxml2\xmlFreeInputStream(input_input)
  ```

  **Реализация C:** [parserInternals.c:1768](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-1768)

  Источник: [parserInternals.c:1762](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-1762) · [parserInternals.h:317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FparserInternals.h&lang=ru#line-317) · [LMX adapter: document.lm2:116991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-116991)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_ba50164d1a5d0705).

  <a id="reading-method-capi_ba50164d1a5d0705"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlFreeMutex`](../../docs/core_catalog/bindings/document.lm2#L116191)

  Освободите mutex.

  **Форма вызова [`xmlFreeMutex`](../../docs/core_catalog/bindings/document.lm2#L116191):**

  ```lm2
  document.xml\libxml2\xmlFreeMutex(input_tok)
  ```

  **Реализация C:** [threads.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fthreads.c&lang=ru#line-108)

  Источник: [threads.c:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fthreads.c&lang=ru#line-102) · [threads.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fthreads.h&lang=ru#line-41) · [LMX adapter: document.lm2:116186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-116186)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_896f6b2835214e7d).

  <a id="reading-method-capi_896f6b2835214e7d"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlFreeRMutex`](../../docs/core_catalog/bindings/document.lm2#L117092)

  Используется для освобождения ресурсов, связанных с реентерабельным mutex.

  **Форма вызова [`xmlFreeRMutex`](../../docs/core_catalog/bindings/document.lm2#L117092):**

  ```lm2
  document.xml\libxml2\xmlFreeRMutex(input_tok)
  ```

  **Реализация C:** [threads.c:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fthreads.c&lang=ru#line-219)

  Источник: [threads.c:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fthreads.c&lang=ru#line-212) · [threads.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fthreads.h&lang=ru#line-50) · [LMX adapter: document.lm2:117087](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-117087)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_26549aeba6394ce6).

  <a id="reading-method-capi_26549aeba6394ce6"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlHasFeature`](../../docs/core_catalog/bindings/document.lm2#L117985)

  Проверяет, была ли скомпилирована библиотека с заданной функцией.

  **Результат:** ноль (0), если функция не существует или запрошена неизвестная функция, в противном случае ненулевое значение.

  **Форма вызова [`xmlHasFeature`](../../docs/core_catalog/bindings/document.lm2#L117985):**

  ```lm2
  document.xml\libxml2\xmlHasFeature(input_feature)
  ```

  <a id="worked-capi_526e0055397c2431"></a>
  **Пример на LMX · `xmlHasFeature`**

  Сверим ответ `xmlHasFeature` с контрольным значением `expected` того же типа.

  ```lm2
  int:
      observed := document.xml\libxml2\xmlHasFeature(feature)
      matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация C:** [parser.c:495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-495)

  Источник: [parser.c:487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-487) · [parser.h:2156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=ru#line-2156) · [LMX adapter: document.lm2:117978](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-117978)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_526e0055397c2431).

  <a id="reading-method-capi_526e0055397c2431"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlInputSetEncodingHandler`](../../docs/core_catalog/bindings/document.lm2#L112014)

  Используйте обработчик кодирования для декодирования входных данных.

  **Результат:** код xmlParserErrors.

  **Форма вызова [`xmlInputSetEncodingHandler`](../../docs/core_catalog/bindings/document.lm2#L112014):**

  ```lm2
  document.xml\libxml2\xmlInputSetEncodingHandler(input_input input_handler)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Закрывает обработчик при ошибке.

  </details>

  **Реализация C:** [parserInternals.c:1352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-1352)

  Источник: [parserInternals.c:1342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-1342) · [parser.h:2071](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=ru#line-2071) · [LMX adapter: document.lm2:112005](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-112005)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_41a104c4b967de4a).

  <a id="reading-method-capi_41a104c4b967de4a"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlIsLetter`](../../docs/core_catalog/bindings/document.lm2#L105670)

  Проверьте, разрешен ли персонаж постановкой

  **Результат:** 0, если нет, в противном случае ненулевое значение

  **Форма вызова [`xmlIsLetter`](../../docs/core_catalog/bindings/document.lm2#L105670):**

  ```lm2
  document.xml\libxml2\xmlIsLetter(input_c)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  ```
  [84] Letter ::= BaseChar | Ideographic
  ```

  </details>

  **Реализация C:** [parserInternals.c:584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-584)

  Источник: [parserInternals.c:571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-571) · [parserInternals.h:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FparserInternals.h&lang=ru#line-256) · [LMX adapter: document.lm2:105663](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105663)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_0dc151dc35bd3404).

  <a id="reading-method-capi_0dc151dc35bd3404"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlKeepBlanksDefault`](../../docs/core_catalog/bindings/document.lm2#L105789)

  Установите и верните предыдущее значение для поддержки текстовых узлов с пробелами по умолчанию.

  **Результат:** последнее значение 0 для отсутствия замены, 1 для замены.

  **Форма вызова [`xmlKeepBlanksDefault`](../../docs/core_catalog/bindings/document.lm2#L105789):**

  ```lm2
  document.xml\libxml2\xmlKeepBlanksDefault(input_val)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарело: используйте современные параметры API с XML_PARSE_NOBLANKS.

  </details>

  **Реализация C:** [parserInternals.c:3731](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-3731)

  Источник: [parserInternals.c:3721](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-3721) · [parser.h:1417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=ru#line-1417) · [LMX adapter: document.lm2:105782](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105782)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_1f0b12d39cc8555e).

  <a id="reading-method-capi_1f0b12d39cc8555e"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlLineNumbersDefault`](../../docs/core_catalog/bindings/document.lm2#L105798)

  **Форма вызова [`xmlLineNumbersDefault`](../../docs/core_catalog/bindings/document.lm2#L105798):**

  ```lm2
  document.xml\libxml2\xmlLineNumbersDefault(input_val)
  ```

  **Реализация C:** [parserInternals.c:3700](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-3700)

  Источник: [parser.h:1425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=ru#line-1425) · [LMX adapter: document.lm2:105793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105793)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_e4e559cb414fb609).

  <a id="reading-method-capi_e4e559cb414fb609"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlLockLibrary`](../../docs/core_catalog/bindings/document.lm2#L114632)

  #xmlLockLibrary используется для снятия повторной lock библиотеки libxml2.

  **Форма вызова [`xmlLockLibrary`](../../docs/core_catalog/bindings/document.lm2#L114632):**

  ```lm2
  document.xml\libxml2\xmlLockLibrary()
  ```

  **Реализация C:** [threads.c:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fthreads.c&lang=ru#line-294)

  Источник: [threads.c:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fthreads.c&lang=ru#line-289) · [threads.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fthreads.h&lang=ru#line-59) · [LMX adapter: document.lm2:114591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-114591)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_423cc3f828f6f46f).

  <a id="reading-method-capi_423cc3f828f6f46f"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlMutexLock`](../../docs/core_catalog/bindings/document.lm2#L116197)

  #xmlMutexLock используется для lock token libxml2.

  **Форма вызова [`xmlMutexLock`](../../docs/core_catalog/bindings/document.lm2#L116197):**

  ```lm2
  document.xml\libxml2\xmlMutexLock(input_tok)
  ```

  **Реализация C:** [threads.c:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fthreads.c&lang=ru#line-123)

  Источник: [threads.c:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fthreads.c&lang=ru#line-117) · [threads.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fthreads.h&lang=ru#line-37) · [LMX adapter: document.lm2:116186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-116186)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_44c9f078d73c74f5).

  <a id="reading-method-capi_44c9f078d73c74f5"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlMutexUnlock`](../../docs/core_catalog/bindings/document.lm2#L116203)

  #xmlMutexUnlock используется для разблокировки token libxml2.

  **Форма вызова [`xmlMutexUnlock`](../../docs/core_catalog/bindings/document.lm2#L116203):**

  ```lm2
  document.xml\libxml2\xmlMutexUnlock(input_tok)
  ```

  **Реализация C:** [threads.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fthreads.c&lang=ru#line-145)

  Источник: [threads.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fthreads.c&lang=ru#line-139) · [threads.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fthreads.h&lang=ru#line-39) · [LMX adapter: document.lm2:116186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-116186)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_ffd88a243a1e107b).

  <a id="reading-method-capi_ffd88a243a1e107b"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlNewIOInputStream`](../../docs/core_catalog/bindings/document.lm2#L111760)

  Создайте новую structure input stream, инкапсулирующую `input` в stream, подходящий для анализатора.

  **Результат:** новый input stream или NULL

  **Форма вызова [`xmlNewIOInputStream`](../../docs/core_catalog/bindings/document.lm2#L111760):**

  ```lm2
  document.xml\libxml2\xmlNewIOInputStream(input_ctxt input_input input_enc)
  ```

  **Реализация C:** [parserInternals.c:2193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-2193)

  Источник: [parserInternals.c:2183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-2183) · [parser.h:1644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=ru#line-1644) · [LMX adapter: document.lm2:111749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-111749)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_2fe969ac4644c1b8).

  <a id="reading-method-capi_2fe969ac4644c1b8"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlNewInputFromFd`](../../docs/core_catalog/bindings/document.lm2#L106249)

  Создает новый ввод синтаксического анализатора для чтения из file descriptor.

  **Результат:** новый ввод синтаксического анализатора или NULL, если memory allocation не удалось.

  **Форма вызова [`xmlNewInputFromFd`](../../docs/core_catalog/bindings/document.lm2#L106249):**

  ```lm2
  document.xml\libxml2\xmlNewInputFromFd(input_url input_fd input_flags)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  `url` используется в качестве основы для разрешения внешних объектов и для отчетов об ошибках.

  `fd` закрывается после завершения анализа.

  Поддерживаемые `flags` — XML_INPUT_UNZIP для автоматического распаковывания данных. Эта функция устарела и будет удалена в будущем выпуске.

  с: 2.14.0

  </details>

  **Реализация C:** [parserInternals.c:2016](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-2016)

  Источник: [parserInternals.c:1996](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-1996) · [parser.h:2065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=ru#line-2065) · [LMX adapter: document.lm2:106238](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-106238)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_52b9a3e59feae6fa).

  <a id="reading-method-capi_52b9a3e59feae6fa"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlNewInputFromFile`](../../docs/core_catalog/bindings/document.lm2#L111091)

  Создайте новый input stream на основе файла или URL.

  **Результат:** новый input stream или NULL в случае ошибки

  **Форма вызова [`xmlNewInputFromFile`](../../docs/core_catalog/bindings/document.lm2#L111091):**

  ```lm2
  document.xml\libxml2\xmlNewInputFromFile(input_ctxt input_filename)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  В отличие от внешнего loader объектов по умолчанию, эта function не использует каталоги XML.

  устарел: используйте #xmlNewInputFromUrl.

  </details>

  **Реализация C:** [parserInternals.c:2505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-2505)

  Источник: [parserInternals.c:2492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-2492) · [parserInternals.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FparserInternals.h&lang=ru#line-319) · [LMX adapter: document.lm2:111082](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-111082)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_21aae1c35d76d07a).

  <a id="reading-method-capi_21aae1c35d76d07a"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlNewInputFromIO`](../../docs/core_catalog/bindings/document.lm2#L106464)

  **Форма вызова [`xmlNewInputFromIO`](../../docs/core_catalog/bindings/document.lm2#L106464):**

  ```lm2
  document.xml\libxml2\xmlNewInputFromIO(input_url input_ioRead input_ioClose input_ioCtxt input_flags)
  ```

  **Реализация C:** [parserInternals.c:2091](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-2091)

  Источник: [parser.h:2067](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=ru#line-2067) · [LMX adapter: document.lm2:106451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-106451)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_3f0b56fbcb92f06e).

  <a id="reading-method-capi_3f0b56fbcb92f06e"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlNewInputFromMemory`](../../docs/core_catalog/bindings/document.lm2#L106017)

  Создает новый ввод синтаксического анализатора для чтения из области memory.

  **Результат:** новый ввод синтаксического анализатора или NULL, если memory allocation не удалось.

  **Форма вызова [`xmlNewInputFromMemory`](../../docs/core_catalog/bindings/document.lm2#L106017):**

  ```lm2
  document.xml\libxml2\xmlNewInputFromMemory(input_url input_mem input_size input_flags)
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

  Источник: [parserInternals.c:1868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-1868) · [parser.h:2059](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=ru#line-2059) · [LMX adapter: document.lm2:106004](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-106004)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_25694607fddf3ebe).

  <a id="reading-method-capi_25694607fddf3ebe"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlNewInputFromString`](../../docs/core_catalog/bindings/document.lm2#L105999)

  Создает новый вход синтаксического анализатора для чтения из string с нулевым завершением.

  **Результат:** новый ввод синтаксического анализатора или NULL, если memory allocation не удалось.

  **Форма вызова [`xmlNewInputFromString`](../../docs/core_catalog/bindings/document.lm2#L105999):**

  ```lm2
  document.xml\libxml2\xmlNewInputFromString(input_url input_str input_flags)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  `url` используется в качестве основы для разрешения внешних объектов и для отчетов об ошибках.

  Если установлен flag XML_INPUT_BUF_STATIC, string должна оставаться неизменной до завершения анализа. Это позволит избежать временных копий.

  с: 2.14.0

  </details>

  **Реализация C:** [parserInternals.c:1953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-1953)

  Источник: [parserInternals.c:1935](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-1935) · [parser.h:2062](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=ru#line-2062) · [LMX adapter: document.lm2:105989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105989)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_2935db306355da34).

  <a id="reading-method-capi_2935db306355da34"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlNewInputFromUrl`](../../docs/core_catalog/bindings/document.lm2#L106480)

  Новый вход API

  **Результат:** код xmlParserErrors.

  **Форма вызова [`xmlNewInputFromUrl`](../../docs/core_catalog/bindings/document.lm2#L106480):**

  ```lm2
  document.xml\libxml2\xmlNewInputFromUrl(input_url input_flags input_out)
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

  Источник: [parserInternals.c:2420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-2420) · [parser.h:2051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=ru#line-2051) · [LMX adapter: document.lm2:106469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-106469)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_8f05b17feba362f1).

  <a id="reading-method-capi_8f05b17feba362f1"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlNewInputStream`](../../docs/core_catalog/bindings/document.lm2#L116910)

  Создайте новую structure input stream.

  **Результат:** новый input stream или NULL

  **Форма вызова [`xmlNewInputStream`](../../docs/core_catalog/bindings/document.lm2#L116910):**

  ```lm2
  document.xml\libxml2\xmlNewInputStream(input_ctxt)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарело: используйте #xmlNewInputFromUrl или аналогичные function.

  </details>

  **Реализация C:** [parserInternals.c:1789](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-1789)

  Источник: [parserInternals.c:1780](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-1780) · [parserInternals.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FparserInternals.h&lang=ru#line-322) · [LMX adapter: document.lm2:116896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-116896)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_e92b5e6dc0cced36).

  <a id="reading-method-capi_e92b5e6dc0cced36"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlNewMutex`](../../docs/core_catalog/bindings/document.lm2#L114547)

  #xmlNewMutex используется для выделения структуры token libxml2 для использования при синхронизации доступа к данным.

  **Результат:** новый простой pointer mutex или NULL в случае ошибки

  **Форма вызова [`xmlNewMutex`](../../docs/core_catalog/bindings/document.lm2#L114547):**

  ```lm2
  document.xml\libxml2\xmlNewMutex()
  ```

  **Реализация C:** [threads.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fthreads.c&lang=ru#line-74)

  Источник: [threads.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fthreads.c&lang=ru#line-67) · [threads.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fthreads.h&lang=ru#line-35) · [LMX adapter: document.lm2:114540](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-114540)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_bfc634087b6dd4c5).

  <a id="reading-method-capi_bfc634087b6dd4c5"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlNewRMutex`](../../docs/core_catalog/bindings/document.lm2#L114568)

  Используется для выделения реентерабельного mutex для использования при синхронизации доступа к данным. token_r — это повторная lock, поэтому она полезна для синхронизации доступа к structure данных, которыми можно манипулировать рекурсивно.

  **Результат:** новый реентерабельный pointer mutex или NULL в случае ошибки

  **Форма вызова [`xmlNewRMutex`](../../docs/core_catalog/bindings/document.lm2#L114568):**

  ```lm2
  document.xml\libxml2\xmlNewRMutex()
  ```

  **Реализация C:** [threads.c:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fthreads.c&lang=ru#line-184)

  Источник: [threads.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fthreads.c&lang=ru#line-175) · [threads.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fthreads.h&lang=ru#line-44) · [LMX adapter: document.lm2:114560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-114560)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_95f615d08066fd90).

  <a id="reading-method-capi_95f615d08066fd90"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlNewStringInputStream`](../../docs/core_catalog/bindings/document.lm2#L111330)

  input stream.

  **Результат:** новый input stream

  **Форма вызова [`xmlNewStringInputStream`](../../docs/core_catalog/bindings/document.lm2#L111330):**

  ```lm2
  document.xml\libxml2\xmlNewStringInputStream(input_ctxt input_buffer)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Создайте новый input stream на основе buffer memory.

  устарел: используйте #xmlNewInputFromString.

  </details>

  **Реализация C:** [parserInternals.c:2265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-2265)

  Источник: [parserInternals.c:2255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-2255) · [parserInternals.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FparserInternals.h&lang=ru#line-294) · [LMX adapter: document.lm2:111321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-111321)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_d09217854fd86464).

  <a id="reading-method-capi_d09217854fd86464"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlPedanticParserDefault`](../../docs/core_catalog/bindings/document.lm2#L105805)

  Установите и верните предыдущее значение для включения педантичных предупреждений.

  **Результат:** последнее значение 0 для отсутствия замены, 1 для замены.

  **Форма вызова [`xmlPedanticParserDefault`](../../docs/core_catalog/bindings/document.lm2#L105805):**

  ```lm2
  document.xml\libxml2\xmlPedanticParserDefault(input_val)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарело: используйте современные параметры API с XML_PARSE_PEDANTIC.

  </details>

  **Реализация C:** [parserInternals.c:3683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-3683)

  Источник: [parserInternals.c:3673](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-3673) · [parser.h:1422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=ru#line-1422) · [LMX adapter: document.lm2:105793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105793)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_9cf527b7bee86fd6).

  <a id="reading-method-capi_9cf527b7bee86fd6"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlRMutexLock`](../../docs/core_catalog/bindings/document.lm2#L117098)

  #xmlRMutexLock используется для lock libxml2 token_r.

  **Форма вызова [`xmlRMutexLock`](../../docs/core_catalog/bindings/document.lm2#L117098):**

  ```lm2
  document.xml\libxml2\xmlRMutexLock(input_tok)
  ```

  **Реализация C:** [threads.c:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fthreads.c&lang=ru#line-233)

  Источник: [threads.c:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fthreads.c&lang=ru#line-227) · [threads.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fthreads.h&lang=ru#line-46) · [LMX adapter: document.lm2:117087](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-117087)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_ef2b5f08ed853ab0).

  <a id="reading-method-capi_ef2b5f08ed853ab0"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlRMutexUnlock`](../../docs/core_catalog/bindings/document.lm2#L117103)

  **Форма вызова [`xmlRMutexUnlock`](../../docs/core_catalog/bindings/document.lm2#L117103):**

  ```lm2
  document.xml\libxml2\xmlRMutexUnlock(input_tok)
  ```

  **Реализация C:** [threads.c:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fthreads.c&lang=ru#line-265)

  Источник: [threads.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fthreads.h&lang=ru#line-48) · [LMX adapter: document.lm2:117087](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-117087)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_4e2146339002990b).

  <a id="reading-method-capi_4e2146339002990b"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlRecoverDoc`](../../docs/core_catalog/bindings/document.lm2#L115016)

  Режим восстановления

  **Результат:** результирующее дерево документов или NULL в случае неудачи

  **Форма вызова [`xmlRecoverDoc`](../../docs/core_catalog/bindings/document.lm2#L115016):**

  ```lm2
  document.xml\libxml2\xmlRecoverDoc(input_cur)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Разберите документ XML в memory и постройте дерево.
  В случае, если документ имеет некорректный формат, в любом случае предпринимается попытка построить дерево.

  Эта function использует устаревшие глобальные переменные для установки параметров синтаксического анализатора, которые по умолчанию равны XML_PARSE_NODICT | XML_PARSE_RECOVER..

  устарел: используйте #xmlReadDoc с XML_PARSE_RECOVER.

  </details>

  **Реализация C:** [parser.c:12596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-12596)

  Источник: [parser.c:12581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-12581) · [parser.h:1450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=ru#line-1450) · [LMX adapter: document.lm2:115009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-115009)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_632eac82877d0a2a).

  <a id="reading-method-capi_632eac82877d0a2a"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlRecoverFile`](../../docs/core_catalog/bindings/document.lm2#L105520)

  Разберите файл XML и постройте дерево. Автоматическая поддержка сжатых документов ZLIB/Compress предоставляется по умолчанию, если они обнаружены во время компиляции. В случае, если документ некорректно сформирован, он все равно пытается построить дерево.

  **Результат:** результирующее дерево документов или NULL в случае неудачи

  **Форма вызова [`xmlRecoverFile`](../../docs/core_catalog/bindings/document.lm2#L105520):**

  ```lm2
  document.xml\libxml2\xmlRecoverFile(input_filename)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function использует устаревшие глобальные переменные для установки параметров синтаксического анализатора, которые по умолчанию равны XML_PARSE_NODICT | XML_PARSE_RECOVER..

  устарел: используйте #xmlReadFile с XML_PARSE_RECOVER.

  </details>

  **Реализация C:** [parser.c:12635](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-12635)

  Источник: [parser.c:12619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-12619) · [parser.h:1462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=ru#line-1462) · [LMX adapter: document.lm2:105497](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105497)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_00f00a466db71651).

  <a id="reading-method-capi_00f00a466db71651"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlRecoverMemory`](../../docs/core_catalog/bindings/document.lm2#L106032)

  Разберите блок memory XML и постройте дерево. В случае, если документ имеет некорректный формат, в любом случае предпринимается попытка построить дерево.

  **Результат:** результирующее дерево документа или NULL в случае ошибки

  **Форма вызова [`xmlRecoverMemory`](../../docs/core_catalog/bindings/document.lm2#L106032):**

  ```lm2
  document.xml\libxml2\xmlRecoverMemory(input_buffer input_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function использует устаревшие глобальные переменные для установки параметров синтаксического анализатора, которые по умолчанию равны XML_PARSE_NODICT | XML_PARSE_RECOVER..

  устарел: используйте #xmlReadMemory с XML_PARSE_RECOVER.

  </details>

  **Реализация C:** [parser.c:12872](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-12872)

  Источник: [parser.c:12857](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-12857) · [parser.h:1458](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=ru#line-1458) · [LMX adapter: document.lm2:106022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-106022)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_4b162ca49abbb20e).

  <a id="reading-method-capi_4b162ca49abbb20e"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlRelaxParserSetFlag`](../../docs/core_catalog/bindings/document.lm2#L112166)

  Полуприватная function, используемая для передачи информации в context синтаксического анализатора, который представляет собой комбинацию xmlRelaxNGParserFlag.

  **Результат:** 0 в случае успеха и -1 в случае ошибки.

  **Форма вызова [`xmlRelaxParserSetFlag`](../../docs/core_catalog/bindings/document.lm2#L112166):**

  ```lm2
  document.xml\libxml2\xmlRelaxParserSetFlag(input_ctxt input_flag)
  ```

  **Реализация C:** [relaxng.c:1328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Frelaxng.c&lang=ru#line-1328)

  Источник: [relaxng.c:1319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Frelaxng.c&lang=ru#line-1319) · [relaxng.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Frelaxng.h&lang=ru#line-136) · [LMX adapter: document.lm2:112156](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-112156)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_67f025d4bf08c1c7).

  <a id="reading-method-capi_67f025d4bf08c1c7"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlRelaxParserSetIncLImit`](../../docs/core_catalog/bindings/document.lm2#L112180)

  Полуприватная function, используемая для установки ограничения рекурсии включения в context синтаксического анализатора. Установите значение 0, чтобы использовать значение по умолчанию.

  **Результат:** 0 в случае успеха и -1 в случае ошибки.

  **Форма вызова [`xmlRelaxParserSetIncLImit`](../../docs/core_catalog/bindings/document.lm2#L112180):**

  ```lm2
  document.xml\libxml2\xmlRelaxParserSetIncLImit(input_ctxt input_limit)
  ```

  **Реализация C:** [relaxng.c:1352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Frelaxng.c&lang=ru#line-1352)

  Источник: [relaxng.c:1343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Frelaxng.c&lang=ru#line-1343) · [relaxng.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Frelaxng.h&lang=ru#line-140) · [LMX adapter: document.lm2:112170](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-112170)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_33ef8fdb03454863).

  <a id="reading-method-capi_33ef8fdb03454863"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlSetupParserForBuffer`](../../docs/core_catalog/bindings/document.lm2#L111346)

  Настройте context синтаксического анализатора для анализа нового buffer; Удаляет любое предыдущее содержимое из context синтаксического анализатора. parameter buffer не должен быть NULL, но parameter имени файла может быть

  **Форма вызова [`xmlSetupParserForBuffer`](../../docs/core_catalog/bindings/document.lm2#L111346):**

  ```lm2
  document.xml\libxml2\xmlSetupParserForBuffer(input_ctxt input_buffer input_filename)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарело: не использовать.

  </details>

  **Реализация C:** [parser.c:12652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-12652)

  Источник: [parser.c:12640](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-12640) · [parser.h:1607](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=ru#line-1607) · [LMX adapter: document.lm2:111335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-111335)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_4898bab4ef050ac4).

  <a id="reading-method-capi_4898bab4ef050ac4"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlSplitQName`](../../docs/core_catalog/bindings/document.lm2#L111467)

  namespace.

  **Результат:** локальная часть и префикс обновляются, чтобы получить префикс, если таковой имеется.

  **Форма вызова [`xmlSplitQName`](../../docs/core_catalog/bindings/document.lm2#L111467):**

  ```lm2
  document.xml\libxml2\xmlSplitQName(input_ctxt input_name input_prefix)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Анализ string полного имени UTF8, закодированной XML

  устарело: не использовать.

  </details>

  **Реализация C:** [parser.c:2940](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-2940)

  Источник: [parser.c:2927](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-2927) · [parserInternals.h:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FparserInternals.h&lang=ru#line-324) · [LMX adapter: document.lm2:111456](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-111456)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_8cf0e59fb9025e1b).

  <a id="reading-method-capi_8cf0e59fb9025e1b"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlStopParser`](../../docs/core_catalog/bindings/document.lm2#L116964)

  Блокирует дальнейшую обработку parser

  **Форма вызова [`xmlStopParser`](../../docs/core_catalog/bindings/document.lm2#L116964):**

  ```lm2
  document.xml\libxml2\xmlStopParser(input_ctxt)
  ```

  **Реализация C:** [parser.c:11428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-11428)

  Источник: [parser.c:11422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=ru#line-11422) · [parser.h:1419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=ru#line-1419) · [LMX adapter: document.lm2:116934](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-116934)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_0e8c5be95fbc6b98).

  <a id="reading-method-capi_0e8c5be95fbc6b98"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlSwitchEncoding`](../../docs/core_catalog/bindings/document.lm2#L111865)

  Используйте кодировку, указанную в перечислении, для декодирования входных данных. Это переопределяет кодировку, указанную в объявлении XML.

  **Результат:** 0 в случае успеха, -1 в противном случае.

  **Форма вызова [`xmlSwitchEncoding`](../../docs/core_catalog/bindings/document.lm2#L111865):**

  ```lm2
  document.xml\libxml2\xmlSwitchEncoding(input_ctxt input_enc)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эту function также можно использовать для переопределения кодировки фрагментов, передаваемых в #xmlParseChunk.

  </details>

  **Реализация C:** [parserInternals.c:1262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-1262)

  Источник: [parserInternals.c:1250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-1250) · [parserInternals.h:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FparserInternals.h&lang=ru#line-280) · [LMX adapter: document.lm2:111856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-111856)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_f1bf4fbe0fabbcf1).

  <a id="reading-method-capi_f1bf4fbe0fabbcf1"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlSwitchEncodingName`](../../docs/core_catalog/bindings/document.lm2#L111078)

  Используйте указанную кодировку для декодирования входных данных. Это переопределяет кодировку, указанную в объявлении XML.

  **Результат:** 0 в случае успеха, -1 в противном случае.

  **Форма вызова [`xmlSwitchEncodingName`](../../docs/core_catalog/bindings/document.lm2#L111078):**

  ```lm2
  document.xml\libxml2\xmlSwitchEncodingName(input_ctxt input_encoding)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эту function также можно использовать для переопределения кодировки фрагментов, передаваемых в #xmlParseChunk.

  с: 2.13.0

  </details>

  **Реализация C:** [parserInternals.c:1335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-1335)

  Источник: [parserInternals.c:1321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-1321) · [parserInternals.h:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FparserInternals.h&lang=ru#line-283) · [LMX adapter: document.lm2:111069](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-111069)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_2a113b931bab5b3e).

  <a id="reading-method-capi_2a113b931bab5b3e"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlSwitchInputEncoding`](../../docs/core_catalog/bindings/document.lm2#L111793)

  Используйте обработчик кодирования для декодирования входных данных.

  **Результат:** 0 в случае успеха, -1 в противном случае.

  **Форма вызова [`xmlSwitchInputEncoding`](../../docs/core_catalog/bindings/document.lm2#L111793):**

  ```lm2
  document.xml\libxml2\xmlSwitchInputEncoding(input_ctxt input_input input_handler)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  </details>

  **Реализация C:** [parserInternals.c:1451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-1451)

  Источник: [parserInternals.c:1440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-1440) · [parserInternals.h:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FparserInternals.h&lang=ru#line-290) · [LMX adapter: document.lm2:111782](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-111782)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_27b3b1a426557c90).

  <a id="reading-method-capi_27b3b1a426557c90"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlSwitchToEncoding`](../../docs/core_catalog/bindings/document.lm2#L111621)

  Используйте обработчик кодирования для декодирования входных данных.

  **Результат:** 0 в случае успеха, -1 в противном случае.

  **Форма вызова [`xmlSwitchToEncoding`](../../docs/core_catalog/bindings/document.lm2#L111621):**

  ```lm2
  document.xml\libxml2\xmlSwitchToEncoding(input_ctxt input_handler)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эту function можно использовать для принудительного кодирования фрагментов, передаваемых в #xmlParseChunk.

  </details>

  **Реализация C:** [parserInternals.c:1474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-1474)

  Источник: [parserInternals.c:1463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-1463) · [parserInternals.h:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FparserInternals.h&lang=ru#line-286) · [LMX adapter: document.lm2:111612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-111612)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_59c955ebd940bd6a).

  <a id="reading-method-capi_59c955ebd940bd6a"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlThrDefGetWarningsDefaultValue`](../../docs/core_catalog/bindings/document.lm2#L105731)

  Установите значение по умолчанию для каждого thread.

  **Результат:** старое значение

  **Форма вызова [`xmlThrDefGetWarningsDefaultValue`](../../docs/core_catalog/bindings/document.lm2#L105731):**

  ```lm2
  document.xml\libxml2\xmlThrDefGetWarningsDefaultValue(input_v)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарело: используйте xmlParserOption XML_PARSE_NOWARNING.

  </details>

  **Реализация C:** [globals.c:917](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fglobals.c&lang=ru#line-917)

  Источник: [globals.c:909](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fglobals.c&lang=ru#line-909) · [parser.h:1444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=ru#line-1444) · [LMX adapter: document.lm2:105717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105717)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_455a5058a4b89c65).

  <a id="reading-method-capi_455a5058a4b89c65"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlThrDefKeepBlanksDefaultValue`](../../docs/core_catalog/bindings/document.lm2#L105745)

  Установите значение по умолчанию для каждого thread.

  **Результат:** старое значение

  **Форма вызова [`xmlThrDefKeepBlanksDefaultValue`](../../docs/core_catalog/bindings/document.lm2#L105745):**

  ```lm2
  document.xml\libxml2\xmlThrDefKeepBlanksDefaultValue(input_v)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарело: пробелы сохраняются по умолчанию. Используйте xmlParserOption
  XML_PARSE_NOBLANKS , чтобы удалить пробелы.

  </details>

  **Реализация C:** [globals.c:989](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fglobals.c&lang=ru#line-989)

  Источник: [globals.c:980](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fglobals.c&lang=ru#line-980) · [parser.h:1432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=ru#line-1432) · [LMX adapter: document.lm2:105717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105717)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_dc2e9659e030a648).

  <a id="reading-method-capi_dc2e9659e030a648"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlThrDefLineNumbersDefaultValue`](../../docs/core_catalog/bindings/document.lm2#L105750)

  **Форма вызова [`xmlThrDefLineNumbersDefaultValue`](../../docs/core_catalog/bindings/document.lm2#L105750):**

  ```lm2
  document.xml\libxml2\xmlThrDefLineNumbersDefaultValue(input_v)
  ```

  **Реализация C:** [globals.c:1006](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fglobals.c&lang=ru#line-1006)

  Источник: [parser.h:1438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=ru#line-1438) · [LMX adapter: document.lm2:105717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105717)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_27a21dd02a1d7452).

  <a id="reading-method-capi_27a21dd02a1d7452"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlThrDefPedanticParserDefaultValue`](../../docs/core_catalog/bindings/document.lm2#L105764)

  Установите значение по умолчанию для каждого thread.

  **Результат:** старое значение

  **Форма вызова [`xmlThrDefPedanticParserDefaultValue`](../../docs/core_catalog/bindings/document.lm2#L105764):**

  ```lm2
  document.xml\libxml2\xmlThrDefPedanticParserDefaultValue(input_v)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарело: используйте xmlParserOption XML_PARSE_PEDANTIC.

  </details>

  **Реализация C:** [globals.c:1035](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fglobals.c&lang=ru#line-1035)

  Источник: [globals.c:1027](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fglobals.c&lang=ru#line-1027) · [parser.h:1435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=ru#line-1435) · [LMX adapter: document.lm2:105717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105717)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_cefbfbbfe618fab1).

  <a id="reading-method-capi_cefbfbbfe618fab1"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlUnlockLibrary`](../../docs/core_catalog/bindings/document.lm2#L114656)

  #xmlUnlockLibrary используется для снятия повторной lock библиотеки libxml2.

  **Форма вызова [`xmlUnlockLibrary`](../../docs/core_catalog/bindings/document.lm2#L114656):**

  ```lm2
  document.xml\libxml2\xmlUnlockLibrary()
  ```

  **Реализация C:** [threads.c:304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fthreads.c&lang=ru#line-304)

  Источник: [threads.c:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fthreads.c&lang=ru#line-299) · [threads.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fthreads.h&lang=ru#line-61) · [LMX adapter: document.lm2:114591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-114591)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_d9a9b4bf6cb93e5b).

  <a id="reading-method-capi_d9a9b4bf6cb93e5b"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

[Все группы операторов](../operators.ru.md) · [Документы XML](document-xml.ru.md)
