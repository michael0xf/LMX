# Память, ошибки и параметры

Память, ошибки и параметры — библиотека libxml2.

[Все группы операторов](../operators.ru.md) · [Документы XML](document-xml.ru.md)

**Adapter** — метод LMX, который передаёт аргументы функции внешней библиотеки. Таблицы используют имена её параметров. [Имена полей LMX, вызов и результат adapter](../operators.ru.md#adapter-use).

Группа: `document.xml`.

| Библиотека | Справка | Adapters | Что делает |
| --- | --- | --- | --- |
| libxml2 | [Справка](../../docs/core_catalog/bindings/scientific_formats_libxml2.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L104976) | Разбор, создание и изменение XML, поиск XPath и проверка документов. |

<a id="purpose-utilities"></a>
## Память, ошибки и параметры

Словари интернируют имена, хеш-таблицы связывают ключи с данными, а обработчики ошибок передают диагностику. Объекты освобождаются тем API, которое их создало.

### Интернированные имена

| Аргументы | Назначение и использование |
| --- | --- |
| `dict`, `name`, `len`, `sub`, `prefix`, `str`, `limit` | Словарь интернированных строк, имя с длиной и необязательным префиксом. Sub задаёт родительский словарь для нового дочернего, limit ограничивает занимаемую память. |

- [`document.xml\xmlDictCleanup`](../../docs/core_catalog/bindings/document.lm2#L114371)

  function очистки

  **Форма вызова [`xmlDictCleanup`](../../docs/core_catalog/bindings/document.lm2#L114371):**

  ```lm2
  document.xml\libxml2\xmlDictCleanup()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарела: эта function не используется. Вызовите #xmlCleanupParser, чтобы освободить глобальное состояние, но увидите там предупреждения. #xmlCleanupParser следует вызывать только один раз при выходе из программы. В большинстве случаев у вас вообще нет function очистки вызовов.

  </details>

  **Реализация C:** [dict.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fdict.c&lang=ru#line-109)

  Источник: [dict.c:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fdict.c&lang=ru#line-102) · [dict.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fdict.h&lang=ru#line-75) · [LMX adapter: document.lm2:114330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-114330)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_77bac484c83577c8).

  <a id="reading-method-capi_77bac484c83577c8"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlDictCreate`](../../docs/core_catalog/bindings/document.lm2#L114537)

  Конструктор и деструктор.

  **Результат:** вновь созданный словарь или NULL, если произошла ошибка.

  **Форма вызова [`xmlDictCreate`](../../docs/core_catalog/bindings/document.lm2#L114537):**

  ```lm2
  document.xml\libxml2\xmlDictCreate()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Создать новый словарь

  </details>

  **Реализация C:** [dict.c:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fdict.c&lang=ru#line-264)

  Источник: [dict.c:258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fdict.c&lang=ru#line-258) · [dict.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fdict.h&lang=ru#line-37) · [LMX adapter: document.lm2:114530](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-114530)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_4c74524d1eb921fd).

  <a id="reading-method-capi_4c74524d1eb921fd"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlDictCreateSub`](../../docs/core_catalog/bindings/document.lm2#L115835)

  Создайте новый словарь, наследующий string из словаря read-only `sub`. При поиске string сначала ищутся в новом словаре, затем в `sub`, а если не найдены, то создаются в новом словаре.

  **Результат:** вновь созданный словарь или NULL, если произошла ошибка.

  **Форма вызова [`xmlDictCreateSub`](../../docs/core_catalog/bindings/document.lm2#L115835):**

  ```lm2
  document.xml\libxml2\xmlDictCreateSub(input_sub)
  ```

  **Реализация C:** [dict.c:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fdict.c&lang=ru#line-297)

  Источник: [dict.c:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fdict.c&lang=ru#line-287) · [dict.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fdict.h&lang=ru#line-48) · [LMX adapter: document.lm2:115827](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-115827)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_0ada64be3e683c12).

  <a id="reading-method-capi_0ada64be3e683c12"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlDictExists`](../../docs/core_catalog/bindings/document.lm2#L108995)

  Проверьте, существует ли string в словаре.

  **Результат:** внутренняя копия имени или NULL, если не найдена.

  **Форма вызова [`xmlDictExists`](../../docs/core_catalog/bindings/document.lm2#L108995):**

  ```lm2
  document.xml\libxml2\xmlDictExists(input_dict input_name input_len)
  ```

  **Реализация C:** [dict.c:869](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fdict.c&lang=ru#line-869)

  Источник: [dict.c:860](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fdict.c&lang=ru#line-860) · [dict.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fdict.h&lang=ru#line-62) · [LMX adapter: document.lm2:108984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-108984)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_4344b38b29bf944a).

  <a id="reading-method-capi_4344b38b29bf944a"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlDictFree`](../../docs/core_catalog/bindings/document.lm2#L115823)

  Освободите хэш `dict` и его содержимое. Пользовательские данные освобождаются с помощью `f`, если они предусмотрены.

  **Форма вызова [`xmlDictFree`](../../docs/core_catalog/bindings/document.lm2#L115823):**

  ```lm2
  document.xml\libxml2\xmlDictFree(input_dict)
  ```

  **Реализация C:** [dict.c:330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fdict.c&lang=ru#line-330)

  Источник: [dict.c:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fdict.c&lang=ru#line-323) · [dict.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fdict.h&lang=ru#line-52) · [LMX adapter: document.lm2:115818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-115818)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_8eacc44a6dd3ce9d).

  <a id="reading-method-capi_8eacc44a6dd3ce9d"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlDictGetUsage`](../../docs/core_catalog/bindings/document.lm2#L115814)

  Узнайте, сколько memory использует словарь для string. Добавлено в 2.9.0.

  **Результат:** количество выделенных string

  **Форма вызова [`xmlDictGetUsage`](../../docs/core_catalog/bindings/document.lm2#L115814):**

  ```lm2
  document.xml\libxml2\xmlDictGetUsage(input_dict)
  ```

  **Реализация C:** [dict.c:430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fdict.c&lang=ru#line-430)

  Источник: [dict.c:422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fdict.c&lang=ru#line-422) · [dict.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fdict.h&lang=ru#line-46) · [LMX adapter: document.lm2:115807](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-115807)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_7808f043e1e507e9).

  <a id="reading-method-capi_7808f043e1e507e9"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlDictLookup`](../../docs/core_catalog/bindings/document.lm2#L109004)

  Поиск записи в словаре.

  **Результат:** внутренняя копия string или NULL, если memory allocation не удалось.

  **Форма вызова [`xmlDictLookup`](../../docs/core_catalog/bindings/document.lm2#L109004):**

  ```lm2
  document.xml\libxml2\xmlDictLookup(input_dict input_name input_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Найдите string и добавьте ее в словарь, если она не найдена.

  </details>

  **Реализация C:** [dict.c:825](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fdict.c&lang=ru#line-825)

  Источник: [dict.c:815](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fdict.c&lang=ru#line-815) · [dict.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fdict.h&lang=ru#line-54) · [LMX adapter: document.lm2:108984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-108984)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_51bea1f72a3034e7).

  <a id="reading-method-capi_51bea1f72a3034e7"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlDictOwns`](../../docs/core_catalog/bindings/document.lm2#L108979)

  проверить, принадлежит ли string словарю

  **Результат:** 1, если истинно, 0, если ложно, и -1 в случае ошибки, -1 в случае ошибки.

  **Форма вызова [`xmlDictOwns`](../../docs/core_catalog/bindings/document.lm2#L108979):**

  ```lm2
  document.xml\libxml2\xmlDictOwns(input_dict input_str)
  ```

  **Реализация C:** [dict.c:371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fdict.c&lang=ru#line-371)

  Источник: [dict.c:362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fdict.c&lang=ru#line-362) · [dict.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fdict.h&lang=ru#line-70) · [LMX adapter: document.lm2:108970](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-108970)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_d9876cd827ac023c).

  <a id="reading-method-capi_d9876cd827ac023c"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlDictQLookup`](../../docs/core_catalog/bindings/document.lm2#L109019)

  Найдите QName `prefix:name` и добавьте его в словарь, если оно не найдено.

  **Результат:** внутренняя копия string или NULL, если memory allocation не удалось.

  **Форма вызова [`xmlDictQLookup`](../../docs/core_catalog/bindings/document.lm2#L109019):**

  ```lm2
  document.xml\libxml2\xmlDictQLookup(input_dict input_prefix input_name)
  ```

  **Реализация C:** [dict.c:889](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fdict.c&lang=ru#line-889)

  Источник: [dict.c:878](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fdict.c&lang=ru#line-878) · [dict.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fdict.h&lang=ru#line-66) · [LMX adapter: document.lm2:109009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-109009)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_21f12af44723fda1).

  <a id="reading-method-capi_21f12af44723fda1"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlDictReference`](../../docs/core_catalog/bindings/document.lm2#L115796)

  Увеличить счетчик ссылок словаря.

  **Результат:** 0 в случае успеха и -1 в случае ошибки.

  **Форма вызова [`xmlDictReference`](../../docs/core_catalog/bindings/document.lm2#L115796):**

  ```lm2
  document.xml\libxml2\xmlDictReference(input_dict)
  ```

  **Реализация C:** [dict.c:315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fdict.c&lang=ru#line-315)

  Источник: [dict.c:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fdict.c&lang=ru#line-308) · [dict.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fdict.h&lang=ru#line-50) · [LMX adapter: document.lm2:115789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-115789)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_ca831124f85d1bcd).

  <a id="reading-method-capi_ca831124f85d1bcd"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlDictSetLimit`](../../docs/core_catalog/bindings/document.lm2#L109033)

  Установить ограничение размера словаря. Добавлено в 2.9.0.

  **Результат:** предыдущий предел словаря или 0

  **Форма вызова [`xmlDictSetLimit`](../../docs/core_catalog/bindings/document.lm2#L109033):**

  ```lm2
  document.xml\libxml2\xmlDictSetLimit(input_dict input_limit)
  ```

  **Реализация C:** [dict.c:412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fdict.c&lang=ru#line-412)

  Источник: [dict.c:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fdict.c&lang=ru#line-403) · [dict.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fdict.h&lang=ru#line-43) · [LMX adapter: document.lm2:109024](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-109024)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_e5d8f7577d5b56b9).

  <a id="reading-method-capi_e5d8f7577d5b56b9"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlDictSize`](../../docs/core_catalog/bindings/document.lm2#L115803)

  Запросите количество элементов, установленных в хеше `dict`.

  **Результат:** количество элементов в словаре или -1 в случае ошибки

  **Форма вызова [`xmlDictSize`](../../docs/core_catalog/bindings/document.lm2#L115803):**

  ```lm2
  document.xml\libxml2\xmlDictSize(input_dict)
  ```

  <a id="worked-capi_dcda9fdfbccfeb9c"></a>
  **Пример на LMX · `xmlDictSize`**

  Сравним результат `xmlDictSize` с порогом 16, включая саму границу.

  ```lm2
  int:
      measured := document.xml\libxml2\xmlDictSize(dict), atLeast16 := measured >= 16
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  **Реализация C:** [dict.c:395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fdict.c&lang=ru#line-395)

  Источник: [dict.c:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fdict.c&lang=ru#line-387) · [dict.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fdict.h&lang=ru#line-73) · [LMX adapter: document.lm2:115789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-115789)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_dcda9fdfbccfeb9c).

  <a id="reading-method-capi_dcda9fdfbccfeb9c"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

### Хеш-таблицы

| Аргументы | Назначение и использование |
| --- | --- |
| `hash`, `name`, `name2`, `userdata`, `name3`, `dealloc`, `data`, `scan` | Хеш-таблица с составным ключом из одного–трёх имён и значением. Scan/dealloc/copy задают обход, освобождение и копирование значений. |

- [`document.xml\xmlHashAdd`](../../docs/core_catalog/bindings/document.lm2#L110032)

  Добавьте новую запись в hash table.

  **Результат:** 1 в случае успеха, 0, если запись существует, и -1 в случае ошибки.

  **Форма вызова [`xmlHashAdd`](../../docs/core_catalog/bindings/document.lm2#L110032):**

  ```lm2
  document.xml\libxml2\xmlHashAdd(input_hash input_name input_userdata)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Добавьте запись hash table. Если запись с этим ключом уже существует, payload не будут обновлены и будет возвращен 0. Это return value нельзя отличить от ошибок нехватки memory, поэтому эту function следует использовать с осторожностью.

  с: 2.13.0

  </details>

  **Реализация C:** [hash.c:610](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=ru#line-610)

  Источник: [hash.c:596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=ru#line-596) · [hash.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fhash.h&lang=ru#line-106) · [LMX adapter: document.lm2:110021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-110021)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_e98aeac219b9fa05).

  <a id="reading-method-capi_e98aeac219b9fa05"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlHashAdd2`](../../docs/core_catalog/bindings/document.lm2#L110108)

  Добавьте запись hash table с двумя string в качестве ключа.

  **Результат:** 1 в случае успеха, 0, если запись существует, и -1 в случае ошибки.

  **Форма вызова [`xmlHashAdd2`](../../docs/core_catalog/bindings/document.lm2#L110108):**

  ```lm2
  document.xml\libxml2\xmlHashAdd2(input_hash input_name input_name2 input_userdata)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  См. #xmlHashAdd.

  с: 2.13.0

  </details>

  **Реализация C:** [hash.c:628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=ru#line-628)

  Источник: [hash.c:614](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=ru#line-614) · [hash.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fhash.h&lang=ru#line-123) · [LMX adapter: document.lm2:110096](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-110096)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_e4a686026d4b57ed).

  <a id="reading-method-capi_e4a686026d4b57ed"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlHashAdd3`](../../docs/core_catalog/bindings/document.lm2#L110283)

  Добавьте запись hash table с тремя string в качестве ключа.

  **Результат:** 1 в случае успеха, 0, если запись существует, и -1 в случае ошибки.

  **Форма вызова [`xmlHashAdd3`](../../docs/core_catalog/bindings/document.lm2#L110283):**

  ```lm2
  document.xml\libxml2\xmlHashAdd3(input_hash input_name input_name2 input_name3 input_userdata)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  См. #xmlHashAdd.

  с: 2.13.0

  </details>

  **Реализация C:** [hash.c:648](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=ru#line-648)

  Источник: [hash.c:633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=ru#line-633) · [hash.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fhash.h&lang=ru#line-139) · [LMX adapter: document.lm2:110270](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-110270)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_172df206d7790fe2).

  <a id="reading-method-capi_172df206d7790fe2"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlHashAddEntry`](../../docs/core_catalog/bindings/document.lm2#L110043)

  Добавьте запись hash table. Если запись с этим ключом уже существует, payload не будут обновлены и будет возвращен -1. Это return value нельзя отличить от ошибок нехватки memory, поэтому эту function следует использовать с осторожностью.

  **Результат:** 0 в случае успеха и -1 в случае ошибки.

  **Форма вызова [`xmlHashAddEntry`](../../docs/core_catalog/bindings/document.lm2#L110043):**

  ```lm2
  document.xml\libxml2\xmlHashAddEntry(input_hash input_name input_userdata)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Эта function не позволяет отличить ошибки malloc от существующих записей. Вместо этого используйте #xmlHashAdd.

  </details>

  **Реализация C:** [hash.c:669](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=ru#line-669)

  Источник: [hash.c:654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=ru#line-654) · [hash.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fhash.h&lang=ru#line-114) · [LMX adapter: document.lm2:110021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-110021)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_574834059f679550).

  <a id="reading-method-capi_574834059f679550"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlHashAddEntry2`](../../docs/core_catalog/bindings/document.lm2#L110118)

  Добавьте запись hash table с двумя string в качестве ключа.

  **Результат:** 0 в случае успеха и -1 в случае ошибки.

  **Форма вызова [`xmlHashAddEntry2`](../../docs/core_catalog/bindings/document.lm2#L110118):**

  ```lm2
  document.xml\libxml2\xmlHashAddEntry2(input_hash input_name input_name2 input_userdata)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  См. #xmlHashAddEntry.

  </details>

  **Реализация C:** [hash.c:692](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=ru#line-692)

  Источник: [hash.c:680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=ru#line-680) · [hash.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fhash.h&lang=ru#line-128) · [LMX adapter: document.lm2:110096](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-110096)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_5df800638bc2afc4).

  <a id="reading-method-capi_5df800638bc2afc4"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlHashAddEntry3`](../../docs/core_catalog/bindings/document.lm2#L110294)

  Добавьте запись hash table с тремя string в качестве ключа.

  **Результат:** 0 в случае успеха и -1 в случае ошибки.

  **Форма вызова [`xmlHashAddEntry3`](../../docs/core_catalog/bindings/document.lm2#L110294):**

  ```lm2
  document.xml\libxml2\xmlHashAddEntry3(input_hash input_name input_name2 input_name3 input_userdata)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  См. #xmlHashAddEntry.

  </details>

  **Реализация C:** [hash.c:717](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=ru#line-717)

  Источник: [hash.c:704](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=ru#line-704) · [hash.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fhash.h&lang=ru#line-145) · [LMX adapter: document.lm2:110270](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-110270)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_341c4269c8e5b101).

  <a id="reading-method-capi_341c4269c8e5b101"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlHashCopy`](../../docs/core_catalog/bindings/document.lm2#L110340)

  **Результат:** новую таблицу или NULL, если memory allocation не удалось.

  **Форма вызова [`xmlHashCopy`](../../docs/core_catalog/bindings/document.lm2#L110340):**

  ```lm2
  document.xml\libxml2\xmlHashCopy(input_hash input_copy)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарело: утечка memory в случае ошибки.

  Скопируйте hash table, используя `copy` для копирования payload.

  </details>

  **Реализация C:** [hash.c:1161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=ru#line-1161)

  Источник: [hash.c:1150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=ru#line-1150) · [hash.h:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fhash.h&lang=ru#line-219) · [LMX adapter: document.lm2:110332](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-110332)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_f1e05033c9bfb69f).

  <a id="reading-method-capi_f1e05033c9bfb69f"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlHashCopySafe`](../../docs/core_catalog/bindings/document.lm2#L110357)

  Помощники.

  **Результат:** новую таблицу или NULL, если memory allocation не удалось.

  **Форма вызова [`xmlHashCopySafe`](../../docs/core_catalog/bindings/document.lm2#L110357):**

  ```lm2
  document.xml\libxml2\xmlHashCopySafe(input_hash input_copy input_dealloc)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  с: 2.13.0

  </details>

  **Реализация C:** [hash.c:1110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=ru#line-1110)

  Источник: [hash.c:1098](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=ru#line-1098) · [hash.h:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fhash.h&lang=ru#line-211) · [LMX adapter: document.lm2:110345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-110345)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_771a8c8a7c48a0f2).

  <a id="reading-method-capi_771a8c8a7c48a0f2"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlHashCreate`](../../docs/core_catalog/bindings/document.lm2#L105713)

  Конструктор и деструктор.

  **Результат:** вновь созданный object или NULL, если memory allocation не удалось.

  **Форма вызова [`xmlHashCreate`](../../docs/core_catalog/bindings/document.lm2#L105713):**

  ```lm2
  document.xml\libxml2\xmlHashCreate(input_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Создайте новую hash table. Установите размер равным нулю, если количество записей невозможно оценить.

  </details>

  **Реализация C:** [hash.c:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=ru#line-158)

  Источник: [hash.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=ru#line-150) · [hash.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fhash.h&lang=ru#line-91) · [LMX adapter: document.lm2:105706](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105706)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_71fbdccae17b3fd1).

  <a id="reading-method-capi_71fbdccae17b3fd1"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlHashCreateDict`](../../docs/core_catalog/bindings/document.lm2#L106604)

  Создайте новую hash table, поддерживаемую словарем. Это может значительно сократить использование ресурсов, если большинство ключей, передаваемых function API, происходят из этого словаря.

  **Результат:** вновь созданный object или NULL, если memory allocation не удалось.

  **Форма вызова [`xmlHashCreateDict`](../../docs/core_catalog/bindings/document.lm2#L106604):**

  ```lm2
  document.xml\libxml2\xmlHashCreateDict(input_size input_dict)
  ```

  **Реализация C:** [hash.c:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=ru#line-205)

  Источник: [hash.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=ru#line-195) · [hash.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fhash.h&lang=ru#line-97) · [LMX adapter: document.lm2:106594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-106594)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_92d7f3499865ad62).

  <a id="reading-method-capi_92d7f3499865ad62"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlHashDefaultDeallocator`](../../docs/core_catalog/bindings/document.lm2#L107011)

  **Форма вызова [`xmlHashDefaultDeallocator`](../../docs/core_catalog/bindings/document.lm2#L107011):**

  ```lm2
  document.xml\libxml2\xmlHashDefaultDeallocator(input_entry input_name)
  ```

  **Реализация C:** [hash.c:592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=ru#line-592)

  Источник: [hash.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fhash.h&lang=ru#line-103) · [LMX adapter: document.lm2:107005](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-107005)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_6c2a50b0c1ac33f0).

  <a id="reading-method-capi_6c2a50b0c1ac33f0"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlHashFree`](../../docs/core_catalog/bindings/document.lm2#L110369)

  Освободите хеш и его содержимое. payload освобождается с помощью `dealloc`, если она предусмотрена.

  **Форма вызова [`xmlHashFree`](../../docs/core_catalog/bindings/document.lm2#L110369):**

  ```lm2
  document.xml\libxml2\xmlHashFree(input_hash input_dealloc)
  ```

  **Реализация C:** [hash.c:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=ru#line-224)

  Источник: [hash.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=ru#line-216) · [hash.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fhash.h&lang=ru#line-100) · [LMX adapter: document.lm2:110362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-110362)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_a5a40e0fe0ef99eb).

  <a id="reading-method-capi_a5a40e0fe0ef99eb"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlHashLookup`](../../docs/core_catalog/bindings/document.lm2#L110016)

  Получите payload.

  **Результат:** pointer на payload или NULL, если запись не найдена.

  **Форма вызова [`xmlHashLookup`](../../docs/core_catalog/bindings/document.lm2#L110016):**

  ```lm2
  document.xml\libxml2\xmlHashLookup(input_hash input_name)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Найдите запись, указанную `key`.

  </details>

  **Реализация C:** [hash.c:811](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=ru#line-811)

  Источник: [hash.c:803](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=ru#line-803) · [hash.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fhash.h&lang=ru#line-177) · [LMX adapter: document.lm2:110007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-110007)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_95bfb46660a7642e).

  <a id="reading-method-capi_95bfb46660a7642e"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlHashLookup2`](../../docs/core_catalog/bindings/document.lm2#L110077)

  Найдите payload, указанную в файле (`key`, `key2`) tuple.

  **Результат:** pointer на payload или NULL, если запись не найдена.

  **Форма вызова [`xmlHashLookup2`](../../docs/core_catalog/bindings/document.lm2#L110077):**

  ```lm2
  document.xml\libxml2\xmlHashLookup2(input_hash input_name input_name2)
  ```

  **Реализация C:** [hash.c:824](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=ru#line-824)

  Источник: [hash.c:815](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=ru#line-815) · [hash.h:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fhash.h&lang=ru#line-184) · [LMX adapter: document.lm2:110067](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-110067)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_080778255b48bea0).

  <a id="reading-method-capi_080778255b48bea0"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlHashLookup3`](../../docs/core_catalog/bindings/document.lm2#L110265)

  Найдите payload, указанную в файле (`key`, `key2`, `key3`) tuple.

  **Результат:** pointer на payload или NULL, если запись не найдена.

  **Форма вызова [`xmlHashLookup3`](../../docs/core_catalog/bindings/document.lm2#L110265):**

  ```lm2
  document.xml\libxml2\xmlHashLookup3(input_hash input_name input_name2 input_name3)
  ```

  **Реализация C:** [hash.c:870](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=ru#line-870)

  Источник: [hash.c:860](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=ru#line-860) · [hash.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fhash.h&lang=ru#line-188) · [LMX adapter: document.lm2:110254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-110254)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_84cafdb671adc108).

  <a id="reading-method-capi_84cafdb671adc108"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlHashQLookup`](../../docs/core_catalog/bindings/document.lm2#L110091)

  Найдите payload, указанную QName `prefix:name` или `name`.

  **Результат:** pointer на payload или NULL, если запись не найдена.

  **Форма вызова [`xmlHashQLookup`](../../docs/core_catalog/bindings/document.lm2#L110091):**

  ```lm2
  document.xml\libxml2\xmlHashQLookup(input_hash input_prefix input_name)
  ```

  **Реализация C:** [hash.c:838](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=ru#line-838)

  Источник: [hash.c:829](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=ru#line-829) · [hash.h:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fhash.h&lang=ru#line-193) · [LMX adapter: document.lm2:110081](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-110081)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_2e2ce14033ca1f69).

  <a id="reading-method-capi_2e2ce14033ca1f69"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlHashQLookup2`](../../docs/core_catalog/bindings/document.lm2#L110154)

  Найдите payload, указанную кортежем QNames.

  **Результат:** pointer на payload или NULL, если запись не найдена.

  **Форма вызова [`xmlHashQLookup2`](../../docs/core_catalog/bindings/document.lm2#L110154):**

  ```lm2
  document.xml\libxml2\xmlHashQLookup2(input_hash input_prefix input_name input_prefix2 input_name2)
  ```

  **Реализация C:** [hash.c:854](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=ru#line-854)

  Источник: [hash.c:843](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=ru#line-843) · [hash.h:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fhash.h&lang=ru#line-197) · [LMX adapter: document.lm2:110142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-110142)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_46be4481bd4c4bff).

  <a id="reading-method-capi_46be4481bd4c4bff"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlHashQLookup3`](../../docs/core_catalog/bindings/document.lm2#L110210)

  Найдите payload, указанную кортежем QNames.

  **Результат:** pointer на payload или NULL, если запись не найдена.

  **Форма вызова [`xmlHashQLookup3`](../../docs/core_catalog/bindings/document.lm2#L110210):**

  ```lm2
  document.xml\libxml2\xmlHashQLookup3(input_hash input_prefix input_name input_prefix2 input_name2 input_prefix3 input_name3)
  ```

  **Реализация C:** [hash.c:899](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=ru#line-899)

  Источник: [hash.c:885](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=ru#line-885) · [hash.h:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fhash.h&lang=ru#line-203) · [LMX adapter: document.lm2:110196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-110196)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_ebfc0c6d2a15d6c7).

  <a id="reading-method-capi_ebfc0c6d2a15d6c7"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlHashRemoveEntry`](../../docs/core_catalog/bindings/document.lm2#L110327)

  Удалить запись из hash table.

  **Результат:** 0 в случае успеха и -1, если запись не найдена.

  **Форма вызова [`xmlHashRemoveEntry`](../../docs/core_catalog/bindings/document.lm2#L110327):**

  ```lm2
  document.xml\libxml2\xmlHashRemoveEntry(input_hash input_name input_dealloc)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Найдите запись, указанную `key`, и удалите ее из hash table.
  payload будет освобождена с помощью `dealloc`.

  </details>

  **Реализация C:** [hash.c:1188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=ru#line-1188)

  Источник: [hash.c:1179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=ru#line-1179) · [hash.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fhash.h&lang=ru#line-158) · [LMX adapter: document.lm2:110316](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-110316)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_aa5991c1f2fc9169).

  <a id="reading-method-capi_aa5991c1f2fc9169"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlHashRemoveEntry2`](../../docs/core_catalog/bindings/document.lm2#L110311)

  Удалите запись с двумя string в качестве ключа.

  **Результат:** 0 в случае успеха и -1 в случае ошибки.

  **Форма вызова [`xmlHashRemoveEntry2`](../../docs/core_catalog/bindings/document.lm2#L110311):**

  ```lm2
  document.xml\libxml2\xmlHashRemoveEntry2(input_hash input_name input_name2 input_dealloc)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  См. #xmlHashRemoveEntry.

  </details>

  **Реализация C:** [hash.c:1205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=ru#line-1205)

  Источник: [hash.c:1193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=ru#line-1193) · [hash.h:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fhash.h&lang=ru#line-166) · [LMX adapter: document.lm2:110299](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-110299)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_717f924e298fc815).

  <a id="reading-method-capi_717f924e298fc815"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlHashRemoveEntry3`](../../docs/core_catalog/bindings/document.lm2#L110191)

  Удалите запись с тремя string в качестве ключа.

  **Результат:** 0 в случае успеха и -1 в случае ошибки.

  **Форма вызова [`xmlHashRemoveEntry3`](../../docs/core_catalog/bindings/document.lm2#L110191):**

  ```lm2
  document.xml\libxml2\xmlHashRemoveEntry3(input_hash input_name input_name2 input_name3 input_dealloc)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  См. #xmlHashRemoveEntry.

  </details>

  **Реализация C:** [hash.c:1224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=ru#line-1224)

  Источник: [hash.c:1210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=ru#line-1210) · [hash.h:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fhash.h&lang=ru#line-171) · [LMX adapter: document.lm2:110178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-110178)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_fe3fe45814e7141d).

  <a id="reading-method-capi_fe3fe45814e7141d"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlHashScan`](../../docs/core_catalog/bindings/document.lm2#L110397)

  Сканируйте хэш `table` и примените `scan` к каждому значению.

  **Форма вызова [`xmlHashScan`](../../docs/core_catalog/bindings/document.lm2#L110397):**

  ```lm2
  document.xml\libxml2\xmlHashScan(input_hash input_scan input_data)
  ```

  **Реализация C:** [hash.c:959](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=ru#line-959)

  Источник: [hash.c:951](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=ru#line-951) · [hash.h:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fhash.h&lang=ru#line-224) · [LMX adapter: document.lm2:110388](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-110388)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_e0083b1af1cf559f).

  <a id="reading-method-capi_e0083b1af1cf559f"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlHashScan3`](../../docs/core_catalog/bindings/document.lm2#L110229)

  Отсканируйте хэш `table` и примените `scan` к каждому совпадению значений (`key`, `key2`, `key3`) tuple). Если один из ключей имеет значение null, сравнение считается совпадающим.

  **Форма вызова [`xmlHashScan3`](../../docs/core_catalog/bindings/document.lm2#L110229):**

  ```lm2
  document.xml\libxml2\xmlHashScan3(input_hash input_name input_name2 input_name3 input_scan input_data)
  ```

  **Реализация C:** [hash.c:1028](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=ru#line-1028)

  Источник: [hash.c:1015](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=ru#line-1015) · [hash.h:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fhash.h&lang=ru#line-228) · [LMX adapter: document.lm2:110215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-110215)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_e51f3242a0b0f433).

  <a id="reading-method-capi_e51f3242a0b0f433"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlHashScanFull`](../../docs/core_catalog/bindings/document.lm2#L110383)

  Сканируйте хэш `table` и примените `scan` к каждому значению.

  **Форма вызова [`xmlHashScanFull`](../../docs/core_catalog/bindings/document.lm2#L110383):**

  ```lm2
  document.xml\libxml2\xmlHashScanFull(input_hash input_scan input_data)
  ```

  **Реализация C:** [hash.c:974](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=ru#line-974)

  Источник: [hash.c:966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=ru#line-966) · [hash.h:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fhash.h&lang=ru#line-235) · [LMX adapter: document.lm2:110374](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-110374)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_065a7c0b414d554e).

  <a id="reading-method-capi_065a7c0b414d554e"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlHashScanFull3`](../../docs/core_catalog/bindings/document.lm2#L110173)

  Отсканируйте хэш `table` и примените `scan` к каждому совпадению значений (`key`, `key2`, `key3`) tuple). Если один из ключей имеет значение null, сравнение считается совпадающим.

  **Форма вызова [`xmlHashScanFull3`](../../docs/core_catalog/bindings/document.lm2#L110173):**

  ```lm2
  document.xml\libxml2\xmlHashScanFull3(input_hash input_name input_name2 input_name3 input_scan input_data)
  ```

  **Реализация C:** [hash.c:1050](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=ru#line-1050)

  Источник: [hash.c:1037](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=ru#line-1037) · [hash.h:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fhash.h&lang=ru#line-239) · [LMX adapter: document.lm2:110159](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-110159)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_e148024f064e89dc).

  <a id="reading-method-capi_e148024f064e89dc"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlHashSize`](../../docs/core_catalog/bindings/document.lm2#L116030)

  Запросите количество элементов в hash table.

  **Результат:** количество элементов в hash table или -1 в случае ошибки.

  **Форма вызова [`xmlHashSize`](../../docs/core_catalog/bindings/document.lm2#L116030):**

  ```lm2
  document.xml\libxml2\xmlHashSize(input_hash)
  ```

  <a id="worked-capi_b9bfdc7ea780998a"></a>
  **Пример на LMX · `xmlHashSize`**

  Сравним результат `xmlHashSize` с порогом 16, включая саму границу.

  ```lm2
  int:
      measured := document.xml\libxml2\xmlHashSize(hash), atLeast16 := measured >= 16
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  **Реализация C:** [hash.c:1173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=ru#line-1173)

  Источник: [hash.c:1165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=ru#line-1165) · [hash.h:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fhash.h&lang=ru#line-222) · [LMX adapter: document.lm2:116023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-116023)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_b9bfdc7ea780998a).

  <a id="reading-method-capi_b9bfdc7ea780998a"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlHashUpdateEntry`](../../docs/core_catalog/bindings/document.lm2#L110062)

  Добавьте запись hash table. Если запись с этим ключом уже существует, старая payload будет освобождена и обновлена ​​новым значением.

  **Результат:** 0 в случае успеха, -1, если memory allocation не удалось.

  **Форма вызова [`xmlHashUpdateEntry`](../../docs/core_catalog/bindings/document.lm2#L110062):**

  ```lm2
  document.xml\libxml2\xmlHashUpdateEntry(input_hash input_name input_userdata input_dealloc)
  ```

  **Реализация C:** [hash.c:741](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=ru#line-741)

  Источник: [hash.c:730](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=ru#line-730) · [hash.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fhash.h&lang=ru#line-118) · [LMX adapter: document.lm2:110048](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-110048)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_ff190d810b3faf79).

  <a id="reading-method-capi_ff190d810b3faf79"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlHashUpdateEntry2`](../../docs/core_catalog/bindings/document.lm2#L110137)

  Добавьте запись hash table с двумя string в качестве ключа.

  **Результат:** 0 в случае успеха и -1 в случае ошибки.

  **Форма вызова [`xmlHashUpdateEntry2`](../../docs/core_catalog/bindings/document.lm2#L110137):**

  ```lm2
  document.xml\libxml2\xmlHashUpdateEntry2(input_hash input_name input_name2 input_userdata input_dealloc)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  См. #xmlHashUpdateEntry.

  </details>

  **Реализация C:** [hash.c:765](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=ru#line-765)

  Источник: [hash.c:752](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=ru#line-752) · [hash.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fhash.h&lang=ru#line-133) · [LMX adapter: document.lm2:110123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-110123)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_7ac8310bc4afbc4b).

  <a id="reading-method-capi_7ac8310bc4afbc4b"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlHashUpdateEntry3`](../../docs/core_catalog/bindings/document.lm2#L110249)

  Добавьте запись hash table с тремя string в качестве ключа.

  **Результат:** 0 в случае успеха и -1 в случае ошибки.

  **Форма вызова [`xmlHashUpdateEntry3`](../../docs/core_catalog/bindings/document.lm2#L110249):**

  ```lm2
  document.xml\libxml2\xmlHashUpdateEntry3(input_hash input_name input_name2 input_name3 input_userdata input_dealloc)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  См. #xmlHashUpdateEntry.

  </details>

  **Реализация C:** [hash.c:791](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=ru#line-791)

  Источник: [hash.c:777](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=ru#line-777) · [hash.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fhash.h&lang=ru#line-151) · [LMX adapter: document.lm2:110234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-110234)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_d2dd3ccb95d21b34).

  <a id="reading-method-capi_d2dd3ccb95d21b34"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

### Выделение и учёт памяти

| Аргументы | Назначение и использование |
| --- | --- |
| `size`, `ptr`, `freeFunc`, `mallocFunc`, `reallocFunc`, `strdupFunc`, `file`, `line` | Размер/адрес выделения и согласованный набор аллокаторов. File/line задают место выделения для учёта памяти. |

- [`document.xml\xmlCleanupMemory`](../../docs/core_catalog/bindings/document.lm2#L114354)

  Очистка слоя memory.

  **Форма вызова [`xmlCleanupMemory`](../../docs/core_catalog/bindings/document.lm2#L114354):**

  ```lm2
  document.xml\libxml2\xmlCleanupMemory()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарела: эта function не используется. Вызовите #xmlCleanupParser, чтобы освободить глобальное состояние, но увидите там предупреждения. #xmlCleanupParser следует вызывать только один раз при выходе из программы. В большинстве случаев у вас вообще нет function очистки вызовов.

  </details>

  **Реализация C:** [xmlmemory.c:417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlmemory.c&lang=ru#line-417)

  Источник: [xmlmemory.c:410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlmemory.c&lang=ru#line-410) · [xmlmemory.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlmemory.h&lang=ru#line-150) · [LMX adapter: document.lm2:114330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-114330)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_01424376bd35b49c).

  <a id="reading-method-capi_01424376bd35b49c"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlGcMemGet`](../../docs/core_catalog/bindings/document.lm2#L109984)

  Предоставляет набор function доступа к memory, которые используются в настоящее время. mallocAtomicFunc специализируется на распределении atomic блоков (т. е. областей, полезных для memory allocator со сборкой мусора).

  **Результат:** 0 об успехе

  **Форма вызова [`xmlGcMemGet`](../../docs/core_catalog/bindings/document.lm2#L109984):**

  ```lm2
  document.xml\libxml2\xmlGcMemGet(input_freeFunc input_mallocFunc input_mallocAtomicFunc input_reallocFunc input_strdupFunc)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарел: используйте #xmlMemGet.

  </details>

  **Реализация C:** [xmlmemory.c:544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlmemory.c&lang=ru#line-544)

  Источник: [xmlmemory.c:529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlmemory.c&lang=ru#line-529) · [xmlmemory.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlmemory.h&lang=ru#line-137) · [LMX adapter: document.lm2:109969](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-109969)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_e243184961eda2a2).

  <a id="reading-method-capi_e243184961eda2a2"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlGcMemSetup`](../../docs/core_catalog/bindings/document.lm2#L114128)

  Переопределить function доступа к memory по умолчанию, добавив новый набор. Эту function необходимо вызывать перед любыми другими процедурами libxml! mallocAtomicFunc специализируется на распределении atomic блоков (т. е. областей, полезных для memory allocator со сборкой мусора).

  **Результат:** 0 об успехе

  **Форма вызова [`xmlGcMemSetup`](../../docs/core_catalog/bindings/document.lm2#L114128):**

  ```lm2
  document.xml\libxml2\xmlGcMemSetup(input_freeFunc input_mallocFunc input_mallocAtomicFunc input_reallocFunc input_strdupFunc)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарел: используйте #xmlMemSetup.

  Должно ли это быть заблокировано, если какие-то выделения уже были сделаны?

  </details>

  **Реализация C:** [xmlmemory.c:508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlmemory.c&lang=ru#line-508)

  Источник: [xmlmemory.c:489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlmemory.c&lang=ru#line-489) · [xmlmemory.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlmemory.h&lang=ru#line-130) · [LMX adapter: document.lm2:114112](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-114112)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_38cc8fbce8220f1f).

  <a id="reading-method-capi_38cc8fbce8220f1f"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlInitMemory`](../../docs/core_catalog/bindings/document.lm2#L114320)

  Инициализация слоя memory.

  **Результат:** 0.

  **Форма вызова [`xmlInitMemory`](../../docs/core_catalog/bindings/document.lm2#L114320):**

  ```lm2
  document.xml\libxml2\xmlInitMemory()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарел: псевдоним #xmlInitParser.

  </details>

  **Реализация C:** [xmlmemory.c:397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlmemory.c&lang=ru#line-397)

  Источник: [xmlmemory.c:391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlmemory.c&lang=ru#line-391) · [xmlmemory.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlmemory.h&lang=ru#line-143) · [LMX adapter: document.lm2:114299](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-114299)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_2813001eb4d3ea17).

  <a id="reading-method-capi_2813001eb4d3ea17"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlMallocAtomicLoc`](../../docs/core_catalog/bindings/document.lm2#L114058)

  **Форма вызова [`xmlMallocAtomicLoc`](../../docs/core_catalog/bindings/document.lm2#L114058):**

  ```lm2
  document.xml\libxml2\xmlMallocAtomicLoc(input_size input_file input_line)
  ```

  **Реализация C:** [xmlmemory.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlmemory.c&lang=ru#line-82)

  Источник: [xmlmemory.h:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlmemory.h&lang=ru#line-193) · [LMX adapter: document.lm2:114049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-114049)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_7f0c7a33cf0352c7).

  <a id="reading-method-capi_7f0c7a33cf0352c7"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlMallocLoc`](../../docs/core_catalog/bindings/document.lm2#L114065)

  **Форма вызова [`xmlMallocLoc`](../../docs/core_catalog/bindings/document.lm2#L114065):**

  ```lm2
  document.xml\libxml2\xmlMallocLoc(input_size input_file input_line)
  ```

  **Реализация C:** [xmlmemory.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlmemory.c&lang=ru#line-67)

  Источник: [xmlmemory.h:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlmemory.h&lang=ru#line-187) · [LMX adapter: document.lm2:114049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-114049)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_0d5822a6d3ccbc5b).

  <a id="reading-method-capi_0d5822a6d3ccbc5b"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlMemBlocks`](../../docs/core_catalog/bindings/document.lm2#L114446)

  Предоставляет количество областей memory, выделенных в данный момент.

  **Результат:** int, представляющий количество блоков

  **Форма вызова [`xmlMemBlocks`](../../docs/core_catalog/bindings/document.lm2#L114446):**

  ```lm2
  document.xml\libxml2\xmlMemBlocks()
  ```

  **Реализация C:** [xmlmemory.c:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlmemory.c&lang=ru#line-300)

  Источник: [xmlmemory.c:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlmemory.c&lang=ru#line-293) · [xmlmemory.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlmemory.h&lang=ru#line-164) · [LMX adapter: document.lm2:114431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-114431)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_7a6f2fef2d2e026c).

  <a id="reading-method-capi_7a6f2fef2d2e026c"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlMemDisplay`](../../docs/core_catalog/bindings/document.lm2#L114883)

  **Форма вызова [`xmlMemDisplay`](../../docs/core_catalog/bindings/document.lm2#L114883):**

  ```lm2
  document.xml\libxml2\xmlMemDisplay(input_fp)
  ```

  **Реализация C:** [xmlmemory.c:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlmemory.c&lang=ru#line-324)

  Источник: [xmlmemory.h:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlmemory.h&lang=ru#line-167) · [LMX adapter: document.lm2:114878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-114878)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_bb161ff40b106261).

  <a id="reading-method-capi_bb161ff40b106261"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlMemDisplayLast`](../../docs/core_catalog/bindings/document.lm2#L106642)

  **Форма вызова [`xmlMemDisplayLast`](../../docs/core_catalog/bindings/document.lm2#L106642):**

  ```lm2
  document.xml\libxml2\xmlMemDisplayLast(input_fp input_nbBytes)
  ```

  **Реализация C:** [xmlmemory.c:315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlmemory.c&lang=ru#line-315)

  Источник: [xmlmemory.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlmemory.h&lang=ru#line-170) · [LMX adapter: document.lm2:106635](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-106635)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_6c7fdb579a54caa7).

  <a id="reading-method-capi_6c7fdb579a54caa7"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlMemFree`](../../docs/core_catalog/bindings/document.lm2#L114873)

  эквивалент free() с проверкой ошибок.

  **Форма вызова [`xmlMemFree`](../../docs/core_catalog/bindings/document.lm2#L114873):**

  ```lm2
  document.xml\libxml2\xmlMemFree(input_ptr)
  ```

  **Реализация C:** [xmlmemory.c:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlmemory.c&lang=ru#line-185)

  Источник: [xmlmemory.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlmemory.c&lang=ru#line-179) · [xmlmemory.h:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlmemory.h&lang=ru#line-182) · [LMX adapter: document.lm2:114868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-114868)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_813ea9d5d61cb980).

  <a id="reading-method-capi_813ea9d5d61cb980"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlMemGet`](../../docs/core_catalog/bindings/document.lm2#L110002)

  Предоставляет function доступа к memory, которые используются в данный момент.

  **Результат:** 0 об успехе

  **Форма вызова [`xmlMemGet`](../../docs/core_catalog/bindings/document.lm2#L110002):**

  ```lm2
  document.xml\libxml2\xmlMemGet(input_freeFunc input_mallocFunc input_reallocFunc input_strdupFunc)
  ```

  **Реализация C:** [xmlmemory.c:480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlmemory.c&lang=ru#line-480)

  Источник: [xmlmemory.c:470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlmemory.c&lang=ru#line-470) · [xmlmemory.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlmemory.h&lang=ru#line-124) · [LMX adapter: document.lm2:109989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-109989)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_b4f15af6e4d1b62b).

  <a id="reading-method-capi_b4f15af6e4d1b62b"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlMemMalloc`](../../docs/core_catalog/bindings/document.lm2#L117801)

  эквивалент malloc() с регистрацией информации о распределении.

  **Результат:** pointer на выделенную область или NULL в случае нехватки memory.

  **Форма вызова [`xmlMemMalloc`](../../docs/core_catalog/bindings/document.lm2#L117801):**

  ```lm2
  document.xml\libxml2\xmlMemMalloc(input_size)
  ```

  **Реализация C:** [xmlmemory.c:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlmemory.c&lang=ru#line-95)

  Источник: [xmlmemory.c:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlmemory.c&lang=ru#line-88) · [xmlmemory.h:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlmemory.h&lang=ru#line-178) · [LMX adapter: document.lm2:117794](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-117794)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_5134e70d49ea3c32).

  <a id="reading-method-capi_5134e70d49ea3c32"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlMemRealloc`](../../docs/core_catalog/bindings/document.lm2#L107277)

  эквивалент realloc() с регистрацией информации о распределении.

  **Результат:** pointer на выделенную область или NULL в случае нехватки memory.

  **Форма вызова [`xmlMemRealloc`](../../docs/core_catalog/bindings/document.lm2#L107277):**

  ```lm2
  document.xml\libxml2\xmlMemRealloc(input_ptr input_size)
  ```

  **Реализация C:** [xmlmemory.c:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlmemory.c&lang=ru#line-142)

  Источник: [xmlmemory.c:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlmemory.c&lang=ru#line-134) · [xmlmemory.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlmemory.h&lang=ru#line-180) · [LMX adapter: document.lm2:107268](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-107268)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_45796312e8a24ef2).

  <a id="reading-method-capi_45796312e8a24ef2"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlMemSetup`](../../docs/core_catalog/bindings/document.lm2#L114147)

  Способ перегрузки существующих function. function xmlGc имеет дополнительную запись для распределения atomic блоков, полезную для memory allocator со сборкой мусора.

  **Результат:** 0 об успехе

  **Форма вызова [`xmlMemSetup`](../../docs/core_catalog/bindings/document.lm2#L114147):**

  ```lm2
  document.xml\libxml2\xmlMemSetup(input_freeFunc input_mallocFunc input_reallocFunc input_strdupFunc)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Переопределить function доступа к memory по умолчанию, добавив новый набор. Эту function необходимо вызывать перед любыми другими процедурами libxml!

  Должно ли это быть заблокировано, если какие-то выделения уже были сделаны?

  </details>

  **Реализация C:** [xmlmemory.c:452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlmemory.c&lang=ru#line-452)

  Источник: [xmlmemory.c:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlmemory.c&lang=ru#line-438) · [xmlmemory.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlmemory.h&lang=ru#line-113) · [LMX adapter: document.lm2:114133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-114133)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_16575edb95920a18).

  <a id="reading-method-capi_16575edb95920a18"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlMemShow`](../../docs/core_catalog/bindings/document.lm2#L106630)

  **Форма вызова [`xmlMemShow`](../../docs/core_catalog/bindings/document.lm2#L106630):**

  ```lm2
  document.xml\libxml2\xmlMemShow(input_fp input_nr)
  ```

  **Реализация C:** [xmlmemory.c:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlmemory.c&lang=ru#line-334)

  Источник: [xmlmemory.h:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlmemory.h&lang=ru#line-173) · [LMX adapter: document.lm2:106623](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-106623)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_efa75a0fe7dba515).

  <a id="reading-method-capi_efa75a0fe7dba515"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlMemSize`](../../docs/core_catalog/bindings/document.lm2#L114864)

  Они специфичны для оболочки отладочной memory XML.

  **Результат:** размер memory allocation.

  **Форма вызова [`xmlMemSize`](../../docs/core_catalog/bindings/document.lm2#L114864):**

  ```lm2
  document.xml\libxml2\xmlMemSize(input_ptr)
  ```

  <a id="worked-capi_537591d3550a8c0a"></a>
  **Пример на LMX · `xmlMemSize`**

  Сравним результат `xmlMemSize` с порогом 16, включая саму границу.

  ```lm2
  measured :size_t document.xml\libxml2\xmlMemSize(ptr)
  atLeast16 :int (measured >= 16)
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  **Реализация C:** [xmlmemory.c:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlmemory.c&lang=ru#line-269)

  Источник: [xmlmemory.c:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlmemory.c&lang=ru#line-263) · [xmlmemory.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlmemory.h&lang=ru#line-156) · [LMX adapter: document.lm2:114857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-114857)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_537591d3550a8c0a).

  <a id="reading-method-capi_537591d3550a8c0a"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlMemStrdupLoc`](../../docs/core_catalog/bindings/document.lm2#L105938)

  **Форма вызова [`xmlMemStrdupLoc`](../../docs/core_catalog/bindings/document.lm2#L105938):**

  ```lm2
  document.xml\libxml2\xmlMemStrdupLoc(input_str input_file input_line)
  ```

  **Реализация C:** [xmlmemory.c:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlmemory.c&lang=ru#line-222)

  Источник: [xmlmemory.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlmemory.h&lang=ru#line-196) · [LMX adapter: document.lm2:105930](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105930)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_4e0200ba4edd65ff).

  <a id="reading-method-capi_4e0200ba4edd65ff"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlMemUsed`](../../docs/core_catalog/bindings/document.lm2#L114453)

  Предоставляет объем memory, выделенный в данный момент

  **Результат:** int, представляющий объем выделенной memory.

  **Форма вызова [`xmlMemUsed`](../../docs/core_catalog/bindings/document.lm2#L114453):**

  ```lm2
  document.xml\libxml2\xmlMemUsed()
  ```

  **Реализация C:** [xmlmemory.c:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlmemory.c&lang=ru#line-289)

  Источник: [xmlmemory.c:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlmemory.c&lang=ru#line-282) · [xmlmemory.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlmemory.h&lang=ru#line-162) · [LMX adapter: document.lm2:114431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-114431)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_2fdfd7eefc2fc7d0).

  <a id="reading-method-capi_2fdfd7eefc2fc7d0"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlMemoryStrdup`](../../docs/core_catalog/bindings/document.lm2#L105621)

  эквивалент strdup() с протоколированием информации о выделении.

  **Результат:** pointer на новую string или NULL, если произошла ошибка выделения.

  **Форма вызова [`xmlMemoryStrdup`](../../docs/core_catalog/bindings/document.lm2#L105621):**

  ```lm2
  document.xml\libxml2\xmlMemoryStrdup(input_str)
  ```

  **Реализация C:** [xmlmemory.c:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlmemory.c&lang=ru#line-235)

  Источник: [xmlmemory.c:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlmemory.c&lang=ru#line-228) · [xmlmemory.h:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlmemory.h&lang=ru#line-184) · [LMX adapter: document.lm2:105614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105614)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_11a6d2d8e5a43151).

  <a id="reading-method-capi_11a6d2d8e5a43151"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlModuleFree`](../../docs/core_catalog/bindings/document.lm2#L116181)

  Операции освобождения освобождают данные, связанные с модулем, но не выгружают связанную общую библиотеку, которая, возможно, все еще используется.

  **Результат:** 0 в случае успеха, -1 в случае ошибки argument.

  **Форма вызова [`xmlModuleFree`](../../docs/core_catalog/bindings/document.lm2#L116181):**

  ```lm2
  document.xml\libxml2\xmlModuleFree(input_module)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарел: будет удален.

  </details>

  **Реализация C:** [xmlmodule.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlmodule.c&lang=ru#line-150)

  Источник: [xmlmodule.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlmodule.c&lang=ru#line-139) · [xmlmodule.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlmodule.h&lang=ru#line-52) · [LMX adapter: document.lm2:116166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-116166)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_7e04a226cc0bb608).

  <a id="reading-method-capi_7e04a226cc0bb608"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlReallocLoc`](../../docs/core_catalog/bindings/document.lm2#L107293)

  **Форма вызова [`xmlReallocLoc`](../../docs/core_catalog/bindings/document.lm2#L107293):**

  ```lm2
  document.xml\libxml2\xmlReallocLoc(input_ptr input_size input_file input_line)
  ```

  **Реализация C:** [xmlmemory.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlmemory.c&lang=ru#line-128)

  Источник: [xmlmemory.h:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlmemory.h&lang=ru#line-190) · [LMX adapter: document.lm2:107282](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-107282)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_f6ab69758c57772c).

  <a id="reading-method-capi_f6ab69758c57772c"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

### Диагностика

| Аргументы | Назначение и использование |
| --- | --- |
| `ctx` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `handler`, `ctx`, `err`, `module`, `data`, `channel`, `from`, `to` | Ошибка, место копирования/результата и обработчик диагностики с пользовательским состоянием. Module выбирает загруженный модуль для служебных операций. |

- [`document.xml\xmlCopyError`](../../docs/core_catalog/bindings/document.lm2#L107921)

  Скопируйте ошибку.

  **Результат:** 0 в случае успеха и -1 в случае ошибки.

  **Форма вызова [`xmlCopyError`](../../docs/core_catalog/bindings/document.lm2#L107921):**

  ```lm2
  document.xml\libxml2\xmlCopyError(input_from input_to)
  ```

  **Реализация C:** [error.c:990](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ferror.c&lang=ru#line-990)

  Источник: [error.c:982](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ferror.c&lang=ru#line-982) · [xmlerror.h:1059](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlerror.h&lang=ru#line-1059) · [LMX adapter: document.lm2:107912](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-107912)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_cafdd1f0e693c195).

  <a id="reading-method-capi_cafdd1f0e693c195"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlFormatError`](../../docs/core_catalog/bindings/document.lm2#L107935)

  Сообщите об ошибке форматирования в callback, подобный printf.

  **Форма вызова [`xmlFormatError`](../../docs/core_catalog/bindings/document.lm2#L107935):**

  ```lm2
  document.xml\libxml2\xmlFormatError(input_err input_channel input_data)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это может привести к созданию подробного многострочного отчета, включающего дополнительную информацию из context анализатора.

  с: 2.13.0

  </details>

  **Реализация C:** [error.c:413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ferror.c&lang=ru#line-413)

  Источник: [error.c:401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ferror.c&lang=ru#line-401) · [xmlerror.h:1041](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlerror.h&lang=ru#line-1041) · [LMX adapter: document.lm2:107926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-107926)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_76af3a167cd41727).

  <a id="reading-method-capi_76af3a167cd41727"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlGetLastError`](../../docs/core_catalog/bindings/document.lm2#L114507)

  Расширенные процедуры получения информации об ошибках

  **Результат:** pointer на ошибку

  **Форма вызова [`xmlGetLastError`](../../docs/core_catalog/bindings/document.lm2#L114507):**

  ```lm2
  document.xml\libxml2\xmlGetLastError()
  ```

  <a id="worked-capi_d784b11b457f2f3d"></a>
  **Пример на LMX · `xmlGetLastError`**

  Сохраним адрес, возвращённый `xmlGetLastError`, и проверим его перед обращением к данным.

  ```lm2
  const: address :@document.xml\libxml2\xmlError document.xml\libxml2\xmlGetLastError()
  hasAddress :int (address != 0)
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Получите последнюю ошибку, возникшую в этой теме.

  </details>

  **Реализация C:** [error.c:935](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ferror.c&lang=ru#line-935)

  Источник: [error.c:929](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ferror.c&lang=ru#line-929) · [xmlerror.h:1045](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlerror.h&lang=ru#line-1045) · [LMX adapter: document.lm2:114500](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-114500)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_d784b11b457f2f3d).

  <a id="reading-method-capi_d784b11b457f2f3d"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlInitializeDict`](../../docs/core_catalog/bindings/document.lm2#L114327)

  Инициализатор

  **Результат:** 0.

  **Форма вызова [`xmlInitializeDict`](../../docs/core_catalog/bindings/document.lm2#L114327):**

  ```lm2
  document.xml\libxml2\xmlInitializeDict()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарел: псевдоним #xmlInitParser.

  </details>

  **Реализация C:** [dict.c:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fdict.c&lang=ru#line-89)

  Источник: [dict.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fdict.c&lang=ru#line-83) · [dict.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fdict.h&lang=ru#line-31) · [LMX adapter: document.lm2:114299](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-114299)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_f9c56c86cb417668).

  <a id="reading-method-capi_f9c56c86cb417668"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlModuleClose`](../../docs/core_catalog/bindings/document.lm2#L116173)

  Операции закрытия выгружают связанный модуль и освобождают данные, связанные с модулем.

  **Результат:** 0 в случае успеха, -1 в случае ошибки argument и -2, если модуль не удалось закрыть/выгрузить.

  **Форма вызова [`xmlModuleClose`](../../docs/core_catalog/bindings/document.lm2#L116173):**

  ```lm2
  document.xml\libxml2\xmlModuleClose(input_module)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарел: будет удален.

  </details>

  **Реализация C:** [xmlmodule.c:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlmodule.c&lang=ru#line-123)

  Источник: [xmlmodule.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlmodule.c&lang=ru#line-112) · [xmlmodule.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlmodule.h&lang=ru#line-49) · [LMX adapter: document.lm2:116166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-116166)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_64b11b8f440a9881).

  <a id="reading-method-capi_64b11b8f440a9881"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlModuleOpen`](../../docs/core_catalog/bindings/document.lm2#L106083)

  **Форма вызова [`xmlModuleOpen`](../../docs/core_catalog/bindings/document.lm2#L106083):**

  ```lm2
  document.xml\libxml2\xmlModuleOpen(input_filename input_options)
  ```

  **Реализация C:** [xmlmodule.c:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlmodule.c&lang=ru#line-60)

  Источник: [xmlmodule.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlmodule.h&lang=ru#line-40) · [LMX adapter: document.lm2:106076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-106076)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_72f5c0b40cd9a106).

  <a id="reading-method-capi_72f5c0b40cd9a106"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlModuleSymbol`](../../docs/core_catalog/bindings/document.lm2#L110518)

  Поиск адреса символа в данном модуле

  **Результат:** 0, если символ был найден, или -1, в случае ошибки.

  **Форма вызова [`xmlModuleSymbol`](../../docs/core_catalog/bindings/document.lm2#L110518):**

  ```lm2
  document.xml\libxml2\xmlModuleSymbol(input_module input_name input_result)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарел: будет удален.

  Примечание: из-за проблем с переносимостью поведение `name` можно гарантировать только с использованием ASCII. Мы не можем гарантировать, что string UTF-8  будет работать, поэтому name является константой char *, а не константой xmlChar * .

  </details>

  **Реализация C:** [xmlmodule.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlmodule.c&lang=ru#line-97)

  Источник: [xmlmodule.c:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlmodule.c&lang=ru#line-81) · [xmlmodule.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlmodule.h&lang=ru#line-44) · [LMX adapter: document.lm2:110507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-110507)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_3e27f93c04bd8282).

  <a id="reading-method-capi_3e27f93c04bd8282"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlResetError`](../../docs/core_catalog/bindings/document.lm2#L116018)

  Сбросьте ошибку до успеха.

  **Форма вызова [`xmlResetError`](../../docs/core_catalog/bindings/document.lm2#L116018):**

  ```lm2
  document.xml\libxml2\xmlResetError(input_err)
  ```

  **Реализация C:** [error.c:950](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ferror.c&lang=ru#line-950)

  Источник: [error.c:944](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ferror.c&lang=ru#line-944) · [xmlerror.h:1057](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlerror.h&lang=ru#line-1057) · [LMX adapter: document.lm2:116013](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-116013)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_64209555d8cd6819).

  <a id="reading-method-capi_64209555d8cd6819"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlResetLastError`](../../docs/core_catalog/bindings/document.lm2#L114650)

  Сбросить последнюю ошибку до успеха.

  **Форма вызова [`xmlResetLastError`](../../docs/core_catalog/bindings/document.lm2#L114650):**

  ```lm2
  document.xml\libxml2\xmlResetLastError()
  ```

  **Реализация C:** [error.c:974](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ferror.c&lang=ru#line-974)

  Источник: [error.c:970](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ferror.c&lang=ru#line-970) · [xmlerror.h:1051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlerror.h&lang=ru#line-1051) · [LMX adapter: document.lm2:114591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-114591)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_8aa0495ad4205140).

  <a id="reading-method-capi_8aa0495ad4205140"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlSetGenericErrorFunc`](../../docs/core_catalog/bindings/document.lm2#L107331)

  Локальная переменная thread, содержащая пользовательские данные для структурированного обработчика ошибок.

  **Форма вызова [`xmlSetGenericErrorFunc`](../../docs/core_catalog/bindings/document.lm2#L107331):**

  ```lm2
  document.xml\libxml2\xmlSetGenericErrorFunc(input_ctx input_handler)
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

  Источник: [error.c:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ferror.c&lang=ru#line-243) · [xmlerror.h:991](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlerror.h&lang=ru#line-991) · [LMX adapter: document.lm2:107324](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-107324)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_cbfddf91f0b145ae).

  <a id="reading-method-capi_cbfddf91f0b145ae"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlSetStructuredErrorFunc`](../../docs/core_catalog/bindings/document.lm2#L107355)

  Установите локальный для thread обработчик "structured" и context для сообщений об ошибках.

  **Форма вызова [`xmlSetStructuredErrorFunc`](../../docs/core_catalog/bindings/document.lm2#L107355):**

  ```lm2
  document.xml\libxml2\xmlSetStructuredErrorFunc(input_ctx input_handler)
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

  Источник: [error.c:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ferror.c&lang=ru#line-280) · [xmlerror.h:1004](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlerror.h&lang=ru#line-1004) · [LMX adapter: document.lm2:107348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-107348)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_5327ae164aefb627).

  <a id="reading-method-capi_5327ae164aefb627"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlThrDefSetGenericErrorFunc`](../../docs/core_catalog/bindings/document.lm2#L107320)

  Установите значение по умолчанию для каждого thread.

  **Форма вызова [`xmlThrDefSetGenericErrorFunc`](../../docs/core_catalog/bindings/document.lm2#L107320):**

  ```lm2
  document.xml\libxml2\xmlThrDefSetGenericErrorFunc(input_ctx input_handler)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарело: вызовите #xmlSetGenericErrorFunc в каждом thread.

  </details>

  **Реализация C:** [globals.c:866](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fglobals.c&lang=ru#line-866)

  Источник: [globals.c:857](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fglobals.c&lang=ru#line-857) · [xmlerror.h:1009](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlerror.h&lang=ru#line-1009) · [LMX adapter: document.lm2:107312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-107312)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_688e371aa47cbe99).

  <a id="reading-method-capi_688e371aa47cbe99"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

- [`document.xml\xmlThrDefSetStructuredErrorFunc`](../../docs/core_catalog/bindings/document.lm2#L107344)

  Установите значение по умолчанию для каждого thread.

  **Форма вызова [`xmlThrDefSetStructuredErrorFunc`](../../docs/core_catalog/bindings/document.lm2#L107344):**

  ```lm2
  document.xml\libxml2\xmlThrDefSetStructuredErrorFunc(input_ctx input_handler)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарело: вызовите #xmlSetStructuredErrorFunc в каждом thread.

  </details>

  **Реализация C:** [globals.c:885](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fglobals.c&lang=ru#line-885)

  Источник: [globals.c:876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fglobals.c&lang=ru#line-876) · [xmlerror.h:1013](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlerror.h&lang=ru#line-1013) · [LMX adapter: document.lm2:107336](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-107336)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_eff0f3893fe11c0b).

  <a id="reading-method-capi_eff0f3893fe11c0b"></a>

  [По теме: Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru)

[Все группы операторов](../operators.ru.md) · [Документы XML](document-xml.ru.md)
