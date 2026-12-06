# Память, ошибки и параметры

Память, ошибки и параметры — библиотека libxml2.

[Все группы операторов](../operators.ru.md) · [Документы XML](document-xml.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\xml`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| libxml2 | [Справка](../../docs/core_catalog/bindings/scientific_formats_libxml2.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L96313) | Разбор, создание и изменение XML, поиск XPath и проверка документов. |

<a id="purpose-utilities"></a>
## Память, ошибки и параметры

Словари интернируют имена, хеш-таблицы связывают ключи с данными, а обработчики ошибок передают диагностику. Объекты освобождаются тем API, которое их создало.

### Интернированные имена

| Аргументы | Назначение и использование |
| --- | --- |
| `dict`, `name`, `len`, `sub`, `prefix`, `str`, `limit` | Словарь интернированных строк, имя с длиной и необязательным префиксом. Sub задаёт родительский словарь для нового дочернего, limit ограничивает занимаемую память. |

- [`document\xml\xmlDictCleanup`](../../docs/core_catalog/bindings/document.lm2#L106324)

  Cleanup function

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlDictCleanup()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [dict.c:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/dict.c#L102) · [dict.h:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/dict.h#L75)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_77bac484c83577c8).

- [`document\xml\xmlDictCreate`](../../docs/core_catalog/bindings/document.lm2#L106520)

  Constructor and destructor.

  **Результат:** the newly created dictionary, or NULL if an error occurred.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlDictCreate()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [dict.c:258](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/dict.c#L258) · [dict.h:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/dict.h#L37)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_4c74524d1eb921fd).

- [`document\xml\xmlDictCreateSub`](../../docs/core_catalog/bindings/document.lm2#L107121)

  Create a new dictionary, inheriting strings from the read-only dictionary `sub`. On lookup, strings are first searched in the new dictionary, then in `sub`, and if not found are created in the new dictionary.

  **Результат:** the newly created dictionary, or NULL if an error occurred.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlDictCreateSub(sub := input_sub)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dict.c:287](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/dict.c#L287) · [dict.h:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/dict.h#L48)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_0ada64be3e683c12).

- [`document\xml\xmlDictExists`](../../docs/core_catalog/bindings/document.lm2#L101023)

  Check if a string exists in the dictionary.

  **Результат:** the internal copy of the name or NULL if not found.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlDictExists(dict := input_dict; name := input_name; len := input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dict.c:860](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/dict.c#L860) · [dict.h:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/dict.h#L62)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_4344b38b29bf944a).

- [`document\xml\xmlDictFree`](../../docs/core_catalog/bindings/document.lm2#L107109)

  Free the hash `dict` and its contents. The userdata is deallocated with `f` if provided.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlDictFree(dict := input_dict)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dict.c:323](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/dict.c#L323) · [dict.h:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/dict.h#L52)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_8eacc44a6dd3ce9d).

- [`document\xml\xmlDictGetUsage`](../../docs/core_catalog/bindings/document.lm2#L107100)

  Get how much memory is used by a dictionary for strings Added in 2.9.0

  **Результат:** the amount of strings allocated

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlDictGetUsage(dict := input_dict)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dict.c:422](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/dict.c#L422) · [dict.h:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/dict.h#L46)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_7808f043e1e507e9).

- [`document\xml\xmlDictLookup`](../../docs/core_catalog/bindings/document.lm2#L101032)

  Lookup of entry in the dictionary.

  **Результат:** the interned copy of the string or NULL if a memory allocation
  failed.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlDictLookup(dict := input_dict; name := input_name; len := input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dict.c:815](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/dict.c#L815) · [dict.h:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/dict.h#L54)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_51bea1f72a3034e7).

- [`document\xml\xmlDictOwns`](../../docs/core_catalog/bindings/document.lm2#L101007)

  check if a string is owned by the dictionary

  **Результат:** 1 if true, 0 if false and -1 in case of error
  -1 in case of error

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlDictOwns(dict := input_dict; str := input_str)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dict.c:362](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/dict.c#L362) · [dict.h:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/dict.h#L70)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_d9876cd827ac023c).

- [`document\xml\xmlDictQLookup`](../../docs/core_catalog/bindings/document.lm2#L100993)

  Lookup the QName `prefix:name` and add it to the dictionary if it wasn't found.

  **Результат:** the interned copy of the string or NULL if a memory allocation
  failed.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlDictQLookup(dict := input_dict; prefix := input_prefix; name := input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dict.c:878](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/dict.c#L878) · [dict.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/dict.h#L66)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_21f12af44723fda1).

- [`document\xml\xmlDictReference`](../../docs/core_catalog/bindings/document.lm2#L107082)

  Increment the reference counter of a dictionary

  **Результат:** 0 in case of success and -1 in case of error

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlDictReference(dict := input_dict)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dict.c:308](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/dict.c#L308) · [dict.h:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/dict.h#L50)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_ca831124f85d1bcd).

- [`document\xml\xmlDictSetLimit`](../../docs/core_catalog/bindings/document.lm2#L101046)

  Set a size limit for the dictionary Added in 2.9.0

  **Результат:** the previous limit of the dictionary or 0

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlDictSetLimit(dict := input_dict; limit := input_limit)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dict.c:403](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/dict.c#L403) · [dict.h:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/dict.h#L43)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_e5d8f7577d5b56b9).

- [`document\xml\xmlDictSize`](../../docs/core_catalog/bindings/document.lm2#L107089)

  Query the number of elements installed in the hash `dict`.

  **Результат:** the number of elements in the dictionary or
  -1 in case of error

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlDictSize(dict := input_dict)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dict.c:387](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/dict.c#L387) · [dict.h:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/dict.h#L73)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_dcda9fdfbccfeb9c).

### Хеш-таблицы

| Аргументы | Назначение и использование |
| --- | --- |
| `hash`, `name`, `name2`, `userdata`, `name3`, `dealloc`, `data`, `scan` | Хеш-таблица с составным ключом из одного–трёх имён и значением. Scan/dealloc/copy задают обход, освобождение и копирование значений. |

- [`document\xml\xmlHashAdd`](../../docs/core_catalog/bindings/document.lm2#L102206)

  Add a new entry to the hash table.

  **Результат:** 1 on success, 0 if an entry exists and -1 in case of error.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlHashAdd(hash := input_hash; name := input_name; userdata := input_userdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [hash.c:596](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/hash.c#L596) · [hash.h:106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/hash.h#L106)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_e98aeac219b9fa05).

- [`document\xml\xmlHashAdd2`](../../docs/core_catalog/bindings/document.lm2#L102235)

  Add a hash table entry with two strings as key.

  **Результат:** 1 on success, 0 if an entry exists and -1 in case of error.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlHashAdd2(hash := input_hash; name := input_name; name2 := input_name2; userdata := input_userdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [hash.c:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/hash.c#L614) · [hash.h:123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/hash.h#L123)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_e4a686026d4b57ed).

- [`document\xml\xmlHashAdd3`](../../docs/core_catalog/bindings/document.lm2#L102139)

  Add a hash table entry with three strings as key.

  **Результат:** 1 on success, 0 if an entry exists and -1 in case of error.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlHashAdd3(hash := input_hash; name := input_name; name2 := input_name2; name3 := input_name3; userdata := input_userdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [hash.c:633](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/hash.c#L633) · [hash.h:139](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/hash.h#L139)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_172df206d7790fe2).

- [`document\xml\xmlHashAddEntry`](../../docs/core_catalog/bindings/document.lm2#L102217)

  Add a hash table entry. If an entry with this key already exists, payload will not be updated and -1 is returned. This return value can't be distinguished from out-of-memory errors, so this function should be used with care.

  **Результат:** 0 on success and -1 in case of error.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlHashAddEntry(hash := input_hash; name := input_name; userdata := input_userdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [hash.c:654](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/hash.c#L654) · [hash.h:114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/hash.h#L114)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_574834059f679550).

- [`document\xml\xmlHashAddEntry2`](../../docs/core_catalog/bindings/document.lm2#L102245)

  Add a hash table entry with two strings as key.

  **Результат:** 0 on success and -1 in case of error.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlHashAddEntry2(hash := input_hash; name := input_name; name2 := input_name2; userdata := input_userdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [hash.c:680](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/hash.c#L680) · [hash.h:128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/hash.h#L128)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_5df800638bc2afc4).

- [`document\xml\xmlHashAddEntry3`](../../docs/core_catalog/bindings/document.lm2#L102150)

  Add a hash table entry with three strings as key.

  **Результат:** 0 on success and -1 in case of error.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlHashAddEntry3(hash := input_hash; name := input_name; name2 := input_name2; name3 := input_name3; userdata := input_userdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [hash.c:704](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/hash.c#L704) · [hash.h:145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/hash.h#L145)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_341c4269c8e5b101).

- [`document\xml\xmlHashCopy`](../../docs/core_catalog/bindings/document.lm2#L102395)

  **Результат:** the new table or NULL if a memory allocation failed.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlHashCopy(hash := input_hash; copy := input_copy)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [hash.c:1150](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/hash.c#L1150) · [hash.h:219](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/hash.h#L219)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_f1e05033c9bfb69f).

- [`document\xml\xmlHashCopySafe`](../../docs/core_catalog/bindings/document.lm2#L102412)

  Helpers.

  **Результат:** the new table or NULL if a memory allocation failed.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlHashCopySafe(hash := input_hash; copy := input_copy; dealloc := input_dealloc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [hash.c:1098](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/hash.c#L1098) · [hash.h:211](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/hash.h#L211)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_771a8c8a7c48a0f2).

- [`document\xml\xmlHashCreate`](../../docs/core_catalog/bindings/document.lm2#L97520)

  Constructor and destructor.

  **Результат:** the newly created object, or NULL if a memory allocation failed.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlHashCreate(size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [hash.c:150](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/hash.c#L150) · [hash.h:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/hash.h#L91)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_71fbdccae17b3fd1).

- [`document\xml\xmlHashCreateDict`](../../docs/core_catalog/bindings/document.lm2#L99323)

  Create a new hash table backed by a dictionary. This can reduce resource usage considerably if most keys passed to API functions originate from this dictionary.

  **Результат:** the newly created object, or NULL if a memory allocation failed.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlHashCreateDict(size := input_size; dict := input_dict)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [hash.c:195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/hash.c#L195) · [hash.h:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/hash.h#L97)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_92d7f3499865ad62).

- [`document\xml\xmlHashDefaultDeallocator`](../../docs/core_catalog/bindings/document.lm2#L99636)

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlHashDefaultDeallocator(entry := input_entry; name := input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [hash.h:103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/hash.h#L103)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_6c2a50b0c1ac33f0).

- [`document\xml\xmlHashFree`](../../docs/core_catalog/bindings/document.lm2#L102424)

  Free the hash and its contents. The payload is deallocated with `dealloc` if provided.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlHashFree(hash := input_hash; dealloc := input_dealloc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [hash.c:216](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/hash.c#L216) · [hash.h:100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/hash.h#L100)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_a5a40e0fe0ef99eb).

- [`document\xml\xmlHashLookup`](../../docs/core_catalog/bindings/document.lm2#L102382)

  Retrieve the payload.

  **Результат:** a pointer to the payload or NULL if no entry was found.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlHashLookup(hash := input_hash; name := input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [hash.c:803](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/hash.c#L803) · [hash.h:177](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/hash.h#L177)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_95bfb46660a7642e).

- [`document\xml\xmlHashLookup2`](../../docs/core_catalog/bindings/document.lm2#L102084)

  Find the payload specified by the (`key`, `key2`) tuple.

  **Результат:** a pointer to the payload or NULL if no entry was found.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlHashLookup2(hash := input_hash; name := input_name; name2 := input_name2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [hash.c:815](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/hash.c#L815) · [hash.h:184](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/hash.h#L184)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_080778255b48bea0).

- [`document\xml\xmlHashLookup3`](../../docs/core_catalog/bindings/document.lm2#L102368)

  Find the payload specified by the (`key`, `key2`, `key3`) tuple.

  **Результат:** a pointer to the payload or NULL if no entry was found.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlHashLookup3(hash := input_hash; name := input_name; name2 := input_name2; name3 := input_name3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [hash.c:860](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/hash.c#L860) · [hash.h:188](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/hash.h#L188)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_84cafdb671adc108).

- [`document\xml\xmlHashQLookup`](../../docs/core_catalog/bindings/document.lm2#L102099)

  Find the payload specified by the QName `prefix:name` or `name`.

  **Результат:** a pointer to the payload or NULL if no entry was found.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlHashQLookup(hash := input_hash; prefix := input_prefix; name := input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [hash.c:829](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/hash.c#L829) · [hash.h:193](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/hash.h#L193)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_2e2ce14033ca1f69).

- [`document\xml\xmlHashQLookup2`](../../docs/core_catalog/bindings/document.lm2#L102052)

  Find the payload specified by the QNames tuple.

  **Результат:** a pointer to the payload or NULL if no entry was found.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlHashQLookup2(hash := input_hash; prefix := input_prefix; name := input_name; prefix2 := input_prefix2; name2 := input_name2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [hash.c:843](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/hash.c#L843) · [hash.h:197](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/hash.h#L197)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_46be4481bd4c4bff).

- [`document\xml\xmlHashQLookup3`](../../docs/core_catalog/bindings/document.lm2#L102311)

  Find the payload specified by the QNames tuple.

  **Результат:** a pointer to the payload or NULL if no entry was found.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlHashQLookup3(hash := input_hash; prefix := input_prefix; name := input_name; prefix2 := input_prefix2; name2 := input_name2; prefix3 := input_prefix3; name3 := input_name3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [hash.c:885](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/hash.c#L885) · [hash.h:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/hash.h#L203)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_ebfc0c6d2a15d6c7).

- [`document\xml\xmlHashRemoveEntry`](../../docs/core_catalog/bindings/document.lm2#L102068)

  Remove an entry from the hash table.

  **Результат:** 0 on success and -1 if no entry was found.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlHashRemoveEntry(hash := input_hash; name := input_name; dealloc := input_dealloc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [hash.c:1179](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/hash.c#L1179) · [hash.h:158](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/hash.h#L158)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_aa5991c1f2fc9169).

- [`document\xml\xmlHashRemoveEntry2`](../../docs/core_catalog/bindings/document.lm2#L102190)

  Remove an entry with two strings as key.

  **Результат:** 0 on success and -1 in case of error.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlHashRemoveEntry2(hash := input_hash; name := input_name; name2 := input_name2; dealloc := input_dealloc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [hash.c:1193](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/hash.c#L1193) · [hash.h:166](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/hash.h#L166)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_717f924e298fc815).

- [`document\xml\xmlHashRemoveEntry3`](../../docs/core_catalog/bindings/document.lm2#L102350)

  Remove an entry with three strings as key.

  **Результат:** 0 on success and -1 in case of error.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlHashRemoveEntry3(hash := input_hash; name := input_name; name2 := input_name2; name3 := input_name3; dealloc := input_dealloc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [hash.c:1210](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/hash.c#L1210) · [hash.h:171](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/hash.h#L171)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_fe3fe45814e7141d).

- [`document\xml\xmlHashScan`](../../docs/core_catalog/bindings/document.lm2#L102452)

  Scan the hash `table` and apply `scan` to each value.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlHashScan(hash := input_hash; scan := input_scan; data := input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [hash.c:951](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/hash.c#L951) · [hash.h:224](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/hash.h#L224)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_e0083b1af1cf559f).

- [`document\xml\xmlHashScan3`](../../docs/core_catalog/bindings/document.lm2#L102287)

  Scan the hash `table` and apply `scan` to each value matching (`key`, `key2`, `key3`) tuple. If one of the keys is null, the comparison is considered to match.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlHashScan3(hash := input_hash; name := input_name; name2 := input_name2; name3 := input_name3; scan := input_scan; data := input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [hash.c:1015](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/hash.c#L1015) · [hash.h:228](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/hash.h#L228)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_e51f3242a0b0f433).

- [`document\xml\xmlHashScanFull`](../../docs/core_catalog/bindings/document.lm2#L102438)

  Scan the hash `table` and apply `scan` to each value.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlHashScanFull(hash := input_hash; scan := input_scan; data := input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [hash.c:966](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/hash.c#L966) · [hash.h:235](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/hash.h#L235)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_065a7c0b414d554e).

- [`document\xml\xmlHashScanFull3`](../../docs/core_catalog/bindings/document.lm2#L102266)

  Scan the hash `table` and apply `scan` to each value matching (`key`, `key2`, `key3`) tuple. If one of the keys is null, the comparison is considered to match.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlHashScanFull3(hash := input_hash; name := input_name; name2 := input_name2; name3 := input_name3; scan := input_scan; data := input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [hash.c:1037](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/hash.c#L1037) · [hash.h:239](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/hash.h#L239)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_e148024f064e89dc).

- [`document\xml\xmlHashSize`](../../docs/core_catalog/bindings/document.lm2#L107316)

  Query the number of elements in the hash table.

  **Результат:** the number of elements in the hash table or
  -1 in case of error.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlHashSize(hash := input_hash)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [hash.c:1165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/hash.c#L1165) · [hash.h:222](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/hash.h#L222)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_b9bfdc7ea780998a).

- [`document\xml\xmlHashUpdateEntry`](../../docs/core_catalog/bindings/document.lm2#L102330)

  Add a hash table entry. If an entry with this key already exists, the old payload will be freed and updated with the new value.

  **Результат:** 0 in case of success, -1 if a memory allocation failed.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlHashUpdateEntry(hash := input_hash; name := input_name; userdata := input_userdata; dealloc := input_dealloc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [hash.c:730](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/hash.c#L730) · [hash.h:118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/hash.h#L118)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_ff190d810b3faf79).

- [`document\xml\xmlHashUpdateEntry2`](../../docs/core_catalog/bindings/document.lm2#L102119)

  Add a hash table entry with two strings as key.

  **Результат:** 0 on success and -1 in case of error.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlHashUpdateEntry2(hash := input_hash; name := input_name; name2 := input_name2; userdata := input_userdata; dealloc := input_dealloc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [hash.c:752](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/hash.c#L752) · [hash.h:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/hash.h#L133)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_7ac8310bc4afbc4b).

- [`document\xml\xmlHashUpdateEntry3`](../../docs/core_catalog/bindings/document.lm2#L102172)

  Add a hash table entry with three strings as key.

  **Результат:** 0 on success and -1 in case of error.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlHashUpdateEntry3(hash := input_hash; name := input_name; name2 := input_name2; name3 := input_name3; userdata := input_userdata; dealloc := input_dealloc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [hash.c:777](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/hash.c#L777) · [hash.h:151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/hash.h#L151)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_d2dd3ccb95d21b34).

### Выделение и учёт памяти

| Аргументы | Назначение и использование |
| --- | --- |
| `size`, `ptr`, `freeFunc`, `mallocFunc`, `reallocFunc`, `strdupFunc`, `file`, `line` | Размер/адрес выделения и согласованный набор аллокаторов. File/line задают место выделения для учёта памяти. |

- [`document\xml\xmlCleanupMemory`](../../docs/core_catalog/bindings/document.lm2#L106307)

  Cleanup of the memory layer.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlCleanupMemory()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [xmlmemory.c:410](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlmemory.c#L410) · [xmlmemory.h:150](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlmemory.h#L150)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_01424376bd35b49c).

- [`document\xml\xmlGcMemGet`](../../docs/core_catalog/bindings/document.lm2#L102014)

  Provides the memory access functions set currently in use The mallocAtomicFunc is specialized for atomic block allocations (i.e. of areas useful for garbage collected memory allocators

  **Результат:** 0 on success

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlGcMemGet(freeFunc := input_freeFunc; mallocFunc := input_mallocFunc; mallocAtomicFunc := input_mallocAtomicFunc; reallocFunc := input_reallocFunc; strdupFunc := input_strdupFunc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlmemory.c:529](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlmemory.c#L529) · [xmlmemory.h:137](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlmemory.h#L137)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_e243184961eda2a2).

- [`document\xml\xmlGcMemSetup`](../../docs/core_catalog/bindings/document.lm2#L99045)

  Override the default memory access functions with a new set This has to be called before any other libxml routines ! The mallocAtomicFunc is specialized for atomic block allocations (i.e. of areas useful for garbage collected memory allocators

  **Результат:** 0 on success

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlGcMemSetup(freeFunc := input_freeFunc; mallocFunc := input_mallocFunc; mallocAtomicFunc := input_mallocAtomicFunc; reallocFunc := input_reallocFunc; strdupFunc := input_strdupFunc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlmemory.c:489](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlmemory.c#L489) · [xmlmemory.h:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlmemory.h#L130)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_38cc8fbce8220f1f).

- [`document\xml\xmlInitMemory`](../../docs/core_catalog/bindings/document.lm2#L106273)

  Initialization of the memory layer.

  **Результат:** 0.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlInitMemory()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [xmlmemory.c:391](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlmemory.c#L391) · [xmlmemory.h:143](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlmemory.h#L143)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_2813001eb4d3ea17).

- [`document\xml\xmlMallocAtomicLoc`](../../docs/core_catalog/bindings/document.lm2#L106227)

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlMallocAtomicLoc(size := input_size; file := input_file; line := input_line)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlmemory.h:193](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlmemory.h#L193)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_7f0c7a33cf0352c7).

- [`document\xml\xmlMallocLoc`](../../docs/core_catalog/bindings/document.lm2#L106234)

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlMallocLoc(size := input_size; file := input_file; line := input_line)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlmemory.h:187](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlmemory.h#L187)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_0d5822a6d3ccbc5b).

- [`document\xml\xmlMemBlocks`](../../docs/core_catalog/bindings/document.lm2#L106469)

  Provides the number of memory areas currently allocated

  **Результат:** an int representing the number of blocks

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlMemBlocks()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [xmlmemory.c:293](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlmemory.c#L293) · [xmlmemory.h:164](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlmemory.h#L164)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_7a6f2fef2d2e026c).

- [`document\xml\xmlMemDisplay`](../../docs/core_catalog/bindings/document.lm2#L106828)

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlMemDisplay(fp := input_fp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlmemory.h:167](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlmemory.h#L167)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_bb161ff40b106261).

- [`document\xml\xmlMemDisplayLast`](../../docs/core_catalog/bindings/document.lm2#L99846)

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlMemDisplayLast(fp := input_fp; nbBytes := input_nbBytes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlmemory.h:170](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlmemory.h#L170)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_6c7fdb579a54caa7).

- [`document\xml\xmlMemFree`](../../docs/core_catalog/bindings/document.lm2#L106818)

  a free() equivalent, with error checking.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlMemFree(ptr := input_ptr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlmemory.c:179](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlmemory.c#L179) · [xmlmemory.h:182](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlmemory.h#L182)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_813ea9d5d61cb980).

- [`document\xml\xmlMemGet`](../../docs/core_catalog/bindings/document.lm2#L102032)

  Provides the memory access functions set currently in use

  **Результат:** 0 on success

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlMemGet(freeFunc := input_freeFunc; mallocFunc := input_mallocFunc; reallocFunc := input_reallocFunc; strdupFunc := input_strdupFunc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlmemory.c:470](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlmemory.c#L470) · [xmlmemory.h:124](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlmemory.h#L124)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_b4f15af6e4d1b62b).

- [`document\xml\xmlMemMalloc`](../../docs/core_catalog/bindings/document.lm2#L109105)

  a malloc() equivalent, with logging of the allocation info.

  **Результат:** a pointer to the allocated area or NULL in case of lack of memory.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlMemMalloc(size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlmemory.c:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlmemory.c#L88) · [xmlmemory.h:178](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlmemory.h#L178)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_5134e70d49ea3c32).

- [`document\xml\xmlMemRealloc`](../../docs/core_catalog/bindings/document.lm2#L99806)

  a realloc() equivalent, with logging of the allocation info.

  **Результат:** a pointer to the allocated area or NULL in case of lack of memory.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlMemRealloc(ptr := input_ptr; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlmemory.c:134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlmemory.c#L134) · [xmlmemory.h:180](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlmemory.h#L180)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_45796312e8a24ef2).

- [`document\xml\xmlMemSetup`](../../docs/core_catalog/bindings/document.lm2#L99064)

  The way to overload the existing functions. The xmlGc function have an extra entry for atomic block allocations useful for garbage collected memory allocators

  **Результат:** 0 on success

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlMemSetup(freeFunc := input_freeFunc; mallocFunc := input_mallocFunc; reallocFunc := input_reallocFunc; strdupFunc := input_strdupFunc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlmemory.c:438](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlmemory.c#L438) · [xmlmemory.h:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlmemory.h#L113)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_16575edb95920a18).

- [`document\xml\xmlMemShow`](../../docs/core_catalog/bindings/document.lm2#L99872)

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlMemShow(fp := input_fp; nr := input_nr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlmemory.h:173](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlmemory.h#L173)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_efa75a0fe7dba515).

- [`document\xml\xmlMemSize`](../../docs/core_catalog/bindings/document.lm2#L106809)

  These are specific to the XML debug memory wrapper.

  **Результат:** the size of a memory allocation.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlMemSize(ptr := input_ptr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlmemory.c:263](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlmemory.c#L263) · [xmlmemory.h:156](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlmemory.h#L156)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_537591d3550a8c0a).

- [`document\xml\xmlMemStrdupLoc`](../../docs/core_catalog/bindings/document.lm2#L97822)

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlMemStrdupLoc(str := input_str; file := input_file; line := input_line)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlmemory.h:196](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlmemory.h#L196)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_4e0200ba4edd65ff).

- [`document\xml\xmlMemUsed`](../../docs/core_catalog/bindings/document.lm2#L106476)

  Provides the amount of memory currently allocated

  **Результат:** an int representing the amount of memory allocated.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlMemUsed()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [xmlmemory.c:282](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlmemory.c#L282) · [xmlmemory.h:162](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlmemory.h#L162)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_2fdfd7eefc2fc7d0).

- [`document\xml\xmlMemoryStrdup`](../../docs/core_catalog/bindings/document.lm2#L96568)

  a strdup() equivalent, with logging of the allocation info.

  **Результат:** a pointer to the new string or NULL if allocation error occurred.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlMemoryStrdup(str := input_str)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlmemory.c:228](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlmemory.c#L228) · [xmlmemory.h:184](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlmemory.h#L184)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_11a6d2d8e5a43151).

- [`document\xml\xmlModuleFree`](../../docs/core_catalog/bindings/document.lm2#L107469)

  The free operations free the data associated to the module but does not unload the associated shared library which may still be in use.

  **Результат:** 0 in case of success, -1 in case of argument error

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlModuleFree(module := input_module)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlmodule.c:139](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlmodule.c#L139) · [xmlmodule.h:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlmodule.h#L52)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_7e04a226cc0bb608).

- [`document\xml\xmlReallocLoc`](../../docs/core_catalog/bindings/document.lm2#L99822)

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlReallocLoc(ptr := input_ptr; size := input_size; file := input_file; line := input_line)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlmemory.h:190](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlmemory.h#L190)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_f6ab69758c57772c).

### Диагностика

| Аргументы | Назначение и использование |
| --- | --- |
| `ctx` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `handler`, `ctx`, `err`, `module`, `data`, `channel`, `from`, `to` | Ошибка, место копирования/результата и обработчик диагностики с пользовательским состоянием. Module выбирает загруженный модуль для служебных операций. |

- [`document\xml\xmlCopyError`](../../docs/core_catalog/bindings/document.lm2#L98866)

  Copy an error.

  **Результат:** 0 in case of success and -1 in case of error.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlCopyError(from := input_from; to := input_to)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [error.c:982](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/error.c#L982) · [xmlerror.h:1059](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlerror.h#L1059)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_cafdd1f0e693c195).

- [`document\xml\xmlFormatError`](../../docs/core_catalog/bindings/document.lm2#L98852)

  Report a formatted error to a printf-like callback.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlFormatError(err := input_err; channel := input_channel; data := input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [error.c:401](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/error.c#L401) · [xmlerror.h:1041](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlerror.h#L1041)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_76af3a167cd41727).

- [`document\xml\xmlGetLastError`](../../docs/core_catalog/bindings/document.lm2#L106421)

  Extended error information routines

  **Результат:** a pointer to the error

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlGetLastError()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [error.c:929](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/error.c#L929) · [xmlerror.h:1045](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlerror.h#L1045)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_d784b11b457f2f3d).

- [`document\xml\xmlInitializeDict`](../../docs/core_catalog/bindings/document.lm2#L106280)

  Initializer

  **Результат:** 0.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlInitializeDict()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [dict.c:83](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/dict.c#L83) · [dict.h:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/dict.h#L31)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_f9c56c86cb417668).

- [`document\xml\xmlModuleClose`](../../docs/core_catalog/bindings/document.lm2#L107461)

  The close operations unload the associated module and free the data associated to the module.

  **Результат:** 0 in case of success, -1 in case of argument error and -2
  if the module could not be closed/unloaded.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlModuleClose(module := input_module)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlmodule.c:112](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlmodule.c#L112) · [xmlmodule.h:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlmodule.h#L49)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_64b11b8f440a9881).

- [`document\xml\xmlModuleOpen`](../../docs/core_catalog/bindings/document.lm2#L97998)

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlModuleOpen(filename := input_filename; options := input_options)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlmodule.h:40](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlmodule.h#L40)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_72f5c0b40cd9a106).

- [`document\xml\xmlModuleSymbol`](../../docs/core_catalog/bindings/document.lm2#L102573)

  Lookup for a symbol address in the given module

  **Результат:** 0 if the symbol was found, or -1 in case of error

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlModuleSymbol(module := input_module; name := input_name; result := input_result)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlmodule.c:81](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlmodule.c#L81) · [xmlmodule.h:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlmodule.h#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_3e27f93c04bd8282).

- [`document\xml\xmlResetError`](../../docs/core_catalog/bindings/document.lm2#L107304)

  Reset the error to success.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlResetError(err := input_err)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [error.c:944](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/error.c#L944) · [xmlerror.h:1057](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlerror.h#L1057)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_64209555d8cd6819).

- [`document\xml\xmlResetLastError`](../../docs/core_catalog/bindings/document.lm2#L106633)

  Reset the last error to success.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlResetLastError()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [error.c:970](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/error.c#L970) · [xmlerror.h:1051](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlerror.h#L1051)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_8aa0495ad4205140).

- [`document\xml\xmlSetGenericErrorFunc`](../../docs/core_catalog/bindings/document.lm2#L99708)

  Thread-local variable containing user data for the structured error handler.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlSetGenericErrorFunc(ctx := input_ctx; handler := input_handler)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [error.c:243](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/error.c#L243) · [xmlerror.h:991](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlerror.h#L991)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_cbfddf91f0b145ae).

- [`document\xml\xmlSetStructuredErrorFunc`](../../docs/core_catalog/bindings/document.lm2#L99732)

  Set the thread-local "structured" handler and context for error messages.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlSetStructuredErrorFunc(ctx := input_ctx; handler := input_handler)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [error.c:280](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/error.c#L280) · [xmlerror.h:1004](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlerror.h#L1004)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_5327ae164aefb627).

- [`document\xml\xmlThrDefSetGenericErrorFunc`](../../docs/core_catalog/bindings/document.lm2#L99697)

  Set per-thread default value.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlThrDefSetGenericErrorFunc(ctx := input_ctx; handler := input_handler)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [globals.c:857](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/globals.c#L857) · [xmlerror.h:1009](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlerror.h#L1009)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_688e371aa47cbe99).

- [`document\xml\xmlThrDefSetStructuredErrorFunc`](../../docs/core_catalog/bindings/document.lm2#L99721)

  Set per-thread default value.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlThrDefSetStructuredErrorFunc(ctx := input_ctx; handler := input_handler)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [globals.c:876](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/globals.c#L876) · [xmlerror.h:1013](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlerror.h#L1013)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_eff0f3893fe11c0b).

[Все группы операторов](../operators.ru.md) · [Документы XML](document-xml.ru.md)
