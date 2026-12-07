# Разбор XML и SAX

Разбор XML и SAX — библиотеки Apache APR-util и libxml2.

[Все группы операторов](../operators.ru.md) · [Документы XML](document-xml.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\xml`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L96098) | Дополнительные службы APR: кодирование, контейнеры, XML и доступ к данным. |
| libxml2 | [Справка](../../docs/core_catalog/bindings/scientific_formats_libxml2.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L96313) | Разбор, создание и изменение XML, поиск XPath и проверка документов. |

<a id="purpose-parsing"></a>
## Разбор XML и SAX

XML можно разобрать из файла, памяти или потока. Контекст хранит состояние разбора; push-вариант принимает порции, SAX сообщает события, а tree-вариант возвращает документ.

### Создание и настройка парсера

| Аргументы | Назначение и использование |
| --- | --- |
| `ctxt`, `parser`, `ctx`, `cur`, `vctxt`, `node` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `enc`, `options`, `size`, `len`, `encoding`, `filename`, `URL`, `fd` | Файл/URI, дескриптор или порция исходных байтов с длиной. Encoding задаёт кодировку, options — режим разбора; terminate завершает push-поток. |
| `sax`, `ioread`, `ioclose`, `ioctx`, `user_data`, `userData`, `handler` | SAX и I/O-обработчики с пользовательским состоянием. Err/warn/serror получают диагностику; ioread/ioclose обслуживают открытый источник. |

- [`document\xml\xml_parser_convert_doc`](../../docs/core_catalog/bindings/document.lm2#L96194)

  Преобразовать разобранное дерево в EBCDIC

  **Результат:** Любые ошибки, обнаруженные при конвертации.

  **Форма вызова:**

  ```lm2
  document\xml\apr_util\xml_parser_convert_doc(p := input_p; pdoc := input_pdoc; convset := input_convset)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_xml.h:342](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xml.h#L342) · [apr_xml.h:349](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xml.h#L349)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_b6e55c2f95b75803).

- [`document\xml\xml_parser_create`](../../docs/core_catalog/bindings/document.lm2#L96286)

  Создайте parser XML.

  **Результат:** Новый parser.

  **Форма вызова:**

  ```lm2
  document\xml\apr_util\xml_parser_create(pool := input_pool)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_xml.h:210](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xml.h#L210) · [apr_xml.h:215](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xml.h#L215)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_3692513054f2805c).

- [`document\xml\xml_parser_done`](../../docs/core_catalog/bindings/document.lm2#L96274)

  Завершите анализ и верните результат. Используйте apr_xml_parser_geterror(), чтобы получить дополнительную информацию об ошибках.

  **Результат:** Любые ошибки, обнаруженные на заключительном этапе синтаксического анализа.

  **Форма вызова:**

  ```lm2
  document\xml\apr_util\xml_parser_done(parser := input_parser; pdoc := input_pdoc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_xml.h:246](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xml.h#L246) · [apr_xml.h:254](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xml.h#L254)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_3281e187ff1818ce).

- [`document\xml\xml_parser_feed`](../../docs/core_catalog/bindings/document.lm2#L96243)

  Подайте входные данные в анализатор. Используйте apr_xml_parser_geterror(), чтобы получить дополнительную информацию об ошибках.

  **Результат:** Любые ошибки, обнаруженные при разборе.

  **Форма вызова:**

  ```lm2
  document\xml\apr_util\xml_parser_feed(parser := input_parser; data := input_data; len := input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_xml.h:234](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xml.h#L234) · [apr_xml.h:242](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xml.h#L242)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_df4075d3db8503a9).

- [`document\xml\xml_parser_geterror`](../../docs/core_catalog/bindings/document.lm2#L96259)

  Получите дополнительную информацию об ошибке от анализатора.

  **Результат:** buffer ошибок

  **Форма вызова:**

  ```lm2
  document\xml\apr_util\xml_parser_geterror(parser := input_parser; errbuf := input_errbuf; errbufsize := input_errbufsize)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_xml.h:257](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xml.h#L257) · [apr_xml.h:264](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xml.h#L264)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_d2bcfb720127f5a8).

- [`document\xml\xmlAllocParserInputBuffer`](../../docs/core_catalog/bindings/document.lm2#L97336)

  Создайте буферизованный вход синтаксического анализа для прогрессивного анализа.

  **Результат:** новый вход parser или NULL

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlAllocParserInputBuffer(enc := input_enc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [xmlIO.c:1311](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlIO.c#L1311) · [xmlIO.h:198](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlIO.h#L198)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_f74831ceff5d13b9).

- [`document\xml\xmlClearParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L107866)

  То же, что #xmlCtxtReset

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlClearParserCtxt(ctxt := input_ctxt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parserInternals.c:3491](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parserInternals.c#L3491) · [parser.h:1601](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1601)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_5fd554e0ee4b5d25).

- [`document\xml\xmlCreateDocParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L96742)

  Создает context синтаксического анализатора для документа XML, находящегося в memory.

  **Результат:** новый context parser или NULL

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlCreateDocParserCtxt(cur := input_cur)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parser.c:12927](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L12927) · [parser.h:1612](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1612)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_f500708203c9a31f).

- [`document\xml\xmlCreateFileParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L96478)

  context parser.

  **Результат:** новый context parser или NULL

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlCreateFileParserCtxt(filename := input_filename)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parser.c:12487](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L12487) · [parserInternals.h:261](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L261)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_5717018a264b2a07).

- [`document\xml\xmlCreateIOParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L104484)

  Специальный режим ввода-вывода.

  **Результат:** новый context parser или NULL

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlCreateIOParserCtxt(sax := input_sax; user_data := input_user_data; ioread := input_ioread; ioclose := input_ioclose; ioctx := input_ioctx; enc := input_enc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parser.c:11448](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L11448) · [parser.h:1631](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1631)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_6d4c7b864966de0d).

- [`document\xml\xmlCreateMemoryParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L97974)

  Создайте context синтаксического анализатора для документа XML, находящегося в memory. input buffer не должен содержать null terminator.

  **Результат:** новый context parser или NULL

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlCreateMemoryParserCtxt(buffer := input_buffer; size := input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parser.c:12728](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L12728) · [parserInternals.h:270](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L270)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_18acc4dbce286e2c).

- [`document\xml\xmlCreatePushParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L104427)

  Интерфейсы для режима Push.

  **Результат:** новый context синтаксического анализатора или NULL, если memory allocation не удалось.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlCreatePushParserCtxt(sax := input_sax; user_data := input_user_data; chunk := input_chunk; size := input_size; filename := input_filename)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parser.c:11373](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L11373) · [parser.h:1615](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1615)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_2f7ab8f62b26e00b).

- [`document\xml\xmlCreateURLParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L98012)

  Создайте context синтаксического анализатора для файла или содержимого URL. Автоматическая поддержка сжатого документа ZLIB/Compress предоставляется по умолчанию, если он обнаружен во время компиляции, а также для доступа к файлу.

  **Результат:** новый context parser или NULL

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlCreateURLParserCtxt(filename := input_filename; options := input_options)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parser.c:12450](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L12450) · [parserInternals.h:267](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L267)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_e910b7cc7d4b750d).

- [`document\xml\xmlCtxtErrMemory`](../../docs/core_catalog/bindings/document.lm2#L108243)

  Обработка ошибки нехватки memory.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlCtxtErrMemory(ctxt := input_ctxt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parserInternals.c:171](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parserInternals.c#L171) · [parserInternals.h:278](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L278)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_613c6a6a63da9c12).

- [`document\xml\xmlCtxtGetDict`](../../docs/core_catalog/bindings/document.lm2#L108174)

  **Результат:** словарь.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlCtxtGetDict(ctxt := input_ctxt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parserInternals.c:3130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parserInternals.c#L3130) · [parser.h:1917](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1917)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_a50758b8e0351774).

- [`document\xml\xmlCtxtGetDocTypeDecl`](../../docs/core_catalog/bindings/document.lm2#L103323)

  Возвращает данные из объявления типа документа.

  **Результат:** 0 в случае успеха, -1, если argument недействителен.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlCtxtGetDocTypeDecl(ctxt := input_ctxt; name := input_name; systemId := input_systemId; publicId := input_publicId)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parserInternals.c:3347](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parserInternals.c#L3347) · [parser.h:1951](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1951)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_fefb846e6ac5eb68).

- [`document\xml\xmlCtxtGetDocument`](../../docs/core_catalog/bindings/document.lm2#L108185)

  **Результат:** разбираемый документ или NULL, если при разборе произошла фатальная ошибка. Документ должен быть освобожден вызывающим абонентом. Сбрасывает документ context на NULL.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlCtxtGetDocument(ctxt := input_ctxt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parserInternals.c:3200](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parserInternals.c#L3200) · [parser.h:1927](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1927)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_849f32c875a09f7d).

- [`document\xml\xmlCtxtGetInputPosition`](../../docs/core_catalog/bindings/document.lm2#L103647)

  Вернуть позицию ввода.

  **Результат:** 0 в случае успеха, -1, если argument недействительны.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlCtxtGetInputPosition(ctxt := input_ctxt; inputIndex := input_inputIndex; filname := input_filname; line := input_line; col := input_col; bytePos := input_bytePos)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parserInternals.c:3378](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parserInternals.c#L3378) · [parser.h:1956](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1956)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_0d685ed4337277c6).

- [`document\xml\xmlCtxtGetInputWindow`](../../docs/core_catalog/bindings/document.lm2#L103605)

  Окно возврата во входные данные.

  **Результат:** 0 в случае успеха, -1, если argument недействительны.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlCtxtGetInputWindow(ctxt := input_ctxt; inputIndex := input_inputIndex; startOut := input_startOut; sizeInOut := input_sizeInOut; offsetOut := input_offsetOut)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parserInternals.c:3438](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parserInternals.c#L3438) · [parser.h:1963](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1963)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_9ee50c18225d53ca).

- [`document\xml\xmlCtxtGetLastError`](../../docs/core_catalog/bindings/document.lm2#L106738)

  Получите последнюю возникшую ошибку.

  **Результат:** NULL, если ошибки не произошло, или pointer на ошибку.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlCtxtGetLastError(ctx := input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parserInternals.c:129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parserInternals.c#L129) · [xmlerror.h:1053](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlerror.h#L1053)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_08f3d75c26c62daf).

- [`document\xml\xmlCtxtGetNode`](../../docs/core_catalog/bindings/document.lm2#L108196)

  Возвращает текущий анализируемый узел.

  **Результат:** текущий узел.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlCtxtGetNode(ctxt := input_ctxt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parserInternals.c:3322](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parserInternals.c#L3322) · [parser.h:1949](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1949)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_2da1c0dc9e8f2a55).

- [`document\xml\xmlCtxtGetOptions`](../../docs/core_catalog/bindings/document.lm2#L108101)

  Получите текущие параметры context parser.

  **Результат:** текущие параметры, установленные в context анализатора, или -1, если ctxt равен NULL.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlCtxtGetOptions(ctxt := input_ctxt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parser.c:13262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L13262) · [parser.h:1899](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1899)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_bb6926f8f8195823).

- [`document\xml\xmlCtxtGetPrivate`](../../docs/core_catalog/bindings/document.lm2#L108157)

  **Результат:** данные частного приложения.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlCtxtGetPrivate(ctxt := input_ctxt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parserInternals.c:3070](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parserInternals.c#L3070) · [parser.h:1907](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1907)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_2ab977c8c52a6600).

- [`document\xml\xmlCtxtGetSaxHandler`](../../docs/core_catalog/bindings/document.lm2#L108224)

  **Результат:** структура обработчика SAX. Это не копия и ее нельзя освобождать. Обработчики можно обновлять.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlCtxtGetSaxHandler(ctxt := input_ctxt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parserInternals.c:3165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parserInternals.c#L3165) · [parser.h:1922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1922)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_d47272a6d8696ef9).

- [`document\xml\xmlCtxtGetStandalone`](../../docs/core_catalog/bindings/document.lm2#L108107)

  **Результат:** значение из декларации отдельного документа.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlCtxtGetStandalone(ctxt := input_ctxt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parser.c:10349](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L10349) · [parser.h:1943](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1943)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_c376118e016a0b58).

- [`document\xml\xmlCtxtGetStatus`](../../docs/core_catalog/bindings/document.lm2#L108090)

  Получите правильность формирования и статус проверки после анализа. Также сообщает о катастрофических ошибках, не связанных с синтаксическим анализом, таких как нехватка memory, ошибки ввода-вывода или другие ошибки.

  **Результат:** bitmask flag XML_STATUS_*, объединенных ИЛИ.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlCtxtGetStatus(ctxt := input_ctxt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parserInternals.c:438](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parserInternals.c#L438) · [parser.h:1945](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1945)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_c580973a04794514).

- [`document\xml\xmlCtxtGetUserData`](../../docs/core_catalog/bindings/document.lm2#L108164)

  Возврат пользовательских данных.

  **Результат:** данные пользователя.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlCtxtGetUserData(ctxt := input_ctxt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parserInternals.c:3303](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parserInternals.c#L3303) · [parser.h:1947](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1947)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_bfbb3bc77b52ed2b).

- [`document\xml\xmlCtxtGetVersion`](../../docs/core_catalog/bindings/document.lm2#L108078)

  **Результат:** версия из декларации XML.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlCtxtGetVersion(ctxt := input_ctxt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parser.c:10335](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L10335) · [parser.h:1939](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1939)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_52e247a5ea71ae38).

- [`document\xml\xmlCtxtIsHtml`](../../docs/core_catalog/bindings/document.lm2#L108113)

  **Результат:** 1, если это context parser HTML, в противном случае 0.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlCtxtIsHtml(ctxt := input_ctxt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parserInternals.c:3230](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parserInternals.c#L3230) · [parser.h:1929](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1929)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_4c934f4a13dcf4d2).

- [`document\xml\xmlCtxtIsInSubset`](../../docs/core_catalog/bindings/document.lm2#L108120)

  Проверьте, анализируется ли подмножество DTD.

  **Результат:** статус подмножества

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlCtxtIsInSubset(ctxt := input_ctxt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parserInternals.c:3263](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parserInternals.c#L3263) · [parser.h:1933](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1933)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_3b448f701754bb5d).

- [`document\xml\xmlCtxtIsStopped`](../../docs/core_catalog/bindings/document.lm2#L108127)

  Проверьте, остановлен ли parser.

  **Результат:** 1, если parser остановлен, 0 в противном случае.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlCtxtIsStopped(ctxt := input_ctxt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parserInternals.c:3244](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parserInternals.c#L3244) · [parser.h:1931](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1931)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_f5a4af22306ed91c).

- [`document\xml\xmlCtxtParseContent`](../../docs/core_catalog/bindings/document.lm2#L103873)

  Разберите хорошо сбалансированный фрагмент XML, соответствующий произведению 'content'.

  **Результат:** список узлов или NULL в случае ошибки.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlCtxtParseContent(ctxt := input_ctxt; input := input_input; node := input_node; hasTextDecl := input_hasTextDecl)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parser.c:12026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L12026) · [parser.h:2014](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L2014)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_53d5997329a80b54).

- [`document\xml\xmlCtxtParseDocument`](../../docs/core_catalog/bindings/document.lm2#L103794)

  Разберите документ XML и верните результирующее дерево документа. Становится владельцем входного object.

  **Результат:** результирующее дерево документов или NULL

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlCtxtParseDocument(ctxt := input_ctxt; input := input_input)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parser.c:13352](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L13352) · [parser.h:2011](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L2011)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_9d221095454d3ac0).

- [`document\xml\xmlCtxtPopInput`](../../docs/core_catalog/bindings/document.lm2#L108207)

  Извлекает верхний ввод parser из входного stack

  **Результат:** ввод только что удален

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlCtxtPopInput(ctxt := input_ctxt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parser.c:1989](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L1989) · [parserInternals.h:308](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L308)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_0cfcf022a81ed8e2).

- [`document\xml\xmlCtxtPushInput`](../../docs/core_catalog/bindings/document.lm2#L103781)

  Помещает новый ввод parser поверх входного stack.

  **Результат:** -1 в случае ошибки, index в stack в противном случае

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlCtxtPushInput(ctxt := input_ctxt; input := input_input)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parser.c:1920](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L1920) · [parserInternals.h:305](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L305)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_1723f9dc7448adf7).

- [`document\xml\xmlCtxtReadDoc`](../../docs/core_catalog/bindings/document.lm2#L103258)

  Разберите документ XML в memory и постройте дерево.

  **Результат:** Полученное дерево документа.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlCtxtReadDoc(ctxt := input_ctxt; cur := input_cur; URL := input_URL; encoding := input_encoding; options := input_options)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parser.c:13588](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L13588) · [parser.h:2019](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L2019)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_2ebaad8662ce443c).

- [`document\xml\xmlCtxtReadFd`](../../docs/core_catalog/bindings/document.lm2#L103625)

  Разберите документ XML по file descriptor и постройте дерево.

  **Результат:** Полученное дерево документа.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlCtxtReadFd(ctxt := input_ctxt; fd := input_fd; URL := input_URL; encoding := input_encoding; options := input_options)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parser.c:13685](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L13685) · [parser.h:2037](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L2037)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_478082334d440701).

- [`document\xml\xmlCtxtReadFile`](../../docs/core_catalog/bindings/document.lm2#L103305)

  Анализируйте файл XML из файловой системы или глобального loader ресурсов, определяемого пользователем.

  **Результат:** Полученное дерево документа.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlCtxtReadFile(ctxt := input_ctxt; filename := input_filename; encoding := input_encoding; options := input_options)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parser.c:13621](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L13621) · [parser.h:2025](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L2025)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_49cbd5f98bbe2dfc).

- [`document\xml\xmlCtxtReadIO`](../../docs/core_catalog/bindings/document.lm2#L103489)

  Разберите документ XML на основе function ввода-вывода, исходного кода и постройте дерево. При этом повторно используется существующий context parser `ctxt`.

  **Результат:** Полученное дерево документа.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlCtxtReadIO(ctxt := input_ctxt; ioread := input_ioread; ioclose := input_ioclose; ioctx := input_ioctx; URL := input_URL; encoding := input_encoding; options := input_options)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parser.c:13720](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L13720) · [parser.h:2043](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L2043)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_7464a7b7edbdd858).

- [`document\xml\xmlCtxtReadMemory`](../../docs/core_catalog/bindings/document.lm2#L103201)

  Разобрать XML-документ из memory и построить дерево. input buffer не должен содержать null terminator.

  **Результат:** Полученное дерево документа.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlCtxtReadMemory(ctxt := input_ctxt; buffer := input_buffer; size := input_size; URL := input_URL; encoding := input_encoding; options := input_options)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parser.c:13650](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L13650) · [parser.h:2030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L2030)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_c7aab4296c07f3be).

- [`document\xml\xmlCtxtReset`](../../docs/core_catalog/bindings/document.lm2#L108249)

  Сбросить context parser

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlCtxtReset(ctxt := input_ctxt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parser.c:13029](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L13029) · [parser.h:1891](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1891)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_06c7e440dd579d4e).

- [`document\xml\xmlCtxtResetLastError`](../../docs/core_catalog/bindings/document.lm2#L106786)

  Сбросить последнюю ошибку синтаксического анализатора до успеха. Это не меняет статуса правильности.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlCtxtResetLastError(ctx := input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parserInternals.c:152](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parserInternals.c#L152) · [xmlerror.h:1055](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlerror.h#L1055)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_54b21f5b25ebb2f9).

- [`document\xml\xmlCtxtResetPush`](../../docs/core_catalog/bindings/document.lm2#L103238)

  Сброс context push-parser

  **Результат:** 0 в случае успеха и 1 в случае ошибки.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlCtxtResetPush(ctxt := input_ctxt; chunk := input_chunk; size := input_size; filename := input_filename; encoding := input_encoding)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parser.c:13131](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L13131) · [parser.h:1893](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1893)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_2d45873fb3b68933).

- [`document\xml\xmlCtxtSetCharEncConvImpl`](../../docs/core_catalog/bindings/document.lm2#L103450)

  Устанавливает специальную реализацию для преобразования между кодировками символов.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlCtxtSetCharEncConvImpl(ctxt := input_ctxt; impl := input_impl; vctxt := input_vctxt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parserInternals.c:1145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parserInternals.c#L1145) · [parser.h:1977](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1977)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_758a2cd4807d45e0).

- [`document\xml\xmlCtxtSetDict`](../../docs/core_catalog/bindings/document.lm2#L103696)

  Установите словарь. Это следует делать только сразу после создания context parser.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlCtxtSetDict(ctxt := input_ctxt; arg2 := input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parserInternals.c:3144](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parserInternals.c#L3144) · [parser.h:1919](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1919)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_bdbb1d41447154f7).

- [`document\xml\xmlCtxtSetErrorHandler`](../../docs/core_catalog/bindings/document.lm2#L103518)

  Зарегистрируйте callback, которая будет вызываться при ошибках и предупреждениях. Если обработчик — NULL, обработчик ошибок будет деактивирован.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlCtxtSetErrorHandler(ctxt := input_ctxt; handler := input_handler; data := input_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parserInternals.c:96](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parserInternals.c#L96) · [parser.h:1969](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1969)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_d68fb219518e15ee).

- [`document\xml\xmlCtxtSetMaxAmplification`](../../docs/core_catalog/bindings/document.lm2#L103992)

  Чтобы защититься от экспоненциального расширения объекта ("billion laughs"), размер сериализованного вывода (примерно) ограничивается размером ввода, умноженным на этот коэффициент. Значение по умолчанию — 5.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlCtxtSetMaxAmplification(ctxt := input_ctxt; maxAmpl := input_maxAmpl)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parser.c:13330](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L13330) · [parser.h:1981](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1981)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_a75e4ad7a07c8844).

- [`document\xml\xmlCtxtSetOptions`](../../docs/core_catalog/bindings/document.lm2#L103577)

  Применяет параметры к context синтаксического анализатора. Неустановленные параметры удаляются.

  **Результат:** 0 в случае успеха, набор неизвестных или нереализованных опций в случае ошибки.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlCtxtSetOptions(ctxt := input_ctxt; options := input_options)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parser.c:13238](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L13238) · [parser.h:1901](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1901)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_6be2e96d14fc783c).

- [`document\xml\xmlCtxtSetPrivate`](../../docs/core_catalog/bindings/document.lm2#L103670)

  Установите данные частного приложения.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlCtxtSetPrivate(ctxt := input_ctxt; priv := input_priv)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parserInternals.c:3084](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parserInternals.c#L3084) · [parser.h:1909](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1909)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_74d277b7a3ca2acd).

- [`document\xml\xmlCtxtSetResourceLoader`](../../docs/core_catalog/bindings/document.lm2#L103503)

  Устанавливает пользовательский callback для загрузки документов, DTD или внешних объектов.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlCtxtSetResourceLoader(ctxt := input_ctxt; loader := input_loader; vctxt := input_vctxt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parserInternals.c:2632](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parserInternals.c#L2632) · [parser.h:1973](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1973)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_175fc8ff2c72e261).

- [`document\xml\xmlCtxtSetSaxHandler`](../../docs/core_catalog/bindings/document.lm2#L103272)

  Установите для структуры обработчика SAX копию `sax`.

  **Результат:** 0 в случае успеха или -1, если argument недопустимы или memory allocation не удалось.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlCtxtSetSaxHandler(ctxt := input_ctxt; sax := input_sax)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parserInternals.c:3180](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parserInternals.c#L3180) · [parser.h:1924](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1924)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_adde7f2dc3248436).

- [`document\xml\xmlCtxtUseOptions`](../../docs/core_catalog/bindings/document.lm2#L103585)

  Применяет параметры к context синтаксического анализатора. Следующие параметры никогда не сбрасываются и могут быть только включены:

  **Результат:** 0 в случае успеха, набор неизвестных или нереализованных опций в случае ошибки.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlCtxtUseOptions(ctxt := input_ctxt; options := input_options)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parser.c:13279](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L13279) · [parser.h:1904](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1904)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_16f0e945c2a0db54).

- [`document\xml\xmlFreeParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L108255)

  Освободите всю memory, используемую context анализатора. Однако проанализированный документ в ctxt->myDoc не освобождается.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlFreeParserCtxt(ctxt := input_ctxt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parserInternals.c:2938](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parserInternals.c#L2938) · [parser.h:1603](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1603)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_5b0080da7067e19d).

- [`document\xml\xmlFreeParserInputBuffer`](../../docs/core_catalog/bindings/document.lm2#L108298)

  Освободите memory, используемую буферизованным вводом анализатора.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlFreeParserInputBuffer(in := input_in)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [xmlIO.c:1405](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlIO.c#L1405) · [xmlIO.h:235](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlIO.h#L235)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_d9f8f8272aa7b02e).

- [`document\xml\xmlInitGlobals`](../../docs/core_catalog/bindings/document.lm2#L106335)

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlInitGlobals()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [globals.c:347](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/globals.c#L347) · [parser.h:1385](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1385)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_f43fea9cd3c6ae31).

- [`document\xml\xmlInitNodeInfoSeq`](../../docs/core_catalog/bindings/document.lm2#L108315)

  Инициализировать (установить в исходное состояние) последовательность информации об узле

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlInitNodeInfoSeq(seq := input_seq)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parserInternals.c:3531](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parserInternals.c#L3531) · [parser.h:1657](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1657)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_dd24c7a025727aa7).

- [`document\xml\xmlInitParser`](../../docs/core_catalog/bindings/document.lm2#L106603)

  Инициализация/Очистка

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlInitParser()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [threads.c:393](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/threads.c#L393) · [parser.h:1376](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1376)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_3beece5f01d404ee).

- [`document\xml\xmlInitParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L108134)

  Инициализировать context parser

  **Результат:** 0 в случае успеха и -1 в случае ошибки.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlInitParserCtxt(ctxt := input_ctxt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parserInternals.c:2922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parserInternals.c#L2922) · [parser.h:1598](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1598)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_c17c453176d76ac7).

- [`document\xml\xmlInitThreads`](../../docs/core_catalog/bindings/document.lm2#L106341)

  API всей библиотеки.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlInitThreads()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [threads.c:309](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/threads.c#L309) · [threads.h:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/threads.h#L52)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_23330fa059ce8c0e).

- [`document\xml\xmlNewParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L106540)

  Работа с context parser.

  **Результат:** xmlParserCtxt или NULL.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlNewParserCtxt()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [parserInternals.c:3025](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parserInternals.c#L3025) · [parser.h:1589](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1589)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_ed3204719edbb5d0).

- [`document\xml\xmlNewSAXParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L98967)

  Выделите и инициализируйте новый context анализатора SAX. Если userData равен NULL, context анализатора будет передан как пользовательские данные.

  **Результат:** xmlParserCtxt или NULL, если memory allocation не удалось.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlNewSAXParserCtxt(sax := input_sax; userData := input_userData)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parserInternals.c:3037](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parserInternals.c#L3037) · [parser.h:1595](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1595)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_a77459f22857fce7).

- [`document\xml\xmlParserInputBufferCreateFd`](../../docs/core_catalog/bindings/document.lm2#L99280)

  Создайте буферизованный вход синтаксического анализатора для прогрессивного анализа входных данных из file descriptor.

  **Результат:** новый вход parser или NULL

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlParserInputBufferCreateFd(fd := input_fd; enc := input_enc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [xmlIO.c:1856](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlIO.c#L1856) · [xmlIO.h:208](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlIO.h#L208)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_7ce094dd649808e5).

- [`document\xml\xmlParserInputBufferCreateFile`](../../docs/core_catalog/bindings/document.lm2#L99860)

  Создайте буферизованный ввод синтаксического анализатора для прогрессивного анализа FILE * буферизованного ввода-вывода C.

  **Результат:** новый вход parser или NULL

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlParserInputBufferCreateFile(file := input_file; enc := input_enc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [xmlIO.c:1736](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlIO.c#L1736) · [xmlIO.h:205](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlIO.h#L205)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_17c3038d03c1ae06).

- [`document\xml\xmlParserInputBufferCreateFilename`](../../docs/core_catalog/bindings/document.lm2#L97932)

  Создание буферизованных входных данных синтаксического анализатора для прогрессивного анализа файла. Автоматическая поддержка сжатых документов ZLIB/Compress предоставляется по умолчанию, если они обнаружены во время компиляции. Выполните проверку кодировки, если enc == XML_CHAR_ENCODING_NONE

  **Результат:** новый вход parser или NULL

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlParserInputBufferCreateFilename(URI := input_URI; enc := input_enc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [xmlIO.c:1579](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlIO.c#L1579) · [xmlIO.h:201](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlIO.h#L201)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_f6e2fb028737d565).

- [`document\xml\xmlParserInputBufferCreateFilenameDefault`](../../docs/core_catalog/bindings/document.lm2#L97412)

  Регистрирует callback для обработки входного файла URI.

  **Результат:** старое значение function регистрации

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlParserInputBufferCreateFilenameDefault(func := input_func)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [xmlIO.c:2165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlIO.c#L2165) · [xmlIO.h:383](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlIO.h#L383)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_029187799f4659ad).

- [`document\xml\xmlParserInputBufferCreateIO`](../../docs/core_catalog/bindings/document.lm2#L99144)

  Создайте буферизованный ввод синтаксического анализатора для прогрессивного анализа ввода от обработчика ввода-вывода.

  **Результат:** новый вход parser или NULL

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlParserInputBufferCreateIO(ioread := input_ioread; ioclose := input_ioclose; ioctx := input_ioctx; enc := input_enc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [xmlIO.c:2098](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlIO.c#L2098) · [xmlIO.h:217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlIO.h#L217)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_255bf2c48dd7641e).

- [`document\xml\xmlParserInputBufferCreateMem`](../../docs/core_catalog/bindings/document.lm2#L98137)

  Создайте input buffer анализатора для анализа из области memory.

  **Результат:** новый вход parser или NULL в случае ошибки.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlParserInputBufferCreateMem(mem := input_mem; size := input_size; enc := input_enc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [xmlIO.c:1977](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlIO.c#L1977) · [xmlIO.h:211](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlIO.h#L211)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_c326af8f7db16ae3).

- [`document\xml\xmlParserInputBufferCreateStatic`](../../docs/core_catalog/bindings/document.lm2#L98146)

  Создайте input buffer анализатора для анализа из области memory.

  **Результат:** новый вход parser или NULL в случае ошибки.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlParserInputBufferCreateStatic(mem := input_mem; size := input_size; enc := input_enc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [xmlIO.c:2004](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlIO.c#L2004) · [xmlIO.h:214](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlIO.h#L214)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_91011754c7adca40).

- [`document\xml\xmlParserInputBufferGrow`](../../docs/core_catalog/bindings/document.lm2#L104021)

  Увеличение содержимого input buffer, старые данные сохраняются. Эта процедура обрабатывает перекодирование I18N во внутренний UTF-8 . Эта процедура используется при работе анализатора в обычном (вытягивающем) режиме.

  **Результат:** количество символов, прочитанных и сохраненных в buffer, или -1 в случае ошибки.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlParserInputBufferGrow(in := input_in; len := input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [xmlIO.c:2277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlIO.c#L2277) · [xmlIO.h:227](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlIO.h#L227)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_8ac8f86d4b9abbfb).

- [`document\xml\xmlParserInputBufferPush`](../../docs/core_catalog/bindings/document.lm2#L104046)

  Поместить содержимое массива во input buffer. Эта процедура обрабатывает перекодирование I18N во внутренний UTF-8 . Это используется при работе анализатора в прогрессивном (push) режиме.

  **Результат:** количество символов, прочитанных и сохраненных в buffer, или -1 в случае ошибки.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlParserInputBufferPush(in := input_in; len := input_len; buf := input_buf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [xmlIO.c:2208](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlIO.c#L2208) · [xmlIO.h:231](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlIO.h#L231)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_773fe6fafe523cc9).

- [`document\xml\xmlParserInputBufferRead`](../../docs/core_catalog/bindings/document.lm2#L104029)

  То же, что #xmlParserInputBufferGrow.

  **Результат:** количество символов, прочитанных и сохраненных в buffer, или -1 в случае ошибки.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlParserInputBufferRead(in := input_in; len := input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [xmlIO.c:2366](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlIO.c#L2366) · [xmlIO.h:223](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlIO.h#L223)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_2a23be77ad9709db).

- [`document\xml\xmlParserInputGrow`](../../docs/core_catalog/bindings/document.lm2#L104073)

  Эта function увеличивает входные данные для анализатора. Он пытается сохранить pointer на input buffer и сохранить уже прочитанные данные.

  **Результат:** прочитанная сумма char или -1 в случае ошибки, 0 указывает конец этой сущности

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlParserInputGrow(in := input_in; len := input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parserInternals.c:698](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parserInternals.c#L698) · [parser.h:1398](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1398)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_d91fccfdbad40026).

- [`document\xml\xmlParserInputRead`](../../docs/core_catalog/bindings/document.lm2#L104059)

  function ввода

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlParserInputRead(in := input_in; len := input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parser.h:1390](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1390) · [parser.h:1395](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1395)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_249ee86a49156b47).

- [`document\xml\xmlParserInputShrink`](../../docs/core_catalog/bindings/document.lm2#L108279)

  Эта function удаляет использованные входные данные для синтаксического анализатора.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlParserInputShrink(in := input_in)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parserInternals.c:771](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parserInternals.c#L771) · [parserInternals.h:539](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L539)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_328781b95db59142).

- [`document\xml\xmlThrDefParserInputBufferCreateFilenameDefault`](../../docs/core_catalog/bindings/document.lm2#L97423)

  Установите значение по умолчанию для каждого thread.

  **Результат:** старое значение

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlThrDefParserInputBufferCreateFilenameDefault(func := input_func)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [globals.c:1107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/globals.c#L1107) · [xmlIO.h:394](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlIO.h#L394)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_48a7c81387b4c0ad).

### Разбор целого источника и порций

| Аргументы | Назначение и использование |
| --- | --- |
| `ctxt`, `doc`, `cur`, `parser` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `URL`, `encoding`, `options`, `size`, `buffer`, `filename`, `fd`, `chunk` | Файл/URI, дескриптор или порция исходных байтов с длиной. Encoding задаёт кодировку, options — режим разбора; terminate завершает push-поток. |
| `sax`, `user_data`, `ioread`, `ioclose`, `ioctx` | SAX и I/O-обработчики с пользовательским состоянием. Err/warn/serror получают диагностику; ioread/ioclose обслуживают открытый источник. |

- [`document\xml\xml_parse_file`](../../docs/core_catalog/bindings/document.lm2#L96227)

  Разобрать файл, создав xml_doc

  **Результат:** Любые ошибки, обнаруженные при разборе.

  **Форма вызова:**

  ```lm2
  document\xml\apr_util\xml_parse_file(p := input_p; parser := input_parser; ppdoc := input_ppdoc; xmlfd := input_xmlfd; buffer_length := input_buffer_length)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_xml.h:217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xml.h#L217) · [apr_xml.h:227](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xml.h#L227)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_36e7bcad6e0d9fe8).

- [`document\xml\xmlParseBalancedChunkMemory`](../../docs/core_catalog/bindings/document.lm2#L101786)

  Разобрать хорошо сбалансированный фрагмент документа XML, вызываемый анализатором. Допустимая последовательность для хорошо сбалансированного фрагмента — это та, которая определяется созданием контента в грамматике XML:

  **Результат:** 0, если чанк хорошо сбалансирован, -1 в случае проблемы с аргументами и error code синтаксического анализатора в противном случае.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlParseBalancedChunkMemory(doc := input_doc; sax := input_sax; user_data := input_user_data; depth := input_depth; string := input_string; lst := input_lst)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parser.c:11996](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L11996) · [parser.h:1551](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1551)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_f8d6ee9c04d019c9).

- [`document\xml\xmlParseBalancedChunkMemoryRecover`](../../docs/core_catalog/bindings/document.lm2#L101835)

  Разобрать хорошо сбалансированный фрагмент документа XML.

  **Результат:** 0, если чанк хорошо сбалансирован, или error code синтаксического анализатора в противном случае.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlParseBalancedChunkMemoryRecover(doc := input_doc; sax := input_sax; user_data := input_user_data; depth := input_depth; string := input_string; lst := input_lst; recover := input_recover)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parser.c:12244](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L12244) · [parser.h:1566](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1566)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_ceb9c5952b34456c).

- [`document\xml\xmlParseChunk`](../../docs/core_catalog/bindings/document.lm2#L103160)

  Разобрать фрагмент memory в режиме push-parser.

  **Результат:** код xmlParserErrors (0 в случае успеха).

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlParseChunk(ctxt := input_ctxt; chunk := input_chunk; size := input_size; terminate := input_terminate)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parser.c:11247](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L11247) · [parser.h:1625](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1625)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_22319693fbff3cb5).

- [`document\xml\xmlParseDoc`](../../docs/core_catalog/bindings/document.lm2#L96731)

  Базовые интерфейсы синтаксического анализа

  **Результат:** Полученное дерево документа.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlParseDoc(cur := input_cur)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parser.c:13005](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L13005) · [parser.h:1401](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1401)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_18bc299459598d7a).

- [`document\xml\xmlParseDocTypeDecl`](../../docs/core_catalog/bindings/document.lm2#L107896)

  Анализ объявления DOCTYPE

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlParseDocTypeDecl(ctxt := input_ctxt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parser.c:7955](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L7955) · [parserInternals.h:434](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L434)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_3f6addf2fab354d6).

- [`document\xml\xmlParseDocument`](../../docs/core_catalog/bindings/document.lm2#L108141)

  Менее распространенные процедуры и интерфейсы SAX.

  **Результат:** 0, -1  в случае ошибки.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlParseDocument(ctxt := input_ctxt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parser.c:10408](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L10408) · [parser.h:1465](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1465)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_288d421a26e79d05).

- [`document\xml\xmlParseFile`](../../docs/core_catalog/bindings/document.lm2#L96467)

  Разберите файл XML и постройте дерево. Автоматическая поддержка сжатых документов ZLIB/Compress предоставляется по умолчанию, если они обнаружены во время компиляции.

  **Результат:** результирующее дерево документа, если файл был правильно сформирован, в противном случае NULL.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlParseFile(filename := input_filename)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parser.c:12600](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L12600) · [parser.h:1408](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1408)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_a1d43ad08f523e3c).

- [`document\xml\xmlParseMemory`](../../docs/core_catalog/bindings/document.lm2#L97960)

  Разберите блок memory XML и постройте дерево.

  **Результат:** Полученное дерево документа.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlParseMemory(buffer := input_buffer; size := input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parser.c:12840](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L12840) · [parser.h:1410](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1410)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_21d6a658ecffcfbd).

- [`document\xml\xmlReadDoc`](../../docs/core_catalog/bindings/document.lm2#L98418)

  Удобная function для анализа документа XML из string с нулевым завершением.

  **Результат:** Полученное дерево документа.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlReadDoc(cur := input_cur; URL := input_URL; encoding := input_encoding; options := input_options)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parser.c:13393](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L13393) · [parser.h:1984](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1984)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_45388286e6f224c8).

- [`document\xml\xmlReadFd`](../../docs/core_catalog/bindings/document.lm2#L99232)

  Проанализируйте XML из file descriptor и постройте дерево.

  **Результат:** Полученное дерево документа.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlReadFd(fd := input_fd; URL := input_URL; encoding := input_encoding; options := input_options)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parser.c:13515](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L13515) · [parser.h:1999](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1999)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_f47d8fafcd2f5c79).

- [`document\xml\xmlReadFile`](../../docs/core_catalog/bindings/document.lm2#L97778)

  Удобная function для анализа файла XML из файловой системы или глобального, определяемого пользователем loader ресурсов.

  **Результат:** Полученное дерево документа.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlReadFile(URL := input_URL; encoding := input_encoding; options := input_options)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parser.c:13429](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L13429) · [parser.h:1989](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1989)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_55e741b9a069731c).

- [`document\xml\xmlReadIO`](../../docs/core_catalog/bindings/document.lm2#L99104)

  Разберите документ XML на основе function ввода-вывода и context и постройте дерево.

  **Результат:** Полученное дерево документа.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlReadIO(ioread := input_ioread; ioclose := input_ioclose; ioctx := input_ioctx; URL := input_URL; encoding := input_encoding; options := input_options)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parser.c:13551](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L13551) · [parser.h:2004](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L2004)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_1e07d333cda9bde2).

- [`document\xml\xmlReadMemory`](../../docs/core_catalog/bindings/document.lm2#L98101)

  Разобрать XML-документ из memory и построить дерево. input buffer не должен содержать null terminator.

  **Результат:** Полученное дерево документа.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlReadMemory(buffer := input_buffer; size := input_size; URL := input_URL; encoding := input_encoding; options := input_options)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parser.c:13475](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L13475) · [parser.h:1993](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1993)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_4fd3577d9439e6cd).

### События SAX

| Аргументы | Назначение и использование |
| --- | --- |
| `ctx`, `cur`, `elem` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `filename`, `buffer`, `size`, `len`, `URI` | Файл/URI, дескриптор или порция исходных байтов с длиной. Encoding задаёт кодировку, options — режим разбора; terminate завершает push-поток. |
| `sax`, `user_data` | SAX и I/O-обработчики с пользовательским состоянием. Err/warn/serror получают диагностику; ioread/ioclose обслуживают открытый источник. |
| `name`, `data`, `len`, `localname`, `prefix`, `URI`, `publicId`, `systemId` | Данные синтаксического события: имя/namespace, текст и длина либо массив атрибутов/пространств имён с числом элементов. |

- [`document\xml\xmlDefaultSAXHandlerInit`](../../docs/core_catalog/bindings/document.lm2#L106318)

  Инициализируйте обработчик SAX2 по умолчанию.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlDefaultSAXHandlerInit()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [SAX2.c:2777](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/SAX2.c#L2777) · [SAX2.h:169](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/SAX2.h#L169)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_9cdd0b2fd2e71cef).

- [`document\xml\xmlSAX2AttributeDecl`](../../docs/core_catalog/bindings/document.lm2#L99514)

  Определение атрибута было проанализировано

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlSAX2AttributeDecl(ctx := input_ctx; elem := input_elem; fullname := input_fullname; type := input_type; def := input_def; defaultValue := input_defaultValue; tree := input_tree)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SAX2.c:602](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/SAX2.c#L602) · [SAX2.h:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/SAX2.h#L73)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_c84f8c462134ce35).

- [`document\xml\xmlSAX2CDataBlock`](../../docs/core_catalog/bindings/document.lm2#L99670)

  вызывается, когда блок pcdata был проанализирован

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlSAX2CDataBlock(ctx := input_ctx; value := input_value; len := input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SAX2.c:2671](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/SAX2.c#L2671) · [SAX2.h:144](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/SAX2.h#L144)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_16ca3f2e3cc30747).

- [`document\xml\xmlSAX2Characters`](../../docs/core_catalog/bindings/document.lm2#L99650)

  получение некоторых символов от parser.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlSAX2Characters(ctx := input_ctx; ch := input_ch; len := input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SAX2.c:2597](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/SAX2.c#L2597) · [SAX2.h:129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/SAX2.h#L129)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_2884f0b5e6900a03).

- [`document\xml\xmlSAX2Comment`](../../docs/core_catalog/bindings/document.lm2#L99626)

  #xmlSAX2Comment был проанализирован.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlSAX2Comment(ctx := input_ctx; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SAX2.c:2648](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/SAX2.c#L2648) · [SAX2.h:141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/SAX2.h#L141)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_9bd299b46488aa61).

- [`document\xml\xmlSAX2ElementDecl`](../../docs/core_catalog/bindings/document.lm2#L99530)

  Определение элемента было проанализировано

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlSAX2ElementDecl(ctx := input_ctx; name := input_name; type := input_type; content := input_content)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SAX2.c:666](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/SAX2.c#L666) · [SAX2.h:81](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/SAX2.h#L81)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_4a15997001572432).

- [`document\xml\xmlSAX2EndDocument`](../../docs/core_catalog/bindings/document.lm2#L106792)

  вызывается, когда обнаружен конец документа.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlSAX2EndDocument(ctx := input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SAX2.c:836](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/SAX2.c#L836) · [SAX2.h:100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/SAX2.h#L100)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_2773a702b8ac3fb3).

- [`document\xml\xmlSAX2EndElement`](../../docs/core_catalog/bindings/document.lm2#L99583)

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlSAX2EndElement(ctx := input_ctx; name := input_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SAX2.h:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/SAX2.h#L108)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_462ad1d6b0014bd8).

- [`document\xml\xmlSAX2EndElementNs`](../../docs/core_catalog/bindings/document.lm2#L99459)

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlSAX2EndElementNs(ctx := input_ctx; localname := input_localname; prefix := input_prefix; URI := input_URI)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SAX2.h:121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/SAX2.h#L121)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_c2c95ba77a451601).

- [`document\xml\xmlSAX2ExternalSubset`](../../docs/core_catalog/bindings/document.lm2#L99474)

  callback при объявлении внешнего подмножества.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlSAX2ExternalSubset(ctx := input_ctx; name := input_name; publicId := input_publicId; systemId := input_systemId)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SAX2.c:263](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/SAX2.c#L263) · [SAX2.h:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/SAX2.h#L50)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_4fe867711b829aee).

- [`document\xml\xmlSAX2GetColumnNumber`](../../docs/core_catalog/bindings/document.lm2#L106749)

  Укажите номер столбца текущей точки синтаксического анализа.

  **Результат:** int

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlSAX2GetColumnNumber(ctx := input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SAX2.c:175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/SAX2.c#L175) · [SAX2.h:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/SAX2.h#L35)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_3590593f0b3691eb).

- [`document\xml\xmlSAX2GetLineNumber`](../../docs/core_catalog/bindings/document.lm2#L106756)

  Укажите номер строки текущей точки синтаксического анализа.

  **Результат:** int

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlSAX2GetLineNumber(ctx := input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SAX2.c:161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/SAX2.c#L161) · [SAX2.h:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/SAX2.h#L33)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_bce850cf11405c1f).

- [`document\xml\xmlSAX2GetPublicId`](../../docs/core_catalog/bindings/document.lm2#L106720)

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlSAX2GetPublicId(ctx := input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SAX2.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/SAX2.h#L25)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_5aa9728af4370530).

- [`document\xml\xmlSAX2GetSystemId`](../../docs/core_catalog/bindings/document.lm2#L106727)

  Предоставляет систему ID, в основном URL или имя файла, например. http://www.sgmlsource.com/dtds/memo.dtd

  **Результат:** а xmlChar *

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlSAX2GetSystemId(ctx := input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SAX2.c:146](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/SAX2.c#L146) · [SAX2.h:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/SAX2.h#L27)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_46fae306a6c4655c).

- [`document\xml\xmlSAX2HasExternalSubset`](../../docs/core_catalog/bindings/document.lm2#L106763)

  Есть ли у этого документа внешнее подмножество?

  **Результат:** 1, если правда

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlSAX2HasExternalSubset(ctx := input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SAX2.c:217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/SAX2.c#L217) · [SAX2.h:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/SAX2.h#L42)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_eb076e4e487e916c).

- [`document\xml\xmlSAX2HasInternalSubset`](../../docs/core_catalog/bindings/document.lm2#L106770)

  Есть ли у этого документа внутреннее подмножество

  **Результат:** 1, если правда

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlSAX2HasInternalSubset(ctx := input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SAX2.c:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/SAX2.c#L203) · [SAX2.h:40](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/SAX2.h#L40)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_8e12b6f8a12e3152).

- [`document\xml\xmlSAX2IgnorableWhitespace`](../../docs/core_catalog/bindings/document.lm2#L99657)

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlSAX2IgnorableWhitespace(ctx := input_ctx; ch := input_ch; len := input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SAX2.h:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/SAX2.h#L133)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_76703f33439477a9).

- [`document\xml\xmlSAX2InitDefaultSAXHandler`](../../docs/core_catalog/bindings/document.lm2#L104407)

  Инициализируйте обработчик XML SAX2 handler по умолчанию.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlSAX2InitDefaultSAXHandler(hdlr := input_hdlr; warning := input_warning)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SAX2.c:2760](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/SAX2.c#L2760) · [SAX2.h:158](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/SAX2.h#L158)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_5a1ab7585f579948).

- [`document\xml\xmlSAX2InitHtmlDefaultSAXHandler`](../../docs/core_catalog/bindings/document.lm2#L108448)

  Инициализируйте обработчик HTML SAX2 handler по умолчанию.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlSAX2InitHtmlDefaultSAXHandler(hdlr := input_hdlr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SAX2.c:2791](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/SAX2.c#L2791) · [SAX2.h:162](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/SAX2.h#L162)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_2bebeb4124c5b1a4).

- [`document\xml\xmlSAX2InternalSubset`](../../docs/core_catalog/bindings/document.lm2#L99483)

  callback при объявлении внутреннего подмножества.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlSAX2InternalSubset(ctx := input_ctx; name := input_name; publicId := input_publicId; systemId := input_systemId)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SAX2.c:231](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/SAX2.c#L231) · [SAX2.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/SAX2.h#L45)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_702faf2738add466).

- [`document\xml\xmlSAX2IsStandalone`](../../docs/core_catalog/bindings/document.lm2#L106777)

  Этот документ помечен как автономный?

  **Результат:** 1, если правда

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlSAX2IsStandalone(ctx := input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SAX2.c:189](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/SAX2.c#L189) · [SAX2.h:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/SAX2.h#L38)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_ef1057aa326b2232).

- [`document\xml\xmlSAX2ProcessingInstruction`](../../docs/core_catalog/bindings/document.lm2#L99397)

  Инструкция обработки была проанализирована.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlSAX2ProcessingInstruction(ctx := input_ctx; target := input_target; data := input_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SAX2.c:2623](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/SAX2.c#L2623) · [SAX2.h:137](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/SAX2.h#L137)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_b860efe2f0ee57dc).

- [`document\xml\xmlSAX2Reference`](../../docs/core_catalog/bindings/document.lm2#L99615)

  вызывается при обнаружении объекта #xmlSAX2Reference.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlSAX2Reference(ctx := input_ctx; name := input_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SAX2.c:2440](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/SAX2.c#L2440) · [SAX2.h:126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/SAX2.h#L126)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_79a068aaa8f11012).

- [`document\xml\xmlSAX2SetDocumentLocator`](../../docs/core_catalog/bindings/document.lm2#L99757)

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlSAX2SetDocumentLocator(ctx := input_ctx; loc := input_loc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SAX2.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/SAX2.h#L29)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_ade1896d5c42f194).

- [`document\xml\xmlSAX2StartDocument`](../../docs/core_catalog/bindings/document.lm2#L106798)

  вызывается, когда документ начинает обрабатываться.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlSAX2StartDocument(ctx := input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SAX2.c:786](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/SAX2.c#L786) · [SAX2.h:98](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/SAX2.h#L98)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_ad97a0ad3060c042).

- [`document\xml\xmlSAX2StartElement`](../../docs/core_catalog/bindings/document.lm2#L99545)

  Вызывается при обработке открывающего тега.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlSAX2StartElement(ctx := input_ctx; fullname := input_fullname; atts := input_atts)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SAX2.c:1701](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/SAX2.c#L1701) · [SAX2.h:103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/SAX2.h#L103)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_3778c790fea0841a).

- [`document\xml\xmlSAX2StartElementNs`](../../docs/core_catalog/bindings/document.lm2#L99424)

  callback SAX2, когда синтаксический анализатор обнаружил начало элемента. Он предоставляет информацию о namespace для элемента, а также новые объявления namespace для элемента.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlSAX2StartElementNs(ctx := input_ctx; localname := input_localname; prefix := input_prefix; URI := input_URI; nb_namespaces := input_nb_namespaces; namespaces := input_namespaces; nb_attributes := input_nb_attributes; nb_defaulted := input_nb_defaulted; attributes := input_attributes)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SAX2.c:2129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/SAX2.c#L2129) · [SAX2.h:111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/SAX2.h#L111)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_c83bdf06a4b8eaf3).

- [`document\xml\xmlSAXDefaultVersion`](../../docs/core_catalog/bindings/document.lm2#L97630)

  Не имеет никакого эффекта.

  **Результат:** 2 в случае успеха и -1 в случае ошибки.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlSAXDefaultVersion(version := input_version)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SAX2.c:2685](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/SAX2.c#L2685) · [SAX2.h:151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/SAX2.h#L151)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_0f70771d833b558a).

- [`document\xml\xmlSAXParseDoc`](../../docs/core_catalog/bindings/document.lm2#L104308)

  Разберите документ XML в memory и постройте дерево. Он использует данный функциональный блок SAX для обработки callback синтаксического анализа. Если sax — NULL, вернитесь к процедурам построения дерева по умолчанию DOM.

  **Результат:** Полученное дерево документа.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlSAXParseDoc(sax := input_sax; cur := input_cur; recovery := input_recovery)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parser.c:12957](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L12957) · [parser.h:1487](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1487)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_340bdafd4a3aa3a3).

- [`document\xml\xmlSAXParseFile`](../../docs/core_catalog/bindings/document.lm2#L104362)

  Разберите файл XML и постройте дерево. Автоматическая поддержка сжатых документов ZLIB/Compress предоставляется по умолчанию, если они обнаружены во время компиляции. Он использует данный функциональный блок SAX для обработки callback синтаксического анализа. Если sax — NULL, вернитесь к процедурам построения дерева по умолчанию DOM.

  **Результат:** Полученное дерево документа.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlSAXParseFile(sax := input_sax; filename := input_filename; recovery := input_recovery)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parser.c:12557](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L12557) · [parser.h:1505](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1505)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_958dfeeeb90f4e54).

- [`document\xml\xmlSAXParseFileWithData`](../../docs/core_catalog/bindings/document.lm2#L104382)

  Разберите файл XML и постройте дерево. Автоматическая поддержка сжатых документов ZLIB/Compress предоставляется по умолчанию, если они обнаружены во время компиляции. Он использует данный функциональный блок SAX для обработки callback синтаксического анализа. Если sax — NULL, вернитесь к процедурам построения дерева по умолчанию DOM.

  **Результат:** Полученное дерево документа.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlSAXParseFileWithData(sax := input_sax; filename := input_filename; recovery := input_recovery; data := input_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parser.c:12504](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L12504) · [parser.h:1510](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1510)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_37a81fd77de5657e).

- [`document\xml\xmlSAXParseMemory`](../../docs/core_catalog/bindings/document.lm2#L104291)

  Проанализируйте блок XML в memory и используйте данный функциональный блок SAX для обработки callback синтаксического анализа. Если sax — NULL, вернитесь к процедурам построения дерева по умолчанию DOM.

  **Результат:** Полученное дерево документа.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlSAXParseMemory(sax := input_sax; buffer := input_buffer; size := input_size; recovery := input_recovery)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parser.c:12817](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L12817) · [parser.h:1492](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1492)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_c723d5ae2aaf4b37).

- [`document\xml\xmlSAXParseMemoryWithData`](../../docs/core_catalog/bindings/document.lm2#L104329)

  Проанализируйте блок XML в memory и используйте данный функциональный блок SAX для обработки callback синтаксического анализа. Если sax — NULL, вернитесь к процедурам построения дерева по умолчанию DOM.

  **Результат:** Полученное дерево документа.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlSAXParseMemoryWithData(sax := input_sax; buffer := input_buffer; size := input_size; recovery := input_recovery; data := input_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parser.c:12763](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L12763) · [parser.h:1498](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1498)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_51d15bb60bc44508).

- [`document\xml\xmlSAXUserParseFile`](../../docs/core_catalog/bindings/document.lm2#L104462)

  Разберите файл XML и вызовите заданные процедуры-обработчики SAX. Обеспечена автоматическая поддержка сжатых документов ZLIB/Compress.

  **Результат:** 0 в случае успеха или номер ошибки в противном случае

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlSAXUserParseFile(sax := input_sax; user_data := input_user_data; filename := input_filename)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parser.c:12670](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L12670) · [parser.h:1476](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1476)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_fd33c78b4fa9750f).

- [`document\xml\xmlSAXUserParseMemory`](../../docs/core_catalog/bindings/document.lm2#L104445)

  Проанализируйте buffer XML в memory и вызовите заданные процедуры-обработчики SAX.

  **Результат:** 0 в случае успеха или номер ошибки в противном случае

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlSAXUserParseMemory(sax := input_sax; user_data := input_user_data; buffer := input_buffer; size := input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parser.c:12876](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L12876) · [parser.h:1481](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1481)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_12c51bd54b9b3a4a).

- [`document\xml\xmlSAXVersion`](../../docs/core_catalog/bindings/document.lm2#L104396)

  Инициализируйте обработчик XML SAX handler по умолчанию в соответствии с версией.

  **Результат:** 0 в случае успеха и -1 в случае ошибки.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlSAXVersion(hdlr := input_hdlr; version := input_version)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SAX2.c:2702](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/SAX2.c#L2702) · [SAX2.h:155](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/SAX2.h#L155)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_03fa19314b0c7737).

### Разбор частей синтаксиса XML

| Аргументы | Назначение и использование |
| --- | --- |
| `ctxt`, `node`, `ctx`, `cur` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `len`, `filename`, `options` | Файл/URI, дескриптор или порция исходных байтов с длиной. Encoding задаёт кодировку, options — режим разбора; terminate завершает push-поток. |
| `name`, `publicId`, `value`, `len`, `systemId`, `data` | Данные синтаксического события: имя/namespace, текст и длина либо массив атрибутов/пространств имён с числом элементов. |

- [`document\xml\xmlCurrentChar`](../../docs/core_catalog/bindings/document.lm2#L103900)

  Действительно основная function, общая с parser HTML.

  **Результат:** текущее значение char и его длина

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlCurrentChar(ctxt := input_ctxt; len := input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parserInternals.c:903](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parserInternals.c#L903) · [parserInternals.h:523](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L523)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_b77e1fd73bedeb4e).

- [`document\xml\xmlNextChar`](../../docs/core_catalog/bindings/document.lm2#L107872)

  Перейдите к следующему входу char char.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlNextChar(ctxt := input_ctxt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parserInternals.c:808](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parserInternals.c#L808) · [parserInternals.h:537](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L537)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_68acf4430ea3d35d).

- [`document\xml\xmlParseAttValue`](../../docs/core_catalog/bindings/document.lm2#L107982)

  Анализ значения атрибута. Примечание. Синтаксический анализатор не будет выполнять здесь замену сущностей, это будет обработано позже в #xmlStringGetNodeList.

  **Результат:** проанализированное AttValue или NULL. Значение должно быть освобождено вызывающей стороной.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlParseAttValue(ctxt := input_ctxt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parser.c:4296](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L4296) · [parserInternals.h:347](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L347)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_032d802dcc9febf4).

- [`document\xml\xmlParseAttribute`](../../docs/core_catalog/bindings/document.lm2#L103940)

  Анализ атрибута

  **Результат:** имя атрибута и значение в *value.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlParseAttribute(ctxt := input_ctxt; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parser.c:8093](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L8093) · [parserInternals.h:438](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L438)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_aebcccbcb0fbaf5b).

- [`document\xml\xmlParseAttributeListDecl`](../../docs/core_catalog/bindings/document.lm2#L107878)

  Разберите объявление списка атрибутов для элемента. Всегда потребляет '<!'.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlParseAttributeListDecl(ctxt := input_ctxt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parser.c:5988](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L5988) · [parserInternals.h:398](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L398)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_a473602a9e6a58a0).

- [`document\xml\xmlParseAttributeType`](../../docs/core_catalog/bindings/document.lm2#L103971)

  Разобрать список атрибутов def для элемента

  **Результат:** type атрибута

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlParseAttributeType(ctxt := input_ctxt; tree := input_tree)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parser.c:5913](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L5913) · [parserInternals.h:394](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L394)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_c8d0103028b3ac22).

- [`document\xml\xmlParseCDSect`](../../docs/core_catalog/bindings/document.lm2#L107884)

  Parse избегает чистого необработанного содержимого. Всегда использует '<!['.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlParseCDSect(ctxt := input_ctxt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parser.c:9465](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L9465) · [parserInternals.h:449](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L449)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_b2e9c2dc953020b0).

- [`document\xml\xmlParseCharData`](../../docs/core_catalog/bindings/document.lm2#L103530)

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlParseCharData(ctxt := input_ctxt; cdata := input_cdata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parserInternals.h:356](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L356)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_4afd56e0d682b836).

- [`document\xml\xmlParseCharEncoding`](../../docs/core_catalog/bindings/document.lm2#L96514)

  Сравните string с уже известными схемами кодирования. Обратите внимание, что сравнение нечувствительно к регистру в соответствии с разделом [XML] 4.3.3 Кодировка символов в сущностях.

  **Результат:** одно из значений xmlCharEncoding или XML_CHAR_ENCODING_NONE, если оно не распознано.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlParseCharEncoding(name := input_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [encoding.c:633](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/encoding.c#L633) · [encoding.h:292](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/encoding.h#L292)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_5dd23f32443260f6).

- [`document\xml\xmlParseCharRef`](../../docs/core_catalog/bindings/document.lm2#L107779)

  Разобрать числовую ссылку на символ. Всегда потребляет '&'.

  **Результат:** анализируемое значение (как int), 0  в случае ошибки)

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlParseCharRef(ctxt := input_ctxt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parser.c:2550](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L2550) · [parserInternals.h:422](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L422)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_53c56ad7fe277fbf).

- [`document\xml\xmlParseComment`](../../docs/core_catalog/bindings/document.lm2#L107890)

  Разберите комментарий XML (SGML) . Всегда потребляет '<!'.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlParseComment(ctxt := input_ctxt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parser.c:4957](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L4957) · [parserInternals.h:365](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L365)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_71764fbb3bf78f73).

- [`document\xml\xmlParseContent`](../../docs/core_catalog/bindings/document.lm2#L108262)

  Разобрать содержимое элемента XML. Это полезно, если вас интересуют только пользовательские callback SAX. Если вам нужен список узлов, используйте #xmlCtxtParseContent.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlParseContent(ctxt := input_ctxt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parser.c:9673](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L9673) · [parserInternals.h:451](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L451)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_0c464709cb411a9b).

- [`document\xml\xmlParseDefaultDecl`](../../docs/core_catalog/bindings/document.lm2#L103927)

  Анализ объявления атрибута по умолчанию

  **Результат:** XML_ATTRIBUTE_NONE, XML_ATTRIBUTE_REQUIRED, XML_ATTRIBUTE_IMPLIED
   или XML_ATTRIBUTE_FIXED.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlParseDefaultDecl(ctxt := input_ctxt; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parser.c:5669](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L5669) · [parserInternals.h:380](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L380)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_db49f1411306e706).

- [`document\xml\xmlParseElement`](../../docs/core_catalog/bindings/document.lm2#L107902)

  Разобрать элемент XML

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlParseElement(ctxt := input_ctxt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parser.c:9692](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L9692) · [parserInternals.h:454](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L454)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_b65a0fe961ca346a).

- [`document\xml\xmlParseElementChildrenContentDecl`](../../docs/core_catalog/bindings/document.lm2#L103555)

  Анализ объявления на наличие содержимого смешанного элемента. Начальный '(' и пробелы пропущены в #xmlParseElementContentDecl.

  **Результат:** дерево xmlElementContent, описывающее иерархию элементов.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlParseElementChildrenContentDecl(ctxt := input_ctxt; inputchk := input_inputchk)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parser.c:6577](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L6577) · [parserInternals.h:406](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L406)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_489b4babbd741b4b).

- [`document\xml\xmlParseElementContentDecl`](../../docs/core_catalog/bindings/document.lm2#L103218)

  Разберите объявление для содержимого элемента, смешанного или дочернего, случаи EMPTY и ANY обрабатываются непосредственно в #xmlParseElementDecl.

  **Результат:** значение xmlElementTypeVal или -1 в случае ошибки

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlParseElementContentDecl(ctxt := input_ctxt; name := input_name; result := input_result)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parser.c:6613](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L6613) · [parserInternals.h:411](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L411)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_8ba2bc5fd8a25fab).

- [`document\xml\xmlParseElementDecl`](../../docs/core_catalog/bindings/document.lm2#L107786)

  Разберите объявление элемента. Всегда потребляет '<!'.

  **Результат:** type элемента или -1 в случае ошибки

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlParseElementDecl(ctxt := input_ctxt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parser.c:6658](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L6658) · [parserInternals.h:416](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L416)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_4ae2a2568e96dbcb).

- [`document\xml\xmlParseElementMixedContentDecl`](../../docs/core_catalog/bindings/document.lm2#L103564)

  Анализ объявления на наличие содержимого смешанного элемента. Начальный '(' и пробелы пропущены в #xmlParseElementContentDecl.

  **Результат:** список xmlElementContent с описанием выбора элемента

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlParseElementMixedContentDecl(ctxt := input_ctxt; inputchk := input_inputchk)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parser.c:6158](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L6158) · [parserInternals.h:401](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L401)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_d94fac5839a88bda).

- [`document\xml\xmlParseEncName`](../../docs/core_catalog/bindings/document.lm2#L107989)

  Разберите имя кодировки XML.

  **Результат:** значение имени кодировки или NULL

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlParseEncName(ctxt := input_ctxt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parser.c:10009](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L10009) · [parserInternals.h:463](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L463)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_89128a469397e2b9).

- [`document\xml\xmlParseEncodingDecl`](../../docs/core_catalog/bindings/document.lm2#L107835)

  Разберите объявление кодировки XML.

  **Результат:** значение кодировки или NULL

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlParseEncodingDecl(ctxt := input_ctxt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parser.c:10076](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L10076) · [parserInternals.h:466](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L466)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_4dd603e72adefd47).

- [`document\xml\xmlParseEndTag`](../../docs/core_catalog/bindings/document.lm2#L107908)

  Разобрать конец тега

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlParseEndTag(ctxt := input_ctxt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parser.c:8391](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L8391) · [parserInternals.h:445](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L445)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_4713b08e7cd6d1eb).

- [`document\xml\xmlParseEnumeratedType`](../../docs/core_catalog/bindings/document.lm2#L103979)

  Разберите перечислимый type атрибута.

  **Результат:** XML_ATTRIBUTE_ENUMERATION или XML_ATTRIBUTE_NOTATION

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlParseEnumeratedType(ctxt := input_ctxt; tree := input_tree)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parser.c:5881](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L5881) · [parserInternals.h:390](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L390)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_b618041504fa622e).

- [`document\xml\xmlParseEnumerationType`](../../docs/core_catalog/bindings/document.lm2#L108055)

  Анализ type атрибута перечисления.

  **Результат:** дерево атрибутов перечисления, построенное при анализе

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlParseEnumerationType(ctxt := input_ctxt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parser.c:5807](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L5807) · [parserInternals.h:387](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L387)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_78126ec950c7b238).

- [`document\xml\xmlParseExtParsedEnt`](../../docs/core_catalog/bindings/document.lm2#L107794)

  Анализ общего анализируемого объекта Внешний общий анализируемый объект считается правильно сформированным, если он соответствует продукту, помеченному extParsedEnt.

  **Результат:** 0, -1  в случае ошибки. context синтаксического анализатора расширяется в результате синтаксического анализа.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlParseExtParsedEnt(ctxt := input_ctxt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parser.c:10528](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L10528) · [parser.h:1472](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1472)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_7474414f5607ec3c).

- [`document\xml\xmlParseExternalID`](../../docs/core_catalog/bindings/document.lm2#L103957)

  Анализ внешнего ID или общедоступного ID

  **Результат:** function возвращает SystemLiteral, а во втором случае publicID получает PubidLiteral, если строгий выключен, можно вернуть NULL и установить publicID.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlParseExternalID(ctxt := input_ctxt; publicId := input_publicId; strict := input_strict)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parser.c:4769](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L4769) · [parserInternals.h:360](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L360)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_7ccd9ecf3ffbdb4a).

- [`document\xml\xmlParseExternalSubset`](../../docs/core_catalog/bindings/document.lm2#L103287)

  Анализ объявлений разметки из внешнего подмножества

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlParseExternalSubset(ctxt := input_ctxt; publicId := input_publicId; systemId := input_systemId)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parser.c:7050](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L7050) · [parserInternals.h:481](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L481)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_5abdfa982f86a8b4).

- [`document\xml\xmlParseInNodeContext`](../../docs/core_catalog/bindings/document.lm2#L102593)

  Разобрать хорошо сбалансированный фрагмент документа XML в context (DTD, namespace и т. д.) данного узла.

  **Результат:** XML_ERR_OK, если чанк хорошо сбалансирован, и error code parser в противном случае.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlParseInNodeContext(node := input_node; data := input_data; datalen := input_datalen; options := input_options; lst := input_lst)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parser.c:12164](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L12164) · [parser.h:1559](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1559)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_39e2cca0473bb1e1).

- [`document\xml\xmlParseMarkupDecl`](../../docs/core_catalog/bindings/document.lm2#L107920)

  Анализ объявлений разметки. Всегда потребляет '<!' или '<?'.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlParseMarkupDecl(ctxt := input_ctxt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parser.c:6919](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L6919) · [parserInternals.h:419](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L419)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_98d5d52a9734365d).

- [`document\xml\xmlParseMisc`](../../docs/core_catalog/bindings/document.lm2#L107926)

  Анализ дополнительного field XML Misc*.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlParseMisc(ctxt := input_ctxt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parser.c:10363](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L10363) · [parserInternals.h:478](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L478)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_df034e26eb42f4c9).

- [`document\xml\xmlParseName`](../../docs/core_catalog/bindings/document.lm2#L107842)

  Общие правила производства.

  **Результат:** Имя анализируется или NULL

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlParseName(ctxt := input_ctxt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parser.c:3170](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L3170) · [parserInternals.h:332](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L332)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_aa3b781e9da20c74).

- [`document\xml\xmlParseNmtoken`](../../docs/core_catalog/bindings/document.lm2#L107996)

  Разберите Nmтокен XML.

  **Результат:** проанализированный Nmtoken или NULL

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlParseNmtoken(ctxt := input_ctxt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parser.c:3403](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L3403) · [parserInternals.h:340](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L340)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_99a8cea03c7e5938).

- [`document\xml\xmlParsePEReference`](../../docs/core_catalog/bindings/document.lm2#L107938)

  Анализ ссылки на объект parameter.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlParsePEReference(ctxt := input_ctxt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parser.c:7715](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L7715) · [parserInternals.h:431](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L431)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_2825f360ba645a5e).

- [`document\xml\xmlParsePI`](../../docs/core_catalog/bindings/document.lm2#L107944)

  Разберите инструкцию обработки XML.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlParsePI(ctxt := input_ctxt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parser.c:5222](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L5222) · [parserInternals.h:371](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L371)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_d7d5b1b0965e04ca).

- [`document\xml\xmlParsePITarget`](../../docs/core_catalog/bindings/document.lm2#L107849)

  Разобрать имя PI

  **Результат:** имя PITarget или NULL

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlParsePITarget(ctxt := input_ctxt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parser.c:5109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L5109) · [parserInternals.h:368](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L368)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_02577243029ec963).

- [`document\xml\xmlParsePubidLiteral`](../../docs/core_catalog/bindings/document.lm2#L108003)

  Разобрать публичный литерал XML

  **Результат:** проанализированный PubidLiteral или NULL.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlParsePubidLiteral(ctxt := input_ctxt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parser.c:4410](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L4410) · [parserInternals.h:353](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L353)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_4d87fba215a57bfb).

- [`document\xml\xmlParseReference`](../../docs/core_catalog/bindings/document.lm2#L107952)

  Анализируйте и обрабатывайте ссылки на сущности в содержимом, в зависимости от интерфейса SAX, это может закончиться вызовом символа(), если это CharRef, предопределенный объект, если нет callback reference(). или если parser было предложено переключиться в этот режим.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlParseReference(ctxt := input_ctxt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parser.c:7119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L7119) · [parserInternals.h:428](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L428)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_0239f065fada6152).

- [`document\xml\xmlParseSDDecl`](../../docs/core_catalog/bindings/document.lm2#L107803)

  Анализ автономного объявления XML

  **Результат:** 1 if standalone="yes"
  0 if standalone="no"
  -2 если автономный атрибут отсутствует или недействителен (отдельное значение -2 означает, что объявление XML найдено, но для автономного атрибута не указано значение).

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlParseSDDecl(ctxt := input_ctxt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parser.c:10136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L10136) · [parserInternals.h:469](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L469)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_2db342054f4fbacf).

- [`document\xml\xmlParseStartTag`](../../docs/core_catalog/bindings/document.lm2#L107856)

  Разобрать начальный тег. Всегда потребляет '<'.

  **Результат:** имя элемента проанализировано

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlParseStartTag(ctxt := input_ctxt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parser.c:8186](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L8186) · [parserInternals.h:442](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L442)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_c44e30a3c7322a88).

- [`document\xml\xmlParseSystemLiteral`](../../docs/core_catalog/bindings/document.lm2#L108010)

  Разобрать литерал XML

  **Результат:** Разобранный SystemLiteral или NULL.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlParseSystemLiteral(ctxt := input_ctxt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parser.c:4338](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L4338) · [parserInternals.h:350](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L350)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_76f7f38a71eb7349).

- [`document\xml\xmlParseTextDecl`](../../docs/core_catalog/bindings/document.lm2#L107958)

  Анализ заголовка объявления XML на наличие внешних объектов.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlParseTextDecl(ctxt := input_ctxt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parser.c:6980](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L6980) · [parserInternals.h:475](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L475)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_529a9e6de7e49d0f).

- [`document\xml\xmlParseURI`](../../docs/core_catalog/bindings/document.lm2#L96557)

  Разобрать URI на основе RFC 3986

  **Результат:** недавно построенный xmlURI или NULL в случае ошибки

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlParseURI(str := input_str)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [uri.c:986](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/uri.c#L986) · [uri.h:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/uri.h#L69)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_dc7c0a78eb767e32).

- [`document\xml\xmlParseURIRaw`](../../docs/core_catalog/bindings/document.lm2#L98036)

  Разберите URI, но сохраните исходные фрагменты.

  **Результат:** недавно построенный xmlURI или NULL в случае ошибки

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlParseURIRaw(str := input_str; raw := input_raw)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [uri.c:1016](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/uri.c#L1016) · [uri.h:74](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/uri.h#L74)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_53a5a65b2479f27b).

- [`document\xml\xmlParseURIReference`](../../docs/core_catalog/bindings/document.lm2#L105731)

  Разобрать ссылочную string URI на основе RFC 3986  и заполнить соответствующие field structure `uri`.

  **Результат:** 0 или error code

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlParseURIReference(uri := input_uri; str := input_str)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [uri.c:1001](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/uri.c#L1001) · [uri.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/uri.h#L77)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_3aa055129c004ca6).

- [`document\xml\xmlParseURISafe`](../../docs/core_catalog/bindings/document.lm2#L98271)

  Разобрать URI на основе RFC 3986

  **Результат:** 0 в случае успеха, error code (обычно 1), если URI недействителен, или -1, если memory allocation не удалось.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlParseURISafe(str := input_str; uri := input_uri)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [uri.c:949](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/uri.c#L949) · [uri.h:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/uri.h#L71)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_65aa8b3144281e62).

- [`document\xml\xmlParseVersionInfo`](../../docs/core_catalog/bindings/document.lm2#L108017)

  Разберите версию XML.

  **Результат:** string версии, например. "1.0"

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlParseVersionInfo(ctxt := input_ctxt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parser.c:9962](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L9962) · [parserInternals.h:460](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L460)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_2cf8e15e7ded02b1).

- [`document\xml\xmlParseVersionNum`](../../docs/core_catalog/bindings/document.lm2#L108024)

  Проанализируйте значение версии XML.

  **Результат:** string, дающая номер версии XML или NULL

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlParseVersionNum(ctxt := input_ctxt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parser.c:9892](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L9892) · [parserInternals.h:457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L457)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_88f00d0f2121579f).

- [`document\xml\xmlParseXMLDecl`](../../docs/core_catalog/bindings/document.lm2#L107964)

  Анализ заголовка объявления XML

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlParseXMLDecl(ctxt := input_ctxt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parser.c:10220](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L10220) · [parserInternals.h:472](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L472)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_e464c6d035d88b68).

- [`document\xml\xmlParserAddNodeInfo`](../../docs/core_catalog/bindings/document.lm2#L103886)

  Вставить информационную record узла в отсортированную последовательность

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlParserAddNodeInfo(ctxt := input_ctxt; info := input_info)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parserInternals.c:3607](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parserInternals.c#L3607) · [parser.h:1667](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1667)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_d2952b3bd1a9e6eb).

- [`document\xml\xmlParserError`](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_ac47c1e73e01d28e)

  Устаревшие обработчики ошибок.

  **Форма вызова:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  Источник: [xmlerror.h:1016](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlerror.h#L1016) · [xmlerror.h:1020](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlerror.h#L1020)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_ac47c1e73e01d28e).

- [`document\xml\xmlParserFindNodeInfo`](../../docs/core_catalog/bindings/document.lm2#L103754)

  Информация об узлах.

  **Результат:** pointer блока xmlParserNodeInfo или NULL

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlParserFindNodeInfo(ctxt := input_ctxt; node := input_node)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parserInternals.c:3505](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parserInternals.c#L3505) · [parser.h:1648](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1648)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_00c4de00582d642c).

- [`document\xml\xmlParserFindNodeInfoIndex`](../../docs/core_catalog/bindings/document.lm2#L104101)

  Найдите index, по которому находится или должна находиться информационная record для данного узла в отсортированной последовательности.

  **Результат:** длинный, указывающий положение record

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlParserFindNodeInfoIndex(seq := input_seq; node := input_node)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parserInternals.c:3565](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parserInternals.c#L3565) · [parser.h:1663](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1663)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_1e2b46f1ad5c948c).

- [`document\xml\xmlParserGetDirectory`](../../docs/core_catalog/bindings/document.lm2#L96489)

  найдите каталог для этого файла

  **Результат:** новая выделенная string, содержащая каталог, или NULL.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlParserGetDirectory(filename := input_filename)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [xmlIO.c:2705](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlIO.c#L2705) · [xmlIO.h:237](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlIO.h#L237)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_7cf98ca3553ff1ea).

- [`document\xml\xmlParserHandlePEReference`](../../docs/core_catalog/bindings/document.lm2#L107970)

  [69] PEReference ::= '%' Имя ';'

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlParserHandlePEReference(ctxt := input_ctxt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parser.c:2746](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L2746) · [parserInternals.h:519](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L519)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_1ff42efb51dbfc52).

- [`document\xml\xmlParserPrintFileContext`](../../docs/core_catalog/bindings/document.lm2#L97251)

  Отображает текущий context во входном содержимом для отчета об ошибках.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlParserPrintFileContext(input := input_input)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [error.c:387](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/error.c#L387) · [xmlerror.h:1039](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlerror.h#L1039)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_551a7e16045e4909).

- [`document\xml\xmlParserPrintFileInfo`](../../docs/core_catalog/bindings/document.lm2#L97257)

  Отображает связанную информацию о файле и строке для текущего ввода.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlParserPrintFileInfo(input := input_input)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [error.c:329](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/error.c#L329) · [xmlerror.h:1037](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlerror.h#L1037)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_509b64add39e734a).

- [`document\xml\xmlParserWarning`](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_761414720c44c260)

  **Форма вызова:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  Источник: [xmlerror.h:1024](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlerror.h#L1024)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_761414720c44c260).

- [`document\xml\xmlPopInput`](../../docs/core_catalog/bindings/document.lm2#L108034)

  **Результат:** текущий xmlChar в context parser

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlPopInput(ctxt := input_ctxt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parser.c:2510](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L2510) · [parserInternals.h:315](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L315)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_74de7ac24dc91bc4).

- [`document\xml\xmlPushInput`](../../docs/core_catalog/bindings/document.lm2#L103768)

  Поместите input stream в stack.

  **Результат:** -1 в случае ошибки или index во входном stack

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlPushInput(ctxt := input_ctxt; input := input_input)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parser.c:2528](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L2528) · [parserInternals.h:311](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L311)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_24a3a0894360b599).

- [`document\xml\xmlSkipBlankChars`](../../docs/core_catalog/bindings/document.lm2#L107810)

  другие товары, используемые parser.c и parserInternals.

  **Результат:** количество пропущенных пробелов

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlSkipBlankChars(ctxt := input_ctxt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parser.c:2346](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L2346) · [parserInternals.h:509](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L509)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_4422bd515303a3cd).

- [`document\xml\xmlStringCurrentChar`](../../docs/core_catalog/bindings/document.lm2#L103364)

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlStringCurrentChar(ctxt := input_ctxt; cur := input_cur; len := input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parserInternals.h:515](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L515)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_7a0b98516e33ee23).

### Кодировки, входные буферы и параметры

| Аргументы | Назначение и использование |
| --- | --- |
| `ctxt`, `cur` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `filename`, `buffer`, `size`, `enc`, `fd`, `len`, `encoding` | Файл/URI, дескриптор или порция исходных байтов с длиной. Encoding задаёт кодировку, options — режим разбора; terminate завершает push-поток. |
| `handler` | SAX и I/O-обработчики с пользовательским состоянием. Err/warn/serror получают диагностику; ioread/ioclose обслуживают открытый источник. |
| `flags`, `input`, `out`, `handler`, `size`, `enc`, `len`, `encoding` | Входной буфер, преобразователь кодировки и настройки парсера. Flags/feature выбирают возможность, limit задаёт соответствующий предел обработки. |

- [`document\xml\xmlByteConsumed`](../../docs/core_catalog/bindings/document.lm2#L107824)

  Эта function предоставляет текущий index parser относительно начала текущего объекта. Эта function вычисляется в byte, начиная с нуля и заканчивая размером файла в byte при анализе файла. function имеет постоянную стоимость, если вход UTF-8 , но может быть дорогостоящей, если выполняется на входе, отличном от UTF-8 .

  **Результат:** index в byte от начала объекта или -1, если index не удалось вычислить.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlByteConsumed(ctxt := input_ctxt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [encoding.c:2208](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/encoding.c#L2208) · [parser.h:1685](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1685)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_5124a013d336b311).

- [`document\xml\xmlCheckLanguageID`](../../docs/core_catalog/bindings/document.lm2#L96753)

  Проверяет, что значение соответствует продукции LanguageID:

  **Результат:** 1, если правильно, 0, в противном случае.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlCheckLanguageID(lang := input_lang)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parser.c:1243](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L1243) · [parserInternals.h:521](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L521)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_9078109d94fd1820).

- [`document\xml\xmlCheckThreadLocalStorage`](../../docs/core_catalog/bindings/document.lm2#L106462)

  Проверьте, можно ли выделить thread-local storage.

  **Результат:** 0 в случае успеха или -1, если memory allocation не удалось. Неудачное распределение сигнализирует о типично фатальной и невосстановимой ситуации нехватки memory. В этом случае не вызывайте никаких библиотечных function.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlCheckThreadLocalStorage()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [globals.c:759](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/globals.c#L759) · [threads.h:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/threads.h#L32)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_cdeb5dc85cc14de9).

- [`document\xml\xmlCleanupGlobals`](../../docs/core_catalog/bindings/document.lm2#L106301)

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlCleanupGlobals()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [globals.c:372](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/globals.c#L372) · [parser.h:1388](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1388)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_2821737dc28b3c8a).

- [`document\xml\xmlCleanupParser`](../../docs/core_catalog/bindings/document.lm2#L106597)

  Свободное распределение глобальной memory.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlCleanupParser()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [threads.c:417](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/threads.c#L417) · [parser.h:1382](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1382)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_5dae972afa3af06b).

- [`document\xml\xmlCleanupThreads`](../../docs/core_catalog/bindings/document.lm2#L106312)

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlCleanupThreads()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [threads.c:318](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/threads.c#L318) · [threads.h:64](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/threads.h#L64)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_dc1b3059b331af7f).

- [`document\xml\xmlClearNodeInfoSeq`](../../docs/core_catalog/bindings/document.lm2#L108309)

  Очистить (освободить memory и повторно инициализировать) последовательность информации об узле.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlClearNodeInfoSeq(seq := input_seq)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parserInternals.c:3548](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parserInternals.c#L3548) · [parser.h:1660](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1660)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_9dbc16cd9df1dd90).

- [`document\xml\xmlCopyChar`](../../docs/core_catalog/bindings/document.lm2#L99308)

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlCopyChar(len := input_len; out := input_out; val := input_val)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parserInternals.h:533](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L533)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_eb38d2c96f982aee).

- [`document\xml\xmlCopyCharMultiByte`](../../docs/core_catalog/bindings/document.lm2#L100882)

  добавить значение char в array

  **Результат:** записано число xmlChar

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlCopyCharMultiByte(out := input_out; val := input_val)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parserInternals.c:1076](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parserInternals.c#L1076) · [parserInternals.h:530](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L530)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_685c16ae92e5f2e8).

- [`document\xml\xmlDOMWrapFreeCtxt`](../../docs/core_catalog/bindings/document.lm2#L107070)

  Освобождает context оболочки DOM.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlDOMWrapFreeCtxt(ctxt := input_ctxt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tree.c:6944](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L6944) · [tree.h:1435](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1435)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_fc08511190d7549c).

- [`document\xml\xmlDOMWrapNewCtxt`](../../docs/core_catalog/bindings/document.lm2#L106510)

  DOM-вспомогательные function-обертки.

  **Результат:** xmlDOMWrapCtxt или NULL в случае внутренней ошибки.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlDOMWrapNewCtxt()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [tree.c:6927](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L6927) · [tree.h:1429](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1429)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_15b14901d93f568f).

- [`document\xml\xmlDllMain`](../../docs/core_catalog/bindings/document.lm2#L99684)

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlDllMain(hinstDLL := input_hinstDLL; fdwReason := input_fdwReason; lpvReserved := input_lpvReserved)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [threads.h:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/threads.h#L70)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_d610fbd39738b99e).

- [`document\xml\xmlFreeInputStream`](../../docs/core_catalog/bindings/document.lm2#L108288)

  Освободите input stream.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlFreeInputStream(input := input_input)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parserInternals.c:1762](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parserInternals.c#L1762) · [parserInternals.h:317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L317)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_ba50164d1a5d0705).

- [`document\xml\xmlFreeMutex`](../../docs/core_catalog/bindings/document.lm2#L107479)

  Освободите mutex.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlFreeMutex(tok := input_tok)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [threads.c:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/threads.c#L102) · [threads.h:41](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/threads.h#L41)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_896f6b2835214e7d).

- [`document\xml\xmlFreeRMutex`](../../docs/core_catalog/bindings/document.lm2#L108384)

  Используется для освобождения ресурсов, связанных с реентерабельным mutex.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlFreeRMutex(tok := input_tok)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [threads.c:212](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/threads.c#L212) · [threads.h:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/threads.h#L50)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_26549aeba6394ce6).

- [`document\xml\xmlHasFeature`](../../docs/core_catalog/bindings/document.lm2#L97377)

  Проверяет, была ли скомпилирована библиотека с заданной функцией.

  **Результат:** ноль (0), если функция не существует или запрошена неизвестная функция, в противном случае ненулевое значение.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlHasFeature(feature := input_feature)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parser.c:487](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L487) · [parser.h:2156](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L2156)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_526e0055397c2431).

- [`document\xml\xmlInputSetEncodingHandler`](../../docs/core_catalog/bindings/document.lm2#L104087)

  Используйте обработчик кодирования для декодирования входных данных.

  **Результат:** код xmlParserErrors.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlInputSetEncodingHandler(input := input_input; handler := input_handler)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parserInternals.c:1342](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parserInternals.c#L1342) · [parser.h:2071](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L2071)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_41a104c4b967de4a).

- [`document\xml\xmlIsLetter`](../../docs/core_catalog/bindings/document.lm2#L97477)

  Проверьте, разрешен ли персонаж постановкой

  **Результат:** 0, если нет, в противном случае ненулевое значение

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlIsLetter(c := input_c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parserInternals.c:571](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parserInternals.c#L571) · [parserInternals.h:256](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L256)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_0dc151dc35bd3404).

- [`document\xml\xmlKeepBlanksDefault`](../../docs/core_catalog/bindings/document.lm2#L97596)

  Установите и верните предыдущее значение для поддержки текстовых узлов с пробелами по умолчанию.

  **Результат:** последнее значение 0 для отсутствия замены, 1 для замены.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlKeepBlanksDefault(val := input_val)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parserInternals.c:3721](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parserInternals.c#L3721) · [parser.h:1417](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1417)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_1f0b12d39cc8555e).

- [`document\xml\xmlLineNumbersDefault`](../../docs/core_catalog/bindings/document.lm2#L97605)

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlLineNumbersDefault(val := input_val)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parser.h:1425](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1425)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_e4e559cb414fb609).

- [`document\xml\xmlLockLibrary`](../../docs/core_catalog/bindings/document.lm2#L106615)

  #xmlLockLibrary используется для снятия повторной lock библиотеки libxml2.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlLockLibrary()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [threads.c:289](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/threads.c#L289) · [threads.h:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/threads.h#L59)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_423cc3f828f6f46f).

- [`document\xml\xmlMutexLock`](../../docs/core_catalog/bindings/document.lm2#L107485)

  #xmlMutexLock используется для lock token libxml2.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlMutexLock(tok := input_tok)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [threads.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/threads.c#L117) · [threads.h:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/threads.h#L37)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_44c9f078d73c74f5).

- [`document\xml\xmlMutexUnlock`](../../docs/core_catalog/bindings/document.lm2#L107491)

  #xmlMutexUnlock используется для разблокировки token libxml2.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlMutexUnlock(tok := input_tok)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [threads.c:139](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/threads.c#L139) · [threads.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/threads.h#L39)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_ffd88a243a1e107b).

- [`document\xml\xmlNewIOInputStream`](../../docs/core_catalog/bindings/document.lm2#L103821)

  Создайте новую structure input stream, инкапсулирующую `input` в stream, подходящий для анализатора.

  **Результат:** новый input stream или NULL

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlNewIOInputStream(ctxt := input_ctxt; input := input_input; enc := input_enc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parserInternals.c:2183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parserInternals.c#L2183) · [parser.h:1644](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1644)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_2fe969ac4644c1b8).

- [`document\xml\xmlNewInputFromFd`](../../docs/core_catalog/bindings/document.lm2#L98065)

  Создает новый ввод синтаксического анализатора для чтения из file descriptor.

  **Результат:** новый ввод синтаксического анализатора или NULL, если memory allocation не удалось.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlNewInputFromFd(url := input_url; fd := input_fd; flags := input_flags)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parserInternals.c:1996](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parserInternals.c#L1996) · [parser.h:2065](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L2065)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_52b9a3e59feae6fa).

- [`document\xml\xmlNewInputFromFile`](../../docs/core_catalog/bindings/document.lm2#L103350)

  Создайте новый input stream на основе файла или URL.

  **Результат:** новый input stream или NULL в случае ошибки

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlNewInputFromFile(ctxt := input_ctxt; filename := input_filename)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parserInternals.c:2492](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parserInternals.c#L2492) · [parserInternals.h:319](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L319)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_21aae1c35d76d07a).

- [`document\xml\xmlNewInputFromIO`](../../docs/core_catalog/bindings/document.lm2#L97896)

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlNewInputFromIO(url := input_url; ioRead := input_ioRead; ioClose := input_ioClose; ioCtxt := input_ioCtxt; flags := input_flags)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parser.h:2067](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L2067)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_3f0b56fbcb92f06e).

- [`document\xml\xmlNewInputFromMemory`](../../docs/core_catalog/bindings/document.lm2#L97704)

  Создает новый ввод синтаксического анализатора для чтения из области memory.

  **Результат:** новый ввод синтаксического анализатора или NULL, если memory allocation не удалось.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlNewInputFromMemory(url := input_url; mem := input_mem; size := input_size; flags := input_flags)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parserInternals.c:1868](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parserInternals.c#L1868) · [parser.h:2059](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L2059)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_25694607fddf3ebe).

- [`document\xml\xmlNewInputFromString`](../../docs/core_catalog/bindings/document.lm2#L97740)

  Создает новый вход синтаксического анализатора для чтения из string с нулевым завершением.

  **Результат:** новый ввод синтаксического анализатора или NULL, если memory allocation не удалось.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlNewInputFromString(url := input_url; str := input_str; flags := input_flags)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parserInternals.c:1935](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parserInternals.c#L1935) · [parser.h:2062](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L2062)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_2935db306355da34).

- [`document\xml\xmlNewInputFromUrl`](../../docs/core_catalog/bindings/document.lm2#L97838)

  Новый вход API

  **Результат:** код xmlParserErrors.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlNewInputFromUrl(url := input_url; flags := input_flags; out := input_out)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parserInternals.c:2420](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parserInternals.c#L2420) · [parser.h:2051](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L2051)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_8f05b17feba362f1).

- [`document\xml\xmlNewInputStream`](../../docs/core_catalog/bindings/document.lm2#L108214)

  Создайте новую structure input stream.

  **Результат:** новый input stream или NULL

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlNewInputStream(ctxt := input_ctxt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parserInternals.c:1780](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parserInternals.c#L1780) · [parserInternals.h:322](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L322)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_e92b5e6dc0cced36).

- [`document\xml\xmlNewMutex`](../../docs/core_catalog/bindings/document.lm2#L106530)

  #xmlNewMutex используется для выделения структуры token libxml2 для использования при синхронизации доступа к данным.

  **Результат:** новый простой pointer mutex или NULL в случае ошибки

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlNewMutex()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [threads.c:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/threads.c#L67) · [threads.h:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/threads.h#L35)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_bfc634087b6dd4c5).

- [`document\xml\xmlNewRMutex`](../../docs/core_catalog/bindings/document.lm2#L106551)

  Используется для выделения реентерабельного mutex для использования при синхронизации доступа к данным. token_r — это повторная lock, поэтому она полезна для синхронизации доступа к structure данных, которыми можно манипулировать рекурсивно.

  **Результат:** новый реентерабельный pointer mutex или NULL в случае ошибки

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlNewRMutex()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [threads.c:175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/threads.c#L175) · [threads.h:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/threads.h#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_95f615d08066fd90).

- [`document\xml\xmlNewStringInputStream`](../../docs/core_catalog/bindings/document.lm2#L103436)

  input stream.

  **Результат:** новый input stream

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlNewStringInputStream(ctxt := input_ctxt; buffer := input_buffer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parserInternals.c:2255](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parserInternals.c#L2255) · [parserInternals.h:294](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L294)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_d09217854fd86464).

- [`document\xml\xmlPedanticParserDefault`](../../docs/core_catalog/bindings/document.lm2#L97612)

  Установите и верните предыдущее значение для включения педантичных предупреждений.

  **Результат:** последнее значение 0 для отсутствия замены, 1 для замены.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlPedanticParserDefault(val := input_val)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parserInternals.c:3673](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parserInternals.c#L3673) · [parser.h:1422](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1422)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_9cf527b7bee86fd6).

- [`document\xml\xmlRMutexLock`](../../docs/core_catalog/bindings/document.lm2#L108390)

  #xmlRMutexLock используется для lock libxml2 token_r.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlRMutexLock(tok := input_tok)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [threads.c:227](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/threads.c#L227) · [threads.h:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/threads.h#L46)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_ef2b5f08ed853ab0).

- [`document\xml\xmlRMutexUnlock`](../../docs/core_catalog/bindings/document.lm2#L108395)

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlRMutexUnlock(tok := input_tok)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [threads.h:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/threads.h#L48)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_4e2146339002990b).

- [`document\xml\xmlRecoverDoc`](../../docs/core_catalog/bindings/document.lm2#L96709)

  Режим восстановления

  **Результат:** результирующее дерево документов или NULL в случае неудачи

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlRecoverDoc(cur := input_cur)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parser.c:12581](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L12581) · [parser.h:1450](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1450)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_632eac82877d0a2a).

- [`document\xml\xmlRecoverFile`](../../docs/core_catalog/bindings/document.lm2#L96442)

  Разберите файл XML и постройте дерево. Автоматическая поддержка сжатых документов ZLIB/Compress предоставляется по умолчанию, если они обнаружены во время компиляции. В случае, если документ некорректно сформирован, он все равно пытается построить дерево.

  **Результат:** результирующее дерево документов или NULL в случае неудачи

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlRecoverFile(filename := input_filename)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parser.c:12619](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L12619) · [parser.h:1462](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1462)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_00f00a466db71651).

- [`document\xml\xmlRecoverMemory`](../../docs/core_catalog/bindings/document.lm2#L97947)

  Разберите блок memory XML и постройте дерево. В случае, если документ имеет некорректный формат, в любом случае предпринимается попытка построить дерево.

  **Результат:** результирующее дерево документа или NULL в случае ошибки

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlRecoverMemory(buffer := input_buffer; size := input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parser.c:12857](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L12857) · [parser.h:1458](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1458)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_4b162ca49abbb20e).

- [`document\xml\xmlRelaxParserSetFlag`](../../docs/core_catalog/bindings/document.lm2#L104242)

  Полуприватная function, используемая для передачи информации в context синтаксического анализатора, который представляет собой комбинацию xmlRelaxNGParserFlag.

  **Результат:** 0 в случае успеха и -1 в случае ошибки.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlRelaxParserSetFlag(ctxt := input_ctxt; flag := input_flag)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [relaxng.c:1319](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/relaxng.c#L1319) · [relaxng.h:136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/relaxng.h#L136)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_67f025d4bf08c1c7).

- [`document\xml\xmlRelaxParserSetIncLImit`](../../docs/core_catalog/bindings/document.lm2#L104256)

  Полуприватная function, используемая для установки ограничения рекурсии включения в context синтаксического анализатора. Установите значение 0, чтобы использовать значение по умолчанию.

  **Результат:** 0 в случае успеха и -1 в случае ошибки.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlRelaxParserSetIncLImit(ctxt := input_ctxt; limit := input_limit)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [relaxng.c:1343](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/relaxng.c#L1343) · [relaxng.h:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/relaxng.h#L140)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_33ef8fdb03454863).

- [`document\xml\xmlSetupParserForBuffer`](../../docs/core_catalog/bindings/document.lm2#L103142)

  Настройте context синтаксического анализатора для анализа нового buffer; Удаляет любое предыдущее содержимое из context синтаксического анализатора. parameter buffer не должен быть NULL, но parameter имени файла может быть

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlSetupParserForBuffer(ctxt := input_ctxt; buffer := input_buffer; filename := input_filename)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parser.c:12640](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L12640) · [parser.h:1607](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1607)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_4898bab4ef050ac4).

- [`document\xml\xmlSplitQName`](../../docs/core_catalog/bindings/document.lm2#L103400)

  namespace.

  **Результат:** локальная часть и префикс обновляются, чтобы получить префикс, если таковой имеется.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlSplitQName(ctxt := input_ctxt; name := input_name; prefix := input_prefix)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parser.c:2927](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L2927) · [parserInternals.h:324](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L324)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_8cf0e59fb9025e1b).

- [`document\xml\xmlStopParser`](../../docs/core_catalog/bindings/document.lm2#L108268)

  Блокирует дальнейшую обработку parser

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlStopParser(ctxt := input_ctxt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parser.c:11422](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L11422) · [parser.h:1419](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1419)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_0e8c5be95fbc6b98).

- [`document\xml\xmlSwitchEncoding`](../../docs/core_catalog/bindings/document.lm2#L103464)

  Используйте кодировку, указанную в перечислении, для декодирования входных данных. Это переопределяет кодировку, указанную в объявлении XML.

  **Результат:** 0 в случае успеха, -1 в противном случае.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlSwitchEncoding(ctxt := input_ctxt; enc := input_enc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parserInternals.c:1250](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parserInternals.c#L1250) · [parserInternals.h:280](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L280)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_f1bf4fbe0fabbcf1).

- [`document\xml\xmlSwitchEncodingName`](../../docs/core_catalog/bindings/document.lm2#L103337)

  Используйте указанную кодировку для декодирования входных данных. Это переопределяет кодировку, указанную в объявлении XML.

  **Результат:** 0 в случае успеха, -1 в противном случае.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlSwitchEncodingName(ctxt := input_ctxt; encoding := input_encoding)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parserInternals.c:1321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parserInternals.c#L1321) · [parserInternals.h:283](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L283)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_2a113b931bab5b3e).

- [`document\xml\xmlSwitchInputEncoding`](../../docs/core_catalog/bindings/document.lm2#L103855)

  Используйте обработчик кодирования для декодирования входных данных.

  **Результат:** 0 в случае успеха, -1 в противном случае.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlSwitchInputEncoding(ctxt := input_ctxt; input := input_input; handler := input_handler)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parserInternals.c:1440](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parserInternals.c#L1440) · [parserInternals.h:290](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L290)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_27b3b1a426557c90).

- [`document\xml\xmlSwitchToEncoding`](../../docs/core_catalog/bindings/document.lm2#L103684)

  Используйте обработчик кодирования для декодирования входных данных.

  **Результат:** 0 в случае успеха, -1 в противном случае.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlSwitchToEncoding(ctxt := input_ctxt; handler := input_handler)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parserInternals.c:1463](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parserInternals.c#L1463) · [parserInternals.h:286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L286)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_59c955ebd940bd6a).

- [`document\xml\xmlThrDefGetWarningsDefaultValue`](../../docs/core_catalog/bindings/document.lm2#L97538)

  Установите значение по умолчанию для каждого thread.

  **Результат:** старое значение

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlThrDefGetWarningsDefaultValue(v := input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [globals.c:909](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/globals.c#L909) · [parser.h:1444](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1444)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_455a5058a4b89c65).

- [`document\xml\xmlThrDefKeepBlanksDefaultValue`](../../docs/core_catalog/bindings/document.lm2#L97552)

  Установите значение по умолчанию для каждого thread.

  **Результат:** старое значение

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlThrDefKeepBlanksDefaultValue(v := input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [globals.c:980](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/globals.c#L980) · [parser.h:1432](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1432)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_dc2e9659e030a648).

- [`document\xml\xmlThrDefLineNumbersDefaultValue`](../../docs/core_catalog/bindings/document.lm2#L97557)

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlThrDefLineNumbersDefaultValue(v := input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [parser.h:1438](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1438)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_27a21dd02a1d7452).

- [`document\xml\xmlThrDefPedanticParserDefaultValue`](../../docs/core_catalog/bindings/document.lm2#L97571)

  Установите значение по умолчанию для каждого thread.

  **Результат:** старое значение

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlThrDefPedanticParserDefaultValue(v := input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [globals.c:1027](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/globals.c#L1027) · [parser.h:1435](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1435)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_cefbfbbfe618fab1).

- [`document\xml\xmlUnlockLibrary`](../../docs/core_catalog/bindings/document.lm2#L106639)

  #xmlUnlockLibrary используется для снятия повторной lock библиотеки libxml2.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlUnlockLibrary()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [threads.c:299](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/threads.c#L299) · [threads.h:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/threads.h#L61)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_d9a9b4bf6cb93e5b).

[Все группы операторов](../operators.ru.md) · [Документы XML](document-xml.ru.md)
