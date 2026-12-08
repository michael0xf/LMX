# Документы HTML

Документы HTML — библиотеки Hubbub и libxml2.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\html`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| Hubbub | [Справка](../../docs/core_catalog/bindings/netsurf_extra_libhubbub.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L62138) | Пошаговая токенизация и построение HTML-дерева с настройками парсера и синхронными обработчиками. |
| libxml2 | [Справка](../../docs/core_catalog/bindings/scientific_formats_libxml2.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L62306) | Разбор, создание и изменение XML, поиск XPath и проверка документов. |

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

- [`document\html\htmlCreateFileParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L62378)

  Создайте context синтаксического анализатора для чтения из файла.

  **Результат:** новый context синтаксического анализатора или NULL, если memory allocation не удалось.

  **Форма вызова [`htmlCreateFileParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L62378):**

  ```lm2
  document\html\libxml2\htmlCreateFileParserCtxt(input_filename input_encoding)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [HTMLparser.c:5322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=ru#line-5322)

  Источник: [HTMLparser.c:5307](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/HTMLparser.c#L5307) · [HTMLparser.h:162](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLparser.h#L162)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_8393bec132e885e2).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlCreateMemoryParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L62505)

  Создайте context синтаксического анализатора для документа HTML, находящегося в memory. input buffer не должен содержать null terminator.

  **Результат:** новый context parser или NULL

  **Форма вызова [`htmlCreateMemoryParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L62505):**

  ```lm2
  document\html\libxml2\htmlCreateMemoryParserCtxt(input_buffer input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [HTMLparser.c:4681](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=ru#line-4681)

  Источник: [HTMLparser.c:4670](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/HTMLparser.c#L4670) · [HTMLparser.h:147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLparser.h#L147)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_5c226153d6de3468).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlCreatePushParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L62820)

  Интерфейсы для режима Push.

  **Результат:** новый context синтаксического анализатора или NULL, если memory allocation не удалось.

  **Форма вызова [`htmlCreatePushParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L62820):**

  ```lm2
  document\html\libxml2\htmlCreatePushParserCtxt(input_sax input_user_data input_chunk input_size input_filename input_enc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [HTMLparser.c:5218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=ru#line-5218)

  Источник: [HTMLparser.c:5205](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/HTMLparser.c#L5205) · [HTMLparser.h:193](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLparser.h#L193)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_d8af7ab2f6a3d1dd).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlCtxtReset`](../../docs/core_catalog/bindings/document.lm2#L63295)

  Сбросить context parser

  **Форма вызова [`htmlCtxtReset`](../../docs/core_catalog/bindings/document.lm2#L63295):**

  ```lm2
  document\html\libxml2\htmlCtxtReset(input_ctxt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [HTMLparser.c:5491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=ru#line-5491)

  Источник: [HTMLparser.c:5483](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/HTMLparser.c#L5483) · [HTMLparser.h:299](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLparser.h#L299)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_b9a749a3cfdd86f8).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlCtxtSetOptions`](../../docs/core_catalog/bindings/document.lm2#L62764)

  Применяет параметры к context синтаксического анализатора. Неустановленные параметры удаляются.

  **Результат:** 0 в случае успеха, набор неизвестных или нереализованных опций в случае ошибки.

  **Форма вызова [`htmlCtxtSetOptions`](../../docs/core_catalog/bindings/document.lm2#L62764):**

  ```lm2
  document\html\libxml2\htmlCtxtSetOptions(input_ctxt input_options)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [HTMLparser.c:5567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=ru#line-5567)

  Источник: [HTMLparser.c:5553](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/HTMLparser.c#L5553) · [HTMLparser.h:301](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLparser.h#L301)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_54666ed822a6148a).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlCtxtUseOptions`](../../docs/core_catalog/bindings/document.lm2#L62772)

  Применяет параметры к context синтаксического анализатора. Следующие параметры никогда не сбрасываются и могут быть только включены:

  **Результат:** 0 в случае успеха, набор неизвестных или нереализованных опций в случае ошибки.

  **Форма вызова [`htmlCtxtUseOptions`](../../docs/core_catalog/bindings/document.lm2#L62772):**

  ```lm2
  document\html\libxml2\htmlCtxtUseOptions(input_ctxt input_options)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [HTMLparser.c:5593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=ru#line-5593)

  Источник: [HTMLparser.c:5572](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/HTMLparser.c#L5572) · [HTMLparser.h:304](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLparser.h#L304)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_fc747a640127d44a).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlFreeParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L63301)

  Освободите всю memory, используемую context анализатора. Однако проанализированный документ в `ctxt->myDoc` не освобождается.

  **Форма вызова [`htmlFreeParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L63301):**

  ```lm2
  document\html\libxml2\htmlFreeParserCtxt(input_ctxt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [HTMLparser.c:4583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=ru#line-4583)

  Источник: [HTMLparser.c:4576](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/HTMLparser.c#L4576) · [HTMLparser.h:211](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLparser.h#L211)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_9ad7ae0db4d717ae).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlNewParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L63180)

  Выделите и инициализируйте новый context анализатора HTML.

  **Результат:** htmlParserCtxt или NULL в случае ошибки распределения

  **Форма вызова [`htmlNewParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L63180):**

  ```lm2
  document\html\libxml2\htmlNewParserCtxt()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [HTMLparser.c:4603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=ru#line-4603)

  Источник: [HTMLparser.c:4588](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/HTMLparser.c#L4588) · [HTMLparser.h:141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLparser.h#L141)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_9d8fb9ada012a8a9).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlNewSAXParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L62681)

  Выделите и инициализируйте новый context анализатора HTML SAX . Если `userData` — NULL, context анализатора будет передан как пользовательские данные.

  **Результат:** htmlParserCtxt или NULL в случае ошибки распределения

  **Форма вызова [`htmlNewSAXParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L62681):**

  ```lm2
  document\html\libxml2\htmlNewSAXParserCtxt(input_sax input_userData)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [HTMLparser.c:4624](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=ru#line-4624)

  Источник: [HTMLparser.c:4608](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/HTMLparser.c#L4608) · [HTMLparser.h:143](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLparser.h#L143)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_59fef8f394eab9e5).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\hubbub_parser_create`](../../docs/core_catalog/bindings/document.lm2#L62215)

  Создать анализатор шума

  **Результат:** HUBBUB_OK в случае успеха, HUBBUB_BADPARM в случае неверных parameter, HUBBUB_NOMEM в случае нехватки memory, HUBBUB_BADENCODING, если `enc` не поддерживается.

  **Форма вызова [`hubbub_parser_create`](../../docs/core_catalog/bindings/document.lm2#L62215):**

  ```lm2
  document\html\libhubbub\hubbub_parser_create(input_enc input_fix_enc input_parser)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [parser.c:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Fsrc%2Fparser.c&lang=ru#line-41)

  Источник: [parser.c:30](https://github.com/netsurf-browser/libhubbub/blob/68989e60c786f1ee490db95c44769c368d135262/src/parser.c#L30) · [parser.h:66](https://github.com/netsurf-browser/libhubbub/blob/68989e60c786f1ee490db95c44769c368d135262/include/hubbub/parser.h#L66)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libhubbub.ru.md#method-capi_86a323297ca71ae4).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Репозиторий: libhubbub: hubbub_parser_create](https://github.com/netsurf-browser/libhubbub/blob/68989e60c786f1ee490db95c44769c368d135262/include/hubbub/parser.h#L67)

- [`document\html\hubbub_parser_destroy`](../../docs/core_catalog/bindings/document.lm2#L62289)

  Уничтожить parser гомона

  **Результат:** HUBBUB_OK в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`hubbub_parser_destroy`](../../docs/core_catalog/bindings/document.lm2#L62289):**

  ```lm2
  document\html\libhubbub\hubbub_parser_destroy(input_parser)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [parser.c:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Fsrc%2Fparser.c&lang=ru#line-102)

  Источник: [parser.c:96](https://github.com/netsurf-browser/libhubbub/blob/68989e60c786f1ee490db95c44769c368d135262/src/parser.c#L96) · [parser.h:69](https://github.com/netsurf-browser/libhubbub/blob/68989e60c786f1ee490db95c44769c368d135262/include/hubbub/parser.h#L69)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libhubbub.ru.md#method-capi_8d1840bcbefef2a3).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Репозиторий: libhubbub: hubbub_parser_destroy](https://github.com/netsurf-browser/libhubbub/blob/68989e60c786f1ee490db95c44769c368d135262/include/hubbub/parser.h#L70)

- [`document\html\hubbub_parser_read_charset`](../../docs/core_catalog/bindings/document.lm2#L62270)

  Прочитать кодировку документа

  **Результат:** pointer на имя набора символов (постоянный; не освобождать) или NULL, если неизвестно.

  **Форма вызова [`hubbub_parser_read_charset`](../../docs/core_catalog/bindings/document.lm2#L62270):**

  ```lm2
  document\html\libhubbub\hubbub_parser_read_charset(input_parser input_source)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [parser.c:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Fsrc%2Fparser.c&lang=ru#line-305)

  Источник: [parser.c:298](https://github.com/netsurf-browser/libhubbub/blob/68989e60c786f1ee490db95c44769c368d135262/src/parser.c#L298) · [parser.h:101](https://github.com/netsurf-browser/libhubbub/blob/68989e60c786f1ee490db95c44769c368d135262/include/hubbub/parser.h#L101)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libhubbub.ru.md#method-capi_e2784a553a9c62f1).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Репозиторий: libhubbub: hubbub_parser_read_charset](https://github.com/netsurf-browser/libhubbub/blob/68989e60c786f1ee490db95c44769c368d135262/include/hubbub/parser.h#L102)

- [`document\html\hubbub_parser_setopt`](../../docs/core_catalog/bindings/document.lm2#L62256)

  Настройка parser хаба

  **Результат:** HUBBUB_OK в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`hubbub_parser_setopt`](../../docs/core_catalog/bindings/document.lm2#L62256):**

  ```lm2
  document\html\libhubbub\hubbub_parser_setopt(input_parser input_type input_params)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [parser.c:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Fsrc%2Fparser.c&lang=ru#line-126)

  Источник: [parser.c:118](https://github.com/netsurf-browser/libhubbub/blob/68989e60c786f1ee490db95c44769c368d135262/src/parser.c#L118) · [parser.h:72](https://github.com/netsurf-browser/libhubbub/blob/68989e60c786f1ee490db95c44769c368d135262/include/hubbub/parser.h#L72)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libhubbub.ru.md#method-capi_53e6c2b008cdd53d).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Репозиторий: libhubbub: hubbub_parser_setopt](https://github.com/netsurf-browser/libhubbub/blob/68989e60c786f1ee490db95c44769c368d135262/include/hubbub/parser.h#L73)

### Разбор документа и порций

| Аргументы | Назначение и использование |
| --- | --- |
| `ctxt`, `cur`, `parser` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `encoding`, `options`, `URL`, `filename`, `size`, `fd`, `buffer`, `len` | Файл/URI, дескриптор или порция исходных байтов с длиной. Encoding задаёт кодировку, options — режим разбора; terminate завершает push-поток. |
| `sax`, `ioread`, `ioclose`, `ioctx`, `userData` | SAX и I/O-обработчики с пользовательским состоянием. Err/warn/serror получают диагностику; ioread/ioclose обслуживают открытый источник. |

- [`document\html\htmlCtxtParseDocument`](../../docs/core_catalog/bindings/document.lm2#L62798)

  Разберите документ HTML и верните результирующее дерево документа.

  **Результат:** результирующее дерево документов или NULL

  **Форма вызова [`htmlCtxtParseDocument`](../../docs/core_catalog/bindings/document.lm2#L62798):**

  ```lm2
  document\html\libxml2\htmlCtxtParseDocument(input_ctxt input_input)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [HTMLparser.c:5622](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=ru#line-5622)

  Источник: [HTMLparser.c:5612](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/HTMLparser.c#L5612) · [HTMLparser.h:334](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLparser.h#L334)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_11f1ae941b26a5e2).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlCtxtReadDoc`](../../docs/core_catalog/bindings/document.lm2#L63109)

  Разберите документ HTML в memory и постройте дерево.

  **Результат:** Полученное дерево документа.

  **Форма вызова [`htmlCtxtReadDoc`](../../docs/core_catalog/bindings/document.lm2#L63109):**

  ```lm2
  document\html\libxml2\htmlCtxtReadDoc(input_ctxt input_cur input_URL input_encoding input_options)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [HTMLparser.c:5850](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=ru#line-5850)

  Источник: [HTMLparser.c:5837](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/HTMLparser.c#L5837) · [HTMLparser.h:337](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLparser.h#L337)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_ed04e8707b462b55).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlCtxtReadFd`](../../docs/core_catalog/bindings/document.lm2#L63089)

  Проанализируйте HTML из file descriptor и постройте дерево.

  **Результат:** Полученное дерево документа.

  **Форма вызова [`htmlCtxtReadFd`](../../docs/core_catalog/bindings/document.lm2#L63089):**

  ```lm2
  document\html\libxml2\htmlCtxtReadFd(input_ctxt input_fd input_URL input_encoding input_options)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [HTMLparser.c:5950](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=ru#line-5950)

  Источник: [HTMLparser.c:5934](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/HTMLparser.c#L5934) · [HTMLparser.h:355](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLparser.h#L355)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_bb909daa38e0818c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlCtxtReadFile`](../../docs/core_catalog/bindings/document.lm2#L63047)

  Анализируйте файл HTML из файловой системы, сети или пользовательского loader ресурсов.

  **Результат:** Полученное дерево документа.

  **Форма вызова [`htmlCtxtReadFile`](../../docs/core_catalog/bindings/document.lm2#L63047):**

  ```lm2
  document\html\libxml2\htmlCtxtReadFile(input_ctxt input_filename input_encoding input_options)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [HTMLparser.c:5882](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=ru#line-5882)

  Источник: [HTMLparser.c:5869](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/HTMLparser.c#L5869) · [HTMLparser.h:343](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLparser.h#L343)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_1b903145c34b1de2).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlCtxtReadIO`](../../docs/core_catalog/bindings/document.lm2#L63133)

  Разберите документ HTML на основе function ввода-вывода, исходного кода и постройте дерево.

  **Результат:** Полученное дерево документа.

  **Форма вызова [`htmlCtxtReadIO`](../../docs/core_catalog/bindings/document.lm2#L63133):**

  ```lm2
  document\html\libxml2\htmlCtxtReadIO(input_ctxt input_ioread input_ioclose input_ioctx input_URL input_encoding input_options)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [HTMLparser.c:5983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=ru#line-5983)

  Источник: [HTMLparser.c:5968](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/HTMLparser.c#L5968) · [HTMLparser.h:361](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLparser.h#L361)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_31f4aada4be6f0d2).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlCtxtReadMemory`](../../docs/core_catalog/bindings/document.lm2#L63069)

  Разберите документ HTML в memory и постройте дерево. input buffer не должен содержать null terminator.

  **Результат:** Полученное дерево документа.

  **Форма вызова [`htmlCtxtReadMemory`](../../docs/core_catalog/bindings/document.lm2#L63069):**

  ```lm2
  document\html\libxml2\htmlCtxtReadMemory(input_ctxt input_buffer input_size input_URL input_encoding input_options)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [HTMLparser.c:5915](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=ru#line-5915)

  Источник: [HTMLparser.c:5900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/HTMLparser.c#L5900) · [HTMLparser.h:348](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLparser.h#L348)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_e8940987c859ecda).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlParseChunk`](../../docs/core_catalog/bindings/document.lm2#L62750)

  Разобрать фрагмент memory в режиме push-parser.

  **Результат:** код xmlParserErrors (0 в случае успеха).

  **Форма вызова [`htmlParseChunk`](../../docs/core_catalog/bindings/document.lm2#L62750):**

  ```lm2
  document\html\libxml2\htmlParseChunk(input_ctxt input_chunk input_size input_terminate)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [HTMLparser.c:5157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=ru#line-5157)

  Источник: [HTMLparser.c:5134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/HTMLparser.c#L5134) · [HTMLparser.h:204](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLparser.h#L204)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_672df058f269aa56).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlParseDoc`](../../docs/core_catalog/bindings/document.lm2#L62695)

  Разберите документ HTML в memory и постройте дерево.

  **Результат:** Полученное дерево документа.

  **Форма вызова [`htmlParseDoc`](../../docs/core_catalog/bindings/document.lm2#L62695):**

  ```lm2
  document\html\libxml2\htmlParseDoc(input_cur input_encoding)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [HTMLparser.c:5302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=ru#line-5302)

  Источник: [HTMLparser.c:5289](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/HTMLparser.c#L5289) · [HTMLparser.h:159](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLparser.h#L159)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_81286061657f6dc4).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlParseDocument`](../../docs/core_catalog/bindings/document.lm2#L63286)

  Разберите документ HTML и вызовите обработчики SAX. Это полезно, если вас интересуют только пользовательские callback SAX. Если вам нужно дерево документов, используйте #htmlCtxtParseDocument.

  **Результат:** 0, -1  в случае ошибки.

  **Форма вызова [`htmlParseDocument`](../../docs/core_catalog/bindings/document.lm2#L63286):**

  ```lm2
  document\html\libxml2\htmlParseDocument(input_ctxt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [HTMLparser.c:4397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=ru#line-4397)

  Источник: [HTMLparser.c:4388](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/HTMLparser.c#L4388) · [HTMLparser.h:151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLparser.h#L151)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_ad5b75884791da72).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlParseElement`](../../docs/core_catalog/bindings/document.lm2#L63274)

  Это сохранено для совместимости с предыдущими версиями кода.

  **Форма вызова [`htmlParseElement`](../../docs/core_catalog/bindings/document.lm2#L63274):**

  ```lm2
  document\html\libxml2\htmlParseElement(input_ctxt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [HTMLparser.c:4307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=ru#line-4307)

  Источник: [HTMLparser.c:4299](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/HTMLparser.c#L4299) · [HTMLparser.h:138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLparser.h#L138)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_1dd78901faf0e1aa).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlParseFile`](../../docs/core_catalog/bindings/document.lm2#L62391)

  Разберите файл HTML и постройте дерево.

  **Результат:** Полученное дерево документа.

  **Форма вызова [`htmlParseFile`](../../docs/core_catalog/bindings/document.lm2#L62391):**

  ```lm2
  document\html\libxml2\htmlParseFile(input_filename input_encoding)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [HTMLparser.c:5401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=ru#line-5401)

  Источник: [HTMLparser.c:5392](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/HTMLparser.c#L5392) · [HTMLparser.h:171](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLparser.h#L171)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_63fb2f2c9da20a24).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlReadDoc`](../../docs/core_catalog/bindings/document.lm2#L62713)

  Удобная function для анализа документа HTML из string с нулевым завершением.

  **Результат:** полученное дерево документов.

  **Форма вызова [`htmlReadDoc`](../../docs/core_catalog/bindings/document.lm2#L62713):**

  ```lm2
  document\html\libxml2\htmlReadDoc(input_cur input_URL input_encoding input_options)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [HTMLparser.c:5666](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=ru#line-5666)

  Источник: [HTMLparser.c:5653](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/HTMLparser.c#L5653) · [HTMLparser.h:307](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLparser.h#L307)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_87eccb35e77d2c9f).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlReadFd`](../../docs/core_catalog/bindings/document.lm2#L62592)

  Удобная function для анализа документа HTML по file descriptor.

  **Результат:** Полученное дерево документа.

  **Форма вызова [`htmlReadFd`](../../docs/core_catalog/bindings/document.lm2#L62592):**

  ```lm2
  document\html\libxml2\htmlReadFd(input_fd input_URL input_encoding input_options)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [HTMLparser.c:5778](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=ru#line-5778)

  Источник: [HTMLparser.c:5762](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/HTMLparser.c#L5762) · [HTMLparser.h:322](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLparser.h#L322)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_c3bd21c478838235).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlReadFile`](../../docs/core_catalog/bindings/document.lm2#L62470)

  Удобная function для анализа файла HTML из файловой системы, сети или глобального loader ресурсов, определяемых пользователем.

  **Результат:** полученное дерево документов.

  **Форма вызова [`htmlReadFile`](../../docs/core_catalog/bindings/document.lm2#L62470):**

  ```lm2
  document\html\libxml2\htmlReadFile(input_URL input_encoding input_options)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [HTMLparser.c:5701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=ru#line-5701)

  Источник: [HTMLparser.c:5689](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/HTMLparser.c#L5689) · [HTMLparser.h:312](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLparser.h#L312)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_34acf63c3ecc1941).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlReadIO`](../../docs/core_catalog/bindings/document.lm2#L63155)

  Удобная function для анализа документа HTML на основе function ввода-вывода и context.

  **Результат:** Полученное дерево документа.

  **Форма вызова [`htmlReadIO`](../../docs/core_catalog/bindings/document.lm2#L63155):**

  ```lm2
  document\html\libxml2\htmlReadIO(input_ioread input_ioclose input_ioctx input_URL input_encoding input_options)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [HTMLparser.c:5814](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=ru#line-5814)

  Источник: [HTMLparser.c:5799](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/HTMLparser.c#L5799) · [HTMLparser.h:327](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLparser.h#L327)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_e7a3144acdb46a0d).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlReadMemory`](../../docs/core_catalog/bindings/document.lm2#L62526)

  Удобная function анализа документа HTML из memory. input buffer не должен содержать null terminator.

  **Результат:** Полученное дерево документа.

  **Форма вызова [`htmlReadMemory`](../../docs/core_catalog/bindings/document.lm2#L62526):**

  ```lm2
  document\html\libxml2\htmlReadMemory(input_buffer input_size input_URL input_encoding input_options)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [HTMLparser.c:5736](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=ru#line-5736)

  Источник: [HTMLparser.c:5722](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/HTMLparser.c#L5722) · [HTMLparser.h:316](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLparser.h#L316)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_8de8fd71e53ca73c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlSAXParseDoc`](../../docs/core_catalog/bindings/document.lm2#L62732)

  Разберите документ HTML в memory. Если sax не NULL, используйте callback SAX для обработки событий синтаксического анализа. Если sax равен NULL, вернитесь к поведению DOM по умолчанию и верните дерево.

  **Результат:** результирующее дерево документа, если только SAX не является NULL или документ неправильно сформирован.

  **Форма вызова [`htmlSAXParseDoc`](../../docs/core_catalog/bindings/document.lm2#L62732):**

  ```lm2
  document\html\libxml2\htmlSAXParseDoc(input_cur input_encoding input_sax input_userData)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [HTMLparser.c:5265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=ru#line-5265)

  Источник: [HTMLparser.c:5249](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/HTMLparser.c#L5249) · [HTMLparser.h:154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLparser.h#L154)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_4bb4b6c3b7f9c1d9).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlSAXParseFile`](../../docs/core_catalog/bindings/document.lm2#L62490)

  проанализировать файл HTML и построить дерево. Автоматическая поддержка сжатых документов ZLIB/Compress предоставляется по умолчанию, если они обнаружены во время компиляции. Он использует данный функциональный блок SAX для обработки callback синтаксического анализа. Если sax — NULL, вернитесь к процедурам построения дерева по умолчанию DOM.

  **Результат:** результирующее дерево документа, если только SAX не является NULL или документ неправильно сформирован.

  **Форма вызова [`htmlSAXParseFile`](../../docs/core_catalog/bindings/document.lm2#L62490):**

  ```lm2
  document\html\libxml2\htmlSAXParseFile(input_filename input_encoding input_sax input_userData)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [HTMLparser.c:5366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=ru#line-5366)

  Источник: [HTMLparser.c:5349](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/HTMLparser.c#L5349) · [HTMLparser.h:166](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLparser.h#L166)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_a7c7622ba7fcaac8).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\hubbub_parser_completed`](../../docs/core_catalog/bindings/document.lm2#L62282)

  Сообщите parser, что последний фрагмент данных был проанализирован.

  **Результат:** HUBBUB_OK в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`hubbub_parser_completed`](../../docs/core_catalog/bindings/document.lm2#L62282):**

  ```lm2
  document\html\libhubbub\hubbub_parser_completed(input_parser)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [parser.c:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Fsrc%2Fparser.c&lang=ru#line-279)

  Источник: [parser.c:273](https://github.com/netsurf-browser/libhubbub/blob/68989e60c786f1ee490db95c44769c368d135262/src/parser.c#L273) · [parser.h:98](https://github.com/netsurf-browser/libhubbub/blob/68989e60c786f1ee490db95c44769c368d135262/include/hubbub/parser.h#L98)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libhubbub.ru.md#method-capi_4cd886a8d69706ad).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Репозиторий: libhubbub: hubbub_parser_completed](https://github.com/netsurf-browser/libhubbub/blob/68989e60c786f1ee490db95c44769c368d135262/include/hubbub/parser.h#L99)

- [`document\html\hubbub_parser_insert_chunk`](../../docs/core_catalog/bindings/document.lm2#L62231)

  Вставьте фрагмент данных во input stream parser шума.

  **Результат:** HUBBUB_OK в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`hubbub_parser_insert_chunk`](../../docs/core_catalog/bindings/document.lm2#L62231):**

  ```lm2
  document\html\libhubbub\hubbub_parser_insert_chunk(input_parser input_data input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [parser.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Fsrc%2Fparser.c&lang=ru#line-218)

  Источник: [parser.c:206](https://github.com/netsurf-browser/libhubbub/blob/68989e60c786f1ee490db95c44769c368d135262/src/parser.c#L206) · [parser.h:82](https://github.com/netsurf-browser/libhubbub/blob/68989e60c786f1ee490db95c44769c368d135262/include/hubbub/parser.h#L82)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libhubbub.ru.md#method-capi_08a5921e4bfab31c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Репозиторий: libhubbub: hubbub_parser_insert_chunk](https://github.com/netsurf-browser/libhubbub/blob/68989e60c786f1ee490db95c44769c368d135262/include/hubbub/parser.h#L96)

- [`document\html\hubbub_parser_parse_chunk`](../../docs/core_catalog/bindings/document.lm2#L62240)

  Эти данные закодированы во входной кодировке

  **Результат:** HUBBUB_OK в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`hubbub_parser_parse_chunk`](../../docs/core_catalog/bindings/document.lm2#L62240):**

  ```lm2
  document\html\libhubbub\hubbub_parser_parse_chunk(input_parser input_data input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [parser.c:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Fsrc%2Fparser.c&lang=ru#line-235)

  Источник: [parser.c:227](https://github.com/netsurf-browser/libhubbub/blob/68989e60c786f1ee490db95c44769c368d135262/src/parser.c#L227) · [parser.h:78](https://github.com/netsurf-browser/libhubbub/blob/68989e60c786f1ee490db95c44769c368d135262/include/hubbub/parser.h#L78)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libhubbub.ru.md#method-capi_23415260c32947c8).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Репозиторий: libhubbub: hubbub_parser_parse_chunk](https://github.com/netsurf-browser/libhubbub/blob/68989e60c786f1ee490db95c44769c368d135262/include/hubbub/parser.h#L79)

<a id="example-capi_4cd886a8d69706ad"></a>
#### Шаблон вызова: `document\html\hubbub_parser_completed`

Завершение разбора <p>LMX</p> с получением ровно одного токена EOF.

Для этого вызова вызывающий код подготавливает значения DATA, описанные ниже. Шаблон использует уже созданные нативные ресурсы и буферы; их время жизни охватывает вызов.

```lm2
Examples:
    usage:
        @document\html\libhubbub\hubbub_parser: parser
        return: document\html\libhubbub\hubbub_error
        run:
            return: document\html\hubbub_parser_completed(parser)
```

Нативные входы этого примера:

| Аргумент | Значение и смысл |
| --- | --- |
| `parser` | Live UTF-8 hubbub parser with an admitted token handler installed through HUBBUB_PARSER_TOKEN_HANDLER, after successfully feeding exactly the bytes <p>LMX</p>; completion has not been called before. |

Условия этого примера:

- The synchronous token handler records token data immediately and returns HUBBUB_OK; it does not keep borrowed pointers beyond their valid callback lifetime.
- Admit a hubbub_error ordinal observer, keep parser and handler state live, and destroy the parser after checks.

Проверка ожидает нативный результат: `0`.

Проверка наблюдает результат и выходные данные:

| Наблюдение | Ожидается |
| --- | --- |
| Read the fixture token-handler count for HUBBUB_TOKEN_EOF after exactly one completion call. | `1` |
| Compare the accumulated character-token bytes to ASCII LMX, independently of how the parser chunks tokens. Return exactly these published output bytes as a live LMX []u8 array; comparison is performed by the LMX check. | `[76, 77, 88]` |

[Пример LMX](../../docs/core_catalog/bindings/netsurf_extra_libhubbub.help.lm2#L54) · [Проверка LMX](../../docs/core_catalog/bindings/netsurf_extra_libhubbub.help.lm2#L79)

Статус исполнения проверок: `NOT_RUN`.

### Элементы, атрибуты и символьные ссылки

| Аргументы | Назначение и использование |
| --- | --- |
| `ctxt`, `doc`, `elem` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `arg1`, `arg2`, `name`, `elem`, `doc`, `out`, `outlen`, `in` | Имена элемента/атрибута для проверки HTML-модели либо текст для преобразования сущностей. Inlen/outlen ограничивают вход/выход и возвращают обработанные размеры в конвертерах. |

- [`document\html\htmlAttrAllowed`](../../docs/core_catalog/bindings/document.lm2#L62666)

  Здесь используется htmlElemDesc вместо имени, чтобы подчеркнуть тот факт, что в противном случае возникнут накладные расходы на поиск.

  **Форма вызова [`htmlAttrAllowed`](../../docs/core_catalog/bindings/document.lm2#L62666):**

  ```lm2
  document\html\libxml2\htmlAttrAllowed(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [HTMLparser.c:5457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=ru#line-5457)

  Источник: [HTMLparser.h:380](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLparser.h#L380) · [HTMLparser.h:384](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLparser.h#L384)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_d290060082c8b3e9).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlAutoCloseTag`](../../docs/core_catalog/bindings/document.lm2#L62910)

  HTML DTD  позволяет тегу неявно закрывать другие теги. Список хранится в array htmlStartClose. Эта function проверяет, будет ли элемент или один из его дочерних элементов автоматически закрывать данный тег.

  **Результат:** 1, если автозакрытие, 0 в противном случае.

  **Форма вызова [`htmlAutoCloseTag`](../../docs/core_catalog/bindings/document.lm2#L62910):**

  ```lm2
  document\html\libxml2\htmlAutoCloseTag(input_doc input_name input_elem)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [HTMLparser.c:1438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=ru#line-1438)

  Источник: [HTMLparser.c:1424](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/HTMLparser.c#L1424) · [HTMLparser.h:126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLparser.h#L126)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_f853e8ad985646c8).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlElementAllowedHere`](../../docs/core_catalog/bindings/document.lm2#L62651)

  **Форма вызова [`htmlElementAllowedHere`](../../docs/core_catalog/bindings/document.lm2#L62651):**

  ```lm2
  document\html\libxml2\htmlElementAllowedHere(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [HTMLparser.c:5430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=ru#line-5430)

  Источник: [HTMLparser.h:386](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLparser.h#L386) · [HTMLparser.c:5430](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/HTMLparser.c#L5430)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_f28a22cf311da822).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlElementStatusHere`](../../docs/core_catalog/bindings/document.lm2#L63192)

  **Форма вызова [`htmlElementStatusHere`](../../docs/core_catalog/bindings/document.lm2#L63192):**

  ```lm2
  document\html\libxml2\htmlElementStatusHere(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [HTMLparser.c:5443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=ru#line-5443)

  Источник: [HTMLparser.h:388](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLparser.h#L388) · [HTMLparser.c:5443](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/HTMLparser.c#L5443)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_b25acf0a3821f4ab).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlEncodeEntities`](../../docs/core_catalog/bindings/document.lm2#L62862)

  Возьмите блок символов UTF-8  и попытайтесь преобразовать его в блок символов ASCII плюс HTML.

  **Результат:** 0 в случае успеха, -2 в случае сбоя перекодирования или -1 в противном случае. Значение `inlen` после возврата представляет собой количество октетов, использованных, поскольку return value положительное, в противном случае оно непредсказуемо.
  Значение `outlen` после возврата — это количество использованных октетов.

  **Форма вызова [`htmlEncodeEntities`](../../docs/core_catalog/bindings/document.lm2#L62862):**

  ```lm2
  document\html\libxml2\htmlEncodeEntities(input_out input_outlen input_in input_inlen input_quoteChar)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [HTMLparser.c:2053](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=ru#line-2053)

  Источник: [HTMLparser.c:2036](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/HTMLparser.c#L2036) · [HTMLparser.h:181](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLparser.h#L181)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_0c524fcd50efe970).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlEntityLookup`](../../docs/core_catalog/bindings/document.lm2#L63243)

  Найдите данную сущность в EntitiesTable

  **Результат:** связанный htmlEntityDesc, если найден, NULL в противном случае.

  **Форма вызова [`htmlEntityLookup`](../../docs/core_catalog/bindings/document.lm2#L63243):**

  ```lm2
  document\html\libxml2\htmlEntityLookup(input_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [HTMLparser.c:1894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=ru#line-1894)

  Источник: [HTMLparser.c:1883](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/HTMLparser.c#L1883) · [HTMLparser.h:115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLparser.h#L115)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_16d58fa24bc5d4dd).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlEntityValueLookup`](../../docs/core_catalog/bindings/document.lm2#L63325)

  Найдите данную сущность в EntitiesTable

  **Результат:** связанный htmlEntityDesc, если найден, NULL в противном случае.

  **Форма вызова [`htmlEntityValueLookup`](../../docs/core_catalog/bindings/document.lm2#L63325):**

  ```lm2
  document\html\libxml2\htmlEntityValueLookup(input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [HTMLparser.c:1925](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=ru#line-1925)

  Источник: [HTMLparser.c:1914](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/HTMLparser.c#L1914) · [HTMLparser.h:118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLparser.h#L118)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_2e79d9d41fda12bb).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlHandleOmittedElem`](../../docs/core_catalog/bindings/document.lm2#L62453)

  Установите и верните предыдущее значение для обработки пропущенных тегов HTML.

  **Результат:** последнее значение 0 для отсутствия обработки, 1 для автоматической вставки.

  **Форма вызова [`htmlHandleOmittedElem`](../../docs/core_catalog/bindings/document.lm2#L62453):**

  ```lm2
  document\html\libxml2\htmlHandleOmittedElem(input_val)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [HTMLparser.c:5415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=ru#line-5415)

  Источник: [HTMLparser.c:5405](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/HTMLparser.c#L5405) · [HTMLparser.h:190](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLparser.h#L190)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_4468d0dba82a2fb5).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlInitAutoClose`](../../docs/core_catalog/bindings/document.lm2#L63170)

  Общественных function всего несколько.

  **Форма вызова [`htmlInitAutoClose`](../../docs/core_catalog/bindings/document.lm2#L63170):**

  ```lm2
  document\html\libxml2\htmlInitAutoClose()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [HTMLparser.c:1245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=ru#line-1245)

  Источник: [HTMLparser.c:1241](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/HTMLparser.c#L1241) · [HTMLparser.h:104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLparser.h#L104)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_051ff4681a148e3e).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlIsAutoClosed`](../../docs/core_catalog/bindings/document.lm2#L62957)

  HTML DTD  позволяет тегу неявно закрывать другие теги. Список хранится в array htmlStartClose. Эта function проверяет, закрывается ли тег автоматически одним из его дочерних элементов.

  **Результат:** 1, если автозакрытие, 0 в противном случае.

  **Форма вызова [`htmlIsAutoClosed`](../../docs/core_catalog/bindings/document.lm2#L62957):**

  ```lm2
  document\html\libxml2\htmlIsAutoClosed(input_doc input_elem)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [HTMLparser.c:1464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=ru#line-1464)

  Источник: [HTMLparser.c:1452](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/HTMLparser.c#L1452) · [HTMLparser.h:122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLparser.h#L122)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_db9c43b7f028951b).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlIsScriptAttribute`](../../docs/core_catalog/bindings/document.lm2#L63232)

  Проверьте, имеет ли атрибут type контента «Скрипт».

  **Результат:** 1 — атрибут является скриптом 0, иначе

  **Форма вызова [`htmlIsScriptAttribute`](../../docs/core_catalog/bindings/document.lm2#L63232):**

  ```lm2
  document\html\libxml2\htmlIsScriptAttribute(input_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [HTMLparser.c:1568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=ru#line-1568)

  Источник: [HTMLparser.c:1559](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/HTMLparser.c#L1559) · [HTMLparser.h:187](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLparser.h#L187)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_c0b2f5e39c4f7b3b).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlNodeStatus`](../../docs/core_catalog/bindings/document.lm2#L62969)

  **Форма вызова [`htmlNodeStatus`](../../docs/core_catalog/bindings/document.lm2#L62969):**

  ```lm2
  document\html\libxml2\htmlNodeStatus(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [HTMLparser.c:5472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=ru#line-5472)

  Источник: [HTMLparser.h:390](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLparser.h#L390) · [HTMLparser.c:5472](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/HTMLparser.c#L5472)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_5eb083bf48cb1e56).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlParseCharRef`](../../docs/core_catalog/bindings/document.lm2#L63264)

  **Форма вызова [`htmlParseCharRef`](../../docs/core_catalog/bindings/document.lm2#L63264):**

  ```lm2
  document\html\libxml2\htmlParseCharRef(input_ctxt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [HTMLparser.c:3414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=ru#line-3414)

  Источник: [HTMLparser.h:135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLparser.h#L135)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_eb45d178916ffdae).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlParseEntityRef`](../../docs/core_catalog/bindings/document.lm2#L62784)

  **Форма вызова [`htmlParseEntityRef`](../../docs/core_catalog/bindings/document.lm2#L62784):**

  ```lm2
  document\html\libxml2\htmlParseEntityRef(input_ctxt input_str)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [HTMLparser.c:2858](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=ru#line-2858)

  Источник: [HTMLparser.h:131](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLparser.h#L131)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_e1b998525c62ee99).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlTagLookup`](../../docs/core_catalog/bindings/document.lm2#L63254)

  Найдите тег HTML в ElementTable.

  **Результат:** соответствующий htmlElemDesc или NULL, если не найден.

  **Форма вызова [`htmlTagLookup`](../../docs/core_catalog/bindings/document.lm2#L63254):**

  ```lm2
  document\html\libxml2\htmlTagLookup(input_tag)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [HTMLparser.c:1265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=ru#line-1265)

  Источник: [HTMLparser.c:1256](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/HTMLparser.c#L1256) · [HTMLparser.h:112](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLparser.h#L112)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_34f49b53634b8f84).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlUTF8ToHtml`](../../docs/core_catalog/bindings/document.lm2#L62840)

  Возьмите блок символов UTF-8  и попытайтесь преобразовать его в блок символов ASCII плюс HTML.

  **Результат:** 0 в случае успеха, -2 в случае сбоя перекодирования или -1 в противном случае. Значение `inlen` после возврата представляет собой количество октетов, использованных, поскольку return value положительное, в противном случае оно непредсказуемо.
  Значение `outlen` после возврата — это количество использованных октетов.

  **Форма вызова [`htmlUTF8ToHtml`](../../docs/core_catalog/bindings/document.lm2#L62840):**

  ```lm2
  document\html\libxml2\htmlUTF8ToHtml(input_out input_outlen input_in input_inlen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [HTMLparser.c:1952](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=ru#line-1952)

  Источник: [HTMLparser.c:1936](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/HTMLparser.c#L1936) · [HTMLparser.h:175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLparser.h#L175)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_5c11e7de2ea85a2a).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

<a id="purpose-serialization"></a>
## Вывод HTML

Сериализация записывает документ или узел в память, файл либо выходной поток. Форматирование и кодировка выбираются отдельно от содержимого дерева.

| Аргументы | Назначение и использование |
| --- | --- |
| `cur`, `doc` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `encoding`, `buf`, `format`, `filename`, `mem`, `size`, `f` | Назначение сериализации: файл, поток или получаемый буфер с длиной. Encoding/format/options задают запись, depth — начальный уровень вывода узла. |

- [`document\html\htmlDocContentDumpFormatOutput`](../../docs/core_catalog/bindings/document.lm2#L62997)

  **Форма вызова [`htmlDocContentDumpFormatOutput`](../../docs/core_catalog/bindings/document.lm2#L62997):**

  ```lm2
  document\html\libxml2\htmlDocContentDumpFormatOutput(input_buf input_cur input_encoding input_format)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [HTMLtree.c:1159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLtree.c&lang=ru#line-1159)

  Источник: [HTMLtree.h:104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLtree.h#L104)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_c731cf166741cf73).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlDocContentDumpOutput`](../../docs/core_catalog/bindings/document.lm2#L62982)

  **Форма вызова [`htmlDocContentDumpOutput`](../../docs/core_catalog/bindings/document.lm2#L62982):**

  ```lm2
  document\html\libxml2\htmlDocContentDumpOutput(input_buf input_cur input_encoding)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [HTMLtree.c:1175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLtree.c&lang=ru#line-1175)

  Источник: [HTMLtree.h:100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLtree.h#L100)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_efccc1b94bd67996).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlDocDump`](../../docs/core_catalog/bindings/document.lm2#L62606)

  Сериализуйте документ HTML в открытый документ `FILE`.

  **Результат:** количество записанных byte или -1 в случае сбоя.

  **Форма вызова [`htmlDocDump`](../../docs/core_catalog/bindings/document.lm2#L62606):**

  ```lm2
  document\html\libxml2\htmlDocDump(input_f input_cur)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [HTMLtree.c:1205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLtree.c&lang=ru#line-1205)

  Источник: [HTMLtree.c:1186](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/HTMLtree.c#L1186) · [HTMLtree.h:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLtree.h#L75)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_3a5bf4c89e476eb2).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlDocDumpMemory`](../../docs/core_catalog/bindings/document.lm2#L62925)

  То же, что #htmlDocDumpMemoryFormat с `format`, установленным на 1, что обычно нежелательно. Также посмотрите предупреждения там. Использование этой function — DISCOURAGED в пользу #htmlDocContentDumpFormatOutput.

  **Форма вызова [`htmlDocDumpMemory`](../../docs/core_catalog/bindings/document.lm2#L62925):**

  ```lm2
  document\html\libxml2\htmlDocDumpMemory(input_cur input_mem input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [HTMLtree.c:651](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLtree.c&lang=ru#line-651)

  Источник: [HTMLtree.c:640](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/HTMLtree.c#L640) · [HTMLtree.h:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLtree.h#L50)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_32961f78c865db65).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlDocDumpMemoryFormat`](../../docs/core_catalog/bindings/document.lm2#L62942)

  Сериализуйте узел HTML в memory, также возвращая размер результата. Освобождение memory зависит от вызывающего абонента.

  **Форма вызова [`htmlDocDumpMemoryFormat`](../../docs/core_catalog/bindings/document.lm2#L62942):**

  ```lm2
  document\html\libxml2\htmlDocDumpMemoryFormat(input_cur input_mem input_size input_format)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [HTMLtree.c:602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLtree.c&lang=ru#line-602)

  Источник: [HTMLtree.c:587](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/HTMLtree.c#L587) · [HTMLtree.h:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLtree.h#L54)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_12cfd49e6d4a9b15).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlNodeDump`](../../docs/core_catalog/bindings/document.lm2#L62878)

  Сериализуйте узел HTML в узел xmlBuffer. Всегда использует UTF-8.

  **Результат:** количество записанных byte или -1 в случае ошибки

  **Форма вызова [`htmlNodeDump`](../../docs/core_catalog/bindings/document.lm2#L62878):**

  ```lm2
  document\html\libxml2\htmlNodeDump(input_buf input_doc input_cur)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [HTMLtree.c:511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLtree.c&lang=ru#line-511)

  Источник: [HTMLtree.c:502](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/HTMLtree.c#L502) · [HTMLtree.h:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLtree.h#L71)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_3af4115cfda5bbee).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlNodeDumpFile`](../../docs/core_catalog/bindings/document.lm2#L62621)

  То же, что #htmlNodeDumpFileFormat с `format`, установленным на 1, что обычно нежелательно. Использование этой function — DISCOURAGED в пользу #htmlNodeDumpFileFormat.

  **Форма вызова [`htmlNodeDumpFile`](../../docs/core_catalog/bindings/document.lm2#L62621):**

  ```lm2
  document\html\libxml2\htmlNodeDumpFile(input_out input_doc input_cur)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [HTMLtree.c:583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLtree.c&lang=ru#line-583)

  Источник: [HTMLtree.c:573](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/HTMLtree.c#L573) · [HTMLtree.h:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLtree.h#L78)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_14ee6c5bfc4105f4).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlNodeDumpFileFormat`](../../docs/core_catalog/bindings/document.lm2#L62639)

  **Форма вызова [`htmlNodeDumpFileFormat`](../../docs/core_catalog/bindings/document.lm2#L62639):**

  ```lm2
  document\html\libxml2\htmlNodeDumpFileFormat(input_out input_doc input_cur input_encoding input_format)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [HTMLtree.c:548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLtree.c&lang=ru#line-548)

  Источник: [HTMLtree.h:82](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLtree.h#L82)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_c3d54f6a39afe1df).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlNodeDumpFormatOutput`](../../docs/core_catalog/bindings/document.lm2#L63029)

  **Форма вызова [`htmlNodeDumpFormatOutput`](../../docs/core_catalog/bindings/document.lm2#L63029):**

  ```lm2
  document\html\libxml2\htmlNodeDumpFormatOutput(input_buf input_doc input_cur input_encoding input_format)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [HTMLtree.c:1128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLtree.c&lang=ru#line-1128)

  Источник: [HTMLtree.h:94](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLtree.h#L94)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_bca5c497b46a5686).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlNodeDumpOutput`](../../docs/core_catalog/bindings/document.lm2#L63012)

  **Форма вызова [`htmlNodeDumpOutput`](../../docs/core_catalog/bindings/document.lm2#L63012):**

  ```lm2
  document\html\libxml2\htmlNodeDumpOutput(input_buf input_doc input_cur input_encoding)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [HTMLtree.c:1145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLtree.c&lang=ru#line-1145)

  Источник: [HTMLtree.h:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLtree.h#L89)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_8b4eb78c9f6bff90).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlSaveFile`](../../docs/core_catalog/bindings/document.lm2#L62540)

  Сериализуйте документ HTML в файл.

  **Результат:** количество записанных byte или -1 в случае сбоя.

  **Форма вызова [`htmlSaveFile`](../../docs/core_catalog/bindings/document.lm2#L62540):**

  ```lm2
  document\html\libxml2\htmlSaveFile(input_filename input_cur)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [HTMLtree.c:1243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLtree.c&lang=ru#line-1243)

  Источник: [HTMLtree.c:1229](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/HTMLtree.c#L1229) · [HTMLtree.h:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLtree.h#L59)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_ed6778065df8e8b0).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlSaveFileEnc`](../../docs/core_catalog/bindings/document.lm2#L62556)

  Сериализуйте документ HTML в файл.

  **Результат:** количество записанных byte или -1 в случае сбоя.

  **Форма вызова [`htmlSaveFileEnc`](../../docs/core_catalog/bindings/document.lm2#L62556):**

  ```lm2
  document\html\libxml2\htmlSaveFileEnc(input_filename input_cur input_encoding)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [HTMLtree.c:1308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLtree.c&lang=ru#line-1308)

  Источник: [HTMLtree.c:1295](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/HTMLtree.c#L1295) · [HTMLtree.h:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLtree.h#L62)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_d0119b3a4c861ae0).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlSaveFileFormat`](../../docs/core_catalog/bindings/document.lm2#L62574)

  Сериализуйте документ HTML в файл, используя заданную кодировку.

  **Результат:** количество записанных byte или -1 в случае сбоя.

  **Форма вызова [`htmlSaveFileFormat`](../../docs/core_catalog/bindings/document.lm2#L62574):**

  ```lm2
  document\html\libxml2\htmlSaveFileFormat(input_filename input_cur input_encoding input_format)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [HTMLtree.c:1266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLtree.c&lang=ru#line-1266)

  Источник: [HTMLtree.c:1247](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/HTMLtree.c#L1247) · [HTMLtree.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLtree.h#L66)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_59a27fc74244c192).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

<a id="purpose-tree"></a>
## Дерево, элементы и свойства

Документ хранит структуру HTML и сведения о кодировке. Вспомогательные проверки распознают свойства тегов и атрибутов; обработчик ошибок сообщает результат разбора.

| Аргументы | Назначение и использование |
| --- | --- |
| `doc` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `URI`, `ExternalID`, `name`, `encoding`, `error` | Идентификаторы документа/DTD, кодировка и код HTML-ошибки для диагностического текста. |

- [`document\html\htmlDefaultSAXHandlerInit`](../../docs/core_catalog/bindings/document.lm2#L63164)

  **Форма вызова [`htmlDefaultSAXHandlerInit`](../../docs/core_catalog/bindings/document.lm2#L63164):**

  ```lm2
  document\html\libxml2\htmlDefaultSAXHandlerInit()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [SAX2.c:2838](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=ru#line-2838)

  Источник: [SAX2.c:2833](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/SAX2.c#L2833) · [SAX2.h:165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/SAX2.h#L165)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_3037e19b85c044a6).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlGetMetaEncoding`](../../docs/core_catalog/bindings/document.lm2#L63313)

  Найдите объявление и кодировку в метатегах.

  **Результат:** кодировка NULL, если не найдена.

  **Форма вызова [`htmlGetMetaEncoding`](../../docs/core_catalog/bindings/document.lm2#L63313):**

  ```lm2
  document\html\libxml2\htmlGetMetaEncoding(input_doc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [HTMLtree.c:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLtree.c&lang=ru#line-264)

  Источник: [HTMLtree.c:253](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/HTMLtree.c#L253) · [HTMLtree.h:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLtree.h#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_988e44ca2edb0836).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlIsBooleanAttr`](../../docs/core_catalog/bindings/document.lm2#L63225)

  Определите, является ли данный атрибут boolean атрибутом. Это не обрабатывает HTML5.

  **Результат:** false, если атрибут не является boolean, в противном случае — true.

  **Форма вызова [`htmlIsBooleanAttr`](../../docs/core_catalog/bindings/document.lm2#L63225):**

  ```lm2
  document\html\libxml2\htmlIsBooleanAttr(input_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [HTMLtree.c:361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLtree.c&lang=ru#line-361)

  Источник: [HTMLtree.c:351](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/HTMLtree.c#L351) · [HTMLtree.h:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLtree.h#L113)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_30d6fec7ef74dd90).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlNewDoc`](../../docs/core_catalog/bindings/document.lm2#L63206)

  Создает новый документ HTML.

  **Результат:** новый документ

  **Форма вызова [`htmlNewDoc`](../../docs/core_catalog/bindings/document.lm2#L63206):**

  ```lm2
  document\html\libxml2\htmlNewDoc(input_URI input_ExternalID)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [HTMLparser.c:2279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=ru#line-2279)

  Источник: [HTMLparser.c:2271](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/HTMLparser.c#L2271) · [HTMLtree.h:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLtree.h#L35)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_ae9c41d03439067e).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlNewDocNoDtD`](../../docs/core_catalog/bindings/document.lm2#L63214)

  Создает новый документ HTML без узла DTD, если `URI` и `publicId` — это NULL.

  **Результат:** новый документ, не инициализируйте DTD, если он не указан.

  **Форма вызова [`htmlNewDocNoDtD`](../../docs/core_catalog/bindings/document.lm2#L63214):**

  ```lm2
  document\html\libxml2\htmlNewDocNoDtD(input_URI input_ExternalID)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [HTMLparser.c:2229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=ru#line-2229)

  Источник: [HTMLparser.c:2220](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/HTMLparser.c#L2220) · [HTMLtree.h:41](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLtree.h#L41)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_768c5290e505c981).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlSetMetaEncoding`](../../docs/core_catalog/bindings/document.lm2#L62893)

  Создает или обновляет метатег с объявлением кодировки.

  **Результат:** 0 в случае успеха, 1, если головной элемент не найден или argument недействительны, и -1, если memory allocation не удалось.

  **Форма вызова [`htmlSetMetaEncoding`](../../docs/core_catalog/bindings/document.lm2#L62893):**

  ```lm2
  document\html\libxml2\htmlSetMetaEncoding(input_doc input_encoding)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [HTMLtree.c:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLtree.c&lang=ru#line-299)

  Источник: [HTMLtree.c:288](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/HTMLtree.c#L288) · [HTMLtree.h:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLtree.h#L46)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_1889663e66243c7c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\hubbub_error_to_string`](../../docs/core_catalog/bindings/document.lm2#L62168)

  Преобразование значения ошибки гомона в string

  **Результат:** pointer на строковое представление ошибки или NULL, если неизвестно.

  **Форма вызова [`hubbub_error_to_string`](../../docs/core_catalog/bindings/document.lm2#L62168):**

  ```lm2
  document\html\libhubbub\hubbub_error_to_string(input_error)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [errors.c:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Fsrc%2Futils%2Ferrors.c&lang=ru#line-18)

  Источник: [errors.c:12](https://github.com/netsurf-browser/libhubbub/blob/68989e60c786f1ee490db95c44769c368d135262/src/utils/errors.c#L12) · [errors.h:34](https://github.com/netsurf-browser/libhubbub/blob/68989e60c786f1ee490db95c44769c368d135262/include/hubbub/errors.h#L34)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libhubbub.ru.md#method-capi_17cca74c4d6d4e21).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Репозиторий: libhubbub: hubbub_error_to_string](https://github.com/netsurf-browser/libhubbub/blob/68989e60c786f1ee490db95c44769c368d135262/include/hubbub/errors.h#L35)

[Все группы операторов](../operators.ru.md)
