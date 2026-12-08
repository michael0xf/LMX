# Документы XML

Документы XML — библиотеки Apache APR-util и libxml2.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\xml`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| libxml2 | [Справка](../../docs/core_catalog/bindings/scientific_formats_libxml2.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L107393) | Разбор, создание и изменение XML, поиск XPath и проверка документов. |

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

- [`document\xml\xmlFreePattern`](../../docs/core_catalog/bindings/document.lm2#L119732)

  Освободите memory, выделенную `comp`.

  **Форма вызова [`xmlFreePattern`](../../docs/core_catalog/bindings/document.lm2#L119732):**

  ```lm2
  document\xml\libxml2\xmlFreePattern(input_comp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pattern.c:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fpattern.c&lang=ru#line-222)

  Источник: [pattern.c:216](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/pattern.c#L216) · [pattern.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/pattern.h#L45)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_b4104191c4ee0c99).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlFreePatternList`](../../docs/core_catalog/bindings/document.lm2#L119738)

  Освободить memory, выделенную всеми элементами `comp`

  **Форма вызова [`xmlFreePatternList`](../../docs/core_catalog/bindings/document.lm2#L119738):**

  ```lm2
  document\xml\libxml2\xmlFreePatternList(input_comp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pattern.c:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fpattern.c&lang=ru#line-262)

  Источник: [pattern.c:256](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/pattern.c#L256) · [pattern.h:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/pattern.h#L48)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_f8c1573992f99c54).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlFreeStreamCtxt`](../../docs/core_catalog/bindings/document.lm2#L119873)

  Освободите context stream

  **Форма вызова [`xmlFreeStreamCtxt`](../../docs/core_catalog/bindings/document.lm2#L119873):**

  ```lm2
  document\xml\libxml2\xmlFreeStreamCtxt(input_stream)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pattern.c:1548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fpattern.c&lang=ru#line-1548)

  Источник: [pattern.c:1542](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/pattern.c#L1542) · [pattern.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/pattern.h#L80)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_5990d4940586f60c).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlPatternCompileSafe`](../../docs/core_catalog/bindings/document.lm2#L110216)

  Составьте выкройку.

  **Результат:** 0 в случае успеха, 1 в случае ошибки, -1, если memory allocation не удалось.

  **Форма вызова [`xmlPatternCompileSafe`](../../docs/core_catalog/bindings/document.lm2#L110216):**

  ```lm2
  document\xml\libxml2\xmlPatternCompileSafe(input_pattern input_dict input_flags input_namespaces input_patternOut)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pattern.c:2078](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fpattern.c&lang=ru#line-2078)

  Источник: [pattern.c:2065](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/pattern.c#L2065) · [pattern.h:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/pattern.h#L56)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_11a959fa37667ee0).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlPatternFromRoot`](../../docs/core_catalog/bindings/document.lm2#L119691)

  Проверьте, нужно ли рассматривать узор от корня.

  **Результат:** 1, если истинно, 0, если ложно, и -1 в случае ошибки.

  **Форма вызова [`xmlPatternFromRoot`](../../docs/core_catalog/bindings/document.lm2#L119691):**

  ```lm2
  document\xml\libxml2\xmlPatternFromRoot(input_comp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pattern.c:2345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fpattern.c&lang=ru#line-2345)

  Источник: [pattern.c:2338](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/pattern.c#L2338) · [pattern.h:76](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/pattern.h#L76)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_c19eb807171847ae).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlPatternGetStreamCtxt`](../../docs/core_catalog/bindings/document.lm2#L119723)

  Получите context потоковой передачи для этого шаблона. Используйте #xmlFreeStreamCtxt, чтобы освободить context.

  **Результат:** pointer на context или NULL в случае неудачи

  **Форма вызова [`xmlPatternGetStreamCtxt`](../../docs/core_catalog/bindings/document.lm2#L119723):**

  ```lm2
  document\xml\libxml2\xmlPatternGetStreamCtxt(input_comp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pattern.c:2242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fpattern.c&lang=ru#line-2242)

  Источник: [pattern.c:2234](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/pattern.c#L2234) · [pattern.h:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/pattern.h#L78)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_1bb57b191ff8cd26).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlPatternMatch`](../../docs/core_catalog/bindings/document.lm2#L114630)

  Проверьте, соответствует ли узел шаблону

  **Результат:** 1, если соответствует, 0, если нет, и -1 в случае сбоя.

  **Форма вызова [`xmlPatternMatch`](../../docs/core_catalog/bindings/document.lm2#L114630):**

  ```lm2
  document\xml\libxml2\xmlPatternMatch(input_comp input_node)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pattern.c:2218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fpattern.c&lang=ru#line-2218)

  Источник: [pattern.c:2210](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/pattern.c#L2210) · [pattern.h:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/pattern.h#L62)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_504adcf6dcf62f37).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlPatternMaxDepth`](../../docs/core_catalog/bindings/document.lm2#L119698)

  Проверьте максимальную глубину, достижимую по шаблону

  **Результат:** -2, если нет предела (с использованием //), в противном случае — глубина, и -1 в случае ошибки.

  **Форма вызова [`xmlPatternMaxDepth`](../../docs/core_catalog/bindings/document.lm2#L119698):**

  ```lm2
  document\xml\libxml2\xmlPatternMaxDepth(input_comp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pattern.c:2297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fpattern.c&lang=ru#line-2297)

  Источник: [pattern.c:2289](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/pattern.c#L2289) · [pattern.h:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/pattern.h#L72)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_39c96492762a0ae4).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlPatternMinDepth`](../../docs/core_catalog/bindings/document.lm2#L119705)

  Проверьте минимальную глубину, достижимую по шаблону, 0 означает / или . являются частью набора.

  **Результат:** -1 в случае ошибки в противном случае глубина,

  **Форма вызова [`xmlPatternMinDepth`](../../docs/core_catalog/bindings/document.lm2#L119705):**

  ```lm2
  document\xml\libxml2\xmlPatternMinDepth(input_comp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pattern.c:2322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fpattern.c&lang=ru#line-2322)

  Источник: [pattern.c:2314](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/pattern.c#L2314) · [pattern.h:74](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/pattern.h#L74)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_fff975d22ba69cf6).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlPatternStreamable`](../../docs/core_catalog/bindings/document.lm2#L119712)

  Проверьте, является ли шаблон потоковым, т. е. #xmlPatternGetStreamCtxt должен работать.

  **Результат:** 1, если доступна потоковая передача, 0, если нет, и -1 в случае ошибки.

  **Форма вызова [`xmlPatternStreamable`](../../docs/core_catalog/bindings/document.lm2#L119712):**

  ```lm2
  document\xml\libxml2\xmlPatternStreamable(input_comp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pattern.c:2278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fpattern.c&lang=ru#line-2278)

  Источник: [pattern.c:2270](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/pattern.c#L2270) · [pattern.h:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/pattern.h#L70)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_a2945aa41b65f53f).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlPatterncompile`](../../docs/core_catalog/bindings/document.lm2#L110196)

  Составьте выкройку.

  **Результат:** скомпилированная форма паттерна или NULL в случае ошибки

  **Форма вызова [`xmlPatterncompile`](../../docs/core_catalog/bindings/document.lm2#L110196):**

  ```lm2
  document\xml\libxml2\xmlPatterncompile(input_pattern input_dict input_flags input_namespaces)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pattern.c:2203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fpattern.c&lang=ru#line-2203)

  Источник: [pattern.c:2193](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/pattern.c#L2193) · [pattern.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/pattern.h#L51)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_f04d436c85b1fcb3).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlStreamPop`](../../docs/core_catalog/bindings/document.lm2#L119856)

  оттолкнуться на один уровень от stream.

  **Результат:** -1 в случае ошибки, 0 в противном случае.

  **Форма вызова [`xmlStreamPop`](../../docs/core_catalog/bindings/document.lm2#L119856):**

  ```lm2
  document\xml\libxml2\xmlStreamPop(input_stream)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pattern.c:2001](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fpattern.c&lang=ru#line-2001)

  Источник: [pattern.c:1994](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/pattern.c#L1994) · [pattern.h:95](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/pattern.h#L95)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_a510e8c2c6d1e8c1).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlStreamPush`](../../docs/core_catalog/bindings/document.lm2#L115096)

  Вставляйте новые данные в stream. примечание: если вызов #xmlPatterncompile указывает на словарь, то ожидается, что string name и ns будут взяты из словаря. И `name`, и `ns`, будучи NULL, означают /, то есть корень документа. Это также может действовать как сброс. В противном случае function будет действовать так, как если бы ей был присвоен элемент-узел.

  **Результат:** -1 в случае ошибки, 1, если текущее состояние stream совпадает, и 0 в противном случае.

  **Форма вызова [`xmlStreamPush`](../../docs/core_catalog/bindings/document.lm2#L115096):**

  ```lm2
  document\xml\libxml2\xmlStreamPush(input_stream input_name input_ns)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pattern.c:1940](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fpattern.c&lang=ru#line-1940)

  Источник: [pattern.c:1925](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/pattern.c#L1925) · [pattern.h:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/pattern.h#L87)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_14727a8fbe2a029f).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlStreamPushAttr`](../../docs/core_catalog/bindings/document.lm2#L115105)

  Вставьте новые данные атрибутов в stream.

  **Результат:** -1 в случае ошибки, 1, если текущее состояние stream совпадает, и 0 в противном случае.

  **Форма вызова [`xmlStreamPushAttr`](../../docs/core_catalog/bindings/document.lm2#L115105):**

  ```lm2
  document\xml\libxml2\xmlStreamPushAttr(input_stream input_name input_ns)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pattern.c:1989](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fpattern.c&lang=ru#line-1989)

  Источник: [pattern.c:1971](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/pattern.c#L1971) · [pattern.h:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/pattern.h#L91)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_b6787248c3e97fb9).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlStreamPushNode`](../../docs/core_catalog/bindings/document.lm2#L115126)

  Вставляйте новые данные в stream. примечание: если вызов #xmlPatterncompile указывает на словарь, то ожидается, что string name и ns будут взяты из словаря. И `name`, и `ns`, будучи NULL, означают /, то есть корень документа. Это также может действовать как сброс. В отличие от #xmlStreamPush, эта function может быть снабжена узлами type: элемент-, атрибут-, текст-, раздел-cdata-, комментарий- и узел-инструкции по обработке.

  **Результат:** -1 в случае ошибки, 1, если текущее состояние stream совпадает, и 0 в противном случае.

  **Форма вызова [`xmlStreamPushNode`](../../docs/core_catalog/bindings/document.lm2#L115126):**

  ```lm2
  document\xml\libxml2\xmlStreamPushNode(input_stream input_name input_ns input_nodeType)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pattern.c:1963](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fpattern.c&lang=ru#line-1963)

  Источник: [pattern.c:1945](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/pattern.c#L1945) · [pattern.h:82](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/pattern.h#L82)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_9b9f862e4e5fa34a).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlStreamWantsAnyNode`](../../docs/core_catalog/bindings/document.lm2#L119864)

  Запросите, нужно ли дополнительно снабжать шаблон потоковой передачи текстовыми узлами, узлами разделов cdata, комментариями и инструкциями по обработке. Если результатом является 0, то необходимо отправить только узлы-элементы и узлы-атрибуты.

  **Результат:** 1 в случае необходимости узлов вышеописанных type, 0 в противном случае. -1 об ошибках API.

  **Форма вызова [`xmlStreamWantsAnyNode`](../../docs/core_catalog/bindings/document.lm2#L119864):**

  ```lm2
  document\xml\libxml2\xmlStreamWantsAnyNode(input_stream)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pattern.c:2047](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fpattern.c&lang=ru#line-2047)

  Источник: [pattern.c:2036](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/pattern.c#L2036) · [pattern.h:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/pattern.h#L97)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_cd7c181271118f53).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextReaderPreservePattern`](../../docs/core_catalog/bindings/document.lm2#L115403)

  Это сообщает считывателю XML сохранять все узлы, соответствующие шаблону. Вызывающий также должен использовать #xmlTextReaderCurrentDoc, чтобы сохранить handle результирующего документа после завершения синтаксического анализа.

  **Результат:** неотрицательное число в случае успеха и -1 в случае ошибки.

  **Форма вызова [`xmlTextReaderPreservePattern`](../../docs/core_catalog/bindings/document.lm2#L115403):**

  ```lm2
  document\xml\libxml2\xmlTextReaderPreservePattern(input_reader input_pattern input_namespaces)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlreader.c:3851](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=ru#line-3851)

  Источник: [xmlreader.c:3840](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlreader.c#L3840) · [xmlreader.h:285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L285)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_936ce7ac85ef8c70).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

### Построение автомата

| Аргументы | Назначение и использование |
| --- | --- |
| `am`, `from`, `to`, `token`, `data`, `min`, `max`, `token2` | Автомат, исходное/целевое состояние и метка перехода. Min/max/counter ограничивают повторения; data передаётся обработчику перехода. |

- [`document\xml\xmlAutomataCompile`](../../docs/core_catalog/bindings/document.lm2#L118294)

  Скомпилируйте автоматы в Reg Exp, готовый к выполнению. После этого автоматы должны быть свободны.

  **Результат:** скомпилированное регулярное выражение или NULL в случае ошибки

  **Форма вызова [`xmlAutomataCompile`](../../docs/core_catalog/bindings/document.lm2#L118294):**

  ```lm2
  document\xml\libxml2\xmlAutomataCompile(input_am)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlregexp.c:6366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=ru#line-6366)

  Источник: [xmlregexp.c:6356](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlregexp.c#L6356) · [xmlautomata.h:153](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlautomata.h#L153)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_73c1265e67b2cbc2).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlAutomataGetInitState`](../../docs/core_catalog/bindings/document.lm2#L118305)

  Поиск начального состояния

  **Результат:** начальное состояние автоматов

  **Форма вызова [`xmlAutomataGetInitState`](../../docs/core_catalog/bindings/document.lm2#L118305):**

  ```lm2
  document\xml\libxml2\xmlAutomataGetInitState(input_am)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlregexp.c:5703](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=ru#line-5703)

  Источник: [xmlregexp.c:5694](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlregexp.c#L5694) · [xmlautomata.h:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlautomata.h#L52)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_07df8119261b24cb).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlAutomataIsDeterminist`](../../docs/core_catalog/bindings/document.lm2#L118273)

  Проверяет, является ли автомат детерминированным.

  **Результат:** 1, если истинно, 0, если нет, и -1 в случае ошибки.

  **Форма вызова [`xmlAutomataIsDeterminist`](../../docs/core_catalog/bindings/document.lm2#L118273):**

  ```lm2
  document\xml\libxml2\xmlAutomataIsDeterminist(input_am)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlregexp.c:6388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=ru#line-6388)

  Источник: [xmlregexp.c:6379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlregexp.c#L6379) · [xmlautomata.h:156](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlautomata.h#L156)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_2374d5b61f79312d).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlAutomataNewAllTrans`](../../docs/core_catalog/bindings/document.lm2#L110696)

  Если `to` равен NULL, это сначала создает новое целевое состояние в автоматах, а затем добавляет переход ALL из состояния `from` в целевое состояние. Этот переход является эпсилон-переходом, разрешенным только тогда, когда все переходы из узла `from` активированы.

  **Результат:** целевое состояние или NULL в случае ошибки

  **Форма вызова [`xmlAutomataNewAllTrans`](../../docs/core_catalog/bindings/document.lm2#L110696):**

  ```lm2
  document\xml\libxml2\xmlAutomataNewAllTrans(input_am input_from input_to input_lax)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlregexp.c:6273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=ru#line-6273)

  Источник: [xmlregexp.c:6258](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlregexp.c#L6258) · [xmlautomata.h:124](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlautomata.h#L124)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_e2dc667c7bbeae5e).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlAutomataNewCountTrans`](../../docs/core_catalog/bindings/document.lm2#L110823)

  Если `to` равен NULL, это сначала создает новое целевое состояние в автоматах, а затем добавляет переход из состояния `from` в целевое состояние, активируемое последовательным вводом значения `token` и номер которого находится между `min` и `max`.

  **Результат:** целевое состояние или NULL в случае ошибки

  **Форма вызова [`xmlAutomataNewCountTrans`](../../docs/core_catalog/bindings/document.lm2#L110823):**

  ```lm2
  document\xml\libxml2\xmlAutomataNewCountTrans(input_am input_from input_to input_token input_min input_max input_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlregexp.c:6008](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=ru#line-6008)

  Источник: [xmlregexp.c:5990](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlregexp.c#L5990) · [xmlautomata.h:86](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlautomata.h#L86)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_73d72b15e254bb0a).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlAutomataNewCountTrans2`](../../docs/core_catalog/bindings/document.lm2#L110761)

  Если `to` равен NULL, это сначала создает новое целевое состояние в автоматах, а затем добавляет переход из состояния `from` в целевое состояние, активируемое последовательным вводом значений `token` и `token2` и номер которого находится между `min` и `max`

  **Результат:** целевое состояние или NULL в случае ошибки

  **Форма вызова [`xmlAutomataNewCountTrans2`](../../docs/core_catalog/bindings/document.lm2#L110761):**

  ```lm2
  document\xml\libxml2\xmlAutomataNewCountTrans2(input_am input_from input_to input_token input_token2 input_min input_max input_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlregexp.c:5913](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=ru#line-5913)

  Источник: [xmlregexp.c:5894](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlregexp.c#L5894) · [xmlautomata.h:95](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlautomata.h#L95)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_de0a705aabe03bd0).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlAutomataNewCountedTrans`](../../docs/core_catalog/bindings/document.lm2#L110666)

  Если `to` равен NULL, это сначала создает новое целевое состояние в автомате, а затем добавляет эпсилон-переход из состояния `from` в целевое состояние, что увеличит предоставленный счетчик.

  **Результат:** целевое состояние или NULL в случае ошибки

  **Форма вызова [`xmlAutomataNewCountedTrans`](../../docs/core_catalog/bindings/document.lm2#L110666):**

  ```lm2
  document\xml\libxml2\xmlAutomataNewCountedTrans(input_am input_from input_to input_counter)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlregexp.c:6322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=ru#line-6322)

  Источник: [xmlregexp.c:6308](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlregexp.c#L6308) · [xmlautomata.h:135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlautomata.h#L135)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_c90fdcbc5703584f).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlAutomataNewCounter`](../../docs/core_catalog/bindings/document.lm2#L110616)

  Создать новый счетчик

  **Результат:** номер счетчика или -1 в случае ошибки

  **Форма вызова [`xmlAutomataNewCounter`](../../docs/core_catalog/bindings/document.lm2#L110616):**

  ```lm2
  document\xml\libxml2\xmlAutomataNewCounter(input_am input_min input_max)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlregexp.c:6294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=ru#line-6294)

  Источник: [xmlregexp.c:6283](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlregexp.c#L6283) · [xmlautomata.h:147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlautomata.h#L147)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_8c58b7861cf116e2).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlAutomataNewCounterTrans`](../../docs/core_catalog/bindings/document.lm2#L110677)

  Если `to` равен NULL, это сначала создает новое целевое состояние в автоматах, а затем добавляет эпсилон-переход из состояния `from` в целевое состояние, которое будет разрешено только в том случае, если счетчик находится в правильном диапазоне.

  **Результат:** целевое состояние или NULL в случае ошибки

  **Форма вызова [`xmlAutomataNewCounterTrans`](../../docs/core_catalog/bindings/document.lm2#L110677):**

  ```lm2
  document\xml\libxml2\xmlAutomataNewCounterTrans(input_am input_from input_to input_counter)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlregexp.c:6346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=ru#line-6346)

  Источник: [xmlregexp.c:6332](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlregexp.c#L6332) · [xmlautomata.h:141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlautomata.h#L141)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_62ead8ceac0608b0).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlAutomataNewEpsilon`](../../docs/core_catalog/bindings/document.lm2#L110647)

  Если `to` равен NULL, это сначала создает новое целевое состояние в автоматах, а затем добавляет эпсилон-переход из состояния `from` в целевое состояние.

  **Результат:** целевое состояние или NULL в случае ошибки

  **Форма вызова [`xmlAutomataNewEpsilon`](../../docs/core_catalog/bindings/document.lm2#L110647):**

  ```lm2
  document\xml\libxml2\xmlAutomataNewEpsilon(input_am input_from input_to)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlregexp.c:6248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=ru#line-6248)

  Источник: [xmlregexp.c:6235](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlregexp.c#L6235) · [xmlautomata.h:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlautomata.h#L130)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_c5328f496a6c28ae).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlAutomataNewNegTrans`](../../docs/core_catalog/bindings/document.lm2#L110720)

  Если `to` равен NULL, это сначала создает новое целевое состояние в автоматах, а затем добавляет переход из `from` в целевое состояние, активируемое любым значением, кроме (`token`,`token2`) . Обратите внимание, что если `token2` не NULL, то (X, NULL) не будет соответствовать семантике XSD \#\#other

  **Результат:** целевое состояние или NULL в случае ошибки

  **Форма вызова [`xmlAutomataNewNegTrans`](../../docs/core_catalog/bindings/document.lm2#L110720):**

  ```lm2
  document\xml\libxml2\xmlAutomataNewNegTrans(input_am input_from input_to input_token input_token2 input_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlregexp.c:5846](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=ru#line-5846)

  Источник: [xmlregexp.c:5828](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlregexp.c#L5828) · [xmlautomata.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlautomata.h#L77)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_e3794d415376009d).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlAutomataNewOnceTrans`](../../docs/core_catalog/bindings/document.lm2#L110838)

  Если `to` равен NULL, то это создает сначала новое целевое состояние в автоматах, а затем добавляет переход из `from` в целевое состояние, активируемое последовательным вводом значения `token` и номер которого находится между `min` и `max`, причем этот переход может быть только пересек один раз.

  **Результат:** целевое состояние или NULL в случае ошибки

  **Форма вызова [`xmlAutomataNewOnceTrans`](../../docs/core_catalog/bindings/document.lm2#L110838):**

  ```lm2
  document\xml\libxml2\xmlAutomataNewOnceTrans(input_am input_from input_to input_token input_min input_max input_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlregexp.c:6174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=ru#line-6174)

  Источник: [xmlregexp.c:6155](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlregexp.c#L6155) · [xmlautomata.h:105](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlautomata.h#L105)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_9543f77ca350f07d).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlAutomataNewOnceTrans2`](../../docs/core_catalog/bindings/document.lm2#L110777)

  Если `to` равен NULL, это сначала создает новое целевое состояние в автоматах, а затем добавляет переход из состояния `from` в целевое состояние, активируемое последовательным вводом значений `token` и `token2` и номер которого находится между `min` и `max`, причем этот переход можно пересечь только один раз.

  **Результат:** целевое состояние или NULL в случае ошибки

  **Форма вызова [`xmlAutomataNewOnceTrans2`](../../docs/core_catalog/bindings/document.lm2#L110777):**

  ```lm2
  document\xml\libxml2\xmlAutomataNewOnceTrans2(input_am input_from input_to input_token input_token2 input_min input_max input_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlregexp.c:6086](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=ru#line-6086)

  Источник: [xmlregexp.c:6066](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlregexp.c#L6066) · [xmlautomata.h:114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlautomata.h#L114)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_7fa71123c535976e).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlAutomataNewState`](../../docs/core_catalog/bindings/document.lm2#L118312)

  Создать новое отключенное состояние в автоматах

  **Результат:** новое состояние или NULL в случае ошибки

  **Форма вызова [`xmlAutomataNewState`](../../docs/core_catalog/bindings/document.lm2#L118312):**

  ```lm2
  document\xml\libxml2\xmlAutomataNewState(input_am)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlregexp.c:6229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=ru#line-6229)

  Источник: [xmlregexp.c:6220](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlregexp.c#L6220) · [xmlautomata.h:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlautomata.h#L59)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_04f3d747cc7b6e5d).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlAutomataNewTransition`](../../docs/core_catalog/bindings/document.lm2#L110797)

  Добавьте переход.

  **Результат:** целевое состояние или NULL в случае ошибки

  **Форма вызова [`xmlAutomataNewTransition`](../../docs/core_catalog/bindings/document.lm2#L110797):**

  ```lm2
  document\xml\libxml2\xmlAutomataNewTransition(input_am input_from input_to input_token input_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlregexp.c:5743](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=ru#line-5743)

  Источник: [xmlregexp.c:5726](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlregexp.c#L5726) · [xmlautomata.h:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlautomata.h#L62)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_76eb637c9ec92c89).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlAutomataNewTransition2`](../../docs/core_catalog/bindings/document.lm2#L110733)

  Если `to` равен NULL, это сначала создает новое целевое состояние в автоматах, а затем добавляет переход из состояния `from` в целевое состояние, активируемое значением `token`.

  **Результат:** целевое состояние или NULL в случае ошибки

  **Форма вызова [`xmlAutomataNewTransition2`](../../docs/core_catalog/bindings/document.lm2#L110733):**

  ```lm2
  document\xml\libxml2\xmlAutomataNewTransition2(input_am input_from input_to input_token input_token2 input_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlregexp.c:5786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=ru#line-5786)

  Источник: [xmlregexp.c:5770](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlregexp.c#L5770) · [xmlautomata.h:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlautomata.h#L69)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_dbc3e2c06b908f86).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlAutomataSetFinalState`](../../docs/core_catalog/bindings/document.lm2#L110630)

  Делает это состояние окончательным.

  **Результат:** 0 или -1 в случае ошибки.

  **Форма вызова [`xmlAutomataSetFinalState`](../../docs/core_catalog/bindings/document.lm2#L110630):**

  ```lm2
  document\xml\libxml2\xmlAutomataSetFinalState(input_am input_state)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlregexp.c:5719](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=ru#line-5719)

  Источник: [xmlregexp.c:5709](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlregexp.c#L5709) · [xmlautomata.h:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlautomata.h#L55)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_a0faf7226d723b19).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlFreeAutomata`](../../docs/core_catalog/bindings/document.lm2#L118283)

  Освободите автомат

  **Форма вызова [`xmlFreeAutomata`](../../docs/core_catalog/bindings/document.lm2#L118283):**

  ```lm2
  document\xml\libxml2\xmlFreeAutomata(input_am)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlregexp.c:5673](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=ru#line-5673)

  Источник: [xmlregexp.c:5665](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlregexp.c#L5665) · [xmlautomata.h:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlautomata.h#L48)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_ef5d71770a668b87).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNewAutomata`](../../docs/core_catalog/bindings/document.lm2#L117129)

  Здание API

  **Результат:** новый object или NULL в случае сбоя

  **Форма вызова [`xmlNewAutomata`](../../docs/core_catalog/bindings/document.lm2#L117129):**

  ```lm2
  document\xml\libxml2\xmlNewAutomata()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [xmlregexp.c:5643](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=ru#line-5643)

  Источник: [xmlregexp.c:5635](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlregexp.c#L5635) · [xmlautomata.h:40](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlautomata.h#L40)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_774b0c54f6a285af).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

### Регулярные выражения и контексты выполнения

| Аргументы | Назначение и использование |
| --- | --- |
| `exec`, `regexp`, `comp`, `value`, `data`, `nbval`, `nbneg`, `values` | Скомпилированное regex, контекст выполнения и очередной token. Callback/data получают события, values/nbval возвращают допустимые следующие значения. |

- [`document\xml\xmlRegExecErrInfo`](../../docs/core_catalog/bindings/document.lm2#L114711)

  Извлеките информацию об ошибке из выполнения регулярного выражения. parameter `string` будет обновлен с добавленным и непринятым значением. parameter `values` должен указывать на array pointer string `nbval` при возврате. nbval будет содержать количество возможных string в этом состоянии, и array `values` будет обновлен с их учетом. Возвращенные строковые значения будут освобождены с помощью context `exec`, и их не нужно освобождать.

  **Результат:** 0 в случае успеха или -1 в случае ошибки.

  **Форма вызова [`xmlRegExecErrInfo`](../../docs/core_catalog/bindings/document.lm2#L114711):**

  ```lm2
  document\xml\libxml2\xmlRegExecErrInfo(input_exec input_string input_nbval input_nbneg input_values input_terminal)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlregexp.c:4456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=ru#line-4456)

  Источник: [xmlregexp.c:4436](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlregexp.c#L4436) · [xmlregexp.h:100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlregexp.h#L100)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_37d497b18f16a3b1).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Регулярные выражения](https://ru.wikipedia.org/wiki/%D0%A0%D0%B5%D0%B3%D1%83%D0%BB%D1%8F%D1%80%D0%BD%D1%8B%D0%B5_%D0%B2%D1%8B%D1%80%D0%B0%D0%B6%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlRegExecNextValues`](../../docs/core_catalog/bindings/document.lm2#L114686)

  Извлеките информацию из выполнения регулярного выражения. parameter `values` должен указывать на array pointer string `nbval` при возврате. nbval будет содержать количество возможных string в этом состоянии, и array `values` будет обновлен с их учетом. Возвращенные строковые значения будут освобождены с помощью context `exec`, и их не нужно освобождать.

  **Результат:** 0 в случае успеха или -1 в случае ошибки.

  **Форма вызова [`xmlRegExecNextValues`](../../docs/core_catalog/bindings/document.lm2#L114686):**

  ```lm2
  document\xml\libxml2\xmlRegExecNextValues(input_exec input_nbval input_nbneg input_values input_terminal)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlregexp.c:4431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=ru#line-4431)

  Источник: [xmlregexp.c:4413](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlregexp.c#L4413) · [xmlregexp.h:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlregexp.h#L93)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_b6c1f11ec205426d).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Регулярные выражения](https://ru.wikipedia.org/wiki/%D0%A0%D0%B5%D0%B3%D1%83%D0%BB%D1%8F%D1%80%D0%BD%D1%8B%D0%B5_%D0%B2%D1%8B%D1%80%D0%B0%D0%B6%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlRegExecPushString`](../../docs/core_catalog/bindings/document.lm2#L114646)

  Нажмите один входной token в context выполнения.

  **Результат:** 1, если регулярное выражение достигло конечного состояния, 0, если оно не окончательное, и отрицательное значение в случае ошибки.

  **Форма вызова [`xmlRegExecPushString`](../../docs/core_catalog/bindings/document.lm2#L114646):**

  ```lm2
  document\xml\libxml2\xmlRegExecPushString(input_exec input_value input_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlregexp.c:4196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=ru#line-4196)

  Источник: [xmlregexp.c:4184](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlregexp.c#L4184) · [xmlregexp.h:81](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlregexp.h#L81)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_b3dd04b21d789d73).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Регулярные выражения](https://ru.wikipedia.org/wiki/%D0%A0%D0%B5%D0%B3%D1%83%D0%BB%D1%8F%D1%80%D0%BD%D1%8B%D0%B5_%D0%B2%D1%8B%D1%80%D0%B0%D0%B6%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlRegExecPushString2`](../../docs/core_catalog/bindings/document.lm2#L114664)

  Нажмите один входной token в context выполнения.

  **Результат:** 1, если регулярное выражение достигло конечного состояния, 0, если оно не окончательное, и отрицательное значение в случае ошибки.

  **Форма вызова [`xmlRegExecPushString2`](../../docs/core_catalog/bindings/document.lm2#L114664):**

  ```lm2
  document\xml\libxml2\xmlRegExecPushString2(input_exec input_value input_value2 input_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlregexp.c:4214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=ru#line-4214)

  Источник: [xmlregexp.c:4201](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlregexp.c#L4201) · [xmlregexp.h:86](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlregexp.h#L86)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_cb4af7b2e00350f7).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Регулярные выражения](https://ru.wikipedia.org/wiki/%D0%A0%D0%B5%D0%B3%D1%83%D0%BB%D1%8F%D1%80%D0%BD%D1%8B%D0%B5_%D0%B2%D1%8B%D1%80%D0%B0%D0%B6%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlRegFreeExecCtxt`](../../docs/core_catalog/bindings/document.lm2#L119781)

  Освободите structure, связанные с context оценки регулярного выражения.

  **Форма вызова [`xmlRegFreeExecCtxt`](../../docs/core_catalog/bindings/document.lm2#L119781):**

  ```lm2
  document\xml\libxml2\xmlRegFreeExecCtxt(input_exec)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlregexp.c:3674](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=ru#line-3674)

  Источник: [xmlregexp.c:3666](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlregexp.c#L3666) · [xmlregexp.h:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlregexp.h#L78)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_22a11015eb53cdb2).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlRegFreeRegexp`](../../docs/core_catalog/bindings/document.lm2#L119802)

  Освободите регулярное выражение.

  **Форма вызова [`xmlRegFreeRegexp`](../../docs/core_catalog/bindings/document.lm2#L119802):**

  ```lm2
  document\xml\libxml2\xmlRegFreeRegexp(input_regexp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlregexp.c:5597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=ru#line-5597)

  Источник: [xmlregexp.c:5591](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlregexp.c#L5591) · [xmlregexp.h:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlregexp.h#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_901c4a0771c995a7).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Регулярные выражения](https://ru.wikipedia.org/wiki/%D0%A0%D0%B5%D0%B3%D1%83%D0%BB%D1%8F%D1%80%D0%BD%D1%8B%D0%B5_%D0%B2%D1%8B%D1%80%D0%B0%D0%B6%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlRegNewExecCtxt`](../../docs/core_catalog/bindings/document.lm2#L114742)

  Прогрессивный API

  **Результат:** новый context

  **Форма вызова [`xmlRegNewExecCtxt`](../../docs/core_catalog/bindings/document.lm2#L114742):**

  ```lm2
  document\xml\libxml2\xmlRegNewExecCtxt(input_comp input_callback input_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlregexp.c:3615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=ru#line-3615)

  Источник: [xmlregexp.c:3603](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlregexp.c#L3603) · [xmlregexp.h:68](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlregexp.h#L68)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_cbd561e9ff74475c).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlRegexpCompile`](../../docs/core_catalog/bindings/document.lm2#L117836)

  POSIX похож на API

  **Результат:** скомпилированное выражение или NULL в случае ошибки

  **Форма вызова [`xmlRegexpCompile`](../../docs/core_catalog/bindings/document.lm2#L117836):**

  ```lm2
  document\xml\libxml2\xmlRegexpCompile(input_regexp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlregexp.c:5486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=ru#line-5486)

  Источник: [xmlregexp.c:5475](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlregexp.c#L5475) · [xmlregexp.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlregexp.h#L39)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_cfa196f97efa8598).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Регулярные выражения](https://ru.wikipedia.org/wiki/%D0%A0%D0%B5%D0%B3%D1%83%D0%BB%D1%8F%D1%80%D0%BD%D1%8B%D0%B5_%D0%B2%D1%8B%D1%80%D0%B0%D0%B6%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlRegexpExec`](../../docs/core_catalog/bindings/document.lm2#L114725)

  Проверьте, соответствует ли регулярное выражение string.

  **Результат:** 1, если соответствует, 0, если нет, и отрицательное значение в случае ошибки.

  **Форма вызова [`xmlRegexpExec`](../../docs/core_catalog/bindings/document.lm2#L114725):**

  ```lm2
  document\xml\libxml2\xmlRegexpExec(input_comp input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlregexp.c:5536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=ru#line-5536)

  Источник: [xmlregexp.c:5528](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlregexp.c#L5528) · [xmlregexp.h:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlregexp.h#L46)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_b83ad0672e4d4a19).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Регулярные выражения](https://ru.wikipedia.org/wiki/%D0%A0%D0%B5%D0%B3%D1%83%D0%BB%D1%8F%D1%80%D0%BD%D1%8B%D0%B5_%D0%B2%D1%8B%D1%80%D0%B0%D0%B6%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlRegexpIsDeterminist`](../../docs/core_catalog/bindings/document.lm2#L119793)

  Проверьте, является ли регулярное выражение детерминированным.

  **Результат:** 1, если да, 0, если нет, и отрицательное значение в случае ошибки.

  **Форма вызова [`xmlRegexpIsDeterminist`](../../docs/core_catalog/bindings/document.lm2#L119793):**

  ```lm2
  document\xml\libxml2\xmlRegexpIsDeterminist(input_comp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlregexp.c:5558](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=ru#line-5558)

  Источник: [xmlregexp.c:5542](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlregexp.c#L5542) · [xmlregexp.h:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlregexp.h#L53)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_72e43d2b92ba2845).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Регулярные выражения](https://ru.wikipedia.org/wiki/%D0%A0%D0%B5%D0%B3%D1%83%D0%BB%D1%8F%D1%80%D0%BD%D1%8B%D0%B5_%D0%B2%D1%8B%D1%80%D0%B0%D0%B6%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlRegexpPrint`](../../docs/core_catalog/bindings/document.lm2#L109335)

  **Форма вызова [`xmlRegexpPrint`](../../docs/core_catalog/bindings/document.lm2#L109335):**

  ```lm2
  document\xml\libxml2\xmlRegexpPrint(input_output input_regexp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlregexp.c:5471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=ru#line-5471)

  Источник: [xmlregexp.h:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlregexp.h#L50)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_a4233b219c513477).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Регулярные выражения](https://ru.wikipedia.org/wiki/%D0%A0%D0%B5%D0%B3%D1%83%D0%BB%D1%8F%D1%80%D0%BD%D1%8B%D0%B5_%D0%B2%D1%8B%D1%80%D0%B0%D0%B6%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

### Выражения XPointer

| Аргументы | Назначение и использование |
| --- | --- |
| `ctx`, `doc` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `str`, `here`, `origin` | Текст выражения или скомпилированная форма и место результата. Node/here/origin задают узлы контекста XPath/XPointer. |

- [`document\xml\xmlXPtrEval`](../../docs/core_catalog/bindings/document.lm2#L110230)

  Оцените выражение XPointer.

  **Результат:** xmlXPathObject, полученный в результате оценки, или NULL в случае ошибки.

  **Форма вызова [`xmlXPtrEval`](../../docs/core_catalog/bindings/document.lm2#L110230):**

  ```lm2
  document\xml\libxml2\xmlXPtrEval(input_str input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xpointer.c:607](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpointer.c&lang=ru#line-607)

  Источник: [xpointer.c:595](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpointer.c#L595) · [xpointer.h:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpointer.h#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_25050b49d133e7b1).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlXPtrNewContext`](../../docs/core_catalog/bindings/document.lm2#L112269)

  function.

  **Результат:** только что выделенный xmlXPathContext.

  **Форма вызова [`xmlXPtrNewContext`](../../docs/core_catalog/bindings/document.lm2#L112269):**

  ```lm2
  document\xml\libxml2\xmlXPtrNewContext(input_doc input_here input_origin)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xpointer.c:583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpointer.c&lang=ru#line-583)

  Источник: [xpointer.c:572](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpointer.c#L572) · [xpointer.h:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpointer.h#L35)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_ae34408b12da7ffa).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

<a id="purpose-network"></a>
## Получение внешних документов

HTTP-помощники загружают внешний ресурс и предоставляют код ответа, заголовки и поток содержимого. Полученный сетевой контекст закрывают после чтения.

| Аргументы | Назначение и использование |
| --- | --- |
| `ctx`, `ctxt` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `URL`, `contentType`, `filename`, `method`, `input`, `ilen`, `headers`, `redir` | Адрес, HTTP-метод, тело с длиной и заголовки. ContentType/redir принимают сведения ответа; dest/len предоставляют буфер чтения тела. |

- [`document\xml\xmlNanoHTTPAuthHeader`](../../docs/core_catalog/bindings/document.lm2#L117424)

  **Форма вызова [`xmlNanoHTTPAuthHeader`](../../docs/core_catalog/bindings/document.lm2#L117424):**

  ```lm2
  document\xml\libxml2\xmlNanoHTTPAuthHeader(input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nanohttp.c:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fnanohttp.c&lang=ru#line-186)

  Источник: [nanohttp.h:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/nanohttp.h#L69) · [nanohttp.c:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/nanohttp.c#L2)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_e159a90b65314056).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNanoHTTPCleanup`](../../docs/core_catalog/bindings/document.lm2#L117040)

  **Форма вызова [`xmlNanoHTTPCleanup`](../../docs/core_catalog/bindings/document.lm2#L117040):**

  ```lm2
  document\xml\libxml2\xmlNanoHTTPCleanup()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [nanohttp.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fnanohttp.c&lang=ru#line-28)

  Источник: [nanohttp.c:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/nanohttp.c#L24) · [nanohttp.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/nanohttp.h#L29)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_a6ed54e84f47c364).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNanoHTTPClose`](../../docs/core_catalog/bindings/document.lm2#L117376)

  **Форма вызова [`xmlNanoHTTPClose`](../../docs/core_catalog/bindings/document.lm2#L117376):**

  ```lm2
  document\xml\libxml2\xmlNanoHTTPClose(input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nanohttp.c:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fnanohttp.c&lang=ru#line-89)

  Источник: [nanohttp.h:95](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/nanohttp.h#L95) · [nanohttp.c:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/nanohttp.c#L2)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_204366aa37c4d91e).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNanoHTTPContentLength`](../../docs/core_catalog/bindings/document.lm2#L117362)

  **Форма вызова [`xmlNanoHTTPContentLength`](../../docs/core_catalog/bindings/document.lm2#L117362):**

  ```lm2
  document\xml\libxml2\xmlNanoHTTPContentLength(input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nanohttp.c:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fnanohttp.c&lang=ru#line-197)

  Источник: [nanohttp.h:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/nanohttp.h#L75) · [nanohttp.c:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/nanohttp.c#L2)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_60f7fa9c1e6274db).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNanoHTTPEncoding`](../../docs/core_catalog/bindings/document.lm2#L117429)

  **Форма вызова [`xmlNanoHTTPEncoding`](../../docs/core_catalog/bindings/document.lm2#L117429):**

  ```lm2
  document\xml\libxml2\xmlNanoHTTPEncoding(input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nanohttp.c:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fnanohttp.c&lang=ru#line-219)

  Источник: [nanohttp.h:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/nanohttp.h#L78) · [nanohttp.c:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/nanohttp.c#L2)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_b6aca7df5bc60724).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNanoHTTPFetch`](../../docs/core_catalog/bindings/document.lm2#L108444)

  **Форма вызова [`xmlNanoHTTPFetch`](../../docs/core_catalog/bindings/document.lm2#L108444):**

  ```lm2
  document\xml\libxml2\xmlNanoHTTPFetch(input_URL input_filename input_contentType)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nanohttp.c:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fnanohttp.c&lang=ru#line-147)

  Источник: [nanohttp.h:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/nanohttp.h#L35) · [nanohttp.c:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/nanohttp.c#L2)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_77d761177be086e3).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNanoHTTPInit`](../../docs/core_catalog/bindings/document.lm2#L117045)

  **Форма вызова [`xmlNanoHTTPInit`](../../docs/core_catalog/bindings/document.lm2#L117045):**

  ```lm2
  document\xml\libxml2\xmlNanoHTTPInit()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [nanohttp.c:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fnanohttp.c&lang=ru#line-21)

  Источник: [nanohttp.c:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/nanohttp.c#L17) · [nanohttp.h:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/nanohttp.h#L26)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_6d0bbe59924a0ce3).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNanoHTTPMethod`](../../docs/core_catalog/bindings/document.lm2#L108348)

  **Форма вызова [`xmlNanoHTTPMethod`](../../docs/core_catalog/bindings/document.lm2#L108348):**

  ```lm2
  document\xml\libxml2\xmlNanoHTTPMethod(input_URL input_method input_input input_contentType input_headers input_ilen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nanohttp.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fnanohttp.c&lang=ru#line-128)

  Источник: [nanohttp.h:40](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/nanohttp.h#L40) · [nanohttp.c:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/nanohttp.c#L2)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_d1f84c87560d1a19).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNanoHTTPMethodRedir`](../../docs/core_catalog/bindings/document.lm2#L108370)

  **Форма вызова [`xmlNanoHTTPMethodRedir`](../../docs/core_catalog/bindings/document.lm2#L108370):**

  ```lm2
  document\xml\libxml2\xmlNanoHTTPMethodRedir(input_URL input_method input_input input_contentType input_redir input_headers input_ilen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nanohttp.c:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fnanohttp.c&lang=ru#line-105)

  Источник: [nanohttp.h:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/nanohttp.h#L48) · [nanohttp.c:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/nanohttp.c#L2)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_77c85085ee6a470a).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNanoHTTPMimeType`](../../docs/core_catalog/bindings/document.lm2#L117434)

  **Форма вызова [`xmlNanoHTTPMimeType`](../../docs/core_catalog/bindings/document.lm2#L117434):**

  ```lm2
  document\xml\libxml2\xmlNanoHTTPMimeType(input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nanohttp.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fnanohttp.c&lang=ru#line-230)

  Источник: [nanohttp.h:81](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/nanohttp.h#L81) · [nanohttp.c:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/nanohttp.c#L2)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_a3b54dc6c65785f8).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNanoHTTPOpen`](../../docs/core_catalog/bindings/document.lm2#L108755)

  **Форма вызова [`xmlNanoHTTPOpen`](../../docs/core_catalog/bindings/document.lm2#L108755):**

  ```lm2
  document\xml\libxml2\xmlNanoHTTPOpen(input_URL input_contentType)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nanohttp.c:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fnanohttp.c&lang=ru#line-48)

  Источник: [nanohttp.h:57](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/nanohttp.h#L57) · [nanohttp.c:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/nanohttp.c#L2)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_edaedf2106f7b7bf).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNanoHTTPOpenRedir`](../../docs/core_catalog/bindings/document.lm2#L108769)

  **Форма вызова [`xmlNanoHTTPOpenRedir`](../../docs/core_catalog/bindings/document.lm2#L108769):**

  ```lm2
  document\xml\libxml2\xmlNanoHTTPOpenRedir(input_URL input_contentType input_redir)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nanohttp.c:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fnanohttp.c&lang=ru#line-63)

  Источник: [nanohttp.h:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/nanohttp.h#L61) · [nanohttp.c:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/nanohttp.c#L2)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_2386403e898a9971).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNanoHTTPRead`](../../docs/core_catalog/bindings/document.lm2#L109387)

  **Форма вызова [`xmlNanoHTTPRead`](../../docs/core_catalog/bindings/document.lm2#L109387):**

  ```lm2
  document\xml\libxml2\xmlNanoHTTPRead(input_ctx input_dest input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nanohttp.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fnanohttp.c&lang=ru#line-79)

  Источник: [nanohttp.h:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/nanohttp.h#L84) · [nanohttp.c:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/nanohttp.c#L2)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_cdb46916e59747b5).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNanoHTTPRedir`](../../docs/core_catalog/bindings/document.lm2#L117439)

  **Форма вызова [`xmlNanoHTTPRedir`](../../docs/core_catalog/bindings/document.lm2#L117439):**

  ```lm2
  document\xml\libxml2\xmlNanoHTTPRedir(input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nanohttp.c:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fnanohttp.c&lang=ru#line-208)

  Источник: [nanohttp.h:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/nanohttp.h#L72) · [nanohttp.c:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/nanohttp.c#L2)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_047b67719597c85a).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNanoHTTPReturnCode`](../../docs/core_catalog/bindings/document.lm2#L117367)

  **Форма вызова [`xmlNanoHTTPReturnCode`](../../docs/core_catalog/bindings/document.lm2#L117367):**

  ```lm2
  document\xml\libxml2\xmlNanoHTTPReturnCode(input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nanohttp.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fnanohttp.c&lang=ru#line-175)

  Источник: [nanohttp.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/nanohttp.h#L66) · [nanohttp.c:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/nanohttp.c#L2)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_35ab21dfb551961c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNanoHTTPSave`](../../docs/core_catalog/bindings/document.lm2#L109373)

  **Форма вызова [`xmlNanoHTTPSave`](../../docs/core_catalog/bindings/document.lm2#L109373):**

  ```lm2
  document\xml\libxml2\xmlNanoHTTPSave(input_ctxt input_filename)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nanohttp.c:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fnanohttp.c&lang=ru#line-162)

  Источник: [nanohttp.h:90](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/nanohttp.h#L90) · [nanohttp.c:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/nanohttp.c#L2)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_c0bc5011f5e2f645).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNanoHTTPScanProxy`](../../docs/core_catalog/bindings/document.lm2#L107812)

  **Форма вызова [`xmlNanoHTTPScanProxy`](../../docs/core_catalog/bindings/document.lm2#L107812):**

  ```lm2
  document\xml\libxml2\xmlNanoHTTPScanProxy(input_URL)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nanohttp.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fnanohttp.c&lang=ru#line-36)

  Источник: [nanohttp.h:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/nanohttp.h#L32) · [nanohttp.c:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/nanohttp.c#L2)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_999f21d16578d648).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

<a id="purpose-io"></a>
## Ввод, вывод и буферы

Обработчики ввода связывают URI или файл с чтением байтов. Операции открытия, чтения и закрытия составляют один комплект; регистрация выбирает обработчик для соответствующего источника.

| Аргументы | Назначение и использование |
| --- | --- |
| `ctxt` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `context`, `filename`, `buffer`, `len`, `path`, `matchFunc`, `openFunc`, `readFunc` | Ресурс ввода-вывода и callbacks его открытия, чтения/записи и закрытия. Буфер сопровождается длиной, context/ioctx связывает вызовы одного ресурса. |

- [`document\xml\xmlCheckFilename`](../../docs/core_catalog/bindings/document.lm2#L108016)

  если статистика недоступна на целевой машине,

  **Результат:** 0, если stat завершился неудачно, 2, если stat завершился успешно и файл является каталогом, 1 в противном случае.

  **Форма вызова [`xmlCheckFilename`](../../docs/core_catalog/bindings/document.lm2#L108016):**

  ```lm2
  document\xml\libxml2\xmlCheckFilename(input_path)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlIO.c:635](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=ru#line-635)

  Источник: [xmlIO.c:625](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlIO.c#L625) · [xmlIO.h:337](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlIO.h#L337)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_bb182d0fdc95d7f7).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCheckHTTPInput`](../../docs/core_catalog/bindings/document.lm2#L114331)

  **Форма вызова [`xmlCheckHTTPInput`](../../docs/core_catalog/bindings/document.lm2#L114331):**

  ```lm2
  document\xml\libxml2\xmlCheckHTTPInput(input_ctxt input_ret)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [parserInternals.c:2415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-2415)

  Источник: [xmlIO.h:322](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlIO.h#L322)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_ddaab9a35233f1b4).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCheckVersion`](../../docs/core_catalog/bindings/document.lm2#L108328)

  проверьте скомпилированную версию библиотеки на соответствие включенной.

  **Форма вызова [`xmlCheckVersion`](../../docs/core_catalog/bindings/document.lm2#L108328):**

  ```lm2
  document\xml\libxml2\xmlCheckVersion(input_version)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [parserInternals.c:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=ru#line-72)

  Источник: [parserInternals.c:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parserInternals.c#L66) · [xmlexports.h:90](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlexports.h#L90)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_865b38068cd7cbfc).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCleanupInputCallbacks`](../../docs/core_catalog/bindings/document.lm2#L117244)

  Интерфейсы ввода

  **Форма вызова [`xmlCleanupInputCallbacks`](../../docs/core_catalog/bindings/document.lm2#L117244):**

  ```lm2
  document\xml\libxml2\xmlCleanupInputCallbacks()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [xmlIO.c:2851](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=ru#line-2851)

  Источник: [xmlIO.c:2846](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlIO.c#L2846) · [xmlIO.h:186](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlIO.h#L186)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_0c74599ac68e6961).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlFileClose`](../../docs/core_catalog/bindings/document.lm2#L117348)

  **Результат:** 0 или -1 error code случай ошибки

  **Форма вызова [`xmlFileClose`](../../docs/core_catalog/bindings/document.lm2#L117348):**

  ```lm2
  document\xml\libxml2\xmlFileClose(input_context)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlIO.c:1041](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=ru#line-1041)

  Источник: [xmlIO.c:1034](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlIO.c#L1034) · [xmlIO.h:352](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlIO.h#L352)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_f8a10795fee2c6ce).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlFileMatch`](../../docs/core_catalog/bindings/document.lm2#L107854)

  **Форма вызова [`xmlFileMatch`](../../docs/core_catalog/bindings/document.lm2#L107854):**

  ```lm2
  document\xml\libxml2\xmlFileMatch(input_filename)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlIO.c:881](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=ru#line-881)

  Источник: [xmlIO.h:341](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlIO.h#L341)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_fa54c07bff3fac4c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlFileOpen`](../../docs/core_catalog/bindings/document.lm2#L107883)

  **Результат:** context IO или NULL в случае сбоя

  **Форма вызова [`xmlFileOpen`](../../docs/core_catalog/bindings/document.lm2#L107883):**

  ```lm2
  document\xml\libxml2\xmlFileOpen(input_filename)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlIO.c:953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=ru#line-953)

  Источник: [xmlIO.c:946](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlIO.c#L946) · [xmlIO.h:344](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlIO.h#L344)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_7b7547100b950b8e).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlFileRead`](../../docs/core_catalog/bindings/document.lm2#L109402)

  **Результат:** количество прочитанных byte или < 0 в случае сбоя

  **Форма вызова [`xmlFileRead`](../../docs/core_catalog/bindings/document.lm2#L109402):**

  ```lm2
  document\xml\libxml2\xmlFileRead(input_context input_buffer input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlIO.c:969](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=ru#line-969)

  Источник: [xmlIO.c:960](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlIO.c#L960) · [xmlIO.h:347](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlIO.h#L347)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_168eaf0500a016b1).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlIOHTTPClose`](../../docs/core_catalog/bindings/document.lm2#L117353)

  **Форма вызова [`xmlIOHTTPClose`](../../docs/core_catalog/bindings/document.lm2#L117353):**

  ```lm2
  document\xml\libxml2\xmlIOHTTPClose(input_context)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nanohttp.c:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fnanohttp.c&lang=ru#line-293)

  Источник: [xmlIO.h:378](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlIO.h#L378) · [nanohttp.c:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/nanohttp.c#L2)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_b612567c44953abb).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlIOHTTPMatch`](../../docs/core_catalog/bindings/document.lm2#L107860)

  IGNORE

  **Форма вызова [`xmlIOHTTPMatch`](../../docs/core_catalog/bindings/document.lm2#L107860):**

  ```lm2
  document\xml\libxml2\xmlIOHTTPMatch(input_filename)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nanohttp.c:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fnanohttp.c&lang=ru#line-241)

  Источник: [xmlIO.h:355](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlIO.h#L355) · [xmlIO.h:358](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlIO.h#L358)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_5332422e4e9a7761).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlIOHTTPOpen`](../../docs/core_catalog/bindings/document.lm2#L107888)

  **Форма вызова [`xmlIOHTTPOpen`](../../docs/core_catalog/bindings/document.lm2#L107888):**

  ```lm2
  document\xml\libxml2\xmlIOHTTPOpen(input_filename)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nanohttp.c:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fnanohttp.c&lang=ru#line-252)

  Источник: [xmlIO.h:361](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlIO.h#L361)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_58addad0b88a4272).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlIOHTTPOpenW`](../../docs/core_catalog/bindings/document.lm2#L108602)

  **Форма вызова [`xmlIOHTTPOpenW`](../../docs/core_catalog/bindings/document.lm2#L108602):**

  ```lm2
  document\xml\libxml2\xmlIOHTTPOpenW(input_post_uri input_compression)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nanohttp.c:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fnanohttp.c&lang=ru#line-265)

  Источник: [xmlIO.h:368](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlIO.h#L368) · [nanohttp.c:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/nanohttp.c#L2)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_79f5dce2dd025752).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlIOHTTPRead`](../../docs/core_catalog/bindings/document.lm2#L109409)

  **Форма вызова [`xmlIOHTTPRead`](../../docs/core_catalog/bindings/document.lm2#L109409):**

  ```lm2
  document\xml\libxml2\xmlIOHTTPRead(input_context input_buffer input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nanohttp.c:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fnanohttp.c&lang=ru#line-281)

  Источник: [xmlIO.h:373](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlIO.h#L373) · [nanohttp.c:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/nanohttp.c#L2)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_6aab0cf2d6f129bb).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlPopInputCallbacks`](../../docs/core_catalog/bindings/document.lm2#L117102)

  Очистите верхний callback ввода из stack ввода. это включает в себя встроенный ввод-вывод.

  **Результат:** номер зарегистрированного входного callback или -1 в случае ошибки.

  **Форма вызова [`xmlPopInputCallbacks`](../../docs/core_catalog/bindings/document.lm2#L117102):**

  ```lm2
  document\xml\libxml2\xmlPopInputCallbacks()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [xmlIO.c:2834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=ru#line-2834)

  Источник: [xmlIO.c:2827](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlIO.c#L2827) · [xmlIO.h:193](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlIO.h#L193)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_bd1c5757646c61a3).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlRegisterDefaultInputCallbacks`](../../docs/core_catalog/bindings/document.lm2#L117280)

  Регистрирует скомпилированные обработчики ввода-вывода по умолчанию.

  **Форма вызова [`xmlRegisterDefaultInputCallbacks`](../../docs/core_catalog/bindings/document.lm2#L117280):**

  ```lm2
  document\xml\libxml2\xmlRegisterDefaultInputCallbacks()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [xmlIO.c:2823](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=ru#line-2823)

  Источник: [xmlIO.c:2819](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlIO.c#L2819) · [xmlIO.h:196](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlIO.h#L196)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_f5a0e0edaa5a7138).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlRegisterHTTPPostCallbacks`](../../docs/core_catalog/bindings/document.lm2#L117050)

  **Форма вызова [`xmlRegisterHTTPPostCallbacks`](../../docs/core_catalog/bindings/document.lm2#L117050):**

  ```lm2
  document\xml\libxml2\xmlRegisterHTTPPostCallbacks()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [nanohttp.c:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fnanohttp.c&lang=ru#line-302)

  Источник: [nanohttp.c:298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/nanohttp.c#L298) · [xmlIO.h:365](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlIO.h#L365)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_cd66fbe6e088b682).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlRegisterInputCallbacks`](../../docs/core_catalog/bindings/document.lm2#L116805)

  Зарегистрируйте новый набор callback ввода-вывода для обработки входных данных анализатора.

  **Результат:** зарегистрированный номер обработчика или -1 в случае ошибки

  **Форма вызова [`xmlRegisterInputCallbacks`](../../docs/core_catalog/bindings/document.lm2#L116805):**

  ```lm2
  document\xml\libxml2\xmlRegisterInputCallbacks(input_matchFunc input_openFunc input_readFunc input_closeFunc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlIO.c:2804](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=ru#line-2804)

  Источник: [xmlIO.c:2792](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlIO.c#L2792) · [xmlIO.h:240](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlIO.h#L240)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_71a045f9dc980c1f).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

[Все группы операторов](../operators.ru.md)
