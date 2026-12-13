# Текст, кодировки и URI

Текст, кодировки и URI — библиотеки Apache APR-util и libxml2.

[Все группы операторов](../operators.ru.md) · [Документы XML](document-xml.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\xml`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L107014) | Дополнительные службы APR: кодирование, контейнеры, XML и доступ к данным. |
| libxml2 | [Справка](../../docs/core_catalog/bindings/scientific_formats_libxml2.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L107329) | Разбор, создание и изменение XML, поиск XPath и проверка документов. |

<a id="purpose-strings"></a>
## Текст, кодировки и URI

xmlChar обычно хранит байты UTF-8. Байтовая длина, число кодовых точек и длина записи URI — разные величины; преобразование кодировки и разбор URI имеют отдельные контексты.

### Строки xmlChar

| Аргументы | Назначение и использование |
| --- | --- |
| `cur`, `doc` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `len`, `utf`, `str`, `str1`, `str2`, `cur`, `add`, `start` | Строки xmlChar/UTF-8, добавляемый текст и предел длины. UTF8-варианты выбирают кодовые точки; обычные байтовые варианты считают байты. |

- [`document\xml\xmlStrEqual`](../../docs/core_catalog/bindings/document.lm2#L117759)

  Проверьте, равны ли обе string или имеют ли они одинаковое содержимое. Должно быть немного читабельнее и быстрее, чем #xmlStrcmp.

  **Результат:** 1, если они равны, 0, если они разные.

  **Форма вызова [`xmlStrEqual`](../../docs/core_catalog/bindings/document.lm2#L117759):**

  ```lm2
  document\xml\libxml2\xmlStrEqual(input_str1 input_str2)
  ```

  **Реализация C:** [xmlstring.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlstring.c&lang=ru#line-157)

  Источник: [xmlstring.c:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlstring.c&lang=ru#line-147) · [xmlstring.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlstring.h&lang=ru#line-77) · [Адаптер LMX: document.lm2:117750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-117750)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_aa13314a3fb6dc9b).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlStrPrintf`](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_270a2344c4baa1a8)

  **Форма вызова `xmlStrPrintf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [xmlstring.c:523](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlstring.c&lang=ru#line-523)

  Источник: [xmlstring.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlstring.h&lang=ru#line-97) · [Описание LMX: scientific_formats_libxml2.lmx:1263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fscientific_formats_libxml2.lmx&lang=ru#line-1263) · [xmlstring.c:516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlstring.c&lang=ru#line-516)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_270a2344c4baa1a8).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlStrQEqual`](../../docs/core_catalog/bindings/document.lm2#L117687)

  Проверьте, равно ли QName заданной string

  **Результат:** 1, если они равны, 0, если они разные.

  **Форма вызова [`xmlStrQEqual`](../../docs/core_catalog/bindings/document.lm2#L117687):**

  ```lm2
  document\xml\libxml2\xmlStrQEqual(input_pref input_name input_str)
  ```

  **Реализация C:** [xmlstring.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlstring.c&lang=ru#line-181)

  Источник: [xmlstring.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlstring.c&lang=ru#line-171) · [xmlstring.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlstring.h&lang=ru#line-80) · [Адаптер LMX: document.lm2:117676](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-117676)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_36f5904b5323596d).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlStrVPrintf`](../../docs/core_catalog/bindings/document.lm2#L111272)

  Форматирует `msg` и помещает результат в `buf`.

  **Результат:** количество символов, записываемых в `buf` или -1 в случае возникновения ошибки.

  **Форма вызова [`xmlStrVPrintf`](../../docs/core_catalog/bindings/document.lm2#L111272):**

  ```lm2
  document\xml\libxml2\xmlStrVPrintf(input_buf input_len input_msg input_ap)
  ```

  **Реализация C:** [xmlstring.c:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlstring.c&lang=ru#line-549)

  Источник: [xmlstring.c:539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlstring.c&lang=ru#line-539) · [xmlstring.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlstring.h&lang=ru#line-102) · [Адаптер LMX: document.lm2:111259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-111259)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_be335a153c1b4179).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlStrcasecmp`](../../docs/core_catalog/bindings/document.lm2#L117767)

  strcasecmp для xmlChar

  **Результат:** integer результат сравнения

  **Форма вызова [`xmlStrcasecmp`](../../docs/core_catalog/bindings/document.lm2#L117767):**

  ```lm2
  document\xml\libxml2\xmlStrcasecmp(input_str1 input_str2)
  ```

  **Реализация C:** [xmlstring.c:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlstring.c&lang=ru#line-266)

  Источник: [xmlstring.c:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlstring.c&lang=ru#line-257) · [xmlstring.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlstring.h&lang=ru#line-70) · [Адаптер LMX: document.lm2:117750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-117750)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_d0387037c39814e8).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlStrcasestr`](../../docs/core_catalog/bindings/document.lm2#L117825)

  строка без учета регистра для xmlChar

  **Результат:** xmlChar * для первого появления или NULL.

  **Форма вызова [`xmlStrcasestr`](../../docs/core_catalog/bindings/document.lm2#L117825):**

  ```lm2
  document\xml\libxml2\xmlStrcasestr(input_str input_val)
  ```

  **Реализация C:** [xmlstring.c:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlstring.c&lang=ru#line-356)

  Источник: [xmlstring.c:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlstring.c&lang=ru#line-347) · [xmlstring.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlstring.h&lang=ru#line-60) · [Адаптер LMX: document.lm2:117816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-117816)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_ac0152d1a6c3b40b).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlStrcat`](../../docs/core_catalog/bindings/document.lm2#L111288)

  strcat для array xmlChar. Поскольку они должны быть закодированы в UTF-8  или кодировке с 8-битными символами, мы предполагаем знак завершения '0'.

  **Результат:** новый xmlChar *, содержащий объединенную string. Исходный `cur` перераспределен и не должен освобождаться.

  **Форма вызова [`xmlStrcat`](../../docs/core_catalog/bindings/document.lm2#L111288):**

  ```lm2
  document\xml\libxml2\xmlStrcat(input_cur input_add)
  ```

  **Реализация C:** [xmlstring.c:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlstring.c&lang=ru#line-502)

  Источник: [xmlstring.c:491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlstring.c&lang=ru#line-491) · [xmlstring.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlstring.h&lang=ru#line-86) · [Адаптер LMX: document.lm2:111277](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-111277)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_086e88b7261d380d).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlStrchr`](../../docs/core_catalog/bindings/document.lm2#L110132)

  strchr для xmlChar

  **Результат:** xmlChar * для первого появления или NULL.

  **Форма вызова [`xmlStrchr`](../../docs/core_catalog/bindings/document.lm2#L110132):**

  ```lm2
  document\xml\libxml2\xmlStrchr(input_str input_val)
  ```

  **Реализация C:** [xmlstring.c:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlstring.c&lang=ru#line-312)

  Источник: [xmlstring.c:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlstring.c&lang=ru#line-303) · [xmlstring.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlstring.h&lang=ru#line-54) · [Адаптер LMX: document.lm2:110123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-110123)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_c2415519d978b070).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlStrcmp`](../../docs/core_catalog/bindings/document.lm2#L117775)

  strcmp для xmlChar

  **Результат:** integer результат сравнения

  **Форма вызова [`xmlStrcmp`](../../docs/core_catalog/bindings/document.lm2#L117775):**

  ```lm2
  document\xml\libxml2\xmlStrcmp(input_str1 input_str2)
  ```

  **Реализация C:** [xmlstring.c:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlstring.c&lang=ru#line-132)

  Источник: [xmlstring.c:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlstring.c&lang=ru#line-123) · [xmlstring.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlstring.h&lang=ru#line-63) · [Адаптер LMX: document.lm2:117750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-117750)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_80c56e302c2271be).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlStrdup`](../../docs/core_catalog/bindings/document.lm2#L117574)

  xmlChar обработка

  **Результат:** новый xmlChar * или NULL

  **Форма вызова [`xmlStrdup`](../../docs/core_catalog/bindings/document.lm2#L117574):**

  ```lm2
  document\xml\libxml2\xmlStrdup(input_cur)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  strdup для array xmlChar. Поскольку они должны быть закодированы в UTF-8  или кодировке с 8-битными символами, мы предполагаем знак завершения '0'.

  </details>

  **Реализация C:** [xmlstring.c:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlstring.c&lang=ru#line-72)

  Источник: [xmlstring.c:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlstring.c&lang=ru#line-63) · [xmlstring.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlstring.h&lang=ru#line-36) · [Адаптер LMX: document.lm2:117567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-117567)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_73fc332b7e49213b).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlStringGetNodeList`](../../docs/core_catalog/bindings/document.lm2#L110211)

  Проанализируйте значение атрибута и создайте список узлов с текстовыми узлами и узлами ссылок на сущности. Полученные узлы будут связаны с документом, если он предусмотрен. Документ также используется для поиска сущностей.

  **Результат:** pointer на первого дочернего элемента или NULL, если значение пустое или memory allocation не удалось.

  **Форма вызова [`xmlStringGetNodeList`](../../docs/core_catalog/bindings/document.lm2#L110211):**

  ```lm2
  document\xml\libxml2\xmlStringGetNodeList(input_doc input_value)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  Введенные данные не проверены. Синтаксические ошибки или ссылки на необъявленные сущности будут молча игнорироваться с неопределенными результатами.

  </details>

  **Реализация C:** [tree.c:1283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-1283)

  Источник: [tree.c:1265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-1265) · [tree.h:1237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-1237) · [Адаптер LMX: document.lm2:110201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-110201)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_b22947def191a7fe).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlStringLenGetNodeList`](../../docs/core_catalog/bindings/document.lm2#L110227)

  См. #xmlStringGetNodeList.

  **Результат:** pointer на первого дочернего элемента или NULL, если значение пустое или memory allocation не удалось.

  **Форма вызова [`xmlStringLenGetNodeList`](../../docs/core_catalog/bindings/document.lm2#L110227):**

  ```lm2
  document\xml\libxml2\xmlStringLenGetNodeList(input_doc input_value input_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая внутренняя функция. Не используйте её в прикладном коде.

  </details>

  **Реализация C:** [tree.c:1257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-1257)

  Источник: [tree.c:1245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=ru#line-1245) · [tree.h:1240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=ru#line-1240) · [Адаптер LMX: document.lm2:110216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-110216)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_b4ed4bb22c3674c5).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlStrlen`](../../docs/core_catalog/bindings/document.lm2#L117800)

  длина string xmlChar

  **Результат:** число xmlChar, содержащееся в ARRAY.

  **Форма вызова [`xmlStrlen`](../../docs/core_catalog/bindings/document.lm2#L117800):**

  ```lm2
  document\xml\libxml2\xmlStrlen(input_str)
  ```

  **Реализация C:** [xmlstring.c:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlstring.c&lang=ru#line-405)

  Источник: [xmlstring.c:397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlstring.c&lang=ru#line-397) · [xmlstring.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlstring.h&lang=ru#line-84) · [Адаптер LMX: document.lm2:117793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-117793)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_de52a96810e94fae).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlStrncasecmp`](../../docs/core_catalog/bindings/document.lm2#L109966)

  strncasecmp для xmlChar

  **Результат:** integer результат сравнения

  **Форма вызова [`xmlStrncasecmp`](../../docs/core_catalog/bindings/document.lm2#L109966):**

  ```lm2
  document\xml\libxml2\xmlStrncasecmp(input_str1 input_str2 input_len)
  ```

  **Реализация C:** [xmlstring.c:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlstring.c&lang=ru#line-289)

  Источник: [xmlstring.c:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlstring.c&lang=ru#line-279) · [xmlstring.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlstring.h&lang=ru#line-73) · [Адаптер LMX: document.lm2:109955](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-109955)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_c5679d1cb3eac491).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlStrncat`](../../docs/core_catalog/bindings/document.lm2#L111305)

  strncat для array xmlChar, он расширит `cur` длиной первых byte `add`. Обратите внимание, что если `len` < 0 , то это ошибка API и будет возвращен NULL.

  **Результат:** новый xmlChar *, исходный `cur` перераспределен и не должен освобождаться.

  **Форма вызова [`xmlStrncat`](../../docs/core_catalog/bindings/document.lm2#L111305):**

  ```lm2
  document\xml\libxml2\xmlStrncat(input_cur input_add input_len)
  ```

  **Реализация C:** [xmlstring.c:423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlstring.c&lang=ru#line-423)

  Источник: [xmlstring.c:410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlstring.c&lang=ru#line-410) · [xmlstring.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlstring.h&lang=ru#line-89) · [Адаптер LMX: document.lm2:111293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-111293)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_44eeb0202e74805a).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlStrncatNew`](../../docs/core_catalog/bindings/document.lm2#L109991)

  то же, что #xmlStrncat, но создает новую string. Исходные две string не освобождаются. Если `len` < 0, длина будет рассчитана автоматически.

  **Результат:** новый xmlChar * или NULL

  **Форма вызова [`xmlStrncatNew`](../../docs/core_catalog/bindings/document.lm2#L109991):**

  ```lm2
  document\xml\libxml2\xmlStrncatNew(input_str1 input_str2 input_len)
  ```

  **Реализация C:** [xmlstring.c:465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlstring.c&lang=ru#line-465)

  Источник: [xmlstring.c:454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlstring.c&lang=ru#line-454) · [xmlstring.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlstring.h&lang=ru#line-93) · [Адаптер LMX: document.lm2:109979](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-109979)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_905bee83e9a3a61d).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlStrncmp`](../../docs/core_catalog/bindings/document.lm2#L109975)

  strncmp для xmlChar

  **Результат:** integer результат сравнения

  **Форма вызова [`xmlStrncmp`](../../docs/core_catalog/bindings/document.lm2#L109975):**

  ```lm2
  document\xml\libxml2\xmlStrncmp(input_str1 input_str2 input_len)
  ```

  **Реализация C:** [xmlstring.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlstring.c&lang=ru#line-206)

  Источник: [xmlstring.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlstring.c&lang=ru#line-196) · [xmlstring.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlstring.h&lang=ru#line-66) · [Адаптер LMX: document.lm2:109955](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-109955)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_2f5c8ebd314b52f4).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlStrndup`](../../docs/core_catalog/bindings/document.lm2#L109842)

  строка для array xmlChar

  **Результат:** новый xmlChar * или NULL

  **Форма вызова [`xmlStrndup`](../../docs/core_catalog/bindings/document.lm2#L109842):**

  ```lm2
  document\xml\libxml2\xmlStrndup(input_cur input_len)
  ```

  **Реализация C:** [xmlstring.c:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlstring.c&lang=ru#line-50)

  Источник: [xmlstring.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlstring.c&lang=ru#line-42) · [xmlstring.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlstring.h&lang=ru#line-42) · [Адаптер LMX: document.lm2:109833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-109833)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_7aebfb4fd836c669).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlStrstr`](../../docs/core_catalog/bindings/document.lm2#L117833)

  strstr для xmlChar

  **Результат:** xmlChar * для первого появления или NULL.

  **Форма вызова [`xmlStrstr`](../../docs/core_catalog/bindings/document.lm2#L117833):**

  ```lm2
  document\xml\libxml2\xmlStrstr(input_str input_val)
  ```

  **Реализация C:** [xmlstring.c:330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlstring.c&lang=ru#line-330)

  Источник: [xmlstring.c:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlstring.c&lang=ru#line-321) · [xmlstring.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlstring.h&lang=ru#line-57) · [Адаптер LMX: document.lm2:117816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-117816)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_082919557b8527b8).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlStrsub`](../../docs/core_catalog/bindings/document.lm2#L109934)

  Извлечь подстроку заданной string

  **Результат:** xmlChar * для первого появления или NULL.

  **Форма вызова [`xmlStrsub`](../../docs/core_catalog/bindings/document.lm2#L109934):**

  ```lm2
  document\xml\libxml2\xmlStrsub(input_str input_start input_len)
  ```

  **Реализация C:** [xmlstring.c:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlstring.c&lang=ru#line-382)

  Источник: [xmlstring.c:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlstring.c&lang=ru#line-372) · [xmlstring.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlstring.h&lang=ru#line-50) · [Адаптер LMX: document.lm2:109923](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-109923)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_50eabf3aea988cd2).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlUTF8Charcmp`](../../docs/core_catalog/bindings/document.lm2#L117897)

  сравнивает два значения UCS4

  **Результат:** результат сравнения как с #xmlStrncmp

  **Форма вызова [`xmlUTF8Charcmp`](../../docs/core_catalog/bindings/document.lm2#L117897):**

  ```lm2
  document\xml\libxml2\xmlUTF8Charcmp(input_utf1 input_utf2)
  ```

  **Реализация C:** [xmlstring.c:752](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlstring.c&lang=ru#line-752)

  Источник: [xmlstring.c:744](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlstring.c&lang=ru#line-744) · [xmlstring.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlstring.h&lang=ru#line-133) · [Адаптер LMX: document.lm2:117888](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-117888)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_20ea24761e460def).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlUTF8Size`](../../docs/core_catalog/bindings/document.lm2#L117908)

  вычисляет внутренний размер символа UTF8

  **Результат:** количество byte в символе, -1 при ошибке format

  **Форма вызова [`xmlUTF8Size`](../../docs/core_catalog/bindings/document.lm2#L117908):**

  ```lm2
  document\xml\libxml2\xmlUTF8Size(input_utf)
  ```

  <a id="worked-capi_18d0684aa9520dc0"></a>
  **Пример на LMX · `xmlUTF8Size`**

  В начале буфера `utf` находится буква «я» в UTF-8. Проверим, сколько байтов занимает первый знак.

  ```lm2
  int: bytes := document\xml\libxml2\xmlUTF8Size(utf)
  int: twoBytes := bytes = 2
  ```

  Для «я» получим 2. Если функция вернёт −1, использовать результат как длину нельзя.

  **Реализация C:** [xmlstring.c:723](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlstring.c&lang=ru#line-723)

  Источник: [xmlstring.c:716](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlstring.c&lang=ru#line-716) · [xmlstring.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlstring.h&lang=ru#line-131) · [Адаптер LMX: document.lm2:117901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-117901)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_18d0684aa9520dc0).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlUTF8Strlen`](../../docs/core_catalog/bindings/document.lm2#L117915)

  вычисляет длину string UTF8, он не выполняет полную проверку UTF8 содержимого string.

  **Результат:** количество символов в string или -1 в случае ошибки

  **Форма вызова [`xmlUTF8Strlen`](../../docs/core_catalog/bindings/document.lm2#L117915):**

  ```lm2
  document\xml\libxml2\xmlUTF8Strlen(input_utf)
  ```

  **Реализация C:** [xmlstring.c:770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlstring.c&lang=ru#line-770)

  Источник: [xmlstring.c:762](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlstring.c&lang=ru#line-762) · [xmlstring.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlstring.h&lang=ru#line-129) · [Адаптер LMX: document.lm2:117901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-117901)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_b16970308d927675).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlUTF8Strloc`](../../docs/core_catalog/bindings/document.lm2#L117928)

  function, обеспечивающая относительное расположение UTF8 char

  **Результат:** относительная позиция символа желаемого char или -1, если не найдена

  **Форма вызова [`xmlUTF8Strloc`](../../docs/core_catalog/bindings/document.lm2#L117928):**

  ```lm2
  document\xml\libxml2\xmlUTF8Strloc(input_utf input_utfchar)
  ```

  **Реализация C:** [xmlstring.c:1023](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlstring.c&lang=ru#line-1023)

  Источник: [xmlstring.c:1014](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlstring.c&lang=ru#line-1014) · [xmlstring.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlstring.h&lang=ru#line-122) · [Адаптер LMX: document.lm2:117919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-117919)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_0609ab043ebf7d5e).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlUTF8Strndup`](../../docs/core_catalog/bindings/document.lm2#L109868)

  строка для array UTF8

  **Результат:** новый UTF8 * или NULL

  **Форма вызова [`xmlUTF8Strndup`](../../docs/core_catalog/bindings/document.lm2#L109868):**

  ```lm2
  document\xml\libxml2\xmlUTF8Strndup(input_utf input_len)
  ```

  **Реализация C:** [xmlstring.c:967](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlstring.c&lang=ru#line-967)

  Источник: [xmlstring.c:959](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlstring.c&lang=ru#line-959) · [xmlstring.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlstring.h&lang=ru#line-116) · [Адаптер LMX: document.lm2:109859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-109859)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_2bdef006426d5e21).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlUTF8Strpos`](../../docs/core_catalog/bindings/document.lm2#L109881)

  function, обеспечивающая эквивалент извлечения символа из array string

  **Результат:** pointer на символ UTF8 или NULL

  **Форма вызова [`xmlUTF8Strpos`](../../docs/core_catalog/bindings/document.lm2#L109881):**

  ```lm2
  document\xml\libxml2\xmlUTF8Strpos(input_utf input_pos)
  ```

  **Реализация C:** [xmlstring.c:991](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlstring.c&lang=ru#line-991)

  Источник: [xmlstring.c:982](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlstring.c&lang=ru#line-982) · [xmlstring.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlstring.h&lang=ru#line-119) · [Адаптер LMX: document.lm2:109872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-109872)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_e44131584af129e1).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlUTF8Strsize`](../../docs/core_catalog/bindings/document.lm2#L109855)

  размер storage string UTF8, поведение не гарантируется, если входная string не UTF-8

  **Результат:** размер storage первых символов 'len' ARRAY

  **Форма вызова [`xmlUTF8Strsize`](../../docs/core_catalog/bindings/document.lm2#L109855):**

  ```lm2
  document\xml\libxml2\xmlUTF8Strsize(input_utf input_len)
  ```

  **Реализация C:** [xmlstring.c:933](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlstring.c&lang=ru#line-933)

  Источник: [xmlstring.c:922](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlstring.c&lang=ru#line-922) · [xmlstring.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlstring.h&lang=ru#line-113) · [Адаптер LMX: document.lm2:109846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-109846)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_ed7f98e57e0be874).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlUTF8Strsub`](../../docs/core_catalog/bindings/document.lm2#L109950)

  Создать подстроку из заданной string UTF-8 .

  **Результат:** pointer на вновь созданную string или NULL, если начальный index выходит за пределы или не удалось выделить memory.
  Если len слишком велик, результат усекается.

  **Форма вызова [`xmlUTF8Strsub`](../../docs/core_catalog/bindings/document.lm2#L109950):**

  ```lm2
  document\xml\libxml2\xmlUTF8Strsub(input_utf input_start input_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Создать подстроку из заданной string UTF-8 .

  Примечание: позиции указаны в единицах UTF-8 chars.

  </details>

  **Реализация C:** [xmlstring.c:1060](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlstring.c&lang=ru#line-1060)

  Источник: [xmlstring.c:1047](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlstring.c&lang=ru#line-1047) · [xmlstring.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlstring.h&lang=ru#line-125) · [Адаптер LMX: document.lm2:109938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-109938)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_d2923cdce4889d9e).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlUTF8ToIsolat1`](../../docs/core_catalog/bindings/document.lm2#L110476)

  Экспортируйте несколько полезных function

  **Результат:** количество записанных byte или код xmlCharEncError.

  **Форма вызова [`xmlUTF8ToIsolat1`](../../docs/core_catalog/bindings/document.lm2#L110476):**

  ```lm2
  document\xml\libxml2\xmlUTF8ToIsolat1(input_out input_outlen input_in input_inlen)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Возьмите блок символов UTF-8  и попытайтесь преобразовать его в блок латинских символов ISO 1.

  Значение `inlen` после возврата — это количество использованных byte.
  Значение `outlen` после возврата — это количество созданных byte.

  </details>

  **Реализация C:** [encoding.c:2478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fencoding.c&lang=ru#line-2478)

  Источник: [encoding.c:2464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fencoding.c&lang=ru#line-2464) · [encoding.h:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fencoding.h&lang=ru#line-321) · [Адаптер LMX: document.lm2:110453](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-110453)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_af0f43f420a74ae5).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

<a id="example-capi_de52a96810e94fae"></a>
#### Пример на LMX · `xmlStrlen`

Запишем слово `café` в UTF-8 и добавим завершающий нуль. Измерим длину массива `xmlChar` средствами LibXML2.

```lm2
Utf8ByteCount:
    const: @document\xml\libxml2\xmlChar: text
    return: int
    run:
        return: document\xml\libxml2\xmlStrlen(text)
```

Получим 5 байтов на четыре буквы. Буква é занимает два байта, а завершающий нуль в длину не входит.

[`xmlStrlen`](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_de52a96810e94fae) · [Исходные данные](../../docs/core_catalog/bindings/scientific_formats_libxml2.help.lm2#L47) · [Проверка вызова](../../docs/core_catalog/bindings/scientific_formats_libxml2.help.lm2#L60)

**Практические примеры**

- [Прочитать атрибут XML из памяти](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#scenario-more_data_libxml_attribute)

### Кодировки и преобразование

| Аргументы | Назначение и использование |
| --- | --- |
| `out`, `name`, `in`, `handler`, `output`, `enc`, `alias`, `input` | Вход/выход преобразования кодировки с доступными длинами; inlen/outlen после вызова сообщают использованный/записанный объём. Handler и его контексты сохраняют состояние конвертера. |

- [`document\xml\xmlAddEncodingAlias`](../../docs/core_catalog/bindings/document.lm2#L107919)

  Интерфейсы для кодирования имен и псевдонимов.

  **Результат:** 0 в случае успеха, -1 в случае ошибки.

  **Форма вызова [`xmlAddEncodingAlias`](../../docs/core_catalog/bindings/document.lm2#L107919):**

  ```lm2
  document\xml\libxml2\xmlAddEncodingAlias(input_name input_alias)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Регистрирует псевдоним `alias` для кодировки с именем `name`. Существующие псевдонимы будут перезаписаны.

  устарела: эта function изменяет глобальное состояние и не является thread-safe. См. альтернативу #xmlCtxtSetCharEncConvImpl.

  </details>

  **Реализация C:** [encoding.c:512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fencoding.c&lang=ru#line-512)

  Источник: [encoding.c:500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fencoding.c&lang=ru#line-500) · [encoding.h:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fencoding.h&lang=ru#line-275) · [Адаптер LMX: document.lm2:107910](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-107910)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_f06e9e4523197d9a).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCharEncCloseFunc`](../../docs/core_catalog/bindings/document.lm2#L118334)

  Выпускает xmlCharEncodingHandler. Должен быть вызван после того, как обработчик больше не используется.

  **Результат:** 0.

  **Форма вызова [`xmlCharEncCloseFunc`](../../docs/core_catalog/bindings/document.lm2#L118334):**

  ```lm2
  document\xml\libxml2\xmlCharEncCloseFunc(input_handler)
  ```

  **Реализация C:** [encoding.c:2192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fencoding.c&lang=ru#line-2192)

  Источник: [encoding.c:2184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fencoding.c&lang=ru#line-2184) · [encoding.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fencoding.h&lang=ru#line-319) · [Адаптер LMX: document.lm2:118327](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-118327)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_0b6961b7f19fcd01).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCharEncFirstLine`](../../docs/core_catalog/bindings/document.lm2#L111216)

  DEPERECATED: Не использовать.

  **Результат:** количество записанных byte или код xmlCharEncError.

  **Форма вызова [`xmlCharEncFirstLine`](../../docs/core_catalog/bindings/document.lm2#L111216):**

  ```lm2
  document\xml\libxml2\xmlCharEncFirstLine(input_handler input_out input_in)
  ```

  **Реализация C:** [encoding.c:1777](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fencoding.c&lang=ru#line-1777)

  Источник: [encoding.c:1768](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fencoding.c&lang=ru#line-1768) · [encoding.h:315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fencoding.h&lang=ru#line-315) · [Адаптер LMX: document.lm2:111205](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-111205)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_dc45835bec64314b).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCharEncInFunc`](../../docs/core_catalog/bindings/document.lm2#L111231)

  Общий интерфейс для преобразования входной кодировки.

  **Результат:** количество записанных byte или код xmlCharEncError.

  **Форма вызова [`xmlCharEncInFunc`](../../docs/core_catalog/bindings/document.lm2#L111231):**

  ```lm2
  document\xml\libxml2\xmlCharEncInFunc(input_handler input_out input_in)
  ```

  **Реализация C:** [encoding.c:1893](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fencoding.c&lang=ru#line-1893)

  Источник: [encoding.c:1884](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fencoding.c&lang=ru#line-1884) · [encoding.h:310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fencoding.h&lang=ru#line-310) · [Адаптер LMX: document.lm2:111220](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-111220)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_69021894180b661d).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCharEncNewCustomHandler`](../../docs/core_catalog/bindings/document.lm2#L108765)

  Создайте собственный xmlCharEncodingHandler.

  **Результат:** код xmlParserErrors.

  **Форма вызова [`xmlCharEncNewCustomHandler`](../../docs/core_catalog/bindings/document.lm2#L108765):**

  ```lm2
  document\xml\libxml2\xmlCharEncNewCustomHandler(input_name input_input input_output input_ctxtDtor input_inputCtxt input_outputCtxt input_out)
  ```

  **Реализация C:** [encoding.c:766](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fencoding.c&lang=ru#line-766)

  Источник: [encoding.c:753](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fencoding.c&lang=ru#line-753) · [encoding.h:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fencoding.h&lang=ru#line-267) · [Адаптер LMX: document.lm2:108746](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-108746)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_936f6865494221b9).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCharEncOutFunc`](../../docs/core_catalog/bindings/document.lm2#L111240)

  Общий интерфейс для преобразования выходной кодировки.

  **Результат:** количество записанных byte или код xmlCharEncError.

  **Форма вызова [`xmlCharEncOutFunc`](../../docs/core_catalog/bindings/document.lm2#L111240):**

  ```lm2
  document\xml\libxml2\xmlCharEncOutFunc(input_handler input_out input_in)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Для записи BOM необходимо выполнить первый вызов с `in`, установленным в NULL.

  При использовании библиотеки GNU неподдерживаемые символы в выходной кодировке будут автоматически заменены числовыми ссылками на символы.

  </details>

  **Реализация C:** [encoding.c:2100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fencoding.c&lang=ru#line-2100)

  Источник: [encoding.c:2085](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fencoding.c&lang=ru#line-2085) · [encoding.h:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fencoding.h&lang=ru#line-305) · [Адаптер LMX: document.lm2:111220](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-111220)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_002495ed92ab664a).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCheckUTF8`](../../docs/core_catalog/bindings/document.lm2#L108011)

  Проверяет `utf` на действительность. UTF-8. `utf`  считается завершающимся нулем. Эта function не является сверхстрогой, поскольку она допускает более длинные последовательности UTF-8 , чем необходимо. Обратите внимание, что Java способна создавать эти последовательности, если ее спровоцировать. Также обратите внимание, что эта процедура проверяет максимальный размер byte 4, но не проверяет максимальное значение 0x10ffff.

  **Результат:** значение: true, если `utf` действителен.

  **Форма вызова [`xmlCheckUTF8`](../../docs/core_catalog/bindings/document.lm2#L108011):**

  ```lm2
  document\xml\libxml2\xmlCheckUTF8(input_utf)
  ```

  **Реализация C:** [xmlstring.c:881](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlstring.c&lang=ru#line-881)

  Источник: [xmlstring.c:869](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlstring.c&lang=ru#line-869) · [xmlstring.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlstring.h&lang=ru#line-111) · [Адаптер LMX: document.lm2:108001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-108001)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_3e06489fb5decf4d).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCleanupCharEncodingHandlers`](../../docs/core_catalog/bindings/document.lm2#L116881)

  Очистите memory, выделенную для поддержки кодировки char, отмените регистрацию всех обработчиков кодировки и псевдонимов.

  **Форма вызова [`xmlCleanupCharEncodingHandlers`](../../docs/core_catalog/bindings/document.lm2#L116881):**

  ```lm2
  document\xml\libxml2\xmlCleanupCharEncodingHandlers()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарела: эта function станет частной. Вызовите #xmlCleanupParser, чтобы освободить глобальное состояние, но увидите там предупреждения. #xmlCleanupParser следует вызывать только один раз при выходе из программы. В большинстве случаев у вас вообще нет function очистки вызовов.

  </details>

  **Реализация C:** [encoding.c:840](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fencoding.c&lang=ru#line-840)

  Источник: [encoding.c:829](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fencoding.c&lang=ru#line-829) · [encoding.h:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fencoding.h&lang=ru#line-240) · [Адаптер LMX: document.lm2:116874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-116874)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_d68206ca6f8d9f83).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCleanupEncodingAliases`](../../docs/core_catalog/bindings/document.lm2#L116887)

  Отменяет регистрацию всех псевдонимов.

  **Форма вызова [`xmlCleanupEncodingAliases`](../../docs/core_catalog/bindings/document.lm2#L116887):**

  ```lm2
  document\xml\libxml2\xmlCleanupEncodingAliases()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарела: эта function изменяет глобальное состояние и не является thread-safe. См. альтернативу #xmlCtxtSetCharEncConvImpl.

  </details>

  **Реализация C:** [encoding.c:446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fencoding.c&lang=ru#line-446)

  Источник: [encoding.c:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fencoding.c&lang=ru#line-438) · [encoding.h:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fencoding.h&lang=ru#line-290) · [Адаптер LMX: document.lm2:116874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-116874)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_d62ee66691fe2a93).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCreateCharEncodingHandler`](../../docs/core_catalog/bindings/document.lm2#L108785)

  Найдите или создайте обработчик, соответствующий кодировке. Следующие конвертеры просматриваются по порядку:

  **Результат:** XML_ERR_OK, XML_ERR_UNSUPPORTED_ENCODING  или другой error code xmlParserErrors.

  **Форма вызова [`xmlCreateCharEncodingHandler`](../../docs/core_catalog/bindings/document.lm2#L108785):**

  ```lm2
  document\xml\libxml2\xmlCreateCharEncodingHandler(input_name input_flags input_impl input_implCtxt input_out)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  - Встроенный обработчик (UTF-8, UTF-16, ISO-8859-1, ASCII)
  - Пользовательская реализация, если предусмотрена)
  - Глобальный обработчик, зарегистрированный пользователем (устарел).
  - iconv, если включено
  - ICU, если включено

  Обработчик должен быть закрыт с помощью #xmlCharEncCloseFunc.

  Если кодировка UTF-8, a обработчик NULL, error code не будет возвращен.

  `flags` может содержать XML_ENC_INPUT, XML_ENC_OUTPUT  или оба.

  с: 2.14.0

  </details>

  **Реализация C:** [encoding.c:1064](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fencoding.c&lang=ru#line-1064)

  Источник: [encoding.c:1036](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fencoding.c&lang=ru#line-1036) · [encoding.h:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fencoding.h&lang=ru#line-252) · [Адаптер LMX: document.lm2:108770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-108770)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_253dc1cb247ac728).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlDelEncodingAlias`](../../docs/core_catalog/bindings/document.lm2#L107760)

  Отменяет регистрацию псевдонима кодировки.

  **Результат:** 0 в случае успеха, -1 в случае ошибки.

  **Форма вызова [`xmlDelEncodingAlias`](../../docs/core_catalog/bindings/document.lm2#L107760):**

  ```lm2
  document\xml\libxml2\xmlDelEncodingAlias(input_alias)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарела: эта function изменяет глобальное состояние и не является thread-safe. См. альтернативу #xmlCtxtSetCharEncConvImpl.

  </details>

  **Реализация C:** [encoding.c:584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fencoding.c&lang=ru#line-584)

  Источник: [encoding.c:574](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fencoding.c&lang=ru#line-574) · [encoding.h:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fencoding.h&lang=ru#line-284) · [Адаптер LMX: document.lm2:107753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-107753)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_927097622dc2e555).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlDetectCharEncoding`](../../docs/core_catalog/bindings/document.lm2#L108866)

  Интерфейсы, непосредственно используемые parser.

  **Результат:** значение xmlCharEncoding.

  **Форма вызова [`xmlDetectCharEncoding`](../../docs/core_catalog/bindings/document.lm2#L108866):**

  ```lm2
  document\xml\libxml2\xmlDetectCharEncoding(input_in input_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Угадайте кодировку сущности по первым byte содержимого сущности согласно ненормативному приложению F рекомендации XML-1.0 .

  </details>

  **Реализация C:** [encoding.c:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fencoding.c&lang=ru#line-390)

  Источник: [encoding.c:380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fencoding.c&lang=ru#line-380) · [encoding.h:296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fencoding.h&lang=ru#line-296) · [Адаптер LMX: document.lm2:108856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-108856)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_36a19c89355d149d).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlFindCharEncodingHandler`](../../docs/core_catalog/bindings/document.lm2#L107930)

  Если кодировка UTF-8, , это вернет неактивный обработчик, который не следует использовать.

  **Результат:** обработчик или NULL, если обработчик не найден или произошла ошибка.

  **Форма вызова [`xmlFindCharEncodingHandler`](../../docs/core_catalog/bindings/document.lm2#L107930):**

  ```lm2
  document\xml\libxml2\xmlFindCharEncodingHandler(input_name)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарело: используйте #xmlOpenCharEncodingHandler, чтобы улучшить отчеты об ошибках.

  </details>

  **Реализация C:** [encoding.c:1187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fencoding.c&lang=ru#line-1187)

  Источник: [encoding.c:1175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fencoding.c&lang=ru#line-1175) · [encoding.h:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fencoding.h&lang=ru#line-260) · [Адаптер LMX: document.lm2:107923](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-107923)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_4016865a9b578093).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlGetCharEncodingHandler`](../../docs/core_catalog/bindings/document.lm2#L120779)

  **Результат:** обработчик или NULL, если обработчик не найден или произошла ошибка.

  **Форма вызова [`xmlGetCharEncodingHandler`](../../docs/core_catalog/bindings/document.lm2#L120779):**

  ```lm2
  document\xml\libxml2\xmlGetCharEncodingHandler(input_enc)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарело: используйте #xmlLookupCharEncodingHandler, чтобы улучшить отчеты об ошибках.

  </details>

  **Реализация C:** [encoding.c:1029](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fencoding.c&lang=ru#line-1029)

  Источник: [encoding.c:1020](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fencoding.c&lang=ru#line-1020) · [encoding.h:258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fencoding.h&lang=ru#line-258) · [Адаптер LMX: document.lm2:120773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-120773)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_e480ab7da54cbb15).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlGetCharEncodingName`](../../docs/core_catalog/bindings/document.lm2#L120769)

  Имя "canonical" для кодировки XML. Ср. http://www.w3.org/TR/REC-xml#charencoding Раздел 4.3.3 Кодировка символов в сущностях

  **Результат:** каноническое имя для данной кодировки.

  **Форма вызова [`xmlGetCharEncodingName`](../../docs/core_catalog/bindings/document.lm2#L120769):**

  ```lm2
  document\xml\libxml2\xmlGetCharEncodingName(input_enc)
  ```

  **Реализация C:** [encoding.c:663](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fencoding.c&lang=ru#line-663)

  Источник: [encoding.c:654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fencoding.c&lang=ru#line-654) · [encoding.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fencoding.h&lang=ru#line-294) · [Адаптер LMX: document.lm2:120761](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-120761)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_26caef7bc44d6688).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlGetEncodingAlias`](../../docs/core_catalog/bindings/document.lm2#L107771)

  Найдите имя кодировки для данного псевдонима.

  **Результат:** NULL, если не найден, в противном случае исходное имя.

  **Форма вызова [`xmlGetEncodingAlias`](../../docs/core_catalog/bindings/document.lm2#L107771):**

  ```lm2
  document\xml\libxml2\xmlGetEncodingAlias(input_alias)
  ```

  <a id="worked-capi_9761a43d5524b898"></a>
  **Пример на LMX · `xmlGetEncodingAlias`**

  Сохраним адрес, возвращённый `xmlGetEncodingAlias`, и проверим его перед обращением к данным.

  ```lm2
  @document\xml\libxml2\XML_DEPRECATED_const_char: address := document\xml\libxml2\xmlGetEncodingAlias(alias)
  int: hasAddress := address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарела: эта function не является thread-safe.

  </details>

  **Реализация C:** [encoding.c:473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fencoding.c&lang=ru#line-473)

  Источник: [encoding.c:464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fencoding.c&lang=ru#line-464) · [encoding.h:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fencoding.h&lang=ru#line-287) · [Адаптер LMX: document.lm2:107764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-107764)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_9761a43d5524b898).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlGetUTF8Char`](../../docs/core_catalog/bindings/document.lm2#L108882)

  Прочитайте первый символ UTF8 из `utf`.

  **Результат:** значение char или -1 в случае ошибки и устанавливает *len в фактическое количество использованных byte (0 в случае ошибки)

  **Форма вызова [`xmlGetUTF8Char`](../../docs/core_catalog/bindings/document.lm2#L108882):**

  ```lm2
  document\xml\libxml2\xmlGetUTF8Char(input_utf input_len)
  ```

  **Реализация C:** [xmlstring.c:812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlstring.c&lang=ru#line-812)

  Источник: [xmlstring.c:801](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlstring.c&lang=ru#line-801) · [xmlstring.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlstring.h&lang=ru#line-108) · [Адаптер LMX: document.lm2:108871](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-108871)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_1c8fad6736efc1cc).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlInitCharEncodingHandlers`](../../docs/core_catalog/bindings/document.lm2#L116921)

  Интерфейсы для обработчиков кодирования.

  **Форма вызова [`xmlInitCharEncodingHandlers`](../../docs/core_catalog/bindings/document.lm2#L116921):**

  ```lm2
  document\xml\libxml2\xmlInitCharEncodingHandlers()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарел: псевдоним #xmlInitParser.

  </details>

  **Реализация C:** [encoding.c:813](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fencoding.c&lang=ru#line-813)

  Источник: [encoding.c:809](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fencoding.c&lang=ru#line-809) · [encoding.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fencoding.h&lang=ru#line-232) · [Адаптер LMX: document.lm2:116874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-116874)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_e212ace04a05b805).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlIsolat1ToUTF8`](../../docs/core_catalog/bindings/document.lm2#L110466)

  Возьмите блок латинских символов ISO 1 и попытайтесь преобразовать его в блок исходящих символов UTF-8 .

  **Результат:** количество записанных byte или код xmlCharEncError.

  **Форма вызова [`xmlIsolat1ToUTF8`](../../docs/core_catalog/bindings/document.lm2#L110466):**

  ```lm2
  document\xml\libxml2\xmlIsolat1ToUTF8(input_out input_outlen input_in input_inlen)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Значение `inlen` после возврата — это количество использованных byte.
  Значение `outlen` после возврата — это количество созданных byte.

  </details>

  **Реализация C:** [encoding.c:2375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fencoding.c&lang=ru#line-2375)

  Источник: [encoding.c:2361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fencoding.c&lang=ru#line-2361) · [encoding.h:332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fencoding.h&lang=ru#line-332) · [Адаптер LMX: document.lm2:110453](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-110453)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_c6ded24621516cbe).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlLookupCharEncodingHandler`](../../docs/core_catalog/bindings/document.lm2#L116648)

  Найдите или создайте обработчик, соответствующий кодировке. Следующие конвертеры просматриваются по порядку:

  **Результат:** XML_ERR_OK, XML_ERR_UNSUPPORTED_ENCODING  или другой error code xmlParserErrors.

  **Форма вызова [`xmlLookupCharEncodingHandler`](../../docs/core_catalog/bindings/document.lm2#L116648):**

  ```lm2
  document\xml\libxml2\xmlLookupCharEncodingHandler(input_enc input_out)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  - Встроенный обработчик (UTF-8, UTF-16, ISO-8859-1, ASCII)
  - User-зарегистрированный глобальный обработчик (устаревший)
  - iconv, если включено
  - ICU, если включено

  Обработчик должен быть закрыт с помощью #xmlCharEncCloseFunc.

  Если кодировка — обработчик UTF-8, a NULL, error code не будет возвращен.

  с: 2.13.0

  </details>

  **Реализация C:** [encoding.c:985](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fencoding.c&lang=ru#line-985)

  Источник: [encoding.c:963](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fencoding.c&lang=ru#line-963) · [encoding.h:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fencoding.h&lang=ru#line-245) · [Адаптер LMX: document.lm2:116639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-116639)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_7721ce9572e7041a).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNewCharEncodingHandler`](../../docs/core_catalog/bindings/document.lm2#L108817)

  Создайте и зарегистрируйте xmlCharEncodingHandler.

  **Результат:** созданный xmlCharEncodingHandler (или NULL в случае ошибки).

  **Форма вызова [`xmlNewCharEncodingHandler`](../../docs/core_catalog/bindings/document.lm2#L108817):**

  ```lm2
  document\xml\libxml2\xmlNewCharEncodingHandler(input_name input_input input_output)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарела: эта function изменяет глобальное состояние и не является thread-safe. См. альтернативу #xmlCtxtSetCharEncConvImpl.

  </details>

  **Реализация C:** [encoding.c:701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fencoding.c&lang=ru#line-701)

  Источник: [encoding.c:689](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fencoding.c&lang=ru#line-689) · [encoding.h:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fencoding.h&lang=ru#line-263) · [Адаптер LMX: document.lm2:108806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-108806)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_88fec74312352efe).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlOpenCharEncodingHandler`](../../docs/core_catalog/bindings/document.lm2#L108576)

  Найдите или создайте обработчик, соответствующий кодировке. Следующие конвертеры просматриваются по порядку:

  **Результат:** XML_ERR_OK, XML_ERR_UNSUPPORTED_ENCODING  или другой error code xmlParserErrors.

  **Форма вызова [`xmlOpenCharEncodingHandler`](../../docs/core_catalog/bindings/document.lm2#L108576):**

  ```lm2
  document\xml\libxml2\xmlOpenCharEncodingHandler(input_name input_output input_out)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  - Встроенный обработчик (UTF-8, UTF-16, ISO-8859-1, ASCII)
  - User-зарегистрированный глобальный обработчик (устаревший)
  - iconv, если включено
  - ICU, если включено

  Обработчик должен быть закрыт с помощью #xmlCharEncCloseFunc.

  Если кодировка — обработчик UTF-8, a NULL, error code не будет возвращен.

  с: 2.13.0

  </details>

  **Реализация C:** [encoding.c:1168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fencoding.c&lang=ru#line-1168)

  Источник: [encoding.c:1145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fencoding.c&lang=ru#line-1145) · [encoding.h:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fencoding.h&lang=ru#line-248) · [Адаптер LMX: document.lm2:108565](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-108565)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_0f194dafd062a650).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlRegisterCharEncodingHandler`](../../docs/core_catalog/bindings/document.lm2#L118323)

  Зарегистрируйте обработчик кодировки char.

  **Форма вызова [`xmlRegisterCharEncodingHandler`](../../docs/core_catalog/bindings/document.lm2#L118323):**

  ```lm2
  document\xml\libxml2\xmlRegisterCharEncodingHandler(input_handler)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарела: эта function изменяет глобальное состояние и не является thread-safe. См. альтернативу #xmlCtxtSetCharEncConvImpl.

  </details>

  **Реализация C:** [encoding.c:870](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fencoding.c&lang=ru#line-870)

  Источник: [encoding.c:861](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fencoding.c&lang=ru#line-861) · [encoding.h:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fencoding.h&lang=ru#line-243) · [Адаптер LMX: document.lm2:118317](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-118317)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_225bbcc8f281df57).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

### URI и представление текста

| Аргументы | Назначение и использование |
| --- | --- |
| `cur`, `elem` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `URI`, `base`, `uri`, `path`, `str`, `target`, `text`, `quotes` | URI/путь и базовый URI для разрешения ссылки либо текст для представления с кавычками. Pbuf/psize получают сформированную строку и её размер. |

- [`document\xml\text_append`](../../docs/core_catalog/bindings/document.lm2#L107156)

  Добавить фрагмент текста в конец списка

  **Форма вызова [`apr_text_append`](../../docs/core_catalog/bindings/document.lm2#L107156):**

  ```lm2
  document\xml\apr_util\text_append(input_p input_hdr input_text)
  ```

  **Реализация C:** [apr_xml.c:572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fxml%2Fapr_xml.c&lang=ru#line-572)

  Источник: [apr_xml.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_xml.h&lang=ru#line-71) · [Адаптер LMX: document.lm2:107147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-107147) · [apr_xml.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_xml.h&lang=ru#line-77) · [Адаптер LMX: document.lm2:107147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-107147)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_19c7d87691b5cabe).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`document\xml\xml_insert_uri`](../../docs/core_catalog/bindings/document.lm2#L107126)

  верните index URI (существующий) или вставьте его и верните новый index

  **Результат:** int index uri

  **Форма вызова [`apr_xml_insert_uri`](../../docs/core_catalog/bindings/document.lm2#L107126):**

  ```lm2
  document\xml\apr_util\xml_insert_uri(input_uri_array input_uri)
  ```

  **Реализация C:** [apr_xml.c:991](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fxml%2Fapr_xml.c&lang=ru#line-991)

  Источник: [apr_xml.h:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_xml.h&lang=ru#line-329) · [Адаптер LMX: document.lm2:107117](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-107117) · [apr_xml.h:335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_xml.h&lang=ru#line-335) · [Адаптер LMX: document.lm2:107117](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-107117)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_6d7106be78076d98).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: XML](https://ru.wikipedia.org/wiki/XML) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`document\xml\xml_quote_elem`](../../docs/core_catalog/bindings/document.lm2#L107184)

  Цитировать элемент XML

  **Форма вызова [`apr_xml_quote_elem`](../../docs/core_catalog/bindings/document.lm2#L107184):**

  ```lm2
  document\xml\apr_util\xml_quote_elem(input_p input_elem)
  ```

  **Реализация C:** [apr_xml.c:925](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fxml%2Fapr_xml.c&lang=ru#line-925)

  Источник: [apr_xml.h:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_xml.h&lang=ru#line-320) · [Адаптер LMX: document.lm2:107177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-107177) · [apr_xml.h:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_xml.h&lang=ru#line-325) · [Адаптер LMX: document.lm2:107177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-107177)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_c30dc69229a2cc40).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: XML](https://ru.wikipedia.org/wiki/XML) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`document\xml\xml_quote_string`](../../docs/core_catalog/bindings/document.lm2#L107142)

  цитата string XML. Замените '\<', '\>', and '\&' на '\<', '\>',  и '\&'.

  **Результат:** string в кавычках

  **Форма вызова [`apr_xml_quote_string`](../../docs/core_catalog/bindings/document.lm2#L107142):**

  ```lm2
  document\xml\apr_util\xml_quote_string(input_p input_s input_quotes)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Если string не содержит специальных символов, она не дублируется в пул и возвращается исходная string.

  </details>

  **Реализация C:** [apr_xml.c:606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fxml%2Fapr_xml.c&lang=ru#line-606)

  Источник: [apr_xml.h:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_xml.h&lang=ru#line-307) · [Адаптер LMX: document.lm2:107131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-107131) · [apr_xml.h:317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_xml.h&lang=ru#line-317) · [Адаптер LMX: document.lm2:107131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-107131)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_029c5d43f01e7863).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML](https://ru.wikipedia.org/wiki/XML) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`document\xml\xml_to_text`](../../docs/core_catalog/bindings/document.lm2#L107222)

  Преобразует дерево элементов XML в плоский текст.

  **Форма вызова [`apr_xml_to_text`](../../docs/core_catalog/bindings/document.lm2#L107222):**

  ```lm2
  document\xml\apr_util\xml_to_text(input_p input_elem input_style input_namespaces input_ns_map input_pbuf input_psize)
  ```

  **Реализация C:** [apr_xml.c:959](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fxml%2Fapr_xml.c&lang=ru#line-959)

  Источник: [apr_xml.h:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_xml.h&lang=ru#line-269) · [Адаптер LMX: document.lm2:107203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-107203) · [apr_xml.h:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_xml.h&lang=ru#line-286) · [Адаптер LMX: document.lm2:107203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-107203)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_0c835d7d0cd1f2cf).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML](https://ru.wikipedia.org/wiki/XML) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`document\xml\xmlBuildRelativeURI`](../../docs/core_catalog/bindings/document.lm2#L117498)

  См. #xmlBuildRelativeURISafe.

  **Результат:** новая string URI (которая должна быть освобождена вызывающей стороной) или NULL в случае ошибки.

  **Форма вызова [`xmlBuildRelativeURI`](../../docs/core_catalog/bindings/document.lm2#L117498):**

  ```lm2
  document\xml\libxml2\xmlBuildRelativeURI(input_URI input_base)
  ```

  **Реализация C:** [uri.c:2720](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Furi.c&lang=ru#line-2720)

  Источник: [uri.c:2711](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Furi.c&lang=ru#line-2711) · [uri.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Furi.h&lang=ru#line-66) · [Адаптер LMX: document.lm2:117489](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-117489)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_72ab821f655ecfad).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: URI](https://ru.wikipedia.org/wiki/URI) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlBuildRelativeURISafe`](../../docs/core_catalog/bindings/document.lm2#L110007)

  Выражает URI ссылки относительно основания. Некоторые примеры этой операции включают в себя:

  **Результат:** 0 в случае успеха, -1, если memory allocation не удалось, или error code, если URI или база недействительны.

  **Форма вызова [`xmlBuildRelativeURISafe`](../../docs/core_catalog/bindings/document.lm2#L110007):**

  ```lm2
  document\xml\libxml2\xmlBuildRelativeURISafe(input_URI input_base input_out)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  base = "http://site1.com/docs/book1.html"
  URI input URI вернул http://site1.com/docs/pic1.gif pic1.gif http://site2.com/docs/pic1.gif   http://site2.com/docs/pic1.gif

  base = "docs/book1.html"
  URI input URI вернул docs/pic1.gif pic1.gif docs/img/pic1.gif img/pic1.gif img/pic1.gif ../img/pic1.gif http://site1.com/docs/pic1.gif   http://site1.com/docs/pic1.gif

  с: 2.13.0

  </details>

  **Реализация C:** [uri.c:2491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Furi.c&lang=ru#line-2491)

  Источник: [uri.c:2466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Furi.c&lang=ru#line-2466) · [uri.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Furi.h&lang=ru#line-62) · [Адаптер LMX: document.lm2:109996](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-109996)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_016952d38ed81dfa).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: URI](https://ru.wikipedia.org/wiki/URI) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlBuildURI`](../../docs/core_catalog/bindings/document.lm2#L117507)

  Вычисляет окончательный URI ссылки, проверяя корректность данного URI и создавая окончательный URI с использованием базы URI. Это обрабатывается в соответствии с разделом 5.2 документа RFC 2396.

  **Результат:** новая string URI (которая должна быть освобождена вызывающей стороной) или NULL в случае ошибки.

  **Форма вызова [`xmlBuildURI`](../../docs/core_catalog/bindings/document.lm2#L117507):**

  ```lm2
  document\xml\libxml2\xmlBuildURI(input_URI input_base)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  5.2. Разрешение относительных ссылок на абсолютную форму

  </details>

  **Реализация C:** [uri.c:2336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Furi.c&lang=ru#line-2336)

  Источник: [uri.c:2322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Furi.c&lang=ru#line-2322) · [uri.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Furi.h&lang=ru#line-59) · [Адаптер LMX: document.lm2:117489](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-117489)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_12c77ceb64ec9e5d).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: URI](https://ru.wikipedia.org/wiki/URI) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlBuildURISafe`](../../docs/core_catalog/bindings/document.lm2#L110017)

  Вычисляет окончательный URI ссылки, проверяя корректность данного URI и создавая окончательный URI с использованием базы URI. Это обрабатывается в соответствии с разделом 5.2 документа RFC 2396.

  **Результат:** 0 в случае успеха, -1, если memory allocation не удалось, или error code, если URI или база недействительны.

  **Форма вызова [`xmlBuildURISafe`](../../docs/core_catalog/bindings/document.lm2#L110017):**

  ```lm2
  document\xml\libxml2\xmlBuildURISafe(input_URI input_base input_out)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  5.2. Разрешение относительных ссылок на абсолютную форму

  с: 2.13.0

  </details>

  **Реализация C:** [uri.c:1972](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Furi.c&lang=ru#line-1972)

  Источник: [uri.c:1955](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Furi.c&lang=ru#line-1955) · [uri.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Furi.h&lang=ru#line-55) · [Адаптер LMX: document.lm2:109996](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-109996)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_6c5a614fdf0418b2).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: URI](https://ru.wikipedia.org/wiki/URI) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCanonicPath`](../../docs/core_catalog/bindings/document.lm2#L117663)

  Готовит путь.

  **Результат:** сбежавший путь.

  **Форма вызова [`xmlCanonicPath`](../../docs/core_catalog/bindings/document.lm2#L117663):**

  ```lm2
  document\xml\libxml2\xmlCanonicPath(input_path)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если путь содержит подстроку "://", он считается устаревшим расширенным IRI. Символы, которые не разрешены в URI, экранируются.

  В противном случае путь считается путем файловой системы, который копируется без изменений.

  Вызывающая сторона отвечает за освобождение memory, занятой возвращаемой string. Если недостаточно доступной memory или argument равен NULL, function возвращает NULL.

  </details>

  **Реализация C:** [uri.c:2746](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Furi.c&lang=ru#line-2746)

  Источник: [uri.c:2728](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Furi.c&lang=ru#line-2728) · [uri.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Furi.h&lang=ru#line-98) · [Адаптер LMX: document.lm2:117656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-117656)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_0231e9645092f7a4).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCharStrdup`](../../docs/core_catalog/bindings/document.lm2#L107782)

  strdup для char на xmlChar

  **Результат:** новый xmlChar * или NULL

  **Форма вызова [`xmlCharStrdup`](../../docs/core_catalog/bindings/document.lm2#L107782):**

  ```lm2
  document\xml\libxml2\xmlCharStrdup(input_cur)
  ```

  <a id="worked-capi_6308e3c5fe1dee6c"></a>
  **Пример на LMX · `xmlCharStrdup`**

  Сохраним адрес, возвращённый `xmlCharStrdup`, и проверим его перед обращением к данным.

  ```lm2
  @document\xml\libxml2\xmlChar: address := document\xml\libxml2\xmlCharStrdup(cur)
  int: hasAddress := address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация C:** [xmlstring.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlstring.c&lang=ru#line-115)

  Источник: [xmlstring.c:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlstring.c&lang=ru#line-107) · [xmlstring.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlstring.h&lang=ru#line-48) · [Адаптер LMX: document.lm2:107775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-107775)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_6308e3c5fe1dee6c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCharStrndup`](../../docs/core_catalog/bindings/document.lm2#L108438)

  строка для char на xmlChar

  **Результат:** новый xmlChar * или NULL

  **Форма вызова [`xmlCharStrndup`](../../docs/core_catalog/bindings/document.lm2#L108438):**

  ```lm2
  document\xml\libxml2\xmlCharStrndup(input_cur input_len)
  ```

  **Реализация C:** [xmlstring.c:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlstring.c&lang=ru#line-89)

  Источник: [xmlstring.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlstring.c&lang=ru#line-80) · [xmlstring.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlstring.h&lang=ru#line-45) · [Адаптер LMX: document.lm2:108429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-108429)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_f6326a010e1d69ee).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCreateURI`](../../docs/core_catalog/bindings/document.lm2#L117122)

  Просто создает пустой xmlURI.

  **Результат:** новая structure или NULL в случае ошибки

  **Форма вызова [`xmlCreateURI`](../../docs/core_catalog/bindings/document.lm2#L117122):**

  ```lm2
  document\xml\libxml2\xmlCreateURI()
  ```

  **Реализация C:** [uri.c:1058](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Furi.c&lang=ru#line-1058)

  Источник: [uri.c:1052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Furi.c&lang=ru#line-1052) · [uri.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Furi.h&lang=ru#line-53) · [Адаптер LMX: document.lm2:117115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-117115)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_0842d5ce2fd8a4b5).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: URI](https://ru.wikipedia.org/wiki/URI) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlFreeURI`](../../docs/core_catalog/bindings/document.lm2#L120325)

  Освободите структуру xmlURI.

  **Форма вызова [`xmlFreeURI`](../../docs/core_catalog/bindings/document.lm2#L120325):**

  ```lm2
  document\xml\libxml2\xmlFreeURI(input_uri)
  ```

  **Реализация C:** [uri.c:1412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Furi.c&lang=ru#line-1412)

  Источник: [uri.c:1406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Furi.c&lang=ru#line-1406) · [uri.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Furi.h&lang=ru#line-96) · [Адаптер LMX: document.lm2:120320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-120320)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_4f3525e4a6a0580f).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: URI](https://ru.wikipedia.org/wiki/URI) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNormalizeURIPath`](../../docs/core_catalog/bindings/document.lm2#L117448)

  Применяет шаги нормализации 5 к string пути, то есть RFC 2396 Section 5.2, шаги от 6.c до 6.g.

  **Результат:** 0 или error code

  **Форма вызова [`xmlNormalizeURIPath`](../../docs/core_catalog/bindings/document.lm2#L117448):**

  ```lm2
  document\xml\libxml2\xmlNormalizeURIPath(input_path)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Нормализация происходит непосредственно в string, новое выделение не выполняется.

  </details>

  **Реализация C:** [uri.c:1555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Furi.c&lang=ru#line-1555)

  Источник: [uri.c:1545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Furi.c&lang=ru#line-1545) · [uri.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Furi.h&lang=ru#line-92) · [Адаптер LMX: document.lm2:117441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-117441)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_592642c3c720b5cc).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: URI](https://ru.wikipedia.org/wiki/URI) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlPathToURI`](../../docs/core_catalog/bindings/document.lm2#L117672)

  Создает URI, выражающий существующий путь.

  **Результат:** новый URI или дубликат parameter пути, если построение не удалось. Вызывающая сторона отвечает за освобождение memory, занятой возвращаемой string. Если недостаточно доступной memory или argument равен NULL, function возвращает NULL.

  **Форма вызова [`xmlPathToURI`](../../docs/core_catalog/bindings/document.lm2#L117672):**

  ```lm2
  document\xml\libxml2\xmlPathToURI(input_path)
  ```

  **Реализация C:** [uri.c:2780](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Furi.c&lang=ru#line-2780)

  Источник: [uri.c:2770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Furi.c&lang=ru#line-2770) · [uri.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Furi.h&lang=ru#line-100) · [Адаптер LMX: document.lm2:117656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-117656)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_ea9167fab546dc19).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: URI](https://ru.wikipedia.org/wiki/URI) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlPrintURI`](../../docs/core_catalog/bindings/document.lm2#L109226)

  Печатает URI в stream `stream`.

  **Форма вызова [`xmlPrintURI`](../../docs/core_catalog/bindings/document.lm2#L109226):**

  ```lm2
  document\xml\libxml2\xmlPrintURI(input_stream input_uri)
  ```

  **Реализация C:** [uri.c:1367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Furi.c&lang=ru#line-1367)

  Источник: [uri.c:1360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Furi.c&lang=ru#line-1360) · [uri.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Furi.h&lang=ru#line-82) · [Адаптер LMX: document.lm2:109219](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-109219)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_b33e88d009e323fc).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: URI](https://ru.wikipedia.org/wiki/URI) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlURIEscape`](../../docs/core_catalog/bindings/document.lm2#L117812)

  Экранирование подпрограммы, проверка достоверности не выполняется! Он попытается избежать символов, требующих этого, но это основано на эвристике, и в этом невозможно быть уверенным.

  **Результат:** копия string, но экранированная

  **Форма вызова [`xmlURIEscape`](../../docs/core_catalog/bindings/document.lm2#L117812):**

  ```lm2
  document\xml\libxml2\xmlURIEscape(input_str)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  25 Май 2001 Использует #xmlParseURI и #xmlURIEscapeStr для правильной попытки выхода в соответствии с RFC2396.
  - Карл Дуглас

  </details>

  **Реализация C:** [uri.c:1713](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Furi.c&lang=ru#line-1713)

  Источник: [uri.c:1700](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Furi.c&lang=ru#line-1700) · [uri.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Furi.h&lang=ru#line-94) · [Адаптер LMX: document.lm2:117804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-117804)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_7d42dae1074369c5).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: URI](https://ru.wikipedia.org/wiki/URI) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlURIEscapeStr`](../../docs/core_catalog/bindings/document.lm2#L117789)

  Эта процедура преобразует string в шестнадцатеричный формат, игнорируя незарезервированные символы a-z, A-Z, 0-9, "-._~", , несколько дополнительных разделителей "!*'()", ген-разделитель "@" (почему?) и символы в списке исключений.

  **Результат:** новая экранированная string или NULL в случае ошибки.

  **Форма вызова [`xmlURIEscapeStr`](../../docs/core_catalog/bindings/document.lm2#L117789):**

  ```lm2
  document\xml\libxml2\xmlURIEscapeStr(input_str input_list)
  ```

  **Реализация C:** [uri.c:1637](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Furi.c&lang=ru#line-1637)

  Источник: [uri.c:1627](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Furi.c&lang=ru#line-1627) · [uri.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Furi.h&lang=ru#line-85) · [Адаптер LMX: document.lm2:117779](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-117779)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_cb2c6f4fcae52494).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: URI](https://ru.wikipedia.org/wiki/URI) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlURIUnescapeString`](../../docs/core_catalog/bindings/document.lm2#L108560)

  Процедура отмены экранирования, но не проверяет, является ли string URI. Выходные данные представляют собой прямой unsigned перевод значений %char XX (без кодирования). Обратите внимание, что длина результата может быть только меньше или того же размера, что и входная string.

  **Результат:** копия string, но не экранированная, вернет NULL только в случае ошибки

  **Форма вызова [`xmlURIUnescapeString`](../../docs/core_catalog/bindings/document.lm2#L108560):**

  ```lm2
  document\xml\libxml2\xmlURIUnescapeString(input_str input_len input_target)
  ```

  **Реализация C:** [uri.c:1580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Furi.c&lang=ru#line-1580)

  Источник: [uri.c:1567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Furi.c&lang=ru#line-1567) · [uri.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Furi.h&lang=ru#line-88) · [Адаптер LMX: document.lm2:108547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-108547)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_c5137affe8ae9254).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: URI](https://ru.wikipedia.org/wiki/URI) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

[Все группы операторов](../operators.ru.md) · [Документы XML](document-xml.ru.md)
