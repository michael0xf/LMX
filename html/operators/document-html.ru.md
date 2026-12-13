# Документы HTML

Документы HTML — библиотеки Hubbub и libxml2.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\html`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| Hubbub | [Справка](../../docs/core_catalog/bindings/netsurf_extra_libhubbub.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/netsurf_extra_libhubbub.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L62837) | Пошаговая токенизация и построение HTML-дерева с настройками парсера и синхронными обработчиками. |
| libxml2 | [Справка](../../docs/core_catalog/bindings/scientific_formats_libxml2.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L63016) | Разбор, создание и изменение XML, поиск XPath и проверка документов. |

## Содержание

- [Разбор HTML](#purpose-parsing)
- [Вывод HTML](#purpose-serialization)
- [Дерево, элементы и свойства](#purpose-tree)

<a id="purpose-parsing"></a>
## Разбор HTML

HTML разбирают целиком или порциями через контекст. libxml2 строит дерево либо вызывает SAX-обработчики; Hubbub предоставляет собственный поток событий HTML.

### Создание и настройка парсера

| Аргументы | Назначение и использование |
| --- | --- |
| `ctxt`, `parser` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `filename`, `size`, `enc`, `options`, `buffer`, `chunk`, `encoding` | Файл/URI, дескриптор или порция исходных байтов с длиной. Encoding задаёт кодировку, options — режим разбора; terminate завершает push-поток. |
| `sax`, `user_data`, `userData` | SAX и I/O-обработчики с пользовательским состоянием. Err/warn/serror получают диагностику; ioread/ioclose обслуживают открытый источник. |

- [`document\html\htmlCreateFileParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L63099)

  Создайте context синтаксического анализатора для чтения из файла.

  **Результат:** новый context синтаксического анализатора или NULL, если memory allocation не удалось.

  **Форма вызова [`htmlCreateFileParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L63099):**

  ```lm2
  document\html\libxml2\htmlCreateFileParserCtxt(input_filename input_encoding)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарел: используйте #htmlNewParserCtxt и #htmlCtxtReadFile.

  Кодировка, отличная от NULL, переопределяет объявления кодировки в документе.

  Автоматическая поддержка сжатых документов ZLIB/Compress предоставляется по умолчанию, если они обнаружены во время компиляции.

  </details>

  **Реализация C:** [HTMLparser.c:5322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=ru#line-5322)

  Источник: [HTMLparser.c:5307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=ru#line-5307) · [HTMLparser.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FHTMLparser.h&lang=ru#line-162) · [Адаптер LMX: document.lm2:63091](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63091)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_8393bec132e885e2).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlCreateMemoryParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L63209)

  Создайте context синтаксического анализатора для документа HTML, находящегося в memory. input buffer не должен содержать null terminator.

  **Результат:** новый context parser или NULL

  **Форма вызова [`htmlCreateMemoryParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L63209):**

  ```lm2
  document\html\libxml2\htmlCreateMemoryParserCtxt(input_buffer input_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарел: используйте #htmlNewParserCtxt и #htmlCtxtReadMemory.

  </details>

  **Реализация C:** [HTMLparser.c:4681](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=ru#line-4681)

  Источник: [HTMLparser.c:4670](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=ru#line-4670) · [HTMLparser.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FHTMLparser.h&lang=ru#line-147) · [Адаптер LMX: document.lm2:63199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63199)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_5c226153d6de3468).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlCreatePushParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L63526)

  Интерфейсы для режима Push.

  **Результат:** новый context синтаксического анализатора или NULL, если memory allocation не удалось.

  **Форма вызова [`htmlCreatePushParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L63526):**

  ```lm2
  document\html\libxml2\htmlCreatePushParserCtxt(input_sax input_user_data input_chunk input_size input_filename input_enc)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Создайте context синтаксического анализатора для использования parser HTML в режиме push.

  </details>

  **Реализация C:** [HTMLparser.c:5218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=ru#line-5218)

  Источник: [HTMLparser.c:5205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=ru#line-5205) · [HTMLparser.h:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FHTMLparser.h&lang=ru#line-193) · [Адаптер LMX: document.lm2:63509](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63509)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_d8af7ab2f6a3d1dd).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlCtxtReset`](../../docs/core_catalog/bindings/document.lm2#L64001)

  Сбросить context parser

  **Форма вызова [`htmlCtxtReset`](../../docs/core_catalog/bindings/document.lm2#L64001):**

  ```lm2
  document\html\libxml2\htmlCtxtReset(input_ctxt)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  То же, что #xmlCtxtReset.

  </details>

  **Реализация C:** [HTMLparser.c:5491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=ru#line-5491)

  Источник: [HTMLparser.c:5483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=ru#line-5483) · [HTMLparser.h:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FHTMLparser.h&lang=ru#line-299) · [Адаптер LMX: document.lm2:63996](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63996)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_b9a749a3cfdd86f8).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlCtxtSetOptions`](../../docs/core_catalog/bindings/document.lm2#L63469)

  Применяет параметры к context синтаксического анализатора. Неустановленные параметры удаляются.

  **Результат:** 0 в случае успеха, набор неизвестных или нереализованных опций в случае ошибки.

  **Форма вызова [`htmlCtxtSetOptions`](../../docs/core_catalog/bindings/document.lm2#L63469):**

  ```lm2
  document\html\libxml2\htmlCtxtSetOptions(input_ctxt input_options)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  поскольку: 2.14.0

  В более старых версиях вы можете использовать #htmlCtxtUseOptions.

  </details>

  **Реализация C:** [HTMLparser.c:5567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=ru#line-5567)

  Источник: [HTMLparser.c:5553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=ru#line-5553) · [HTMLparser.h:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FHTMLparser.h&lang=ru#line-301) · [Адаптер LMX: document.lm2:63460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63460)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_54666ed822a6148a).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlCtxtUseOptions`](../../docs/core_catalog/bindings/document.lm2#L63477)

  Применяет параметры к context синтаксического анализатора. Следующие параметры никогда не сбрасываются и могут быть только включены:

  **Результат:** 0 в случае успеха, набор неизвестных или нереализованных опций в случае ошибки.

  **Форма вызова [`htmlCtxtUseOptions`](../../docs/core_catalog/bindings/document.lm2#L63477):**

  ```lm2
  document\html\libxml2\htmlCtxtUseOptions(input_ctxt input_options)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарел: используйте #htmlCtxtSetOptions.

  - HTML_PARSE_NODEFDTD
  - HTML_PARSE_NOERROR
  - HTML_PARSE_NOWARNING
  - HTML_PARSE_NOIMPLIED
  - HTML_PARSE_COMPACT
  - HTML_PARSE_HUGE
  - HTML_PARSE_IGNORE_ENC
  - HTML_PARSE_BIG_LINES

  </details>

  **Реализация C:** [HTMLparser.c:5593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=ru#line-5593)

  Источник: [HTMLparser.c:5572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=ru#line-5572) · [HTMLparser.h:304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FHTMLparser.h&lang=ru#line-304) · [Адаптер LMX: document.lm2:63460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63460)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_fc747a640127d44a).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlFreeParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L64007)

  Освободите всю memory, используемую context анализатора. Однако проанализированный документ в `ctxt->myDoc` не освобождается.

  **Форма вызова [`htmlFreeParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L64007):**

  ```lm2
  document\html\libxml2\htmlFreeParserCtxt(input_ctxt)
  ```

  **Реализация C:** [HTMLparser.c:4583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=ru#line-4583)

  Источник: [HTMLparser.c:4576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=ru#line-4576) · [HTMLparser.h:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FHTMLparser.h&lang=ru#line-211) · [Адаптер LMX: document.lm2:63996](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63996)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_9ad7ae0db4d717ae).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlNewParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L63885)

  Выделите и инициализируйте новый context анализатора HTML.

  **Результат:** htmlParserCtxt или NULL в случае ошибки распределения

  **Форма вызова [`htmlNewParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L63885):**

  ```lm2
  document\html\libxml2\htmlNewParserCtxt()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это можно использовать для анализа документов HTML в деревья DOM с такими function, как #xmlCtxtReadFile или #xmlCtxtReadMemory.

  См. #htmlCtxtUseOptions для опций синтаксического анализатора.

  См. #xmlCtxtSetErrorHandler для расширенной обработки ошибок.

  См. #htmlNewSAXParserCtxt для пользовательских parser SAX.

  </details>

  **Реализация C:** [HTMLparser.c:4603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=ru#line-4603)

  Источник: [HTMLparser.c:4588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=ru#line-4588) · [HTMLparser.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FHTMLparser.h&lang=ru#line-141) · [Адаптер LMX: document.lm2:63878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63878)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_9d8fb9ada012a8a9).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlNewSAXParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L63388)

  Выделите и инициализируйте новый context анализатора HTML SAX . Если `userData` — NULL, context анализатора будет передан как пользовательские данные.

  **Результат:** htmlParserCtxt или NULL в случае ошибки распределения

  **Форма вызова [`htmlNewSAXParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L63388):**

  ```lm2
  document\html\libxml2\htmlNewSAXParserCtxt(input_sax input_userData)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  поскольку: 2.11.0

  Если вы хотите поддерживать более старые версии, лучше всего вызвать
  #htmlNewParserCtxt и установите `ctxt->sax` с присвоением структуры.

  См. также #htmlNewParserCtxt.

  </details>

  **Реализация C:** [HTMLparser.c:4624](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=ru#line-4624)

  Источник: [HTMLparser.c:4608](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=ru#line-4608) · [HTMLparser.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FHTMLparser.h&lang=ru#line-143) · [Адаптер LMX: document.lm2:63378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63378)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_59fef8f394eab9e5).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\hubbub_parser_create`](../../docs/core_catalog/bindings/document.lm2#L62924)

  Создать анализатор шума

  **Результат:** HUBBUB_OK в случае успеха, HUBBUB_BADPARM в случае неверных parameter, HUBBUB_NOMEM в случае нехватки memory, HUBBUB_BADENCODING, если `enc` не поддерживается.

  **Форма вызова [`hubbub_parser_create`](../../docs/core_catalog/bindings/document.lm2#L62924):**

  ```lm2
  document\html\libhubbub\hubbub_parser_create(input_enc input_fix_enc input_parser)
  ```

  **Реализация C:** [parser.c:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Fsrc%2Fparser.c&lang=ru#line-41)

  Источник: [parser.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Fsrc%2Fparser.c&lang=ru#line-30) · [parser.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Finclude%2Fhubbub%2Fparser.h&lang=ru#line-66) · [Адаптер LMX: document.lm2:62912](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-62912)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libhubbub.ru.md#method-capi_86a323297ca71ae4).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Исходник C: parser.h:67 (libhubbub: hubbub_parser_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Finclude%2Fhubbub%2Fparser.h&lang=ru#line-67) · [Адаптер LMX: document.lm2:62912](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-62912)

- [`document\html\hubbub_parser_destroy`](../../docs/core_catalog/bindings/document.lm2#L62998)

  Уничтожить parser гомона

  **Результат:** HUBBUB_OK в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`hubbub_parser_destroy`](../../docs/core_catalog/bindings/document.lm2#L62998):**

  ```lm2
  document\html\libhubbub\hubbub_parser_destroy(input_parser)
  ```

  <a id="worked-capi_8d1840bcbefef2a3"></a>
  **Пример на LMX · `hubbub_parser_destroy`**

  Соберём входные данные для `hubbub_parser_destroy` в одном описании метода.

  ```lm2
  ReadHubbubParserDestroy:
      @document\html\libhubbub\hubbub_parser: parser
      return: document\html\libhubbub\hubbub_error
      run:
          return: document\html\libhubbub\hubbub_parser_destroy(parser)
  ```

  При вызове `run` получим значение типа `hubbub_error`. Его можно передать следующему методу с таким же типом входа.

  **Реализация C:** [parser.c:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Fsrc%2Fparser.c&lang=ru#line-102)

  Источник: [parser.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Fsrc%2Fparser.c&lang=ru#line-96) · [parser.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Finclude%2Fhubbub%2Fparser.h&lang=ru#line-69) · [Адаптер LMX: document.lm2:62984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-62984)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libhubbub.ru.md#method-capi_8d1840bcbefef2a3).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Исходник C: parser.h:70 (libhubbub: hubbub_parser_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Finclude%2Fhubbub%2Fparser.h&lang=ru#line-70) · [Адаптер LMX: document.lm2:62984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-62984)

- [`document\html\hubbub_parser_read_charset`](../../docs/core_catalog/bindings/document.lm2#L62979)

  Прочитать кодировку документа

  **Результат:** pointer на имя набора символов (постоянный; не освобождать) или NULL, если неизвестно.

  **Форма вызова [`hubbub_parser_read_charset`](../../docs/core_catalog/bindings/document.lm2#L62979):**

  ```lm2
  document\html\libhubbub\hubbub_parser_read_charset(input_parser input_source)
  ```

  **Реализация C:** [parser.c:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Fsrc%2Fparser.c&lang=ru#line-305)

  Источник: [parser.c:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Fsrc%2Fparser.c&lang=ru#line-298) · [parser.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Finclude%2Fhubbub%2Fparser.h&lang=ru#line-101) · [Адаптер LMX: document.lm2:62970](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-62970)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libhubbub.ru.md#method-capi_e2784a553a9c62f1).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Исходник C: parser.h:102 (libhubbub: hubbub_parser_read_charset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Finclude%2Fhubbub%2Fparser.h&lang=ru#line-102) · [Адаптер LMX: document.lm2:62970](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-62970)

- [`document\html\hubbub_parser_setopt`](../../docs/core_catalog/bindings/document.lm2#L62965)

  Настройка parser хаба

  **Результат:** HUBBUB_OK в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`hubbub_parser_setopt`](../../docs/core_catalog/bindings/document.lm2#L62965):**

  ```lm2
  document\html\libhubbub\hubbub_parser_setopt(input_parser input_type input_params)
  ```

  **Реализация C:** [parser.c:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Fsrc%2Fparser.c&lang=ru#line-126)

  Источник: [parser.c:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Fsrc%2Fparser.c&lang=ru#line-118) · [parser.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Finclude%2Fhubbub%2Fparser.h&lang=ru#line-72) · [Адаптер LMX: document.lm2:62954](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-62954)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libhubbub.ru.md#method-capi_53e6c2b008cdd53d).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Исходник C: parser.h:73 (libhubbub: hubbub_parser_setopt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Finclude%2Fhubbub%2Fparser.h&lang=ru#line-73) · [Адаптер LMX: document.lm2:62954](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-62954)

### Разбор документа и порций

| Аргументы | Назначение и использование |
| --- | --- |
| `ctxt`, `cur`, `parser` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `encoding`, `options`, `URL`, `filename`, `size`, `fd`, `buffer`, `len` | Файл/URI, дескриптор или порция исходных байтов с длиной. Encoding задаёт кодировку, options — режим разбора; terminate завершает push-поток. |
| `sax`, `ioread`, `ioclose`, `ioctx`, `userData` | SAX и I/O-обработчики с пользовательским состоянием. Err/warn/serror получают диагностику; ioread/ioclose обслуживают открытый источник. |

- [`document\html\htmlCtxtParseDocument`](../../docs/core_catalog/bindings/document.lm2#L63504)

  Разберите документ HTML и верните результирующее дерево документа.

  **Результат:** результирующее дерево документов или NULL

  **Форма вызова [`htmlCtxtParseDocument`](../../docs/core_catalog/bindings/document.lm2#L63504):**

  ```lm2
  document\html\libxml2\htmlCtxtParseDocument(input_ctxt input_input)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  с: 2.13.0

  </details>

  **Реализация C:** [HTMLparser.c:5622](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=ru#line-5622)

  Источник: [HTMLparser.c:5612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=ru#line-5612) · [HTMLparser.h:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FHTMLparser.h&lang=ru#line-334) · [Адаптер LMX: document.lm2:63495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63495)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_11f1ae941b26a5e2).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlCtxtReadDoc`](../../docs/core_catalog/bindings/document.lm2#L63816)

  Разберите документ HTML в memory и постройте дерево.

  **Результат:** Полученное дерево документа.

  **Форма вызова [`htmlCtxtReadDoc`](../../docs/core_catalog/bindings/document.lm2#L63816):**

  ```lm2
  document\html\libxml2\htmlCtxtReadDoc(input_ctxt input_cur input_URL input_encoding input_options)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Подробнее см. #htmlCtxtUseOptions.

  </details>

  **Реализация C:** [HTMLparser.c:5850](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=ru#line-5850)

  Источник: [HTMLparser.c:5837](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=ru#line-5837) · [HTMLparser.h:337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FHTMLparser.h&lang=ru#line-337) · [Адаптер LMX: document.lm2:63802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63802)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_ed04e8707b462b55).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlCtxtReadFd`](../../docs/core_catalog/bindings/document.lm2#L63797)

  Проанализируйте HTML из file descriptor и постройте дерево.

  **Результат:** Полученное дерево документа.

  **Форма вызова [`htmlCtxtReadFd`](../../docs/core_catalog/bindings/document.lm2#L63797):**

  ```lm2
  document\html\libxml2\htmlCtxtReadFd(input_ctxt input_fd input_URL input_encoding input_options)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Подробнее см. #htmlCtxtUseOptions.

  обратите внимание, что file descriptor не будет закрыт при освобождении или сбросе context.

  </details>

  **Реализация C:** [HTMLparser.c:5950](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=ru#line-5950)

  Источник: [HTMLparser.c:5934](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=ru#line-5934) · [HTMLparser.h:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FHTMLparser.h&lang=ru#line-355) · [Адаптер LMX: document.lm2:63783](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63783)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_bb909daa38e0818c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlCtxtReadFile`](../../docs/core_catalog/bindings/document.lm2#L63757)

  Анализируйте файл HTML из файловой системы, сети или пользовательского loader ресурсов.

  **Результат:** Полученное дерево документа.

  **Форма вызова [`htmlCtxtReadFile`](../../docs/core_catalog/bindings/document.lm2#L63757):**

  ```lm2
  document\html\libxml2\htmlCtxtReadFile(input_ctxt input_filename input_encoding input_options)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Подробнее см. #htmlCtxtUseOptions.

  </details>

  **Реализация C:** [HTMLparser.c:5882](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=ru#line-5882)

  Источник: [HTMLparser.c:5869](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=ru#line-5869) · [HTMLparser.h:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FHTMLparser.h&lang=ru#line-343) · [Адаптер LMX: document.lm2:63745](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63745)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_1b903145c34b1de2).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlCtxtReadIO`](../../docs/core_catalog/bindings/document.lm2#L63839)

  Разберите документ HTML на основе function ввода-вывода, исходного кода и постройте дерево.

  **Результат:** Полученное дерево документа.

  **Форма вызова [`htmlCtxtReadIO`](../../docs/core_catalog/bindings/document.lm2#L63839):**

  ```lm2
  document\html\libxml2\htmlCtxtReadIO(input_ctxt input_ioread input_ioclose input_ioctx input_URL input_encoding input_options)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Подробнее см. #htmlCtxtUseOptions.

  </details>

  **Реализация C:** [HTMLparser.c:5983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=ru#line-5983)

  Источник: [HTMLparser.c:5968](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=ru#line-5968) · [HTMLparser.h:361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FHTMLparser.h&lang=ru#line-361) · [Адаптер LMX: document.lm2:63821](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63821)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_31f4aada4be6f0d2).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlCtxtReadMemory`](../../docs/core_catalog/bindings/document.lm2#L63778)

  Разберите документ HTML в memory и постройте дерево. input buffer не должен содержать null terminator.

  **Результат:** Полученное дерево документа.

  **Форма вызова [`htmlCtxtReadMemory`](../../docs/core_catalog/bindings/document.lm2#L63778):**

  ```lm2
  document\html\libxml2\htmlCtxtReadMemory(input_ctxt input_buffer input_size input_URL input_encoding input_options)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Подробнее см. #htmlCtxtUseOptions.

  </details>

  **Реализация C:** [HTMLparser.c:5915](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=ru#line-5915)

  Источник: [HTMLparser.c:5900](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=ru#line-5900) · [HTMLparser.h:348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FHTMLparser.h&lang=ru#line-348) · [Адаптер LMX: document.lm2:63762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63762)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_e8940987c859ecda).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlParseChunk`](../../docs/core_catalog/bindings/document.lm2#L63455)

  Разобрать фрагмент memory в режиме push-parser.

  **Результат:** код xmlParserErrors (0 в случае успеха).

  **Форма вызова [`htmlParseChunk`](../../docs/core_catalog/bindings/document.lm2#L63455):**

  ```lm2
  document\html\libxml2\htmlParseChunk(input_ctxt input_chunk input_size input_terminate)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Предполагается, что context синтаксического анализатора был инициализирован с помощью
  #htmlCreatePushParserCtxt.

  Последний чанк, который часто бывает пустым, должен быть помечен flag `terminate`. При использовании callback SAX по умолчанию результирующий документ будет доступен в `ctxt->myDoc`. Этот pointer не будет освобожден библиотекой.

  Если документ имеет неправильный формат, для `ctxt->myDoc` устанавливается значение NULL.

  Поскольку 2.14.0, #xmlCtxtGetDocument можно использовать для получения результирующего документа.

  </details>

  **Реализация C:** [HTMLparser.c:5157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=ru#line-5157)

  Источник: [HTMLparser.c:5134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=ru#line-5134) · [HTMLparser.h:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FHTMLparser.h&lang=ru#line-204) · [Адаптер LMX: document.lm2:63443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63443)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_672df058f269aa56).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlParseDoc`](../../docs/core_catalog/bindings/document.lm2#L63402)

  Разберите документ HTML в memory и постройте дерево.

  **Результат:** Полученное дерево документа.

  **Форма вызова [`htmlParseDoc`](../../docs/core_catalog/bindings/document.lm2#L63402):**

  ```lm2
  document\html\libxml2\htmlParseDoc(input_cur input_encoding)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарел: используйте #htmlReadDoc.

  Эта function использует устаревшие параметры глобального синтаксического анализатора.

  </details>

  **Реализация C:** [HTMLparser.c:5302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=ru#line-5302)

  Источник: [HTMLparser.c:5289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=ru#line-5289) · [HTMLparser.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FHTMLparser.h&lang=ru#line-159) · [Адаптер LMX: document.lm2:63393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63393)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_81286061657f6dc4).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlParseDocument`](../../docs/core_catalog/bindings/document.lm2#L63992)

  Разберите документ HTML и вызовите обработчики SAX. Это полезно, если вас интересуют только пользовательские callback SAX. Если вам нужно дерево документов, используйте #htmlCtxtParseDocument.

  **Результат:** 0, -1  в случае ошибки.

  **Форма вызова [`htmlParseDocument`](../../docs/core_catalog/bindings/document.lm2#L63992):**

  ```lm2
  document\html\libxml2\htmlParseDocument(input_ctxt)
  ```

  **Реализация C:** [HTMLparser.c:4397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=ru#line-4397)

  Источник: [HTMLparser.c:4388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=ru#line-4388) · [HTMLparser.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FHTMLparser.h&lang=ru#line-151) · [Адаптер LMX: document.lm2:63984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63984)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_ad5b75884791da72).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlParseElement`](../../docs/core_catalog/bindings/document.lm2#L63980)

  Это сохранено для совместимости с предыдущими версиями кода.

  **Форма вызова [`htmlParseElement`](../../docs/core_catalog/bindings/document.lm2#L63980):**

  ```lm2
  document\html\libxml2\htmlParseElement(input_ctxt)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  </details>

  **Реализация C:** [HTMLparser.c:4307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=ru#line-4307)

  Источник: [HTMLparser.c:4299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=ru#line-4299) · [HTMLparser.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FHTMLparser.h&lang=ru#line-138) · [Адаптер LMX: document.lm2:63974](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63974)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_1dd78901faf0e1aa).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlParseFile`](../../docs/core_catalog/bindings/document.lm2#L63111)

  Разберите файл HTML и постройте дерево.

  **Результат:** Полученное дерево документа.

  **Форма вызова [`htmlParseFile`](../../docs/core_catalog/bindings/document.lm2#L63111):**

  ```lm2
  document\html\libxml2\htmlParseFile(input_filename input_encoding)
  ```

  <a id="worked-capi_63fb2f2c9da20a24"></a>
  **Пример на LMX · `htmlParseFile`**

  Сохраним адрес, возвращённый `htmlParseFile`, и проверим его перед обращением к данным.

  ```lm2
  @document\html\libxml2\xmlDoc: address := document\html\libxml2\htmlParseFile(filename encoding)
  int: hasAddress := address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация C:** [HTMLparser.c:5401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=ru#line-5401)

  Источник: [HTMLparser.c:5392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=ru#line-5392) · [HTMLparser.h:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FHTMLparser.h&lang=ru#line-171) · [Адаптер LMX: document.lm2:63103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63103)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_63fb2f2c9da20a24).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlReadDoc`](../../docs/core_catalog/bindings/document.lm2#L63419)

  Удобная function для анализа документа HTML из string с нулевым завершением.

  **Результат:** полученное дерево документов.

  **Форма вызова [`htmlReadDoc`](../../docs/core_catalog/bindings/document.lm2#L63419):**

  ```lm2
  document\html\libxml2\htmlReadDoc(input_cur input_URL input_encoding input_options)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Подробнее см. #htmlCtxtReadDoc.

  </details>

  **Реализация C:** [HTMLparser.c:5666](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=ru#line-5666)

  Источник: [HTMLparser.c:5653](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=ru#line-5653) · [HTMLparser.h:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FHTMLparser.h&lang=ru#line-307) · [Адаптер LMX: document.lm2:63407](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63407)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_87eccb35e77d2c9f).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlReadFd`](../../docs/core_catalog/bindings/document.lm2#L63294)

  Удобная function для анализа документа HTML по file descriptor.

  **Результат:** Полученное дерево документа.

  **Форма вызова [`htmlReadFd`](../../docs/core_catalog/bindings/document.lm2#L63294):**

  ```lm2
  document\html\libxml2\htmlReadFd(input_fd input_URL input_encoding input_options)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  обратите внимание, что file descriptor не будет закрыт при освобождении или сбросе context.

  Подробнее см. #htmlCtxtReadFd.

  </details>

  **Реализация C:** [HTMLparser.c:5778](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=ru#line-5778)

  Источник: [HTMLparser.c:5762](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=ru#line-5762) · [HTMLparser.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FHTMLparser.h&lang=ru#line-322) · [Адаптер LMX: document.lm2:63282](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63282)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_c3bd21c478838235).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlReadFile`](../../docs/core_catalog/bindings/document.lm2#L63175)

  Удобная function для анализа файла HTML из файловой системы, сети или глобального loader ресурсов, определяемых пользователем.

  **Результат:** полученное дерево документов.

  **Форма вызова [`htmlReadFile`](../../docs/core_catalog/bindings/document.lm2#L63175):**

  ```lm2
  document\html\libxml2\htmlReadFile(input_URL input_encoding input_options)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Подробнее см. #htmlCtxtReadFile.

  </details>

  **Реализация C:** [HTMLparser.c:5701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=ru#line-5701)

  Источник: [HTMLparser.c:5689](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=ru#line-5689) · [HTMLparser.h:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FHTMLparser.h&lang=ru#line-312) · [Адаптер LMX: document.lm2:63164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63164)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_34acf63c3ecc1941).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlReadIO`](../../docs/core_catalog/bindings/document.lm2#L63860)

  Удобная function для анализа документа HTML на основе function ввода-вывода и context.

  **Результат:** Полученное дерево документа.

  **Форма вызова [`htmlReadIO`](../../docs/core_catalog/bindings/document.lm2#L63860):**

  ```lm2
  document\html\libxml2\htmlReadIO(input_ioread input_ioclose input_ioctx input_URL input_encoding input_options)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Подробнее см. #htmlCtxtReadIO.

  </details>

  **Реализация C:** [HTMLparser.c:5814](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=ru#line-5814)

  Источник: [HTMLparser.c:5799](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=ru#line-5799) · [HTMLparser.h:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FHTMLparser.h&lang=ru#line-327) · [Адаптер LMX: document.lm2:63844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63844)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_e7a3144acdb46a0d).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlReadMemory`](../../docs/core_catalog/bindings/document.lm2#L63229)

  Удобная function анализа документа HTML из memory. input buffer не должен содержать null terminator.

  **Результат:** Полученное дерево документа.

  **Форма вызова [`htmlReadMemory`](../../docs/core_catalog/bindings/document.lm2#L63229):**

  ```lm2
  document\html\libxml2\htmlReadMemory(input_buffer input_size input_URL input_encoding input_options)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Подробнее см. #htmlCtxtReadMemory.

  </details>

  **Реализация C:** [HTMLparser.c:5736](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=ru#line-5736)

  Источник: [HTMLparser.c:5722](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=ru#line-5722) · [HTMLparser.h:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FHTMLparser.h&lang=ru#line-316) · [Адаптер LMX: document.lm2:63214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63214)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_8de8fd71e53ca73c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlSAXParseDoc`](../../docs/core_catalog/bindings/document.lm2#L63438)

  Разберите документ HTML в memory. Если sax не NULL, используйте callback SAX для обработки событий синтаксического анализа. Если sax равен NULL, вернитесь к поведению DOM по умолчанию и верните дерево.

  **Результат:** результирующее дерево документа, если только SAX не является NULL или документ неправильно сформирован.

  **Форма вызова [`htmlSAXParseDoc`](../../docs/core_catalog/bindings/document.lm2#L63438):**

  ```lm2
  document\html\libxml2\htmlSAXParseDoc(input_cur input_encoding input_sax input_userData)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарел: используйте #htmlNewSAXParserCtxt и #htmlCtxtReadDoc.

  </details>

  **Реализация C:** [HTMLparser.c:5265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=ru#line-5265)

  Источник: [HTMLparser.c:5249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=ru#line-5249) · [HTMLparser.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FHTMLparser.h&lang=ru#line-154) · [Адаптер LMX: document.lm2:63424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63424)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_4bb4b6c3b7f9c1d9).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlSAXParseFile`](../../docs/core_catalog/bindings/document.lm2#L63194)

  проанализировать файл HTML и построить дерево. Автоматическая поддержка сжатых документов ZLIB/Compress предоставляется по умолчанию, если они обнаружены во время компиляции. Он использует данный функциональный блок SAX для обработки callback синтаксического анализа. Если sax — NULL, вернитесь к процедурам построения дерева по умолчанию DOM.

  **Результат:** результирующее дерево документа, если только SAX не является NULL или документ неправильно сформирован.

  **Форма вызова [`htmlSAXParseFile`](../../docs/core_catalog/bindings/document.lm2#L63194):**

  ```lm2
  document\html\libxml2\htmlSAXParseFile(input_filename input_encoding input_sax input_userData)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарел: используйте #htmlNewSAXParserCtxt и #htmlCtxtReadFile.

  </details>

  **Реализация C:** [HTMLparser.c:5366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=ru#line-5366)

  Источник: [HTMLparser.c:5349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=ru#line-5349) · [HTMLparser.h:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FHTMLparser.h&lang=ru#line-166) · [Адаптер LMX: document.lm2:63180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63180)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_a7c7622ba7fcaac8).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\hubbub_parser_completed`](../../docs/core_catalog/bindings/document.lm2#L62991)

  Сообщите parser, что последний фрагмент данных был проанализирован.

  **Результат:** HUBBUB_OK в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`hubbub_parser_completed`](../../docs/core_catalog/bindings/document.lm2#L62991):**

  ```lm2
  document\html\libhubbub\hubbub_parser_completed(input_parser)
  ```

  **Реализация C:** [parser.c:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Fsrc%2Fparser.c&lang=ru#line-279)

  Источник: [parser.c:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Fsrc%2Fparser.c&lang=ru#line-273) · [parser.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Finclude%2Fhubbub%2Fparser.h&lang=ru#line-98) · [Адаптер LMX: document.lm2:62984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-62984)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libhubbub.ru.md#method-capi_4cd886a8d69706ad).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Исходник C: parser.h:99 (libhubbub: hubbub_parser_completed)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Finclude%2Fhubbub%2Fparser.h&lang=ru#line-99) · [Адаптер LMX: document.lm2:62984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-62984)

- [`document\html\hubbub_parser_insert_chunk`](../../docs/core_catalog/bindings/document.lm2#L62940)

  Вставьте фрагмент данных во input stream parser шума.

  **Результат:** HUBBUB_OK в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`hubbub_parser_insert_chunk`](../../docs/core_catalog/bindings/document.lm2#L62940):**

  ```lm2
  document\html\libhubbub\hubbub_parser_insert_chunk(input_parser input_data input_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эти данные закодированы во входной кодировке

  Вставляет заданные данные во input stream, готовые к анализу, но не вызывает никакой дополнительной обработки входных данных. Это полезно, чтобы позволить callback Hubub добавлять вычисленные данные к входным данным.

  Вставьте фрагмент данных во input stream parser шума.

  Вставляет заданные данные во input stream, готовые к анализу, но не вызывает никакой дополнительной обработки входных данных. Это полезно, чтобы позволить callback Hubub добавлять вычисленные данные к входным данным.

  </details>

  **Реализация C:** [parser.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Fsrc%2Fparser.c&lang=ru#line-218)

  Источник: [parser.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Fsrc%2Fparser.c&lang=ru#line-206) · [parser.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Finclude%2Fhubbub%2Fparser.h&lang=ru#line-82) · [Адаптер LMX: document.lm2:62929](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-62929)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libhubbub.ru.md#method-capi_08a5921e4bfab31c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Исходник C: parser.h:96 (libhubbub: hubbub_parser_insert_chunk)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Finclude%2Fhubbub%2Fparser.h&lang=ru#line-96) · [Адаптер LMX: document.lm2:62929](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-62929)

- [`document\html\hubbub_parser_parse_chunk`](../../docs/core_catalog/bindings/document.lm2#L62949)

  Эти данные закодированы во входной кодировке

  **Результат:** HUBBUB_OK в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`hubbub_parser_parse_chunk`](../../docs/core_catalog/bindings/document.lm2#L62949):**

  ```lm2
  document\html\libhubbub\hubbub_parser_parse_chunk(input_parser input_data input_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Передать фрагмент данных в анализатор шума для анализа.

  </details>

  **Реализация C:** [parser.c:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Fsrc%2Fparser.c&lang=ru#line-235)

  Источник: [parser.c:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Fsrc%2Fparser.c&lang=ru#line-227) · [parser.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Finclude%2Fhubbub%2Fparser.h&lang=ru#line-78) · [Адаптер LMX: document.lm2:62929](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-62929)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libhubbub.ru.md#method-capi_23415260c32947c8).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Исходник C: parser.h:79 (libhubbub: hubbub_parser_parse_chunk)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Finclude%2Fhubbub%2Fparser.h&lang=ru#line-79) · [Адаптер LMX: document.lm2:62929](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-62929)

  <a id="scenario-more_data_hubbub_chunks"></a>
  **Разобрать HTML-сущность на границе частей**

  Передадим HTML двумя частями, разделив запись &amp; посередине. Обработчик токенов собирает текст и считает начальные и конечные теги.

  ```lm3
  include: "../bindings/document.lm2"
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/netsurf_extra_libhubbub.lm2"

  HubbubChunks:
      return: int
      run:
          @document\html\libhubbub\hubbub_parser: parser
          document\html\libhubbub\hubbub_parser_optparams: options
          HubbubNative\Tokens: output
          Standard\memset(@output, 0, sizeof(output))
          Standard\assert(document\html\hubbub_parser_create("UTF-8", true, @parser) = HubbubNative\HUBBUB_OK())
          options\token_handler\handler := HubbubNative\tokenCallback()
          options\token_handler\pw := @output
          Standard\assert(document\html\hubbub_parser_setopt(parser, HubbubNative\HUBBUB_PARSER_TOKEN_HANDLER(), @options) = HubbubNative\HUBBUB_OK())
          Standard\assert(document\html\hubbub_parser_parse_chunk(parser, (cast: (const: @uint8_t) "<p>A&am"), 7) = HubbubNative\HUBBUB_OK())
          Standard\assert(document\html\hubbub_parser_parse_chunk(parser, (cast: (const: @uint8_t) "p;B</p>"), 7) = HubbubNative\HUBBUB_OK())
          Standard\assert(document\html\hubbub_parser_completed(parser) = HubbubNative\HUBBUB_OK())
          Standard\assert(output\starts = 1 && output\ends = 1 && Standard\strcmp(@output\text[0], "A&B") = 0)
          Standard\assert(document\html\hubbub_parser_destroy(parser) = HubbubNative\HUBBUB_OK())
          Standard\puts("HTML tokens: 1 start, 1 end, text A&B")
          return: 0
  ```

  После явного завершения потока получаем текст A&B, один открывающий и один закрывающий тег. Буфер результата принадлежит вызывающей стороне, состояние парсера освобождается отдельно.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_hubbub_chunks.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_hubbub_chunks.lm3&lang=ru&ref=main#line-1)

<a id="example-capi_4cd886a8d69706ad"></a>
#### Пример на LMX · `hubbub_parser_completed`

Передадим разборщику HTML фрагмент `<p>LMX</p>` в UTF-8. После последней порции сообщим о конце документа. Обработчик сохраняет события и возвращает `HUBBUB_OK`.

```lm2
FinishParagraph:
    @document\html\libhubbub\hubbub_parser: parser
    return: document\html\libhubbub\hubbub_error
    run:
        return: document\html\libhubbub\hubbub_parser_completed(parser)
```

Функция возвращает 0, обработчик получает одно событие конца файла. Теперь можно завершить обработку документа.

[`hubbub_parser_completed`](../../docs/core_catalog/bindings/help/netsurf_extra_libhubbub.ru.md#method-capi_4cd886a8d69706ad) · [Исходные данные](../../docs/core_catalog/bindings/netsurf_extra_libhubbub.help.lm2#L60) · [Проверка вызова](../../docs/core_catalog/bindings/netsurf_extra_libhubbub.help.lm2#L88)

**Практические примеры**

- [Разобрать HTML-сущность на границе частей](../../docs/core_catalog/bindings/help/netsurf_extra_libhubbub.ru.md#scenario-more_data_hubbub_chunks)

### Элементы, атрибуты и символьные ссылки

| Аргументы | Назначение и использование |
| --- | --- |
| `ctxt`, `doc`, `elem` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `arg1`, `arg2`, `name`, `elem`, `doc`, `out`, `outlen`, `in` | Имена элемента/атрибута для проверки HTML-модели либо текст для преобразования сущностей. Inlen/outlen ограничивают вход/выход и возвращают обработанные размеры в конвертерах. |

- [`document\html\htmlAttrAllowed`](../../docs/core_catalog/bindings/document.lm2#L63373)

  Здесь используется htmlElemDesc вместо имени, чтобы подчеркнуть тот факт, что в противном случае возникнут накладные расходы на поиск.

  **Форма вызова [`htmlAttrAllowed`](../../docs/core_catalog/bindings/document.lm2#L63373):**

  ```lm2
  document\html\libxml2\htmlAttrAllowed(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [HTMLparser.c:5457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=ru#line-5457)

  Источник: [HTMLparser.h:380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FHTMLparser.h&lang=ru#line-380) · [Адаптер LMX: document.lm2:63360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63360) · [HTMLparser.h:384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FHTMLparser.h&lang=ru#line-384) · [Адаптер LMX: document.lm2:63360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63360)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_d290060082c8b3e9).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlAutoCloseTag`](../../docs/core_catalog/bindings/document.lm2#L63616)

  HTML DTD  позволяет тегу неявно закрывать другие теги. Список хранится в array htmlStartClose. Эта function проверяет, будет ли элемент или один из его дочерних элементов автоматически закрывать данный тег.

  **Результат:** 1, если автозакрытие, 0 в противном случае.

  **Форма вызова [`htmlAutoCloseTag`](../../docs/core_catalog/bindings/document.lm2#L63616):**

  ```lm2
  document\html\libxml2\htmlAutoCloseTag(input_doc input_name input_elem)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  </details>

  **Реализация C:** [HTMLparser.c:1438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=ru#line-1438)

  Источник: [HTMLparser.c:1424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=ru#line-1424) · [HTMLparser.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FHTMLparser.h&lang=ru#line-126) · [Адаптер LMX: document.lm2:63604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63604)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_f853e8ad985646c8).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlElementAllowedHere`](../../docs/core_catalog/bindings/document.lm2#L63355)

  **Форма вызова [`htmlElementAllowedHere`](../../docs/core_catalog/bindings/document.lm2#L63355):**

  ```lm2
  document\html\libxml2\htmlElementAllowedHere(input_arg1 input_arg2)
  ```

  **Реализация C:** [HTMLparser.c:5430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=ru#line-5430)

  Источник: [HTMLparser.h:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FHTMLparser.h&lang=ru#line-386) · [Адаптер LMX: document.lm2:63346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63346) · [HTMLparser.c:5430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=ru#line-5430)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_f28a22cf311da822).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlElementStatusHere`](../../docs/core_catalog/bindings/document.lm2#L63898)

  **Форма вызова [`htmlElementStatusHere`](../../docs/core_catalog/bindings/document.lm2#L63898):**

  ```lm2
  document\html\libxml2\htmlElementStatusHere(input_arg1 input_arg2)
  ```

  **Реализация C:** [HTMLparser.c:5443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=ru#line-5443)

  Источник: [HTMLparser.h:388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FHTMLparser.h&lang=ru#line-388) · [Адаптер LMX: document.lm2:63890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63890) · [HTMLparser.c:5443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=ru#line-5443)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_b25acf0a3821f4ab).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlEncodeEntities`](../../docs/core_catalog/bindings/document.lm2#L63568)

  Возьмите блок символов UTF-8  и попытайтесь преобразовать его в блок символов ASCII плюс HTML.

  **Результат:** 0 в случае успеха, -2 в случае сбоя перекодирования или -1 в противном случае. Значение `inlen` после возврата представляет собой количество октетов, использованных, поскольку return value положительное, в противном случае оно непредсказуемо.
  Значение `outlen` после возврата — это количество использованных октетов.

  **Форма вызова [`htmlEncodeEntities`](../../docs/core_catalog/bindings/document.lm2#L63568):**

  ```lm2
  document\html\libxml2\htmlEncodeEntities(input_out input_outlen input_in input_inlen input_quoteChar)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарело: поддерживает только HTML 4.

  </details>

  **Реализация C:** [HTMLparser.c:2053](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=ru#line-2053)

  Источник: [HTMLparser.c:2036](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=ru#line-2036) · [HTMLparser.h:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FHTMLparser.h&lang=ru#line-181) · [Адаптер LMX: document.lm2:63551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63551)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_0c524fcd50efe970).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlEntityLookup`](../../docs/core_catalog/bindings/document.lm2#L63948)

  Найдите данную сущность в EntitiesTable

  **Результат:** связанный htmlEntityDesc, если найден, NULL в противном случае.

  **Форма вызова [`htmlEntityLookup`](../../docs/core_catalog/bindings/document.lm2#L63948):**

  ```lm2
  document\html\libxml2\htmlEntityLookup(input_name)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарело: поддерживает только HTML 4.

  TODO: , линейное сканирование действительно уродливо, действительно нужна hash table.

  </details>

  **Реализация C:** [HTMLparser.c:1894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=ru#line-1894)

  Источник: [HTMLparser.c:1883](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=ru#line-1883) · [HTMLparser.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FHTMLparser.h&lang=ru#line-115) · [Адаптер LMX: document.lm2:63941](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63941)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_16d58fa24bc5d4dd).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlEntityValueLookup`](../../docs/core_catalog/bindings/document.lm2#L64031)

  Найдите данную сущность в EntitiesTable

  **Результат:** связанный htmlEntityDesc, если найден, NULL в противном случае.

  **Форма вызова [`htmlEntityValueLookup`](../../docs/core_catalog/bindings/document.lm2#L64031):**

  ```lm2
  document\html\libxml2\htmlEntityValueLookup(input_value)
  ```

  <a id="worked-capi_2e79d9d41fda12bb"></a>
  **Пример на LMX · `htmlEntityValueLookup`**

  Сохраним адрес, возвращённый `htmlEntityValueLookup`, и проверим его перед обращением к данным.

  ```lm2
  @document\html\libxml2\XML_DEPRECATED_const_htmlEntityDesc: address := document\html\libxml2\htmlEntityValueLookup(givenValue)
  int: hasAddress := address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарело: поддерживает только HTML 4.

  TODO: , линейное сканирование действительно уродливо, действительно нужна hash table.

  </details>

  **Реализация C:** [HTMLparser.c:1925](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=ru#line-1925)

  Источник: [HTMLparser.c:1914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=ru#line-1914) · [HTMLparser.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FHTMLparser.h&lang=ru#line-118) · [Адаптер LMX: document.lm2:64024](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64024)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_2e79d9d41fda12bb).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlHandleOmittedElem`](../../docs/core_catalog/bindings/document.lm2#L63159)

  Установите и верните предыдущее значение для обработки пропущенных тегов HTML.

  **Результат:** последнее значение 0 для отсутствия обработки, 1 для автоматической вставки.

  **Форма вызова [`htmlHandleOmittedElem`](../../docs/core_catalog/bindings/document.lm2#L63159):**

  ```lm2
  document\html\libxml2\htmlHandleOmittedElem(input_val)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарело: используйте HTML_PARSE_NOIMPLIED

  </details>

  **Реализация C:** [HTMLparser.c:5415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=ru#line-5415)

  Источник: [HTMLparser.c:5405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=ru#line-5405) · [HTMLparser.h:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FHTMLparser.h&lang=ru#line-190) · [Адаптер LMX: document.lm2:63152](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63152)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_4468d0dba82a2fb5).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlInitAutoClose`](../../docs/core_catalog/bindings/document.lm2#L63875)

  Общественных function всего несколько.

  **Форма вызова [`htmlInitAutoClose`](../../docs/core_catalog/bindings/document.lm2#L63875):**

  ```lm2
  document\html\libxml2\htmlInitAutoClose()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарело: это недопустимо.

  </details>

  **Реализация C:** [HTMLparser.c:1245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=ru#line-1245)

  Источник: [HTMLparser.c:1241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=ru#line-1241) · [HTMLparser.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FHTMLparser.h&lang=ru#line-104) · [Адаптер LMX: document.lm2:63864](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63864)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_051ff4681a148e3e).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlIsAutoClosed`](../../docs/core_catalog/bindings/document.lm2#L63663)

  HTML DTD  позволяет тегу неявно закрывать другие теги. Список хранится в array htmlStartClose. Эта function проверяет, закрывается ли тег автоматически одним из его дочерних элементов.

  **Результат:** 1, если автозакрытие, 0 в противном случае.

  **Форма вызова [`htmlIsAutoClosed`](../../docs/core_catalog/bindings/document.lm2#L63663):**

  ```lm2
  document\html\libxml2\htmlIsAutoClosed(input_doc input_elem)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  </details>

  **Реализация C:** [HTMLparser.c:1464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=ru#line-1464)

  Источник: [HTMLparser.c:1452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=ru#line-1452) · [HTMLparser.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FHTMLparser.h&lang=ru#line-122) · [Адаптер LMX: document.lm2:63653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63653)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_db9c43b7f028951b).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlIsScriptAttribute`](../../docs/core_catalog/bindings/document.lm2#L63937)

  Проверьте, имеет ли атрибут type контента «Скрипт».

  **Результат:** 1 — атрибут является скриптом 0, иначе

  **Форма вызова [`htmlIsScriptAttribute`](../../docs/core_catalog/bindings/document.lm2#L63937):**

  ```lm2
  document\html\libxml2\htmlIsScriptAttribute(input_name)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарело: поддерживает только HTML 4.

  </details>

  **Реализация C:** [HTMLparser.c:1568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=ru#line-1568)

  Источник: [HTMLparser.c:1559](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=ru#line-1559) · [HTMLparser.h:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FHTMLparser.h&lang=ru#line-187) · [Адаптер LMX: document.lm2:63923](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63923)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_c0b2f5e39c4f7b3b).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlNodeStatus`](../../docs/core_catalog/bindings/document.lm2#L63676)

  **Форма вызова [`htmlNodeStatus`](../../docs/core_catalog/bindings/document.lm2#L63676):**

  ```lm2
  document\html\libxml2\htmlNodeStatus(input_arg1 input_arg2)
  ```

  **Реализация C:** [HTMLparser.c:5472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=ru#line-5472)

  Источник: [HTMLparser.h:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FHTMLparser.h&lang=ru#line-390) · [Адаптер LMX: document.lm2:63668](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63668) · [HTMLparser.c:5472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=ru#line-5472)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_5eb083bf48cb1e56).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlParseCharRef`](../../docs/core_catalog/bindings/document.lm2#L63970)

  **Форма вызова [`htmlParseCharRef`](../../docs/core_catalog/bindings/document.lm2#L63970):**

  ```lm2
  document\html\libxml2\htmlParseCharRef(input_ctxt)
  ```

  **Реализация C:** [HTMLparser.c:3414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=ru#line-3414)

  Источник: [HTMLparser.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FHTMLparser.h&lang=ru#line-135) · [Адаптер LMX: document.lm2:63964](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63964)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_eb45d178916ffdae).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlParseEntityRef`](../../docs/core_catalog/bindings/document.lm2#L63490)

  **Форма вызова [`htmlParseEntityRef`](../../docs/core_catalog/bindings/document.lm2#L63490):**

  ```lm2
  document\html\libxml2\htmlParseEntityRef(input_ctxt input_str)
  ```

  **Реализация C:** [HTMLparser.c:2858](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=ru#line-2858)

  Источник: [HTMLparser.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FHTMLparser.h&lang=ru#line-131) · [Адаптер LMX: document.lm2:63482](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63482)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_e1b998525c62ee99).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlTagLookup`](../../docs/core_catalog/bindings/document.lm2#L63959)

  Найдите тег HTML в ElementTable.

  **Результат:** соответствующий htmlElemDesc или NULL, если не найден.

  **Форма вызова [`htmlTagLookup`](../../docs/core_catalog/bindings/document.lm2#L63959):**

  ```lm2
  document\html\libxml2\htmlTagLookup(input_tag)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарело: поддерживает только HTML 4.

  </details>

  **Реализация C:** [HTMLparser.c:1265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=ru#line-1265)

  Источник: [HTMLparser.c:1256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=ru#line-1256) · [HTMLparser.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FHTMLparser.h&lang=ru#line-112) · [Адаптер LMX: document.lm2:63952](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63952)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_34f49b53634b8f84).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlUTF8ToHtml`](../../docs/core_catalog/bindings/document.lm2#L63546)

  Возьмите блок символов UTF-8  и попытайтесь преобразовать его в блок символов ASCII плюс HTML.

  **Результат:** 0 в случае успеха, -2 в случае сбоя перекодирования или -1 в противном случае. Значение `inlen` после возврата представляет собой количество октетов, использованных, поскольку return value положительное, в противном случае оно непредсказуемо.
  Значение `outlen` после возврата — это количество использованных октетов.

  **Форма вызова [`htmlUTF8ToHtml`](../../docs/core_catalog/bindings/document.lm2#L63546):**

  ```lm2
  document\html\libxml2\htmlUTF8ToHtml(input_out input_outlen input_in input_inlen)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  </details>

  **Реализация C:** [HTMLparser.c:1952](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=ru#line-1952)

  Источник: [HTMLparser.c:1936](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=ru#line-1936) · [HTMLparser.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FHTMLparser.h&lang=ru#line-175) · [Адаптер LMX: document.lm2:63531](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63531)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_5c11e7de2ea85a2a).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

<a id="purpose-serialization"></a>
## Вывод HTML

Сериализация записывает документ или узел в память, файл либо выходной поток. Форматирование и кодировка выбираются отдельно от содержимого дерева.

| Аргументы | Назначение и использование |
| --- | --- |
| `cur`, `doc` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `encoding`, `buf`, `format`, `filename`, `mem`, `size`, `f` | Назначение сериализации: файл, поток или получаемый буфер с длиной. Encoding/format/options задают запись, depth — начальный уровень вывода узла. |

- [`document\html\htmlDocContentDumpFormatOutput`](../../docs/core_catalog/bindings/document.lm2#L63706)

  **Форма вызова [`htmlDocContentDumpFormatOutput`](../../docs/core_catalog/bindings/document.lm2#L63706):**

  ```lm2
  document\html\libxml2\htmlDocContentDumpFormatOutput(input_buf input_cur input_encoding input_format)
  ```

  **Реализация C:** [HTMLtree.c:1159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLtree.c&lang=ru#line-1159)

  Источник: [HTMLtree.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FHTMLtree.h&lang=ru#line-104) · [Адаптер LMX: document.lm2:63695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63695)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_c731cf166741cf73).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlDocContentDumpOutput`](../../docs/core_catalog/bindings/document.lm2#L63690)

  **Форма вызова [`htmlDocContentDumpOutput`](../../docs/core_catalog/bindings/document.lm2#L63690):**

  ```lm2
  document\html\libxml2\htmlDocContentDumpOutput(input_buf input_cur input_encoding)
  ```

  **Реализация C:** [HTMLtree.c:1175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLtree.c&lang=ru#line-1175)

  Источник: [HTMLtree.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FHTMLtree.h&lang=ru#line-100) · [Адаптер LMX: document.lm2:63681](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63681)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_efccc1b94bd67996).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlDocDump`](../../docs/core_catalog/bindings/document.lm2#L63308)

  Сериализуйте документ HTML в открытый документ `FILE`.

  **Результат:** количество записанных byte или -1 в случае сбоя.

  **Форма вызова [`htmlDocDump`](../../docs/core_catalog/bindings/document.lm2#L63308):**

  ```lm2
  document\html\libxml2\htmlDocDump(input_f input_cur)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Использует кодировку документа. Если документ не имеет кодировки, будут использоваться ASCII с именованными символьными объектами HTML 4.0 . Это неэффективно по сравнению с UTF-8  и может быть изменено в будущей версии.

  Включает "formatting" безоговорочно, что обычно нежелательно.

  Использование этой function DISCOURAGED в пользу
  #htmlNodeDumpFileFormat.

  </details>

  **Реализация C:** [HTMLtree.c:1205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLtree.c&lang=ru#line-1205)

  Источник: [HTMLtree.c:1186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLtree.c&lang=ru#line-1186) · [HTMLtree.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FHTMLtree.h&lang=ru#line-75) · [Адаптер LMX: document.lm2:63299](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63299)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_3a5bf4c89e476eb2).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlDocDumpMemory`](../../docs/core_catalog/bindings/document.lm2#L63631)

  То же, что #htmlDocDumpMemoryFormat с `format`, установленным на 1, что обычно нежелательно. Также посмотрите предупреждения там. Использование этой function — DISCOURAGED в пользу #htmlDocContentDumpFormatOutput.

  **Форма вызова [`htmlDocDumpMemory`](../../docs/core_catalog/bindings/document.lm2#L63631):**

  ```lm2
  document\html\libxml2\htmlDocDumpMemory(input_cur input_mem input_size)
  ```

  **Реализация C:** [HTMLtree.c:651](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLtree.c&lang=ru#line-651)

  Источник: [HTMLtree.c:640](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLtree.c&lang=ru#line-640) · [HTMLtree.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FHTMLtree.h&lang=ru#line-50) · [Адаптер LMX: document.lm2:63621](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63621)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_32961f78c865db65).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlDocDumpMemoryFormat`](../../docs/core_catalog/bindings/document.lm2#L63648)

  Сериализуйте узел HTML в memory, также возвращая размер результата. Освобождение memory зависит от вызывающего абонента.

  **Форма вызова [`htmlDocDumpMemoryFormat`](../../docs/core_catalog/bindings/document.lm2#L63648):**

  ```lm2
  document\html\libxml2\htmlDocDumpMemoryFormat(input_cur input_mem input_size input_format)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Использует кодировку документа. Если документ не имеет кодировки, будут использоваться ASCII с именованными символьными объектами HTML 4.0 . Это неэффективно по сравнению с UTF-8  и может быть изменено в будущей версии.

  </details>

  **Реализация C:** [HTMLtree.c:602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLtree.c&lang=ru#line-602)

  Источник: [HTMLtree.c:587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLtree.c&lang=ru#line-587) · [HTMLtree.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FHTMLtree.h&lang=ru#line-54) · [Адаптер LMX: document.lm2:63636](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63636)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_12cfd49e6d4a9b15).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlNodeDump`](../../docs/core_catalog/bindings/document.lm2#L63584)

  Сериализуйте узел HTML в узел xmlBuffer. Всегда использует UTF-8.

  **Результат:** количество записанных byte или -1 в случае ошибки

  **Форма вызова [`htmlNodeDump`](../../docs/core_catalog/bindings/document.lm2#L63584):**

  ```lm2
  document\html\libxml2\htmlNodeDump(input_buf input_doc input_cur)
  ```

  **Реализация C:** [HTMLtree.c:511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLtree.c&lang=ru#line-511)

  Источник: [HTMLtree.c:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLtree.c&lang=ru#line-502) · [HTMLtree.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FHTMLtree.h&lang=ru#line-71) · [Адаптер LMX: document.lm2:63573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63573)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_3af4115cfda5bbee).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlNodeDumpFile`](../../docs/core_catalog/bindings/document.lm2#L63323)

  То же, что #htmlNodeDumpFileFormat с `format`, установленным на 1, что обычно нежелательно. Использование этой function — DISCOURAGED в пользу #htmlNodeDumpFileFormat.

  **Форма вызова [`htmlNodeDumpFile`](../../docs/core_catalog/bindings/document.lm2#L63323):**

  ```lm2
  document\html\libxml2\htmlNodeDumpFile(input_out input_doc input_cur)
  ```

  **Реализация C:** [HTMLtree.c:583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLtree.c&lang=ru#line-583)

  Источник: [HTMLtree.c:573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLtree.c&lang=ru#line-573) · [HTMLtree.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FHTMLtree.h&lang=ru#line-78) · [Адаптер LMX: document.lm2:63313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63313)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_14ee6c5bfc4105f4).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlNodeDumpFileFormat`](../../docs/core_catalog/bindings/document.lm2#L63341)

  **Форма вызова [`htmlNodeDumpFileFormat`](../../docs/core_catalog/bindings/document.lm2#L63341):**

  ```lm2
  document\html\libxml2\htmlNodeDumpFileFormat(input_out input_doc input_cur input_encoding input_format)
  ```

  **Реализация C:** [HTMLtree.c:548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLtree.c&lang=ru#line-548)

  Источник: [HTMLtree.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FHTMLtree.h&lang=ru#line-82) · [Адаптер LMX: document.lm2:63328](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63328)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_c3d54f6a39afe1df).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlNodeDumpFormatOutput`](../../docs/core_catalog/bindings/document.lm2#L63740)

  **Форма вызова [`htmlNodeDumpFormatOutput`](../../docs/core_catalog/bindings/document.lm2#L63740):**

  ```lm2
  document\html\libxml2\htmlNodeDumpFormatOutput(input_buf input_doc input_cur input_encoding input_format)
  ```

  **Реализация C:** [HTMLtree.c:1128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLtree.c&lang=ru#line-1128)

  Источник: [HTMLtree.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FHTMLtree.h&lang=ru#line-94) · [Адаптер LMX: document.lm2:63727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63727)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_bca5c497b46a5686).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlNodeDumpOutput`](../../docs/core_catalog/bindings/document.lm2#L63722)

  **Форма вызова [`htmlNodeDumpOutput`](../../docs/core_catalog/bindings/document.lm2#L63722):**

  ```lm2
  document\html\libxml2\htmlNodeDumpOutput(input_buf input_doc input_cur input_encoding)
  ```

  **Реализация C:** [HTMLtree.c:1145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLtree.c&lang=ru#line-1145)

  Источник: [HTMLtree.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FHTMLtree.h&lang=ru#line-89) · [Адаптер LMX: document.lm2:63711](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63711)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_8b4eb78c9f6bff90).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlSaveFile`](../../docs/core_catalog/bindings/document.lm2#L63243)

  Сериализуйте документ HTML в файл.

  **Результат:** количество записанных byte или -1 в случае сбоя.

  **Форма вызова [`htmlSaveFile`](../../docs/core_catalog/bindings/document.lm2#L63243):**

  ```lm2
  document\html\libxml2\htmlSaveFile(input_filename input_cur)
  ```

  <a id="worked-capi_ed6778065df8e8b0"></a>
  **Пример на LMX · `htmlSaveFile`**

  Сверим ответ `htmlSaveFile` с контрольным значением `expected` того же типа.

  ```lm2
  int:
      observed := document\html\libxml2\htmlSaveFile(filename cur)
      matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  То же, что #htmlSaveFileFormat, где для `encoding` установлено значение NULL, а для `format` установлено значение 1, что обычно нежелательно.

  Использование этой function DISCOURAGED в пользу
  #htmlSaveFileFormat.

  </details>

  **Реализация C:** [HTMLtree.c:1243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLtree.c&lang=ru#line-1243)

  Источник: [HTMLtree.c:1229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLtree.c&lang=ru#line-1229) · [HTMLtree.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FHTMLtree.h&lang=ru#line-59) · [Адаптер LMX: document.lm2:63234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63234)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_ed6778065df8e8b0).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlSaveFileEnc`](../../docs/core_catalog/bindings/document.lm2#L63259)

  Сериализуйте документ HTML в файл.

  **Результат:** количество записанных byte или -1 в случае сбоя.

  **Форма вызова [`htmlSaveFileEnc`](../../docs/core_catalog/bindings/document.lm2#L63259):**

  ```lm2
  document\html\libxml2\htmlSaveFileEnc(input_filename input_cur input_encoding)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  То же, что #htmlSaveFileFormat с `format`, установленным на 1, что обычно нежелательно. Также посмотрите предупреждения там. Использование этой function — DISCOURAGED в пользу #htmlSaveFileFormat.

  </details>

  **Реализация C:** [HTMLtree.c:1308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLtree.c&lang=ru#line-1308)

  Источник: [HTMLtree.c:1295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLtree.c&lang=ru#line-1295) · [HTMLtree.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FHTMLtree.h&lang=ru#line-62) · [Адаптер LMX: document.lm2:63248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63248)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_d0119b3a4c861ae0).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlSaveFileFormat`](../../docs/core_catalog/bindings/document.lm2#L63277)

  Сериализуйте документ HTML в файл, используя заданную кодировку.

  **Результат:** количество записанных byte или -1 в случае сбоя.

  **Форма вызова [`htmlSaveFileFormat`](../../docs/core_catalog/bindings/document.lm2#L63277):**

  ```lm2
  document\html\libxml2\htmlSaveFileFormat(input_filename input_cur input_encoding input_format)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если `filename` равен `"-"`, используется стандартный вывод. Это потенциально небезопасно и может быть изменено в будущей версии.

  Если кодировка NULL, ASCII , то будут использоваться именованные символы HTML 4.0 . Это неэффективно по сравнению с UTF-8  и может быть изменено в будущей версии.

  Устанавливает или обновляет метатеги, содержащие кодировку символов.

  </details>

  **Реализация C:** [HTMLtree.c:1266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLtree.c&lang=ru#line-1266)

  Источник: [HTMLtree.c:1247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLtree.c&lang=ru#line-1247) · [HTMLtree.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FHTMLtree.h&lang=ru#line-66) · [Адаптер LMX: document.lm2:63264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63264)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_59a27fc74244c192).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

<a id="purpose-tree"></a>
## Дерево, элементы и свойства

Документ хранит структуру HTML и сведения о кодировке. Вспомогательные проверки распознают свойства тегов и атрибутов; обработчик ошибок сообщает результат разбора.

| Аргументы | Назначение и использование |
| --- | --- |
| `doc` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `URI`, `ExternalID`, `name`, `encoding`, `error` | Идентификаторы документа/DTD, кодировка и код HTML-ошибки для диагностического текста. |

- [`document\html\htmlDefaultSAXHandlerInit`](../../docs/core_catalog/bindings/document.lm2#L63869)

  **Форма вызова [`htmlDefaultSAXHandlerInit`](../../docs/core_catalog/bindings/document.lm2#L63869):**

  ```lm2
  document\html\libxml2\htmlDefaultSAXHandlerInit()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарела: эта function не используется. Вызовите #xmlInitParser, чтобы инициализировать библиотеку.

  </details>

  **Реализация C:** [SAX2.c:2838](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=ru#line-2838)

  Источник: [SAX2.c:2833](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=ru#line-2833) · [SAX2.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FSAX2.h&lang=ru#line-165) · [Адаптер LMX: document.lm2:63864](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63864)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_3037e19b85c044a6).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlGetMetaEncoding`](../../docs/core_catalog/bindings/document.lm2#L64019)

  Найдите объявление и кодировку в метатегах.

  **Результат:** кодировка NULL, если не найдена.

  **Форма вызова [`htmlGetMetaEncoding`](../../docs/core_catalog/bindings/document.lm2#L64019):**

  ```lm2
  document\html\libxml2\htmlGetMetaEncoding(input_doc)
  ```

  <a id="worked-capi_988e44ca2edb0836"></a>
  **Пример на LMX · `htmlGetMetaEncoding`**

  Сохраним адрес, возвращённый `htmlGetMetaEncoding`, и проверим его перед обращением к данным.

  ```lm2
  const: @document\html\libxml2\xmlChar: address := document\html\libxml2\htmlGetMetaEncoding(doc)
  int: hasAddress := address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Возвращенная string указывает на содержимое атрибута и может содержать конечный мусор. Его следует скопировать перед изменением или освобождением узлов.

  </details>

  **Реализация C:** [HTMLtree.c:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLtree.c&lang=ru#line-264)

  Источник: [HTMLtree.c:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLtree.c&lang=ru#line-253) · [HTMLtree.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FHTMLtree.h&lang=ru#line-44) · [Адаптер LMX: document.lm2:64012](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-64012)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_988e44ca2edb0836).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlIsBooleanAttr`](../../docs/core_catalog/bindings/document.lm2#L63930)

  Определите, является ли данный атрибут boolean атрибутом. Это не обрабатывает HTML5.

  **Результат:** false, если атрибут не является boolean, в противном случае — true.

  **Форма вызова [`htmlIsBooleanAttr`](../../docs/core_catalog/bindings/document.lm2#L63930):**

  ```lm2
  document\html\libxml2\htmlIsBooleanAttr(input_name)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  </details>

  **Реализация C:** [HTMLtree.c:361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLtree.c&lang=ru#line-361)

  Источник: [HTMLtree.c:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLtree.c&lang=ru#line-351) · [HTMLtree.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FHTMLtree.h&lang=ru#line-113) · [Адаптер LMX: document.lm2:63923](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63923)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_30d6fec7ef74dd90).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlNewDoc`](../../docs/core_catalog/bindings/document.lm2#L63911)

  Создает новый документ HTML.

  **Результат:** новый документ

  **Форма вызова [`htmlNewDoc`](../../docs/core_catalog/bindings/document.lm2#L63911):**

  ```lm2
  document\html\libxml2\htmlNewDoc(input_URI input_ExternalID)
  ```

  **Реализация C:** [HTMLparser.c:2279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=ru#line-2279)

  Источник: [HTMLparser.c:2271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=ru#line-2271) · [HTMLtree.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FHTMLtree.h&lang=ru#line-35) · [Адаптер LMX: document.lm2:63903](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63903)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_ae9c41d03439067e).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlNewDocNoDtD`](../../docs/core_catalog/bindings/document.lm2#L63919)

  Создает новый документ HTML без узла DTD, если `URI` и `publicId` — это NULL.

  **Результат:** новый документ, не инициализируйте DTD, если он не указан.

  **Форма вызова [`htmlNewDocNoDtD`](../../docs/core_catalog/bindings/document.lm2#L63919):**

  ```lm2
  document\html\libxml2\htmlNewDocNoDtD(input_URI input_ExternalID)
  ```

  **Реализация C:** [HTMLparser.c:2229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=ru#line-2229)

  Источник: [HTMLparser.c:2220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=ru#line-2220) · [HTMLtree.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FHTMLtree.h&lang=ru#line-41) · [Адаптер LMX: document.lm2:63903](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63903)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_768c5290e505c981).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlSetMetaEncoding`](../../docs/core_catalog/bindings/document.lm2#L63599)

  Создает или обновляет метатег с объявлением кодировки.

  **Результат:** 0 в случае успеха, 1, если головной элемент не найден или argument недействительны, и -1, если memory allocation не удалось.

  **Форма вызова [`htmlSetMetaEncoding`](../../docs/core_catalog/bindings/document.lm2#L63599):**

  ```lm2
  document\html\libxml2\htmlSetMetaEncoding(input_doc input_encoding)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Это не изменит кодировку содержимого документа.

  </details>

  **Реализация C:** [HTMLtree.c:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLtree.c&lang=ru#line-299)

  Источник: [HTMLtree.c:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLtree.c&lang=ru#line-288) · [HTMLtree.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FHTMLtree.h&lang=ru#line-46) · [Адаптер LMX: document.lm2:63589](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-63589)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_1889663e66243c7c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\hubbub_error_to_string`](../../docs/core_catalog/bindings/document.lm2#L62871)

  Преобразование значения ошибки гомона в string

  **Результат:** pointer на строковое представление ошибки или NULL, если неизвестно.

  **Форма вызова [`hubbub_error_to_string`](../../docs/core_catalog/bindings/document.lm2#L62871):**

  ```lm2
  document\html\libhubbub\hubbub_error_to_string(input_error)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Преобразование error code гомона в string

  </details>

  **Реализация C:** [errors.c:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Fsrc%2Futils%2Ferrors.c&lang=ru#line-18)

  Источник: [errors.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Fsrc%2Futils%2Ferrors.c&lang=ru#line-12) · [errors.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Finclude%2Fhubbub%2Ferrors.h&lang=ru#line-34) · [Адаптер LMX: document.lm2:62864](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-62864)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libhubbub.ru.md#method-capi_17cca74c4d6d4e21).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Исходник C: errors.h:35 (libhubbub: hubbub_error_to_string)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Finclude%2Fhubbub%2Ferrors.h&lang=ru#line-35) · [Адаптер LMX: document.lm2:62864](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-62864)

[Все группы операторов](../operators.ru.md)
