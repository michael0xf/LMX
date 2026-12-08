# Схемы данных

Схемы данных — библиотека libxml2.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\schema`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| libxml2 | [Справка](../../docs/core_catalog/bindings/scientific_formats_libxml2.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L103196) | Разбор, создание и изменение XML, поиск XPath и проверка документов. |

## Содержание

- [Разбор и подготовка схемы](#purpose-parsing)
- [Проверка документа и значений](#purpose-validation)
- [Типы и ограничения](#purpose-types)
- [Контексты и диагностика](#purpose-resources)

<a id="purpose-parsing"></a>
## Разбор и подготовка схемы

Сначала разбирают схему XSD, Relax NG или Schematron. Полученное описание используют для проверки документов; контекст разбора и готовая схема освобождаются отдельно.

| Аргументы | Назначение и использование |
| --- | --- |
| `ctxt`, `ctx`, `doc` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `URL`, `buffer`, `size` | Файл/URI, дескриптор или порция исходных байтов с длиной. Encoding задаёт кодировку, options — режим разбора; terminate завершает push-поток. |
| `err`, `warn`, `serror` | SAX и I/O-обработчики с пользовательским состоянием. Err/warn/serror получают диагностику; ioread/ioclose обслуживают открытый источник. |

- [`document\schema\xmlRelaxNGFreeParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L104205)

  Освободите ресурсы, связанные с context синтаксического анализатора схемы.

  **Форма вызова [`xmlRelaxNGFreeParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L104205):**

  ```lm2
  document\schema\libxml2\xmlRelaxNGFreeParserCtxt(input_ctxt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [relaxng.c:6640](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Frelaxng.c&lang=ru#line-6640)

  Источник: [relaxng.c:6634](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/relaxng.c#L6634) · [relaxng.h:144](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/relaxng.h#L144)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_edd43ea7ef1285a4).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: RELAX NG](https://ru.wikipedia.org/wiki/RELAX_NG) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlRelaxNGGetParserErrors`](../../docs/core_catalog/bindings/document.lm2#L103347)

  Получите информацию callback, используемую для обработки ошибок в context проверки.

  **Результат:** -1 в случае сбоя, 0 в противном случае.

  **Форма вызова [`xmlRelaxNGGetParserErrors`](../../docs/core_catalog/bindings/document.lm2#L103347):**

  ```lm2
  document\schema\libxml2\xmlRelaxNGGetParserErrors(input_ctxt input_err input_warn input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [relaxng.c:7463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Frelaxng.c&lang=ru#line-7463)

  Источник: [relaxng.c:7453](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/relaxng.c#L7453) · [relaxng.h:151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/relaxng.h#L151)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_8db008324cb2a3c0).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: RELAX NG](https://ru.wikipedia.org/wiki/RELAX_NG) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlRelaxNGNewDocParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L104138)

  Создайте context анализатора XML RelaxNGs для этого документа. Примечание. Поскольку процесс компиляции схемы RelaxNG изменяет документ, parameter `doc` дублируется внутри.

  **Результат:** context parser или NULL в случае ошибки

  **Форма вызова [`xmlRelaxNGNewDocParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L104138):**

  ```lm2
  document\schema\libxml2\xmlRelaxNGNewDocParserCtxt(input_doc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [relaxng.c:6609](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Frelaxng.c&lang=ru#line-6609)

  Источник: [relaxng.c:6600](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/relaxng.c#L6600) · [relaxng.h:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/relaxng.h#L133)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_0551e56f3ba54824).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: RELAX NG](https://ru.wikipedia.org/wiki/RELAX_NG) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlRelaxNGNewMemParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L103272)

  Создайте context анализа XML RelaxNGs для того buffer memory, который, как ожидается, будет содержать файл XML RelaxNGs.

  **Результат:** context parser или NULL в случае ошибки

  **Форма вызова [`xmlRelaxNGNewMemParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L103272):**

  ```lm2
  document\schema\libxml2\xmlRelaxNGNewMemParserCtxt(input_buffer input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [relaxng.c:6581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Frelaxng.c&lang=ru#line-6581)

  Источник: [relaxng.c:6572](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/relaxng.c#L6572) · [relaxng.h:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/relaxng.h#L130)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_f6645ef65b26f497).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: RELAX NG](https://ru.wikipedia.org/wiki/RELAX_NG) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlRelaxNGNewParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L103216)

  Интерфейсы для парсинга.

  **Результат:** context parser или NULL в случае ошибки

  **Форма вызова [`xmlRelaxNGNewParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L103216):**

  ```lm2
  document\schema\libxml2\xmlRelaxNGNewParserCtxt(input_URL)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [relaxng.c:6554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Frelaxng.c&lang=ru#line-6554)

  Источник: [relaxng.c:6546](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/relaxng.c#L6546) · [relaxng.h:124](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/relaxng.h#L124)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_21c9de437ebed88d).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: RELAX NG](https://ru.wikipedia.org/wiki/RELAX_NG) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlRelaxNGParse`](../../docs/core_catalog/bindings/document.lm2#L104196)

  проанализировать ресурс определения схемы и построить внутреннюю structure схемы XML, которую можно использовать для проверки instance.

  **Результат:** внутренняя structure XML RelaxNG, построенная из ресурса или NULL в случае ошибки

  **Форма вызова [`xmlRelaxNGParse`](../../docs/core_catalog/bindings/document.lm2#L104196):**

  ```lm2
  document\schema\libxml2\xmlRelaxNGParse(input_ctxt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [relaxng.c:7282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Frelaxng.c&lang=ru#line-7282)

  Источник: [relaxng.c:7273](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/relaxng.c#L7273) · [relaxng.h:165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/relaxng.h#L165)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_47138d3e34286d41).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: RELAX NG](https://ru.wikipedia.org/wiki/RELAX_NG) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlRelaxNGSetParserErrors`](../../docs/core_catalog/bindings/document.lm2#L103363)

  Установите callback, используемые для обработки ошибок для context проверки.

  **Форма вызова [`xmlRelaxNGSetParserErrors`](../../docs/core_catalog/bindings/document.lm2#L103363):**

  ```lm2
  document\schema\libxml2\xmlRelaxNGSetParserErrors(input_ctxt input_err input_warn input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [relaxng.c:7441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Frelaxng.c&lang=ru#line-7441)

  Источник: [relaxng.c:7430](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/relaxng.c#L7430) · [relaxng.h:146](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/relaxng.h#L146)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_4299551a5cb74018).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: RELAX NG](https://ru.wikipedia.org/wiki/RELAX_NG) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlRelaxNGSetParserStructuredErrors`](../../docs/core_catalog/bindings/document.lm2#L103391)

  Установите callback, используемые для обработки ошибок для context синтаксического анализа.

  **Форма вызова [`xmlRelaxNGSetParserStructuredErrors`](../../docs/core_catalog/bindings/document.lm2#L103391):**

  ```lm2
  document\schema\libxml2\xmlRelaxNGSetParserStructuredErrors(input_ctxt input_serror input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [relaxng.c:7486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Frelaxng.c&lang=ru#line-7486)

  Источник: [relaxng.c:7478](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/relaxng.c#L7478) · [relaxng.h:156](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/relaxng.h#L156)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_0593ebda47c1f648).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: RELAX NG](https://ru.wikipedia.org/wiki/RELAX_NG) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaFreeParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L104285)

  Освободите ресурсы, связанные с context синтаксического анализатора схемы.

  **Форма вызова [`xmlSchemaFreeParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L104285):**

  ```lm2
  document\schema\libxml2\xmlSchemaFreeParserCtxt(input_ctxt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlschemas.c:12242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=ru#line-12242)

  Источник: [xmlschemas.c:12236](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemas.c#L12236) · [xmlschemas.h:143](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemas.h#L143)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_52b9a0ead090de78).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: XML Schema (W3C)](https://ru.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaGetParserErrors`](../../docs/core_catalog/bindings/document.lm2#L103596)

  Получите информацию callback, используемую для обработки ошибок в context синтаксического анализатора.

  **Результат:** -1 в случае сбоя, 0 в противном случае.

  **Форма вызова [`xmlSchemaGetParserErrors`](../../docs/core_catalog/bindings/document.lm2#L103596):**

  ```lm2
  document\schema\libxml2\xmlSchemaGetParserErrors(input_ctxt input_err input_warn input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlschemas.c:21033](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=ru#line-21033)

  Источник: [xmlschemas.c:21023](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemas.c#L21023) · [xmlschemas.h:154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemas.h#L154)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_ea587561a2aedd12).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML Schema (W3C)](https://ru.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaNewDocParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L104150)

  Создайте context анализа схем XML для этого документа. NB. Документ может быть изменен в процессе анализа.

  **Результат:** context parser или NULL в случае ошибки

  **Форма вызова [`xmlSchemaNewDocParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L104150):**

  ```lm2
  document\schema\libxml2\xmlSchemaNewDocParserCtxt(input_doc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlschemas.c:12219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=ru#line-12219)

  Источник: [xmlschemas.c:12211](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemas.c#L12211) · [xmlschemas.h:141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemas.h#L141)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_582cd48b867da6e4).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: XML Schema (W3C)](https://ru.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaNewMemParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L103285)

  Создайте context анализа схем XML для того buffer memory, который, как ожидается, будет содержать файл схем XML.

  **Результат:** context parser или NULL в случае ошибки

  **Форма вызова [`xmlSchemaNewMemParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L103285):**

  ```lm2
  document\schema\libxml2\xmlSchemaNewMemParserCtxt(input_buffer input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlschemas.c:12196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=ru#line-12196)

  Источник: [xmlschemas.c:12187](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemas.c#L12187) · [xmlschemas.h:138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemas.h#L138)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_ac08c67f344d354b).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: XML Schema (W3C)](https://ru.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaNewParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L103227)

  Интерфейсы для парсинга.

  **Результат:** context parser или NULL в случае ошибки

  **Форма вызова [`xmlSchemaNewParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L103227):**

  ```lm2
  document\schema\libxml2\xmlSchemaNewParserCtxt(input_URL)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlschemas.c:12172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=ru#line-12172)

  Источник: [xmlschemas.c:12164](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemas.c#L12164) · [xmlschemas.h:132](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemas.h#L132)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_842bab1cdfd8ee65).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: XML Schema (W3C)](https://ru.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaParse`](../../docs/core_catalog/bindings/document.lm2#L104276)

  проанализировать ресурс определения схемы и построить внутреннюю structure схемы XML, которую можно использовать для проверки instance.

  **Результат:** внутренняя structure схемы XML, построенная из ресурса или NULL в случае ошибки

  **Форма вызова [`xmlSchemaParse`](../../docs/core_catalog/bindings/document.lm2#L104276):**

  ```lm2
  document\schema\libxml2\xmlSchemaParse(input_ctxt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlschemas.c:20865](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=ru#line-20865)

  Источник: [xmlschemas.c:20856](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemas.c#L20856) · [xmlschemas.h:166](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemas.h#L166)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_d5b2f33b6dda9c70).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML Schema (W3C)](https://ru.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaSetParserErrors`](../../docs/core_catalog/bindings/document.lm2#L103626)

  Установите callback, используемые для обработки ошибок для context проверки.

  **Форма вызова [`xmlSchemaSetParserErrors`](../../docs/core_catalog/bindings/document.lm2#L103626):**

  ```lm2
  document\schema\libxml2\xmlSchemaSetParserErrors(input_ctxt input_err input_warn input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlschemas.c:20990](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=ru#line-20990)

  Источник: [xmlschemas.c:20979](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemas.c#L20979) · [xmlschemas.h:145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemas.h#L145)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_57ff95941479e884).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML Schema (W3C)](https://ru.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaSetParserStructuredErrors`](../../docs/core_catalog/bindings/document.lm2#L103640)

  Установите callback структурированной ошибки

  **Форма вызова [`xmlSchemaSetParserStructuredErrors`](../../docs/core_catalog/bindings/document.lm2#L103640):**

  ```lm2
  document\schema\libxml2\xmlSchemaSetParserStructuredErrors(input_ctxt input_serror input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlschemas.c:21011](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=ru#line-21011)

  Источник: [xmlschemas.c:21003](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemas.c#L21003) · [xmlschemas.h:150](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemas.h#L150)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_36350cdd71c80319).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML Schema (W3C)](https://ru.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaValidCtxtGetParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L104441)

  разрешить доступ к context синтаксического анализатора context проверки схемы

  **Результат:** context синтаксического анализатора context проверки схемы или NULL в случае ошибки.

  **Форма вызова [`xmlSchemaValidCtxtGetParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L104441):**

  ```lm2
  document\schema\libxml2\xmlSchemaValidCtxtGetParserCtxt(input_ctxt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlschemas.c:28485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=ru#line-28485)

  Источник: [xmlschemas.c:28477](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemas.c#L28477) · [xmlschemas.h:222](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemas.h#L222)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_f5e012e8fa0c6a46).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML Schema (W3C)](https://ru.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchematronFreeParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L104494)

  Освободите ресурсы, связанные с context синтаксического анализатора схемы.

  **Форма вызова [`xmlSchematronFreeParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L104494):**

  ```lm2
  document\schema\libxml2\xmlSchematronFreeParserCtxt(input_ctxt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [schematron.c:742](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fschematron.c&lang=ru#line-742)

  Источник: [schematron.c:736](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/schematron.c#L736) · [schematron.h:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/schematron.h#L89)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_45b81e7f32ba115a).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Schematron](https://ru.wikipedia.org/wiki/Schematron) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchematronNewDocParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L104162)

  Создайте context анализа XML Schematrons для этого документа. NB. Документ может быть изменен в процессе анализа.

  **Результат:** context parser или NULL в случае ошибки

  **Форма вызова [`xmlSchematronNewDocParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L104162):**

  ```lm2
  document\schema\libxml2\xmlSchematronNewDocParserCtxt(input_doc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [schematron.c:707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fschematron.c&lang=ru#line-707)

  Источник: [schematron.c:699](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/schematron.c#L699) · [schematron.h:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/schematron.h#L87)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_a529afd5db21dcb3).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Schematron](https://ru.wikipedia.org/wiki/Schematron) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchematronNewMemParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L103298)

  Создайте context анализа XML Schematrons для того buffer memory, который, как ожидается, будет содержать файл XML Schematrons.

  **Результат:** context parser или NULL в случае ошибки

  **Форма вызова [`xmlSchematronNewMemParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L103298):**

  ```lm2
  document\schema\libxml2\xmlSchematronNewMemParserCtxt(input_buffer input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [schematron.c:672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fschematron.c&lang=ru#line-672)

  Источник: [schematron.c:663](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/schematron.c#L663) · [schematron.h:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/schematron.h#L84)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_caba5ddd743b6554).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Schematron](https://ru.wikipedia.org/wiki/Schematron) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchematronNewParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L103238)

  Интерфейсы для парсинга.

  **Результат:** context parser или NULL в случае ошибки

  **Форма вызова [`xmlSchematronNewParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L103238):**

  ```lm2
  document\schema\libxml2\xmlSchematronNewParserCtxt(input_URL)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [schematron.c:634](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fschematron.c&lang=ru#line-634)

  Источник: [schematron.c:626](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/schematron.c#L626) · [schematron.h:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/schematron.h#L78)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_bdcd0b0e36cea262).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Schematron](https://ru.wikipedia.org/wiki/Schematron) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchematronParse`](../../docs/core_catalog/bindings/document.lm2#L104485)

  ** XMLPUBFUN void xmlSchematronSetParserErrors(xmlSchematronParserCtxt *ctxt, xmlSchematronValidityErrorFunc ошибка, xmlSchematronValidityWarningFunc предупреждение, void *ctx); XMLPUBFUN int xmlSchematronGetParserErrors(xmlSchematronParserCtxt *ctxt, xmlSchematronValidityErrorFunc * ошибка, xmlSchematronValidityWarningFunc * предупреждение, void **ctx); XMLPUBFUN int xmlSchematronIsValid (xmlSchematronValidCtxt *ctxt); ***

  **Результат:** внутренняя structure схемы XML, построенная из ресурса, или NULL в случае ошибки

  **Форма вызова [`xmlSchematronParse`](../../docs/core_catalog/bindings/document.lm2#L104485):**

  ```lm2
  document\schema\libxml2\xmlSchematronParse(input_ctxt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [schematron.c:1217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fschematron.c&lang=ru#line-1217)

  Источник: [schematron.c:1208](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/schematron.c#L1208) · [schematron.h:90](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/schematron.h#L90)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_18f608fa89433c3e).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Schematron](https://ru.wikipedia.org/wiki/Schematron) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

<a id="purpose-validation"></a>
## Проверка документа и значений

Контекст проверки связывает схему, документ и обработчики ошибок. Проверять можно готовое дерево или поток событий; результат сообщает, соблюдены ли ограничения схемы.

| Аргументы | Назначение и использование |
| --- | --- |
| `ctxt`, `ctx`, `doc`, `elem`, `schema`, `vctxt` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `err`, `warn`, `serror`, `sax`, `user_data` | SAX и I/O-обработчики с пользовательским состоянием. Err/warn/serror получают диагностику; ioread/ioclose обслуживают открытый источник. |
| `facet`, `value`, `val`, `type`, `options`, `valType`, `ws`, `typeDecl` | Проверяемое значение и schema-тип/ограничение. WS задаёт обработку пробелов, а actualLen/expectedLen относятся к проверке длины. |
| `elem`, `instance`, `filename`, `length`, `input`, `data`, `len`, `enc` | Экземпляр XML или его потоковое представление, проверяемое по схеме. Длина ограничивает предоставленный текст, SAX/user_data обслуживают потоковую проверку. |

- [`document\schema\xmlRelaxNGFreeValidCtxt`](../../docs/core_catalog/bindings/document.lm2#L104215)

  Освободите ресурсы, связанные с context проверки схемы.

  **Форма вызова [`xmlRelaxNGFreeValidCtxt`](../../docs/core_catalog/bindings/document.lm2#L104215):**

  ```lm2
  document\schema\libxml2\xmlRelaxNGFreeValidCtxt(input_ctxt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [relaxng.c:10617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Frelaxng.c&lang=ru#line-10617)

  Источник: [relaxng.c:10611](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/relaxng.c#L10611) · [relaxng.h:197](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/relaxng.h#L197)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_99a2cb5b5c539810).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: RELAX NG](https://ru.wikipedia.org/wiki/RELAX_NG) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlRelaxNGGetValidErrors`](../../docs/core_catalog/bindings/document.lm2#L103467)

  Получите информацию об ошибках и предупреждениях callback

  **Результат:** -1 в случае ошибки и 0 в противном случае.

  **Форма вызова [`xmlRelaxNGGetValidErrors`](../../docs/core_catalog/bindings/document.lm2#L103467):**

  ```lm2
  document\schema\libxml2\xmlRelaxNGGetValidErrors(input_ctxt input_err input_warn input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [relaxng.c:10704](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Frelaxng.c&lang=ru#line-10704)

  Источник: [relaxng.c:10694](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/relaxng.c#L10694) · [relaxng.h:187](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/relaxng.h#L187)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_7207404a2bf91253).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: RELAX NG](https://ru.wikipedia.org/wiki/RELAX_NG) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlRelaxNGNewValidCtxt`](../../docs/core_catalog/bindings/document.lm2#L104174)

  Создайте context проверки XML RelaxNGs на основе заданной схемы.

  **Результат:** context проверки или NULL в случае ошибки

  **Форма вызова [`xmlRelaxNGNewValidCtxt`](../../docs/core_catalog/bindings/document.lm2#L104174):**

  ```lm2
  document\schema\libxml2\xmlRelaxNGNewValidCtxt(input_schema)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [relaxng.c:10587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Frelaxng.c&lang=ru#line-10587)

  Источник: [relaxng.c:10580](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/relaxng.c#L10580) · [relaxng.h:195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/relaxng.h#L195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_6b96e8ca3e8a6b4c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: RELAX NG](https://ru.wikipedia.org/wiki/RELAX_NG) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlRelaxNGSetValidErrors`](../../docs/core_catalog/bindings/document.lm2#L103483)

  Интерфейсы для проверки

  **Форма вызова [`xmlRelaxNGSetValidErrors`](../../docs/core_catalog/bindings/document.lm2#L103483):**

  ```lm2
  document\schema\libxml2\xmlRelaxNGSetValidErrors(input_ctxt input_err input_warn input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [relaxng.c:10663](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Frelaxng.c&lang=ru#line-10663)

  Источник: [relaxng.c:10652](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/relaxng.c#L10652) · [relaxng.h:178](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/relaxng.h#L178)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_95dcad58cd11cdff).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: RELAX NG](https://ru.wikipedia.org/wiki/RELAX_NG) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlRelaxNGSetValidStructuredErrors`](../../docs/core_catalog/bindings/document.lm2#L103497)

  Установите callback структурированной ошибки

  **Форма вызова [`xmlRelaxNGSetValidStructuredErrors`](../../docs/core_catalog/bindings/document.lm2#L103497):**

  ```lm2
  document\schema\libxml2\xmlRelaxNGSetValidStructuredErrors(input_ctxt input_serror input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [relaxng.c:10683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Frelaxng.c&lang=ru#line-10683)

  Источник: [relaxng.c:10675](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/relaxng.c#L10675) · [relaxng.h:192](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/relaxng.h#L192)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_12b35e516be1e3bc).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: RELAX NG](https://ru.wikipedia.org/wiki/RELAX_NG) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlRelaxNGValidCtxtClearErrors`](../../docs/core_catalog/bindings/document.lm2#L104221)

  Очистить ошибки в context, что позволит восстановиться после ошибок во время проверки потоковой передачи и продолжить ее.

  **Форма вызова [`xmlRelaxNGValidCtxtClearErrors`](../../docs/core_catalog/bindings/document.lm2#L104221):**

  ```lm2
  document\schema\libxml2\xmlRelaxNGValidCtxtClearErrors(input_ctxt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [relaxng.c:8289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Frelaxng.c&lang=ru#line-8289)

  Источник: [relaxng.c:8281](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/relaxng.c#L8281) · [relaxng.h:221](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/relaxng.h#L221)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_e3edaf5347e60a1c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: RELAX NG](https://ru.wikipedia.org/wiki/RELAX_NG) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlRelaxNGValidateDoc`](../../docs/core_catalog/bindings/document.lm2#L103420)

  Проверьте дерево документов в memory.

  **Результат:** 0, если документ действителен, в противном случае положительный error code и -1 в случае внутренней ошибки или API.

  **Форма вызова [`xmlRelaxNGValidateDoc`](../../docs/core_catalog/bindings/document.lm2#L103420):**

  ```lm2
  document\schema\libxml2\xmlRelaxNGValidateDoc(input_ctxt input_doc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [relaxng.c:10728](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Frelaxng.c&lang=ru#line-10728)

  Источник: [relaxng.c:10719](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/relaxng.c#L10719) · [relaxng.h:199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/relaxng.h#L199)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_5c1598d3ec537bb3).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: RELAX NG](https://ru.wikipedia.org/wiki/RELAX_NG) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlRelaxNGValidateFullElement`](../../docs/core_catalog/bindings/document.lm2#L103434)

  **Форма вызова [`xmlRelaxNGValidateFullElement`](../../docs/core_catalog/bindings/document.lm2#L103434):**

  ```lm2
  document\schema\libxml2\xmlRelaxNGValidateFullElement(input_ctxt input_doc input_elem)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [relaxng.c:8255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Frelaxng.c&lang=ru#line-8255)

  Источник: [relaxng.h:217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/relaxng.h#L217)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_77f8c2fa70793cc7).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: RELAX NG](https://ru.wikipedia.org/wiki/RELAX_NG) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlRelaxNGValidatePopElement`](../../docs/core_catalog/bindings/document.lm2#L103441)

  **Форма вызова [`xmlRelaxNGValidatePopElement`](../../docs/core_catalog/bindings/document.lm2#L103441):**

  ```lm2
  document\schema\libxml2\xmlRelaxNGValidatePopElement(input_ctxt input_doc input_elem)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [relaxng.c:8216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Frelaxng.c&lang=ru#line-8216)

  Источник: [relaxng.h:213](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/relaxng.h#L213)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_76a54eab0badb0a7).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: RELAX NG](https://ru.wikipedia.org/wiki/RELAX_NG) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlRelaxNGValidatePushCData`](../../docs/core_catalog/bindings/document.lm2#L103405)

  **Форма вызова [`xmlRelaxNGValidatePushCData`](../../docs/core_catalog/bindings/document.lm2#L103405):**

  ```lm2
  document\schema\libxml2\xmlRelaxNGValidatePushCData(input_ctxt input_data input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [relaxng.c:8182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Frelaxng.c&lang=ru#line-8182)

  Источник: [relaxng.h:209](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/relaxng.h#L209)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_d525d6f1aa3a0b53).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: RELAX NG](https://ru.wikipedia.org/wiki/RELAX_NG) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlRelaxNGValidatePushElement`](../../docs/core_catalog/bindings/document.lm2#L103449)

  Интерфейсы для прогрессивной проверки, когда это возможно

  **Форма вызова [`xmlRelaxNGValidatePushElement`](../../docs/core_catalog/bindings/document.lm2#L103449):**

  ```lm2
  document\schema\libxml2\xmlRelaxNGValidatePushElement(input_ctxt input_doc input_elem)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [relaxng.c:8100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Frelaxng.c&lang=ru#line-8100)

  Источник: [relaxng.h:201](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/relaxng.h#L201) · [relaxng.h:205](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/relaxng.h#L205)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_b528cd322c4a4e45).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: RELAX NG](https://ru.wikipedia.org/wiki/RELAX_NG) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaCheckFacet`](../../docs/core_catalog/bindings/document.lm2#L103531)

  **Форма вызова [`xmlSchemaCheckFacet`](../../docs/core_catalog/bindings/document.lm2#L103531):**

  ```lm2
  document\schema\libxml2\xmlSchemaCheckFacet(input_facet input_typeDecl input_ctxt input_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlschemas.c:18233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=ru#line-18233)

  Источник: [xmlschemastypes.h:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemastypes.h#L73)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_1bded102475c3ca5).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML Schema (W3C)](https://ru.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaFreeFacet`](../../docs/core_catalog/bindings/document.lm2#L104263)

  Освободите structure фасета схемы.

  **Форма вызова [`xmlSchemaFreeFacet`](../../docs/core_catalog/bindings/document.lm2#L104263):**

  ```lm2
  document\schema\libxml2\xmlSchemaFreeFacet(input_facet)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlschemas.c:3883](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=ru#line-3883)

  Источник: [xmlschemas.c:3877](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemas.c#L3877) · [xmlschemastypes.h:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemastypes.h#L78)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_9349ed60fa48d5d3).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: XML Schema (W3C)](https://ru.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaFreeValidCtxt`](../../docs/core_catalog/bindings/document.lm2#L104450)

  Освободите ресурсы, связанные с context проверки схемы.

  **Форма вызова [`xmlSchemaFreeValidCtxt`](../../docs/core_catalog/bindings/document.lm2#L104450):**

  ```lm2
  document\schema\libxml2\xmlSchemaFreeValidCtxt(input_ctxt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlschemas.c:27214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=ru#line-27214)

  Источник: [xmlschemas.c:27208](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemas.c#L27208) · [xmlschemas.h:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemas.h#L203)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_7a144a26eb6b3e99).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: XML Schema (W3C)](https://ru.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaGetFacetValueAsULong`](../../docs/core_catalog/bindings/document.lm2#L104254)

  Извлечь значение фасета

  **Результат:** значение как длинный

  **Форма вызова [`xmlSchemaGetFacetValueAsULong`](../../docs/core_catalog/bindings/document.lm2#L104254):**

  ```lm2
  document\schema\libxml2\xmlSchemaGetFacetValueAsULong(input_facet)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlschemastypes.c:5226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=ru#line-5226)

  Источник: [xmlschemastypes.c:5219](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemastypes.c#L5219) · [xmlschemastypes.h:99](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemastypes.h#L99)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_0f6175201f62d378).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML Schema (W3C)](https://ru.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaGetValidErrors`](../../docs/core_catalog/bindings/document.lm2#L103917)

  Получите информацию об ошибках и предупреждениях callback

  **Результат:** -1 в случае ошибки и 0 в противном случае.

  **Форма вызова [`xmlSchemaGetValidErrors`](../../docs/core_catalog/bindings/document.lm2#L103917):**

  ```lm2
  document\schema\libxml2\xmlSchemaGetValidErrors(input_ctxt input_err input_warn input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlschemas.c:27365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=ru#line-27365)

  Источник: [xmlschemas.c:27355](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemas.c#L27355) · [xmlschemas.h:187](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemas.h#L187)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_dc4f26d91f52dad5).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML Schema (W3C)](https://ru.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaIsBuiltInTypeFacet`](../../docs/core_catalog/bindings/document.lm2#L103655)

  Оценивает, можно ли использовать конкретный аспект в сочетании с type.

  **Результат:** 1, если фасет можно использовать с данным встроенным type, 0 в противном случае и -1, если type не является встроенным.

  **Форма вызова [`xmlSchemaIsBuiltInTypeFacet`](../../docs/core_catalog/bindings/document.lm2#L103655):**

  ```lm2
  document\schema\libxml2\xmlSchemaIsBuiltInTypeFacet(input_type input_facetType)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlschemastypes.c:914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=ru#line-914)

  Источник: [xmlschemastypes.c:904](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemastypes.c#L904) · [xmlschemastypes.h:92](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemastypes.h#L92)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_c06183342f2ea1ea).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML Schema (W3C)](https://ru.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaIsValid`](../../docs/core_catalog/bindings/document.lm2#L104423)

  Проверьте, не была ли обнаружена какая-либо ошибка во время проверки.

  **Результат:** 1, если он действителен на данный момент, 0, если были обнаружены ошибки, и -1, если произошла внутренняя ошибка.

  **Форма вызова [`xmlSchemaIsValid`](../../docs/core_catalog/bindings/document.lm2#L104423):**

  ```lm2
  document\schema\libxml2\xmlSchemaIsValid(input_ctxt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlschemas.c:27303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=ru#line-27303)

  Источник: [xmlschemas.c:27295](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemas.c#L27295) · [xmlschemas.h:163](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemas.h#L163)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_9df9a38cb4896068).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML Schema (W3C)](https://ru.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaNewFacet`](../../docs/core_catalog/bindings/document.lm2#L104067)

  Выделите новую structure Facet.

  **Результат:** вновь выделенная structure или NULL в случае ошибки

  **Форма вызова [`xmlSchemaNewFacet`](../../docs/core_catalog/bindings/document.lm2#L104067):**

  ```lm2
  document\schema\libxml2\xmlSchemaNewFacet()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [xmlschemas.c:3292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=ru#line-3292)

  Источник: [xmlschemas.c:3286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemas.c#L3286) · [xmlschemastypes.h:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemastypes.h#L71)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_1ba562805f775f93).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: XML Schema (W3C)](https://ru.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaNewValidCtxt`](../../docs/core_catalog/bindings/document.lm2#L104233)

  Создайте context проверки схем XML на основе заданной схемы.

  **Результат:** context проверки или NULL в случае ошибки

  **Форма вызова [`xmlSchemaNewValidCtxt`](../../docs/core_catalog/bindings/document.lm2#L104233):**

  ```lm2
  document\schema\libxml2\xmlSchemaNewValidCtxt(input_schema)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlschemas.c:27040](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=ru#line-27040)

  Источник: [xmlschemas.c:27033](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemas.c#L27033) · [xmlschemas.h:201](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemas.h#L201)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_d995251ffeb6ac2a).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: XML Schema (W3C)](https://ru.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaSetValidErrors`](../../docs/core_catalog/bindings/document.lm2#L103933)

  Интерфейсы для проверки

  **Форма вызова [`xmlSchemaSetValidErrors`](../../docs/core_catalog/bindings/document.lm2#L103933):**

  ```lm2
  document\schema\libxml2\xmlSchemaSetValidErrors(input_ctxt input_err input_warn input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlschemas.c:27321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=ru#line-27321)

  Источник: [xmlschemas.c:27310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemas.c#L27310) · [xmlschemas.h:174](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemas.h#L174)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_6b3ec15c0619af36).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML Schema (W3C)](https://ru.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaSetValidOptions`](../../docs/core_catalog/bindings/document.lm2#L103830)

  Устанавливает параметры, которые будут использоваться во время проверки.

  **Результат:** 0 в случае успеха, -1 в случае ошибки API.

  **Форма вызова [`xmlSchemaSetValidOptions`](../../docs/core_catalog/bindings/document.lm2#L103830):**

  ```lm2
  document\schema\libxml2\xmlSchemaSetValidOptions(input_ctxt input_options)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlschemas.c:27390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=ru#line-27390)

  Источник: [xmlschemas.c:27381](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemas.c#L27381) · [xmlschemas.h:192](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemas.h#L192)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_de835c04075256ec).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML Schema (W3C)](https://ru.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaSetValidStructuredErrors`](../../docs/core_catalog/bindings/document.lm2#L103963)

  Установите callback структурированной ошибки

  **Форма вызова [`xmlSchemaSetValidStructuredErrors`](../../docs/core_catalog/bindings/document.lm2#L103963):**

  ```lm2
  document\schema\libxml2\xmlSchemaSetValidStructuredErrors(input_ctxt input_serror input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlschemas.c:27342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=ru#line-27342)

  Источник: [xmlschemas.c:27334](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemas.c#L27334) · [xmlschemas.h:183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemas.h#L183)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_af2705333e6995f5).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML Schema (W3C)](https://ru.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaValidCtxtGetOptions`](../../docs/core_catalog/bindings/document.lm2#L104430)

  Получите параметры context проверки.

  **Результат:** комбинацию опций или -1 в случае ошибки.

  **Форма вызова [`xmlSchemaValidCtxtGetOptions`](../../docs/core_catalog/bindings/document.lm2#L104430):**

  ```lm2
  document\schema\libxml2\xmlSchemaValidCtxtGetOptions(input_ctxt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlschemas.c:27419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=ru#line-27419)

  Источник: [xmlschemas.c:27412](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemas.c#L27412) · [xmlschemas.h:198](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemas.h#L198)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_0c52ac8aae74b80c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML Schema (W3C)](https://ru.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaValidateDoc`](../../docs/core_catalog/bindings/document.lm2#L103862)

  Проверьте дерево документов в memory.

  **Результат:** 0, если схема документа действительна, в противном случае положительный error code и -1 в случае внутренней ошибки или ошибки API.

  **Форма вызова [`xmlSchemaValidateDoc`](../../docs/core_catalog/bindings/document.lm2#L103862):**

  ```lm2
  document\schema\libxml2\xmlSchemaValidateDoc(input_ctxt input_instance)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlschemas.c:27743](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=ru#line-27743)

  Источник: [xmlschemas.c:27734](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemas.c#L27734) · [xmlschemas.h:205](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemas.h#L205)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_28b159207855ac3e).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML Schema (W3C)](https://ru.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaValidateFacet`](../../docs/core_catalog/bindings/document.lm2#L103721)

  Проверка значения по условию фасета

  **Результат:** 0, если элемент является допустимой схемой, в противном случае положительный error code и -1 в случае внутренней ошибки или ошибки API.

  **Форма вызова [`xmlSchemaValidateFacet`](../../docs/core_catalog/bindings/document.lm2#L103721):**

  ```lm2
  document\schema\libxml2\xmlSchemaValidateFacet(input_base input_facet input_value input_val)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlschemastypes.c:5698](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=ru#line-5698)

  Источник: [xmlschemastypes.c:5687](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemastypes.c#L5687) · [xmlschemastypes.h:57](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemastypes.h#L57)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_3860ec41826034c9).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML Schema (W3C)](https://ru.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaValidateFacetWhtsp`](../../docs/core_catalog/bindings/document.lm2#L103578)

  Проверьте значение по условию фасета. При этом учитывается нормализация значений в соответствии с указанными type пробелов. Обратите внимание, что `value` должно быть *нормализованным* значением, если фасет имеет type "pattern".

  **Результат:** 0, если элемент является допустимой схемой, в противном случае положительный error code и -1 в случае внутренней ошибки или ошибки API.

  **Форма вызова [`xmlSchemaValidateFacetWhtsp`](../../docs/core_catalog/bindings/document.lm2#L103578):**

  ```lm2
  document\schema\libxml2\xmlSchemaValidateFacetWhtsp(input_facet input_fws input_valType input_value input_val input_ws)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlschemastypes.c:5735](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=ru#line-5735)

  Источник: [xmlschemastypes.c:5719](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemastypes.c#L5719) · [xmlschemastypes.h:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemastypes.h#L62)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_3d717e92a1f8cc85).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML Schema (W3C)](https://ru.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaValidateFile`](../../docs/core_catalog/bindings/document.lm2#L103816)

  **Форма вызова [`xmlSchemaValidateFile`](../../docs/core_catalog/bindings/document.lm2#L103816):**

  ```lm2
  document\schema\libxml2\xmlSchemaValidateFile(input_ctxt input_filename input_options)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlschemas.c:28456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=ru#line-28456)

  Источник: [xmlschemas.h:217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemas.h#L217)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_f4355913e7b61446).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML Schema (W3C)](https://ru.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaValidateLengthFacet`](../../docs/core_catalog/bindings/document.lm2#L103742)

  Проверьте значение по фасету "length", "minLength"  и "maxLength"; устанавливает `length` в вычисленную длину `value`.

  **Результат:** 0, если значение допустимо, в противном случае положительный error code и -1 в случае внутренней ошибки или API.

  **Форма вызова [`xmlSchemaValidateLengthFacet`](../../docs/core_catalog/bindings/document.lm2#L103742):**

  ```lm2
  document\schema\libxml2\xmlSchemaValidateLengthFacet(input_type input_facet input_value input_val input_length)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlschemastypes.c:5415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=ru#line-5415)

  Источник: [xmlschemastypes.c:5402](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemastypes.c#L5402) · [xmlschemastypes.h:101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemastypes.h#L101)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_ced6a2a9ab31e0d2).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML Schema (W3C)](https://ru.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaValidateLengthFacetWhtsp`](../../docs/core_catalog/bindings/document.lm2#L103554)

  Проверьте значение по фасету "length", "minLength"  и "maxLength"; устанавливает `length` в вычисленную длину `value`.

  **Результат:** 0, если значение допустимо, в противном случае положительный error code и -1 в случае внутренней ошибки или API.

  **Форма вызова [`xmlSchemaValidateLengthFacetWhtsp`](../../docs/core_catalog/bindings/document.lm2#L103554):**

  ```lm2
  document\schema\libxml2\xmlSchemaValidateLengthFacetWhtsp(input_facet input_valType input_value input_val input_length input_ws)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlschemastypes.c:5442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=ru#line-5442)

  Источник: [xmlschemastypes.c:5428](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemastypes.c#L5428) · [xmlschemastypes.h:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemastypes.h#L107)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_12c65157a23a485c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML Schema (W3C)](https://ru.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaValidateListSimpleTypeFacet`](../../docs/core_catalog/bindings/document.lm2#L103515)

  Проверяет значение простого type списка по фасету.

  **Результат:** 0, если значение допустимо, в противном случае положительный номер error code и -1 в случае внутренней ошибки.

  **Форма вызова [`xmlSchemaValidateListSimpleTypeFacet`](../../docs/core_catalog/bindings/document.lm2#L103515):**

  ```lm2
  document\schema\libxml2\xmlSchemaValidateListSimpleTypeFacet(input_facet input_value input_actualLen input_expectedLen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlschemastypes.c:5248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=ru#line-5248)

  Источник: [xmlschemastypes.c:5237](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemastypes.c#L5237) · [xmlschemastypes.h:85](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemastypes.h#L85)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_bf7d71cc925f12ab).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML Schema (W3C)](https://ru.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaValidateOneElement`](../../docs/core_catalog/bindings/document.lm2#L103877)

  Подтвердите ветку дерева, начиная с заданного `elem`.

  **Результат:** 0, если элемент и его поддерево действительны, в противном случае положительный error code и -1 в случае внутренней ошибки или API.

  **Форма вызова [`xmlSchemaValidateOneElement`](../../docs/core_catalog/bindings/document.lm2#L103877):**

  ```lm2
  document\schema\libxml2\xmlSchemaValidateOneElement(input_ctxt input_elem)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlschemas.c:27720](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=ru#line-27720)

  Источник: [xmlschemas.c:27711](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemas.c#L27711) · [xmlschemas.h:208](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemas.h#L208)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_1e6f559d01b14ac5).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML Schema (W3C)](https://ru.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaValidatePredefinedType`](../../docs/core_catalog/bindings/document.lm2#L103672)

  Убедитесь, что значение соответствует лексическому пространству предопределенного type. если true, значение вычисляется и возвращается в формате `val`.

  **Результат:** 0, если это подтверждается, в противном случае положительный error code и -1 в случае внутренней ошибки или ошибки API.

  **Форма вызова [`xmlSchemaValidatePredefinedType`](../../docs/core_catalog/bindings/document.lm2#L103672):**

  ```lm2
  document\schema\libxml2\xmlSchemaValidatePredefinedType(input_type input_value input_val)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlschemastypes.c:3667](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=ru#line-3667)

  Источник: [xmlschemastypes.c:3656](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemastypes.c#L3656) · [xmlschemastypes.h:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemastypes.h#L48)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_7311ec70747b5ae2).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML Schema (W3C)](https://ru.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaValidateSetFilename`](../../docs/core_catalog/bindings/document.lm2#L103802)

  Обходной путь для предоставления информации об ошибках файлов, если это не предусмотрено текущими API.

  **Форма вызова [`xmlSchemaValidateSetFilename`](../../docs/core_catalog/bindings/document.lm2#L103802):**

  ```lm2
  document\schema\libxml2\xmlSchemaValidateSetFilename(input_vctxt input_filename)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlschemas.c:27073](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=ru#line-27073)

  Источник: [xmlschemas.c:27065](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemas.c#L27065) · [xmlschemas.h:195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemas.h#L195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_dc53c147eaa46319).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML Schema (W3C)](https://ru.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaValidateSetLocator`](../../docs/core_catalog/bindings/document.lm2#L103949)

  Позволяет установить function локатора для context проверки, которая будет использоваться для предоставления информации о файле и строке, поскольку они не предоставляются как часть потока проверки SAX. Установка `f` в NULL отключает локатор.

  **Форма вызова [`xmlSchemaValidateSetLocator`](../../docs/core_catalog/bindings/document.lm2#L103949):**

  ```lm2
  document\schema\libxml2\xmlSchemaValidateSetLocator(input_vctxt input_f input_ctxt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlschemas.c:28289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=ru#line-28289)

  Источник: [xmlschemas.c:28277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemas.c#L28277) · [xmlschemas.h:239](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemas.h#L239)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_9bba5825f91c8ade).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML Schema (W3C)](https://ru.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaValidateStream`](../../docs/core_catalog/bindings/document.lm2#L103899)

  Проверьте входные данные на основе потока событий SAX от анализатора и перенаправьте события в обработчик `sax` с предоставленным `user_data`. Обработчик, предоставленный пользователем `sax`, должен быть SAX2.

  **Результат:** 0, если схема документа действительна, в противном случае положительный error code и -1 в случае внутренней ошибки или ошибки API.

  **Форма вызова [`xmlSchemaValidateStream`](../../docs/core_catalog/bindings/document.lm2#L103899):**

  ```lm2
  document\schema\libxml2\xmlSchemaValidateStream(input_ctxt input_input input_enc input_sax input_user_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlschemas.c:28391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=ru#line-28391)

  Источник: [xmlschemas.c:28377](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemas.c#L28377) · [xmlschemas.h:211](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemas.h#L211)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_db71200f2c0e200e).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML Schema (W3C)](https://ru.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchematronFreeValidCtxt`](../../docs/core_catalog/bindings/document.lm2#L104504)

  Освободите ресурсы, связанные с context проверки схемы.

  **Форма вызова [`xmlSchematronFreeValidCtxt`](../../docs/core_catalog/bindings/document.lm2#L104504):**

  ```lm2
  document\schema\libxml2\xmlSchematronFreeValidCtxt(input_ctxt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [schematron.c:1743](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fschematron.c&lang=ru#line-1743)

  Источник: [schematron.c:1737](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/schematron.c#L1737) · [schematron.h:141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/schematron.h#L141)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_de287772d7e0b4df).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Schematron](https://ru.wikipedia.org/wiki/Schematron) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchematronNewValidCtxt`](../../docs/core_catalog/bindings/document.lm2#L104008)

  *** XMLPUBFUN void xmlSchematronSetValidErrors (xmlSchematronValidCtxt *ctxt, xmlSchematronValidityErrorFunc ошибка, xmlSchematronValidityWarningFunc предупреждение, void *ctx); XMLPUBFUN int xmlSchematronGetValidErrors (xmlSchematronValidCtxt *ctxt, xmlSchematronValidityErrorFunc *err, xmlSchematronValidityWarningFunc *предупреждать, void **ctx); варианты XMLPUBFUN int xmlSchematronSetValidOptions(xmlSchematronValidCtxt *ctxt, int); XMLPUBFUN int xmlSchematronValidCtxtGetOptions(xmlSchematronValidCtxt *ctxt); XMLPUBFUN int xmlSchematronValidateOneElement (xmlSchematronValidCtxt *ctxt, xmlNode *elem); *****

  **Результат:** context проверки или NULL в случае ошибки

  **Форма вызова [`xmlSchematronNewValidCtxt`](../../docs/core_catalog/bindings/document.lm2#L104008):**

  ```lm2
  document\schema\libxml2\xmlSchematronNewValidCtxt(input_schema input_options)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [schematron.c:1704](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fschematron.c&lang=ru#line-1704)

  Источник: [schematron.c:1696](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/schematron.c#L1696) · [schematron.h:116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/schematron.h#L116)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_5fc4cc2800fbb63c).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Schematron](https://ru.wikipedia.org/wiki/Schematron) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchematronSetValidStructuredErrors`](../../docs/core_catalog/bindings/document.lm2#L103991)

  Интерфейсы для проверки

  **Форма вызова [`xmlSchematronSetValidStructuredErrors`](../../docs/core_catalog/bindings/document.lm2#L103991):**

  ```lm2
  document\schema\libxml2\xmlSchematronSetValidStructuredErrors(input_ctxt input_serror input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [schematron.c:1685](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fschematron.c&lang=ru#line-1685)

  Источник: [schematron.c:1677](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/schematron.c#L1677) · [schematron.h:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/schematron.h#L108)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_01ec6a7ac55c6010).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Schematron](https://ru.wikipedia.org/wiki/Schematron) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchematronValidateDoc`](../../docs/core_catalog/bindings/document.lm2#L103977)

  Проверка instance дерева на соответствие схематрону

  **Результат:** 0 в случае успеха, -1 в случае внутренней ошибки и счетчик ошибок в противном случае.

  **Форма вызова [`xmlSchematronValidateDoc`](../../docs/core_catalog/bindings/document.lm2#L103977):**

  ```lm2
  document\schema\libxml2\xmlSchematronValidateDoc(input_ctxt input_instance)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [schematron.c:1921](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fschematron.c&lang=ru#line-1921)

  Источник: [schematron.c:1912](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/schematron.c#L1912) · [schematron.h:143](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/schematron.h#L143)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_783dcad9f34b268b).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Schematron](https://ru.wikipedia.org/wiki/Schematron) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

<a id="purpose-types"></a>
## Типы и ограничения

Типы XML Schema задают допустимое лексическое представление, диапазоны и ограничения значений. Преобразование, сравнение и обработка пробелов выполняются по правилам выбранного типа.

| Аргументы | Назначение и использование |
| --- | --- |
| `node`, `cur` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `val`, `type`, `value`, `x`, `y`, `name`, `ns`, `retValue` | Schema-значения и их правила пробелов либо имя типа с namespace. RetValue получает результат сравнения/преобразования. |

- [`document\schema\xmlRelaxNGCleanupTypes`](../../docs/core_catalog/bindings/document.lm2#L104034)

  Очистите библиотеку type схем по умолчанию, связанную с RelaxNG.

  **Форма вызова [`xmlRelaxNGCleanupTypes`](../../docs/core_catalog/bindings/document.lm2#L104034):**

  ```lm2
  document\schema\libxml2\xmlRelaxNGCleanupTypes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [relaxng.c:2768](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Frelaxng.c&lang=ru#line-2768)

  Источник: [relaxng.c:2758](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/relaxng.c#L2758) · [relaxng.h:122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/relaxng.h#L122)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_e750a8b94b8658b0).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: RELAX NG](https://ru.wikipedia.org/wiki/RELAX_NG) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlRelaxNGInitTypes`](../../docs/core_catalog/bindings/document.lm2#L104050)

  Инициализируйте библиотеки type по умолчанию.

  **Результат:** 0 в случае успеха и -1 в случае ошибки.

  **Форма вызова [`xmlRelaxNGInitTypes`](../../docs/core_catalog/bindings/document.lm2#L104050):**

  ```lm2
  document\schema\libxml2\xmlRelaxNGInitTypes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [relaxng.c:2726](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Frelaxng.c&lang=ru#line-2726)

  Источник: [relaxng.c:2720](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/relaxng.c#L2720) · [relaxng.h:119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/relaxng.h#L119)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_c266593ee88a69c7).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: RELAX NG](https://ru.wikipedia.org/wiki/RELAX_NG) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaCleanupTypes`](../../docs/core_catalog/bindings/document.lm2#L104040)

  Очистите библиотеку type схем XML по умолчанию.

  **Форма вызова [`xmlSchemaCleanupTypes`](../../docs/core_catalog/bindings/document.lm2#L104040):**

  ```lm2
  document\schema\libxml2\xmlSchemaCleanupTypes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [xmlschemastypes.c:895](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=ru#line-895)

  Источник: [xmlschemastypes.c:885](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemastypes.c#L885) · [xmlschemastypes.h:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemastypes.h#L43)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_0a203e8a1fb13b25).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML Schema (W3C)](https://ru.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaCollapseString`](../../docs/core_catalog/bindings/document.lm2#L104118)

  Удаляет и нормализует пробелы в string

  **Результат:** новую string или NULL, если никаких изменений не требуется.

  **Форма вызова [`xmlSchemaCollapseString`](../../docs/core_catalog/bindings/document.lm2#L104118):**

  ```lm2
  document\schema\libxml2\xmlSchemaCollapseString(input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlschemastypes.c:2242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=ru#line-2242)

  Источник: [xmlschemastypes.c:2235](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemastypes.c#L2235) · [xmlschemastypes.h:95](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemastypes.h#L95)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_94172934eebdea9a).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML Schema (W3C)](https://ru.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaCompareValues`](../../docs/core_catalog/bindings/document.lm2#L104411)

  Сравните значения 2

  **Результат:** -1, если x < y, 0, если x == y, 1, если x > y, 2, если x <> y, и -2 в случае ошибки.

  **Форма вызова [`xmlSchemaCompareValues`](../../docs/core_catalog/bindings/document.lm2#L104411):**

  ```lm2
  document\schema\libxml2\xmlSchemaCompareValues(input_x input_y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlschemastypes.c:5102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=ru#line-5102)

  Источник: [xmlschemastypes.c:5093](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemastypes.c#L5093) · [xmlschemastypes.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemastypes.h#L80)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_5e219db7e407ef5e).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML Schema (W3C)](https://ru.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaCompareValuesWhtsp`](../../docs/core_catalog/bindings/document.lm2#L103790)

  Сравните значения 2

  **Результат:** -1, если x < y, 0, если x == y, 1, если x > y, 2, если x <> y, и -2 в случае ошибки.

  **Форма вызова [`xmlSchemaCompareValuesWhtsp`](../../docs/core_catalog/bindings/document.lm2#L103790):**

  ```lm2
  document\schema\libxml2\xmlSchemaCompareValuesWhtsp(input_x input_xws input_y input_yws)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlschemastypes.c:5136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=ru#line-5136)

  Источник: [xmlschemastypes.c:5125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemastypes.c#L5125) · [xmlschemastypes.h:144](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemastypes.h#L144)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_d673e545b104bd0e).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML Schema (W3C)](https://ru.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaCopyValue`](../../docs/core_catalog/bindings/document.lm2#L104356)

  Копирует предварительно вычисленное значение. Это дублирует любую string внутри.

  **Результат:** копия или NULL, если копия для datatype не реализована.

  **Форма вызова [`xmlSchemaCopyValue`](../../docs/core_catalog/bindings/document.lm2#L104356):**

  ```lm2
  document\schema\libxml2\xmlSchemaCopyValue(input_val)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlschemastypes.c:3820](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=ru#line-3820)

  Источник: [xmlschemastypes.c:3813](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemastypes.c#L3813) · [xmlschemastypes.h:149](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemastypes.h#L149)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_e1c53c7b44a373b1).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML Schema (W3C)](https://ru.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaFreeType`](../../docs/core_catalog/bindings/document.lm2#L104320)

  Освободите structure type схемы.

  **Форма вызова [`xmlSchemaFreeType`](../../docs/core_catalog/bindings/document.lm2#L104320):**

  ```lm2
  document\schema\libxml2\xmlSchemaFreeType(input_type)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlschemas.c:3902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=ru#line-3902)

  Источник: [xmlschemas.c:3896](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemas.c#L3896) · [schemasInternals.h:797](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/schemasInternals.h#L797)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_43b21c758f6fd9c6).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: XML Schema (W3C)](https://ru.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaFreeValue`](../../docs/core_catalog/bindings/document.lm2#L104387)

  Очистите библиотеку type схем XML по умолчанию.

  **Форма вызова [`xmlSchemaFreeValue`](../../docs/core_catalog/bindings/document.lm2#L104387):**

  ```lm2
  document\schema\libxml2\xmlSchemaFreeValue(input_val)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlschemastypes.c:1252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=ru#line-1252)

  Источник: [xmlschemastypes.c:1246](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemastypes.c#L1246) · [xmlschemastypes.h:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemastypes.h#L69)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_aa0dca43c14f4556).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: XML Schema (W3C)](https://ru.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaGetBuiltInListSimpleTypeItemType`](../../docs/core_catalog/bindings/document.lm2#L104311)

  function поиска

  **Результат:** type элемента `type`, определенный встроенной иерархией datatype XML Часть схемы 2: datatype, или NULL в случае ошибки.

  **Форма вызова [`xmlSchemaGetBuiltInListSimpleTypeItemType`](../../docs/core_catalog/bindings/document.lm2#L104311):**

  ```lm2
  document\schema\libxml2\xmlSchemaGetBuiltInListSimpleTypeItemType(input_type)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlschemastypes.c:1340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=ru#line-1340)

  Источник: [xmlschemastypes.c:1332](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemastypes.c#L1332) · [xmlschemastypes.h:83](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemastypes.h#L83)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_27bb69b2e78c545f).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML Schema (W3C)](https://ru.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaGetBuiltInType`](../../docs/core_catalog/bindings/document.lm2#L104716)

  Предоставляет структуру type для встроенного type по его идентификатору type.

  **Результат:** type, если он найден, в противном случае NULL.

  **Форма вызова [`xmlSchemaGetBuiltInType`](../../docs/core_catalog/bindings/document.lm2#L104716):**

  ```lm2
  document\schema\libxml2\xmlSchemaGetBuiltInType(input_type)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlschemastypes.c:990](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=ru#line-990)

  Источник: [xmlschemastypes.c:982](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemastypes.c#L982) · [xmlschemastypes.h:90](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemastypes.h#L90)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_89e01b4a04e47617).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML Schema (W3C)](https://ru.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaGetCanonValue`](../../docs/core_catalog/bindings/document.lm2#L103756)

  Получите каноническое лексическое представление значения. Вызывающий должен передать FREE возвращенный retValue.

  **Результат:** 0, если значение можно построить, 1, если type значения еще не поддерживается, и -1 в случае ошибок API.

  **Форма вызова [`xmlSchemaGetCanonValue`](../../docs/core_catalog/bindings/document.lm2#L103756):**

  ```lm2
  document\schema\libxml2\xmlSchemaGetCanonValue(input_val input_retValue)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlschemastypes.c:5764](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=ru#line-5764)

  Источник: [xmlschemastypes.c:5746](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemastypes.c#L5746) · [xmlschemastypes.h:119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemastypes.h#L119)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_802cdda1c3bd3edf).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML Schema (W3C)](https://ru.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaGetCanonValueWhtsp`](../../docs/core_catalog/bindings/document.lm2#L103772)

  Получите каноническое представление значения. Вызывающая сторона должна освободить возвращенный `retValue`.

  **Результат:** 0, если значение можно построить, 1, если type значения еще не поддерживается, и -1 в случае ошибок API.

  **Форма вызова [`xmlSchemaGetCanonValueWhtsp`](../../docs/core_catalog/bindings/document.lm2#L103772):**

  ```lm2
  document\schema\libxml2\xmlSchemaGetCanonValueWhtsp(input_val input_retValue input_ws)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlschemastypes.c:6094](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=ru#line-6094)

  Источник: [xmlschemastypes.c:6083](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemastypes.c#L6083) · [xmlschemastypes.h:122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemastypes.h#L122)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_ff272741ab669c63).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML Schema (W3C)](https://ru.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaGetPredefinedType`](../../docs/core_catalog/bindings/document.lm2#L104081)

  Найдите type в библиотеке type схем XML по умолчанию.

  **Результат:** type, если найден, NULL в противном случае

  **Форма вызова [`xmlSchemaGetPredefinedType`](../../docs/core_catalog/bindings/document.lm2#L104081):**

  ```lm2
  document\schema\libxml2\xmlSchemaGetPredefinedType(input_name input_ns)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlschemastypes.c:1324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=ru#line-1324)

  Источник: [xmlschemastypes.c:1316](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemastypes.c#L1316) · [xmlschemastypes.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemastypes.h#L45)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_1cde81a926e1f17c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML Schema (W3C)](https://ru.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaGetValType`](../../docs/core_catalog/bindings/document.lm2#L104398)

  Аксессор для type значения

  **Результат:** xmlSchemaValType значения

  **Форма вызова [`xmlSchemaGetValType`](../../docs/core_catalog/bindings/document.lm2#L104398):**

  ```lm2
  document\schema\libxml2\xmlSchemaGetValType(input_val)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlschemastypes.c:6141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=ru#line-6141)

  Источник: [xmlschemastypes.c:6134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemastypes.c#L6134) · [xmlschemastypes.h:151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemastypes.h#L151)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_0dc64a40ccf0a28b).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML Schema (W3C)](https://ru.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaInitTypes`](../../docs/core_catalog/bindings/document.lm2#L104057)

  Инициализируйте библиотеку type схем XML по умолчанию.

  **Результат:** 0 в случае успеха, -1 в случае ошибки.

  **Форма вызова [`xmlSchemaInitTypes`](../../docs/core_catalog/bindings/document.lm2#L104057):**

  ```lm2
  document\schema\libxml2\xmlSchemaInitTypes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [xmlschemastypes.c:538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=ru#line-538)

  Источник: [xmlschemastypes.c:532](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemastypes.c#L532) · [xmlschemastypes.h:40](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemastypes.h#L40)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_437635a7a039b9d4).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML Schema (W3C)](https://ru.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaNewNOTATIONValue`](../../docs/core_catalog/bindings/document.lm2#L104094)

  Выделите новое значение NOTATION. Указанные значения потребляются и освобождаются вместе со структурой.

  **Результат:** pointer на новое значение или NULL в случае ошибки

  **Форма вызова [`xmlSchemaNewNOTATIONValue`](../../docs/core_catalog/bindings/document.lm2#L104094):**

  ```lm2
  document\schema\libxml2\xmlSchemaNewNOTATIONValue(input_name input_ns)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlschemastypes.c:1208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=ru#line-1208)

  Источник: [xmlschemastypes.c:1199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemastypes.c#L1199) · [xmlschemastypes.h:138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemastypes.h#L138)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_309a8e8807960219).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: XML Schema (W3C)](https://ru.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaNewQNameValue`](../../docs/core_catalog/bindings/document.lm2#L104107)

  Выделите новое значение QName. Указанные значения потребляются и освобождаются вместе со структурой.

  **Результат:** pointer на новое значение или NULL в случае ошибки.

  **Форма вызова [`xmlSchemaNewQNameValue`](../../docs/core_catalog/bindings/document.lm2#L104107):**

  ```lm2
  document\schema\libxml2\xmlSchemaNewQNameValue(input_namespaceName input_localName)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlschemastypes.c:1232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=ru#line-1232)

  Источник: [xmlschemastypes.c:1223](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemastypes.c#L1223) · [xmlschemastypes.h:141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemastypes.h#L141)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_4da6715fa6b2620e).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: XML Schema (W3C)](https://ru.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaNewStringValue`](../../docs/core_catalog/bindings/document.lm2#L104024)

  Выделите новое значение простого type. type может быть XML_SCHEMAS_STRING. предупреждение: это предназначено для расширения для других строковых type. Нам это нужно и для anySimpleType. Данное значение потребляется и освобождается вместе со структурой.

  **Результат:** pointer на новое значение или NULL в случае ошибки

  **Форма вызова [`xmlSchemaNewStringValue`](../../docs/core_catalog/bindings/document.lm2#L104024):**

  ```lm2
  document\schema\libxml2\xmlSchemaNewStringValue(input_type input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlschemastypes.c:1182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=ru#line-1182)

  Источник: [xmlschemastypes.c:1170](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemastypes.c#L1170) · [xmlschemastypes.h:135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemastypes.h#L135)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_3b46f3027f6f5d6b).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: XML Schema (W3C)](https://ru.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaValPredefTypeNode`](../../docs/core_catalog/bindings/document.lm2#L103691)

  Убедитесь, что значение соответствует лексическому пространству предопределенного type. если true, значение вычисляется и возвращается в формате `val`.

  **Результат:** 0, если это подтверждается, в противном случае положительный error code и -1 в случае внутренней ошибки или ошибки API.

  **Форма вызова [`xmlSchemaValPredefTypeNode`](../../docs/core_catalog/bindings/document.lm2#L103691):**

  ```lm2
  document\schema\libxml2\xmlSchemaValPredefTypeNode(input_type input_value input_val input_node)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlschemastypes.c:3631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=ru#line-3631)

  Источник: [xmlschemastypes.c:3619](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemastypes.c#L3619) · [xmlschemastypes.h:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemastypes.h#L52)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_d96f6490962e840d).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML Schema (W3C)](https://ru.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaValPredefTypeNodeNoNorm`](../../docs/core_catalog/bindings/document.lm2#L103702)

  Убедитесь, что значение соответствует лексическому пространству предопределенного type. если true, значение вычисляется и возвращается в формате `val`. Этот метод применяет любую нормализацию к значению.

  **Результат:** 0, если это подтверждается, в противном случае положительный error code и -1 в случае внутренней ошибки или ошибки API.

  **Форма вызова [`xmlSchemaValPredefTypeNodeNoNorm`](../../docs/core_catalog/bindings/document.lm2#L103702):**

  ```lm2
  document\schema\libxml2\xmlSchemaValPredefTypeNodeNoNorm(input_type input_value input_val input_node)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlschemastypes.c:3650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=ru#line-3650)

  Источник: [xmlschemastypes.c:3637](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemastypes.c#L3637) · [xmlschemastypes.h:114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemastypes.h#L114)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_a36051951b074956).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML Schema (W3C)](https://ru.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaValueAppend`](../../docs/core_catalog/bindings/document.lm2#L104345)

  Добавляет следующий одноуровневый элемент к списку вычисленных значений.

  **Результат:** 0 в случае успеха и -1 в случае ошибок API.

  **Форма вызова [`xmlSchemaValueAppend`](../../docs/core_catalog/bindings/document.lm2#L104345):**

  ```lm2
  document\schema\libxml2\xmlSchemaValueAppend(input_prev input_cur)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlschemastypes.c:1101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=ru#line-1101)

  Источник: [xmlschemastypes.c:1093](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemastypes.c#L1093) · [xmlschemastypes.h:126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemastypes.h#L126)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_6ec01718d2d8d342).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML Schema (W3C)](https://ru.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaValueGetAsBoolean`](../../docs/core_catalog/bindings/document.lm2#L104367)

  Аксессор для boolean значения вычисленного значения.

  **Результат:** 1, если истинно, и 0, если ложно или в случае ошибки. Хм.

  **Форма вызова [`xmlSchemaValueGetAsBoolean`](../../docs/core_catalog/bindings/document.lm2#L104367):**

  ```lm2
  document\schema\libxml2\xmlSchemaValueGetAsBoolean(input_val)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlschemastypes.c:1163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=ru#line-1163)

  Источник: [xmlschemastypes.c:1156](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemastypes.c#L1156) · [xmlschemastypes.h:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemastypes.h#L133)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_7db9c68f3ed1dd20).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML Schema (W3C)](https://ru.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaValueGetAsString`](../../docs/core_catalog/bindings/document.lm2#L104378)

  Аксессор для строкового значения вычисленного значения.

  **Результат:** строковое значение или NULL, если его не было, или при ошибках API.

  **Форма вызова [`xmlSchemaValueGetAsString`](../../docs/core_catalog/bindings/document.lm2#L104378):**

  ```lm2
  document\schema\libxml2\xmlSchemaValueGetAsString(input_val)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlschemastypes.c:1132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=ru#line-1132)

  Источник: [xmlschemastypes.c:1124](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemastypes.c#L1124) · [xmlschemastypes.h:131](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemastypes.h#L131)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_000b46813ed28197).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML Schema (W3C)](https://ru.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaValueGetNext`](../../docs/core_catalog/bindings/document.lm2#L104332)

  Аксессор для следующего одноуровневого элемента списка вычисляемых значений.

  **Результат:** следующее значение или NULL, если его не было, или по API ошибки.

  **Форма вызова [`xmlSchemaValueGetNext`](../../docs/core_catalog/bindings/document.lm2#L104332):**

  ```lm2
  document\schema\libxml2\xmlSchemaValueGetNext(input_cur)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlschemastypes.c:1117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=ru#line-1117)

  Источник: [xmlschemastypes.c:1109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemastypes.c#L1109) · [xmlschemastypes.h:129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemastypes.h#L129)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_b9c7d1e63cbd146f).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML Schema (W3C)](https://ru.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaWhiteSpaceReplace`](../../docs/core_catalog/bindings/document.lm2#L104125)

  Заменяет 0xd, 0x9 и 0xa пробелом.

  **Результат:** новую string или NULL, если никаких изменений не требуется.

  **Форма вызова [`xmlSchemaWhiteSpaceReplace`](../../docs/core_catalog/bindings/document.lm2#L104125):**

  ```lm2
  document\schema\libxml2\xmlSchemaWhiteSpaceReplace(input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlschemastypes.c:2209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=ru#line-2209)

  Источник: [xmlschemastypes.c:2202](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemastypes.c#L2202) · [xmlschemastypes.h:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemastypes.h#L97)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_e7ce3a895c457988).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML Schema (W3C)](https://ru.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

<a id="purpose-resources"></a>
## Контексты и диагностика

Схема и контексты проверки имеют собственные операции освобождения. Загрузчик ресурсов находит внешние части схемы; SAX-подключение связывает проверку с потоком событий парсера.

| Аргументы | Назначение и использование |
| --- | --- |
| `schema`, `ctxt`, `vctxt` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `sax`, `user_data` | SAX и I/O-обработчики с пользовательским состоянием. Err/warn/serror получают диагностику; ioread/ioclose обслуживают открытый источник. |
| `output`, `loader`, `sax`, `user_data`, `plug`, `data`, `wildcard` | Поток диагностического вывода, загрузчик внешних ресурсов или SAX plug с пользовательским состоянием; wildcard — объект ограничения имён схемы. |

- [`document\schema\xmlRelaxNGDump`](../../docs/core_catalog/bindings/document.lm2#L103310)

  Выгрузить structure RelaxNG обратно.

  **Форма вызова [`xmlRelaxNGDump`](../../docs/core_catalog/bindings/document.lm2#L103310):**

  ```lm2
  document\schema\libxml2\xmlRelaxNGDump(input_output input_schema)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [relaxng.c:7703](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Frelaxng.c&lang=ru#line-7703)

  Источник: [relaxng.c:7696](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/relaxng.c#L7696) · [relaxng.h:170](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/relaxng.h#L170)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_985e1eebc65abd8e).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: RELAX NG](https://ru.wikipedia.org/wiki/RELAX_NG) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlRelaxNGDumpTree`](../../docs/core_catalog/bindings/document.lm2#L103317)

  Дамп преобразованного дерева RelaxNG.

  **Форма вызова [`xmlRelaxNGDumpTree`](../../docs/core_catalog/bindings/document.lm2#L103317):**

  ```lm2
  document\schema\libxml2\xmlRelaxNGDumpTree(input_output input_schema)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [relaxng.c:7735](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Frelaxng.c&lang=ru#line-7735)

  Источник: [relaxng.c:7728](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/relaxng.c#L7728) · [relaxng.h:175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/relaxng.h#L175)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_0103a760fd24d36a).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: RELAX NG](https://ru.wikipedia.org/wiki/RELAX_NG) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlRelaxNGFree`](../../docs/core_catalog/bindings/document.lm2#L104183)

  Освободите structure RelaxNG.

  **Форма вызова [`xmlRelaxNGFree`](../../docs/core_catalog/bindings/document.lm2#L104183):**

  ```lm2
  document\schema\libxml2\xmlRelaxNGFree(input_schema)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [relaxng.c:751](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Frelaxng.c&lang=ru#line-751)

  Источник: [relaxng.c:745](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/relaxng.c#L745) · [relaxng.h:167](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/relaxng.h#L167)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_c54e1fb7dade3ff3).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: RELAX NG](https://ru.wikipedia.org/wiki/RELAX_NG) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlRelaxNGSetResourceLoader`](../../docs/core_catalog/bindings/document.lm2#L103377)

  Установите callback, используемую для загрузки внешних ресурсов.

  **Форма вызова [`xmlRelaxNGSetResourceLoader`](../../docs/core_catalog/bindings/document.lm2#L103377):**

  ```lm2
  document\schema\libxml2\xmlRelaxNGSetResourceLoader(input_ctxt input_loader input_vctxt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [relaxng.c:7506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Frelaxng.c&lang=ru#line-7506)

  Источник: [relaxng.c:7498](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/relaxng.c#L7498) · [relaxng.h:161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/relaxng.h#L161)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_141937968467cf93).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: RELAX NG](https://ru.wikipedia.org/wiki/RELAX_NG) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaDump`](../../docs/core_catalog/bindings/document.lm2#L103329)

  Дамп structure схемы.

  **Форма вызова [`xmlSchemaDump`](../../docs/core_catalog/bindings/document.lm2#L103329):**

  ```lm2
  document\schema\libxml2\xmlSchemaDump(input_output input_schema)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlschemas.c:4437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=ru#line-4437)

  Источник: [xmlschemas.c:4430](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemas.c#L4430) · [xmlschemas.h:171](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemas.h#L171)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_12d9b63627f4c62a).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML Schema (W3C)](https://ru.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaFree`](../../docs/core_catalog/bindings/document.lm2#L104242)

  Освободите structure схемы.

  **Форма вызова [`xmlSchemaFree`](../../docs/core_catalog/bindings/document.lm2#L104242):**

  ```lm2
  document\schema\libxml2\xmlSchemaFree(input_schema)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlschemas.c:4043](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=ru#line-4043)

  Источник: [xmlschemas.c:4037](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemas.c#L4037) · [xmlschemas.h:168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemas.h#L168)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_3d03f0a384df2353).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: XML Schema (W3C)](https://ru.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaFreeWildcard`](../../docs/core_catalog/bindings/document.lm2#L104460)

  Освобождает structure подстановочных знаков.

  **Форма вызова [`xmlSchemaFreeWildcard`](../../docs/core_catalog/bindings/document.lm2#L104460):**

  ```lm2
  document\schema\libxml2\xmlSchemaFreeWildcard(input_wildcard)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlschemas.c:3751](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=ru#line-3751)

  Источник: [xmlschemas.c:3745](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemas.c#L3745) · [schemasInternals.h:798](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/schemasInternals.h#L798)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_fa1d585976e79765).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: XML Schema (W3C)](https://ru.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaSAXPlug`](../../docs/core_catalog/bindings/document.lm2#L103847)

  Подключите уровень проверки на основе SAX к потоку событий синтаксического анализа SAX. Исходные данные `saxptr` и `dataptr` заменяются новыми pointer, но вызовы исходных данных сохранятся.

  **Результат:** pointer на structure данных, необходимую для отключения уровня проверки, или NULL в случае ошибок.

  **Форма вызова [`xmlSchemaSAXPlug`](../../docs/core_catalog/bindings/document.lm2#L103847):**

  ```lm2
  document\schema\libxml2\xmlSchemaSAXPlug(input_ctxt input_sax input_user_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlschemas.c:28114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=ru#line-28114)

  Источник: [xmlschemas.c:28102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemas.c#L28102) · [xmlschemas.h:231](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemas.h#L231)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_faf3c475d9daec57).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML Schema (W3C)](https://ru.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaSAXUnplug`](../../docs/core_catalog/bindings/document.lm2#L104298)

  Отключите уровень проверки на основе SAX в потоке событий синтаксического анализа SAX. Исходные pointer, использованные при вызове, восстанавливаются.

  **Результат:** 0 в случае успеха и -1 в случае неудачи.

  **Форма вызова [`xmlSchemaSAXUnplug`](../../docs/core_catalog/bindings/document.lm2#L104298):**

  ```lm2
  document\schema\libxml2\xmlSchemaSAXUnplug(input_plug)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlschemas.c:28254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=ru#line-28254)

  Источник: [xmlschemas.c:28246](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemas.c#L28246) · [xmlschemas.h:235](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemas.h#L235)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_2f8220b82ed3aae4).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML Schema (W3C)](https://ru.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaSetResourceLoader`](../../docs/core_catalog/bindings/document.lm2#L103610)

  Зарегистрируйте callback, которая будет вызываться для загрузки документов или внешних объектов.

  **Форма вызова [`xmlSchemaSetResourceLoader`](../../docs/core_catalog/bindings/document.lm2#L103610):**

  ```lm2
  document\schema\libxml2\xmlSchemaSetResourceLoader(input_ctxt input_loader input_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlschemas.c:21058](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=ru#line-21058)

  Источник: [xmlschemas.c:21048](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemas.c#L21048) · [xmlschemas.h:159](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemas.h#L159)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_52d231474efe2021).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML Schema (W3C)](https://ru.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchematronFree`](../../docs/core_catalog/bindings/document.lm2#L104470)

  Освободите structure Schematron.

  **Форма вызова [`xmlSchematronFree`](../../docs/core_catalog/bindings/document.lm2#L104470):**

  ```lm2
  document\schema\libxml2\xmlSchematronFree(input_schema)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [schematron.c:609](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fschematron.c&lang=ru#line-609)

  Источник: [schematron.c:603](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/schematron.c#L603) · [schematron.h:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/schematron.h#L107)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_9f58a1ff38960f93).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Schematron](https://ru.wikipedia.org/wiki/Schematron) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

[Все группы операторов](../operators.ru.md)
