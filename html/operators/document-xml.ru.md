# Документы XML

Документы XML — библиотеки Apache APR-util и libxml2.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\xml`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| libxml2 | [Справка](../../docs/core_catalog/bindings/scientific_formats_libxml2.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L107329) | Разбор, создание и изменение XML, поиск XPath и проверка документов. |

## Операции по назначению

| Раздел | Операций |
| --- | ---: |
| [Разбор XML и SAX](document-xml--parsing.ru.md) | 239 |
| [Потоковое чтение](document-xml--read.ru.md) | 83 |
| [Узлы, атрибуты и дерево](document-xml--tree.ru.md) | 171 |
| [Текст, кодировки и URI](document-xml--strings.ru.md) | 72 |
| [DTD и проверка документа](document-xml--validation.ru.md) | 134 |
| [Каталоги и внешние ресурсы](document-xml--catalogs.ru.md) | 94 |
| [Потоковая запись и сериализация](document-xml--write.ru.md) | 122 |
| [Память, ошибки и параметры](document-xml--utilities.ru.md) | 75 |

## Содержание

- [Шаблоны, регулярные выражения и автоматы](#purpose-patterns)
- [Получение внешних документов](#purpose-network)
- [Ввод, вывод и буферы](#purpose-io)

<a id="purpose-patterns"></a>
## Шаблоны, регулярные выражения и автоматы

Pattern сопоставляет шаблон с узлами XML, а автоматы задают переходы между состояниями. Компиляция подготавливает представление для повторного сопоставления.

### Шаблон пути и потоковое сопоставление

| Аргументы | Назначение и использование |
| --- | --- |
| `reader`, `node` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `comp`, `stream`, `pattern`, `namespaces`, `name`, `ns`, `dict`, `flags` | Текст/скомпилированный шаблон пути и окружение namespace; stream хранит стек текущего пути, name/ns/nodeType описывают очередной узел. |

- [`document\xml\xmlFreePattern`](../../docs/core_catalog/bindings/document.lm2#L119642)

  Освободите memory, выделенную `comp`.

  **Форма вызова [`xmlFreePattern`](../../docs/core_catalog/bindings/document.lm2#L119642):**

  ```lm2
  document\xml\libxml2\xmlFreePattern(input_comp)
  ```

  **Реализация C:** [pattern.c:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fpattern.c&lang=ru#line-222)

  Источник: [pattern.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fpattern.c&lang=ru#line-216) · [pattern.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fpattern.h&lang=ru#line-45) · [Адаптер LMX: document.lm2:119637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-119637)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_b4104191c4ee0c99).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlFreePatternList`](../../docs/core_catalog/bindings/document.lm2#L119648)

  Освободить memory, выделенную всеми элементами `comp`

  **Форма вызова [`xmlFreePatternList`](../../docs/core_catalog/bindings/document.lm2#L119648):**

  ```lm2
  document\xml\libxml2\xmlFreePatternList(input_comp)
  ```

  **Реализация C:** [pattern.c:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fpattern.c&lang=ru#line-262)

  Источник: [pattern.c:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fpattern.c&lang=ru#line-256) · [pattern.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fpattern.h&lang=ru#line-48) · [Адаптер LMX: document.lm2:119637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-119637)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_f8c1573992f99c54).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlFreeStreamCtxt`](../../docs/core_catalog/bindings/document.lm2#L119783)

  Освободите context stream

  **Форма вызова [`xmlFreeStreamCtxt`](../../docs/core_catalog/bindings/document.lm2#L119783):**

  ```lm2
  document\xml\libxml2\xmlFreeStreamCtxt(input_stream)
  ```

  **Реализация C:** [pattern.c:1548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fpattern.c&lang=ru#line-1548)

  Источник: [pattern.c:1542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fpattern.c&lang=ru#line-1542) · [pattern.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fpattern.h&lang=ru#line-80) · [Адаптер LMX: document.lm2:119778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-119778)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_5990d4940586f60c).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlPatternCompileSafe`](../../docs/core_catalog/bindings/document.lm2#L110104)

  Составьте выкройку.

  **Результат:** 0 в случае успеха, 1 в случае ошибки, -1, если memory allocation не удалось.

  **Форма вызова [`xmlPatternCompileSafe`](../../docs/core_catalog/bindings/document.lm2#L110104):**

  ```lm2
  document\xml\libxml2\xmlPatternCompileSafe(input_pattern input_dict input_flags input_namespaces input_patternOut)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  с: 2.13.0

  </details>

  **Реализация C:** [pattern.c:2078](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fpattern.c&lang=ru#line-2078)

  Источник: [pattern.c:2065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fpattern.c&lang=ru#line-2065) · [pattern.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fpattern.h&lang=ru#line-56) · [Адаптер LMX: document.lm2:110089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-110089)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_11a959fa37667ee0).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlPatternFromRoot`](../../docs/core_catalog/bindings/document.lm2#L119601)

  Проверьте, нужно ли рассматривать узор от корня.

  **Результат:** 1, если истинно, 0, если ложно, и -1 в случае ошибки.

  **Форма вызова [`xmlPatternFromRoot`](../../docs/core_catalog/bindings/document.lm2#L119601):**

  ```lm2
  document\xml\libxml2\xmlPatternFromRoot(input_comp)
  ```

  **Реализация C:** [pattern.c:2345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fpattern.c&lang=ru#line-2345)

  Источник: [pattern.c:2338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fpattern.c&lang=ru#line-2338) · [pattern.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fpattern.h&lang=ru#line-76) · [Адаптер LMX: document.lm2:119594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-119594)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_c19eb807171847ae).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlPatternGetStreamCtxt`](../../docs/core_catalog/bindings/document.lm2#L119633)

  Получите context потоковой передачи для этого шаблона. Используйте #xmlFreeStreamCtxt, чтобы освободить context.

  **Результат:** pointer на context или NULL в случае неудачи

  **Форма вызова [`xmlPatternGetStreamCtxt`](../../docs/core_catalog/bindings/document.lm2#L119633):**

  ```lm2
  document\xml\libxml2\xmlPatternGetStreamCtxt(input_comp)
  ```

  **Реализация C:** [pattern.c:2242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fpattern.c&lang=ru#line-2242)

  Источник: [pattern.c:2234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fpattern.c&lang=ru#line-2234) · [pattern.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fpattern.h&lang=ru#line-78) · [Адаптер LMX: document.lm2:119626](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-119626)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_1bb57b191ff8cd26).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlPatternMatch`](../../docs/core_catalog/bindings/document.lm2#L114532)

  Проверьте, соответствует ли узел шаблону

  **Результат:** 1, если соответствует, 0, если нет, и -1 в случае сбоя.

  **Форма вызова [`xmlPatternMatch`](../../docs/core_catalog/bindings/document.lm2#L114532):**

  ```lm2
  document\xml\libxml2\xmlPatternMatch(input_comp input_node)
  ```

  **Реализация C:** [pattern.c:2218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fpattern.c&lang=ru#line-2218)

  Источник: [pattern.c:2210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fpattern.c&lang=ru#line-2210) · [pattern.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fpattern.h&lang=ru#line-62) · [Адаптер LMX: document.lm2:114523](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-114523)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_504adcf6dcf62f37).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlPatternMaxDepth`](../../docs/core_catalog/bindings/document.lm2#L119608)

  Проверьте максимальную глубину, достижимую по шаблону

  **Результат:** -2, если нет предела (с использованием //), в противном случае — глубина, и -1 в случае ошибки.

  **Форма вызова [`xmlPatternMaxDepth`](../../docs/core_catalog/bindings/document.lm2#L119608):**

  ```lm2
  document\xml\libxml2\xmlPatternMaxDepth(input_comp)
  ```

  <a id="worked-capi_39c96492762a0ae4"></a>
  **Пример на LMX · `xmlPatternMaxDepth`**

  Сравним результат `xmlPatternMaxDepth` с порогом 16, включая саму границу.

  ```lm2
  int: measured := document\xml\libxml2\xmlPatternMaxDepth(comp)
  int: atLeast16 := measured >= 16
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  **Реализация C:** [pattern.c:2297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fpattern.c&lang=ru#line-2297)

  Источник: [pattern.c:2289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fpattern.c&lang=ru#line-2289) · [pattern.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fpattern.h&lang=ru#line-72) · [Адаптер LMX: document.lm2:119594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-119594)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_39c96492762a0ae4).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlPatternMinDepth`](../../docs/core_catalog/bindings/document.lm2#L119615)

  Проверьте минимальную глубину, достижимую по шаблону, 0 означает / или . являются частью набора.

  **Результат:** -1 в случае ошибки в противном случае глубина,

  **Форма вызова [`xmlPatternMinDepth`](../../docs/core_catalog/bindings/document.lm2#L119615):**

  ```lm2
  document\xml\libxml2\xmlPatternMinDepth(input_comp)
  ```

  **Реализация C:** [pattern.c:2322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fpattern.c&lang=ru#line-2322)

  Источник: [pattern.c:2314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fpattern.c&lang=ru#line-2314) · [pattern.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fpattern.h&lang=ru#line-74) · [Адаптер LMX: document.lm2:119594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-119594)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_fff975d22ba69cf6).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlPatternStreamable`](../../docs/core_catalog/bindings/document.lm2#L119622)

  Проверьте, является ли шаблон потоковым, т. е. #xmlPatternGetStreamCtxt должен работать.

  **Результат:** 1, если доступна потоковая передача, 0, если нет, и -1 в случае ошибки.

  **Форма вызова [`xmlPatternStreamable`](../../docs/core_catalog/bindings/document.lm2#L119622):**

  ```lm2
  document\xml\libxml2\xmlPatternStreamable(input_comp)
  ```

  **Реализация C:** [pattern.c:2278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fpattern.c&lang=ru#line-2278)

  Источник: [pattern.c:2270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fpattern.c&lang=ru#line-2270) · [pattern.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fpattern.h&lang=ru#line-70) · [Адаптер LMX: document.lm2:119594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-119594)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_a2945aa41b65f53f).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlPatterncompile`](../../docs/core_catalog/bindings/document.lm2#L110084)

  Составьте выкройку.

  **Результат:** скомпилированная форма паттерна или NULL в случае ошибки

  **Форма вызова [`xmlPatterncompile`](../../docs/core_catalog/bindings/document.lm2#L110084):**

  ```lm2
  document\xml\libxml2\xmlPatterncompile(input_pattern input_dict input_flags input_namespaces)
  ```

  **Реализация C:** [pattern.c:2203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fpattern.c&lang=ru#line-2203)

  Источник: [pattern.c:2193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fpattern.c&lang=ru#line-2193) · [pattern.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fpattern.h&lang=ru#line-51) · [Адаптер LMX: document.lm2:110071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-110071)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_f04d436c85b1fcb3).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlStreamPop`](../../docs/core_catalog/bindings/document.lm2#L119766)

  оттолкнуться на один уровень от stream.

  **Результат:** -1 в случае ошибки, 0 в противном случае.

  **Форма вызова [`xmlStreamPop`](../../docs/core_catalog/bindings/document.lm2#L119766):**

  ```lm2
  document\xml\libxml2\xmlStreamPop(input_stream)
  ```

  **Реализация C:** [pattern.c:2001](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fpattern.c&lang=ru#line-2001)

  Источник: [pattern.c:1994](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fpattern.c&lang=ru#line-1994) · [pattern.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fpattern.h&lang=ru#line-95) · [Адаптер LMX: document.lm2:119759](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-119759)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_a510e8c2c6d1e8c1).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlStreamPush`](../../docs/core_catalog/bindings/document.lm2#L114998)

  Вставляйте новые данные в stream. примечание: если вызов #xmlPatterncompile указывает на словарь, то ожидается, что string name и ns будут взяты из словаря. И `name`, и `ns`, будучи NULL, означают /, то есть корень документа. Это также может действовать как сброс. В противном случае function будет действовать так, как если бы ей был присвоен элемент-узел.

  **Результат:** -1 в случае ошибки, 1, если текущее состояние stream совпадает, и 0 в противном случае.

  **Форма вызова [`xmlStreamPush`](../../docs/core_catalog/bindings/document.lm2#L114998):**

  ```lm2
  document\xml\libxml2\xmlStreamPush(input_stream input_name input_ns)
  ```

  **Реализация C:** [pattern.c:1940](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fpattern.c&lang=ru#line-1940)

  Источник: [pattern.c:1925](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fpattern.c&lang=ru#line-1925) · [pattern.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fpattern.h&lang=ru#line-87) · [Адаптер LMX: document.lm2:114984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-114984)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_14727a8fbe2a029f).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlStreamPushAttr`](../../docs/core_catalog/bindings/document.lm2#L115007)

  Вставьте новые данные атрибутов в stream.

  **Результат:** -1 в случае ошибки, 1, если текущее состояние stream совпадает, и 0 в противном случае.

  **Форма вызова [`xmlStreamPushAttr`](../../docs/core_catalog/bindings/document.lm2#L115007):**

  ```lm2
  document\xml\libxml2\xmlStreamPushAttr(input_stream input_name input_ns)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Если вызов #xmlPatterncompile указывает на словарь, то ожидается, что string для `name` и `ns` будут взяты из словаря.

  И `name`, и `ns`, будучи NULL, означают корень документа.
  Это также может действовать как сброс. В противном случае function будет действовать так, как если бы ей был присвоен узел атрибута.

  </details>

  **Реализация C:** [pattern.c:1989](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fpattern.c&lang=ru#line-1989)

  Источник: [pattern.c:1971](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fpattern.c&lang=ru#line-1971) · [pattern.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fpattern.h&lang=ru#line-91) · [Адаптер LMX: document.lm2:114984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-114984)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_b6787248c3e97fb9).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlStreamPushNode`](../../docs/core_catalog/bindings/document.lm2#L115028)

  Вставляйте новые данные в stream. примечание: если вызов #xmlPatterncompile указывает на словарь, то ожидается, что string name и ns будут взяты из словаря. И `name`, и `ns`, будучи NULL, означают /, то есть корень документа. Это также может действовать как сброс. В отличие от #xmlStreamPush, эта function может быть снабжена узлами type: элемент-, атрибут-, текст-, раздел-cdata-, комментарий- и узел-инструкции по обработке.

  **Результат:** -1 в случае ошибки, 1, если текущее состояние stream совпадает, и 0 в противном случае.

  **Форма вызова [`xmlStreamPushNode`](../../docs/core_catalog/bindings/document.lm2#L115028):**

  ```lm2
  document\xml\libxml2\xmlStreamPushNode(input_stream input_name input_ns input_nodeType)
  ```

  **Реализация C:** [pattern.c:1963](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fpattern.c&lang=ru#line-1963)

  Источник: [pattern.c:1945](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fpattern.c&lang=ru#line-1945) · [pattern.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fpattern.h&lang=ru#line-82) · [Адаптер LMX: document.lm2:115012](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-115012)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_9b9f862e4e5fa34a).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlStreamWantsAnyNode`](../../docs/core_catalog/bindings/document.lm2#L119774)

  Запросите, нужно ли дополнительно снабжать шаблон потоковой передачи текстовыми узлами, узлами разделов cdata, комментариями и инструкциями по обработке. Если результатом является 0, то необходимо отправить только узлы-элементы и узлы-атрибуты.

  **Результат:** 1 в случае необходимости узлов вышеописанных type, 0 в противном случае. -1 об ошибках API.

  **Форма вызова [`xmlStreamWantsAnyNode`](../../docs/core_catalog/bindings/document.lm2#L119774):**

  ```lm2
  document\xml\libxml2\xmlStreamWantsAnyNode(input_stream)
  ```

  **Реализация C:** [pattern.c:2047](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fpattern.c&lang=ru#line-2047)

  Источник: [pattern.c:2036](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fpattern.c&lang=ru#line-2036) · [pattern.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fpattern.h&lang=ru#line-97) · [Адаптер LMX: document.lm2:119759](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-119759)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_cd7c181271118f53).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextReaderPreservePattern`](../../docs/core_catalog/bindings/document.lm2#L115305)

  Это сообщает считывателю XML сохранять все узлы, соответствующие шаблону. Вызывающий также должен использовать #xmlTextReaderCurrentDoc, чтобы сохранить handle результирующего документа после завершения синтаксического анализа.

  **Результат:** неотрицательное число в случае успеха и -1 в случае ошибки.

  **Форма вызова [`xmlTextReaderPreservePattern`](../../docs/core_catalog/bindings/document.lm2#L115305):**

  ```lm2
  document\xml\libxml2\xmlTextReaderPreservePattern(input_reader input_pattern input_namespaces)
  ```

  **Реализация C:** [xmlreader.c:3851](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-3851)

  Источник: [xmlreader.c:3840](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-3840) · [xmlreader.h:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=ru#line-285) · [Адаптер LMX: document.lm2:115293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-115293)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_936ce7ac85ef8c70).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

### Построение автомата

| Аргументы | Назначение и использование |
| --- | --- |
| `am`, `from`, `to`, `token`, `data`, `min`, `max`, `token2` | Автомат, исходное/целевое состояние и метка перехода. Min/max/counter ограничивают повторения; data передаётся обработчику перехода. |

- [`document\xml\xmlAutomataCompile`](../../docs/core_catalog/bindings/document.lm2#L118204)

  Скомпилируйте автоматы в Reg Exp, готовый к выполнению. После этого автоматы должны быть свободны.

  **Результат:** скомпилированное регулярное выражение или NULL в случае ошибки

  **Форма вызова [`xmlAutomataCompile`](../../docs/core_catalog/bindings/document.lm2#L118204):**

  ```lm2
  document\xml\libxml2\xmlAutomataCompile(input_am)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  </details>

  **Реализация C:** [xmlregexp.c:6366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=ru#line-6366)

  Источник: [xmlregexp.c:6356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=ru#line-6356) · [xmlautomata.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlautomata.h&lang=ru#line-153) · [Адаптер LMX: document.lm2:118197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-118197)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_73c1265e67b2cbc2).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlAutomataGetInitState`](../../docs/core_catalog/bindings/document.lm2#L118215)

  Поиск начального состояния

  **Результат:** начальное состояние автоматов

  **Форма вызова [`xmlAutomataGetInitState`](../../docs/core_catalog/bindings/document.lm2#L118215):**

  ```lm2
  document\xml\libxml2\xmlAutomataGetInitState(input_am)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  </details>

  **Реализация C:** [xmlregexp.c:5703](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=ru#line-5703)

  Источник: [xmlregexp.c:5694](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=ru#line-5694) · [xmlautomata.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlautomata.h&lang=ru#line-52) · [Адаптер LMX: document.lm2:118208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-118208)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_07df8119261b24cb).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlAutomataIsDeterminist`](../../docs/core_catalog/bindings/document.lm2#L118183)

  Проверяет, является ли автомат детерминированным.

  **Результат:** 1, если истинно, 0, если нет, и -1 в случае ошибки.

  **Форма вызова [`xmlAutomataIsDeterminist`](../../docs/core_catalog/bindings/document.lm2#L118183):**

  ```lm2
  document\xml\libxml2\xmlAutomataIsDeterminist(input_am)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  </details>

  **Реализация C:** [xmlregexp.c:6388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=ru#line-6388)

  Источник: [xmlregexp.c:6379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=ru#line-6379) · [xmlautomata.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlautomata.h&lang=ru#line-156) · [Адаптер LMX: document.lm2:118176](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-118176)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_2374d5b61f79312d).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlAutomataNewAllTrans`](../../docs/core_catalog/bindings/document.lm2#L110586)

  Если `to` равен NULL, это сначала создает новое целевое состояние в автоматах, а затем добавляет переход ALL из состояния `from` в целевое состояние. Этот переход является эпсилон-переходом, разрешенным только тогда, когда все переходы из узла `from` активированы.

  **Результат:** целевое состояние или NULL в случае ошибки

  **Форма вызова [`xmlAutomataNewAllTrans`](../../docs/core_catalog/bindings/document.lm2#L110586):**

  ```lm2
  document\xml\libxml2\xmlAutomataNewAllTrans(input_am input_from input_to input_lax)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  </details>

  **Реализация C:** [xmlregexp.c:6273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=ru#line-6273)

  Источник: [xmlregexp.c:6258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=ru#line-6258) · [xmlautomata.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlautomata.h&lang=ru#line-124) · [Адаптер LMX: document.lm2:110571](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-110571)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_e2dc667c7bbeae5e).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlAutomataNewCountTrans`](../../docs/core_catalog/bindings/document.lm2#L110713)

  Если `to` равен NULL, это сначала создает новое целевое состояние в автоматах, а затем добавляет переход из состояния `from` в целевое состояние, активируемое последовательным вводом значения `token` и номер которого находится между `min` и `max`.

  **Результат:** целевое состояние или NULL в случае ошибки

  **Форма вызова [`xmlAutomataNewCountTrans`](../../docs/core_catalog/bindings/document.lm2#L110713):**

  ```lm2
  document\xml\libxml2\xmlAutomataNewCountTrans(input_am input_from input_to input_token input_min input_max input_data)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  </details>

  **Реализация C:** [xmlregexp.c:6008](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=ru#line-6008)

  Источник: [xmlregexp.c:5990](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=ru#line-5990) · [xmlautomata.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlautomata.h&lang=ru#line-86) · [Адаптер LMX: document.lm2:110692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-110692)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_73d72b15e254bb0a).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlAutomataNewCountTrans2`](../../docs/core_catalog/bindings/document.lm2#L110651)

  Если `to` равен NULL, это сначала создает новое целевое состояние в автоматах, а затем добавляет переход из состояния `from` в целевое состояние, активируемое последовательным вводом значений `token` и `token2` и номер которого находится между `min` и `max`

  **Результат:** целевое состояние или NULL в случае ошибки

  **Форма вызова [`xmlAutomataNewCountTrans2`](../../docs/core_catalog/bindings/document.lm2#L110651):**

  ```lm2
  document\xml\libxml2\xmlAutomataNewCountTrans2(input_am input_from input_to input_token input_token2 input_min input_max input_data)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  </details>

  **Реализация C:** [xmlregexp.c:5913](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=ru#line-5913)

  Источник: [xmlregexp.c:5894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=ru#line-5894) · [xmlautomata.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlautomata.h&lang=ru#line-95) · [Адаптер LMX: document.lm2:110628](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-110628)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_de0a705aabe03bd0).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlAutomataNewCountedTrans`](../../docs/core_catalog/bindings/document.lm2#L110556)

  Если `to` равен NULL, это сначала создает новое целевое состояние в автомате, а затем добавляет эпсилон-переход из состояния `from` в целевое состояние, что увеличит предоставленный счетчик.

  **Результат:** целевое состояние или NULL в случае ошибки

  **Форма вызова [`xmlAutomataNewCountedTrans`](../../docs/core_catalog/bindings/document.lm2#L110556):**

  ```lm2
  document\xml\libxml2\xmlAutomataNewCountedTrans(input_am input_from input_to input_counter)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  </details>

  **Реализация C:** [xmlregexp.c:6322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=ru#line-6322)

  Источник: [xmlregexp.c:6308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=ru#line-6308) · [xmlautomata.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlautomata.h&lang=ru#line-135) · [Адаптер LMX: document.lm2:110542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-110542)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_c90fdcbc5703584f).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlAutomataNewCounter`](../../docs/core_catalog/bindings/document.lm2#L110506)

  Создать новый счетчик

  **Результат:** номер счетчика или -1 в случае ошибки

  **Форма вызова [`xmlAutomataNewCounter`](../../docs/core_catalog/bindings/document.lm2#L110506):**

  ```lm2
  document\xml\libxml2\xmlAutomataNewCounter(input_am input_min input_max)
  ```

  <a id="worked-capi_8c58b7861cf116e2"></a>
  **Пример на LMX · `xmlAutomataNewCounter`**

  Соберём входные данные для `xmlAutomataNewCounter` в одном описании метода.

  ```lm2
  ReadXmlAutomataNewCounter:
      @document\xml\libxml2\xmlAutomata: am
      int: min
      int: max
      return: document\xml\libxml2\XML_DEPRECATED_int
      run:
          return: document\xml\libxml2\xmlAutomataNewCounter(am min max)
  ```

  При вызове `run` получим значение типа `XML_DEPRECATED_int`. Его можно передать следующему методу с таким же типом входа.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  </details>

  **Реализация C:** [xmlregexp.c:6294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=ru#line-6294)

  Источник: [xmlregexp.c:6283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=ru#line-6283) · [xmlautomata.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlautomata.h&lang=ru#line-147) · [Адаптер LMX: document.lm2:110495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-110495)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_8c58b7861cf116e2).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlAutomataNewCounterTrans`](../../docs/core_catalog/bindings/document.lm2#L110567)

  Если `to` равен NULL, это сначала создает новое целевое состояние в автоматах, а затем добавляет эпсилон-переход из состояния `from` в целевое состояние, которое будет разрешено только в том случае, если счетчик находится в правильном диапазоне.

  **Результат:** целевое состояние или NULL в случае ошибки

  **Форма вызова [`xmlAutomataNewCounterTrans`](../../docs/core_catalog/bindings/document.lm2#L110567):**

  ```lm2
  document\xml\libxml2\xmlAutomataNewCounterTrans(input_am input_from input_to input_counter)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  </details>

  **Реализация C:** [xmlregexp.c:6346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=ru#line-6346)

  Источник: [xmlregexp.c:6332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=ru#line-6332) · [xmlautomata.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlautomata.h&lang=ru#line-141) · [Адаптер LMX: document.lm2:110542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-110542)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_62ead8ceac0608b0).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlAutomataNewEpsilon`](../../docs/core_catalog/bindings/document.lm2#L110537)

  Если `to` равен NULL, это сначала создает новое целевое состояние в автоматах, а затем добавляет эпсилон-переход из состояния `from` в целевое состояние.

  **Результат:** целевое состояние или NULL в случае ошибки

  **Форма вызова [`xmlAutomataNewEpsilon`](../../docs/core_catalog/bindings/document.lm2#L110537):**

  ```lm2
  document\xml\libxml2\xmlAutomataNewEpsilon(input_am input_from input_to)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  </details>

  **Реализация C:** [xmlregexp.c:6248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=ru#line-6248)

  Источник: [xmlregexp.c:6235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=ru#line-6235) · [xmlautomata.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlautomata.h&lang=ru#line-130) · [Адаптер LMX: document.lm2:110525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-110525)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_c5328f496a6c28ae).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlAutomataNewNegTrans`](../../docs/core_catalog/bindings/document.lm2#L110610)

  Если `to` равен NULL, это сначала создает новое целевое состояние в автоматах, а затем добавляет переход из `from` в целевое состояние, активируемое любым значением, кроме (`token`,`token2`) . Обратите внимание, что если `token2` не NULL, то (X, NULL) не будет соответствовать семантике XSD \#\#other

  **Результат:** целевое состояние или NULL в случае ошибки

  **Форма вызова [`xmlAutomataNewNegTrans`](../../docs/core_catalog/bindings/document.lm2#L110610):**

  ```lm2
  document\xml\libxml2\xmlAutomataNewNegTrans(input_am input_from input_to input_token input_token2 input_data)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  </details>

  **Реализация C:** [xmlregexp.c:5846](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=ru#line-5846)

  Источник: [xmlregexp.c:5828](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=ru#line-5828) · [xmlautomata.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlautomata.h&lang=ru#line-77) · [Адаптер LMX: document.lm2:110591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-110591)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_e3794d415376009d).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlAutomataNewOnceTrans`](../../docs/core_catalog/bindings/document.lm2#L110728)

  Если `to` равен NULL, то это создает сначала новое целевое состояние в автоматах, а затем добавляет переход из `from` в целевое состояние, активируемое последовательным вводом значения `token` и номер которого находится между `min` и `max`, причем этот переход может быть только пересек один раз.

  **Результат:** целевое состояние или NULL в случае ошибки

  **Форма вызова [`xmlAutomataNewOnceTrans`](../../docs/core_catalog/bindings/document.lm2#L110728):**

  ```lm2
  document\xml\libxml2\xmlAutomataNewOnceTrans(input_am input_from input_to input_token input_min input_max input_data)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  </details>

  **Реализация C:** [xmlregexp.c:6174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=ru#line-6174)

  Источник: [xmlregexp.c:6155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=ru#line-6155) · [xmlautomata.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlautomata.h&lang=ru#line-105) · [Адаптер LMX: document.lm2:110692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-110692)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_9543f77ca350f07d).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlAutomataNewOnceTrans2`](../../docs/core_catalog/bindings/document.lm2#L110667)

  Если `to` равен NULL, это сначала создает новое целевое состояние в автоматах, а затем добавляет переход из состояния `from` в целевое состояние, активируемое последовательным вводом значений `token` и `token2` и номер которого находится между `min` и `max`, причем этот переход можно пересечь только один раз.

  **Результат:** целевое состояние или NULL в случае ошибки

  **Форма вызова [`xmlAutomataNewOnceTrans2`](../../docs/core_catalog/bindings/document.lm2#L110667):**

  ```lm2
  document\xml\libxml2\xmlAutomataNewOnceTrans2(input_am input_from input_to input_token input_token2 input_min input_max input_data)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  </details>

  **Реализация C:** [xmlregexp.c:6086](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=ru#line-6086)

  Источник: [xmlregexp.c:6066](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=ru#line-6066) · [xmlautomata.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlautomata.h&lang=ru#line-114) · [Адаптер LMX: document.lm2:110628](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-110628)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_7fa71123c535976e).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlAutomataNewState`](../../docs/core_catalog/bindings/document.lm2#L118222)

  Создать новое отключенное состояние в автоматах

  **Результат:** новое состояние или NULL в случае ошибки

  **Форма вызова [`xmlAutomataNewState`](../../docs/core_catalog/bindings/document.lm2#L118222):**

  ```lm2
  document\xml\libxml2\xmlAutomataNewState(input_am)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  </details>

  **Реализация C:** [xmlregexp.c:6229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=ru#line-6229)

  Источник: [xmlregexp.c:6220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=ru#line-6220) · [xmlautomata.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlautomata.h&lang=ru#line-59) · [Адаптер LMX: document.lm2:118208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-118208)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_04f3d747cc7b6e5d).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlAutomataNewTransition`](../../docs/core_catalog/bindings/document.lm2#L110687)

  Добавьте переход.

  **Результат:** целевое состояние или NULL в случае ошибки

  **Форма вызова [`xmlAutomataNewTransition`](../../docs/core_catalog/bindings/document.lm2#L110687):**

  ```lm2
  document\xml\libxml2\xmlAutomataNewTransition(input_am input_from input_to input_token input_data)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если `to` равен NULL, это сначала создает новое целевое состояние в автоматах, а затем добавляет переход из состояния `from` в целевое состояние, активируемое значением `token`.

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  </details>

  **Реализация C:** [xmlregexp.c:5743](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=ru#line-5743)

  Источник: [xmlregexp.c:5726](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=ru#line-5726) · [xmlautomata.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlautomata.h&lang=ru#line-62) · [Адаптер LMX: document.lm2:110672](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-110672)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_76eb637c9ec92c89).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlAutomataNewTransition2`](../../docs/core_catalog/bindings/document.lm2#L110623)

  Если `to` равен NULL, это сначала создает новое целевое состояние в автоматах, а затем добавляет переход из состояния `from` в целевое состояние, активируемое значением `token`.

  **Результат:** целевое состояние или NULL в случае ошибки

  **Форма вызова [`xmlAutomataNewTransition2`](../../docs/core_catalog/bindings/document.lm2#L110623):**

  ```lm2
  document\xml\libxml2\xmlAutomataNewTransition2(input_am input_from input_to input_token input_token2 input_data)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  </details>

  **Реализация C:** [xmlregexp.c:5786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=ru#line-5786)

  Источник: [xmlregexp.c:5770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=ru#line-5770) · [xmlautomata.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlautomata.h&lang=ru#line-69) · [Адаптер LMX: document.lm2:110591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-110591)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_dbc3e2c06b908f86).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlAutomataSetFinalState`](../../docs/core_catalog/bindings/document.lm2#L110520)

  Делает это состояние окончательным.

  **Результат:** 0 или -1 в случае ошибки.

  **Форма вызова [`xmlAutomataSetFinalState`](../../docs/core_catalog/bindings/document.lm2#L110520):**

  ```lm2
  document\xml\libxml2\xmlAutomataSetFinalState(input_am input_state)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  </details>

  **Реализация C:** [xmlregexp.c:5719](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=ru#line-5719)

  Источник: [xmlregexp.c:5709](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=ru#line-5709) · [xmlautomata.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlautomata.h&lang=ru#line-55) · [Адаптер LMX: document.lm2:110511](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-110511)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_a0faf7226d723b19).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlFreeAutomata`](../../docs/core_catalog/bindings/document.lm2#L118193)

  Освободите автомат

  **Форма вызова [`xmlFreeAutomata`](../../docs/core_catalog/bindings/document.lm2#L118193):**

  ```lm2
  document\xml\libxml2\xmlFreeAutomata(input_am)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  </details>

  **Реализация C:** [xmlregexp.c:5673](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=ru#line-5673)

  Источник: [xmlregexp.c:5665](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=ru#line-5665) · [xmlautomata.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlautomata.h&lang=ru#line-48) · [Адаптер LMX: document.lm2:118187](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-118187)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_ef5d71770a668b87).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNewAutomata`](../../docs/core_catalog/bindings/document.lm2#L117031)

  Здание API

  **Результат:** новый object или NULL в случае сбоя

  **Форма вызова [`xmlNewAutomata`](../../docs/core_catalog/bindings/document.lm2#L117031):**

  ```lm2
  document\xml\libxml2\xmlNewAutomata()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Создать новый автомат

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  </details>

  **Реализация C:** [xmlregexp.c:5643](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=ru#line-5643)

  Источник: [xmlregexp.c:5635](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=ru#line-5635) · [xmlautomata.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlautomata.h&lang=ru#line-40) · [Адаптер LMX: document.lm2:117024](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-117024)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_774b0c54f6a285af).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

### Регулярные выражения и контексты выполнения

| Аргументы | Назначение и использование |
| --- | --- |
| `exec`, `regexp`, `comp`, `value`, `data`, `nbval`, `nbneg`, `values` | Скомпилированное regex, контекст выполнения и очередной token. Callback/data получают события, values/nbval возвращают допустимые следующие значения. |

- [`document\xml\xmlRegExecErrInfo`](../../docs/core_catalog/bindings/document.lm2#L114613)

  Извлеките информацию об ошибке из выполнения регулярного выражения. parameter `string` будет обновлен с добавленным и непринятым значением. parameter `values` должен указывать на array pointer string `nbval` при возврате. nbval будет содержать количество возможных string в этом состоянии, и array `values` будет обновлен с их учетом. Возвращенные строковые значения будут освобождены с помощью context `exec`, и их не нужно освобождать.

  **Результат:** 0 в случае успеха или -1 в случае ошибки.

  **Форма вызова [`xmlRegExecErrInfo`](../../docs/core_catalog/bindings/document.lm2#L114613):**

  ```lm2
  document\xml\libxml2\xmlRegExecErrInfo(input_exec input_string input_nbval input_nbneg input_values input_terminal)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  </details>

  **Реализация C:** [xmlregexp.c:4456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=ru#line-4456)

  Источник: [xmlregexp.c:4436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=ru#line-4436) · [xmlregexp.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlregexp.h&lang=ru#line-100) · [Адаптер LMX: document.lm2:114593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-114593)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_37d497b18f16a3b1).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Регулярные выражения](https://ru.wikipedia.org/wiki/%D0%A0%D0%B5%D0%B3%D1%83%D0%BB%D1%8F%D1%80%D0%BD%D1%8B%D0%B5_%D0%B2%D1%8B%D1%80%D0%B0%D0%B6%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlRegExecNextValues`](../../docs/core_catalog/bindings/document.lm2#L114588)

  Извлеките информацию из выполнения регулярного выражения. parameter `values` должен указывать на array pointer string `nbval` при возврате. nbval будет содержать количество возможных string в этом состоянии, и array `values` будет обновлен с их учетом. Возвращенные строковые значения будут освобождены с помощью context `exec`, и их не нужно освобождать.

  **Результат:** 0 в случае успеха или -1 в случае ошибки.

  **Форма вызова [`xmlRegExecNextValues`](../../docs/core_catalog/bindings/document.lm2#L114588):**

  ```lm2
  document\xml\libxml2\xmlRegExecNextValues(input_exec input_nbval input_nbneg input_values input_terminal)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  </details>

  **Реализация C:** [xmlregexp.c:4431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=ru#line-4431)

  Источник: [xmlregexp.c:4413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=ru#line-4413) · [xmlregexp.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlregexp.h&lang=ru#line-93) · [Адаптер LMX: document.lm2:114571](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-114571)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_b6c1f11ec205426d).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Регулярные выражения](https://ru.wikipedia.org/wiki/%D0%A0%D0%B5%D0%B3%D1%83%D0%BB%D1%8F%D1%80%D0%BD%D1%8B%D0%B5_%D0%B2%D1%8B%D1%80%D0%B0%D0%B6%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlRegExecPushString`](../../docs/core_catalog/bindings/document.lm2#L114548)

  Нажмите один входной token в context выполнения.

  **Результат:** 1, если регулярное выражение достигло конечного состояния, 0, если оно не окончательное, и отрицательное значение в случае ошибки.

  **Форма вызова [`xmlRegExecPushString`](../../docs/core_catalog/bindings/document.lm2#L114548):**

  ```lm2
  document\xml\libxml2\xmlRegExecPushString(input_exec input_value input_data)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  </details>

  **Реализация C:** [xmlregexp.c:4196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=ru#line-4196)

  Источник: [xmlregexp.c:4184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=ru#line-4184) · [xmlregexp.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlregexp.h&lang=ru#line-81) · [Адаптер LMX: document.lm2:114537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-114537)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_b3dd04b21d789d73).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Регулярные выражения](https://ru.wikipedia.org/wiki/%D0%A0%D0%B5%D0%B3%D1%83%D0%BB%D1%8F%D1%80%D0%BD%D1%8B%D0%B5_%D0%B2%D1%8B%D1%80%D0%B0%D0%B6%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlRegExecPushString2`](../../docs/core_catalog/bindings/document.lm2#L114566)

  Нажмите один входной token в context выполнения.

  **Результат:** 1, если регулярное выражение достигло конечного состояния, 0, если оно не окончательное, и отрицательное значение в случае ошибки.

  **Форма вызова [`xmlRegExecPushString2`](../../docs/core_catalog/bindings/document.lm2#L114566):**

  ```lm2
  document\xml\libxml2\xmlRegExecPushString2(input_exec input_value input_value2 input_data)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  </details>

  **Реализация C:** [xmlregexp.c:4214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=ru#line-4214)

  Источник: [xmlregexp.c:4201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=ru#line-4201) · [xmlregexp.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlregexp.h&lang=ru#line-86) · [Адаптер LMX: document.lm2:114553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-114553)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_cb4af7b2e00350f7).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Регулярные выражения](https://ru.wikipedia.org/wiki/%D0%A0%D0%B5%D0%B3%D1%83%D0%BB%D1%8F%D1%80%D0%BD%D1%8B%D0%B5_%D0%B2%D1%8B%D1%80%D0%B0%D0%B6%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlRegFreeExecCtxt`](../../docs/core_catalog/bindings/document.lm2#L119691)

  Освободите structure, связанные с context оценки регулярного выражения.

  **Форма вызова [`xmlRegFreeExecCtxt`](../../docs/core_catalog/bindings/document.lm2#L119691):**

  ```lm2
  document\xml\libxml2\xmlRegFreeExecCtxt(input_exec)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  </details>

  **Реализация C:** [xmlregexp.c:3674](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=ru#line-3674)

  Источник: [xmlregexp.c:3666](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=ru#line-3666) · [xmlregexp.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlregexp.h&lang=ru#line-78) · [Адаптер LMX: document.lm2:119685](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-119685)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_22a11015eb53cdb2).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlRegFreeRegexp`](../../docs/core_catalog/bindings/document.lm2#L119712)

  Освободите регулярное выражение.

  **Форма вызова [`xmlRegFreeRegexp`](../../docs/core_catalog/bindings/document.lm2#L119712):**

  ```lm2
  document\xml\libxml2\xmlRegFreeRegexp(input_regexp)
  ```

  **Реализация C:** [xmlregexp.c:5597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=ru#line-5597)

  Источник: [xmlregexp.c:5591](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=ru#line-5591) · [xmlregexp.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlregexp.h&lang=ru#line-44) · [Адаптер LMX: document.lm2:119707](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-119707)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_901c4a0771c995a7).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Регулярные выражения](https://ru.wikipedia.org/wiki/%D0%A0%D0%B5%D0%B3%D1%83%D0%BB%D1%8F%D1%80%D0%BD%D1%8B%D0%B5_%D0%B2%D1%8B%D1%80%D0%B0%D0%B6%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlRegNewExecCtxt`](../../docs/core_catalog/bindings/document.lm2#L114644)

  Прогрессивный API

  **Результат:** новый context

  **Форма вызова [`xmlRegNewExecCtxt`](../../docs/core_catalog/bindings/document.lm2#L114644):**

  ```lm2
  document\xml\libxml2\xmlRegNewExecCtxt(input_comp input_callback input_data)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Создайте context, используемый для прогрессивной оценки регулярного выражения.

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  </details>

  **Реализация C:** [xmlregexp.c:3615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=ru#line-3615)

  Источник: [xmlregexp.c:3603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=ru#line-3603) · [xmlregexp.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlregexp.h&lang=ru#line-68) · [Адаптер LMX: document.lm2:114632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-114632)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_cbd561e9ff74475c).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlRegexpCompile`](../../docs/core_catalog/bindings/document.lm2#L117746)

  POSIX похож на API

  **Результат:** скомпилированное выражение или NULL в случае ошибки

  **Форма вызова [`xmlRegexpCompile`](../../docs/core_catalog/bindings/document.lm2#L117746):**

  ```lm2
  document\xml\libxml2\xmlRegexpCompile(input_regexp)
  ```

  <a id="worked-capi_cfa196f97efa8598"></a>
  **Пример на LMX · `xmlRegexpCompile`**

  Сохраним адрес, возвращённый `xmlRegexpCompile`, и проверим его перед обращением к данным.

  ```lm2
  @document\xml\libxml2\xmlRegexp: address := document\xml\libxml2\xmlRegexpCompile(regexp)
  int: hasAddress := address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Анализирует регулярное выражение XML Schemas.

  Анализирует регулярное выражение, соответствующее XML Схемы, часть 2 datatype, Приложение F, и создает автомат, подходящий для проверки string на соответствие этому регулярному выражению.

  </details>

  **Реализация C:** [xmlregexp.c:5486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=ru#line-5486)

  Источник: [xmlregexp.c:5475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=ru#line-5475) · [xmlregexp.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlregexp.h&lang=ru#line-39) · [Адаптер LMX: document.lm2:117739](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-117739)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_cfa196f97efa8598).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Регулярные выражения](https://ru.wikipedia.org/wiki/%D0%A0%D0%B5%D0%B3%D1%83%D0%BB%D1%8F%D1%80%D0%BD%D1%8B%D0%B5_%D0%B2%D1%8B%D1%80%D0%B0%D0%B6%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlRegexpExec`](../../docs/core_catalog/bindings/document.lm2#L114627)

  Проверьте, соответствует ли регулярное выражение string.

  **Результат:** 1, если соответствует, 0, если нет, и отрицательное значение в случае ошибки.

  **Форма вызова [`xmlRegexpExec`](../../docs/core_catalog/bindings/document.lm2#L114627):**

  ```lm2
  document\xml\libxml2\xmlRegexpExec(input_comp input_value)
  ```

  **Реализация C:** [xmlregexp.c:5536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=ru#line-5536)

  Источник: [xmlregexp.c:5528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=ru#line-5528) · [xmlregexp.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlregexp.h&lang=ru#line-46) · [Адаптер LMX: document.lm2:114618](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-114618)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_b83ad0672e4d4a19).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Регулярные выражения](https://ru.wikipedia.org/wiki/%D0%A0%D0%B5%D0%B3%D1%83%D0%BB%D1%8F%D1%80%D0%BD%D1%8B%D0%B5_%D0%B2%D1%8B%D1%80%D0%B0%D0%B6%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlRegexpIsDeterminist`](../../docs/core_catalog/bindings/document.lm2#L119703)

  Проверьте, является ли регулярное выражение детерминированным.

  **Результат:** 1, если да, 0, если нет, и отрицательное значение в случае ошибки.

  **Форма вызова [`xmlRegexpIsDeterminist`](../../docs/core_catalog/bindings/document.lm2#L119703):**

  ```lm2
  document\xml\libxml2\xmlRegexpIsDeterminist(input_comp)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Для схем DTD и XML требуется детерминированная модель контента, поэтому автомат, скомпилированный из регулярного выражения, должен быть DFA.

  Время выполнения этой function квадратично по числу исходящих ребер, что приводит к серьезным проблемам с производительностью в худшем случае.

  </details>

  **Реализация C:** [xmlregexp.c:5558](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=ru#line-5558)

  Источник: [xmlregexp.c:5542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=ru#line-5542) · [xmlregexp.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlregexp.h&lang=ru#line-53) · [Адаптер LMX: document.lm2:119696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-119696)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_72e43d2b92ba2845).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Регулярные выражения](https://ru.wikipedia.org/wiki/%D0%A0%D0%B5%D0%B3%D1%83%D0%BB%D1%8F%D1%80%D0%BD%D1%8B%D0%B5_%D0%B2%D1%8B%D1%80%D0%B0%D0%B6%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlRegexpPrint`](../../docs/core_catalog/bindings/document.lm2#L109214)

  **Форма вызова [`xmlRegexpPrint`](../../docs/core_catalog/bindings/document.lm2#L109214):**

  ```lm2
  document\xml\libxml2\xmlRegexpPrint(input_output input_regexp)
  ```

  **Реализация C:** [xmlregexp.c:5471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=ru#line-5471)

  Источник: [xmlregexp.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlregexp.h&lang=ru#line-50) · [Адаптер LMX: document.lm2:109207](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-109207)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_a4233b219c513477).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Регулярные выражения](https://ru.wikipedia.org/wiki/%D0%A0%D0%B5%D0%B3%D1%83%D0%BB%D1%8F%D1%80%D0%BD%D1%8B%D0%B5_%D0%B2%D1%8B%D1%80%D0%B0%D0%B6%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

### Выражения XPointer

| Аргументы | Назначение и использование |
| --- | --- |
| `ctx`, `doc` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `str`, `here`, `origin` | Текст выражения или скомпилированная форма и место результата. Node/here/origin задают узлы контекста XPath/XPointer. |

- [`document\xml\xmlXPtrEval`](../../docs/core_catalog/bindings/document.lm2#L110118)

  Оцените выражение XPointer.

  **Результат:** xmlXPathObject, полученный в результате оценки, или NULL в случае ошибки.

  **Форма вызова [`xmlXPtrEval`](../../docs/core_catalog/bindings/document.lm2#L110118):**

  ```lm2
  document\xml\libxml2\xmlXPtrEval(input_str input_ctx)
  ```

  <a id="worked-capi_25050b49d133e7b1"></a>
  **Пример на LMX · `xmlXPtrEval`**

  Сохраним адрес, возвращённый `xmlXPtrEval`, и проверим его перед обращением к данным.

  ```lm2
  @document\xml\libxml2\xmlXPathObject: address := document\xml\libxml2\xmlXPtrEval(str ctx)
  int: hasAddress := address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function может возвращать только наборы узлов. Вызывающий должен освободить object.

  </details>

  **Реализация C:** [xpointer.c:607](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpointer.c&lang=ru#line-607)

  Источник: [xpointer.c:595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpointer.c&lang=ru#line-595) · [xpointer.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxpointer.h&lang=ru#line-44) · [Адаптер LMX: document.lm2:110109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-110109)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_25050b49d133e7b1).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlXPtrNewContext`](../../docs/core_catalog/bindings/document.lm2#L112163)

  function.

  **Результат:** только что выделенный xmlXPathContext.

  **Форма вызова [`xmlXPtrNewContext`](../../docs/core_catalog/bindings/document.lm2#L112163):**

  ```lm2
  document\xml\libxml2\xmlXPtrNewContext(input_doc input_here input_origin)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Создайте новый context XPointer.

  устарел: то же, что xmlXPathNewContext.

  </details>

  **Реализация C:** [xpointer.c:583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpointer.c&lang=ru#line-583)

  Источник: [xpointer.c:572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpointer.c&lang=ru#line-572) · [xpointer.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxpointer.h&lang=ru#line-35) · [Адаптер LMX: document.lm2:112152](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-112152)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_ae34408b12da7ffa).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

<a id="purpose-network"></a>
## Получение внешних документов

HTTP-помощники загружают внешний ресурс и предоставляют код ответа, заголовки и поток содержимого. Полученный сетевой контекст закрывают после чтения.

| Аргументы | Назначение и использование |
| --- | --- |
| `ctx`, `ctxt` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `URL`, `contentType`, `filename`, `method`, `input`, `ilen`, `headers`, `redir` | Адрес, HTTP-метод, тело с длиной и заголовки. ContentType/redir принимают сведения ответа; dest/len предоставляют буфер чтения тела. |

- [`document\xml\xmlNanoHTTPAuthHeader`](../../docs/core_catalog/bindings/document.lm2#L117331)

  **Форма вызова [`xmlNanoHTTPAuthHeader`](../../docs/core_catalog/bindings/document.lm2#L117331):**

  ```lm2
  document\xml\libxml2\xmlNanoHTTPAuthHeader(input_ctx)
  ```

  **Реализация C:** [nanohttp.c:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fnanohttp.c&lang=ru#line-186)

  Источник: [nanohttp.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fnanohttp.h&lang=ru#line-69) · [Адаптер LMX: document.lm2:117325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-117325) · [nanohttp.c:2](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fnanohttp.c&lang=ru#line-2)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_e159a90b65314056).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNanoHTTPCleanup`](../../docs/core_catalog/bindings/document.lm2#L116942)

  **Форма вызова [`xmlNanoHTTPCleanup`](../../docs/core_catalog/bindings/document.lm2#L116942):**

  ```lm2
  document\xml\libxml2\xmlNanoHTTPCleanup()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарел: поддержка HTTP была удалена в 2.15.

  </details>

  **Реализация C:** [nanohttp.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fnanohttp.c&lang=ru#line-28)

  Источник: [nanohttp.c:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fnanohttp.c&lang=ru#line-24) · [nanohttp.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fnanohttp.h&lang=ru#line-29) · [Адаптер LMX: document.lm2:116874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-116874)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_a6ed54e84f47c364).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNanoHTTPClose`](../../docs/core_catalog/bindings/document.lm2#L117282)

  **Форма вызова [`xmlNanoHTTPClose`](../../docs/core_catalog/bindings/document.lm2#L117282):**

  ```lm2
  document\xml\libxml2\xmlNanoHTTPClose(input_ctx)
  ```

  **Реализация C:** [nanohttp.c:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fnanohttp.c&lang=ru#line-89)

  Источник: [nanohttp.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fnanohttp.h&lang=ru#line-95) · [Адаптер LMX: document.lm2:117276](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-117276) · [nanohttp.c:2](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fnanohttp.c&lang=ru#line-2)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_204366aa37c4d91e).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNanoHTTPContentLength`](../../docs/core_catalog/bindings/document.lm2#L117266)

  **Форма вызова [`xmlNanoHTTPContentLength`](../../docs/core_catalog/bindings/document.lm2#L117266):**

  ```lm2
  document\xml\libxml2\xmlNanoHTTPContentLength(input_ctx)
  ```

  <a id="worked-capi_60f7fa9c1e6274db"></a>
  **Пример на LMX · `xmlNanoHTTPContentLength`**

  Соберём входные данные для `xmlNanoHTTPContentLength` в одном описании метода.

  ```lm2
  ReadXmlNanoHTTPContentLength:
      @: ctx
      return: document\xml\libxml2\XML_DEPRECATED_int
      run:
          return: document\xml\libxml2\xmlNanoHTTPContentLength(ctx)
  ```

  При вызове `run` получим значение типа `XML_DEPRECATED_int`. Его можно передать следующему методу с таким же типом входа.

  **Реализация C:** [nanohttp.c:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fnanohttp.c&lang=ru#line-197)

  Источник: [nanohttp.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fnanohttp.h&lang=ru#line-75) · [Адаптер LMX: document.lm2:117260](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-117260) · [nanohttp.c:2](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fnanohttp.c&lang=ru#line-2)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_60f7fa9c1e6274db).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNanoHTTPEncoding`](../../docs/core_catalog/bindings/document.lm2#L117337)

  **Форма вызова [`xmlNanoHTTPEncoding`](../../docs/core_catalog/bindings/document.lm2#L117337):**

  ```lm2
  document\xml\libxml2\xmlNanoHTTPEncoding(input_ctx)
  ```

  **Реализация C:** [nanohttp.c:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fnanohttp.c&lang=ru#line-219)

  Источник: [nanohttp.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fnanohttp.h&lang=ru#line-78) · [Адаптер LMX: document.lm2:117325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-117325) · [nanohttp.c:2](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fnanohttp.c&lang=ru#line-2)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_b6aca7df5bc60724).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNanoHTTPFetch`](../../docs/core_catalog/bindings/document.lm2#L108316)

  **Форма вызова [`xmlNanoHTTPFetch`](../../docs/core_catalog/bindings/document.lm2#L108316):**

  ```lm2
  document\xml\libxml2\xmlNanoHTTPFetch(input_URL input_filename input_contentType)
  ```

  **Реализация C:** [nanohttp.c:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fnanohttp.c&lang=ru#line-147)

  Источник: [nanohttp.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fnanohttp.h&lang=ru#line-35) · [Адаптер LMX: document.lm2:108305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-108305) · [nanohttp.c:2](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fnanohttp.c&lang=ru#line-2)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_77d761177be086e3).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNanoHTTPInit`](../../docs/core_catalog/bindings/document.lm2#L116947)

  **Форма вызова [`xmlNanoHTTPInit`](../../docs/core_catalog/bindings/document.lm2#L116947):**

  ```lm2
  document\xml\libxml2\xmlNanoHTTPInit()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарел: поддержка HTTP была удалена в 2.15.

  </details>

  **Реализация C:** [nanohttp.c:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fnanohttp.c&lang=ru#line-21)

  Источник: [nanohttp.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fnanohttp.c&lang=ru#line-17) · [nanohttp.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fnanohttp.h&lang=ru#line-26) · [Адаптер LMX: document.lm2:116874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-116874)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_6d0bbe59924a0ce3).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNanoHTTPMethod`](../../docs/core_catalog/bindings/document.lm2#L108211)

  **Форма вызова [`xmlNanoHTTPMethod`](../../docs/core_catalog/bindings/document.lm2#L108211):**

  ```lm2
  document\xml\libxml2\xmlNanoHTTPMethod(input_URL input_method input_input input_contentType input_headers input_ilen)
  ```

  **Реализация C:** [nanohttp.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fnanohttp.c&lang=ru#line-128)

  Источник: [nanohttp.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fnanohttp.h&lang=ru#line-40) · [Адаптер LMX: document.lm2:108190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-108190) · [nanohttp.c:2](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fnanohttp.c&lang=ru#line-2)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_d1f84c87560d1a19).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNanoHTTPMethodRedir`](../../docs/core_catalog/bindings/document.lm2#L108240)

  **Форма вызова [`xmlNanoHTTPMethodRedir`](../../docs/core_catalog/bindings/document.lm2#L108240):**

  ```lm2
  document\xml\libxml2\xmlNanoHTTPMethodRedir(input_URL input_method input_input input_contentType input_redir input_headers input_ilen)
  ```

  **Реализация C:** [nanohttp.c:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fnanohttp.c&lang=ru#line-105)

  Источник: [nanohttp.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fnanohttp.h&lang=ru#line-48) · [Адаптер LMX: document.lm2:108216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-108216) · [nanohttp.c:2](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fnanohttp.c&lang=ru#line-2)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_77c85085ee6a470a).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNanoHTTPMimeType`](../../docs/core_catalog/bindings/document.lm2#L117343)

  **Форма вызова [`xmlNanoHTTPMimeType`](../../docs/core_catalog/bindings/document.lm2#L117343):**

  ```lm2
  document\xml\libxml2\xmlNanoHTTPMimeType(input_ctx)
  ```

  **Реализация C:** [nanohttp.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fnanohttp.c&lang=ru#line-230)

  Источник: [nanohttp.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fnanohttp.h&lang=ru#line-81) · [Адаптер LMX: document.lm2:117325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-117325) · [nanohttp.c:2](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fnanohttp.c&lang=ru#line-2)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_a3b54dc6c65785f8).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNanoHTTPOpen`](../../docs/core_catalog/bindings/document.lm2#L108631)

  **Форма вызова [`xmlNanoHTTPOpen`](../../docs/core_catalog/bindings/document.lm2#L108631):**

  ```lm2
  document\xml\libxml2\xmlNanoHTTPOpen(input_URL input_contentType)
  ```

  **Реализация C:** [nanohttp.c:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fnanohttp.c&lang=ru#line-48)

  Источник: [nanohttp.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fnanohttp.h&lang=ru#line-57) · [Адаптер LMX: document.lm2:108622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-108622) · [nanohttp.c:2](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fnanohttp.c&lang=ru#line-2)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_edaedf2106f7b7bf).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNanoHTTPOpenRedir`](../../docs/core_catalog/bindings/document.lm2#L108648)

  **Форма вызова [`xmlNanoHTTPOpenRedir`](../../docs/core_catalog/bindings/document.lm2#L108648):**

  ```lm2
  document\xml\libxml2\xmlNanoHTTPOpenRedir(input_URL input_contentType input_redir)
  ```

  **Реализация C:** [nanohttp.c:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fnanohttp.c&lang=ru#line-63)

  Источник: [nanohttp.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fnanohttp.h&lang=ru#line-61) · [Адаптер LMX: document.lm2:108636](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-108636) · [nanohttp.c:2](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fnanohttp.c&lang=ru#line-2)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_2386403e898a9971).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNanoHTTPRead`](../../docs/core_catalog/bindings/document.lm2#L109269)

  **Форма вызова [`xmlNanoHTTPRead`](../../docs/core_catalog/bindings/document.lm2#L109269):**

  ```lm2
  document\xml\libxml2\xmlNanoHTTPRead(input_ctx input_dest input_len)
  ```

  **Реализация C:** [nanohttp.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fnanohttp.c&lang=ru#line-79)

  Источник: [nanohttp.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fnanohttp.h&lang=ru#line-84) · [Адаптер LMX: document.lm2:109258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-109258) · [nanohttp.c:2](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fnanohttp.c&lang=ru#line-2)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_cdb46916e59747b5).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNanoHTTPRedir`](../../docs/core_catalog/bindings/document.lm2#L117349)

  **Форма вызова [`xmlNanoHTTPRedir`](../../docs/core_catalog/bindings/document.lm2#L117349):**

  ```lm2
  document\xml\libxml2\xmlNanoHTTPRedir(input_ctx)
  ```

  **Реализация C:** [nanohttp.c:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fnanohttp.c&lang=ru#line-208)

  Источник: [nanohttp.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fnanohttp.h&lang=ru#line-72) · [Адаптер LMX: document.lm2:117325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-117325) · [nanohttp.c:2](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fnanohttp.c&lang=ru#line-2)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_047b67719597c85a).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNanoHTTPReturnCode`](../../docs/core_catalog/bindings/document.lm2#L117272)

  **Форма вызова [`xmlNanoHTTPReturnCode`](../../docs/core_catalog/bindings/document.lm2#L117272):**

  ```lm2
  document\xml\libxml2\xmlNanoHTTPReturnCode(input_ctx)
  ```

  **Реализация C:** [nanohttp.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fnanohttp.c&lang=ru#line-175)

  Источник: [nanohttp.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fnanohttp.h&lang=ru#line-66) · [Адаптер LMX: document.lm2:117260](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-117260) · [nanohttp.c:2](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fnanohttp.c&lang=ru#line-2)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_35ab21dfb551961c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNanoHTTPSave`](../../docs/core_catalog/bindings/document.lm2#L109253)

  **Форма вызова [`xmlNanoHTTPSave`](../../docs/core_catalog/bindings/document.lm2#L109253):**

  ```lm2
  document\xml\libxml2\xmlNanoHTTPSave(input_ctxt input_filename)
  ```

  **Реализация C:** [nanohttp.c:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fnanohttp.c&lang=ru#line-162)

  Источник: [nanohttp.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fnanohttp.h&lang=ru#line-90) · [Адаптер LMX: document.lm2:109245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-109245) · [nanohttp.c:2](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fnanohttp.c&lang=ru#line-2)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_c0bc5011f5e2f645).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNanoHTTPScanProxy`](../../docs/core_catalog/bindings/document.lm2#L107749)

  **Форма вызова [`xmlNanoHTTPScanProxy`](../../docs/core_catalog/bindings/document.lm2#L107749):**

  ```lm2
  document\xml\libxml2\xmlNanoHTTPScanProxy(input_URL)
  ```

  **Реализация C:** [nanohttp.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fnanohttp.c&lang=ru#line-36)

  Источник: [nanohttp.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fnanohttp.h&lang=ru#line-32) · [Адаптер LMX: document.lm2:107743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-107743) · [nanohttp.c:2](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fnanohttp.c&lang=ru#line-2)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_999f21d16578d648).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

<a id="purpose-io"></a>
## Ввод, вывод и буферы

Обработчики ввода связывают URI или файл с чтением байтов. Операции открытия, чтения и закрытия составляют один комплект; регистрация выбирает обработчик для соответствующего источника.

| Аргументы | Назначение и использование |
| --- | --- |
| `ctxt` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `context`, `filename`, `buffer`, `len`, `path`, `matchFunc`, `openFunc`, `readFunc` | Ресурс ввода-вывода и callbacks его открытия, чтения/записи и закрытия. Буфер сопровождается длиной, context/ioctx связывает вызовы одного ресурса. |

- [`document\xml\xmlCheckFilename`](../../docs/core_catalog/bindings/document.lm2#L107953)

  если статистика недоступна на целевой машине,

  **Результат:** 0, если stat завершился неудачно, 2, если stat завершился успешно и файл является каталогом, 1 в противном случае.

  **Форма вызова [`xmlCheckFilename`](../../docs/core_catalog/bindings/document.lm2#L107953):**

  ```lm2
  document\xml\libxml2\xmlCheckFilename(input_path)
  ```

  <a id="worked-capi_bb182d0fdc95d7f7"></a>
  **Пример на LMX · `xmlCheckFilename`**

  Соберём входные данные для `xmlCheckFilename` в одном описании метода.

  ```lm2
  ReadXmlCheckFilename:
      const: @char: path
      return: document\xml\libxml2\XML_DEPRECATED_int
      run:
          return: document\xml\libxml2\xmlCheckFilename(path)
  ```

  При вызове `run` получим значение типа `XML_DEPRECATED_int`. Его можно передать следующему методу с таким же типом входа.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  </details>

  **Реализация C:** [xmlIO.c:635](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=ru#line-635)

  Источник: [xmlIO.c:625](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=ru#line-625) · [xmlIO.h:337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxmlIO.h&lang=ru#line-337) · [Адаптер LMX: document.lm2:107946](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-107946)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_bb182d0fdc95d7f7).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCheckHTTPInput`](../../docs/core_catalog/bindings/document.lm2#L114232)

  **Форма вызова [`xmlCheckHTTPInput`](../../docs/core_catalog/bindings/document.lm2#L114232):**

  ```lm2
  document\xml\libxml2\xmlCheckHTTPInput(input_ctxt input_ret)
  ```

  **Реализация C:** [parserInternals.c:2415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-2415)

  Источник: [xmlIO.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxmlIO.h&lang=ru#line-322) · [Адаптер LMX: document.lm2:114223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-114223)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_ddaab9a35233f1b4).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCheckVersion`](../../docs/core_catalog/bindings/document.lm2#L108185)

  проверьте скомпилированную версию библиотеки на соответствие включенной.

  **Форма вызова [`xmlCheckVersion`](../../docs/core_catalog/bindings/document.lm2#L108185):**

  ```lm2
  document\xml\libxml2\xmlCheckVersion(input_version)
  ```

  **Реализация C:** [parserInternals.c:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-72)

  Источник: [parserInternals.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-66) · [xmlexports.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlexports.h&lang=ru#line-90) · [Адаптер LMX: document.lm2:108180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-108180)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_865b38068cd7cbfc).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCleanupInputCallbacks`](../../docs/core_catalog/bindings/document.lm2#L117146)

  Интерфейсы ввода

  **Форма вызова [`xmlCleanupInputCallbacks`](../../docs/core_catalog/bindings/document.lm2#L117146):**

  ```lm2
  document\xml\libxml2\xmlCleanupInputCallbacks()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  очищает всю входную таблицу callback. это включает в себя встроенный ввод-вывод.

  </details>

  **Реализация C:** [xmlIO.c:2851](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=ru#line-2851)

  Источник: [xmlIO.c:2846](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=ru#line-2846) · [xmlIO.h:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxmlIO.h&lang=ru#line-186) · [Адаптер LMX: document.lm2:117135](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-117135)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_0c74599ac68e6961).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlFileClose`](../../docs/core_catalog/bindings/document.lm2#L117250)

  **Результат:** 0 или -1 error code случай ошибки

  **Форма вызова [`xmlFileClose`](../../docs/core_catalog/bindings/document.lm2#L117250):**

  ```lm2
  document\xml\libxml2\xmlFileClose(input_context)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  </details>

  **Реализация C:** [xmlIO.c:1041](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=ru#line-1041)

  Источник: [xmlIO.c:1034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=ru#line-1034) · [xmlIO.h:352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxmlIO.h&lang=ru#line-352) · [Адаптер LMX: document.lm2:117244](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-117244)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_f8a10795fee2c6ce).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlFileMatch`](../../docs/core_catalog/bindings/document.lm2#L107791)

  **Форма вызова [`xmlFileMatch`](../../docs/core_catalog/bindings/document.lm2#L107791):**

  ```lm2
  document\xml\libxml2\xmlFileMatch(input_filename)
  ```

  **Реализация C:** [xmlIO.c:881](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=ru#line-881)

  Источник: [xmlIO.h:341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxmlIO.h&lang=ru#line-341) · [Адаптер LMX: document.lm2:107786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-107786)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_fa54c07bff3fac4c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlFileOpen`](../../docs/core_catalog/bindings/document.lm2#L107820)

  **Результат:** context IO или NULL в случае сбоя

  **Форма вызова [`xmlFileOpen`](../../docs/core_catalog/bindings/document.lm2#L107820):**

  ```lm2
  document\xml\libxml2\xmlFileOpen(input_filename)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  </details>

  **Реализация C:** [xmlIO.c:953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=ru#line-953)

  Источник: [xmlIO.c:946](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=ru#line-946) · [xmlIO.h:344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxmlIO.h&lang=ru#line-344) · [Адаптер LMX: document.lm2:107814](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-107814)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_7b7547100b950b8e).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlFileRead`](../../docs/core_catalog/bindings/document.lm2#L109284)

  **Результат:** количество прочитанных byte или < 0 в случае сбоя

  **Форма вызова [`xmlFileRead`](../../docs/core_catalog/bindings/document.lm2#L109284):**

  ```lm2
  document\xml\libxml2\xmlFileRead(input_context input_buffer input_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  </details>

  **Реализация C:** [xmlIO.c:969](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=ru#line-969)

  Источник: [xmlIO.c:960](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=ru#line-960) · [xmlIO.h:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxmlIO.h&lang=ru#line-347) · [Адаптер LMX: document.lm2:109274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-109274)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_168eaf0500a016b1).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlIOHTTPClose`](../../docs/core_catalog/bindings/document.lm2#L117256)

  **Форма вызова [`xmlIOHTTPClose`](../../docs/core_catalog/bindings/document.lm2#L117256):**

  ```lm2
  document\xml\libxml2\xmlIOHTTPClose(input_context)
  ```

  **Реализация C:** [nanohttp.c:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fnanohttp.c&lang=ru#line-293)

  Источник: [xmlIO.h:378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxmlIO.h&lang=ru#line-378) · [Адаптер LMX: document.lm2:117244](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-117244) · [nanohttp.c:2](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fnanohttp.c&lang=ru#line-2)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_b612567c44953abb).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlIOHTTPMatch`](../../docs/core_catalog/bindings/document.lm2#L107797)

  IGNORE

  **Форма вызова [`xmlIOHTTPMatch`](../../docs/core_catalog/bindings/document.lm2#L107797):**

  ```lm2
  document\xml\libxml2\xmlIOHTTPMatch(input_filename)
  ```

  **Реализация C:** [nanohttp.c:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fnanohttp.c&lang=ru#line-241)

  Источник: [xmlIO.h:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxmlIO.h&lang=ru#line-355) · [Адаптер LMX: document.lm2:107786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-107786) · [xmlIO.h:358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxmlIO.h&lang=ru#line-358) · [Адаптер LMX: document.lm2:107786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-107786)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_5332422e4e9a7761).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlIOHTTPOpen`](../../docs/core_catalog/bindings/document.lm2#L107825)

  **Форма вызова [`xmlIOHTTPOpen`](../../docs/core_catalog/bindings/document.lm2#L107825):**

  ```lm2
  document\xml\libxml2\xmlIOHTTPOpen(input_filename)
  ```

  **Реализация C:** [nanohttp.c:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fnanohttp.c&lang=ru#line-252)

  Источник: [xmlIO.h:361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxmlIO.h&lang=ru#line-361) · [Адаптер LMX: document.lm2:107814](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-107814)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_58addad0b88a4272).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlIOHTTPOpenW`](../../docs/core_catalog/bindings/document.lm2#L108476)

  **Форма вызова [`xmlIOHTTPOpenW`](../../docs/core_catalog/bindings/document.lm2#L108476):**

  ```lm2
  document\xml\libxml2\xmlIOHTTPOpenW(input_post_uri input_compression)
  ```

  **Реализация C:** [nanohttp.c:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fnanohttp.c&lang=ru#line-265)

  Источник: [xmlIO.h:368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxmlIO.h&lang=ru#line-368) · [Адаптер LMX: document.lm2:108467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-108467) · [nanohttp.c:2](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fnanohttp.c&lang=ru#line-2)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_79f5dce2dd025752).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlIOHTTPRead`](../../docs/core_catalog/bindings/document.lm2#L109294)

  **Форма вызова [`xmlIOHTTPRead`](../../docs/core_catalog/bindings/document.lm2#L109294):**

  ```lm2
  document\xml\libxml2\xmlIOHTTPRead(input_context input_buffer input_len)
  ```

  **Реализация C:** [nanohttp.c:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fnanohttp.c&lang=ru#line-281)

  Источник: [xmlIO.h:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxmlIO.h&lang=ru#line-373) · [Адаптер LMX: document.lm2:109274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-109274) · [nanohttp.c:2](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fnanohttp.c&lang=ru#line-2)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_6aab0cf2d6f129bb).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlPopInputCallbacks`](../../docs/core_catalog/bindings/document.lm2#L117004)

  Очистите верхний callback ввода из stack ввода. это включает в себя встроенный ввод-вывод.

  **Результат:** номер зарегистрированного входного callback или -1 в случае ошибки.

  **Форма вызова [`xmlPopInputCallbacks`](../../docs/core_catalog/bindings/document.lm2#L117004):**

  ```lm2
  document\xml\libxml2\xmlPopInputCallbacks()
  ```

  **Реализация C:** [xmlIO.c:2834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=ru#line-2834)

  Источник: [xmlIO.c:2827](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=ru#line-2827) · [xmlIO.h:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxmlIO.h&lang=ru#line-193) · [Адаптер LMX: document.lm2:116975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-116975)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_bd1c5757646c61a3).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlRegisterDefaultInputCallbacks`](../../docs/core_catalog/bindings/document.lm2#L117182)

  Регистрирует скомпилированные обработчики ввода-вывода по умолчанию.

  **Форма вызова [`xmlRegisterDefaultInputCallbacks`](../../docs/core_catalog/bindings/document.lm2#L117182):**

  ```lm2
  document\xml\libxml2\xmlRegisterDefaultInputCallbacks()
  ```

  **Реализация C:** [xmlIO.c:2823](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=ru#line-2823)

  Источник: [xmlIO.c:2819](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=ru#line-2819) · [xmlIO.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxmlIO.h&lang=ru#line-196) · [Адаптер LMX: document.lm2:117135](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-117135)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_f5a0e0edaa5a7138).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlRegisterHTTPPostCallbacks`](../../docs/core_catalog/bindings/document.lm2#L116952)

  **Форма вызова [`xmlRegisterHTTPPostCallbacks`](../../docs/core_catalog/bindings/document.lm2#L116952):**

  ```lm2
  document\xml\libxml2\xmlRegisterHTTPPostCallbacks()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарел: поддержка HTTP была удалена в 2.15.

  </details>

  **Реализация C:** [nanohttp.c:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fnanohttp.c&lang=ru#line-302)

  Источник: [nanohttp.c:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fnanohttp.c&lang=ru#line-298) · [xmlIO.h:365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxmlIO.h&lang=ru#line-365) · [Адаптер LMX: document.lm2:116874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-116874)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_cd66fbe6e088b682).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlRegisterInputCallbacks`](../../docs/core_catalog/bindings/document.lm2#L116707)

  Зарегистрируйте новый набор callback ввода-вывода для обработки входных данных анализатора.

  **Результат:** зарегистрированный номер обработчика или -1 в случае ошибки

  **Форма вызова [`xmlRegisterInputCallbacks`](../../docs/core_catalog/bindings/document.lm2#L116707):**

  ```lm2
  document\xml\libxml2\xmlRegisterInputCallbacks(input_matchFunc input_openFunc input_readFunc input_closeFunc)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарело: используйте #xmlCtxtSetResourceLoader или аналогичные function.

  </details>

  **Реализация C:** [xmlIO.c:2804](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=ru#line-2804)

  Источник: [xmlIO.c:2792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=ru#line-2792) · [xmlIO.h:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxmlIO.h&lang=ru#line-240) · [Адаптер LMX: document.lm2:116694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-116694)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_71a045f9dc980c1f).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

[Все группы операторов](../operators.ru.md)
