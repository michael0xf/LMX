# Схемы данных

Схемы данных — библиотека libxml2.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\schema`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| libxml2 | [Справка](../../docs/core_catalog/bindings/scientific_formats_libxml2.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L100858) | Разбор, создание и изменение XML, поиск XPath и проверка документов. |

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

- [`document\schema\xmlRelaxNGFreeParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L101850)

  Освободите ресурсы, связанные с context синтаксического анализатора схемы.

  **Форма вызова [`xmlRelaxNGFreeParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L101850):**

  ```lm2
  document\schema\libxml2\xmlRelaxNGFreeParserCtxt(input_ctxt)
  ```

  **Реализация C:** [relaxng.c:6640](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Frelaxng.c&lang=ru#line-6640)

  Источник: [relaxng.c:6634](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Frelaxng.c&lang=ru#line-6634) · [relaxng.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Frelaxng.h&lang=ru#line-144) · [Адаптер LMX: document.lm2:101845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101845)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_edd43ea7ef1285a4).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: RELAX NG](https://ru.wikipedia.org/wiki/RELAX_NG) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlRelaxNGGetParserErrors`](../../docs/core_catalog/bindings/document.lm2#L100990)

  Получите информацию callback, используемую для обработки ошибок в context проверки.

  **Результат:** -1 в случае сбоя, 0 в противном случае.

  **Форма вызова [`xmlRelaxNGGetParserErrors`](../../docs/core_catalog/bindings/document.lm2#L100990):**

  ```lm2
  document\schema\libxml2\xmlRelaxNGGetParserErrors(input_ctxt input_err input_warn input_ctx)
  ```

  **Реализация C:** [relaxng.c:7463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Frelaxng.c&lang=ru#line-7463)

  Источник: [relaxng.c:7453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Frelaxng.c&lang=ru#line-7453) · [relaxng.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Frelaxng.h&lang=ru#line-151) · [Адаптер LMX: document.lm2:100977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100977)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_8db008324cb2a3c0).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: RELAX NG](https://ru.wikipedia.org/wiki/RELAX_NG) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlRelaxNGNewDocParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L101783)

  Создайте context анализатора XML RelaxNGs для этого документа. Примечание. Поскольку процесс компиляции схемы RelaxNG изменяет документ, parameter `doc` дублируется внутри.

  **Результат:** context parser или NULL в случае ошибки

  **Форма вызова [`xmlRelaxNGNewDocParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L101783):**

  ```lm2
  document\schema\libxml2\xmlRelaxNGNewDocParserCtxt(input_doc)
  ```

  **Реализация C:** [relaxng.c:6609](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Frelaxng.c&lang=ru#line-6609)

  Источник: [relaxng.c:6600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Frelaxng.c&lang=ru#line-6600) · [relaxng.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Frelaxng.h&lang=ru#line-133) · [Адаптер LMX: document.lm2:101775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101775)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_0551e56f3ba54824).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: RELAX NG](https://ru.wikipedia.org/wiki/RELAX_NG) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlRelaxNGNewMemParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L100915)

  Создайте context анализа XML RelaxNGs для того buffer memory, который, как ожидается, будет содержать файл XML RelaxNGs.

  **Результат:** context parser или NULL в случае ошибки

  **Форма вызова [`xmlRelaxNGNewMemParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L100915):**

  ```lm2
  document\schema\libxml2\xmlRelaxNGNewMemParserCtxt(input_buffer input_size)
  ```

  **Реализация C:** [relaxng.c:6581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Frelaxng.c&lang=ru#line-6581)

  Источник: [relaxng.c:6572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Frelaxng.c&lang=ru#line-6572) · [relaxng.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Frelaxng.h&lang=ru#line-130) · [Адаптер LMX: document.lm2:100906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100906)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_f6645ef65b26f497).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: RELAX NG](https://ru.wikipedia.org/wiki/RELAX_NG) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlRelaxNGNewParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L100879)

  Интерфейсы для парсинга.

  **Результат:** context parser или NULL в случае ошибки

  **Форма вызова [`xmlRelaxNGNewParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L100879):**

  ```lm2
  document\schema\libxml2\xmlRelaxNGNewParserCtxt(input_URL)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Создайте context анализа XML RelaxNGs для этого файла/ресурса, который, как ожидается, будет содержать файл XML RelaxNGs.

  </details>

  **Реализация C:** [relaxng.c:6554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Frelaxng.c&lang=ru#line-6554)

  Источник: [relaxng.c:6546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Frelaxng.c&lang=ru#line-6546) · [relaxng.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Frelaxng.h&lang=ru#line-124) · [Адаптер LMX: document.lm2:100872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100872)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_21c9de437ebed88d).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: RELAX NG](https://ru.wikipedia.org/wiki/RELAX_NG) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlRelaxNGParse`](../../docs/core_catalog/bindings/document.lm2#L101841)

  проанализировать ресурс определения схемы и построить внутреннюю structure схемы XML, которую можно использовать для проверки instance.

  **Результат:** внутренняя structure XML RelaxNG, построенная из ресурса или NULL в случае ошибки

  **Форма вызова [`xmlRelaxNGParse`](../../docs/core_catalog/bindings/document.lm2#L101841):**

  ```lm2
  document\schema\libxml2\xmlRelaxNGParse(input_ctxt)
  ```

  **Реализация C:** [relaxng.c:7282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Frelaxng.c&lang=ru#line-7282)

  Источник: [relaxng.c:7273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Frelaxng.c&lang=ru#line-7273) · [relaxng.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Frelaxng.h&lang=ru#line-165) · [Адаптер LMX: document.lm2:101833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101833)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_47138d3e34286d41).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: RELAX NG](https://ru.wikipedia.org/wiki/RELAX_NG) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlRelaxNGSetParserErrors`](../../docs/core_catalog/bindings/document.lm2#L101006)

  Установите callback, используемые для обработки ошибок для context проверки.

  **Форма вызова [`xmlRelaxNGSetParserErrors`](../../docs/core_catalog/bindings/document.lm2#L101006):**

  ```lm2
  document\schema\libxml2\xmlRelaxNGSetParserErrors(input_ctxt input_err input_warn input_ctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарел: используйте #xmlRelaxNGSetParserStructuredErrors.

  </details>

  **Реализация C:** [relaxng.c:7441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Frelaxng.c&lang=ru#line-7441)

  Источник: [relaxng.c:7430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Frelaxng.c&lang=ru#line-7430) · [relaxng.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Frelaxng.h&lang=ru#line-146) · [Адаптер LMX: document.lm2:100995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100995)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_4299551a5cb74018).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: RELAX NG](https://ru.wikipedia.org/wiki/RELAX_NG) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlRelaxNGSetParserStructuredErrors`](../../docs/core_catalog/bindings/document.lm2#L101034)

  Установите callback, используемые для обработки ошибок для context синтаксического анализа.

  **Форма вызова [`xmlRelaxNGSetParserStructuredErrors`](../../docs/core_catalog/bindings/document.lm2#L101034):**

  ```lm2
  document\schema\libxml2\xmlRelaxNGSetParserStructuredErrors(input_ctxt input_serror input_ctx)
  ```

  **Реализация C:** [relaxng.c:7486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Frelaxng.c&lang=ru#line-7486)

  Источник: [relaxng.c:7478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Frelaxng.c&lang=ru#line-7478) · [relaxng.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Frelaxng.h&lang=ru#line-156) · [Адаптер LMX: document.lm2:101025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101025)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_0593ebda47c1f648).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: RELAX NG](https://ru.wikipedia.org/wiki/RELAX_NG) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaFreeParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L101930)

  Освободите ресурсы, связанные с context синтаксического анализатора схемы.

  **Форма вызова [`xmlSchemaFreeParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L101930):**

  ```lm2
  document\schema\libxml2\xmlSchemaFreeParserCtxt(input_ctxt)
  ```

  **Реализация C:** [xmlschemas.c:12242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=ru#line-12242)

  Источник: [xmlschemas.c:12236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=ru#line-12236) · [xmlschemas.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlschemas.h&lang=ru#line-143) · [Адаптер LMX: document.lm2:101925](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101925)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_52b9a0ead090de78).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: XML Schema (W3C)](https://ru.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaGetParserErrors`](../../docs/core_catalog/bindings/document.lm2#L101243)

  Получите информацию callback, используемую для обработки ошибок в context синтаксического анализатора.

  **Результат:** -1 в случае сбоя, 0 в противном случае.

  **Форма вызова [`xmlSchemaGetParserErrors`](../../docs/core_catalog/bindings/document.lm2#L101243):**

  ```lm2
  document\schema\libxml2\xmlSchemaGetParserErrors(input_ctxt input_err input_warn input_ctx)
  ```

  **Реализация C:** [xmlschemas.c:21033](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=ru#line-21033)

  Источник: [xmlschemas.c:21023](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=ru#line-21023) · [xmlschemas.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlschemas.h&lang=ru#line-154) · [Адаптер LMX: document.lm2:101230](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101230)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_ea587561a2aedd12).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML Schema (W3C)](https://ru.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaNewDocParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L101795)

  Создайте context анализа схем XML для этого документа. NB. Документ может быть изменен в процессе анализа.

  **Результат:** context parser или NULL в случае ошибки

  **Форма вызова [`xmlSchemaNewDocParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L101795):**

  ```lm2
  document\schema\libxml2\xmlSchemaNewDocParserCtxt(input_doc)
  ```

  **Реализация C:** [xmlschemas.c:12219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=ru#line-12219)

  Источник: [xmlschemas.c:12211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=ru#line-12211) · [xmlschemas.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlschemas.h&lang=ru#line-141) · [Адаптер LMX: document.lm2:101787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101787)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_582cd48b867da6e4).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: XML Schema (W3C)](https://ru.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaNewMemParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L100928)

  Создайте context анализа схем XML для того buffer memory, который, как ожидается, будет содержать файл схем XML.

  **Результат:** context parser или NULL в случае ошибки

  **Форма вызова [`xmlSchemaNewMemParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L100928):**

  ```lm2
  document\schema\libxml2\xmlSchemaNewMemParserCtxt(input_buffer input_size)
  ```

  **Реализация C:** [xmlschemas.c:12196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=ru#line-12196)

  Источник: [xmlschemas.c:12187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=ru#line-12187) · [xmlschemas.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlschemas.h&lang=ru#line-138) · [Адаптер LMX: document.lm2:100919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100919)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_ac08c67f344d354b).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: XML Schema (W3C)](https://ru.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaNewParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L100890)

  Интерфейсы для парсинга.

  **Результат:** context parser или NULL в случае ошибки

  **Форма вызова [`xmlSchemaNewParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L100890):**

  ```lm2
  document\schema\libxml2\xmlSchemaNewParserCtxt(input_URL)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Создайте context анализа схем XML для этого файла/ресурса, который, как ожидается, будет содержать файл схем XML.

  </details>

  **Реализация C:** [xmlschemas.c:12172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=ru#line-12172)

  Источник: [xmlschemas.c:12164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=ru#line-12164) · [xmlschemas.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlschemas.h&lang=ru#line-132) · [Адаптер LMX: document.lm2:100883](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100883)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_842bab1cdfd8ee65).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: XML Schema (W3C)](https://ru.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaParse`](../../docs/core_catalog/bindings/document.lm2#L101921)

  проанализировать ресурс определения схемы и построить внутреннюю structure схемы XML, которую можно использовать для проверки instance.

  **Результат:** внутренняя structure схемы XML, построенная из ресурса или NULL в случае ошибки

  **Форма вызова [`xmlSchemaParse`](../../docs/core_catalog/bindings/document.lm2#L101921):**

  ```lm2
  document\schema\libxml2\xmlSchemaParse(input_ctxt)
  ```

  **Реализация C:** [xmlschemas.c:20865](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=ru#line-20865)

  Источник: [xmlschemas.c:20856](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=ru#line-20856) · [xmlschemas.h:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlschemas.h&lang=ru#line-166) · [Адаптер LMX: document.lm2:101913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101913)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_d5b2f33b6dda9c70).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML Schema (W3C)](https://ru.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaSetParserErrors`](../../docs/core_catalog/bindings/document.lm2#L101273)

  Установите callback, используемые для обработки ошибок для context проверки.

  **Форма вызова [`xmlSchemaSetParserErrors`](../../docs/core_catalog/bindings/document.lm2#L101273):**

  ```lm2
  document\schema\libxml2\xmlSchemaSetParserErrors(input_ctxt input_err input_warn input_ctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарел: используйте xmlSchemaSetParserStructuredErrors.

  </details>

  **Реализация C:** [xmlschemas.c:20990](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=ru#line-20990)

  Источник: [xmlschemas.c:20979](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=ru#line-20979) · [xmlschemas.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlschemas.h&lang=ru#line-145) · [Адаптер LMX: document.lm2:101262](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101262)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_57ff95941479e884).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML Schema (W3C)](https://ru.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaSetParserStructuredErrors`](../../docs/core_catalog/bindings/document.lm2#L101287)

  Установите callback структурированной ошибки

  **Форма вызова [`xmlSchemaSetParserStructuredErrors`](../../docs/core_catalog/bindings/document.lm2#L101287):**

  ```lm2
  document\schema\libxml2\xmlSchemaSetParserStructuredErrors(input_ctxt input_serror input_ctx)
  ```

  **Реализация C:** [xmlschemas.c:21011](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=ru#line-21011)

  Источник: [xmlschemas.c:21003](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=ru#line-21003) · [xmlschemas.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlschemas.h&lang=ru#line-150) · [Адаптер LMX: document.lm2:101278](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101278)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_36350cdd71c80319).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML Schema (W3C)](https://ru.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaValidCtxtGetParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L102084)

  разрешить доступ к context синтаксического анализатора context проверки схемы

  **Результат:** context синтаксического анализатора context проверки схемы или NULL в случае ошибки.

  **Форма вызова [`xmlSchemaValidCtxtGetParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L102084):**

  ```lm2
  document\schema\libxml2\xmlSchemaValidCtxtGetParserCtxt(input_ctxt)
  ```

  <a id="worked-capi_f5e012e8fa0c6a46"></a>
  **Пример на LMX · `xmlSchemaValidCtxtGetParserCtxt`**

  Сохраним адрес, возвращённый `xmlSchemaValidCtxtGetParserCtxt`, и проверим его перед обращением к данным.

  ```lm2
  address :@document\schema\libxml2\xmlParserCtxt document\schema\libxml2\xmlSchemaValidCtxtGetParserCtxt(ctxt)
  hasAddress :int (address != 0)
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация C:** [xmlschemas.c:28485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=ru#line-28485)

  Источник: [xmlschemas.c:28477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=ru#line-28477) · [xmlschemas.h:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlschemas.h&lang=ru#line-222) · [Адаптер LMX: document.lm2:102077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102077)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_f5e012e8fa0c6a46).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML Schema (W3C)](https://ru.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchematronFreeParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L102137)

  Освободите ресурсы, связанные с context синтаксического анализатора схемы.

  **Форма вызова [`xmlSchematronFreeParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L102137):**

  ```lm2
  document\schema\libxml2\xmlSchematronFreeParserCtxt(input_ctxt)
  ```

  **Реализация C:** [schematron.c:742](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fschematron.c&lang=ru#line-742)

  Источник: [schematron.c:736](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fschematron.c&lang=ru#line-736) · [schematron.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fschematron.h&lang=ru#line-89) · [Адаптер LMX: document.lm2:102132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102132)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_45b81e7f32ba115a).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Schematron](https://ru.wikipedia.org/wiki/Schematron) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchematronNewDocParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L101807)

  Создайте context анализа XML Schematrons для этого документа. NB. Документ может быть изменен в процессе анализа.

  **Результат:** context parser или NULL в случае ошибки

  **Форма вызова [`xmlSchematronNewDocParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L101807):**

  ```lm2
  document\schema\libxml2\xmlSchematronNewDocParserCtxt(input_doc)
  ```

  **Реализация C:** [schematron.c:707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fschematron.c&lang=ru#line-707)

  Источник: [schematron.c:699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fschematron.c&lang=ru#line-699) · [schematron.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fschematron.h&lang=ru#line-87) · [Адаптер LMX: document.lm2:101799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101799)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_a529afd5db21dcb3).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Schematron](https://ru.wikipedia.org/wiki/Schematron) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchematronNewMemParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L100941)

  Создайте context анализа XML Schematrons для того buffer memory, который, как ожидается, будет содержать файл XML Schematrons.

  **Результат:** context parser или NULL в случае ошибки

  **Форма вызова [`xmlSchematronNewMemParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L100941):**

  ```lm2
  document\schema\libxml2\xmlSchematronNewMemParserCtxt(input_buffer input_size)
  ```

  **Реализация C:** [schematron.c:672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fschematron.c&lang=ru#line-672)

  Источник: [schematron.c:663](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fschematron.c&lang=ru#line-663) · [schematron.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fschematron.h&lang=ru#line-84) · [Адаптер LMX: document.lm2:100932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100932)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_caba5ddd743b6554).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Schematron](https://ru.wikipedia.org/wiki/Schematron) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchematronNewParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L100901)

  Интерфейсы для парсинга.

  **Результат:** context parser или NULL в случае ошибки

  **Форма вызова [`xmlSchematronNewParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L100901):**

  ```lm2
  document\schema\libxml2\xmlSchematronNewParserCtxt(input_URL)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Создайте context анализа XML Schematrons для этого файла/ресурса, который, как ожидается, будет содержать файл XML Schematrons.

  </details>

  **Реализация C:** [schematron.c:634](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fschematron.c&lang=ru#line-634)

  Источник: [schematron.c:626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fschematron.c&lang=ru#line-626) · [schematron.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fschematron.h&lang=ru#line-78) · [Адаптер LMX: document.lm2:100894](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100894)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_bdcd0b0e36cea262).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Schematron](https://ru.wikipedia.org/wiki/Schematron) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchematronParse`](../../docs/core_catalog/bindings/document.lm2#L102128)

  ** XMLPUBFUN void xmlSchematronSetParserErrors(xmlSchematronParserCtxt *ctxt, xmlSchematronValidityErrorFunc ошибка, xmlSchematronValidityWarningFunc предупреждение, void *ctx); XMLPUBFUN int xmlSchematronGetParserErrors(xmlSchematronParserCtxt *ctxt, xmlSchematronValidityErrorFunc * ошибка, xmlSchematronValidityWarningFunc * предупреждение, void **ctx); XMLPUBFUN int xmlSchematronIsValid (xmlSchematronValidCtxt *ctxt); ***

  **Результат:** внутренняя structure схемы XML, построенная из ресурса, или NULL в случае ошибки

  **Форма вызова [`xmlSchematronParse`](../../docs/core_catalog/bindings/document.lm2#L102128):**

  ```lm2
  document\schema\libxml2\xmlSchematronParse(input_ctxt)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  проанализировать ресурс определения схемы и построить внутреннюю structure схемы XML, которую можно использовать для проверки instance.

  </details>

  **Реализация C:** [schematron.c:1217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fschematron.c&lang=ru#line-1217)

  Источник: [schematron.c:1208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fschematron.c&lang=ru#line-1208) · [schematron.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fschematron.h&lang=ru#line-90) · [Адаптер LMX: document.lm2:102118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102118)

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

- [`document\schema\xmlRelaxNGFreeValidCtxt`](../../docs/core_catalog/bindings/document.lm2#L101860)

  Освободите ресурсы, связанные с context проверки схемы.

  **Форма вызова [`xmlRelaxNGFreeValidCtxt`](../../docs/core_catalog/bindings/document.lm2#L101860):**

  ```lm2
  document\schema\libxml2\xmlRelaxNGFreeValidCtxt(input_ctxt)
  ```

  **Реализация C:** [relaxng.c:10617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Frelaxng.c&lang=ru#line-10617)

  Источник: [relaxng.c:10611](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Frelaxng.c&lang=ru#line-10611) · [relaxng.h:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Frelaxng.h&lang=ru#line-197) · [Адаптер LMX: document.lm2:101855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101855)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_99a2cb5b5c539810).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: RELAX NG](https://ru.wikipedia.org/wiki/RELAX_NG) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlRelaxNGGetValidErrors`](../../docs/core_catalog/bindings/document.lm2#L101114)

  Получите информацию об ошибках и предупреждениях callback

  **Результат:** -1 в случае ошибки и 0 в противном случае.

  **Форма вызова [`xmlRelaxNGGetValidErrors`](../../docs/core_catalog/bindings/document.lm2#L101114):**

  ```lm2
  document\schema\libxml2\xmlRelaxNGGetValidErrors(input_ctxt input_err input_warn input_ctx)
  ```

  **Реализация C:** [relaxng.c:10704](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Frelaxng.c&lang=ru#line-10704)

  Источник: [relaxng.c:10694](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Frelaxng.c&lang=ru#line-10694) · [relaxng.h:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Frelaxng.h&lang=ru#line-187) · [Адаптер LMX: document.lm2:101101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101101)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_7207404a2bf91253).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: RELAX NG](https://ru.wikipedia.org/wiki/RELAX_NG) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlRelaxNGNewValidCtxt`](../../docs/core_catalog/bindings/document.lm2#L101819)

  Создайте context проверки XML RelaxNGs на основе заданной схемы.

  **Результат:** context проверки или NULL в случае ошибки

  **Форма вызова [`xmlRelaxNGNewValidCtxt`](../../docs/core_catalog/bindings/document.lm2#L101819):**

  ```lm2
  document\schema\libxml2\xmlRelaxNGNewValidCtxt(input_schema)
  ```

  **Реализация C:** [relaxng.c:10587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Frelaxng.c&lang=ru#line-10587)

  Источник: [relaxng.c:10580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Frelaxng.c&lang=ru#line-10580) · [relaxng.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Frelaxng.h&lang=ru#line-195) · [Адаптер LMX: document.lm2:101812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101812)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_6b96e8ca3e8a6b4c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: RELAX NG](https://ru.wikipedia.org/wiki/RELAX_NG) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlRelaxNGSetValidErrors`](../../docs/core_catalog/bindings/document.lm2#L101130)

  Интерфейсы для проверки

  **Форма вызова [`xmlRelaxNGSetValidErrors`](../../docs/core_catalog/bindings/document.lm2#L101130):**

  ```lm2
  document\schema\libxml2\xmlRelaxNGSetValidErrors(input_ctxt input_err input_warn input_ctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Установите информацию об ошибке и предупреждении callback

  устарел: используйте #xmlRelaxNGSetValidStructuredErrors.

  </details>

  **Реализация C:** [relaxng.c:10663](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Frelaxng.c&lang=ru#line-10663)

  Источник: [relaxng.c:10652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Frelaxng.c&lang=ru#line-10652) · [relaxng.h:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Frelaxng.h&lang=ru#line-178) · [Адаптер LMX: document.lm2:101119](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101119)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_95dcad58cd11cdff).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: RELAX NG](https://ru.wikipedia.org/wiki/RELAX_NG) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlRelaxNGSetValidStructuredErrors`](../../docs/core_catalog/bindings/document.lm2#L101144)

  Установите callback структурированной ошибки

  **Форма вызова [`xmlRelaxNGSetValidStructuredErrors`](../../docs/core_catalog/bindings/document.lm2#L101144):**

  ```lm2
  document\schema\libxml2\xmlRelaxNGSetValidStructuredErrors(input_ctxt input_serror input_ctx)
  ```

  **Реализация C:** [relaxng.c:10683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Frelaxng.c&lang=ru#line-10683)

  Источник: [relaxng.c:10675](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Frelaxng.c&lang=ru#line-10675) · [relaxng.h:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Frelaxng.h&lang=ru#line-192) · [Адаптер LMX: document.lm2:101135](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101135)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_12b35e516be1e3bc).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: RELAX NG](https://ru.wikipedia.org/wiki/RELAX_NG) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlRelaxNGValidCtxtClearErrors`](../../docs/core_catalog/bindings/document.lm2#L101866)

  Очистить ошибки в context, что позволит восстановиться после ошибок во время проверки потоковой передачи и продолжить ее.

  **Форма вызова [`xmlRelaxNGValidCtxtClearErrors`](../../docs/core_catalog/bindings/document.lm2#L101866):**

  ```lm2
  document\schema\libxml2\xmlRelaxNGValidCtxtClearErrors(input_ctxt)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  он не сбрасывает последнюю внутреннюю ошибку libxml2

  </details>

  **Реализация C:** [relaxng.c:8289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Frelaxng.c&lang=ru#line-8289)

  Источник: [relaxng.c:8281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Frelaxng.c&lang=ru#line-8281) · [relaxng.h:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Frelaxng.h&lang=ru#line-221) · [Адаптер LMX: document.lm2:101855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101855)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_e3edaf5347e60a1c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: RELAX NG](https://ru.wikipedia.org/wiki/RELAX_NG) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlRelaxNGValidateDoc`](../../docs/core_catalog/bindings/document.lm2#L101064)

  Проверьте дерево документов в memory.

  **Результат:** 0, если документ действителен, в противном случае положительный error code и -1 в случае внутренней ошибки или API.

  **Форма вызова [`xmlRelaxNGValidateDoc`](../../docs/core_catalog/bindings/document.lm2#L101064):**

  ```lm2
  document\schema\libxml2\xmlRelaxNGValidateDoc(input_ctxt input_doc)
  ```

  **Реализация C:** [relaxng.c:10728](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Frelaxng.c&lang=ru#line-10728)

  Источник: [relaxng.c:10719](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Frelaxng.c&lang=ru#line-10719) · [relaxng.h:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Frelaxng.h&lang=ru#line-199) · [Адаптер LMX: document.lm2:101054](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101054)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_5c1598d3ec537bb3).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: RELAX NG](https://ru.wikipedia.org/wiki/RELAX_NG) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlRelaxNGValidateFullElement`](../../docs/core_catalog/bindings/document.lm2#L101079)

  **Форма вызова [`xmlRelaxNGValidateFullElement`](../../docs/core_catalog/bindings/document.lm2#L101079):**

  ```lm2
  document\schema\libxml2\xmlRelaxNGValidateFullElement(input_ctxt input_doc input_elem)
  ```

  **Реализация C:** [relaxng.c:8255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Frelaxng.c&lang=ru#line-8255)

  Источник: [relaxng.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Frelaxng.h&lang=ru#line-217) · [Адаптер LMX: document.lm2:101069](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101069)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_77f8c2fa70793cc7).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: RELAX NG](https://ru.wikipedia.org/wiki/RELAX_NG) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlRelaxNGValidatePopElement`](../../docs/core_catalog/bindings/document.lm2#L101087)

  **Форма вызова [`xmlRelaxNGValidatePopElement`](../../docs/core_catalog/bindings/document.lm2#L101087):**

  ```lm2
  document\schema\libxml2\xmlRelaxNGValidatePopElement(input_ctxt input_doc input_elem)
  ```

  **Реализация C:** [relaxng.c:8216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Frelaxng.c&lang=ru#line-8216)

  Источник: [relaxng.h:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Frelaxng.h&lang=ru#line-213) · [Адаптер LMX: document.lm2:101069](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101069)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_76a54eab0badb0a7).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: RELAX NG](https://ru.wikipedia.org/wiki/RELAX_NG) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlRelaxNGValidatePushCData`](../../docs/core_catalog/bindings/document.lm2#L101049)

  **Форма вызова [`xmlRelaxNGValidatePushCData`](../../docs/core_catalog/bindings/document.lm2#L101049):**

  ```lm2
  document\schema\libxml2\xmlRelaxNGValidatePushCData(input_ctxt input_data input_len)
  ```

  **Реализация C:** [relaxng.c:8182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Frelaxng.c&lang=ru#line-8182)

  Источник: [relaxng.h:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Frelaxng.h&lang=ru#line-209) · [Адаптер LMX: document.lm2:101039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101039)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_d525d6f1aa3a0b53).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: RELAX NG](https://ru.wikipedia.org/wiki/RELAX_NG) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlRelaxNGValidatePushElement`](../../docs/core_catalog/bindings/document.lm2#L101096)

  Интерфейсы для прогрессивной проверки, когда это возможно

  **Форма вызова [`xmlRelaxNGValidatePushElement`](../../docs/core_catalog/bindings/document.lm2#L101096):**

  ```lm2
  document\schema\libxml2\xmlRelaxNGValidatePushElement(input_ctxt input_doc input_elem)
  ```

  **Реализация C:** [relaxng.c:8100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Frelaxng.c&lang=ru#line-8100)

  Источник: [relaxng.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Frelaxng.h&lang=ru#line-201) · [Адаптер LMX: document.lm2:101069](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101069) · [relaxng.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Frelaxng.h&lang=ru#line-205) · [Адаптер LMX: document.lm2:101069](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101069)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_b528cd322c4a4e45).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: RELAX NG](https://ru.wikipedia.org/wiki/RELAX_NG) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaCheckFacet`](../../docs/core_catalog/bindings/document.lm2#L101178)

  **Форма вызова [`xmlSchemaCheckFacet`](../../docs/core_catalog/bindings/document.lm2#L101178):**

  ```lm2
  document\schema\libxml2\xmlSchemaCheckFacet(input_facet input_typeDecl input_ctxt input_name)
  ```

  **Реализация C:** [xmlschemas.c:18233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=ru#line-18233)

  Источник: [xmlschemastypes.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlschemastypes.h&lang=ru#line-73) · [Адаптер LMX: document.lm2:101167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101167)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_1bded102475c3ca5).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML Schema (W3C)](https://ru.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaFreeFacet`](../../docs/core_catalog/bindings/document.lm2#L101908)

  Освободите structure фасета схемы.

  **Форма вызова [`xmlSchemaFreeFacet`](../../docs/core_catalog/bindings/document.lm2#L101908):**

  ```lm2
  document\schema\libxml2\xmlSchemaFreeFacet(input_facet)
  ```

  **Реализация C:** [xmlschemas.c:3883](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=ru#line-3883)

  Источник: [xmlschemas.c:3877](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=ru#line-3877) · [xmlschemastypes.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlschemastypes.h&lang=ru#line-78) · [Адаптер LMX: document.lm2:101903](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101903)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_9349ed60fa48d5d3).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: XML Schema (W3C)](https://ru.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaFreeValidCtxt`](../../docs/core_catalog/bindings/document.lm2#L102093)

  Освободите ресурсы, связанные с context проверки схемы.

  **Форма вызова [`xmlSchemaFreeValidCtxt`](../../docs/core_catalog/bindings/document.lm2#L102093):**

  ```lm2
  document\schema\libxml2\xmlSchemaFreeValidCtxt(input_ctxt)
  ```

  **Реализация C:** [xmlschemas.c:27214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=ru#line-27214)

  Источник: [xmlschemas.c:27208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=ru#line-27208) · [xmlschemas.h:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlschemas.h&lang=ru#line-203) · [Адаптер LMX: document.lm2:102088](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102088)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_7a144a26eb6b3e99).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: XML Schema (W3C)](https://ru.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaGetFacetValueAsULong`](../../docs/core_catalog/bindings/document.lm2#L101899)

  Извлечь значение фасета

  **Результат:** значение как длинный

  **Форма вызова [`xmlSchemaGetFacetValueAsULong`](../../docs/core_catalog/bindings/document.lm2#L101899):**

  ```lm2
  document\schema\libxml2\xmlSchemaGetFacetValueAsULong(input_facet)
  ```

  **Реализация C:** [xmlschemastypes.c:5226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=ru#line-5226)

  Источник: [xmlschemastypes.c:5219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=ru#line-5219) · [xmlschemastypes.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlschemastypes.h&lang=ru#line-99) · [Адаптер LMX: document.lm2:101892](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101892)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_0f6175201f62d378).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML Schema (W3C)](https://ru.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaGetValidErrors`](../../docs/core_catalog/bindings/document.lm2#L101565)

  Получите информацию об ошибках и предупреждениях callback

  **Результат:** -1 в случае ошибки и 0 в противном случае.

  **Форма вызова [`xmlSchemaGetValidErrors`](../../docs/core_catalog/bindings/document.lm2#L101565):**

  ```lm2
  document\schema\libxml2\xmlSchemaGetValidErrors(input_ctxt input_err input_warn input_ctx)
  ```

  **Реализация C:** [xmlschemas.c:27365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=ru#line-27365)

  Источник: [xmlschemas.c:27355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=ru#line-27355) · [xmlschemas.h:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlschemas.h&lang=ru#line-187) · [Адаптер LMX: document.lm2:101552](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101552)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_dc4f26d91f52dad5).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML Schema (W3C)](https://ru.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaIsBuiltInTypeFacet`](../../docs/core_catalog/bindings/document.lm2#L101302)

  Оценивает, можно ли использовать конкретный аспект в сочетании с type.

  **Результат:** 1, если фасет можно использовать с данным встроенным type, 0 в противном случае и -1, если type не является встроенным.

  **Форма вызова [`xmlSchemaIsBuiltInTypeFacet`](../../docs/core_catalog/bindings/document.lm2#L101302):**

  ```lm2
  document\schema\libxml2\xmlSchemaIsBuiltInTypeFacet(input_type input_facetType)
  ```

  **Реализация C:** [xmlschemastypes.c:914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=ru#line-914)

  Источник: [xmlschemastypes.c:904](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=ru#line-904) · [xmlschemastypes.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlschemastypes.h&lang=ru#line-92) · [Адаптер LMX: document.lm2:101292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101292)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_c06183342f2ea1ea).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML Schema (W3C)](https://ru.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaIsValid`](../../docs/core_catalog/bindings/document.lm2#L102066)

  Проверьте, не была ли обнаружена какая-либо ошибка во время проверки.

  **Результат:** 1, если он действителен на данный момент, 0, если были обнаружены ошибки, и -1, если произошла внутренняя ошибка.

  **Форма вызова [`xmlSchemaIsValid`](../../docs/core_catalog/bindings/document.lm2#L102066):**

  ```lm2
  document\schema\libxml2\xmlSchemaIsValid(input_ctxt)
  ```

  **Реализация C:** [xmlschemas.c:27303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=ru#line-27303)

  Источник: [xmlschemas.c:27295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=ru#line-27295) · [xmlschemas.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlschemas.h&lang=ru#line-163) · [Адаптер LMX: document.lm2:102059](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102059)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_9df9a38cb4896068).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML Schema (W3C)](https://ru.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaNewFacet`](../../docs/core_catalog/bindings/document.lm2#L101715)

  Выделите новую structure Facet.

  **Результат:** вновь выделенная structure или NULL в случае ошибки

  **Форма вызова [`xmlSchemaNewFacet`](../../docs/core_catalog/bindings/document.lm2#L101715):**

  ```lm2
  document\schema\libxml2\xmlSchemaNewFacet()
  ```

  **Реализация C:** [xmlschemas.c:3292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=ru#line-3292)

  Источник: [xmlschemas.c:3286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=ru#line-3286) · [xmlschemastypes.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlschemastypes.h&lang=ru#line-71) · [Адаптер LMX: document.lm2:101708](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101708)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_1ba562805f775f93).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: XML Schema (W3C)](https://ru.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaNewValidCtxt`](../../docs/core_catalog/bindings/document.lm2#L101878)

  Создайте context проверки схем XML на основе заданной схемы.

  **Результат:** context проверки или NULL в случае ошибки

  **Форма вызова [`xmlSchemaNewValidCtxt`](../../docs/core_catalog/bindings/document.lm2#L101878):**

  ```lm2
  document\schema\libxml2\xmlSchemaNewValidCtxt(input_schema)
  ```

  **Реализация C:** [xmlschemas.c:27040](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=ru#line-27040)

  Источник: [xmlschemas.c:27033](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=ru#line-27033) · [xmlschemas.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlschemas.h&lang=ru#line-201) · [Адаптер LMX: document.lm2:101871](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101871)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_d995251ffeb6ac2a).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: XML Schema (W3C)](https://ru.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaSetValidErrors`](../../docs/core_catalog/bindings/document.lm2#L101581)

  Интерфейсы для проверки

  **Форма вызова [`xmlSchemaSetValidErrors`](../../docs/core_catalog/bindings/document.lm2#L101581):**

  ```lm2
  document\schema\libxml2\xmlSchemaSetValidErrors(input_ctxt input_err input_warn input_ctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Установите информацию об ошибке и предупреждении callback

  устарел: используйте xmlSchemaSetValidStructuredErrors.

  </details>

  **Реализация C:** [xmlschemas.c:27321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=ru#line-27321)

  Источник: [xmlschemas.c:27310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=ru#line-27310) · [xmlschemas.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlschemas.h&lang=ru#line-174) · [Адаптер LMX: document.lm2:101570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101570)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_6b3ec15c0619af36).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML Schema (W3C)](https://ru.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaSetValidOptions`](../../docs/core_catalog/bindings/document.lm2#L101478)

  Устанавливает параметры, которые будут использоваться во время проверки.

  **Результат:** 0 в случае успеха, -1 в случае ошибки API.

  **Форма вызова [`xmlSchemaSetValidOptions`](../../docs/core_catalog/bindings/document.lm2#L101478):**

  ```lm2
  document\schema\libxml2\xmlSchemaSetValidOptions(input_ctxt input_options)
  ```

  **Реализация C:** [xmlschemas.c:27390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=ru#line-27390)

  Источник: [xmlschemas.c:27381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=ru#line-27381) · [xmlschemas.h:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlschemas.h&lang=ru#line-192) · [Адаптер LMX: document.lm2:101469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101469)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_de835c04075256ec).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML Schema (W3C)](https://ru.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaSetValidStructuredErrors`](../../docs/core_catalog/bindings/document.lm2#L101611)

  Установите callback структурированной ошибки

  **Форма вызова [`xmlSchemaSetValidStructuredErrors`](../../docs/core_catalog/bindings/document.lm2#L101611):**

  ```lm2
  document\schema\libxml2\xmlSchemaSetValidStructuredErrors(input_ctxt input_serror input_ctx)
  ```

  **Реализация C:** [xmlschemas.c:27342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=ru#line-27342)

  Источник: [xmlschemas.c:27334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=ru#line-27334) · [xmlschemas.h:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlschemas.h&lang=ru#line-183) · [Адаптер LMX: document.lm2:101602](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101602)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_af2705333e6995f5).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML Schema (W3C)](https://ru.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaValidCtxtGetOptions`](../../docs/core_catalog/bindings/document.lm2#L102073)

  Получите параметры context проверки.

  **Результат:** комбинацию опций или -1 в случае ошибки.

  **Форма вызова [`xmlSchemaValidCtxtGetOptions`](../../docs/core_catalog/bindings/document.lm2#L102073):**

  ```lm2
  document\schema\libxml2\xmlSchemaValidCtxtGetOptions(input_ctxt)
  ```

  **Реализация C:** [xmlschemas.c:27419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=ru#line-27419)

  Источник: [xmlschemas.c:27412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=ru#line-27412) · [xmlschemas.h:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlschemas.h&lang=ru#line-198) · [Адаптер LMX: document.lm2:102059](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102059)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_0c52ac8aae74b80c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML Schema (W3C)](https://ru.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaValidateDoc`](../../docs/core_catalog/bindings/document.lm2#L101510)

  Проверьте дерево документов в memory.

  **Результат:** 0, если схема документа действительна, в противном случае положительный error code и -1 в случае внутренней ошибки или ошибки API.

  **Форма вызова [`xmlSchemaValidateDoc`](../../docs/core_catalog/bindings/document.lm2#L101510):**

  ```lm2
  document\schema\libxml2\xmlSchemaValidateDoc(input_ctxt input_instance)
  ```

  **Реализация C:** [xmlschemas.c:27743](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=ru#line-27743)

  Источник: [xmlschemas.c:27734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=ru#line-27734) · [xmlschemas.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlschemas.h&lang=ru#line-205) · [Адаптер LMX: document.lm2:101500](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101500)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_28b159207855ac3e).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML Schema (W3C)](https://ru.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaValidateFacet`](../../docs/core_catalog/bindings/document.lm2#L101368)

  Проверка значения по условию фасета

  **Результат:** 0, если элемент является допустимой схемой, в противном случае положительный error code и -1 в случае внутренней ошибки или ошибки API.

  **Форма вызова [`xmlSchemaValidateFacet`](../../docs/core_catalog/bindings/document.lm2#L101368):**

  ```lm2
  document\schema\libxml2\xmlSchemaValidateFacet(input_base input_facet input_value input_val)
  ```

  **Реализация C:** [xmlschemastypes.c:5698](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=ru#line-5698)

  Источник: [xmlschemastypes.c:5687](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=ru#line-5687) · [xmlschemastypes.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlschemastypes.h&lang=ru#line-57) · [Адаптер LMX: document.lm2:101354](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101354)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_3860ec41826034c9).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML Schema (W3C)](https://ru.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaValidateFacetWhtsp`](../../docs/core_catalog/bindings/document.lm2#L101225)

  Проверьте значение по условию фасета. При этом учитывается нормализация значений в соответствии с указанными type пробелов. Обратите внимание, что `value` должно быть *нормализованным* значением, если фасет имеет type "pattern".

  **Результат:** 0, если элемент является допустимой схемой, в противном случае положительный error code и -1 в случае внутренней ошибки или ошибки API.

  **Форма вызова [`xmlSchemaValidateFacetWhtsp`](../../docs/core_catalog/bindings/document.lm2#L101225):**

  ```lm2
  document\schema\libxml2\xmlSchemaValidateFacetWhtsp(input_facet input_fws input_valType input_value input_val input_ws)
  ```

  **Реализация C:** [xmlschemastypes.c:5735](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=ru#line-5735)

  Источник: [xmlschemastypes.c:5719](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=ru#line-5719) · [xmlschemastypes.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlschemastypes.h&lang=ru#line-62) · [Адаптер LMX: document.lm2:101206](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101206)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_3d717e92a1f8cc85).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML Schema (W3C)](https://ru.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaValidateFile`](../../docs/core_catalog/bindings/document.lm2#L101464)

  **Форма вызова [`xmlSchemaValidateFile`](../../docs/core_catalog/bindings/document.lm2#L101464):**

  ```lm2
  document\schema\libxml2\xmlSchemaValidateFile(input_ctxt input_filename input_options)
  ```

  **Реализация C:** [xmlschemas.c:28456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=ru#line-28456)

  Источник: [xmlschemas.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlschemas.h&lang=ru#line-217) · [Адаптер LMX: document.lm2:101454](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101454)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_f4355913e7b61446).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML Schema (W3C)](https://ru.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaValidateLengthFacet`](../../docs/core_catalog/bindings/document.lm2#L101389)

  Проверьте значение по фасету "length", "minLength"  и "maxLength"; устанавливает `length` в вычисленную длину `value`.

  **Результат:** 0, если значение допустимо, в противном случае положительный error code и -1 в случае внутренней ошибки или API.

  **Форма вызова [`xmlSchemaValidateLengthFacet`](../../docs/core_catalog/bindings/document.lm2#L101389):**

  ```lm2
  document\schema\libxml2\xmlSchemaValidateLengthFacet(input_type input_facet input_value input_val input_length)
  ```

  **Реализация C:** [xmlschemastypes.c:5415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=ru#line-5415)

  Источник: [xmlschemastypes.c:5402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=ru#line-5402) · [xmlschemastypes.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlschemastypes.h&lang=ru#line-101) · [Адаптер LMX: document.lm2:101373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101373)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_ced6a2a9ab31e0d2).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML Schema (W3C)](https://ru.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaValidateLengthFacetWhtsp`](../../docs/core_catalog/bindings/document.lm2#L101201)

  Проверьте значение по фасету "length", "minLength"  и "maxLength"; устанавливает `length` в вычисленную длину `value`.

  **Результат:** 0, если значение допустимо, в противном случае положительный error code и -1 в случае внутренней ошибки или API.

  **Форма вызова [`xmlSchemaValidateLengthFacetWhtsp`](../../docs/core_catalog/bindings/document.lm2#L101201):**

  ```lm2
  document\schema\libxml2\xmlSchemaValidateLengthFacetWhtsp(input_facet input_valType input_value input_val input_length input_ws)
  ```

  **Реализация C:** [xmlschemastypes.c:5442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=ru#line-5442)

  Источник: [xmlschemastypes.c:5428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=ru#line-5428) · [xmlschemastypes.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlschemastypes.h&lang=ru#line-107) · [Адаптер LMX: document.lm2:101183](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101183)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_12c65157a23a485c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML Schema (W3C)](https://ru.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaValidateListSimpleTypeFacet`](../../docs/core_catalog/bindings/document.lm2#L101162)

  Проверяет значение простого type списка по фасету.

  **Результат:** 0, если значение допустимо, в противном случае положительный номер error code и -1 в случае внутренней ошибки.

  **Форма вызова [`xmlSchemaValidateListSimpleTypeFacet`](../../docs/core_catalog/bindings/document.lm2#L101162):**

  ```lm2
  document\schema\libxml2\xmlSchemaValidateListSimpleTypeFacet(input_facet input_value input_actualLen input_expectedLen)
  ```

  **Реализация C:** [xmlschemastypes.c:5248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=ru#line-5248)

  Источник: [xmlschemastypes.c:5237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=ru#line-5237) · [xmlschemastypes.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlschemastypes.h&lang=ru#line-85) · [Адаптер LMX: document.lm2:101149](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101149)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_bf7d71cc925f12ab).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML Schema (W3C)](https://ru.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaValidateOneElement`](../../docs/core_catalog/bindings/document.lm2#L101525)

  Подтвердите ветку дерева, начиная с заданного `elem`.

  **Результат:** 0, если элемент и его поддерево действительны, в противном случае положительный error code и -1 в случае внутренней ошибки или API.

  **Форма вызова [`xmlSchemaValidateOneElement`](../../docs/core_catalog/bindings/document.lm2#L101525):**

  ```lm2
  document\schema\libxml2\xmlSchemaValidateOneElement(input_ctxt input_elem)
  ```

  **Реализация C:** [xmlschemas.c:27720](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=ru#line-27720)

  Источник: [xmlschemas.c:27711](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=ru#line-27711) · [xmlschemas.h:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlschemas.h&lang=ru#line-208) · [Адаптер LMX: document.lm2:101515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101515)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_1e6f559d01b14ac5).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML Schema (W3C)](https://ru.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaValidatePredefinedType`](../../docs/core_catalog/bindings/document.lm2#L101319)

  Убедитесь, что значение соответствует лексическому пространству предопределенного type. если true, значение вычисляется и возвращается в формате `val`.

  **Результат:** 0, если это подтверждается, в противном случае положительный error code и -1 в случае внутренней ошибки или ошибки API.

  **Форма вызова [`xmlSchemaValidatePredefinedType`](../../docs/core_catalog/bindings/document.lm2#L101319):**

  ```lm2
  document\schema\libxml2\xmlSchemaValidatePredefinedType(input_type input_value input_val)
  ```

  **Реализация C:** [xmlschemastypes.c:3667](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=ru#line-3667)

  Источник: [xmlschemastypes.c:3656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=ru#line-3656) · [xmlschemastypes.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlschemastypes.h&lang=ru#line-48) · [Адаптер LMX: document.lm2:101307](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101307)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_7311ec70747b5ae2).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML Schema (W3C)](https://ru.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaValidateSetFilename`](../../docs/core_catalog/bindings/document.lm2#L101449)

  Обходной путь для предоставления информации об ошибках файлов, если это не предусмотрено текущими API.

  **Форма вызова [`xmlSchemaValidateSetFilename`](../../docs/core_catalog/bindings/document.lm2#L101449):**

  ```lm2
  document\schema\libxml2\xmlSchemaValidateSetFilename(input_vctxt input_filename)
  ```

  <a id="worked-capi_dc53c147eaa46319"></a>
  **Пример на LMX · `xmlSchemaValidateSetFilename`**

  Вызовем `xmlSchemaValidateSetFilename` только при изменении настроек.

  ```lm2
  if: settingsChanged
      document\schema\libxml2\xmlSchemaValidateSetFilename(vctxt filename)
      settingsChanged := 0
  ```

  При следующем проходе вызов будет пропущен. После новой правки нужно снова установить флаг.

  **Реализация C:** [xmlschemas.c:27073](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=ru#line-27073)

  Источник: [xmlschemas.c:27065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=ru#line-27065) · [xmlschemas.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlschemas.h&lang=ru#line-195) · [Адаптер LMX: document.lm2:101442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101442)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_dc53c147eaa46319).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML Schema (W3C)](https://ru.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaValidateSetLocator`](../../docs/core_catalog/bindings/document.lm2#L101597)

  Позволяет установить function локатора для context проверки, которая будет использоваться для предоставления информации о файле и строке, поскольку они не предоставляются как часть потока проверки SAX. Установка `f` в NULL отключает локатор.

  **Форма вызова [`xmlSchemaValidateSetLocator`](../../docs/core_catalog/bindings/document.lm2#L101597):**

  ```lm2
  document\schema\libxml2\xmlSchemaValidateSetLocator(input_vctxt input_f input_ctxt)
  ```

  **Реализация C:** [xmlschemas.c:28289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=ru#line-28289)

  Источник: [xmlschemas.c:28277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=ru#line-28277) · [xmlschemas.h:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlschemas.h&lang=ru#line-239) · [Адаптер LMX: document.lm2:101586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101586)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_9bba5825f91c8ade).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML Schema (W3C)](https://ru.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaValidateStream`](../../docs/core_catalog/bindings/document.lm2#L101547)

  Проверьте входные данные на основе потока событий SAX от анализатора и перенаправьте события в обработчик `sax` с предоставленным `user_data`. Обработчик, предоставленный пользователем `sax`, должен быть SAX2.

  **Результат:** 0, если схема документа действительна, в противном случае положительный error code и -1 в случае внутренней ошибки или ошибки API.

  **Форма вызова [`xmlSchemaValidateStream`](../../docs/core_catalog/bindings/document.lm2#L101547):**

  ```lm2
  document\schema\libxml2\xmlSchemaValidateStream(input_ctxt input_input input_enc input_sax input_user_data)
  ```

  **Реализация C:** [xmlschemas.c:28391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=ru#line-28391)

  Источник: [xmlschemas.c:28377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=ru#line-28377) · [xmlschemas.h:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlschemas.h&lang=ru#line-211) · [Адаптер LMX: document.lm2:101530](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101530)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_db71200f2c0e200e).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML Schema (W3C)](https://ru.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchematronFreeValidCtxt`](../../docs/core_catalog/bindings/document.lm2#L102147)

  Освободите ресурсы, связанные с context проверки схемы.

  **Форма вызова [`xmlSchematronFreeValidCtxt`](../../docs/core_catalog/bindings/document.lm2#L102147):**

  ```lm2
  document\schema\libxml2\xmlSchematronFreeValidCtxt(input_ctxt)
  ```

  **Реализация C:** [schematron.c:1743](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fschematron.c&lang=ru#line-1743)

  Источник: [schematron.c:1737](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fschematron.c&lang=ru#line-1737) · [schematron.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fschematron.h&lang=ru#line-141) · [Адаптер LMX: document.lm2:102142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102142)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_de287772d7e0b4df).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Schematron](https://ru.wikipedia.org/wiki/Schematron) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchematronNewValidCtxt`](../../docs/core_catalog/bindings/document.lm2#L101656)

  *** XMLPUBFUN void xmlSchematronSetValidErrors (xmlSchematronValidCtxt *ctxt, xmlSchematronValidityErrorFunc ошибка, xmlSchematronValidityWarningFunc предупреждение, void *ctx); XMLPUBFUN int xmlSchematronGetValidErrors (xmlSchematronValidCtxt *ctxt, xmlSchematronValidityErrorFunc *err, xmlSchematronValidityWarningFunc *предупреждать, void **ctx); варианты XMLPUBFUN int xmlSchematronSetValidOptions(xmlSchematronValidCtxt *ctxt, int); XMLPUBFUN int xmlSchematronValidCtxtGetOptions(xmlSchematronValidCtxt *ctxt); XMLPUBFUN int xmlSchematronValidateOneElement (xmlSchematronValidCtxt *ctxt, xmlNode *elem); *****

  **Результат:** context проверки или NULL в случае ошибки

  **Форма вызова [`xmlSchematronNewValidCtxt`](../../docs/core_catalog/bindings/document.lm2#L101656):**

  ```lm2
  document\schema\libxml2\xmlSchematronNewValidCtxt(input_schema input_options)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  *** XMLPUBFUN void xmlSchematronSetValidErrors (xmlSchematronValidCtxt *ctxt, xmlSchematronValidityErrorFunc ошибка, xmlSchematronValidityWarningFunc предупреждение, void *ctx); XMLPUBFUN int xmlSchematronGetValidErrors (xmlSchematronValidCtxt *ctxt, xmlSchematronValidityErrorFunc *err, xmlSchematronValidityWarningFunc *предупреждать, void **ctx); варианты XMLPUBFUN int xmlSchematronSetValidOptions(xmlSchematronValidCtxt *ctxt, int); XMLPUBFUN int xmlSchematronValidCtxtGetOptions(xmlSchematronValidCtxt *ctxt); XMLPUBFUN int xmlSchematronValidateOneElement (xmlSchematronValidCtxt *ctxt, xmlNode *elem); *****

  Создайте context проверки XML Schematrons на основе заданной схемы.

  </details>

  **Реализация C:** [schematron.c:1704](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fschematron.c&lang=ru#line-1704)

  Источник: [schematron.c:1696](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fschematron.c&lang=ru#line-1696) · [schematron.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fschematron.h&lang=ru#line-116) · [Адаптер LMX: document.lm2:101644](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101644)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_5fc4cc2800fbb63c).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Schematron](https://ru.wikipedia.org/wiki/Schematron) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchematronSetValidStructuredErrors`](../../docs/core_catalog/bindings/document.lm2#L101639)

  Интерфейсы для проверки

  **Форма вызова [`xmlSchematronSetValidStructuredErrors`](../../docs/core_catalog/bindings/document.lm2#L101639):**

  ```lm2
  document\schema\libxml2\xmlSchematronSetValidStructuredErrors(input_ctxt input_serror input_ctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Установите callback структурированной ошибки

  </details>

  **Реализация C:** [schematron.c:1685](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fschematron.c&lang=ru#line-1685)

  Источник: [schematron.c:1677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fschematron.c&lang=ru#line-1677) · [schematron.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fschematron.h&lang=ru#line-108) · [Адаптер LMX: document.lm2:101630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101630)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_01ec6a7ac55c6010).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Schematron](https://ru.wikipedia.org/wiki/Schematron) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchematronValidateDoc`](../../docs/core_catalog/bindings/document.lm2#L101625)

  Проверка instance дерева на соответствие схематрону

  **Результат:** 0 в случае успеха, -1 в случае внутренней ошибки и счетчик ошибок в противном случае.

  **Форма вызова [`xmlSchematronValidateDoc`](../../docs/core_catalog/bindings/document.lm2#L101625):**

  ```lm2
  document\schema\libxml2\xmlSchematronValidateDoc(input_ctxt input_instance)
  ```

  **Реализация C:** [schematron.c:1921](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fschematron.c&lang=ru#line-1921)

  Источник: [schematron.c:1912](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fschematron.c&lang=ru#line-1912) · [schematron.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fschematron.h&lang=ru#line-143) · [Адаптер LMX: document.lm2:101616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101616)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_783dcad9f34b268b).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Schematron](https://ru.wikipedia.org/wiki/Schematron) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

<a id="purpose-types"></a>
## Типы и ограничения

Типы XML Schema задают допустимое лексическое представление, диапазоны и ограничения значений. Преобразование, сравнение и обработка пробелов выполняются по правилам выбранного типа.

| Аргументы | Назначение и использование |
| --- | --- |
| `node`, `cur` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `val`, `type`, `value`, `x`, `y`, `name`, `ns`, `retValue` | Schema-значения и их правила пробелов либо имя типа с namespace. RetValue получает результат сравнения/преобразования. |

- [`document\schema\xmlRelaxNGCleanupTypes`](../../docs/core_catalog/bindings/document.lm2#L101682)

  Очистите библиотеку type схем по умолчанию, связанную с RelaxNG.

  **Форма вызова [`xmlRelaxNGCleanupTypes`](../../docs/core_catalog/bindings/document.lm2#L101682):**

  ```lm2
  document\schema\libxml2\xmlRelaxNGCleanupTypes()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарела: эта function станет частной. Вызовите #xmlCleanupParser, чтобы освободить глобальное состояние, но увидите там предупреждения. #xmlCleanupParser следует вызывать только один раз при выходе из программы. В большинстве случаев у вас вообще нет function очистки вызовов.

  </details>

  **Реализация C:** [relaxng.c:2768](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Frelaxng.c&lang=ru#line-2768)

  Источник: [relaxng.c:2758](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Frelaxng.c&lang=ru#line-2758) · [relaxng.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Frelaxng.h&lang=ru#line-122) · [Адаптер LMX: document.lm2:101676](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101676)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_e750a8b94b8658b0).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: RELAX NG](https://ru.wikipedia.org/wiki/RELAX_NG) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlRelaxNGInitTypes`](../../docs/core_catalog/bindings/document.lm2#L101698)

  Инициализируйте библиотеки type по умолчанию.

  **Результат:** 0 в случае успеха и -1 в случае ошибки.

  **Форма вызова [`xmlRelaxNGInitTypes`](../../docs/core_catalog/bindings/document.lm2#L101698):**

  ```lm2
  document\schema\libxml2\xmlRelaxNGInitTypes()
  ```

  **Реализация C:** [relaxng.c:2726](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Frelaxng.c&lang=ru#line-2726)

  Источник: [relaxng.c:2720](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Frelaxng.c&lang=ru#line-2720) · [relaxng.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Frelaxng.h&lang=ru#line-119) · [Адаптер LMX: document.lm2:101691](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101691)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_c266593ee88a69c7).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: RELAX NG](https://ru.wikipedia.org/wiki/RELAX_NG) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaCleanupTypes`](../../docs/core_catalog/bindings/document.lm2#L101688)

  Очистите библиотеку type схем XML по умолчанию.

  **Форма вызова [`xmlSchemaCleanupTypes`](../../docs/core_catalog/bindings/document.lm2#L101688):**

  ```lm2
  document\schema\libxml2\xmlSchemaCleanupTypes()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарела: эта function станет частной. Вызовите #xmlCleanupParser, чтобы освободить глобальное состояние, но увидите там предупреждения. #xmlCleanupParser следует вызывать только один раз при выходе из программы. В большинстве случаев вам вообще не нужно вызывать function очистки.

  </details>

  **Реализация C:** [xmlschemastypes.c:895](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=ru#line-895)

  Источник: [xmlschemastypes.c:885](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=ru#line-885) · [xmlschemastypes.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlschemastypes.h&lang=ru#line-43) · [Адаптер LMX: document.lm2:101676](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101676)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_0a203e8a1fb13b25).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML Schema (W3C)](https://ru.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaCollapseString`](../../docs/core_catalog/bindings/document.lm2#L101763)

  Удаляет и нормализует пробелы в string

  **Результат:** новую string или NULL, если никаких изменений не требуется.

  **Форма вызова [`xmlSchemaCollapseString`](../../docs/core_catalog/bindings/document.lm2#L101763):**

  ```lm2
  document\schema\libxml2\xmlSchemaCollapseString(input_value)
  ```

  **Реализация C:** [xmlschemastypes.c:2242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=ru#line-2242)

  Источник: [xmlschemastypes.c:2235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=ru#line-2235) · [xmlschemastypes.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlschemastypes.h&lang=ru#line-95) · [Адаптер LMX: document.lm2:101756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101756)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_94172934eebdea9a).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML Schema (W3C)](https://ru.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaCompareValues`](../../docs/core_catalog/bindings/document.lm2#L102054)

  Сравните значения 2

  **Результат:** -1, если x < y, 0, если x == y, 1, если x > y, 2, если x <> y, и -2 в случае ошибки.

  **Форма вызова [`xmlSchemaCompareValues`](../../docs/core_catalog/bindings/document.lm2#L102054):**

  ```lm2
  document\schema\libxml2\xmlSchemaCompareValues(input_x input_y)
  ```

  **Реализация C:** [xmlschemastypes.c:5102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=ru#line-5102)

  Источник: [xmlschemastypes.c:5093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=ru#line-5093) · [xmlschemastypes.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlschemastypes.h&lang=ru#line-80) · [Адаптер LMX: document.lm2:102046](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102046)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_5e219db7e407ef5e).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML Schema (W3C)](https://ru.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaCompareValuesWhtsp`](../../docs/core_catalog/bindings/document.lm2#L101437)

  Сравните значения 2

  **Результат:** -1, если x < y, 0, если x == y, 1, если x > y, 2, если x <> y, и -2 в случае ошибки.

  **Форма вызова [`xmlSchemaCompareValuesWhtsp`](../../docs/core_catalog/bindings/document.lm2#L101437):**

  ```lm2
  document\schema\libxml2\xmlSchemaCompareValuesWhtsp(input_x input_xws input_y input_yws)
  ```

  **Реализация C:** [xmlschemastypes.c:5136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=ru#line-5136)

  Источник: [xmlschemastypes.c:5125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=ru#line-5125) · [xmlschemastypes.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlschemastypes.h&lang=ru#line-144) · [Адаптер LMX: document.lm2:101424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101424)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_d673e545b104bd0e).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML Schema (W3C)](https://ru.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaCopyValue`](../../docs/core_catalog/bindings/document.lm2#L102000)

  Копирует предварительно вычисленное значение. Это дублирует любую string внутри.

  **Результат:** копия или NULL, если копия для datatype не реализована.

  **Форма вызова [`xmlSchemaCopyValue`](../../docs/core_catalog/bindings/document.lm2#L102000):**

  ```lm2
  document\schema\libxml2\xmlSchemaCopyValue(input_val)
  ```

  **Реализация C:** [xmlschemastypes.c:3820](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=ru#line-3820)

  Источник: [xmlschemastypes.c:3813](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=ru#line-3813) · [xmlschemastypes.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlschemastypes.h&lang=ru#line-149) · [Адаптер LMX: document.lm2:101993](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101993)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_e1c53c7b44a373b1).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML Schema (W3C)](https://ru.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaFreeType`](../../docs/core_catalog/bindings/document.lm2#L101965)

  Освободите structure type схемы.

  **Форма вызова [`xmlSchemaFreeType`](../../docs/core_catalog/bindings/document.lm2#L101965):**

  ```lm2
  document\schema\libxml2\xmlSchemaFreeType(input_type)
  ```

  **Реализация C:** [xmlschemas.c:3902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=ru#line-3902)

  Источник: [xmlschemas.c:3896](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=ru#line-3896) · [schemasInternals.h:797](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FschemasInternals.h&lang=ru#line-797) · [Адаптер LMX: document.lm2:101960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101960)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_43b21c758f6fd9c6).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: XML Schema (W3C)](https://ru.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaFreeValue`](../../docs/core_catalog/bindings/document.lm2#L102031)

  Очистите библиотеку type схем XML по умолчанию.

  **Форма вызова [`xmlSchemaFreeValue`](../../docs/core_catalog/bindings/document.lm2#L102031):**

  ```lm2
  document\schema\libxml2\xmlSchemaFreeValue(input_val)
  ```

  **Реализация C:** [xmlschemastypes.c:1252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=ru#line-1252)

  Источник: [xmlschemastypes.c:1246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=ru#line-1246) · [xmlschemastypes.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlschemastypes.h&lang=ru#line-69) · [Адаптер LMX: document.lm2:102026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102026)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_aa0dca43c14f4556).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: XML Schema (W3C)](https://ru.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaGetBuiltInListSimpleTypeItemType`](../../docs/core_catalog/bindings/document.lm2#L101956)

  function поиска

  **Результат:** type элемента `type`, определенный встроенной иерархией datatype XML Часть схемы 2: datatype, или NULL в случае ошибки.

  **Форма вызова [`xmlSchemaGetBuiltInListSimpleTypeItemType`](../../docs/core_catalog/bindings/document.lm2#L101956):**

  ```lm2
  document\schema\libxml2\xmlSchemaGetBuiltInListSimpleTypeItemType(input_type)
  ```

  **Реализация C:** [xmlschemastypes.c:1340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=ru#line-1340)

  Источник: [xmlschemastypes.c:1332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=ru#line-1332) · [xmlschemastypes.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlschemastypes.h&lang=ru#line-83) · [Адаптер LMX: document.lm2:101948](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101948)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_27bb69b2e78c545f).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML Schema (W3C)](https://ru.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaGetBuiltInType`](../../docs/core_catalog/bindings/document.lm2#L102159)

  Предоставляет структуру type для встроенного type по его идентификатору type.

  **Результат:** type, если он найден, в противном случае NULL.

  **Форма вызова [`xmlSchemaGetBuiltInType`](../../docs/core_catalog/bindings/document.lm2#L102159):**

  ```lm2
  document\schema\libxml2\xmlSchemaGetBuiltInType(input_type)
  ```

  <a id="worked-capi_89e01b4a04e47617"></a>
  **Пример на LMX · `xmlSchemaGetBuiltInType`**

  Сохраним адрес, возвращённый `xmlSchemaGetBuiltInType`, и проверим его перед обращением к данным.

  ```lm2
  address :@document\schema\libxml2\xmlSchemaType document\schema\libxml2\xmlSchemaGetBuiltInType(givenType)
  hasAddress :int (address != 0)
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация C:** [xmlschemastypes.c:990](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=ru#line-990)

  Источник: [xmlschemastypes.c:982](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=ru#line-982) · [xmlschemastypes.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlschemastypes.h&lang=ru#line-90) · [Адаптер LMX: document.lm2:102152](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102152)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_89e01b4a04e47617).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML Schema (W3C)](https://ru.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaGetCanonValue`](../../docs/core_catalog/bindings/document.lm2#L101403)

  Получите каноническое лексическое представление значения. Вызывающий должен передать FREE возвращенный retValue.

  **Результат:** 0, если значение можно построить, 1, если type значения еще не поддерживается, и -1 в случае ошибок API.

  **Форма вызова [`xmlSchemaGetCanonValue`](../../docs/core_catalog/bindings/document.lm2#L101403):**

  ```lm2
  document\schema\libxml2\xmlSchemaGetCanonValue(input_val input_retValue)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  предупреждение: некоторые type значений еще не поддерживаются, в результате чего `retValue` "???".

  TODO: XML Schema 1.0 не определяет канонические представления.
  для: длительность, gYearMonth, gYear, gMonthDay, gMonth, gDay,
  anyURI, QName, NOTATION. Это будет исправлено в схеме XML 1.1.

  </details>

  **Реализация C:** [xmlschemastypes.c:5764](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=ru#line-5764)

  Источник: [xmlschemastypes.c:5746](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=ru#line-5746) · [xmlschemastypes.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlschemastypes.h&lang=ru#line-119) · [Адаптер LMX: document.lm2:101394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101394)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_802cdda1c3bd3edf).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML Schema (W3C)](https://ru.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaGetCanonValueWhtsp`](../../docs/core_catalog/bindings/document.lm2#L101419)

  Получите каноническое представление значения. Вызывающая сторона должна освободить возвращенный `retValue`.

  **Результат:** 0, если значение можно построить, 1, если type значения еще не поддерживается, и -1 в случае ошибок API.

  **Форма вызова [`xmlSchemaGetCanonValueWhtsp`](../../docs/core_catalog/bindings/document.lm2#L101419):**

  ```lm2
  document\schema\libxml2\xmlSchemaGetCanonValueWhtsp(input_val input_retValue input_ws)
  ```

  **Реализация C:** [xmlschemastypes.c:6094](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=ru#line-6094)

  Источник: [xmlschemastypes.c:6083](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=ru#line-6083) · [xmlschemastypes.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlschemastypes.h&lang=ru#line-122) · [Адаптер LMX: document.lm2:101408](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101408)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_ff272741ab669c63).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML Schema (W3C)](https://ru.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaGetPredefinedType`](../../docs/core_catalog/bindings/document.lm2#L101728)

  Найдите type в библиотеке type схем XML по умолчанию.

  **Результат:** type, если найден, NULL в противном случае

  **Форма вызова [`xmlSchemaGetPredefinedType`](../../docs/core_catalog/bindings/document.lm2#L101728):**

  ```lm2
  document\schema\libxml2\xmlSchemaGetPredefinedType(input_name input_ns)
  ```

  **Реализация C:** [xmlschemastypes.c:1324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=ru#line-1324)

  Источник: [xmlschemastypes.c:1316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=ru#line-1316) · [xmlschemastypes.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlschemastypes.h&lang=ru#line-45) · [Адаптер LMX: document.lm2:101720](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101720)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_1cde81a926e1f17c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML Schema (W3C)](https://ru.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaGetValType`](../../docs/core_catalog/bindings/document.lm2#L102042)

  Аксессор для type значения

  **Результат:** xmlSchemaValType значения

  **Форма вызова [`xmlSchemaGetValType`](../../docs/core_catalog/bindings/document.lm2#L102042):**

  ```lm2
  document\schema\libxml2\xmlSchemaGetValType(input_val)
  ```

  **Реализация C:** [xmlschemastypes.c:6141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=ru#line-6141)

  Источник: [xmlschemastypes.c:6134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=ru#line-6134) · [xmlschemastypes.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlschemastypes.h&lang=ru#line-151) · [Адаптер LMX: document.lm2:102035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102035)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_0dc64a40ccf0a28b).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML Schema (W3C)](https://ru.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaInitTypes`](../../docs/core_catalog/bindings/document.lm2#L101705)

  Инициализируйте библиотеку type схем XML по умолчанию.

  **Результат:** 0 в случае успеха, -1 в случае ошибки.

  **Форма вызова [`xmlSchemaInitTypes`](../../docs/core_catalog/bindings/document.lm2#L101705):**

  ```lm2
  document\schema\libxml2\xmlSchemaInitTypes()
  ```

  **Реализация C:** [xmlschemastypes.c:538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=ru#line-538)

  Источник: [xmlschemastypes.c:532](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=ru#line-532) · [xmlschemastypes.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlschemastypes.h&lang=ru#line-40) · [Адаптер LMX: document.lm2:101691](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101691)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_437635a7a039b9d4).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML Schema (W3C)](https://ru.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaNewNOTATIONValue`](../../docs/core_catalog/bindings/document.lm2#L101740)

  Выделите новое значение NOTATION. Указанные значения потребляются и освобождаются вместе со структурой.

  **Результат:** pointer на новое значение или NULL в случае ошибки

  **Форма вызова [`xmlSchemaNewNOTATIONValue`](../../docs/core_catalog/bindings/document.lm2#L101740):**

  ```lm2
  document\schema\libxml2\xmlSchemaNewNOTATIONValue(input_name input_ns)
  ```

  **Реализация C:** [xmlschemastypes.c:1208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=ru#line-1208)

  Источник: [xmlschemastypes.c:1199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=ru#line-1199) · [xmlschemastypes.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlschemastypes.h&lang=ru#line-138) · [Адаптер LMX: document.lm2:101732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101732)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_309a8e8807960219).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: XML Schema (W3C)](https://ru.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaNewQNameValue`](../../docs/core_catalog/bindings/document.lm2#L101752)

  Выделите новое значение QName. Указанные значения потребляются и освобождаются вместе со структурой.

  **Результат:** pointer на новое значение или NULL в случае ошибки.

  **Форма вызова [`xmlSchemaNewQNameValue`](../../docs/core_catalog/bindings/document.lm2#L101752):**

  ```lm2
  document\schema\libxml2\xmlSchemaNewQNameValue(input_namespaceName input_localName)
  ```

  **Реализация C:** [xmlschemastypes.c:1232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=ru#line-1232)

  Источник: [xmlschemastypes.c:1223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=ru#line-1223) · [xmlschemastypes.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlschemastypes.h&lang=ru#line-141) · [Адаптер LMX: document.lm2:101744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101744)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_4da6715fa6b2620e).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: XML Schema (W3C)](https://ru.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaNewStringValue`](../../docs/core_catalog/bindings/document.lm2#L101672)

  Выделите новое значение простого type. type может быть XML_SCHEMAS_STRING. предупреждение: это предназначено для расширения для других строковых type. Нам это нужно и для anySimpleType. Данное значение потребляется и освобождается вместе со структурой.

  **Результат:** pointer на новое значение или NULL в случае ошибки

  **Форма вызова [`xmlSchemaNewStringValue`](../../docs/core_catalog/bindings/document.lm2#L101672):**

  ```lm2
  document\schema\libxml2\xmlSchemaNewStringValue(input_type input_value)
  ```

  **Реализация C:** [xmlschemastypes.c:1182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=ru#line-1182)

  Источник: [xmlschemastypes.c:1170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=ru#line-1170) · [xmlschemastypes.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlschemastypes.h&lang=ru#line-135) · [Адаптер LMX: document.lm2:101661](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101661)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_3b46f3027f6f5d6b).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: XML Schema (W3C)](https://ru.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaValPredefTypeNode`](../../docs/core_catalog/bindings/document.lm2#L101338)

  Убедитесь, что значение соответствует лексическому пространству предопределенного type. если true, значение вычисляется и возвращается в формате `val`.

  **Результат:** 0, если это подтверждается, в противном случае положительный error code и -1 в случае внутренней ошибки или ошибки API.

  **Форма вызова [`xmlSchemaValPredefTypeNode`](../../docs/core_catalog/bindings/document.lm2#L101338):**

  ```lm2
  document\schema\libxml2\xmlSchemaValPredefTypeNode(input_type input_value input_val input_node)
  ```

  **Реализация C:** [xmlschemastypes.c:3631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=ru#line-3631)

  Источник: [xmlschemastypes.c:3619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=ru#line-3619) · [xmlschemastypes.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlschemastypes.h&lang=ru#line-52) · [Адаптер LMX: document.lm2:101324](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101324)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_d96f6490962e840d).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML Schema (W3C)](https://ru.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaValPredefTypeNodeNoNorm`](../../docs/core_catalog/bindings/document.lm2#L101349)

  Убедитесь, что значение соответствует лексическому пространству предопределенного type. если true, значение вычисляется и возвращается в формате `val`. Этот метод применяет любую нормализацию к значению.

  **Результат:** 0, если это подтверждается, в противном случае положительный error code и -1 в случае внутренней ошибки или ошибки API.

  **Форма вызова [`xmlSchemaValPredefTypeNodeNoNorm`](../../docs/core_catalog/bindings/document.lm2#L101349):**

  ```lm2
  document\schema\libxml2\xmlSchemaValPredefTypeNodeNoNorm(input_type input_value input_val input_node)
  ```

  **Реализация C:** [xmlschemastypes.c:3650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=ru#line-3650)

  Источник: [xmlschemastypes.c:3637](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=ru#line-3637) · [xmlschemastypes.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlschemastypes.h&lang=ru#line-114) · [Адаптер LMX: document.lm2:101324](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101324)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_a36051951b074956).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML Schema (W3C)](https://ru.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaValueAppend`](../../docs/core_catalog/bindings/document.lm2#L101989)

  Добавляет следующий одноуровневый элемент к списку вычисленных значений.

  **Результат:** 0 в случае успеха и -1 в случае ошибок API.

  **Форма вызова [`xmlSchemaValueAppend`](../../docs/core_catalog/bindings/document.lm2#L101989):**

  ```lm2
  document\schema\libxml2\xmlSchemaValueAppend(input_prev input_cur)
  ```

  **Реализация C:** [xmlschemastypes.c:1101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=ru#line-1101)

  Источник: [xmlschemastypes.c:1093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=ru#line-1093) · [xmlschemastypes.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlschemastypes.h&lang=ru#line-126) · [Адаптер LMX: document.lm2:101981](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101981)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_6ec01718d2d8d342).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML Schema (W3C)](https://ru.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaValueGetAsBoolean`](../../docs/core_catalog/bindings/document.lm2#L102011)

  Аксессор для boolean значения вычисленного значения.

  **Результат:** 1, если истинно, и 0, если ложно или в случае ошибки. Хм.

  **Форма вызова [`xmlSchemaValueGetAsBoolean`](../../docs/core_catalog/bindings/document.lm2#L102011):**

  ```lm2
  document\schema\libxml2\xmlSchemaValueGetAsBoolean(input_val)
  ```

  **Реализация C:** [xmlschemastypes.c:1163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=ru#line-1163)

  Источник: [xmlschemastypes.c:1156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=ru#line-1156) · [xmlschemastypes.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlschemastypes.h&lang=ru#line-133) · [Адаптер LMX: document.lm2:102004](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102004)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_7db9c68f3ed1dd20).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML Schema (W3C)](https://ru.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaValueGetAsString`](../../docs/core_catalog/bindings/document.lm2#L102022)

  Аксессор для строкового значения вычисленного значения.

  **Результат:** строковое значение или NULL, если его не было, или при ошибках API.

  **Форма вызова [`xmlSchemaValueGetAsString`](../../docs/core_catalog/bindings/document.lm2#L102022):**

  ```lm2
  document\schema\libxml2\xmlSchemaValueGetAsString(input_val)
  ```

  **Реализация C:** [xmlschemastypes.c:1132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=ru#line-1132)

  Источник: [xmlschemastypes.c:1124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=ru#line-1124) · [xmlschemastypes.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlschemastypes.h&lang=ru#line-131) · [Адаптер LMX: document.lm2:102015](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102015)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_000b46813ed28197).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML Schema (W3C)](https://ru.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaValueGetNext`](../../docs/core_catalog/bindings/document.lm2#L101977)

  Аксессор для следующего одноуровневого элемента списка вычисляемых значений.

  **Результат:** следующее значение или NULL, если его не было, или по API ошибки.

  **Форма вызова [`xmlSchemaValueGetNext`](../../docs/core_catalog/bindings/document.lm2#L101977):**

  ```lm2
  document\schema\libxml2\xmlSchemaValueGetNext(input_cur)
  ```

  **Реализация C:** [xmlschemastypes.c:1117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=ru#line-1117)

  Источник: [xmlschemastypes.c:1109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=ru#line-1109) · [xmlschemastypes.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlschemastypes.h&lang=ru#line-129) · [Адаптер LMX: document.lm2:101970](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101970)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_b9c7d1e63cbd146f).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML Schema (W3C)](https://ru.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaWhiteSpaceReplace`](../../docs/core_catalog/bindings/document.lm2#L101770)

  Заменяет 0xd, 0x9 и 0xa пробелом.

  **Результат:** новую string или NULL, если никаких изменений не требуется.

  **Форма вызова [`xmlSchemaWhiteSpaceReplace`](../../docs/core_catalog/bindings/document.lm2#L101770):**

  ```lm2
  document\schema\libxml2\xmlSchemaWhiteSpaceReplace(input_value)
  ```

  **Реализация C:** [xmlschemastypes.c:2209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=ru#line-2209)

  Источник: [xmlschemastypes.c:2202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=ru#line-2202) · [xmlschemastypes.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlschemastypes.h&lang=ru#line-97) · [Адаптер LMX: document.lm2:101756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101756)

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

- [`document\schema\xmlRelaxNGDump`](../../docs/core_catalog/bindings/document.lm2#L100953)

  Выгрузить structure RelaxNG обратно.

  **Форма вызова [`xmlRelaxNGDump`](../../docs/core_catalog/bindings/document.lm2#L100953):**

  ```lm2
  document\schema\libxml2\xmlRelaxNGDump(input_output input_schema)
  ```

  **Реализация C:** [relaxng.c:7703](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Frelaxng.c&lang=ru#line-7703)

  Источник: [relaxng.c:7696](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Frelaxng.c&lang=ru#line-7696) · [relaxng.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Frelaxng.h&lang=ru#line-170) · [Адаптер LMX: document.lm2:100946](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100946)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_985e1eebc65abd8e).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: RELAX NG](https://ru.wikipedia.org/wiki/RELAX_NG) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlRelaxNGDumpTree`](../../docs/core_catalog/bindings/document.lm2#L100960)

  Дамп преобразованного дерева RelaxNG.

  **Форма вызова [`xmlRelaxNGDumpTree`](../../docs/core_catalog/bindings/document.lm2#L100960):**

  ```lm2
  document\schema\libxml2\xmlRelaxNGDumpTree(input_output input_schema)
  ```

  **Реализация C:** [relaxng.c:7735](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Frelaxng.c&lang=ru#line-7735)

  Источник: [relaxng.c:7728](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Frelaxng.c&lang=ru#line-7728) · [relaxng.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Frelaxng.h&lang=ru#line-175) · [Адаптер LMX: document.lm2:100946](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100946)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_0103a760fd24d36a).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: RELAX NG](https://ru.wikipedia.org/wiki/RELAX_NG) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlRelaxNGFree`](../../docs/core_catalog/bindings/document.lm2#L101828)

  Освободите structure RelaxNG.

  **Форма вызова [`xmlRelaxNGFree`](../../docs/core_catalog/bindings/document.lm2#L101828):**

  ```lm2
  document\schema\libxml2\xmlRelaxNGFree(input_schema)
  ```

  **Реализация C:** [relaxng.c:751](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Frelaxng.c&lang=ru#line-751)

  Источник: [relaxng.c:745](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Frelaxng.c&lang=ru#line-745) · [relaxng.h:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Frelaxng.h&lang=ru#line-167) · [Адаптер LMX: document.lm2:101823](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101823)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_c54e1fb7dade3ff3).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: RELAX NG](https://ru.wikipedia.org/wiki/RELAX_NG) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlRelaxNGSetResourceLoader`](../../docs/core_catalog/bindings/document.lm2#L101020)

  Установите callback, используемую для загрузки внешних ресурсов.

  **Форма вызова [`xmlRelaxNGSetResourceLoader`](../../docs/core_catalog/bindings/document.lm2#L101020):**

  ```lm2
  document\schema\libxml2\xmlRelaxNGSetResourceLoader(input_ctxt input_loader input_vctxt)
  ```

  **Реализация C:** [relaxng.c:7506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Frelaxng.c&lang=ru#line-7506)

  Источник: [relaxng.c:7498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Frelaxng.c&lang=ru#line-7498) · [relaxng.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Frelaxng.h&lang=ru#line-161) · [Адаптер LMX: document.lm2:101011](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101011)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_141937968467cf93).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: RELAX NG](https://ru.wikipedia.org/wiki/RELAX_NG) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaDump`](../../docs/core_catalog/bindings/document.lm2#L100972)

  Дамп structure схемы.

  **Форма вызова [`xmlSchemaDump`](../../docs/core_catalog/bindings/document.lm2#L100972):**

  ```lm2
  document\schema\libxml2\xmlSchemaDump(input_output input_schema)
  ```

  **Реализация C:** [xmlschemas.c:4437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=ru#line-4437)

  Источник: [xmlschemas.c:4430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=ru#line-4430) · [xmlschemas.h:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlschemas.h&lang=ru#line-171) · [Адаптер LMX: document.lm2:100965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-100965)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_12d9b63627f4c62a).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML Schema (W3C)](https://ru.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaFree`](../../docs/core_catalog/bindings/document.lm2#L101887)

  Освободите structure схемы.

  **Форма вызова [`xmlSchemaFree`](../../docs/core_catalog/bindings/document.lm2#L101887):**

  ```lm2
  document\schema\libxml2\xmlSchemaFree(input_schema)
  ```

  **Реализация C:** [xmlschemas.c:4043](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=ru#line-4043)

  Источник: [xmlschemas.c:4037](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=ru#line-4037) · [xmlschemas.h:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlschemas.h&lang=ru#line-168) · [Адаптер LMX: document.lm2:101882](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101882)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_3d03f0a384df2353).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: XML Schema (W3C)](https://ru.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaFreeWildcard`](../../docs/core_catalog/bindings/document.lm2#L102103)

  Освобождает structure подстановочных знаков.

  **Форма вызова [`xmlSchemaFreeWildcard`](../../docs/core_catalog/bindings/document.lm2#L102103):**

  ```lm2
  document\schema\libxml2\xmlSchemaFreeWildcard(input_wildcard)
  ```

  **Реализация C:** [xmlschemas.c:3751](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=ru#line-3751)

  Источник: [xmlschemas.c:3745](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=ru#line-3745) · [schemasInternals.h:798](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FschemasInternals.h&lang=ru#line-798) · [Адаптер LMX: document.lm2:102098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102098)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_fa1d585976e79765).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: XML Schema (W3C)](https://ru.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaSAXPlug`](../../docs/core_catalog/bindings/document.lm2#L101495)

  Подключите уровень проверки на основе SAX к потоку событий синтаксического анализа SAX. Исходные данные `saxptr` и `dataptr` заменяются новыми pointer, но вызовы исходных данных сохранятся.

  **Результат:** pointer на structure данных, необходимую для отключения уровня проверки, или NULL в случае ошибок.

  **Форма вызова [`xmlSchemaSAXPlug`](../../docs/core_catalog/bindings/document.lm2#L101495):**

  ```lm2
  document\schema\libxml2\xmlSchemaSAXPlug(input_ctxt input_sax input_user_data)
  ```

  **Реализация C:** [xmlschemas.c:28114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=ru#line-28114)

  Источник: [xmlschemas.c:28102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=ru#line-28102) · [xmlschemas.h:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlschemas.h&lang=ru#line-231) · [Адаптер LMX: document.lm2:101483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101483)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_faf3c475d9daec57).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML Schema (W3C)](https://ru.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaSAXUnplug`](../../docs/core_catalog/bindings/document.lm2#L101943)

  Отключите уровень проверки на основе SAX в потоке событий синтаксического анализа SAX. Исходные pointer, использованные при вызове, восстанавливаются.

  **Результат:** 0 в случае успеха и -1 в случае неудачи.

  **Форма вызова [`xmlSchemaSAXUnplug`](../../docs/core_catalog/bindings/document.lm2#L101943):**

  ```lm2
  document\schema\libxml2\xmlSchemaSAXUnplug(input_plug)
  ```

  <a id="worked-capi_2f8220b82ed3aae4"></a>
  **Пример на LMX · `xmlSchemaSAXUnplug`**

  Сверим ответ `xmlSchemaSAXUnplug` с контрольным значением `expected` того же типа.

  ```lm2
  int:
      observed := document\schema\libxml2\xmlSchemaSAXUnplug(plug)
      matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация C:** [xmlschemas.c:28254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=ru#line-28254)

  Источник: [xmlschemas.c:28246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=ru#line-28246) · [xmlschemas.h:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlschemas.h&lang=ru#line-235) · [Адаптер LMX: document.lm2:101935](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101935)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_2f8220b82ed3aae4).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML Schema (W3C)](https://ru.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaSetResourceLoader`](../../docs/core_catalog/bindings/document.lm2#L101257)

  Зарегистрируйте callback, которая будет вызываться для загрузки документов или внешних объектов.

  **Форма вызова [`xmlSchemaSetResourceLoader`](../../docs/core_catalog/bindings/document.lm2#L101257):**

  ```lm2
  document\schema\libxml2\xmlSchemaSetResourceLoader(input_ctxt input_loader input_data)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  с: 2.14.0

  </details>

  **Реализация C:** [xmlschemas.c:21058](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=ru#line-21058)

  Источник: [xmlschemas.c:21048](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=ru#line-21048) · [xmlschemas.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlschemas.h&lang=ru#line-159) · [Адаптер LMX: document.lm2:101248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-101248)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_52d231474efe2021).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML Schema (W3C)](https://ru.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchematronFree`](../../docs/core_catalog/bindings/document.lm2#L102113)

  Освободите structure Schematron.

  **Форма вызова [`xmlSchematronFree`](../../docs/core_catalog/bindings/document.lm2#L102113):**

  ```lm2
  document\schema\libxml2\xmlSchematronFree(input_schema)
  ```

  **Реализация C:** [schematron.c:609](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fschematron.c&lang=ru#line-609)

  Источник: [schematron.c:603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fschematron.c&lang=ru#line-603) · [schematron.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fschematron.h&lang=ru#line-107) · [Адаптер LMX: document.lm2:102108](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-102108)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_9f58a1ff38960f93).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Schematron](https://ru.wikipedia.org/wiki/Schematron) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

[Все группы операторов](../operators.ru.md)
