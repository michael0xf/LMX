# Текст, кодировки и URI

Текст, кодировки и URI — библиотеки Apache APR-util и libxml2.

[Все группы операторов](../operators.ru.md) · [Документы XML](document-xml.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\xml`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L107068) | Дополнительные службы APR: кодирование, контейнеры, XML и доступ к данным. |
| libxml2 | [Справка](../../docs/core_catalog/bindings/scientific_formats_libxml2.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L107393) | Разбор, создание и изменение XML, поиск XPath и проверка документов. |

<a id="purpose-strings"></a>
## Текст, кодировки и URI

xmlChar обычно хранит байты UTF-8. Байтовая длина, число кодовых точек и длина записи URI — разные величины; преобразование кодировки и разбор URI имеют отдельные контексты.

### Строки xmlChar

| Аргументы | Назначение и использование |
| --- | --- |
| `cur`, `doc` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `len`, `utf`, `str`, `str1`, `str2`, `cur`, `add`, `start` | Строки xmlChar/UTF-8, добавляемый текст и предел длины. UTF8-варианты выбирают кодовые точки; обычные байтовые варианты считают байты. |

- [`document\xml\xmlStrEqual`](../../docs/core_catalog/bindings/document.lm2#L117849)

  Проверьте, равны ли обе string или имеют ли они одинаковое содержимое. Должно быть немного читабельнее и быстрее, чем #xmlStrcmp.

  **Результат:** 1, если они равны, 0, если они разные.

  **Форма вызова [`xmlStrEqual`](../../docs/core_catalog/bindings/document.lm2#L117849):**

  ```lm2
  document\xml\libxml2\xmlStrEqual(input_str1 input_str2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlstring.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlstring.c&lang=ru#line-157)

  Источник: [xmlstring.c:147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlstring.c#L147) · [xmlstring.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlstring.h#L77)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_aa13314a3fb6dc9b).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlStrPrintf`](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_270a2344c4baa1a8)

  **Форма вызова `xmlStrPrintf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [xmlstring.c:523](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlstring.c&lang=ru#line-523)

  Источник: [xmlstring.h:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlstring.h#L97) · [xmlstring.c:516](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlstring.c#L516)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_270a2344c4baa1a8).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlStrQEqual`](../../docs/core_catalog/bindings/document.lm2#L117777)

  Проверьте, равно ли QName заданной string

  **Результат:** 1, если они равны, 0, если они разные.

  **Форма вызова [`xmlStrQEqual`](../../docs/core_catalog/bindings/document.lm2#L117777):**

  ```lm2
  document\xml\libxml2\xmlStrQEqual(input_pref input_name input_str)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlstring.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlstring.c&lang=ru#line-181)

  Источник: [xmlstring.c:171](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlstring.c#L171) · [xmlstring.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlstring.h#L80)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_36f5904b5323596d).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlStrVPrintf`](../../docs/core_catalog/bindings/document.lm2#L111382)

  Форматирует `msg` и помещает результат в `buf`.

  **Результат:** количество символов, записываемых в `buf` или -1 в случае возникновения ошибки.

  **Форма вызова [`xmlStrVPrintf`](../../docs/core_catalog/bindings/document.lm2#L111382):**

  ```lm2
  document\xml\libxml2\xmlStrVPrintf(input_buf input_len input_msg input_ap)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlstring.c:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlstring.c&lang=ru#line-549)

  Источник: [xmlstring.c:539](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlstring.c#L539) · [xmlstring.h:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlstring.h#L102)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_be335a153c1b4179).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlStrcasecmp`](../../docs/core_catalog/bindings/document.lm2#L117857)

  strcasecmp для xmlChar

  **Результат:** integer результат сравнения

  **Форма вызова [`xmlStrcasecmp`](../../docs/core_catalog/bindings/document.lm2#L117857):**

  ```lm2
  document\xml\libxml2\xmlStrcasecmp(input_str1 input_str2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlstring.c:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlstring.c&lang=ru#line-266)

  Источник: [xmlstring.c:257](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlstring.c#L257) · [xmlstring.h:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlstring.h#L70)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_d0387037c39814e8).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlStrcasestr`](../../docs/core_catalog/bindings/document.lm2#L117915)

  строка без учета регистра для xmlChar

  **Результат:** xmlChar * для первого появления или NULL.

  **Форма вызова [`xmlStrcasestr`](../../docs/core_catalog/bindings/document.lm2#L117915):**

  ```lm2
  document\xml\libxml2\xmlStrcasestr(input_str input_val)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlstring.c:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlstring.c&lang=ru#line-356)

  Источник: [xmlstring.c:347](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlstring.c#L347) · [xmlstring.h:60](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlstring.h#L60)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_ac0152d1a6c3b40b).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlStrcat`](../../docs/core_catalog/bindings/document.lm2#L111398)

  strcat для array xmlChar. Поскольку они должны быть закодированы в UTF-8  или кодировке с 8-битными символами, мы предполагаем знак завершения '0'.

  **Результат:** новый xmlChar *, содержащий объединенную string. Исходный `cur` перераспределен и не должен освобождаться.

  **Форма вызова [`xmlStrcat`](../../docs/core_catalog/bindings/document.lm2#L111398):**

  ```lm2
  document\xml\libxml2\xmlStrcat(input_cur input_add)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlstring.c:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlstring.c&lang=ru#line-502)

  Источник: [xmlstring.c:491](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlstring.c#L491) · [xmlstring.h:86](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlstring.h#L86)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_086e88b7261d380d).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlStrchr`](../../docs/core_catalog/bindings/document.lm2#L110244)

  strchr для xmlChar

  **Результат:** xmlChar * для первого появления или NULL.

  **Форма вызова [`xmlStrchr`](../../docs/core_catalog/bindings/document.lm2#L110244):**

  ```lm2
  document\xml\libxml2\xmlStrchr(input_str input_val)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlstring.c:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlstring.c&lang=ru#line-312)

  Источник: [xmlstring.c:303](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlstring.c#L303) · [xmlstring.h:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlstring.h#L54)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_c2415519d978b070).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlStrcmp`](../../docs/core_catalog/bindings/document.lm2#L117865)

  strcmp для xmlChar

  **Результат:** integer результат сравнения

  **Форма вызова [`xmlStrcmp`](../../docs/core_catalog/bindings/document.lm2#L117865):**

  ```lm2
  document\xml\libxml2\xmlStrcmp(input_str1 input_str2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlstring.c:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlstring.c&lang=ru#line-132)

  Источник: [xmlstring.c:123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlstring.c#L123) · [xmlstring.h:63](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlstring.h#L63)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_80c56e302c2271be).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlStrdup`](../../docs/core_catalog/bindings/document.lm2#L117664)

  xmlChar обработка

  **Результат:** новый xmlChar * или NULL

  **Форма вызова [`xmlStrdup`](../../docs/core_catalog/bindings/document.lm2#L117664):**

  ```lm2
  document\xml\libxml2\xmlStrdup(input_cur)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlstring.c:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlstring.c&lang=ru#line-72)

  Источник: [xmlstring.c:63](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlstring.c#L63) · [xmlstring.h:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlstring.h#L36)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_73fc332b7e49213b).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlStringGetNodeList`](../../docs/core_catalog/bindings/document.lm2#L110323)

  Проанализируйте значение атрибута и создайте список узлов с текстовыми узлами и узлами ссылок на сущности. Полученные узлы будут связаны с документом, если он предусмотрен. Документ также используется для поиска сущностей.

  **Результат:** pointer на первого дочернего элемента или NULL, если значение пустое или memory allocation не удалось.

  **Форма вызова [`xmlStringGetNodeList`](../../docs/core_catalog/bindings/document.lm2#L110323):**

  ```lm2
  document\xml\libxml2\xmlStringGetNodeList(input_doc input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [tree.c:1283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-1283)

  Источник: [tree.c:1265](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L1265) · [tree.h:1237](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1237)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_b22947def191a7fe).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlStringLenGetNodeList`](../../docs/core_catalog/bindings/document.lm2#L110339)

  См. #xmlStringGetNodeList.

  **Результат:** pointer на первого дочернего элемента или NULL, если значение пустое или memory allocation не удалось.

  **Форма вызова [`xmlStringLenGetNodeList`](../../docs/core_catalog/bindings/document.lm2#L110339):**

  ```lm2
  document\xml\libxml2\xmlStringLenGetNodeList(input_doc input_value input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [tree.c:1257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-1257)

  Источник: [tree.c:1245](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L1245) · [tree.h:1240](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1240)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_b4ed4bb22c3674c5).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlStrlen`](../../docs/core_catalog/bindings/document.lm2#L117890)

  длина string xmlChar

  **Результат:** число xmlChar, содержащееся в ARRAY.

  **Форма вызова [`xmlStrlen`](../../docs/core_catalog/bindings/document.lm2#L117890):**

  ```lm2
  document\xml\libxml2\xmlStrlen(input_str)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlstring.c:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlstring.c&lang=ru#line-405)

  Источник: [xmlstring.c:397](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlstring.c#L397) · [xmlstring.h:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlstring.h#L84)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_de52a96810e94fae).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlStrncasecmp`](../../docs/core_catalog/bindings/document.lm2#L110078)

  strncasecmp для xmlChar

  **Результат:** integer результат сравнения

  **Форма вызова [`xmlStrncasecmp`](../../docs/core_catalog/bindings/document.lm2#L110078):**

  ```lm2
  document\xml\libxml2\xmlStrncasecmp(input_str1 input_str2 input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlstring.c:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlstring.c&lang=ru#line-289)

  Источник: [xmlstring.c:279](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlstring.c#L279) · [xmlstring.h:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlstring.h#L73)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_c5679d1cb3eac491).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlStrncat`](../../docs/core_catalog/bindings/document.lm2#L111415)

  strncat для array xmlChar, он расширит `cur` длиной первых byte `add`. Обратите внимание, что если `len` < 0 , то это ошибка API и будет возвращен NULL.

  **Результат:** новый xmlChar *, исходный `cur` перераспределен и не должен освобождаться.

  **Форма вызова [`xmlStrncat`](../../docs/core_catalog/bindings/document.lm2#L111415):**

  ```lm2
  document\xml\libxml2\xmlStrncat(input_cur input_add input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlstring.c:423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlstring.c&lang=ru#line-423)

  Источник: [xmlstring.c:410](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlstring.c#L410) · [xmlstring.h:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlstring.h#L89)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_44eeb0202e74805a).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlStrncatNew`](../../docs/core_catalog/bindings/document.lm2#L110103)

  то же, что #xmlStrncat, но создает новую string. Исходные две string не освобождаются. Если `len` < 0, длина будет рассчитана автоматически.

  **Результат:** новый xmlChar * или NULL

  **Форма вызова [`xmlStrncatNew`](../../docs/core_catalog/bindings/document.lm2#L110103):**

  ```lm2
  document\xml\libxml2\xmlStrncatNew(input_str1 input_str2 input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlstring.c:465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlstring.c&lang=ru#line-465)

  Источник: [xmlstring.c:454](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlstring.c#L454) · [xmlstring.h:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlstring.h#L93)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_905bee83e9a3a61d).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlStrncmp`](../../docs/core_catalog/bindings/document.lm2#L110087)

  strncmp для xmlChar

  **Результат:** integer результат сравнения

  **Форма вызова [`xmlStrncmp`](../../docs/core_catalog/bindings/document.lm2#L110087):**

  ```lm2
  document\xml\libxml2\xmlStrncmp(input_str1 input_str2 input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlstring.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlstring.c&lang=ru#line-206)

  Источник: [xmlstring.c:196](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlstring.c#L196) · [xmlstring.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlstring.h#L66)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_2f5c8ebd314b52f4).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlStrndup`](../../docs/core_catalog/bindings/document.lm2#L109954)

  строка для array xmlChar

  **Результат:** новый xmlChar * или NULL

  **Форма вызова [`xmlStrndup`](../../docs/core_catalog/bindings/document.lm2#L109954):**

  ```lm2
  document\xml\libxml2\xmlStrndup(input_cur input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlstring.c:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlstring.c&lang=ru#line-50)

  Источник: [xmlstring.c:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlstring.c#L42) · [xmlstring.h:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlstring.h#L42)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_7aebfb4fd836c669).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlStrstr`](../../docs/core_catalog/bindings/document.lm2#L117923)

  strstr для xmlChar

  **Результат:** xmlChar * для первого появления или NULL.

  **Форма вызова [`xmlStrstr`](../../docs/core_catalog/bindings/document.lm2#L117923):**

  ```lm2
  document\xml\libxml2\xmlStrstr(input_str input_val)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlstring.c:330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlstring.c&lang=ru#line-330)

  Источник: [xmlstring.c:321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlstring.c#L321) · [xmlstring.h:57](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlstring.h#L57)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_082919557b8527b8).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlStrsub`](../../docs/core_catalog/bindings/document.lm2#L110046)

  Извлечь подстроку заданной string

  **Результат:** xmlChar * для первого появления или NULL.

  **Форма вызова [`xmlStrsub`](../../docs/core_catalog/bindings/document.lm2#L110046):**

  ```lm2
  document\xml\libxml2\xmlStrsub(input_str input_start input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlstring.c:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlstring.c&lang=ru#line-382)

  Источник: [xmlstring.c:372](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlstring.c#L372) · [xmlstring.h:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlstring.h#L50)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_50eabf3aea988cd2).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlUTF8Charcmp`](../../docs/core_catalog/bindings/document.lm2#L117987)

  сравнивает два значения UCS4

  **Результат:** результат сравнения как с #xmlStrncmp

  **Форма вызова [`xmlUTF8Charcmp`](../../docs/core_catalog/bindings/document.lm2#L117987):**

  ```lm2
  document\xml\libxml2\xmlUTF8Charcmp(input_utf1 input_utf2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlstring.c:752](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlstring.c&lang=ru#line-752)

  Источник: [xmlstring.c:744](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlstring.c#L744) · [xmlstring.h:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlstring.h#L133)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_20ea24761e460def).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlUTF8Size`](../../docs/core_catalog/bindings/document.lm2#L117998)

  вычисляет внутренний размер символа UTF8

  **Результат:** количество byte в символе, -1 при ошибке format

  **Форма вызова [`xmlUTF8Size`](../../docs/core_catalog/bindings/document.lm2#L117998):**

  ```lm2
  document\xml\libxml2\xmlUTF8Size(input_utf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlstring.c:723](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlstring.c&lang=ru#line-723)

  Источник: [xmlstring.c:716](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlstring.c#L716) · [xmlstring.h:131](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlstring.h#L131)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_18d0684aa9520dc0).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlUTF8Strlen`](../../docs/core_catalog/bindings/document.lm2#L118005)

  вычисляет длину string UTF8, он не выполняет полную проверку UTF8 содержимого string.

  **Результат:** количество символов в string или -1 в случае ошибки

  **Форма вызова [`xmlUTF8Strlen`](../../docs/core_catalog/bindings/document.lm2#L118005):**

  ```lm2
  document\xml\libxml2\xmlUTF8Strlen(input_utf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlstring.c:770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlstring.c&lang=ru#line-770)

  Источник: [xmlstring.c:762](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlstring.c#L762) · [xmlstring.h:129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlstring.h#L129)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_b16970308d927675).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlUTF8Strloc`](../../docs/core_catalog/bindings/document.lm2#L118018)

  function, обеспечивающая относительное расположение UTF8 char

  **Результат:** относительная позиция символа желаемого char или -1, если не найдена

  **Форма вызова [`xmlUTF8Strloc`](../../docs/core_catalog/bindings/document.lm2#L118018):**

  ```lm2
  document\xml\libxml2\xmlUTF8Strloc(input_utf input_utfchar)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlstring.c:1023](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlstring.c&lang=ru#line-1023)

  Источник: [xmlstring.c:1014](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlstring.c#L1014) · [xmlstring.h:122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlstring.h#L122)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_0609ab043ebf7d5e).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlUTF8Strndup`](../../docs/core_catalog/bindings/document.lm2#L109980)

  строка для array UTF8

  **Результат:** новый UTF8 * или NULL

  **Форма вызова [`xmlUTF8Strndup`](../../docs/core_catalog/bindings/document.lm2#L109980):**

  ```lm2
  document\xml\libxml2\xmlUTF8Strndup(input_utf input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlstring.c:967](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlstring.c&lang=ru#line-967)

  Источник: [xmlstring.c:959](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlstring.c#L959) · [xmlstring.h:116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlstring.h#L116)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_2bdef006426d5e21).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlUTF8Strpos`](../../docs/core_catalog/bindings/document.lm2#L109993)

  function, обеспечивающая эквивалент извлечения символа из array string

  **Результат:** pointer на символ UTF8 или NULL

  **Форма вызова [`xmlUTF8Strpos`](../../docs/core_catalog/bindings/document.lm2#L109993):**

  ```lm2
  document\xml\libxml2\xmlUTF8Strpos(input_utf input_pos)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlstring.c:991](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlstring.c&lang=ru#line-991)

  Источник: [xmlstring.c:982](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlstring.c#L982) · [xmlstring.h:119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlstring.h#L119)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_e44131584af129e1).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlUTF8Strsize`](../../docs/core_catalog/bindings/document.lm2#L109967)

  размер storage string UTF8, поведение не гарантируется, если входная string не UTF-8

  **Результат:** размер storage первых символов 'len' ARRAY

  **Форма вызова [`xmlUTF8Strsize`](../../docs/core_catalog/bindings/document.lm2#L109967):**

  ```lm2
  document\xml\libxml2\xmlUTF8Strsize(input_utf input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlstring.c:933](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlstring.c&lang=ru#line-933)

  Источник: [xmlstring.c:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlstring.c#L922) · [xmlstring.h:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlstring.h#L113)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_ed7f98e57e0be874).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlUTF8Strsub`](../../docs/core_catalog/bindings/document.lm2#L110062)

  Создать подстроку из заданной string UTF-8 . Примечание: позиции указаны в единицах UTF-8 chars.

  **Результат:** pointer на вновь созданную string или NULL, если начальный index выходит за пределы или не удалось выделить memory.
  Если len слишком велик, результат усекается.

  **Форма вызова [`xmlUTF8Strsub`](../../docs/core_catalog/bindings/document.lm2#L110062):**

  ```lm2
  document\xml\libxml2\xmlUTF8Strsub(input_utf input_start input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlstring.c:1060](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlstring.c&lang=ru#line-1060)

  Источник: [xmlstring.c:1047](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlstring.c#L1047) · [xmlstring.h:125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlstring.h#L125)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_d2923cdce4889d9e).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlUTF8ToIsolat1`](../../docs/core_catalog/bindings/document.lm2#L110586)

  Экспортируйте несколько полезных function

  **Результат:** количество записанных byte или код xmlCharEncError.

  **Форма вызова [`xmlUTF8ToIsolat1`](../../docs/core_catalog/bindings/document.lm2#L110586):**

  ```lm2
  document\xml\libxml2\xmlUTF8ToIsolat1(input_out input_outlen input_in input_inlen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [encoding.c:2478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fencoding.c&lang=ru#line-2478)

  Источник: [encoding.c:2464](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/encoding.c#L2464) · [encoding.h:321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/encoding.h#L321)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_af0f43f420a74ae5).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

<a id="example-capi_de52a96810e94fae"></a>
#### Шаблон вызова: `document\xml\xmlStrlen`

Подсчёт байтов NUL-терминированной строки café в UTF-8: 63 61 66 C3 A9.

Для этого вызова вызывающий код подготавливает значения DATA, описанные ниже. Шаблон использует уже созданные нативные ресурсы и буферы; их время жизни охватывает вызов.

```lm2
Examples:
    usage:
        @document\xml\libxml2\const_xmlChar: str
        return: int
        run:
            return: document\xml\xmlStrlen(str)
```

Нативные входы этого примера:

| Аргумент | Значение и смысл |
| --- | --- |
| `str` | A readable xmlChar array containing 0x63,0x61,0x66,0xc3,0xa9,0x00. |

Условия этого примера:

- The input is borrowed and remains unchanged. This API counts bytes; it does not count Unicode scalar values.

Проверка ожидает нативный результат: `5`.

[Пример LMX](../../docs/core_catalog/bindings/scientific_formats_libxml2.help.lm2#L47) · [Проверка LMX](../../docs/core_catalog/bindings/scientific_formats_libxml2.help.lm2#L60)

Статус исполнения проверок: `NOT_RUN`.

### Кодировки и преобразование

| Аргументы | Назначение и использование |
| --- | --- |
| `out`, `name`, `in`, `handler`, `output`, `enc`, `alias`, `input` | Вход/выход преобразования кодировки с доступными длинами; inlen/outlen после вызова сообщают использованный/записанный объём. Handler и его контексты сохраняют состояние конвертера. |

- [`document\xml\xmlAddEncodingAlias`](../../docs/core_catalog/bindings/document.lm2#L107982)

  Интерфейсы для кодирования имен и псевдонимов.

  **Результат:** 0 в случае успеха, -1 в случае ошибки.

  **Форма вызова [`xmlAddEncodingAlias`](../../docs/core_catalog/bindings/document.lm2#L107982):**

  ```lm2
  document\xml\libxml2\xmlAddEncodingAlias(input_name input_alias)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [encoding.c:512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fencoding.c&lang=ru#line-512)

  Источник: [encoding.c:500](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/encoding.c#L500) · [encoding.h:275](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/encoding.h#L275)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_f06e9e4523197d9a).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCharEncCloseFunc`](../../docs/core_catalog/bindings/document.lm2#L118424)

  Выпускает xmlCharEncodingHandler. Должен быть вызван после того, как обработчик больше не используется.

  **Результат:** 0.

  **Форма вызова [`xmlCharEncCloseFunc`](../../docs/core_catalog/bindings/document.lm2#L118424):**

  ```lm2
  document\xml\libxml2\xmlCharEncCloseFunc(input_handler)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [encoding.c:2192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fencoding.c&lang=ru#line-2192)

  Источник: [encoding.c:2184](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/encoding.c#L2184) · [encoding.h:319](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/encoding.h#L319)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_0b6961b7f19fcd01).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCharEncFirstLine`](../../docs/core_catalog/bindings/document.lm2#L111326)

  DEPERECATED: Не использовать.

  **Результат:** количество записанных byte или код xmlCharEncError.

  **Форма вызова [`xmlCharEncFirstLine`](../../docs/core_catalog/bindings/document.lm2#L111326):**

  ```lm2
  document\xml\libxml2\xmlCharEncFirstLine(input_handler input_out input_in)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [encoding.c:1777](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fencoding.c&lang=ru#line-1777)

  Источник: [encoding.c:1768](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/encoding.c#L1768) · [encoding.h:315](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/encoding.h#L315)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_dc45835bec64314b).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCharEncInFunc`](../../docs/core_catalog/bindings/document.lm2#L111341)

  Общий интерфейс для преобразования входной кодировки.

  **Результат:** количество записанных byte или код xmlCharEncError.

  **Форма вызова [`xmlCharEncInFunc`](../../docs/core_catalog/bindings/document.lm2#L111341):**

  ```lm2
  document\xml\libxml2\xmlCharEncInFunc(input_handler input_out input_in)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [encoding.c:1893](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fencoding.c&lang=ru#line-1893)

  Источник: [encoding.c:1884](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/encoding.c#L1884) · [encoding.h:310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/encoding.h#L310)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_69021894180b661d).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCharEncNewCustomHandler`](../../docs/core_catalog/bindings/document.lm2#L108886)

  Создайте собственный xmlCharEncodingHandler.

  **Результат:** код xmlParserErrors.

  **Форма вызова [`xmlCharEncNewCustomHandler`](../../docs/core_catalog/bindings/document.lm2#L108886):**

  ```lm2
  document\xml\libxml2\xmlCharEncNewCustomHandler(input_name input_input input_output input_ctxtDtor input_inputCtxt input_outputCtxt input_out)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [encoding.c:766](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fencoding.c&lang=ru#line-766)

  Источник: [encoding.c:753](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/encoding.c#L753) · [encoding.h:267](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/encoding.h#L267)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_936f6865494221b9).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCharEncOutFunc`](../../docs/core_catalog/bindings/document.lm2#L111350)

  Общий интерфейс для преобразования выходной кодировки.

  **Результат:** количество записанных byte или код xmlCharEncError.

  **Форма вызова [`xmlCharEncOutFunc`](../../docs/core_catalog/bindings/document.lm2#L111350):**

  ```lm2
  document\xml\libxml2\xmlCharEncOutFunc(input_handler input_out input_in)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [encoding.c:2100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fencoding.c&lang=ru#line-2100)

  Источник: [encoding.c:2085](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/encoding.c#L2085) · [encoding.h:305](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/encoding.h#L305)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_002495ed92ab664a).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCheckUTF8`](../../docs/core_catalog/bindings/document.lm2#L108074)

  Проверяет `utf` на действительность. UTF-8. `utf`  считается завершающимся нулем. Эта function не является сверхстрогой, поскольку она допускает более длинные последовательности UTF-8 , чем необходимо. Обратите внимание, что Java способна создавать эти последовательности, если ее спровоцировать. Также обратите внимание, что эта процедура проверяет максимальный размер byte 4, но не проверяет максимальное значение 0x10ffff.

  **Результат:** значение: true, если `utf` действителен.

  **Форма вызова [`xmlCheckUTF8`](../../docs/core_catalog/bindings/document.lm2#L108074):**

  ```lm2
  document\xml\libxml2\xmlCheckUTF8(input_utf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlstring.c:881](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlstring.c&lang=ru#line-881)

  Источник: [xmlstring.c:869](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlstring.c#L869) · [xmlstring.h:111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlstring.h#L111)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_3e06489fb5decf4d).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCleanupCharEncodingHandlers`](../../docs/core_catalog/bindings/document.lm2#L116979)

  Очистите memory, выделенную для поддержки кодировки char, отмените регистрацию всех обработчиков кодировки и псевдонимов.

  **Форма вызова [`xmlCleanupCharEncodingHandlers`](../../docs/core_catalog/bindings/document.lm2#L116979):**

  ```lm2
  document\xml\libxml2\xmlCleanupCharEncodingHandlers()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [encoding.c:840](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fencoding.c&lang=ru#line-840)

  Источник: [encoding.c:829](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/encoding.c#L829) · [encoding.h:240](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/encoding.h#L240)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_d68206ca6f8d9f83).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCleanupEncodingAliases`](../../docs/core_catalog/bindings/document.lm2#L116985)

  Отменяет регистрацию всех псевдонимов.

  **Форма вызова [`xmlCleanupEncodingAliases`](../../docs/core_catalog/bindings/document.lm2#L116985):**

  ```lm2
  document\xml\libxml2\xmlCleanupEncodingAliases()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [encoding.c:446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fencoding.c&lang=ru#line-446)

  Источник: [encoding.c:438](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/encoding.c#L438) · [encoding.h:290](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/encoding.h#L290)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_d62ee66691fe2a93).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCreateCharEncodingHandler`](../../docs/core_catalog/bindings/document.lm2#L108906)

  Найдите или создайте обработчик, соответствующий кодировке. Следующие конвертеры просматриваются по порядку:

  **Результат:** XML_ERR_OK, XML_ERR_UNSUPPORTED_ENCODING  или другой error code xmlParserErrors.

  **Форма вызова [`xmlCreateCharEncodingHandler`](../../docs/core_catalog/bindings/document.lm2#L108906):**

  ```lm2
  document\xml\libxml2\xmlCreateCharEncodingHandler(input_name input_flags input_impl input_implCtxt input_out)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [encoding.c:1064](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fencoding.c&lang=ru#line-1064)

  Источник: [encoding.c:1036](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/encoding.c#L1036) · [encoding.h:252](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/encoding.h#L252)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_253dc1cb247ac728).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlDelEncodingAlias`](../../docs/core_catalog/bindings/document.lm2#L107823)

  Отменяет регистрацию псевдонима кодировки.

  **Результат:** 0 в случае успеха, -1 в случае ошибки.

  **Форма вызова [`xmlDelEncodingAlias`](../../docs/core_catalog/bindings/document.lm2#L107823):**

  ```lm2
  document\xml\libxml2\xmlDelEncodingAlias(input_alias)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [encoding.c:584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fencoding.c&lang=ru#line-584)

  Источник: [encoding.c:574](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/encoding.c#L574) · [encoding.h:284](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/encoding.h#L284)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_927097622dc2e555).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlDetectCharEncoding`](../../docs/core_catalog/bindings/document.lm2#L108987)

  Интерфейсы, непосредственно используемые parser.

  **Результат:** значение xmlCharEncoding.

  **Форма вызова [`xmlDetectCharEncoding`](../../docs/core_catalog/bindings/document.lm2#L108987):**

  ```lm2
  document\xml\libxml2\xmlDetectCharEncoding(input_in input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [encoding.c:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fencoding.c&lang=ru#line-390)

  Источник: [encoding.c:380](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/encoding.c#L380) · [encoding.h:296](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/encoding.h#L296)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_36a19c89355d149d).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlFindCharEncodingHandler`](../../docs/core_catalog/bindings/document.lm2#L107993)

  Если кодировка UTF-8, , это вернет неактивный обработчик, который не следует использовать.

  **Результат:** обработчик или NULL, если обработчик не найден или произошла ошибка.

  **Форма вызова [`xmlFindCharEncodingHandler`](../../docs/core_catalog/bindings/document.lm2#L107993):**

  ```lm2
  document\xml\libxml2\xmlFindCharEncodingHandler(input_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [encoding.c:1187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fencoding.c&lang=ru#line-1187)

  Источник: [encoding.c:1175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/encoding.c#L1175) · [encoding.h:260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/encoding.h#L260)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_4016865a9b578093).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlGetCharEncodingHandler`](../../docs/core_catalog/bindings/document.lm2#L120859)

  **Результат:** обработчик или NULL, если обработчик не найден или произошла ошибка.

  **Форма вызова [`xmlGetCharEncodingHandler`](../../docs/core_catalog/bindings/document.lm2#L120859):**

  ```lm2
  document\xml\libxml2\xmlGetCharEncodingHandler(input_enc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [encoding.c:1029](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fencoding.c&lang=ru#line-1029)

  Источник: [encoding.c:1020](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/encoding.c#L1020) · [encoding.h:258](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/encoding.h#L258)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_e480ab7da54cbb15).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlGetCharEncodingName`](../../docs/core_catalog/bindings/document.lm2#L120849)

  Имя "canonical" для кодировки XML. Ср. http://www.w3.org/TR/REC-xml#charencoding Раздел 4.3.3 Кодировка символов в сущностях

  **Результат:** каноническое имя для данной кодировки.

  **Форма вызова [`xmlGetCharEncodingName`](../../docs/core_catalog/bindings/document.lm2#L120849):**

  ```lm2
  document\xml\libxml2\xmlGetCharEncodingName(input_enc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [encoding.c:663](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fencoding.c&lang=ru#line-663)

  Источник: [encoding.c:654](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/encoding.c#L654) · [encoding.h:294](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/encoding.h#L294)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_26caef7bc44d6688).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlGetEncodingAlias`](../../docs/core_catalog/bindings/document.lm2#L107834)

  Найдите имя кодировки для данного псевдонима.

  **Результат:** NULL, если не найден, в противном случае исходное имя.

  **Форма вызова [`xmlGetEncodingAlias`](../../docs/core_catalog/bindings/document.lm2#L107834):**

  ```lm2
  document\xml\libxml2\xmlGetEncodingAlias(input_alias)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [encoding.c:473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fencoding.c&lang=ru#line-473)

  Источник: [encoding.c:464](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/encoding.c#L464) · [encoding.h:287](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/encoding.h#L287)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_9761a43d5524b898).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlGetUTF8Char`](../../docs/core_catalog/bindings/document.lm2#L109003)

  Прочитайте первый символ UTF8 из `utf`.

  **Результат:** значение char или -1 в случае ошибки и устанавливает *len в фактическое количество использованных byte (0 в случае ошибки)

  **Форма вызова [`xmlGetUTF8Char`](../../docs/core_catalog/bindings/document.lm2#L109003):**

  ```lm2
  document\xml\libxml2\xmlGetUTF8Char(input_utf input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlstring.c:812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlstring.c&lang=ru#line-812)

  Источник: [xmlstring.c:801](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlstring.c#L801) · [xmlstring.h:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlstring.h#L108)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_1c8fad6736efc1cc).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlInitCharEncodingHandlers`](../../docs/core_catalog/bindings/document.lm2#L117019)

  Интерфейсы для обработчиков кодирования.

  **Форма вызова [`xmlInitCharEncodingHandlers`](../../docs/core_catalog/bindings/document.lm2#L117019):**

  ```lm2
  document\xml\libxml2\xmlInitCharEncodingHandlers()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [encoding.c:813](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fencoding.c&lang=ru#line-813)

  Источник: [encoding.c:809](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/encoding.c#L809) · [encoding.h:232](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/encoding.h#L232)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_e212ace04a05b805).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlIsolat1ToUTF8`](../../docs/core_catalog/bindings/document.lm2#L110576)

  Возьмите блок латинских символов ISO 1 и попытайтесь преобразовать его в блок исходящих символов UTF-8 .

  **Результат:** количество записанных byte или код xmlCharEncError.

  **Форма вызова [`xmlIsolat1ToUTF8`](../../docs/core_catalog/bindings/document.lm2#L110576):**

  ```lm2
  document\xml\libxml2\xmlIsolat1ToUTF8(input_out input_outlen input_in input_inlen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [encoding.c:2375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fencoding.c&lang=ru#line-2375)

  Источник: [encoding.c:2361](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/encoding.c#L2361) · [encoding.h:332](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/encoding.h#L332)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_c6ded24621516cbe).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlLookupCharEncodingHandler`](../../docs/core_catalog/bindings/document.lm2#L116746)

  Найдите или создайте обработчик, соответствующий кодировке. Следующие конвертеры просматриваются по порядку:

  **Результат:** XML_ERR_OK, XML_ERR_UNSUPPORTED_ENCODING  или другой error code xmlParserErrors.

  **Форма вызова [`xmlLookupCharEncodingHandler`](../../docs/core_catalog/bindings/document.lm2#L116746):**

  ```lm2
  document\xml\libxml2\xmlLookupCharEncodingHandler(input_enc input_out)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [encoding.c:985](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fencoding.c&lang=ru#line-985)

  Источник: [encoding.c:963](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/encoding.c#L963) · [encoding.h:245](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/encoding.h#L245)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_7721ce9572e7041a).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNewCharEncodingHandler`](../../docs/core_catalog/bindings/document.lm2#L108938)

  Создайте и зарегистрируйте xmlCharEncodingHandler.

  **Результат:** созданный xmlCharEncodingHandler (или NULL в случае ошибки).

  **Форма вызова [`xmlNewCharEncodingHandler`](../../docs/core_catalog/bindings/document.lm2#L108938):**

  ```lm2
  document\xml\libxml2\xmlNewCharEncodingHandler(input_name input_input input_output)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [encoding.c:701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fencoding.c&lang=ru#line-701)

  Источник: [encoding.c:689](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/encoding.c#L689) · [encoding.h:263](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/encoding.h#L263)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_88fec74312352efe).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlOpenCharEncodingHandler`](../../docs/core_catalog/bindings/document.lm2#L108702)

  Найдите или создайте обработчик, соответствующий кодировке. Следующие конвертеры просматриваются по порядку:

  **Результат:** XML_ERR_OK, XML_ERR_UNSUPPORTED_ENCODING  или другой error code xmlParserErrors.

  **Форма вызова [`xmlOpenCharEncodingHandler`](../../docs/core_catalog/bindings/document.lm2#L108702):**

  ```lm2
  document\xml\libxml2\xmlOpenCharEncodingHandler(input_name input_output input_out)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [encoding.c:1168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fencoding.c&lang=ru#line-1168)

  Источник: [encoding.c:1145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/encoding.c#L1145) · [encoding.h:248](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/encoding.h#L248)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_0f194dafd062a650).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlRegisterCharEncodingHandler`](../../docs/core_catalog/bindings/document.lm2#L118413)

  Зарегистрируйте обработчик кодировки char.

  **Форма вызова [`xmlRegisterCharEncodingHandler`](../../docs/core_catalog/bindings/document.lm2#L118413):**

  ```lm2
  document\xml\libxml2\xmlRegisterCharEncodingHandler(input_handler)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [encoding.c:870](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fencoding.c&lang=ru#line-870)

  Источник: [encoding.c:861](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/encoding.c#L861) · [encoding.h:243](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/encoding.h#L243)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_225bbcc8f281df57).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

### URI и представление текста

| Аргументы | Назначение и использование |
| --- | --- |
| `cur`, `elem` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `URI`, `base`, `uri`, `path`, `str`, `target`, `text`, `quotes` | URI/путь и базовый URI для разрешения ссылки либо текст для представления с кавычками. Pbuf/psize получают сформированную строку и её размер. |

- [`document\xml\text_append`](../../docs/core_catalog/bindings/document.lm2#L107220)

  Добавить фрагмент текста в конец списка

  **Форма вызова [`apr_text_append`](../../docs/core_catalog/bindings/document.lm2#L107220):**

  ```lm2
  document\xml\apr_util\text_append(input_p input_hdr input_text)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_xml.c:572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fxml%2Fapr_xml.c&lang=ru#line-572)

  Источник: [apr_xml.h:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xml.h#L71) · [apr_xml.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xml.h#L77)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_19c7d87691b5cabe).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`document\xml\xml_insert_uri`](../../docs/core_catalog/bindings/document.lm2#L107190)

  верните index URI (существующий) или вставьте его и верните новый index

  **Результат:** int index uri

  **Форма вызова [`apr_xml_insert_uri`](../../docs/core_catalog/bindings/document.lm2#L107190):**

  ```lm2
  document\xml\apr_util\xml_insert_uri(input_uri_array input_uri)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_xml.c:991](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fxml%2Fapr_xml.c&lang=ru#line-991)

  Источник: [apr_xml.h:329](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xml.h#L329) · [apr_xml.h:335](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xml.h#L335)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_6d7106be78076d98).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: XML](https://ru.wikipedia.org/wiki/XML) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`document\xml\xml_quote_elem`](../../docs/core_catalog/bindings/document.lm2#L107248)

  Цитировать элемент XML

  **Форма вызова [`apr_xml_quote_elem`](../../docs/core_catalog/bindings/document.lm2#L107248):**

  ```lm2
  document\xml\apr_util\xml_quote_elem(input_p input_elem)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_xml.c:925](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fxml%2Fapr_xml.c&lang=ru#line-925)

  Источник: [apr_xml.h:320](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xml.h#L320) · [apr_xml.h:325](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xml.h#L325)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_c30dc69229a2cc40).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: XML](https://ru.wikipedia.org/wiki/XML) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`document\xml\xml_quote_string`](../../docs/core_catalog/bindings/document.lm2#L107206)

  цитата string XML. Замените '\<', '\>', and '\&' на '\<', '\>',  и '\&'.

  **Результат:** string в кавычках

  **Форма вызова [`apr_xml_quote_string`](../../docs/core_catalog/bindings/document.lm2#L107206):**

  ```lm2
  document\xml\apr_util\xml_quote_string(input_p input_s input_quotes)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_xml.c:606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fxml%2Fapr_xml.c&lang=ru#line-606)

  Источник: [apr_xml.h:307](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xml.h#L307) · [apr_xml.h:317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xml.h#L317)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_029c5d43f01e7863).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML](https://ru.wikipedia.org/wiki/XML) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`document\xml\xml_to_text`](../../docs/core_catalog/bindings/document.lm2#L107286)

  Преобразует дерево элементов XML в плоский текст.

  **Форма вызова [`apr_xml_to_text`](../../docs/core_catalog/bindings/document.lm2#L107286):**

  ```lm2
  document\xml\apr_util\xml_to_text(input_p input_elem input_style input_namespaces input_ns_map input_pbuf input_psize)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_xml.c:959](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fxml%2Fapr_xml.c&lang=ru#line-959)

  Источник: [apr_xml.h:269](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xml.h#L269) · [apr_xml.h:286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xml.h#L286)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_0c835d7d0cd1f2cf).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML](https://ru.wikipedia.org/wiki/XML) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`document\xml\xmlBuildRelativeURI`](../../docs/core_catalog/bindings/document.lm2#L117588)

  См. #xmlBuildRelativeURISafe.

  **Результат:** новая string URI (которая должна быть освобождена вызывающей стороной) или NULL в случае ошибки.

  **Форма вызова [`xmlBuildRelativeURI`](../../docs/core_catalog/bindings/document.lm2#L117588):**

  ```lm2
  document\xml\libxml2\xmlBuildRelativeURI(input_URI input_base)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [uri.c:2720](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Furi.c&lang=ru#line-2720)

  Источник: [uri.c:2711](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/uri.c#L2711) · [uri.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/uri.h#L66)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_72ab821f655ecfad).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: URI](https://ru.wikipedia.org/wiki/URI) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlBuildRelativeURISafe`](../../docs/core_catalog/bindings/document.lm2#L110119)

  Выражает URI ссылки относительно основания. Некоторые примеры этой операции включают в себя:

  **Результат:** 0 в случае успеха, -1, если memory allocation не удалось, или error code, если URI или база недействительны.

  **Форма вызова [`xmlBuildRelativeURISafe`](../../docs/core_catalog/bindings/document.lm2#L110119):**

  ```lm2
  document\xml\libxml2\xmlBuildRelativeURISafe(input_URI input_base input_out)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [uri.c:2491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Furi.c&lang=ru#line-2491)

  Источник: [uri.c:2466](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/uri.c#L2466) · [uri.h:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/uri.h#L62)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_016952d38ed81dfa).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: URI](https://ru.wikipedia.org/wiki/URI) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlBuildURI`](../../docs/core_catalog/bindings/document.lm2#L117597)

  Вычисляет окончательный URI ссылки, проверяя корректность данного URI и создавая окончательный URI с использованием базы URI. Это обрабатывается в соответствии с разделом 5.2 документа RFC 2396.

  **Результат:** новая string URI (которая должна быть освобождена вызывающей стороной) или NULL в случае ошибки.

  **Форма вызова [`xmlBuildURI`](../../docs/core_catalog/bindings/document.lm2#L117597):**

  ```lm2
  document\xml\libxml2\xmlBuildURI(input_URI input_base)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [uri.c:2336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Furi.c&lang=ru#line-2336)

  Источник: [uri.c:2322](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/uri.c#L2322) · [uri.h:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/uri.h#L59)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_12c77ceb64ec9e5d).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: URI](https://ru.wikipedia.org/wiki/URI) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlBuildURISafe`](../../docs/core_catalog/bindings/document.lm2#L110129)

  Вычисляет окончательный URI ссылки, проверяя корректность данного URI и создавая окончательный URI с использованием базы URI. Это обрабатывается в соответствии с разделом 5.2 документа RFC 2396.

  **Результат:** 0 в случае успеха, -1, если memory allocation не удалось, или error code, если URI или база недействительны.

  **Форма вызова [`xmlBuildURISafe`](../../docs/core_catalog/bindings/document.lm2#L110129):**

  ```lm2
  document\xml\libxml2\xmlBuildURISafe(input_URI input_base input_out)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [uri.c:1972](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Furi.c&lang=ru#line-1972)

  Источник: [uri.c:1955](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/uri.c#L1955) · [uri.h:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/uri.h#L55)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_6c5a614fdf0418b2).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: URI](https://ru.wikipedia.org/wiki/URI) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCanonicPath`](../../docs/core_catalog/bindings/document.lm2#L117753)

  Готовит путь.

  **Результат:** сбежавший путь.

  **Форма вызова [`xmlCanonicPath`](../../docs/core_catalog/bindings/document.lm2#L117753):**

  ```lm2
  document\xml\libxml2\xmlCanonicPath(input_path)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [uri.c:2746](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Furi.c&lang=ru#line-2746)

  Источник: [uri.c:2728](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/uri.c#L2728) · [uri.h:98](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/uri.h#L98)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_0231e9645092f7a4).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCharStrdup`](../../docs/core_catalog/bindings/document.lm2#L107845)

  strdup для char на xmlChar

  **Результат:** новый xmlChar * или NULL

  **Форма вызова [`xmlCharStrdup`](../../docs/core_catalog/bindings/document.lm2#L107845):**

  ```lm2
  document\xml\libxml2\xmlCharStrdup(input_cur)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlstring.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlstring.c&lang=ru#line-115)

  Источник: [xmlstring.c:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlstring.c#L107) · [xmlstring.h:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlstring.h#L48)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_6308e3c5fe1dee6c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCharStrndup`](../../docs/core_catalog/bindings/document.lm2#L108566)

  строка для char на xmlChar

  **Результат:** новый xmlChar * или NULL

  **Форма вызова [`xmlCharStrndup`](../../docs/core_catalog/bindings/document.lm2#L108566):**

  ```lm2
  document\xml\libxml2\xmlCharStrndup(input_cur input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlstring.c:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlstring.c&lang=ru#line-89)

  Источник: [xmlstring.c:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlstring.c#L80) · [xmlstring.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlstring.h#L45)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_f6326a010e1d69ee).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCreateURI`](../../docs/core_catalog/bindings/document.lm2#L117220)

  Просто создает пустой xmlURI.

  **Результат:** новая structure или NULL в случае ошибки

  **Форма вызова [`xmlCreateURI`](../../docs/core_catalog/bindings/document.lm2#L117220):**

  ```lm2
  document\xml\libxml2\xmlCreateURI()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [uri.c:1058](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Furi.c&lang=ru#line-1058)

  Источник: [uri.c:1052](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/uri.c#L1052) · [uri.h:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/uri.h#L53)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_0842d5ce2fd8a4b5).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: URI](https://ru.wikipedia.org/wiki/URI) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlFreeURI`](../../docs/core_catalog/bindings/document.lm2#L120415)

  Освободите структуру xmlURI.

  **Форма вызова [`xmlFreeURI`](../../docs/core_catalog/bindings/document.lm2#L120415):**

  ```lm2
  document\xml\libxml2\xmlFreeURI(input_uri)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [uri.c:1412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Furi.c&lang=ru#line-1412)

  Источник: [uri.c:1406](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/uri.c#L1406) · [uri.h:96](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/uri.h#L96)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_4f3525e4a6a0580f).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: URI](https://ru.wikipedia.org/wiki/URI) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNormalizeURIPath`](../../docs/core_catalog/bindings/document.lm2#L117538)

  Применяет шаги нормализации 5 к string пути, то есть RFC 2396 Section 5.2, шаги от 6.c до 6.g.

  **Результат:** 0 или error code

  **Форма вызова [`xmlNormalizeURIPath`](../../docs/core_catalog/bindings/document.lm2#L117538):**

  ```lm2
  document\xml\libxml2\xmlNormalizeURIPath(input_path)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [uri.c:1555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Furi.c&lang=ru#line-1555)

  Источник: [uri.c:1545](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/uri.c#L1545) · [uri.h:92](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/uri.h#L92)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_592642c3c720b5cc).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: URI](https://ru.wikipedia.org/wiki/URI) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlPathToURI`](../../docs/core_catalog/bindings/document.lm2#L117762)

  Создает URI, выражающий существующий путь.

  **Результат:** новый URI или дубликат parameter пути, если построение не удалось. Вызывающая сторона отвечает за освобождение memory, занятой возвращаемой string. Если недостаточно доступной memory или argument равен NULL, function возвращает NULL.

  **Форма вызова [`xmlPathToURI`](../../docs/core_catalog/bindings/document.lm2#L117762):**

  ```lm2
  document\xml\libxml2\xmlPathToURI(input_path)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [uri.c:2780](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Furi.c&lang=ru#line-2780)

  Источник: [uri.c:2770](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/uri.c#L2770) · [uri.h:100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/uri.h#L100)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_ea9167fab546dc19).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: URI](https://ru.wikipedia.org/wiki/URI) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlPrintURI`](../../docs/core_catalog/bindings/document.lm2#L109347)

  Печатает URI в stream `stream`.

  **Форма вызова [`xmlPrintURI`](../../docs/core_catalog/bindings/document.lm2#L109347):**

  ```lm2
  document\xml\libxml2\xmlPrintURI(input_stream input_uri)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [uri.c:1367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Furi.c&lang=ru#line-1367)

  Источник: [uri.c:1360](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/uri.c#L1360) · [uri.h:82](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/uri.h#L82)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_b33e88d009e323fc).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: URI](https://ru.wikipedia.org/wiki/URI) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlURIEscape`](../../docs/core_catalog/bindings/document.lm2#L117902)

  Экранирование подпрограммы, проверка достоверности не выполняется! Он попытается избежать символов, требующих этого, но это основано на эвристике, и в этом невозможно быть уверенным.

  **Результат:** копия string, но экранированная

  **Форма вызова [`xmlURIEscape`](../../docs/core_catalog/bindings/document.lm2#L117902):**

  ```lm2
  document\xml\libxml2\xmlURIEscape(input_str)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [uri.c:1713](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Furi.c&lang=ru#line-1713)

  Источник: [uri.c:1700](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/uri.c#L1700) · [uri.h:94](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/uri.h#L94)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_7d42dae1074369c5).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: URI](https://ru.wikipedia.org/wiki/URI) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlURIEscapeStr`](../../docs/core_catalog/bindings/document.lm2#L117879)

  Эта процедура преобразует string в шестнадцатеричный формат, игнорируя незарезервированные символы a-z, A-Z, 0-9, "-._~", , несколько дополнительных разделителей "!*'()", ген-разделитель "@" (почему?) и символы в списке исключений.

  **Результат:** новая экранированная string или NULL в случае ошибки.

  **Форма вызова [`xmlURIEscapeStr`](../../docs/core_catalog/bindings/document.lm2#L117879):**

  ```lm2
  document\xml\libxml2\xmlURIEscapeStr(input_str input_list)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [uri.c:1637](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Furi.c&lang=ru#line-1637)

  Источник: [uri.c:1627](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/uri.c#L1627) · [uri.h:85](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/uri.h#L85)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_cb2c6f4fcae52494).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: URI](https://ru.wikipedia.org/wiki/URI) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlURIUnescapeString`](../../docs/core_catalog/bindings/document.lm2#L108686)

  Процедура отмены экранирования, но не проверяет, является ли string URI. Выходные данные представляют собой прямой unsigned перевод значений %char XX (без кодирования). Обратите внимание, что длина результата может быть только меньше или того же размера, что и входная string.

  **Результат:** копия string, но не экранированная, вернет NULL только в случае ошибки

  **Форма вызова [`xmlURIUnescapeString`](../../docs/core_catalog/bindings/document.lm2#L108686):**

  ```lm2
  document\xml\libxml2\xmlURIUnescapeString(input_str input_len input_target)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [uri.c:1580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Furi.c&lang=ru#line-1580)

  Источник: [uri.c:1567](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/uri.c#L1567) · [uri.h:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/uri.h#L88)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_c5137affe8ae9254).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: URI](https://ru.wikipedia.org/wiki/URI) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

[Все группы операторов](../operators.ru.md) · [Документы XML](document-xml.ru.md)
