# Память, ошибки и параметры

Память, ошибки и параметры — библиотека libxml2.

[Все группы операторов](../operators.ru.md) · [Документы XML](document-xml.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\xml`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| libxml2 | [Справка](../../docs/core_catalog/bindings/scientific_formats_libxml2.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L107393) | Разбор, создание и изменение XML, поиск XPath и проверка документов. |

<a id="purpose-utilities"></a>
## Память, ошибки и параметры

Словари интернируют имена, хеш-таблицы связывают ключи с данными, а обработчики ошибок передают диагностику. Объекты освобождаются тем API, которое их создало.

### Интернированные имена

| Аргументы | Назначение и использование |
| --- | --- |
| `dict`, `name`, `len`, `sub`, `prefix`, `str`, `limit` | Словарь интернированных строк, имя с длиной и необязательным префиксом. Sub задаёт родительский словарь для нового дочернего, limit ограничивает занимаемую память. |

- [`document\xml\xmlDictCleanup`](../../docs/core_catalog/bindings/document.lm2#L117013)

  function очистки

  **Форма вызова [`xmlDictCleanup`](../../docs/core_catalog/bindings/document.lm2#L117013):**

  ```lm2
  document\xml\libxml2\xmlDictCleanup()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [dict.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fdict.c&lang=ru#line-109)

  Источник: [dict.c:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/dict.c#L102) · [dict.h:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/dict.h#L75)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_77bac484c83577c8).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlDictCreate`](../../docs/core_catalog/bindings/document.lm2#L117179)

  Конструктор и деструктор.

  **Результат:** вновь созданный словарь или NULL, если произошла ошибка.

  **Форма вызова [`xmlDictCreate`](../../docs/core_catalog/bindings/document.lm2#L117179):**

  ```lm2
  document\xml\libxml2\xmlDictCreate()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [dict.c:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fdict.c&lang=ru#line-264)

  Источник: [dict.c:258](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/dict.c#L258) · [dict.h:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/dict.h#L37)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_4c74524d1eb921fd).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlDictCreateSub`](../../docs/core_catalog/bindings/document.lm2#L118485)

  Создайте новый словарь, наследующий string из словаря read-only `sub`. При поиске string сначала ищутся в новом словаре, затем в `sub`, а если не найдены, то создаются в новом словаре.

  **Результат:** вновь созданный словарь или NULL, если произошла ошибка.

  **Форма вызова [`xmlDictCreateSub`](../../docs/core_catalog/bindings/document.lm2#L118485):**

  ```lm2
  document\xml\libxml2\xmlDictCreateSub(input_sub)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [dict.c:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fdict.c&lang=ru#line-297)

  Источник: [dict.c:287](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/dict.c#L287) · [dict.h:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/dict.h#L48)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_0ada64be3e683c12).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlDictExists`](../../docs/core_catalog/bindings/document.lm2#L111522)

  Проверьте, существует ли string в словаре.

  **Результат:** внутренняя копия имени или NULL, если не найдена.

  **Форма вызова [`xmlDictExists`](../../docs/core_catalog/bindings/document.lm2#L111522):**

  ```lm2
  document\xml\libxml2\xmlDictExists(input_dict input_name input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [dict.c:869](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fdict.c&lang=ru#line-869)

  Источник: [dict.c:860](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/dict.c#L860) · [dict.h:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/dict.h#L62)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_4344b38b29bf944a).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlDictFree`](../../docs/core_catalog/bindings/document.lm2#L118473)

  Освободите хэш `dict` и его содержимое. Пользовательские данные освобождаются с помощью `f`, если они предусмотрены.

  **Форма вызова [`xmlDictFree`](../../docs/core_catalog/bindings/document.lm2#L118473):**

  ```lm2
  document\xml\libxml2\xmlDictFree(input_dict)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [dict.c:330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fdict.c&lang=ru#line-330)

  Источник: [dict.c:323](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/dict.c#L323) · [dict.h:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/dict.h#L52)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_8eacc44a6dd3ce9d).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlDictGetUsage`](../../docs/core_catalog/bindings/document.lm2#L118464)

  Узнайте, сколько memory использует словарь для string. Добавлено в 2.9.0.

  **Результат:** количество выделенных string

  **Форма вызова [`xmlDictGetUsage`](../../docs/core_catalog/bindings/document.lm2#L118464):**

  ```lm2
  document\xml\libxml2\xmlDictGetUsage(input_dict)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [dict.c:430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fdict.c&lang=ru#line-430)

  Источник: [dict.c:422](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/dict.c#L422) · [dict.h:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/dict.h#L46)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_7808f043e1e507e9).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlDictLookup`](../../docs/core_catalog/bindings/document.lm2#L111531)

  Поиск записи в словаре.

  **Результат:** внутренняя копия string или NULL, если memory allocation не удалось.

  **Форма вызова [`xmlDictLookup`](../../docs/core_catalog/bindings/document.lm2#L111531):**

  ```lm2
  document\xml\libxml2\xmlDictLookup(input_dict input_name input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [dict.c:825](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fdict.c&lang=ru#line-825)

  Источник: [dict.c:815](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/dict.c#L815) · [dict.h:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/dict.h#L54)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_51bea1f72a3034e7).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlDictOwns`](../../docs/core_catalog/bindings/document.lm2#L111506)

  проверить, принадлежит ли string словарю

  **Результат:** 1, если истинно, 0, если ложно, и -1 в случае ошибки, -1 в случае ошибки.

  **Форма вызова [`xmlDictOwns`](../../docs/core_catalog/bindings/document.lm2#L111506):**

  ```lm2
  document\xml\libxml2\xmlDictOwns(input_dict input_str)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [dict.c:371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fdict.c&lang=ru#line-371)

  Источник: [dict.c:362](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/dict.c#L362) · [dict.h:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/dict.h#L70)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_d9876cd827ac023c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlDictQLookup`](../../docs/core_catalog/bindings/document.lm2#L111547)

  Найдите QName `prefix:name` и добавьте его в словарь, если оно не найдено.

  **Результат:** внутренняя копия string или NULL, если memory allocation не удалось.

  **Форма вызова [`xmlDictQLookup`](../../docs/core_catalog/bindings/document.lm2#L111547):**

  ```lm2
  document\xml\libxml2\xmlDictQLookup(input_dict input_prefix input_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [dict.c:889](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fdict.c&lang=ru#line-889)

  Источник: [dict.c:878](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/dict.c#L878) · [dict.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/dict.h#L66)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_21f12af44723fda1).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlDictReference`](../../docs/core_catalog/bindings/document.lm2#L118446)

  Увеличить счетчик ссылок словаря.

  **Результат:** 0 в случае успеха и -1 в случае ошибки.

  **Форма вызова [`xmlDictReference`](../../docs/core_catalog/bindings/document.lm2#L118446):**

  ```lm2
  document\xml\libxml2\xmlDictReference(input_dict)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [dict.c:315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fdict.c&lang=ru#line-315)

  Источник: [dict.c:308](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/dict.c#L308) · [dict.h:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/dict.h#L50)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_ca831124f85d1bcd).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlDictSetLimit`](../../docs/core_catalog/bindings/document.lm2#L111561)

  Установить ограничение размера словаря. Добавлено в 2.9.0.

  **Результат:** предыдущий предел словаря или 0

  **Форма вызова [`xmlDictSetLimit`](../../docs/core_catalog/bindings/document.lm2#L111561):**

  ```lm2
  document\xml\libxml2\xmlDictSetLimit(input_dict input_limit)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [dict.c:412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fdict.c&lang=ru#line-412)

  Источник: [dict.c:403](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/dict.c#L403) · [dict.h:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/dict.h#L43)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_e5d8f7577d5b56b9).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlDictSize`](../../docs/core_catalog/bindings/document.lm2#L118453)

  Запросите количество элементов, установленных в хеше `dict`.

  **Результат:** количество элементов в словаре или -1 в случае ошибки

  **Форма вызова [`xmlDictSize`](../../docs/core_catalog/bindings/document.lm2#L118453):**

  ```lm2
  document\xml\libxml2\xmlDictSize(input_dict)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [dict.c:395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fdict.c&lang=ru#line-395)

  Источник: [dict.c:387](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/dict.c#L387) · [dict.h:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/dict.h#L73)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_dcda9fdfbccfeb9c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

### Хеш-таблицы

| Аргументы | Назначение и использование |
| --- | --- |
| `hash`, `name`, `name2`, `userdata`, `name3`, `dealloc`, `data`, `scan` | Хеш-таблица с составным ключом из одного–трёх имён и значением. Scan/dealloc/copy задают обход, освобождение и копирование значений. |

- [`document\xml\xmlHashAdd`](../../docs/core_catalog/bindings/document.lm2#L112577)

  Добавьте новую запись в hash table.

  **Результат:** 1 в случае успеха, 0, если запись существует, и -1 в случае ошибки.

  **Форма вызова [`xmlHashAdd`](../../docs/core_catalog/bindings/document.lm2#L112577):**

  ```lm2
  document\xml\libxml2\xmlHashAdd(input_hash input_name input_userdata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [hash.c:610](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=ru#line-610)

  Источник: [hash.c:596](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/hash.c#L596) · [hash.h:106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/hash.h#L106)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_e98aeac219b9fa05).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlHashAdd2`](../../docs/core_catalog/bindings/document.lm2#L112656)

  Добавьте запись hash table с двумя string в качестве ключа.

  **Результат:** 1 в случае успеха, 0, если запись существует, и -1 в случае ошибки.

  **Форма вызова [`xmlHashAdd2`](../../docs/core_catalog/bindings/document.lm2#L112656):**

  ```lm2
  document\xml\libxml2\xmlHashAdd2(input_hash input_name input_name2 input_userdata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [hash.c:628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=ru#line-628)

  Источник: [hash.c:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/hash.c#L614) · [hash.h:123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/hash.h#L123)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_e4a686026d4b57ed).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlHashAdd3`](../../docs/core_catalog/bindings/document.lm2#L112852)

  Добавьте запись hash table с тремя string в качестве ключа.

  **Результат:** 1 в случае успеха, 0, если запись существует, и -1 в случае ошибки.

  **Форма вызова [`xmlHashAdd3`](../../docs/core_catalog/bindings/document.lm2#L112852):**

  ```lm2
  document\xml\libxml2\xmlHashAdd3(input_hash input_name input_name2 input_name3 input_userdata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [hash.c:648](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=ru#line-648)

  Источник: [hash.c:633](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/hash.c#L633) · [hash.h:139](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/hash.h#L139)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_172df206d7790fe2).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlHashAddEntry`](../../docs/core_catalog/bindings/document.lm2#L112588)

  Добавьте запись hash table. Если запись с этим ключом уже существует, payload не будут обновлены и будет возвращен -1. Это return value нельзя отличить от ошибок нехватки memory, поэтому эту function следует использовать с осторожностью.

  **Результат:** 0 в случае успеха и -1 в случае ошибки.

  **Форма вызова [`xmlHashAddEntry`](../../docs/core_catalog/bindings/document.lm2#L112588):**

  ```lm2
  document\xml\libxml2\xmlHashAddEntry(input_hash input_name input_userdata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [hash.c:669](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=ru#line-669)

  Источник: [hash.c:654](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/hash.c#L654) · [hash.h:114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/hash.h#L114)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_574834059f679550).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlHashAddEntry2`](../../docs/core_catalog/bindings/document.lm2#L112666)

  Добавьте запись hash table с двумя string в качестве ключа.

  **Результат:** 0 в случае успеха и -1 в случае ошибки.

  **Форма вызова [`xmlHashAddEntry2`](../../docs/core_catalog/bindings/document.lm2#L112666):**

  ```lm2
  document\xml\libxml2\xmlHashAddEntry2(input_hash input_name input_name2 input_userdata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [hash.c:692](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=ru#line-692)

  Источник: [hash.c:680](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/hash.c#L680) · [hash.h:128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/hash.h#L128)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_5df800638bc2afc4).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlHashAddEntry3`](../../docs/core_catalog/bindings/document.lm2#L112863)

  Добавьте запись hash table с тремя string в качестве ключа.

  **Результат:** 0 в случае успеха и -1 в случае ошибки.

  **Форма вызова [`xmlHashAddEntry3`](../../docs/core_catalog/bindings/document.lm2#L112863):**

  ```lm2
  document\xml\libxml2\xmlHashAddEntry3(input_hash input_name input_name2 input_name3 input_userdata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [hash.c:717](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=ru#line-717)

  Источник: [hash.c:704](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/hash.c#L704) · [hash.h:145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/hash.h#L145)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_341c4269c8e5b101).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlHashCopy`](../../docs/core_catalog/bindings/document.lm2#L112910)

  **Результат:** новую таблицу или NULL, если memory allocation не удалось.

  **Форма вызова [`xmlHashCopy`](../../docs/core_catalog/bindings/document.lm2#L112910):**

  ```lm2
  document\xml\libxml2\xmlHashCopy(input_hash input_copy)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [hash.c:1161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=ru#line-1161)

  Источник: [hash.c:1150](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/hash.c#L1150) · [hash.h:219](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/hash.h#L219)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_f1e05033c9bfb69f).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlHashCopySafe`](../../docs/core_catalog/bindings/document.lm2#L112927)

  Помощники.

  **Результат:** новую таблицу или NULL, если memory allocation не удалось.

  **Форма вызова [`xmlHashCopySafe`](../../docs/core_catalog/bindings/document.lm2#L112927):**

  ```lm2
  document\xml\libxml2\xmlHashCopySafe(input_hash input_copy input_dealloc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [hash.c:1110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=ru#line-1110)

  Источник: [hash.c:1098](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/hash.c#L1098) · [hash.h:211](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/hash.h#L211)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_771a8c8a7c48a0f2).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlHashCreate`](../../docs/core_catalog/bindings/document.lm2#L108209)

  Конструктор и деструктор.

  **Результат:** вновь созданный object или NULL, если memory allocation не удалось.

  **Форма вызова [`xmlHashCreate`](../../docs/core_catalog/bindings/document.lm2#L108209):**

  ```lm2
  document\xml\libxml2\xmlHashCreate(input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [hash.c:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=ru#line-158)

  Источник: [hash.c:150](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/hash.c#L150) · [hash.h:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/hash.h#L91)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_71fbdccae17b3fd1).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlHashCreateDict`](../../docs/core_catalog/bindings/document.lm2#L109098)

  Создайте новую hash table, поддерживаемую словарем. Это может значительно сократить использование ресурсов, если большинство ключей, передаваемых function API, происходят из этого словаря.

  **Результат:** вновь созданный object или NULL, если memory allocation не удалось.

  **Форма вызова [`xmlHashCreateDict`](../../docs/core_catalog/bindings/document.lm2#L109098):**

  ```lm2
  document\xml\libxml2\xmlHashCreateDict(input_size input_dict)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [hash.c:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=ru#line-205)

  Источник: [hash.c:195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/hash.c#L195) · [hash.h:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/hash.h#L97)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_92d7f3499865ad62).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlHashDefaultDeallocator`](../../docs/core_catalog/bindings/document.lm2#L109500)

  **Форма вызова [`xmlHashDefaultDeallocator`](../../docs/core_catalog/bindings/document.lm2#L109500):**

  ```lm2
  document\xml\libxml2\xmlHashDefaultDeallocator(input_entry input_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [hash.c:592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=ru#line-592)

  Источник: [hash.h:103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/hash.h#L103)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_6c2a50b0c1ac33f0).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlHashFree`](../../docs/core_catalog/bindings/document.lm2#L112939)

  Освободите хеш и его содержимое. payload освобождается с помощью `dealloc`, если она предусмотрена.

  **Форма вызова [`xmlHashFree`](../../docs/core_catalog/bindings/document.lm2#L112939):**

  ```lm2
  document\xml\libxml2\xmlHashFree(input_hash input_dealloc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [hash.c:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=ru#line-224)

  Источник: [hash.c:216](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/hash.c#L216) · [hash.h:100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/hash.h#L100)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_a5a40e0fe0ef99eb).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlHashLookup`](../../docs/core_catalog/bindings/document.lm2#L112561)

  Получите payload.

  **Результат:** pointer на payload или NULL, если запись не найдена.

  **Форма вызова [`xmlHashLookup`](../../docs/core_catalog/bindings/document.lm2#L112561):**

  ```lm2
  document\xml\libxml2\xmlHashLookup(input_hash input_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [hash.c:811](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=ru#line-811)

  Источник: [hash.c:803](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/hash.c#L803) · [hash.h:177](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/hash.h#L177)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_95bfb46660a7642e).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlHashLookup2`](../../docs/core_catalog/bindings/document.lm2#L112623)

  Найдите payload, указанную в файле (`key`, `key2`) tuple.

  **Результат:** pointer на payload или NULL, если запись не найдена.

  **Форма вызова [`xmlHashLookup2`](../../docs/core_catalog/bindings/document.lm2#L112623):**

  ```lm2
  document\xml\libxml2\xmlHashLookup2(input_hash input_name input_name2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [hash.c:824](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=ru#line-824)

  Источник: [hash.c:815](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/hash.c#L815) · [hash.h:184](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/hash.h#L184)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_080778255b48bea0).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlHashLookup3`](../../docs/core_catalog/bindings/document.lm2#L112832)

  Найдите payload, указанную в файле (`key`, `key2`, `key3`) tuple.

  **Результат:** pointer на payload или NULL, если запись не найдена.

  **Форма вызова [`xmlHashLookup3`](../../docs/core_catalog/bindings/document.lm2#L112832):**

  ```lm2
  document\xml\libxml2\xmlHashLookup3(input_hash input_name input_name2 input_name3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [hash.c:870](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=ru#line-870)

  Источник: [hash.c:860](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/hash.c#L860) · [hash.h:188](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/hash.h#L188)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_84cafdb671adc108).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlHashQLookup`](../../docs/core_catalog/bindings/document.lm2#L112638)

  Найдите payload, указанную QName `prefix:name` или `name`.

  **Результат:** pointer на payload или NULL, если запись не найдена.

  **Форма вызова [`xmlHashQLookup`](../../docs/core_catalog/bindings/document.lm2#L112638):**

  ```lm2
  document\xml\libxml2\xmlHashQLookup(input_hash input_prefix input_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [hash.c:838](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=ru#line-838)

  Источник: [hash.c:829](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/hash.c#L829) · [hash.h:193](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/hash.h#L193)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_2e2ce14033ca1f69).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlHashQLookup2`](../../docs/core_catalog/bindings/document.lm2#L112706)

  Найдите payload, указанную кортежем QNames.

  **Результат:** pointer на payload или NULL, если запись не найдена.

  **Форма вызова [`xmlHashQLookup2`](../../docs/core_catalog/bindings/document.lm2#L112706):**

  ```lm2
  document\xml\libxml2\xmlHashQLookup2(input_hash input_prefix input_name input_prefix2 input_name2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [hash.c:854](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=ru#line-854)

  Источник: [hash.c:843](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/hash.c#L843) · [hash.h:197](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/hash.h#L197)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_46be4481bd4c4bff).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlHashQLookup3`](../../docs/core_catalog/bindings/document.lm2#L112771)

  Найдите payload, указанную кортежем QNames.

  **Результат:** pointer на payload или NULL, если запись не найдена.

  **Форма вызова [`xmlHashQLookup3`](../../docs/core_catalog/bindings/document.lm2#L112771):**

  ```lm2
  document\xml\libxml2\xmlHashQLookup3(input_hash input_prefix input_name input_prefix2 input_name2 input_prefix3 input_name3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [hash.c:899](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=ru#line-899)

  Источник: [hash.c:885](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/hash.c#L885) · [hash.h:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/hash.h#L203)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_ebfc0c6d2a15d6c7).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlHashRemoveEntry`](../../docs/core_catalog/bindings/document.lm2#L112897)

  Удалить запись из hash table.

  **Результат:** 0 в случае успеха и -1, если запись не найдена.

  **Форма вызова [`xmlHashRemoveEntry`](../../docs/core_catalog/bindings/document.lm2#L112897):**

  ```lm2
  document\xml\libxml2\xmlHashRemoveEntry(input_hash input_name input_dealloc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [hash.c:1188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=ru#line-1188)

  Источник: [hash.c:1179](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/hash.c#L1179) · [hash.h:158](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/hash.h#L158)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_aa5991c1f2fc9169).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlHashRemoveEntry2`](../../docs/core_catalog/bindings/document.lm2#L112881)

  Удалите запись с двумя string в качестве ключа.

  **Результат:** 0 в случае успеха и -1 в случае ошибки.

  **Форма вызова [`xmlHashRemoveEntry2`](../../docs/core_catalog/bindings/document.lm2#L112881):**

  ```lm2
  document\xml\libxml2\xmlHashRemoveEntry2(input_hash input_name input_name2 input_dealloc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [hash.c:1205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=ru#line-1205)

  Источник: [hash.c:1193](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/hash.c#L1193) · [hash.h:166](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/hash.h#L166)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_717f924e298fc815).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlHashRemoveEntry3`](../../docs/core_catalog/bindings/document.lm2#L112747)

  Удалите запись с тремя string в качестве ключа.

  **Результат:** 0 в случае успеха и -1 в случае ошибки.

  **Форма вызова [`xmlHashRemoveEntry3`](../../docs/core_catalog/bindings/document.lm2#L112747):**

  ```lm2
  document\xml\libxml2\xmlHashRemoveEntry3(input_hash input_name input_name2 input_name3 input_dealloc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [hash.c:1224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=ru#line-1224)

  Источник: [hash.c:1210](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/hash.c#L1210) · [hash.h:171](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/hash.h#L171)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_fe3fe45814e7141d).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlHashScan`](../../docs/core_catalog/bindings/document.lm2#L112967)

  Сканируйте хэш `table` и примените `scan` к каждому значению.

  **Форма вызова [`xmlHashScan`](../../docs/core_catalog/bindings/document.lm2#L112967):**

  ```lm2
  document\xml\libxml2\xmlHashScan(input_hash input_scan input_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [hash.c:959](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=ru#line-959)

  Источник: [hash.c:951](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/hash.c#L951) · [hash.h:224](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/hash.h#L224)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_e0083b1af1cf559f).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlHashScan3`](../../docs/core_catalog/bindings/document.lm2#L112792)

  Отсканируйте хэш `table` и примените `scan` к каждому совпадению значений (`key`, `key2`, `key3`) tuple). Если один из ключей имеет значение null, сравнение считается совпадающим.

  **Форма вызова [`xmlHashScan3`](../../docs/core_catalog/bindings/document.lm2#L112792):**

  ```lm2
  document\xml\libxml2\xmlHashScan3(input_hash input_name input_name2 input_name3 input_scan input_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [hash.c:1028](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=ru#line-1028)

  Источник: [hash.c:1015](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/hash.c#L1015) · [hash.h:228](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/hash.h#L228)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_e51f3242a0b0f433).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlHashScanFull`](../../docs/core_catalog/bindings/document.lm2#L112953)

  Сканируйте хэш `table` и примените `scan` к каждому значению.

  **Форма вызова [`xmlHashScanFull`](../../docs/core_catalog/bindings/document.lm2#L112953):**

  ```lm2
  document\xml\libxml2\xmlHashScanFull(input_hash input_scan input_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [hash.c:974](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=ru#line-974)

  Источник: [hash.c:966](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/hash.c#L966) · [hash.h:235](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/hash.h#L235)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_065a7c0b414d554e).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlHashScanFull3`](../../docs/core_catalog/bindings/document.lm2#L112727)

  Отсканируйте хэш `table` и примените `scan` к каждому совпадению значений (`key`, `key2`, `key3`) tuple). Если один из ключей имеет значение null, сравнение считается совпадающим.

  **Форма вызова [`xmlHashScanFull3`](../../docs/core_catalog/bindings/document.lm2#L112727):**

  ```lm2
  document\xml\libxml2\xmlHashScanFull3(input_hash input_name input_name2 input_name3 input_scan input_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [hash.c:1050](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=ru#line-1050)

  Источник: [hash.c:1037](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/hash.c#L1037) · [hash.h:239](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/hash.h#L239)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_e148024f064e89dc).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlHashSize`](../../docs/core_catalog/bindings/document.lm2#L118680)

  Запросите количество элементов в hash table.

  **Результат:** количество элементов в hash table или -1 в случае ошибки.

  **Форма вызова [`xmlHashSize`](../../docs/core_catalog/bindings/document.lm2#L118680):**

  ```lm2
  document\xml\libxml2\xmlHashSize(input_hash)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [hash.c:1173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=ru#line-1173)

  Источник: [hash.c:1165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/hash.c#L1165) · [hash.h:222](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/hash.h#L222)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_b9bfdc7ea780998a).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlHashUpdateEntry`](../../docs/core_catalog/bindings/document.lm2#L112607)

  Добавьте запись hash table. Если запись с этим ключом уже существует, старая payload будет освобождена и обновлена ​​новым значением.

  **Результат:** 0 в случае успеха, -1, если memory allocation не удалось.

  **Форма вызова [`xmlHashUpdateEntry`](../../docs/core_catalog/bindings/document.lm2#L112607):**

  ```lm2
  document\xml\libxml2\xmlHashUpdateEntry(input_hash input_name input_userdata input_dealloc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [hash.c:741](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=ru#line-741)

  Источник: [hash.c:730](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/hash.c#L730) · [hash.h:118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/hash.h#L118)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_ff190d810b3faf79).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlHashUpdateEntry2`](../../docs/core_catalog/bindings/document.lm2#L112686)

  Добавьте запись hash table с двумя string в качестве ключа.

  **Результат:** 0 в случае успеха и -1 в случае ошибки.

  **Форма вызова [`xmlHashUpdateEntry2`](../../docs/core_catalog/bindings/document.lm2#L112686):**

  ```lm2
  document\xml\libxml2\xmlHashUpdateEntry2(input_hash input_name input_name2 input_userdata input_dealloc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [hash.c:765](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=ru#line-765)

  Источник: [hash.c:752](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/hash.c#L752) · [hash.h:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/hash.h#L133)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_7ac8310bc4afbc4b).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlHashUpdateEntry3`](../../docs/core_catalog/bindings/document.lm2#L112814)

  Добавьте запись hash table с тремя string в качестве ключа.

  **Результат:** 0 в случае успеха и -1 в случае ошибки.

  **Форма вызова [`xmlHashUpdateEntry3`](../../docs/core_catalog/bindings/document.lm2#L112814):**

  ```lm2
  document\xml\libxml2\xmlHashUpdateEntry3(input_hash input_name input_name2 input_name3 input_userdata input_dealloc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [hash.c:791](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=ru#line-791)

  Источник: [hash.c:777](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/hash.c#L777) · [hash.h:151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/hash.h#L151)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_d2dd3ccb95d21b34).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

### Выделение и учёт памяти

| Аргументы | Назначение и использование |
| --- | --- |
| `size`, `ptr`, `freeFunc`, `mallocFunc`, `reallocFunc`, `strdupFunc`, `file`, `line` | Размер/адрес выделения и согласованный набор аллокаторов. File/line задают место выделения для учёта памяти. |

- [`document\xml\xmlCleanupMemory`](../../docs/core_catalog/bindings/document.lm2#L116996)

  Очистка слоя memory.

  **Форма вызова [`xmlCleanupMemory`](../../docs/core_catalog/bindings/document.lm2#L116996):**

  ```lm2
  document\xml\libxml2\xmlCleanupMemory()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [xmlmemory.c:417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlmemory.c&lang=ru#line-417)

  Источник: [xmlmemory.c:410](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlmemory.c#L410) · [xmlmemory.h:150](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlmemory.h#L150)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_01424376bd35b49c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlGcMemGet`](../../docs/core_catalog/bindings/document.lm2#L112529)

  Предоставляет набор function доступа к memory, которые используются в настоящее время. mallocAtomicFunc специализируется на распределении atomic блоков (т. е. областей, полезных для memory allocator со сборкой мусора).

  **Результат:** 0 об успехе

  **Форма вызова [`xmlGcMemGet`](../../docs/core_catalog/bindings/document.lm2#L112529):**

  ```lm2
  document\xml\libxml2\xmlGcMemGet(input_freeFunc input_mallocFunc input_mallocAtomicFunc input_reallocFunc input_strdupFunc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlmemory.c:544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlmemory.c&lang=ru#line-544)

  Источник: [xmlmemory.c:529](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlmemory.c#L529) · [xmlmemory.h:137](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlmemory.h#L137)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_e243184961eda2a2).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlGcMemSetup`](../../docs/core_catalog/bindings/document.lm2#L116768)

  Переопределить function доступа к memory по умолчанию, добавив новый набор. Эту function необходимо вызывать перед любыми другими процедурами libxml! mallocAtomicFunc специализируется на распределении atomic блоков (т. е. областей, полезных для memory allocator со сборкой мусора).

  **Результат:** 0 об успехе

  **Форма вызова [`xmlGcMemSetup`](../../docs/core_catalog/bindings/document.lm2#L116768):**

  ```lm2
  document\xml\libxml2\xmlGcMemSetup(input_freeFunc input_mallocFunc input_mallocAtomicFunc input_reallocFunc input_strdupFunc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlmemory.c:508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlmemory.c&lang=ru#line-508)

  Источник: [xmlmemory.c:489](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlmemory.c#L489) · [xmlmemory.h:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlmemory.h#L130)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_38cc8fbce8220f1f).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlInitMemory`](../../docs/core_catalog/bindings/document.lm2#L116962)

  Инициализация слоя memory.

  **Результат:** 0.

  **Форма вызова [`xmlInitMemory`](../../docs/core_catalog/bindings/document.lm2#L116962):**

  ```lm2
  document\xml\libxml2\xmlInitMemory()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [xmlmemory.c:397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlmemory.c&lang=ru#line-397)

  Источник: [xmlmemory.c:391](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlmemory.c#L391) · [xmlmemory.h:143](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlmemory.h#L143)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_2813001eb4d3ea17).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlMallocAtomicLoc`](../../docs/core_catalog/bindings/document.lm2#L116697)

  **Форма вызова [`xmlMallocAtomicLoc`](../../docs/core_catalog/bindings/document.lm2#L116697):**

  ```lm2
  document\xml\libxml2\xmlMallocAtomicLoc(input_size input_file input_line)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlmemory.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlmemory.c&lang=ru#line-82)

  Источник: [xmlmemory.h:193](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlmemory.h#L193)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_7f0c7a33cf0352c7).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlMallocLoc`](../../docs/core_catalog/bindings/document.lm2#L116704)

  **Форма вызова [`xmlMallocLoc`](../../docs/core_catalog/bindings/document.lm2#L116704):**

  ```lm2
  document\xml\libxml2\xmlMallocLoc(input_size input_file input_line)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlmemory.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlmemory.c&lang=ru#line-67)

  Источник: [xmlmemory.h:187](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlmemory.h#L187)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_0d5822a6d3ccbc5b).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlMemBlocks`](../../docs/core_catalog/bindings/document.lm2#L117088)

  Предоставляет количество областей memory, выделенных в данный момент.

  **Результат:** int, представляющий количество блоков

  **Форма вызова [`xmlMemBlocks`](../../docs/core_catalog/bindings/document.lm2#L117088):**

  ```lm2
  document\xml\libxml2\xmlMemBlocks()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [xmlmemory.c:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlmemory.c&lang=ru#line-300)

  Источник: [xmlmemory.c:293](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlmemory.c#L293) · [xmlmemory.h:164](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlmemory.h#L164)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_7a6f2fef2d2e026c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlMemDisplay`](../../docs/core_catalog/bindings/document.lm2#L117517)

  **Форма вызова [`xmlMemDisplay`](../../docs/core_catalog/bindings/document.lm2#L117517):**

  ```lm2
  document\xml\libxml2\xmlMemDisplay(input_fp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlmemory.c:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlmemory.c&lang=ru#line-324)

  Источник: [xmlmemory.h:167](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlmemory.h#L167)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_bb161ff40b106261).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlMemDisplayLast`](../../docs/core_catalog/bindings/document.lm2#L109136)

  **Форма вызова [`xmlMemDisplayLast`](../../docs/core_catalog/bindings/document.lm2#L109136):**

  ```lm2
  document\xml\libxml2\xmlMemDisplayLast(input_fp input_nbBytes)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlmemory.c:315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlmemory.c&lang=ru#line-315)

  Источник: [xmlmemory.h:170](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlmemory.h#L170)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_6c7fdb579a54caa7).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlMemFree`](../../docs/core_catalog/bindings/document.lm2#L117507)

  эквивалент free() с проверкой ошибок.

  **Форма вызова [`xmlMemFree`](../../docs/core_catalog/bindings/document.lm2#L117507):**

  ```lm2
  document\xml\libxml2\xmlMemFree(input_ptr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlmemory.c:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlmemory.c&lang=ru#line-185)

  Источник: [xmlmemory.c:179](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlmemory.c#L179) · [xmlmemory.h:182](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlmemory.h#L182)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_813ea9d5d61cb980).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlMemGet`](../../docs/core_catalog/bindings/document.lm2#L112547)

  Предоставляет function доступа к memory, которые используются в данный момент.

  **Результат:** 0 об успехе

  **Форма вызова [`xmlMemGet`](../../docs/core_catalog/bindings/document.lm2#L112547):**

  ```lm2
  document\xml\libxml2\xmlMemGet(input_freeFunc input_mallocFunc input_reallocFunc input_strdupFunc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlmemory.c:480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlmemory.c&lang=ru#line-480)

  Источник: [xmlmemory.c:470](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlmemory.c#L470) · [xmlmemory.h:124](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlmemory.h#L124)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_b4f15af6e4d1b62b).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlMemMalloc`](../../docs/core_catalog/bindings/document.lm2#L120457)

  эквивалент malloc() с регистрацией информации о распределении.

  **Результат:** pointer на выделенную область или NULL в случае нехватки memory.

  **Форма вызова [`xmlMemMalloc`](../../docs/core_catalog/bindings/document.lm2#L120457):**

  ```lm2
  document\xml\libxml2\xmlMemMalloc(input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlmemory.c:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlmemory.c&lang=ru#line-95)

  Источник: [xmlmemory.c:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlmemory.c#L88) · [xmlmemory.h:178](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlmemory.h#L178)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_5134e70d49ea3c32).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlMemRealloc`](../../docs/core_catalog/bindings/document.lm2#L109782)

  эквивалент realloc() с регистрацией информации о распределении.

  **Результат:** pointer на выделенную область или NULL в случае нехватки memory.

  **Форма вызова [`xmlMemRealloc`](../../docs/core_catalog/bindings/document.lm2#L109782):**

  ```lm2
  document\xml\libxml2\xmlMemRealloc(input_ptr input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlmemory.c:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlmemory.c&lang=ru#line-142)

  Источник: [xmlmemory.c:134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlmemory.c#L134) · [xmlmemory.h:180](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlmemory.h#L180)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_45796312e8a24ef2).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlMemSetup`](../../docs/core_catalog/bindings/document.lm2#L116787)

  Способ перегрузки существующих function. function xmlGc имеет дополнительную запись для распределения atomic блоков, полезную для memory allocator со сборкой мусора.

  **Результат:** 0 об успехе

  **Форма вызова [`xmlMemSetup`](../../docs/core_catalog/bindings/document.lm2#L116787):**

  ```lm2
  document\xml\libxml2\xmlMemSetup(input_freeFunc input_mallocFunc input_reallocFunc input_strdupFunc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlmemory.c:452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlmemory.c&lang=ru#line-452)

  Источник: [xmlmemory.c:438](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlmemory.c#L438) · [xmlmemory.h:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlmemory.h#L113)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_16575edb95920a18).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlMemShow`](../../docs/core_catalog/bindings/document.lm2#L109124)

  **Форма вызова [`xmlMemShow`](../../docs/core_catalog/bindings/document.lm2#L109124):**

  ```lm2
  document\xml\libxml2\xmlMemShow(input_fp input_nr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlmemory.c:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlmemory.c&lang=ru#line-334)

  Источник: [xmlmemory.h:173](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlmemory.h#L173)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_efa75a0fe7dba515).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlMemSize`](../../docs/core_catalog/bindings/document.lm2#L117498)

  Они специфичны для оболочки отладочной memory XML.

  **Результат:** размер memory allocation.

  **Форма вызова [`xmlMemSize`](../../docs/core_catalog/bindings/document.lm2#L117498):**

  ```lm2
  document\xml\libxml2\xmlMemSize(input_ptr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlmemory.c:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlmemory.c&lang=ru#line-269)

  Источник: [xmlmemory.c:263](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlmemory.c#L263) · [xmlmemory.h:156](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlmemory.h#L156)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_537591d3550a8c0a).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlMemStrdupLoc`](../../docs/core_catalog/bindings/document.lm2#L108430)

  **Форма вызова [`xmlMemStrdupLoc`](../../docs/core_catalog/bindings/document.lm2#L108430):**

  ```lm2
  document\xml\libxml2\xmlMemStrdupLoc(input_str input_file input_line)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlmemory.c:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlmemory.c&lang=ru#line-222)

  Источник: [xmlmemory.h:196](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlmemory.h#L196)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_4e0200ba4edd65ff).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlMemUsed`](../../docs/core_catalog/bindings/document.lm2#L117095)

  Предоставляет объем memory, выделенный в данный момент

  **Результат:** int, представляющий объем выделенной memory.

  **Форма вызова [`xmlMemUsed`](../../docs/core_catalog/bindings/document.lm2#L117095):**

  ```lm2
  document\xml\libxml2\xmlMemUsed()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [xmlmemory.c:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlmemory.c&lang=ru#line-289)

  Источник: [xmlmemory.c:282](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlmemory.c#L282) · [xmlmemory.h:162](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlmemory.h#L162)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_2fdfd7eefc2fc7d0).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlMemoryStrdup`](../../docs/core_catalog/bindings/document.lm2#L108037)

  эквивалент strdup() с протоколированием информации о выделении.

  **Результат:** pointer на новую string или NULL, если произошла ошибка выделения.

  **Форма вызова [`xmlMemoryStrdup`](../../docs/core_catalog/bindings/document.lm2#L108037):**

  ```lm2
  document\xml\libxml2\xmlMemoryStrdup(input_str)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlmemory.c:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlmemory.c&lang=ru#line-235)

  Источник: [xmlmemory.c:228](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlmemory.c#L228) · [xmlmemory.h:184](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlmemory.h#L184)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_11a6d2d8e5a43151).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlModuleFree`](../../docs/core_catalog/bindings/document.lm2#L118833)

  Операции освобождения освобождают данные, связанные с модулем, но не выгружают связанную общую библиотеку, которая, возможно, все еще используется.

  **Результат:** 0 в случае успеха, -1 в случае ошибки argument.

  **Форма вызова [`xmlModuleFree`](../../docs/core_catalog/bindings/document.lm2#L118833):**

  ```lm2
  document\xml\libxml2\xmlModuleFree(input_module)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlmodule.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlmodule.c&lang=ru#line-150)

  Источник: [xmlmodule.c:139](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlmodule.c#L139) · [xmlmodule.h:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlmodule.h#L52)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_7e04a226cc0bb608).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlReallocLoc`](../../docs/core_catalog/bindings/document.lm2#L109798)

  **Форма вызова [`xmlReallocLoc`](../../docs/core_catalog/bindings/document.lm2#L109798):**

  ```lm2
  document\xml\libxml2\xmlReallocLoc(input_ptr input_size input_file input_line)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlmemory.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlmemory.c&lang=ru#line-128)

  Источник: [xmlmemory.h:190](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlmemory.h#L190)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_f6ab69758c57772c).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

### Диагностика

| Аргументы | Назначение и использование |
| --- | --- |
| `ctx` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `handler`, `ctx`, `err`, `module`, `data`, `channel`, `from`, `to` | Ошибка, место копирования/результата и обработчик диагностики с пользовательским состоянием. Module выбирает загруженный модуль для служебных операций. |

- [`document\xml\xmlCopyError`](../../docs/core_catalog/bindings/document.lm2#L110429)

  Скопируйте ошибку.

  **Результат:** 0 в случае успеха и -1 в случае ошибки.

  **Форма вызова [`xmlCopyError`](../../docs/core_catalog/bindings/document.lm2#L110429):**

  ```lm2
  document\xml\libxml2\xmlCopyError(input_from input_to)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [error.c:990](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ferror.c&lang=ru#line-990)

  Источник: [error.c:982](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/error.c#L982) · [xmlerror.h:1059](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlerror.h#L1059)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_cafdd1f0e693c195).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlFormatError`](../../docs/core_catalog/bindings/document.lm2#L110443)

  Сообщите об ошибке форматирования в callback, подобный printf.

  **Форма вызова [`xmlFormatError`](../../docs/core_catalog/bindings/document.lm2#L110443):**

  ```lm2
  document\xml\libxml2\xmlFormatError(input_err input_channel input_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [error.c:413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ferror.c&lang=ru#line-413)

  Источник: [error.c:401](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/error.c#L401) · [xmlerror.h:1041](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlerror.h#L1041)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_76af3a167cd41727).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlGetLastError`](../../docs/core_catalog/bindings/document.lm2#L117149)

  Расширенные процедуры получения информации об ошибках

  **Результат:** pointer на ошибку

  **Форма вызова [`xmlGetLastError`](../../docs/core_catalog/bindings/document.lm2#L117149):**

  ```lm2
  document\xml\libxml2\xmlGetLastError()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [error.c:935](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ferror.c&lang=ru#line-935)

  Источник: [error.c:929](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/error.c#L929) · [xmlerror.h:1045](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlerror.h#L1045)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_d784b11b457f2f3d).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlInitializeDict`](../../docs/core_catalog/bindings/document.lm2#L116969)

  Инициализатор

  **Результат:** 0.

  **Форма вызова [`xmlInitializeDict`](../../docs/core_catalog/bindings/document.lm2#L116969):**

  ```lm2
  document\xml\libxml2\xmlInitializeDict()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [dict.c:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fdict.c&lang=ru#line-89)

  Источник: [dict.c:83](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/dict.c#L83) · [dict.h:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/dict.h#L31)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_f9c56c86cb417668).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlModuleClose`](../../docs/core_catalog/bindings/document.lm2#L118825)

  Операции закрытия выгружают связанный модуль и освобождают данные, связанные с модулем.

  **Результат:** 0 в случае успеха, -1 в случае ошибки argument и -2, если модуль не удалось закрыть/выгрузить.

  **Форма вызова [`xmlModuleClose`](../../docs/core_catalog/bindings/document.lm2#L118825):**

  ```lm2
  document\xml\libxml2\xmlModuleClose(input_module)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlmodule.c:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlmodule.c&lang=ru#line-123)

  Источник: [xmlmodule.c:112](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlmodule.c#L112) · [xmlmodule.h:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlmodule.h#L49)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_64b11b8f440a9881).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlModuleOpen`](../../docs/core_catalog/bindings/document.lm2#L108577)

  **Форма вызова [`xmlModuleOpen`](../../docs/core_catalog/bindings/document.lm2#L108577):**

  ```lm2
  document\xml\libxml2\xmlModuleOpen(input_filename input_options)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlmodule.c:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlmodule.c&lang=ru#line-60)

  Источник: [xmlmodule.h:40](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlmodule.h#L40)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_72f5c0b40cd9a106).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlModuleSymbol`](../../docs/core_catalog/bindings/document.lm2#L113088)

  Поиск адреса символа в данном модуле

  **Результат:** 0, если символ был найден, или -1, в случае ошибки.

  **Форма вызова [`xmlModuleSymbol`](../../docs/core_catalog/bindings/document.lm2#L113088):**

  ```lm2
  document\xml\libxml2\xmlModuleSymbol(input_module input_name input_result)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xmlmodule.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlmodule.c&lang=ru#line-97)

  Источник: [xmlmodule.c:81](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlmodule.c#L81) · [xmlmodule.h:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlmodule.h#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_3e27f93c04bd8282).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlResetError`](../../docs/core_catalog/bindings/document.lm2#L118668)

  Сбросьте ошибку до успеха.

  **Форма вызова [`xmlResetError`](../../docs/core_catalog/bindings/document.lm2#L118668):**

  ```lm2
  document\xml\libxml2\xmlResetError(input_err)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [error.c:950](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ferror.c&lang=ru#line-950)

  Источник: [error.c:944](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/error.c#L944) · [xmlerror.h:1057](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlerror.h#L1057)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_64209555d8cd6819).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlResetLastError`](../../docs/core_catalog/bindings/document.lm2#L117292)

  Сбросить последнюю ошибку до успеха.

  **Форма вызова [`xmlResetLastError`](../../docs/core_catalog/bindings/document.lm2#L117292):**

  ```lm2
  document\xml\libxml2\xmlResetLastError()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [error.c:974](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ferror.c&lang=ru#line-974)

  Источник: [error.c:970](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/error.c#L970) · [xmlerror.h:1051](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlerror.h#L1051)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_8aa0495ad4205140).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSetGenericErrorFunc`](../../docs/core_catalog/bindings/document.lm2#L109836)

  Локальная переменная thread, содержащая пользовательские данные для структурированного обработчика ошибок.

  **Форма вызова [`xmlSetGenericErrorFunc`](../../docs/core_catalog/bindings/document.lm2#L109836):**

  ```lm2
  document\xml\libxml2\xmlSetGenericErrorFunc(input_ctx input_handler)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [error.c:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ferror.c&lang=ru#line-272)

  Источник: [error.c:243](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/error.c#L243) · [xmlerror.h:991](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlerror.h#L991)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_cbfddf91f0b145ae).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSetStructuredErrorFunc`](../../docs/core_catalog/bindings/document.lm2#L109860)

  Установите локальный для thread обработчик "structured" и context для сообщений об ошибках.

  **Форма вызова [`xmlSetStructuredErrorFunc`](../../docs/core_catalog/bindings/document.lm2#L109860):**

  ```lm2
  document\xml\libxml2\xmlSetStructuredErrorFunc(input_ctx input_handler)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [error.c:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ferror.c&lang=ru#line-318)

  Источник: [error.c:280](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/error.c#L280) · [xmlerror.h:1004](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlerror.h#L1004)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_5327ae164aefb627).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlThrDefSetGenericErrorFunc`](../../docs/core_catalog/bindings/document.lm2#L109825)

  Установите значение по умолчанию для каждого thread.

  **Форма вызова [`xmlThrDefSetGenericErrorFunc`](../../docs/core_catalog/bindings/document.lm2#L109825):**

  ```lm2
  document\xml\libxml2\xmlThrDefSetGenericErrorFunc(input_ctx input_handler)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [globals.c:866](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fglobals.c&lang=ru#line-866)

  Источник: [globals.c:857](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/globals.c#L857) · [xmlerror.h:1009](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlerror.h#L1009)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_688e371aa47cbe99).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlThrDefSetStructuredErrorFunc`](../../docs/core_catalog/bindings/document.lm2#L109849)

  Установите значение по умолчанию для каждого thread.

  **Форма вызова [`xmlThrDefSetStructuredErrorFunc`](../../docs/core_catalog/bindings/document.lm2#L109849):**

  ```lm2
  document\xml\libxml2\xmlThrDefSetStructuredErrorFunc(input_ctx input_handler)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [globals.c:885](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fglobals.c&lang=ru#line-885)

  Источник: [globals.c:876](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/globals.c#L876) · [xmlerror.h:1013](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlerror.h#L1013)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#method-capi_eff0f3893fe11c0b).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Libxml2](https://ru.wikipedia.org/wiki/Libxml2) · [Репозиторий: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

[Все группы операторов](../operators.ru.md) · [Документы XML](document-xml.ru.md)
