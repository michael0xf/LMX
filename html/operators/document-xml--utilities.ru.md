# Память, ошибки и параметры

Память, ошибки и параметры — библиотека libxml2.

[Все группы операторов](../operators.ru.md) · [Документы XML](document-xml.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\xml`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| libxml2 | [Справка](../../docs/core_catalog/bindings/scientific_formats_libxml2.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L107329) | Разбор, создание и изменение XML, поиск XPath и проверка документов. |

<a id="purpose-utilities"></a>
## Память, ошибки и параметры

Словари интернируют имена, хеш-таблицы связывают ключи с данными, а обработчики ошибок передают диагностику. Объекты освобождаются тем API, которое их создало.

### Интернированные имена

| Аргументы | Назначение и использование |
| --- | --- |
| `dict`, `name`, `len`, `sub`, `prefix`, `str`, `limit` | Словарь интернированных строк, имя с длиной и необязательным префиксом. Sub задаёт родительский словарь для нового дочернего, limit ограничивает занимаемую память. |

- [`document\xml\xmlDictCleanup`](../../docs/core_catalog/bindings/document.lm2#L116915)

  function очистки

  **Форма вызова [`xmlDictCleanup`](../../docs/core_catalog/bindings/document.lm2#L116915):**

  ```lm2
  document\xml\libxml2\xmlDictCleanup()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарела: эта function не используется. Вызовите #xmlCleanupParser, чтобы освободить глобальное состояние, но увидите там предупреждения. #xmlCleanupParser следует вызывать только один раз при выходе из программы. В большинстве случаев у вас вообще нет function очистки вызовов.

  </details>

  **Реализация C:** [dict.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fdict.c&lang=ru#line-109)

  Источник: [dict.c:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fdict.c&lang=ru#line-102) · [dict.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fdict.h&lang=ru#line-75) · [Адаптер LMX: document.lm2:116874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-116874)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_77bac484c83577c8).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlDictCreate`](../../docs/core_catalog/bindings/document.lm2#L117081)

  Конструктор и деструктор.

  **Результат:** вновь созданный словарь или NULL, если произошла ошибка.

  **Форма вызова [`xmlDictCreate`](../../docs/core_catalog/bindings/document.lm2#L117081):**

  ```lm2
  document\xml\libxml2\xmlDictCreate()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Создать новый словарь

  </details>

  **Реализация C:** [dict.c:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fdict.c&lang=ru#line-264)

  Источник: [dict.c:258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fdict.c&lang=ru#line-258) · [dict.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fdict.h&lang=ru#line-37) · [Адаптер LMX: document.lm2:117074](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-117074)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_4c74524d1eb921fd).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlDictCreateSub`](../../docs/core_catalog/bindings/document.lm2#L118395)

  Создайте новый словарь, наследующий string из словаря read-only `sub`. При поиске string сначала ищутся в новом словаре, затем в `sub`, а если не найдены, то создаются в новом словаре.

  **Результат:** вновь созданный словарь или NULL, если произошла ошибка.

  **Форма вызова [`xmlDictCreateSub`](../../docs/core_catalog/bindings/document.lm2#L118395):**

  ```lm2
  document\xml\libxml2\xmlDictCreateSub(input_sub)
  ```

  **Реализация C:** [dict.c:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fdict.c&lang=ru#line-297)

  Источник: [dict.c:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fdict.c&lang=ru#line-287) · [dict.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fdict.h&lang=ru#line-48) · [Адаптер LMX: document.lm2:118387](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-118387)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_0ada64be3e683c12).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlDictExists`](../../docs/core_catalog/bindings/document.lm2#L111416)

  Проверьте, существует ли string в словаре.

  **Результат:** внутренняя копия имени или NULL, если не найдена.

  **Форма вызова [`xmlDictExists`](../../docs/core_catalog/bindings/document.lm2#L111416):**

  ```lm2
  document\xml\libxml2\xmlDictExists(input_dict input_name input_len)
  ```

  **Реализация C:** [dict.c:869](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fdict.c&lang=ru#line-869)

  Источник: [dict.c:860](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fdict.c&lang=ru#line-860) · [dict.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fdict.h&lang=ru#line-62) · [Адаптер LMX: document.lm2:111405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-111405)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_4344b38b29bf944a).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlDictFree`](../../docs/core_catalog/bindings/document.lm2#L118383)

  Освободите хэш `dict` и его содержимое. Пользовательские данные освобождаются с помощью `f`, если они предусмотрены.

  **Форма вызова [`xmlDictFree`](../../docs/core_catalog/bindings/document.lm2#L118383):**

  ```lm2
  document\xml\libxml2\xmlDictFree(input_dict)
  ```

  **Реализация C:** [dict.c:330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fdict.c&lang=ru#line-330)

  Источник: [dict.c:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fdict.c&lang=ru#line-323) · [dict.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fdict.h&lang=ru#line-52) · [Адаптер LMX: document.lm2:118378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-118378)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_8eacc44a6dd3ce9d).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlDictGetUsage`](../../docs/core_catalog/bindings/document.lm2#L118374)

  Узнайте, сколько memory использует словарь для string. Добавлено в 2.9.0.

  **Результат:** количество выделенных string

  **Форма вызова [`xmlDictGetUsage`](../../docs/core_catalog/bindings/document.lm2#L118374):**

  ```lm2
  document\xml\libxml2\xmlDictGetUsage(input_dict)
  ```

  **Реализация C:** [dict.c:430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fdict.c&lang=ru#line-430)

  Источник: [dict.c:422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fdict.c&lang=ru#line-422) · [dict.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fdict.h&lang=ru#line-46) · [Адаптер LMX: document.lm2:118367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-118367)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_7808f043e1e507e9).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlDictLookup`](../../docs/core_catalog/bindings/document.lm2#L111425)

  Поиск записи в словаре.

  **Результат:** внутренняя копия string или NULL, если memory allocation не удалось.

  **Форма вызова [`xmlDictLookup`](../../docs/core_catalog/bindings/document.lm2#L111425):**

  ```lm2
  document\xml\libxml2\xmlDictLookup(input_dict input_name input_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Найдите string и добавьте ее в словарь, если она не найдена.

  </details>

  **Реализация C:** [dict.c:825](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fdict.c&lang=ru#line-825)

  Источник: [dict.c:815](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fdict.c&lang=ru#line-815) · [dict.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fdict.h&lang=ru#line-54) · [Адаптер LMX: document.lm2:111405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-111405)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_51bea1f72a3034e7).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlDictOwns`](../../docs/core_catalog/bindings/document.lm2#L111400)

  проверить, принадлежит ли string словарю

  **Результат:** 1, если истинно, 0, если ложно, и -1 в случае ошибки, -1 в случае ошибки.

  **Форма вызова [`xmlDictOwns`](../../docs/core_catalog/bindings/document.lm2#L111400):**

  ```lm2
  document\xml\libxml2\xmlDictOwns(input_dict input_str)
  ```

  **Реализация C:** [dict.c:371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fdict.c&lang=ru#line-371)

  Источник: [dict.c:362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fdict.c&lang=ru#line-362) · [dict.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fdict.h&lang=ru#line-70) · [Адаптер LMX: document.lm2:111391](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-111391)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_d9876cd827ac023c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlDictQLookup`](../../docs/core_catalog/bindings/document.lm2#L111441)

  Найдите QName `prefix:name` и добавьте его в словарь, если оно не найдено.

  **Результат:** внутренняя копия string или NULL, если memory allocation не удалось.

  **Форма вызова [`xmlDictQLookup`](../../docs/core_catalog/bindings/document.lm2#L111441):**

  ```lm2
  document\xml\libxml2\xmlDictQLookup(input_dict input_prefix input_name)
  ```

  **Реализация C:** [dict.c:889](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fdict.c&lang=ru#line-889)

  Источник: [dict.c:878](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fdict.c&lang=ru#line-878) · [dict.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fdict.h&lang=ru#line-66) · [Адаптер LMX: document.lm2:111430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-111430)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_21f12af44723fda1).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlDictReference`](../../docs/core_catalog/bindings/document.lm2#L118356)

  Увеличить счетчик ссылок словаря.

  **Результат:** 0 в случае успеха и -1 в случае ошибки.

  **Форма вызова [`xmlDictReference`](../../docs/core_catalog/bindings/document.lm2#L118356):**

  ```lm2
  document\xml\libxml2\xmlDictReference(input_dict)
  ```

  **Реализация C:** [dict.c:315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fdict.c&lang=ru#line-315)

  Источник: [dict.c:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fdict.c&lang=ru#line-308) · [dict.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fdict.h&lang=ru#line-50) · [Адаптер LMX: document.lm2:118349](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-118349)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_ca831124f85d1bcd).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlDictSetLimit`](../../docs/core_catalog/bindings/document.lm2#L111455)

  Установить ограничение размера словаря. Добавлено в 2.9.0.

  **Результат:** предыдущий предел словаря или 0

  **Форма вызова [`xmlDictSetLimit`](../../docs/core_catalog/bindings/document.lm2#L111455):**

  ```lm2
  document\xml\libxml2\xmlDictSetLimit(input_dict input_limit)
  ```

  **Реализация C:** [dict.c:412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fdict.c&lang=ru#line-412)

  Источник: [dict.c:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fdict.c&lang=ru#line-403) · [dict.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fdict.h&lang=ru#line-43) · [Адаптер LMX: document.lm2:111446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-111446)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_e5d8f7577d5b56b9).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlDictSize`](../../docs/core_catalog/bindings/document.lm2#L118363)

  Запросите количество элементов, установленных в хеше `dict`.

  **Результат:** количество элементов в словаре или -1 в случае ошибки

  **Форма вызова [`xmlDictSize`](../../docs/core_catalog/bindings/document.lm2#L118363):**

  ```lm2
  document\xml\libxml2\xmlDictSize(input_dict)
  ```

  <a id="worked-capi_dcda9fdfbccfeb9c"></a>
  **Пример на LMX · `xmlDictSize`**

  Сравним результат `xmlDictSize` с порогом 16, включая саму границу.

  ```lm2
  int: measured := document\xml\libxml2\xmlDictSize(dict)
  int: atLeast16 := measured >= 16
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  **Реализация C:** [dict.c:395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fdict.c&lang=ru#line-395)

  Источник: [dict.c:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fdict.c&lang=ru#line-387) · [dict.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fdict.h&lang=ru#line-73) · [Адаптер LMX: document.lm2:118349](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-118349)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_dcda9fdfbccfeb9c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

### Хеш-таблицы

| Аргументы | Назначение и использование |
| --- | --- |
| `hash`, `name`, `name2`, `userdata`, `name3`, `dealloc`, `data`, `scan` | Хеш-таблица с составным ключом из одного–трёх имён и значением. Scan/dealloc/copy задают обход, освобождение и копирование значений. |

- [`document\xml\xmlHashAdd`](../../docs/core_catalog/bindings/document.lm2#L112471)

  Добавьте новую запись в hash table.

  **Результат:** 1 в случае успеха, 0, если запись существует, и -1 в случае ошибки.

  **Форма вызова [`xmlHashAdd`](../../docs/core_catalog/bindings/document.lm2#L112471):**

  ```lm2
  document\xml\libxml2\xmlHashAdd(input_hash input_name input_userdata)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Добавьте запись hash table. Если запись с этим ключом уже существует, payload не будут обновлены и будет возвращен 0. Это return value нельзя отличить от ошибок нехватки memory, поэтому эту function следует использовать с осторожностью.

  с: 2.13.0

  </details>

  **Реализация C:** [hash.c:610](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=ru#line-610)

  Источник: [hash.c:596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=ru#line-596) · [hash.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fhash.h&lang=ru#line-106) · [Адаптер LMX: document.lm2:112460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-112460)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_e98aeac219b9fa05).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlHashAdd2`](../../docs/core_catalog/bindings/document.lm2#L112550)

  Добавьте запись hash table с двумя string в качестве ключа.

  **Результат:** 1 в случае успеха, 0, если запись существует, и -1 в случае ошибки.

  **Форма вызова [`xmlHashAdd2`](../../docs/core_catalog/bindings/document.lm2#L112550):**

  ```lm2
  document\xml\libxml2\xmlHashAdd2(input_hash input_name input_name2 input_userdata)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  См. #xmlHashAdd.

  с: 2.13.0

  </details>

  **Реализация C:** [hash.c:628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=ru#line-628)

  Источник: [hash.c:614](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=ru#line-614) · [hash.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fhash.h&lang=ru#line-123) · [Адаптер LMX: document.lm2:112537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-112537)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_e4a686026d4b57ed).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlHashAdd3`](../../docs/core_catalog/bindings/document.lm2#L112746)

  Добавьте запись hash table с тремя string в качестве ключа.

  **Результат:** 1 в случае успеха, 0, если запись существует, и -1 в случае ошибки.

  **Форма вызова [`xmlHashAdd3`](../../docs/core_catalog/bindings/document.lm2#L112746):**

  ```lm2
  document\xml\libxml2\xmlHashAdd3(input_hash input_name input_name2 input_name3 input_userdata)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  См. #xmlHashAdd.

  с: 2.13.0

  </details>

  **Реализация C:** [hash.c:648](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=ru#line-648)

  Источник: [hash.c:633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=ru#line-633) · [hash.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fhash.h&lang=ru#line-139) · [Адаптер LMX: document.lm2:112731](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-112731)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_172df206d7790fe2).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlHashAddEntry`](../../docs/core_catalog/bindings/document.lm2#L112482)

  Добавьте запись hash table. Если запись с этим ключом уже существует, payload не будут обновлены и будет возвращен -1. Это return value нельзя отличить от ошибок нехватки memory, поэтому эту function следует использовать с осторожностью.

  **Результат:** 0 в случае успеха и -1 в случае ошибки.

  **Форма вызова [`xmlHashAddEntry`](../../docs/core_catalog/bindings/document.lm2#L112482):**

  ```lm2
  document\xml\libxml2\xmlHashAddEntry(input_hash input_name input_userdata)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Эта function не позволяет отличить ошибки malloc от существующих записей. Вместо этого используйте #xmlHashAdd.

  </details>

  **Реализация C:** [hash.c:669](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=ru#line-669)

  Источник: [hash.c:654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=ru#line-654) · [hash.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fhash.h&lang=ru#line-114) · [Адаптер LMX: document.lm2:112460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-112460)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_574834059f679550).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlHashAddEntry2`](../../docs/core_catalog/bindings/document.lm2#L112560)

  Добавьте запись hash table с двумя string в качестве ключа.

  **Результат:** 0 в случае успеха и -1 в случае ошибки.

  **Форма вызова [`xmlHashAddEntry2`](../../docs/core_catalog/bindings/document.lm2#L112560):**

  ```lm2
  document\xml\libxml2\xmlHashAddEntry2(input_hash input_name input_name2 input_userdata)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  См. #xmlHashAddEntry.

  </details>

  **Реализация C:** [hash.c:692](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=ru#line-692)

  Источник: [hash.c:680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=ru#line-680) · [hash.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fhash.h&lang=ru#line-128) · [Адаптер LMX: document.lm2:112537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-112537)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_5df800638bc2afc4).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlHashAddEntry3`](../../docs/core_catalog/bindings/document.lm2#L112757)

  Добавьте запись hash table с тремя string в качестве ключа.

  **Результат:** 0 в случае успеха и -1 в случае ошибки.

  **Форма вызова [`xmlHashAddEntry3`](../../docs/core_catalog/bindings/document.lm2#L112757):**

  ```lm2
  document\xml\libxml2\xmlHashAddEntry3(input_hash input_name input_name2 input_name3 input_userdata)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  См. #xmlHashAddEntry.

  </details>

  **Реализация C:** [hash.c:717](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=ru#line-717)

  Источник: [hash.c:704](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=ru#line-704) · [hash.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fhash.h&lang=ru#line-145) · [Адаптер LMX: document.lm2:112731](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-112731)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_341c4269c8e5b101).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlHashCopy`](../../docs/core_catalog/bindings/document.lm2#L112804)

  **Результат:** новую таблицу или NULL, если memory allocation не удалось.

  **Форма вызова [`xmlHashCopy`](../../docs/core_catalog/bindings/document.lm2#L112804):**

  ```lm2
  document\xml\libxml2\xmlHashCopy(input_hash input_copy)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарело: утечка memory в случае ошибки.

  Скопируйте hash table, используя `copy` для копирования payload.

  </details>

  **Реализация C:** [hash.c:1161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=ru#line-1161)

  Источник: [hash.c:1150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=ru#line-1150) · [hash.h:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fhash.h&lang=ru#line-219) · [Адаптер LMX: document.lm2:112796](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-112796)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_f1e05033c9bfb69f).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlHashCopySafe`](../../docs/core_catalog/bindings/document.lm2#L112821)

  Помощники.

  **Результат:** новую таблицу или NULL, если memory allocation не удалось.

  **Форма вызова [`xmlHashCopySafe`](../../docs/core_catalog/bindings/document.lm2#L112821):**

  ```lm2
  document\xml\libxml2\xmlHashCopySafe(input_hash input_copy input_dealloc)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  с: 2.13.0

  </details>

  **Реализация C:** [hash.c:1110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=ru#line-1110)

  Источник: [hash.c:1098](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=ru#line-1098) · [hash.h:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fhash.h&lang=ru#line-211) · [Адаптер LMX: document.lm2:112809](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-112809)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_771a8c8a7c48a0f2).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlHashCreate`](../../docs/core_catalog/bindings/document.lm2#L108066)

  Конструктор и деструктор.

  **Результат:** вновь созданный object или NULL, если memory allocation не удалось.

  **Форма вызова [`xmlHashCreate`](../../docs/core_catalog/bindings/document.lm2#L108066):**

  ```lm2
  document\xml\libxml2\xmlHashCreate(input_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Создайте новую hash table. Установите размер равным нулю, если количество записей невозможно оценить.

  </details>

  **Реализация C:** [hash.c:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=ru#line-158)

  Источник: [hash.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=ru#line-150) · [hash.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fhash.h&lang=ru#line-91) · [Адаптер LMX: document.lm2:108059](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-108059)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_71fbdccae17b3fd1).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlHashCreateDict`](../../docs/core_catalog/bindings/document.lm2#L108977)

  Создайте новую hash table, поддерживаемую словарем. Это может значительно сократить использование ресурсов, если большинство ключей, передаваемых function API, происходят из этого словаря.

  **Результат:** вновь созданный object или NULL, если memory allocation не удалось.

  **Форма вызова [`xmlHashCreateDict`](../../docs/core_catalog/bindings/document.lm2#L108977):**

  ```lm2
  document\xml\libxml2\xmlHashCreateDict(input_size input_dict)
  ```

  **Реализация C:** [hash.c:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=ru#line-205)

  Источник: [hash.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=ru#line-195) · [hash.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fhash.h&lang=ru#line-97) · [Адаптер LMX: document.lm2:108967](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-108967)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_92d7f3499865ad62).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlHashDefaultDeallocator`](../../docs/core_catalog/bindings/document.lm2#L109385)

  **Форма вызова [`xmlHashDefaultDeallocator`](../../docs/core_catalog/bindings/document.lm2#L109385):**

  ```lm2
  document\xml\libxml2\xmlHashDefaultDeallocator(input_entry input_name)
  ```

  **Реализация C:** [hash.c:592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=ru#line-592)

  Источник: [hash.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fhash.h&lang=ru#line-103) · [Адаптер LMX: document.lm2:109379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-109379)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_6c2a50b0c1ac33f0).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlHashFree`](../../docs/core_catalog/bindings/document.lm2#L112833)

  Освободите хеш и его содержимое. payload освобождается с помощью `dealloc`, если она предусмотрена.

  **Форма вызова [`xmlHashFree`](../../docs/core_catalog/bindings/document.lm2#L112833):**

  ```lm2
  document\xml\libxml2\xmlHashFree(input_hash input_dealloc)
  ```

  **Реализация C:** [hash.c:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=ru#line-224)

  Источник: [hash.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=ru#line-216) · [hash.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fhash.h&lang=ru#line-100) · [Адаптер LMX: document.lm2:112826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-112826)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_a5a40e0fe0ef99eb).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlHashLookup`](../../docs/core_catalog/bindings/document.lm2#L112455)

  Получите payload.

  **Результат:** pointer на payload или NULL, если запись не найдена.

  **Форма вызова [`xmlHashLookup`](../../docs/core_catalog/bindings/document.lm2#L112455):**

  ```lm2
  document\xml\libxml2\xmlHashLookup(input_hash input_name)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Найдите запись, указанную `key`.

  </details>

  **Реализация C:** [hash.c:811](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=ru#line-811)

  Источник: [hash.c:803](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=ru#line-803) · [hash.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fhash.h&lang=ru#line-177) · [Адаптер LMX: document.lm2:112446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-112446)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_95bfb46660a7642e).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlHashLookup2`](../../docs/core_catalog/bindings/document.lm2#L112517)

  Найдите payload, указанную в файле (`key`, `key2`) tuple.

  **Результат:** pointer на payload или NULL, если запись не найдена.

  **Форма вызова [`xmlHashLookup2`](../../docs/core_catalog/bindings/document.lm2#L112517):**

  ```lm2
  document\xml\libxml2\xmlHashLookup2(input_hash input_name input_name2)
  ```

  **Реализация C:** [hash.c:824](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=ru#line-824)

  Источник: [hash.c:815](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=ru#line-815) · [hash.h:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fhash.h&lang=ru#line-184) · [Адаптер LMX: document.lm2:112506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-112506)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_080778255b48bea0).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlHashLookup3`](../../docs/core_catalog/bindings/document.lm2#L112726)

  Найдите payload, указанную в файле (`key`, `key2`, `key3`) tuple.

  **Результат:** pointer на payload или NULL, если запись не найдена.

  **Форма вызова [`xmlHashLookup3`](../../docs/core_catalog/bindings/document.lm2#L112726):**

  ```lm2
  document\xml\libxml2\xmlHashLookup3(input_hash input_name input_name2 input_name3)
  ```

  **Реализация C:** [hash.c:870](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=ru#line-870)

  Источник: [hash.c:860](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=ru#line-860) · [hash.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fhash.h&lang=ru#line-188) · [Адаптер LMX: document.lm2:112713](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-112713)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_84cafdb671adc108).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlHashQLookup`](../../docs/core_catalog/bindings/document.lm2#L112532)

  Найдите payload, указанную QName `prefix:name` или `name`.

  **Результат:** pointer на payload или NULL, если запись не найдена.

  **Форма вызова [`xmlHashQLookup`](../../docs/core_catalog/bindings/document.lm2#L112532):**

  ```lm2
  document\xml\libxml2\xmlHashQLookup(input_hash input_prefix input_name)
  ```

  **Реализация C:** [hash.c:838](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=ru#line-838)

  Источник: [hash.c:829](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=ru#line-829) · [hash.h:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fhash.h&lang=ru#line-193) · [Адаптер LMX: document.lm2:112521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-112521)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_2e2ce14033ca1f69).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlHashQLookup2`](../../docs/core_catalog/bindings/document.lm2#L112600)

  Найдите payload, указанную кортежем QNames.

  **Результат:** pointer на payload или NULL, если запись не найдена.

  **Форма вызова [`xmlHashQLookup2`](../../docs/core_catalog/bindings/document.lm2#L112600):**

  ```lm2
  document\xml\libxml2\xmlHashQLookup2(input_hash input_prefix input_name input_prefix2 input_name2)
  ```

  **Реализация C:** [hash.c:854](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=ru#line-854)

  Источник: [hash.c:843](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=ru#line-843) · [hash.h:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fhash.h&lang=ru#line-197) · [Адаптер LMX: document.lm2:112585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-112585)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_46be4481bd4c4bff).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlHashQLookup3`](../../docs/core_catalog/bindings/document.lm2#L112665)

  Найдите payload, указанную кортежем QNames.

  **Результат:** pointer на payload или NULL, если запись не найдена.

  **Форма вызова [`xmlHashQLookup3`](../../docs/core_catalog/bindings/document.lm2#L112665):**

  ```lm2
  document\xml\libxml2\xmlHashQLookup3(input_hash input_prefix input_name input_prefix2 input_name2 input_prefix3 input_name3)
  ```

  **Реализация C:** [hash.c:899](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=ru#line-899)

  Источник: [hash.c:885](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=ru#line-885) · [hash.h:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fhash.h&lang=ru#line-203) · [Адаптер LMX: document.lm2:112646](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-112646)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_ebfc0c6d2a15d6c7).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlHashRemoveEntry`](../../docs/core_catalog/bindings/document.lm2#L112791)

  Удалить запись из hash table.

  **Результат:** 0 в случае успеха и -1, если запись не найдена.

  **Форма вызова [`xmlHashRemoveEntry`](../../docs/core_catalog/bindings/document.lm2#L112791):**

  ```lm2
  document\xml\libxml2\xmlHashRemoveEntry(input_hash input_name input_dealloc)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Найдите запись, указанную `key`, и удалите ее из hash table.
  payload будет освобождена с помощью `dealloc`.

  </details>

  **Реализация C:** [hash.c:1188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=ru#line-1188)

  Источник: [hash.c:1179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=ru#line-1179) · [hash.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fhash.h&lang=ru#line-158) · [Адаптер LMX: document.lm2:112780](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-112780)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_aa5991c1f2fc9169).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlHashRemoveEntry2`](../../docs/core_catalog/bindings/document.lm2#L112775)

  Удалите запись с двумя string в качестве ключа.

  **Результат:** 0 в случае успеха и -1 в случае ошибки.

  **Форма вызова [`xmlHashRemoveEntry2`](../../docs/core_catalog/bindings/document.lm2#L112775):**

  ```lm2
  document\xml\libxml2\xmlHashRemoveEntry2(input_hash input_name input_name2 input_dealloc)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  См. #xmlHashRemoveEntry.

  </details>

  **Реализация C:** [hash.c:1205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=ru#line-1205)

  Источник: [hash.c:1193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=ru#line-1193) · [hash.h:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fhash.h&lang=ru#line-166) · [Адаптер LMX: document.lm2:112762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-112762)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_717f924e298fc815).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlHashRemoveEntry3`](../../docs/core_catalog/bindings/document.lm2#L112641)

  Удалите запись с тремя string в качестве ключа.

  **Результат:** 0 в случае успеха и -1 в случае ошибки.

  **Форма вызова [`xmlHashRemoveEntry3`](../../docs/core_catalog/bindings/document.lm2#L112641):**

  ```lm2
  document\xml\libxml2\xmlHashRemoveEntry3(input_hash input_name input_name2 input_name3 input_dealloc)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  См. #xmlHashRemoveEntry.

  </details>

  **Реализация C:** [hash.c:1224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=ru#line-1224)

  Источник: [hash.c:1210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=ru#line-1210) · [hash.h:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fhash.h&lang=ru#line-171) · [Адаптер LMX: document.lm2:112626](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-112626)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_fe3fe45814e7141d).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlHashScan`](../../docs/core_catalog/bindings/document.lm2#L112861)

  Сканируйте хэш `table` и примените `scan` к каждому значению.

  **Форма вызова [`xmlHashScan`](../../docs/core_catalog/bindings/document.lm2#L112861):**

  ```lm2
  document\xml\libxml2\xmlHashScan(input_hash input_scan input_data)
  ```

  **Реализация C:** [hash.c:959](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=ru#line-959)

  Источник: [hash.c:951](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=ru#line-951) · [hash.h:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fhash.h&lang=ru#line-224) · [Адаптер LMX: document.lm2:112852](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-112852)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_e0083b1af1cf559f).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlHashScan3`](../../docs/core_catalog/bindings/document.lm2#L112686)

  Отсканируйте хэш `table` и примените `scan` к каждому совпадению значений (`key`, `key2`, `key3`) tuple). Если один из ключей имеет значение null, сравнение считается совпадающим.

  **Форма вызова [`xmlHashScan3`](../../docs/core_catalog/bindings/document.lm2#L112686):**

  ```lm2
  document\xml\libxml2\xmlHashScan3(input_hash input_name input_name2 input_name3 input_scan input_data)
  ```

  **Реализация C:** [hash.c:1028](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=ru#line-1028)

  Источник: [hash.c:1015](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=ru#line-1015) · [hash.h:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fhash.h&lang=ru#line-228) · [Адаптер LMX: document.lm2:112670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-112670)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_e51f3242a0b0f433).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlHashScanFull`](../../docs/core_catalog/bindings/document.lm2#L112847)

  Сканируйте хэш `table` и примените `scan` к каждому значению.

  **Форма вызова [`xmlHashScanFull`](../../docs/core_catalog/bindings/document.lm2#L112847):**

  ```lm2
  document\xml\libxml2\xmlHashScanFull(input_hash input_scan input_data)
  ```

  **Реализация C:** [hash.c:974](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=ru#line-974)

  Источник: [hash.c:966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=ru#line-966) · [hash.h:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fhash.h&lang=ru#line-235) · [Адаптер LMX: document.lm2:112838](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-112838)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_065a7c0b414d554e).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlHashScanFull3`](../../docs/core_catalog/bindings/document.lm2#L112621)

  Отсканируйте хэш `table` и примените `scan` к каждому совпадению значений (`key`, `key2`, `key3`) tuple). Если один из ключей имеет значение null, сравнение считается совпадающим.

  **Форма вызова [`xmlHashScanFull3`](../../docs/core_catalog/bindings/document.lm2#L112621):**

  ```lm2
  document\xml\libxml2\xmlHashScanFull3(input_hash input_name input_name2 input_name3 input_scan input_data)
  ```

  **Реализация C:** [hash.c:1050](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=ru#line-1050)

  Источник: [hash.c:1037](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=ru#line-1037) · [hash.h:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fhash.h&lang=ru#line-239) · [Адаптер LMX: document.lm2:112605](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-112605)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_e148024f064e89dc).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlHashSize`](../../docs/core_catalog/bindings/document.lm2#L118590)

  Запросите количество элементов в hash table.

  **Результат:** количество элементов в hash table или -1 в случае ошибки.

  **Форма вызова [`xmlHashSize`](../../docs/core_catalog/bindings/document.lm2#L118590):**

  ```lm2
  document\xml\libxml2\xmlHashSize(input_hash)
  ```

  <a id="worked-capi_b9bfdc7ea780998a"></a>
  **Пример на LMX · `xmlHashSize`**

  Сравним результат `xmlHashSize` с порогом 16, включая саму границу.

  ```lm2
  int: measured := document\xml\libxml2\xmlHashSize(hash)
  int: atLeast16 := measured >= 16
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  **Реализация C:** [hash.c:1173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=ru#line-1173)

  Источник: [hash.c:1165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=ru#line-1165) · [hash.h:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fhash.h&lang=ru#line-222) · [Адаптер LMX: document.lm2:118583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-118583)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_b9bfdc7ea780998a).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlHashUpdateEntry`](../../docs/core_catalog/bindings/document.lm2#L112501)

  Добавьте запись hash table. Если запись с этим ключом уже существует, старая payload будет освобождена и обновлена ​​новым значением.

  **Результат:** 0 в случае успеха, -1, если memory allocation не удалось.

  **Форма вызова [`xmlHashUpdateEntry`](../../docs/core_catalog/bindings/document.lm2#L112501):**

  ```lm2
  document\xml\libxml2\xmlHashUpdateEntry(input_hash input_name input_userdata input_dealloc)
  ```

  **Реализация C:** [hash.c:741](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=ru#line-741)

  Источник: [hash.c:730](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=ru#line-730) · [hash.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fhash.h&lang=ru#line-118) · [Адаптер LMX: document.lm2:112487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-112487)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_ff190d810b3faf79).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlHashUpdateEntry2`](../../docs/core_catalog/bindings/document.lm2#L112580)

  Добавьте запись hash table с двумя string в качестве ключа.

  **Результат:** 0 в случае успеха и -1 в случае ошибки.

  **Форма вызова [`xmlHashUpdateEntry2`](../../docs/core_catalog/bindings/document.lm2#L112580):**

  ```lm2
  document\xml\libxml2\xmlHashUpdateEntry2(input_hash input_name input_name2 input_userdata input_dealloc)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  См. #xmlHashUpdateEntry.

  </details>

  **Реализация C:** [hash.c:765](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=ru#line-765)

  Источник: [hash.c:752](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=ru#line-752) · [hash.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fhash.h&lang=ru#line-133) · [Адаптер LMX: document.lm2:112565](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-112565)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_7ac8310bc4afbc4b).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlHashUpdateEntry3`](../../docs/core_catalog/bindings/document.lm2#L112708)

  Добавьте запись hash table с тремя string в качестве ключа.

  **Результат:** 0 в случае успеха и -1 в случае ошибки.

  **Форма вызова [`xmlHashUpdateEntry3`](../../docs/core_catalog/bindings/document.lm2#L112708):**

  ```lm2
  document\xml\libxml2\xmlHashUpdateEntry3(input_hash input_name input_name2 input_name3 input_userdata input_dealloc)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  См. #xmlHashUpdateEntry.

  </details>

  **Реализация C:** [hash.c:791](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=ru#line-791)

  Источник: [hash.c:777](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=ru#line-777) · [hash.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fhash.h&lang=ru#line-151) · [Адаптер LMX: document.lm2:112691](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-112691)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_d2dd3ccb95d21b34).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

### Выделение и учёт памяти

| Аргументы | Назначение и использование |
| --- | --- |
| `size`, `ptr`, `freeFunc`, `mallocFunc`, `reallocFunc`, `strdupFunc`, `file`, `line` | Размер/адрес выделения и согласованный набор аллокаторов. File/line задают место выделения для учёта памяти. |

- [`document\xml\xmlCleanupMemory`](../../docs/core_catalog/bindings/document.lm2#L116898)

  Очистка слоя memory.

  **Форма вызова [`xmlCleanupMemory`](../../docs/core_catalog/bindings/document.lm2#L116898):**

  ```lm2
  document\xml\libxml2\xmlCleanupMemory()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарела: эта function не используется. Вызовите #xmlCleanupParser, чтобы освободить глобальное состояние, но увидите там предупреждения. #xmlCleanupParser следует вызывать только один раз при выходе из программы. В большинстве случаев у вас вообще нет function очистки вызовов.

  </details>

  **Реализация C:** [xmlmemory.c:417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlmemory.c&lang=ru#line-417)

  Источник: [xmlmemory.c:410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlmemory.c&lang=ru#line-410) · [xmlmemory.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlmemory.h&lang=ru#line-150) · [Адаптер LMX: document.lm2:116874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-116874)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_01424376bd35b49c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlGcMemGet`](../../docs/core_catalog/bindings/document.lm2#L112423)

  Предоставляет набор function доступа к memory, которые используются в настоящее время. mallocAtomicFunc специализируется на распределении atomic блоков (т. е. областей, полезных для memory allocator со сборкой мусора).

  **Результат:** 0 об успехе

  **Форма вызова [`xmlGcMemGet`](../../docs/core_catalog/bindings/document.lm2#L112423):**

  ```lm2
  document\xml\libxml2\xmlGcMemGet(input_freeFunc input_mallocFunc input_mallocAtomicFunc input_reallocFunc input_strdupFunc)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарел: используйте #xmlMemGet.

  </details>

  **Реализация C:** [xmlmemory.c:544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlmemory.c&lang=ru#line-544)

  Источник: [xmlmemory.c:529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlmemory.c&lang=ru#line-529) · [xmlmemory.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlmemory.h&lang=ru#line-137) · [Адаптер LMX: document.lm2:112407](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-112407)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_e243184961eda2a2).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlGcMemSetup`](../../docs/core_catalog/bindings/document.lm2#L116670)

  Переопределить function доступа к memory по умолчанию, добавив новый набор. Эту function необходимо вызывать перед любыми другими процедурами libxml! mallocAtomicFunc специализируется на распределении atomic блоков (т. е. областей, полезных для memory allocator со сборкой мусора).

  **Результат:** 0 об успехе

  **Форма вызова [`xmlGcMemSetup`](../../docs/core_catalog/bindings/document.lm2#L116670):**

  ```lm2
  document\xml\libxml2\xmlGcMemSetup(input_freeFunc input_mallocFunc input_mallocAtomicFunc input_reallocFunc input_strdupFunc)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарел: используйте #xmlMemSetup.

  Должно ли это быть заблокировано, если какие-то выделения уже были сделаны?

  </details>

  **Реализация C:** [xmlmemory.c:508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlmemory.c&lang=ru#line-508)

  Источник: [xmlmemory.c:489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlmemory.c&lang=ru#line-489) · [xmlmemory.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlmemory.h&lang=ru#line-130) · [Адаптер LMX: document.lm2:116653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-116653)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_38cc8fbce8220f1f).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlInitMemory`](../../docs/core_catalog/bindings/document.lm2#L116864)

  Инициализация слоя memory.

  **Результат:** 0.

  **Форма вызова [`xmlInitMemory`](../../docs/core_catalog/bindings/document.lm2#L116864):**

  ```lm2
  document\xml\libxml2\xmlInitMemory()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарел: псевдоним #xmlInitParser.

  </details>

  **Реализация C:** [xmlmemory.c:397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlmemory.c&lang=ru#line-397)

  Источник: [xmlmemory.c:391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlmemory.c&lang=ru#line-391) · [xmlmemory.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlmemory.h&lang=ru#line-143) · [Адаптер LMX: document.lm2:116843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-116843)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_2813001eb4d3ea17).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlMallocAtomicLoc`](../../docs/core_catalog/bindings/document.lm2#L116599)

  **Форма вызова [`xmlMallocAtomicLoc`](../../docs/core_catalog/bindings/document.lm2#L116599):**

  ```lm2
  document\xml\libxml2\xmlMallocAtomicLoc(input_size input_file input_line)
  ```

  **Реализация C:** [xmlmemory.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlmemory.c&lang=ru#line-82)

  Источник: [xmlmemory.h:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlmemory.h&lang=ru#line-193) · [Адаптер LMX: document.lm2:116590](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-116590)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_7f0c7a33cf0352c7).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlMallocLoc`](../../docs/core_catalog/bindings/document.lm2#L116606)

  **Форма вызова [`xmlMallocLoc`](../../docs/core_catalog/bindings/document.lm2#L116606):**

  ```lm2
  document\xml\libxml2\xmlMallocLoc(input_size input_file input_line)
  ```

  **Реализация C:** [xmlmemory.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlmemory.c&lang=ru#line-67)

  Источник: [xmlmemory.h:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlmemory.h&lang=ru#line-187) · [Адаптер LMX: document.lm2:116590](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-116590)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_0d5822a6d3ccbc5b).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlMemBlocks`](../../docs/core_catalog/bindings/document.lm2#L116990)

  Предоставляет количество областей memory, выделенных в данный момент.

  **Результат:** int, представляющий количество блоков

  **Форма вызова [`xmlMemBlocks`](../../docs/core_catalog/bindings/document.lm2#L116990):**

  ```lm2
  document\xml\libxml2\xmlMemBlocks()
  ```

  **Реализация C:** [xmlmemory.c:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlmemory.c&lang=ru#line-300)

  Источник: [xmlmemory.c:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlmemory.c&lang=ru#line-293) · [xmlmemory.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlmemory.h&lang=ru#line-164) · [Адаптер LMX: document.lm2:116975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-116975)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_7a6f2fef2d2e026c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlMemDisplay`](../../docs/core_catalog/bindings/document.lm2#L117427)

  **Форма вызова [`xmlMemDisplay`](../../docs/core_catalog/bindings/document.lm2#L117427):**

  ```lm2
  document\xml\libxml2\xmlMemDisplay(input_fp)
  ```

  **Реализация C:** [xmlmemory.c:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlmemory.c&lang=ru#line-324)

  Источник: [xmlmemory.h:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlmemory.h&lang=ru#line-167) · [Адаптер LMX: document.lm2:117422](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-117422)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_bb161ff40b106261).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlMemDisplayLast`](../../docs/core_catalog/bindings/document.lm2#L109015)

  **Форма вызова [`xmlMemDisplayLast`](../../docs/core_catalog/bindings/document.lm2#L109015):**

  ```lm2
  document\xml\libxml2\xmlMemDisplayLast(input_fp input_nbBytes)
  ```

  **Реализация C:** [xmlmemory.c:315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlmemory.c&lang=ru#line-315)

  Источник: [xmlmemory.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlmemory.h&lang=ru#line-170) · [Адаптер LMX: document.lm2:109008](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-109008)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_6c7fdb579a54caa7).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlMemFree`](../../docs/core_catalog/bindings/document.lm2#L117417)

  эквивалент free() с проверкой ошибок.

  **Форма вызова [`xmlMemFree`](../../docs/core_catalog/bindings/document.lm2#L117417):**

  ```lm2
  document\xml\libxml2\xmlMemFree(input_ptr)
  ```

  **Реализация C:** [xmlmemory.c:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlmemory.c&lang=ru#line-185)

  Источник: [xmlmemory.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlmemory.c&lang=ru#line-179) · [xmlmemory.h:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlmemory.h&lang=ru#line-182) · [Адаптер LMX: document.lm2:117412](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-117412)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_813ea9d5d61cb980).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlMemGet`](../../docs/core_catalog/bindings/document.lm2#L112441)

  Предоставляет function доступа к memory, которые используются в данный момент.

  **Результат:** 0 об успехе

  **Форма вызова [`xmlMemGet`](../../docs/core_catalog/bindings/document.lm2#L112441):**

  ```lm2
  document\xml\libxml2\xmlMemGet(input_freeFunc input_mallocFunc input_reallocFunc input_strdupFunc)
  ```

  **Реализация C:** [xmlmemory.c:480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlmemory.c&lang=ru#line-480)

  Источник: [xmlmemory.c:470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlmemory.c&lang=ru#line-470) · [xmlmemory.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlmemory.h&lang=ru#line-124) · [Адаптер LMX: document.lm2:112428](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-112428)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_b4f15af6e4d1b62b).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlMemMalloc`](../../docs/core_catalog/bindings/document.lm2#L120367)

  эквивалент malloc() с регистрацией информации о распределении.

  **Результат:** pointer на выделенную область или NULL в случае нехватки memory.

  **Форма вызова [`xmlMemMalloc`](../../docs/core_catalog/bindings/document.lm2#L120367):**

  ```lm2
  document\xml\libxml2\xmlMemMalloc(input_size)
  ```

  **Реализация C:** [xmlmemory.c:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlmemory.c&lang=ru#line-95)

  Источник: [xmlmemory.c:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlmemory.c&lang=ru#line-88) · [xmlmemory.h:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlmemory.h&lang=ru#line-178) · [Адаптер LMX: document.lm2:120360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-120360)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_5134e70d49ea3c32).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlMemRealloc`](../../docs/core_catalog/bindings/document.lm2#L109667)

  эквивалент realloc() с регистрацией информации о распределении.

  **Результат:** pointer на выделенную область или NULL в случае нехватки memory.

  **Форма вызова [`xmlMemRealloc`](../../docs/core_catalog/bindings/document.lm2#L109667):**

  ```lm2
  document\xml\libxml2\xmlMemRealloc(input_ptr input_size)
  ```

  **Реализация C:** [xmlmemory.c:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlmemory.c&lang=ru#line-142)

  Источник: [xmlmemory.c:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlmemory.c&lang=ru#line-134) · [xmlmemory.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlmemory.h&lang=ru#line-180) · [Адаптер LMX: document.lm2:109658](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-109658)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_45796312e8a24ef2).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlMemSetup`](../../docs/core_catalog/bindings/document.lm2#L116689)

  Способ перегрузки существующих function. function xmlGc имеет дополнительную запись для распределения atomic блоков, полезную для memory allocator со сборкой мусора.

  **Результат:** 0 об успехе

  **Форма вызова [`xmlMemSetup`](../../docs/core_catalog/bindings/document.lm2#L116689):**

  ```lm2
  document\xml\libxml2\xmlMemSetup(input_freeFunc input_mallocFunc input_reallocFunc input_strdupFunc)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Переопределить function доступа к memory по умолчанию, добавив новый набор. Эту function необходимо вызывать перед любыми другими процедурами libxml!

  Должно ли это быть заблокировано, если какие-то выделения уже были сделаны?

  </details>

  **Реализация C:** [xmlmemory.c:452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlmemory.c&lang=ru#line-452)

  Источник: [xmlmemory.c:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlmemory.c&lang=ru#line-438) · [xmlmemory.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlmemory.h&lang=ru#line-113) · [Адаптер LMX: document.lm2:116675](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-116675)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_16575edb95920a18).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlMemShow`](../../docs/core_catalog/bindings/document.lm2#L109003)

  **Форма вызова [`xmlMemShow`](../../docs/core_catalog/bindings/document.lm2#L109003):**

  ```lm2
  document\xml\libxml2\xmlMemShow(input_fp input_nr)
  ```

  **Реализация C:** [xmlmemory.c:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlmemory.c&lang=ru#line-334)

  Источник: [xmlmemory.h:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlmemory.h&lang=ru#line-173) · [Адаптер LMX: document.lm2:108996](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-108996)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_efa75a0fe7dba515).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlMemSize`](../../docs/core_catalog/bindings/document.lm2#L117408)

  Они специфичны для оболочки отладочной memory XML.

  **Результат:** размер memory allocation.

  **Форма вызова [`xmlMemSize`](../../docs/core_catalog/bindings/document.lm2#L117408):**

  ```lm2
  document\xml\libxml2\xmlMemSize(input_ptr)
  ```

  <a id="worked-capi_537591d3550a8c0a"></a>
  **Пример на LMX · `xmlMemSize`**

  Сравним результат `xmlMemSize` с порогом 16, включая саму границу.

  ```lm2
  size_t: measured := document\xml\libxml2\xmlMemSize(ptr)
  int: atLeast16 := measured >= 16
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  **Реализация C:** [xmlmemory.c:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlmemory.c&lang=ru#line-269)

  Источник: [xmlmemory.c:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlmemory.c&lang=ru#line-263) · [xmlmemory.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlmemory.h&lang=ru#line-156) · [Адаптер LMX: document.lm2:117401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-117401)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_537591d3550a8c0a).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlMemStrdupLoc`](../../docs/core_catalog/bindings/document.lm2#L108300)

  **Форма вызова [`xmlMemStrdupLoc`](../../docs/core_catalog/bindings/document.lm2#L108300):**

  ```lm2
  document\xml\libxml2\xmlMemStrdupLoc(input_str input_file input_line)
  ```

  **Реализация C:** [xmlmemory.c:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlmemory.c&lang=ru#line-222)

  Источник: [xmlmemory.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlmemory.h&lang=ru#line-196) · [Адаптер LMX: document.lm2:108291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-108291)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_4e0200ba4edd65ff).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlMemUsed`](../../docs/core_catalog/bindings/document.lm2#L116997)

  Предоставляет объем memory, выделенный в данный момент

  **Результат:** int, представляющий объем выделенной memory.

  **Форма вызова [`xmlMemUsed`](../../docs/core_catalog/bindings/document.lm2#L116997):**

  ```lm2
  document\xml\libxml2\xmlMemUsed()
  ```

  **Реализация C:** [xmlmemory.c:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlmemory.c&lang=ru#line-289)

  Источник: [xmlmemory.c:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlmemory.c&lang=ru#line-282) · [xmlmemory.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlmemory.h&lang=ru#line-162) · [Адаптер LMX: document.lm2:116975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-116975)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_2fdfd7eefc2fc7d0).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlMemoryStrdup`](../../docs/core_catalog/bindings/document.lm2#L107974)

  эквивалент strdup() с протоколированием информации о выделении.

  **Результат:** pointer на новую string или NULL, если произошла ошибка выделения.

  **Форма вызова [`xmlMemoryStrdup`](../../docs/core_catalog/bindings/document.lm2#L107974):**

  ```lm2
  document\xml\libxml2\xmlMemoryStrdup(input_str)
  ```

  **Реализация C:** [xmlmemory.c:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlmemory.c&lang=ru#line-235)

  Источник: [xmlmemory.c:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlmemory.c&lang=ru#line-228) · [xmlmemory.h:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlmemory.h&lang=ru#line-184) · [Адаптер LMX: document.lm2:107967](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-107967)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_11a6d2d8e5a43151).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlModuleFree`](../../docs/core_catalog/bindings/document.lm2#L118743)

  Операции освобождения освобождают данные, связанные с модулем, но не выгружают связанную общую библиотеку, которая, возможно, все еще используется.

  **Результат:** 0 в случае успеха, -1 в случае ошибки argument.

  **Форма вызова [`xmlModuleFree`](../../docs/core_catalog/bindings/document.lm2#L118743):**

  ```lm2
  document\xml\libxml2\xmlModuleFree(input_module)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарел: будет удален.

  </details>

  **Реализация C:** [xmlmodule.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlmodule.c&lang=ru#line-150)

  Источник: [xmlmodule.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlmodule.c&lang=ru#line-139) · [xmlmodule.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlmodule.h&lang=ru#line-52) · [Адаптер LMX: document.lm2:118728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-118728)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_7e04a226cc0bb608).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlReallocLoc`](../../docs/core_catalog/bindings/document.lm2#L109683)

  **Форма вызова [`xmlReallocLoc`](../../docs/core_catalog/bindings/document.lm2#L109683):**

  ```lm2
  document\xml\libxml2\xmlReallocLoc(input_ptr input_size input_file input_line)
  ```

  **Реализация C:** [xmlmemory.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlmemory.c&lang=ru#line-128)

  Источник: [xmlmemory.h:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlmemory.h&lang=ru#line-190) · [Адаптер LMX: document.lm2:109672](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-109672)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_f6ab69758c57772c).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

### Диагностика

| Аргументы | Назначение и использование |
| --- | --- |
| `ctx` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `handler`, `ctx`, `err`, `module`, `data`, `channel`, `from`, `to` | Ошибка, место копирования/результата и обработчик диагностики с пользовательским состоянием. Module выбирает загруженный модуль для служебных операций. |

- [`document\xml\xmlCopyError`](../../docs/core_catalog/bindings/document.lm2#L110319)

  Скопируйте ошибку.

  **Результат:** 0 в случае успеха и -1 в случае ошибки.

  **Форма вызова [`xmlCopyError`](../../docs/core_catalog/bindings/document.lm2#L110319):**

  ```lm2
  document\xml\libxml2\xmlCopyError(input_from input_to)
  ```

  **Реализация C:** [error.c:990](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ferror.c&lang=ru#line-990)

  Источник: [error.c:982](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ferror.c&lang=ru#line-982) · [xmlerror.h:1059](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlerror.h&lang=ru#line-1059) · [Адаптер LMX: document.lm2:110310](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-110310)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_cafdd1f0e693c195).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlFormatError`](../../docs/core_catalog/bindings/document.lm2#L110333)

  Сообщите об ошибке форматирования в callback, подобный printf.

  **Форма вызова [`xmlFormatError`](../../docs/core_catalog/bindings/document.lm2#L110333):**

  ```lm2
  document\xml\libxml2\xmlFormatError(input_err input_channel input_data)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это может привести к созданию подробного многострочного отчета, включающего дополнительную информацию из context анализатора.

  с: 2.13.0

  </details>

  **Реализация C:** [error.c:413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ferror.c&lang=ru#line-413)

  Источник: [error.c:401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ferror.c&lang=ru#line-401) · [xmlerror.h:1041](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlerror.h&lang=ru#line-1041) · [Адаптер LMX: document.lm2:110324](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-110324)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_76af3a167cd41727).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlGetLastError`](../../docs/core_catalog/bindings/document.lm2#L117051)

  Расширенные процедуры получения информации об ошибках

  **Результат:** pointer на ошибку

  **Форма вызова [`xmlGetLastError`](../../docs/core_catalog/bindings/document.lm2#L117051):**

  ```lm2
  document\xml\libxml2\xmlGetLastError()
  ```

  <a id="worked-capi_d784b11b457f2f3d"></a>
  **Пример на LMX · `xmlGetLastError`**

  Сохраним адрес, возвращённый `xmlGetLastError`, и проверим его перед обращением к данным.

  ```lm2
  const: @document\xml\libxml2\xmlError: address := document\xml\libxml2\xmlGetLastError()
  int: hasAddress := address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Получите последнюю ошибку, возникшую в этой теме.

  </details>

  **Реализация C:** [error.c:935](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ferror.c&lang=ru#line-935)

  Источник: [error.c:929](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ferror.c&lang=ru#line-929) · [xmlerror.h:1045](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlerror.h&lang=ru#line-1045) · [Адаптер LMX: document.lm2:117044](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-117044)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_d784b11b457f2f3d).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlInitializeDict`](../../docs/core_catalog/bindings/document.lm2#L116871)

  Инициализатор

  **Результат:** 0.

  **Форма вызова [`xmlInitializeDict`](../../docs/core_catalog/bindings/document.lm2#L116871):**

  ```lm2
  document\xml\libxml2\xmlInitializeDict()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарел: псевдоним #xmlInitParser.

  </details>

  **Реализация C:** [dict.c:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fdict.c&lang=ru#line-89)

  Источник: [dict.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fdict.c&lang=ru#line-83) · [dict.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fdict.h&lang=ru#line-31) · [Адаптер LMX: document.lm2:116843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-116843)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_f9c56c86cb417668).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlModuleClose`](../../docs/core_catalog/bindings/document.lm2#L118735)

  Операции закрытия выгружают связанный модуль и освобождают данные, связанные с модулем.

  **Результат:** 0 в случае успеха, -1 в случае ошибки argument и -2, если модуль не удалось закрыть/выгрузить.

  **Форма вызова [`xmlModuleClose`](../../docs/core_catalog/bindings/document.lm2#L118735):**

  ```lm2
  document\xml\libxml2\xmlModuleClose(input_module)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарел: будет удален.

  </details>

  **Реализация C:** [xmlmodule.c:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlmodule.c&lang=ru#line-123)

  Источник: [xmlmodule.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlmodule.c&lang=ru#line-112) · [xmlmodule.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlmodule.h&lang=ru#line-49) · [Адаптер LMX: document.lm2:118728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-118728)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_64b11b8f440a9881).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlModuleOpen`](../../docs/core_catalog/bindings/document.lm2#L108449)

  **Форма вызова [`xmlModuleOpen`](../../docs/core_catalog/bindings/document.lm2#L108449):**

  ```lm2
  document\xml\libxml2\xmlModuleOpen(input_filename input_options)
  ```

  **Реализация C:** [xmlmodule.c:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlmodule.c&lang=ru#line-60)

  Источник: [xmlmodule.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlmodule.h&lang=ru#line-40) · [Адаптер LMX: document.lm2:108442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-108442)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_72f5c0b40cd9a106).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlModuleSymbol`](../../docs/core_catalog/bindings/document.lm2#L112982)

  Поиск адреса символа в данном модуле

  **Результат:** 0, если символ был найден, или -1, в случае ошибки.

  **Форма вызова [`xmlModuleSymbol`](../../docs/core_catalog/bindings/document.lm2#L112982):**

  ```lm2
  document\xml\libxml2\xmlModuleSymbol(input_module input_name input_result)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарел: будет удален.

  Примечание: из-за проблем с переносимостью поведение `name` можно гарантировать только с использованием ASCII. Мы не можем гарантировать, что string UTF-8  будет работать, поэтому name является константой char *, а не константой xmlChar * .

  </details>

  **Реализация C:** [xmlmodule.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlmodule.c&lang=ru#line-97)

  Источник: [xmlmodule.c:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlmodule.c&lang=ru#line-81) · [xmlmodule.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlmodule.h&lang=ru#line-44) · [Адаптер LMX: document.lm2:112971](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-112971)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_3e27f93c04bd8282).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlResetError`](../../docs/core_catalog/bindings/document.lm2#L118578)

  Сбросьте ошибку до успеха.

  **Форма вызова [`xmlResetError`](../../docs/core_catalog/bindings/document.lm2#L118578):**

  ```lm2
  document\xml\libxml2\xmlResetError(input_err)
  ```

  **Реализация C:** [error.c:950](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ferror.c&lang=ru#line-950)

  Источник: [error.c:944](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ferror.c&lang=ru#line-944) · [xmlerror.h:1057](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlerror.h&lang=ru#line-1057) · [Адаптер LMX: document.lm2:118573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-118573)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_64209555d8cd6819).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlResetLastError`](../../docs/core_catalog/bindings/document.lm2#L117194)

  Сбросить последнюю ошибку до успеха.

  **Форма вызова [`xmlResetLastError`](../../docs/core_catalog/bindings/document.lm2#L117194):**

  ```lm2
  document\xml\libxml2\xmlResetLastError()
  ```

  **Реализация C:** [error.c:974](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ferror.c&lang=ru#line-974)

  Источник: [error.c:970](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ferror.c&lang=ru#line-970) · [xmlerror.h:1051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlerror.h&lang=ru#line-1051) · [Адаптер LMX: document.lm2:117135](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-117135)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_8aa0495ad4205140).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSetGenericErrorFunc`](../../docs/core_catalog/bindings/document.lm2#L109721)

  Локальная переменная thread, содержащая пользовательские данные для структурированного обработчика ошибок.

  **Форма вызова [`xmlSetGenericErrorFunc`](../../docs/core_catalog/bindings/document.lm2#L109721):**

  ```lm2
  document\xml\libxml2\xmlSetGenericErrorFunc(input_ctx input_handler)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Установите локальный для thread обработчик "generic" и context для сообщений об ошибках.

  устарел: см. xmlSetStructuredErrorFunc().

  устарел: альтернативы см. в #xmlSetStructuredErrorFunc.

  Если вы хотите отключить вывод ошибок синтаксического анализатора в поток stderr, используйте xmlParserOption XML_PARSE_NOERROR.

  . Общий обработчик ошибок будет получать только фрагменты сообщений об ошибках, которые должны быть объединены или напечатаны в поток.

  Если `handler` — это NULL, используйте встроенный обработчик по умолчанию, который выводит на stderr.

  Поскольку это локальная настройка потока, рекомендуется сбросить обработчик ошибок к значению по умолчанию после сбора интересующих вас ошибок. Чтобы получить исходные значения, вам необходимо напрямую обращаться к xmlGenericError и xmlGenericErrorContext, что делает эту function бесполезной.

  Для многопоточных приложений это необходимо устанавливать отдельно для каждого потока.

  </details>

  **Реализация C:** [error.c:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ferror.c&lang=ru#line-272)

  Источник: [error.c:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ferror.c&lang=ru#line-243) · [xmlerror.h:991](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlerror.h&lang=ru#line-991) · [Адаптер LMX: document.lm2:109714](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-109714)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_cbfddf91f0b145ae).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSetStructuredErrorFunc`](../../docs/core_catalog/bindings/document.lm2#L109745)

  Установите локальный для thread обработчик "structured" и context для сообщений об ошибках.

  **Форма вызова [`xmlSetStructuredErrorFunc`](../../docs/core_catalog/bindings/document.lm2#L109745):**

  ```lm2
  document\xml\libxml2\xmlSetStructuredErrorFunc(input_ctx input_handler)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарело: используйте обработчик ошибок для каждого context.

  Если вы хотите отключить вывод ошибок синтаксического анализатора в stderr, используйте xmlParserOption XML_PARSE_NOERROR.

  . Вместо этого рекомендуется использовать обработчики ошибок для каждого context:

  - #xmlCtxtSetErrorHandler (начиная с 2.13.0)
  - #xmlTextReaderSetStructuredErrorHandler
  - #xmlXPathSetErrorHandler (с 2.13.0)
  - #xmlXIncludeSetErrorHandler (с 2.13.0)
  - #xmlSchemaSetParserStructuredErrors)
  - #xmlSchemaSetValidStructuredErrors
  - #xmlRelaxNGSetParserStructuredErrors
  - #xmlRelaxNGSetValidStructuredErrors

  Если `handler` равен NULL, обработчик ошибок деактивируется.

  Обработчик структурированных ошибок имеет приоритет над обработчиками "generic", даже над универсальными обработчиками для каждого context.

  Поскольку это локальная настройка thread, рекомендуется сбросить обработчик ошибок к значению по умолчанию после сбора интересующих вас ошибок. Чтобы получить исходные значения, вам необходимо напрямую обращаться к xmlStructuredError и xmlStructuredErrorContext, что делает эту function бесполезной.

  Для многопоточных приложений это необходимо устанавливать отдельно для каждого thread.

  </details>

  **Реализация C:** [error.c:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ferror.c&lang=ru#line-318)

  Источник: [error.c:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ferror.c&lang=ru#line-280) · [xmlerror.h:1004](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlerror.h&lang=ru#line-1004) · [Адаптер LMX: document.lm2:109738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-109738)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_5327ae164aefb627).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlThrDefSetGenericErrorFunc`](../../docs/core_catalog/bindings/document.lm2#L109710)

  Установите значение по умолчанию для каждого thread.

  **Форма вызова [`xmlThrDefSetGenericErrorFunc`](../../docs/core_catalog/bindings/document.lm2#L109710):**

  ```lm2
  document\xml\libxml2\xmlThrDefSetGenericErrorFunc(input_ctx input_handler)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарело: вызовите #xmlSetGenericErrorFunc в каждом thread.

  </details>

  **Реализация C:** [globals.c:866](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fglobals.c&lang=ru#line-866)

  Источник: [globals.c:857](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fglobals.c&lang=ru#line-857) · [xmlerror.h:1009](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlerror.h&lang=ru#line-1009) · [Адаптер LMX: document.lm2:109702](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-109702)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_688e371aa47cbe99).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlThrDefSetStructuredErrorFunc`](../../docs/core_catalog/bindings/document.lm2#L109734)

  Установите значение по умолчанию для каждого thread.

  **Форма вызова [`xmlThrDefSetStructuredErrorFunc`](../../docs/core_catalog/bindings/document.lm2#L109734):**

  ```lm2
  document\xml\libxml2\xmlThrDefSetStructuredErrorFunc(input_ctx input_handler)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарело: вызовите #xmlSetStructuredErrorFunc в каждом thread.

  </details>

  **Реализация C:** [globals.c:885](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fglobals.c&lang=ru#line-885)

  Источник: [globals.c:876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fglobals.c&lang=ru#line-876) · [xmlerror.h:1013](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlerror.h&lang=ru#line-1013) · [Адаптер LMX: document.lm2:109726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-109726)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_eff0f3893fe11c0b).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

[Все группы операторов](../operators.ru.md) · [Документы XML](document-xml.ru.md)
