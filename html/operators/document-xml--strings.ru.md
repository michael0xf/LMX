# Текст, кодировки и URI

Текст, кодировки и URI — библиотеки Apache APR-util и libxml2.

[Все группы операторов](../operators.ru.md) · [Документы XML](document-xml.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\xml`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L96098) | Дополнительные службы APR: кодирование, контейнеры, XML и доступ к данным. |
| libxml2 | [Справка](../../docs/core_catalog/bindings/scientific_formats_libxml2.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L96313) | Разбор, создание и изменение XML, поиск XPath и проверка документов. |

<a id="purpose-strings"></a>
## Текст, кодировки и URI

xmlChar обычно хранит байты UTF-8. Байтовая длина, число кодовых точек и длина записи URI — разные величины; преобразование кодировки и разбор URI имеют отдельные контексты.

### Строки xmlChar

| Аргументы | Назначение и использование |
| --- | --- |
| `cur`, `doc` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `len`, `utf`, `str`, `str1`, `str2`, `cur`, `add`, `start` | Строки xmlChar/UTF-8, добавляемый текст и предел длины. UTF8-варианты выбирают кодовые точки; обычные байтовые варианты считают байты. |

- [`document\xml\xmlStrEqual`](../../docs/core_catalog/bindings/document.lm2#L96905)

  Check if both strings are equal of have same content. Should be a bit more readable and faster than #xmlStrcmp

  **Результат:** 1 if they are equal, 0 if they are different

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlStrEqual(str1 := input_str1; str2 := input_str2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlstring.c:147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlstring.c#L147) · [xmlstring.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlstring.h#L77)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_aa13314a3fb6dc9b).

- [`document\xml\xmlStrPrintf`](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_270a2344c4baa1a8)

  **Форма вызова:** variadic arguments require a finite typed specialization

  Источник: [xmlstring.h:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlstring.h#L97)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_270a2344c4baa1a8).

- [`document\xml\xmlStrQEqual`](../../docs/core_catalog/bindings/document.lm2#L96833)

  Check if a QName is Equal to a given string

  **Результат:** 1 if they are equal, 0 if they are different

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlStrQEqual(pref := input_pref; name := input_name; str := input_str)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlstring.c:171](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlstring.c#L171) · [xmlstring.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlstring.h#L80)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_36f5904b5323596d).

- [`document\xml\xmlStrVPrintf`](../../docs/core_catalog/bindings/document.lm2#L100900)

  Formats `msg` and places result into `buf`.

  **Результат:** the number of characters written to `buf` or -1 if an error occurs.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlStrVPrintf(buf := input_buf; len := input_len; msg := input_msg; ap := input_ap)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlstring.c:539](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlstring.c#L539) · [xmlstring.h:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlstring.h#L102)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_be335a153c1b4179).

- [`document\xml\xmlStrcasecmp`](../../docs/core_catalog/bindings/document.lm2#L96913)

  a strcasecmp for xmlChar's

  **Результат:** the integer result of the comparison

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlStrcasecmp(str1 := input_str1; str2 := input_str2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlstring.c:257](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlstring.c#L257) · [xmlstring.h:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlstring.h#L70)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_d0387037c39814e8).

- [`document\xml\xmlStrcasestr`](../../docs/core_catalog/bindings/document.lm2#L96971)

  a case-ignoring strstr for xmlChar's

  **Результат:** the xmlChar * for the first occurrence or NULL.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlStrcasestr(str := input_str; val := input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlstring.c:347](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlstring.c#L347) · [xmlstring.h:60](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlstring.h#L60)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_ac0152d1a6c3b40b).

- [`document\xml\xmlStrcat`](../../docs/core_catalog/bindings/document.lm2#L100851)

  a strcat for array of xmlChar's. Since they are supposed to be encoded in UTF-8 or an encoding with 8bit based chars, we assume a termination mark of '0'.

  **Результат:** a new xmlChar * containing the concatenated string. The original
  `cur` is reallocated and should not be freed.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlStrcat(cur := input_cur; add := input_add)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlstring.c:491](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlstring.c#L491) · [xmlstring.h:86](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlstring.h#L86)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_086e88b7261d380d).

- [`document\xml\xmlStrchr`](../../docs/core_catalog/bindings/document.lm2#L98464)

  a strchr for xmlChar's

  **Результат:** the xmlChar * for the first occurrence or NULL.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlStrchr(str := input_str; val := input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlstring.c:303](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlstring.c#L303) · [xmlstring.h:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlstring.h#L54)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_c2415519d978b070).

- [`document\xml\xmlStrcmp`](../../docs/core_catalog/bindings/document.lm2#L96921)

  a strcmp for xmlChar's

  **Результат:** the integer result of the comparison

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlStrcmp(str1 := input_str1; str2 := input_str2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlstring.c:123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlstring.c#L123) · [xmlstring.h:63](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlstring.h#L63)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_80c56e302c2271be).

- [`document\xml\xmlStrdup`](../../docs/core_catalog/bindings/document.lm2#L96720)

  xmlChar handling

  **Результат:** a new xmlChar * or NULL

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlStrdup(cur := input_cur)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlstring.c:63](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlstring.c#L63) · [xmlstring.h:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlstring.h#L36)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_73fc332b7e49213b).

- [`document\xml\xmlStringGetNodeList`](../../docs/core_catalog/bindings/document.lm2#L98775)

  Parse an attribute value and build a node list with text and entity reference nodes. The resulting nodes will be associated with the document if provided. The document is also used to look up entities.

  **Результат:** a pointer to the first child or NULL if the value if empty
  or a memory allocation failed.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlStringGetNodeList(doc := input_doc; value := input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tree.c:1265](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L1265) · [tree.h:1237](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1237)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_b22947def191a7fe).

- [`document\xml\xmlStringLenGetNodeList`](../../docs/core_catalog/bindings/document.lm2#L98791)

  See #xmlStringGetNodeList.

  **Результат:** a pointer to the first child or NULL if the value if empty
  or a memory allocation failed.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlStringLenGetNodeList(doc := input_doc; value := input_value; len := input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tree.c:1245](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L1245) · [tree.h:1240](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1240)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_b4ed4bb22c3674c5).

- [`document\xml\xmlStrlen`](../../docs/core_catalog/bindings/document.lm2#L96946)

  length of a xmlChar's string

  **Результат:** the number of xmlChar contained in the ARRAY.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlStrlen(str := input_str)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlstring.c:397](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlstring.c#L397) · [xmlstring.h:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlstring.h#L84)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_de52a96810e94fae).

- [`document\xml\xmlStrncasecmp`](../../docs/core_catalog/bindings/document.lm2#L98375)

  a strncasecmp for xmlChar's

  **Результат:** the integer result of the comparison

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlStrncasecmp(str1 := input_str1; str2 := input_str2; len := input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlstring.c:279](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlstring.c#L279) · [xmlstring.h:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlstring.h#L73)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_c5679d1cb3eac491).

- [`document\xml\xmlStrncat`](../../docs/core_catalog/bindings/document.lm2#L100868)

  a strncat for array of xmlChar's, it will extend `cur` with the len first bytes of `add`. Note that if `len` < 0 then this is an API error and NULL will be returned.

  **Результат:** a new xmlChar *, the original `cur` is reallocated and should
  not be freed.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlStrncat(cur := input_cur; add := input_add; len := input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlstring.c:410](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlstring.c#L410) · [xmlstring.h:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlstring.h#L89)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_44eeb0202e74805a).

- [`document\xml\xmlStrncatNew`](../../docs/core_catalog/bindings/document.lm2#L98400)

  same as #xmlStrncat, but creates a new string. The original two strings are not freed. If `len` is < 0 then the length will be calculated automatically.

  **Результат:** a new xmlChar * or NULL

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlStrncatNew(str1 := input_str1; str2 := input_str2; len := input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlstring.c:454](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlstring.c#L454) · [xmlstring.h:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlstring.h#L93)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_905bee83e9a3a61d).

- [`document\xml\xmlStrncmp`](../../docs/core_catalog/bindings/document.lm2#L98384)

  a strncmp for xmlChar's

  **Результат:** the integer result of the comparison

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlStrncmp(str1 := input_str1; str2 := input_str2; len := input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlstring.c:196](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlstring.c#L196) · [xmlstring.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlstring.h#L66)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_2f5c8ebd314b52f4).

- [`document\xml\xmlStrndup`](../../docs/core_catalog/bindings/document.lm2#L98491)

  a strndup for array of xmlChar's

  **Результат:** a new xmlChar * or NULL

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlStrndup(cur := input_cur; len := input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlstring.c:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlstring.c#L42) · [xmlstring.h:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlstring.h#L42)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_7aebfb4fd836c669).

- [`document\xml\xmlStrstr`](../../docs/core_catalog/bindings/document.lm2#L96979)

  a strstr for xmlChar's

  **Результат:** the xmlChar * for the first occurrence or NULL.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlStrstr(str := input_str; val := input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlstring.c:321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlstring.c#L321) · [xmlstring.h:57](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlstring.h#L57)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_082919557b8527b8).

- [`document\xml\xmlStrsub`](../../docs/core_catalog/bindings/document.lm2#L98583)

  Extract a substring of a given string

  **Результат:** the xmlChar * for the first occurrence or NULL.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlStrsub(str := input_str; start := input_start; len := input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlstring.c:372](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlstring.c#L372) · [xmlstring.h:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlstring.h#L50)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_50eabf3aea988cd2).

- [`document\xml\xmlUTF8Charcmp`](../../docs/core_catalog/bindings/document.lm2#L97043)

  compares the two UCS4 values

  **Результат:** result of the compare as with #xmlStrncmp

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlUTF8Charcmp(utf1 := input_utf1; utf2 := input_utf2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlstring.c:744](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlstring.c#L744) · [xmlstring.h:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlstring.h#L133)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_20ea24761e460def).

- [`document\xml\xmlUTF8Size`](../../docs/core_catalog/bindings/document.lm2#L97054)

  calculates the internal size of a UTF8 character

  **Результат:** the numbers of bytes in the character, -1 on format error

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlUTF8Size(utf := input_utf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlstring.c:716](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlstring.c#L716) · [xmlstring.h:131](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlstring.h#L131)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_18d0684aa9520dc0).

- [`document\xml\xmlUTF8Strlen`](../../docs/core_catalog/bindings/document.lm2#L97061)

  compute the length of an UTF8 string, it doesn't do a full UTF8 checking of the content of the string.

  **Результат:** the number of characters in the string or -1 in case of error

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlUTF8Strlen(utf := input_utf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlstring.c:762](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlstring.c#L762) · [xmlstring.h:129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlstring.h#L129)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_b16970308d927675).

- [`document\xml\xmlUTF8Strloc`](../../docs/core_catalog/bindings/document.lm2#L97074)

  a function to provide the relative location of a UTF8 char

  **Результат:** the relative character position of the desired char
  or -1 if not found

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlUTF8Strloc(utf := input_utf; utfchar := input_utfchar)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlstring.c:1014](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlstring.c#L1014) · [xmlstring.h:122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlstring.h#L122)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_0609ab043ebf7d5e).

- [`document\xml\xmlUTF8Strndup`](../../docs/core_catalog/bindings/document.lm2#L98517)

  a strndup for array of UTF8's

  **Результат:** a new UTF8 * or NULL

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlUTF8Strndup(utf := input_utf; len := input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlstring.c:959](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlstring.c#L959) · [xmlstring.h:116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlstring.h#L116)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_2bdef006426d5e21).

- [`document\xml\xmlUTF8Strpos`](../../docs/core_catalog/bindings/document.lm2#L98530)

  a function to provide the equivalent of fetching a character from a string array

  **Результат:** a pointer to the UTF8 character or NULL

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlUTF8Strpos(utf := input_utf; pos := input_pos)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlstring.c:982](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlstring.c#L982) · [xmlstring.h:119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlstring.h#L119)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_e44131584af129e1).

- [`document\xml\xmlUTF8Strsize`](../../docs/core_catalog/bindings/document.lm2#L98504)

  storage size of an UTF8 string the behaviour is not guaranteed if the input string is not UTF-8

  **Результат:** the storage size of
  the first 'len' characters of ARRAY

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlUTF8Strsize(utf := input_utf; len := input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlstring.c:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlstring.c#L922) · [xmlstring.h:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlstring.h#L113)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_ed7f98e57e0be874).

- [`document\xml\xmlUTF8Strsub`](../../docs/core_catalog/bindings/document.lm2#L98599)

  Create a substring from a given UTF-8 string Note: positions are given in units of UTF-8 chars

  **Результат:** a pointer to a newly created string or NULL if the
  start index is out of bounds or a memory allocation failed.
  If len is too large, the result is truncated.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlUTF8Strsub(utf := input_utf; start := input_start; len := input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlstring.c:1047](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlstring.c#L1047) · [xmlstring.h:125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlstring.h#L125)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_d2923cdce4889d9e).

- [`document\xml\xmlUTF8ToIsolat1`](../../docs/core_catalog/bindings/document.lm2#L98995)

  Export a few useful functions

  **Результат:** the number of bytes written or an xmlCharEncError code.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlUTF8ToIsolat1(out := input_out; outlen := input_outlen; in := input_in; inlen := input_inlen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [encoding.c:2464](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/encoding.c#L2464) · [encoding.h:321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/encoding.h#L321)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_af0f43f420a74ae5).

<a id="example-capi_de52a96810e94fae"></a>
#### Шаблон вызова: `document\xml\xmlStrlen`

Подсчёт байтов NUL-терминированной строки café в UTF-8: 63 61 66 C3 A9.

Для этого вызова вызывающий код подготавливает значения DATA, описанные ниже. Шаблон использует уже созданные нативные ресурсы и буферы; их время жизни охватывает вызов.

```lm2
Examples:
    usage:
        c.lmx_scientific_formats_libxml2_readonly_xmlChar_18ee657dac: str
        return: int
        run:
            return: document\xml\xmlStrlen(str := str)
```

Нативные входы этого примера:

| Аргумент | Значение и смысл |
| --- | --- |
| `str` | A readable xmlChar array containing 0x63,0x61,0x66,0xc3,0xa9,0x00. |

Условия этого примера:

- The input is borrowed and remains unchanged. This API counts bytes; it does not count Unicode scalar values.

Проверка ожидает нативный результат: `5`.

[Пример LMX](../../docs/core_catalog/bindings/scientific_formats_libxml2.help.lm2#L46) · [Проверка LMX](../../docs/core_catalog/bindings/scientific_formats_libxml2.help.lm2#L59)

Статус исполнения проверок: `NOT_RUN`.

### Кодировки и преобразование

| Аргументы | Назначение и использование |
| --- | --- |
| `out`, `name`, `in`, `handler`, `output`, `enc`, `alias`, `input` | Вход/выход преобразования кодировки с доступными длинами; inlen/outlen после вызова сообщают использованный/записанный объём. Handler и его контексты сохраняют состояние конвертера. |

- [`document\xml\xmlAddEncodingAlias`](../../docs/core_catalog/bindings/document.lm2#L96502)

  Interfaces for encoding names and aliases.

  **Результат:** 0 in case of success, -1 in case of error.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlAddEncodingAlias(name := input_name; alias := input_alias)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [encoding.c:500](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/encoding.c#L500) · [encoding.h:275](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/encoding.h#L275)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_f06e9e4523197d9a).

- [`document\xml\xmlCharEncCloseFunc`](../../docs/core_catalog/bindings/document.lm2#L107060)

  Releases an xmlCharEncodingHandler. Must be called after a handler is no longer in use.

  **Результат:** 0.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlCharEncCloseFunc(handler := input_handler)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [encoding.c:2184](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/encoding.c#L2184) · [encoding.h:319](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/encoding.h#L319)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_0b6961b7f19fcd01).

- [`document\xml\xmlCharEncFirstLine`](../../docs/core_catalog/bindings/document.lm2#L100811)

  DEPERECATED: Don't use.

  **Результат:** the number of bytes written or an xmlCharEncError code.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlCharEncFirstLine(handler := input_handler; out := input_out; in := input_in)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [encoding.c:1768](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/encoding.c#L1768) · [encoding.h:315](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/encoding.h#L315)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_dc45835bec64314b).

- [`document\xml\xmlCharEncInFunc`](../../docs/core_catalog/bindings/document.lm2#L100826)

  Generic front-end for input encoding conversion.

  **Результат:** the number of bytes written or an xmlCharEncError code.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlCharEncInFunc(handler := input_handler; out := input_out; in := input_in)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [encoding.c:1884](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/encoding.c#L1884) · [encoding.h:310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/encoding.h#L310)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_69021894180b661d).

- [`document\xml\xmlCharEncNewCustomHandler`](../../docs/core_catalog/bindings/document.lm2#L97878)

  Create a custom xmlCharEncodingHandler.

  **Результат:** an xmlParserErrors code.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlCharEncNewCustomHandler(name := input_name; input := input_input; output := input_output; ctxtDtor := input_ctxtDtor; inputCtxt := input_inputCtxt; outputCtxt := input_outputCtxt; out := input_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [encoding.c:753](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/encoding.c#L753) · [encoding.h:267](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/encoding.h#L267)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_936f6865494221b9).

- [`document\xml\xmlCharEncOutFunc`](../../docs/core_catalog/bindings/document.lm2#L100835)

  Generic front-end for output encoding conversion.

  **Результат:** the number of bytes written or an xmlCharEncError code.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlCharEncOutFunc(handler := input_handler; out := input_out; in := input_in)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [encoding.c:2085](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/encoding.c#L2085) · [encoding.h:305](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/encoding.h#L305)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_002495ed92ab664a).

- [`document\xml\xmlCheckUTF8`](../../docs/core_catalog/bindings/document.lm2#L96594)

  Checks `utf` for being valid UTF-8. `utf` is assumed to be null-terminated. This function is not super-strict, as it will allow longer UTF-8 sequences than necessary. Note that Java is capable of producing these sequences if provoked. Also note, this routine checks for the 4-byte maximum size, but does not check for 0x10ffff maximum value.

  **Результат:** value: true if `utf` is valid.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlCheckUTF8(utf := input_utf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlstring.c:869](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlstring.c#L869) · [xmlstring.h:111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlstring.h#L111)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_3e06489fb5decf4d).

- [`document\xml\xmlCleanupCharEncodingHandlers`](../../docs/core_catalog/bindings/document.lm2#L106290)

  Cleanup the memory allocated for the char encoding support, it unregisters all the encoding handlers and the aliases.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlCleanupCharEncodingHandlers()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [encoding.c:829](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/encoding.c#L829) · [encoding.h:240](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/encoding.h#L240)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_d68206ca6f8d9f83).

- [`document\xml\xmlCleanupEncodingAliases`](../../docs/core_catalog/bindings/document.lm2#L106296)

  Unregisters all aliases.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlCleanupEncodingAliases()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [encoding.c:438](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/encoding.c#L438) · [encoding.h:290](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/encoding.h#L290)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_d62ee66691fe2a93).

- [`document\xml\xmlCreateCharEncodingHandler`](../../docs/core_catalog/bindings/document.lm2#L97916)

  Find or create a handler matching the encoding. The following converters are looked up in order:

  **Результат:** XML_ERR_OK, XML_ERR_UNSUPPORTED_ENCODING or another
  xmlParserErrors error code.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlCreateCharEncodingHandler(name := input_name; flags := input_flags; impl := input_impl; implCtxt := input_implCtxt; out := input_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [encoding.c:1036](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/encoding.c#L1036) · [encoding.h:252](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/encoding.h#L252)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_253dc1cb247ac728).

- [`document\xml\xmlDelEncodingAlias`](../../docs/core_catalog/bindings/document.lm2#L96343)

  Unregisters an encoding alias.

  **Результат:** 0 in case of success, -1 in case of error.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlDelEncodingAlias(alias := input_alias)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [encoding.c:574](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/encoding.c#L574) · [encoding.h:284](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/encoding.h#L284)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_927097622dc2e555).

- [`document\xml\xmlDetectCharEncoding`](../../docs/core_catalog/bindings/document.lm2#L98298)

  Interfaces directly used by the parsers.

  **Результат:** a xmlCharEncoding value.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlDetectCharEncoding(in := input_in; len := input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [encoding.c:380](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/encoding.c#L380) · [encoding.h:296](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/encoding.h#L296)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_36a19c89355d149d).

- [`document\xml\xmlFindCharEncodingHandler`](../../docs/core_catalog/bindings/document.lm2#L96525)

  If the encoding is UTF-8, this will return a no-op handler that shouldn't be used.

  **Результат:** the handler or NULL if no handler was found or an error
  occurred.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlFindCharEncodingHandler(name := input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [encoding.c:1175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/encoding.c#L1175) · [encoding.h:260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/encoding.h#L260)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_4016865a9b578093).

- [`document\xml\xmlGetCharEncodingHandler`](../../docs/core_catalog/bindings/document.lm2#L97325)

  **Результат:** the handler or NULL if no handler was found or an error
  occurred.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlGetCharEncodingHandler(enc := input_enc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [encoding.c:1020](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/encoding.c#L1020) · [encoding.h:258](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/encoding.h#L258)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_e480ab7da54cbb15).

- [`document\xml\xmlGetCharEncodingName`](../../docs/core_catalog/bindings/document.lm2#L97315)

  The "canonical" name for XML encoding. C.f. http://www.w3.org/TR/REC-xml#charencoding Section 4.3.3 Character Encoding in Entities

  **Результат:** the canonical name for the given encoding.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlGetCharEncodingName(enc := input_enc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [encoding.c:654](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/encoding.c#L654) · [encoding.h:294](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/encoding.h#L294)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_26caef7bc44d6688).

- [`document\xml\xmlGetEncodingAlias`](../../docs/core_catalog/bindings/document.lm2#L96354)

  Lookup an encoding name for the given alias.

  **Результат:** NULL if not found, otherwise the original name.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlGetEncodingAlias(alias := input_alias)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [encoding.c:464](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/encoding.c#L464) · [encoding.h:287](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/encoding.h#L287)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_9761a43d5524b898).

- [`document\xml\xmlGetUTF8Char`](../../docs/core_catalog/bindings/document.lm2#L98314)

  Read the first UTF8 character from `utf`

  **Результат:** the char value or -1 in case of error, and sets *len to
  the actual number of bytes consumed (0 in case of error)

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlGetUTF8Char(utf := input_utf; len := input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlstring.c:801](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlstring.c#L801) · [xmlstring.h:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlstring.h#L108)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_1c8fad6736efc1cc).

- [`document\xml\xmlInitCharEncodingHandlers`](../../docs/core_catalog/bindings/document.lm2#L106330)

  Interfaces for encoding handlers.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlInitCharEncodingHandlers()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [encoding.c:809](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/encoding.c#L809) · [encoding.h:232](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/encoding.h#L232)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_e212ace04a05b805).

- [`document\xml\xmlIsolat1ToUTF8`](../../docs/core_catalog/bindings/document.lm2#L98985)

  Take a block of ISO Latin 1 chars in and try to convert it to an UTF-8 block of chars out.

  **Результат:** the number of bytes written or an xmlCharEncError code.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlIsolat1ToUTF8(out := input_out; outlen := input_outlen; in := input_in; inlen := input_inlen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [encoding.c:2361](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/encoding.c#L2361) · [encoding.h:332](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/encoding.h#L332)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_c6ded24621516cbe).

- [`document\xml\xmlLookupCharEncodingHandler`](../../docs/core_catalog/bindings/document.lm2#L99023)

  Find or create a handler matching the encoding. The following converters are looked up in order:

  **Результат:** XML_ERR_OK, XML_ERR_UNSUPPORTED_ENCODING or another
  xmlParserErrors error code.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlLookupCharEncodingHandler(enc := input_enc; out := input_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [encoding.c:963](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/encoding.c#L963) · [encoding.h:245](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/encoding.h#L245)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_7721ce9572e7041a).

- [`document\xml\xmlNewCharEncodingHandler`](../../docs/core_catalog/bindings/document.lm2#L97854)

  Create and registers an xmlCharEncodingHandler.

  **Результат:** the xmlCharEncodingHandler created (or NULL in case of error).

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlNewCharEncodingHandler(name := input_name; input := input_input; output := input_output)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [encoding.c:689](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/encoding.c#L689) · [encoding.h:263](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/encoding.h#L263)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_88fec74312352efe).

- [`document\xml\xmlOpenCharEncodingHandler`](../../docs/core_catalog/bindings/document.lm2#L98081)

  Find or create a handler matching the encoding. The following converters are looked up in order:

  **Результат:** XML_ERR_OK, XML_ERR_UNSUPPORTED_ENCODING or another
  xmlParserErrors error code.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlOpenCharEncodingHandler(name := input_name; output := input_output; out := input_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [encoding.c:1145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/encoding.c#L1145) · [encoding.h:248](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/encoding.h#L248)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_0f194dafd062a650).

- [`document\xml\xmlRegisterCharEncodingHandler`](../../docs/core_catalog/bindings/document.lm2#L107049)

  Register the char encoding handler.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlRegisterCharEncodingHandler(handler := input_handler)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [encoding.c:861](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/encoding.c#L861) · [encoding.h:243](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/encoding.h#L243)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_225bbcc8f281df57).

### URI и представление текста

| Аргументы | Назначение и использование |
| --- | --- |
| `cur`, `elem` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `URI`, `base`, `uri`, `path`, `str`, `target`, `text`, `quotes` | URI/путь и базовый URI для разрешения ссылки либо текст для представления с кавычками. Pbuf/psize получают сформированную строку и её размер. |

- [`document\xml\text_append`](../../docs/core_catalog/bindings/document.lm2#L96178)

  Append a piece of text to the end of a list

  **Форма вызова:**

  ```lm2
  document\xml\apr_util\text_append(p := input_p; hdr := input_hdr; text := input_text)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_xml.h:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xml.h#L71) · [apr_xml.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xml.h#L77)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_19c7d87691b5cabe).

- [`document\xml\xml_insert_uri`](../../docs/core_catalog/bindings/document.lm2#L96110)

  return the URI's (existing) index, or insert it and return a new index

  **Результат:** int The uri's index

  **Форма вызова:**

  ```lm2
  document\xml\apr_util\xml_insert_uri(uri_array := input_uri_array; uri := input_uri)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_xml.h:329](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xml.h#L329) · [apr_xml.h:335](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xml.h#L335)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_6d7106be78076d98).

- [`document\xml\xml_quote_elem`](../../docs/core_catalog/bindings/document.lm2#L96206)

  Quote an XML element

  **Форма вызова:**

  ```lm2
  document\xml\apr_util\xml_quote_elem(p := input_p; elem := input_elem)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_xml.h:320](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xml.h#L320) · [apr_xml.h:325](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xml.h#L325)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_c30dc69229a2cc40).

- [`document\xml\xml_quote_string`](../../docs/core_catalog/bindings/document.lm2#L96164)

  quote an XML string Replace '\<', '\>', and '\&' with '\<', '\>', and '\&'.

  **Результат:** The quoted string

  **Форма вызова:**

  ```lm2
  document\xml\apr_util\xml_quote_string(p := input_p; s := input_s; quotes := input_quotes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_xml.h:307](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xml.h#L307) · [apr_xml.h:317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xml.h#L317)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_029c5d43f01e7863).

- [`document\xml\xml_to_text`](../../docs/core_catalog/bindings/document.lm2#L96134)

  Converts an XML element tree to flat text

  **Форма вызова:**

  ```lm2
  document\xml\apr_util\xml_to_text(p := input_p; elem := input_elem; style := input_style; namespaces := input_namespaces; ns_map := input_ns_map; pbuf := input_pbuf; psize := input_psize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_xml.h:269](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xml.h#L269) · [apr_xml.h:286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xml.h#L286)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_0c835d7d0cd1f2cf).

- [`document\xml\xmlBuildRelativeURI`](../../docs/core_catalog/bindings/document.lm2#L96644)

  See #xmlBuildRelativeURISafe.

  **Результат:** a new URI string (to be freed by the caller) or NULL in case
  error.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlBuildRelativeURI(URI := input_URI; base := input_base)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [uri.c:2711](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/uri.c#L2711) · [uri.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/uri.h#L66)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_72ab821f655ecfad).

- [`document\xml\xmlBuildRelativeURISafe`](../../docs/core_catalog/bindings/document.lm2#L98330)

  Expresses the URI of the reference in terms relative to the base. Some examples of this operation include:

  **Результат:** 0 on success, -1 if a memory allocation failed or an error
  code if URI or base are invalid.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlBuildRelativeURISafe(URI := input_URI; base := input_base; out := input_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [uri.c:2466](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/uri.c#L2466) · [uri.h:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/uri.h#L62)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_016952d38ed81dfa).

- [`document\xml\xmlBuildURI`](../../docs/core_catalog/bindings/document.lm2#L96653)

  Computes he final URI of the reference done by checking that the given URI is valid, and building the final URI using the base URI. This is processed according to section 5.2 of the RFC 2396

  **Результат:** a new URI string (to be freed by the caller) or NULL in case
  of error.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlBuildURI(URI := input_URI; base := input_base)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [uri.c:2322](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/uri.c#L2322) · [uri.h:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/uri.h#L59)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_12c77ceb64ec9e5d).

- [`document\xml\xmlBuildURISafe`](../../docs/core_catalog/bindings/document.lm2#L98340)

  Computes he final URI of the reference done by checking that the given URI is valid, and building the final URI using the base URI. This is processed according to section 5.2 of the RFC 2396

  **Результат:** 0 on success, -1 if a memory allocation failed or an error
  code if URI or base are invalid.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlBuildURISafe(URI := input_URI; base := input_base; out := input_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [uri.c:1955](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/uri.c#L1955) · [uri.h:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/uri.h#L55)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_6c5a614fdf0418b2).

- [`document\xml\xmlCanonicPath`](../../docs/core_catalog/bindings/document.lm2#L96809)

  Prepares a path.

  **Результат:** the escaped path.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlCanonicPath(path := input_path)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [uri.c:2728](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/uri.c#L2728) · [uri.h:98](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/uri.h#L98)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_0231e9645092f7a4).

- [`document\xml\xmlCharStrdup`](../../docs/core_catalog/bindings/document.lm2#L96365)

  a strdup for char's to xmlChar's

  **Результат:** a new xmlChar * or NULL

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlCharStrdup(cur := input_cur)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlstring.c:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlstring.c#L107) · [xmlstring.h:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlstring.h#L48)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_6308e3c5fe1dee6c).

- [`document\xml\xmlCharStrndup`](../../docs/core_catalog/bindings/document.lm2#L97987)

  a strndup for char's to xmlChar's

  **Результат:** a new xmlChar * or NULL

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlCharStrndup(cur := input_cur; len := input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xmlstring.c:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlstring.c#L80) · [xmlstring.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlstring.h#L45)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_f6326a010e1d69ee).

- [`document\xml\xmlCreateURI`](../../docs/core_catalog/bindings/document.lm2#L106561)

  Simply creates an empty xmlURI

  **Результат:** the new structure or NULL in case of error

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlCreateURI()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [uri.c:1052](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/uri.c#L1052) · [uri.h:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/uri.h#L53)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_0842d5ce2fd8a4b5).

- [`document\xml\xmlFreeURI`](../../docs/core_catalog/bindings/document.lm2#L109051)

  Free up the xmlURI struct

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlFreeURI(uri := input_uri)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [uri.c:1406](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/uri.c#L1406) · [uri.h:96](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/uri.h#L96)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_4f3525e4a6a0580f).

- [`document\xml\xmlNormalizeURIPath`](../../docs/core_catalog/bindings/document.lm2#L109093)

  Applies the 5 normalization steps to a path string--that is, RFC 2396 Section 5.2, steps 6.c through 6.g.

  **Результат:** 0 or an error code

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlNormalizeURIPath(path := input_path)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [uri.c:1545](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/uri.c#L1545) · [uri.h:92](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/uri.h#L92)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_592642c3c720b5cc).

- [`document\xml\xmlPathToURI`](../../docs/core_catalog/bindings/document.lm2#L96818)

  Constructs an URI expressing the existing path

  **Результат:** a new URI, or a duplicate of the path parameter if the
  construction fails. The caller is responsible for freeing the memory
  occupied by the returned string. If there is insufficient memory available,
  or the argument is NULL, the function returns NULL.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlPathToURI(path := input_path)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [uri.c:2770](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/uri.c#L2770) · [uri.h:100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/uri.h#L100)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_ea9167fab546dc19).

- [`document\xml\xmlPrintURI`](../../docs/core_catalog/bindings/document.lm2#L100071)

  Prints the URI in the stream `stream`.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlPrintURI(stream := input_stream; uri := input_uri)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [uri.c:1360](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/uri.c#L1360) · [uri.h:82](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/uri.h#L82)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_b33e88d009e323fc).

- [`document\xml\xmlURIEscape`](../../docs/core_catalog/bindings/document.lm2#L96958)

  Escaping routine, does not do validity checks ! It will try to escape the chars needing this, but this is heuristic based it's impossible to be sure.

  **Результат:** an copy of the string, but escaped

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlURIEscape(str := input_str)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [uri.c:1700](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/uri.c#L1700) · [uri.h:94](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/uri.h#L94)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_7d42dae1074369c5).

- [`document\xml\xmlURIEscapeStr`](../../docs/core_catalog/bindings/document.lm2#L96935)

  This routine escapes a string to hex, ignoring unreserved characters a-z, A-Z, 0-9, "-._~", a few sub-delims "!*'()", the gen-delim "@" (why?) and the characters in the exception list.

  **Результат:** a new escaped string or NULL in case of error.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlURIEscapeStr(str := input_str; list := input_list)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [uri.c:1627](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/uri.c#L1627) · [uri.h:85](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/uri.h#L85)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_cb2c6f4fcae52494).

- [`document\xml\xmlURIUnescapeString`](../../docs/core_catalog/bindings/document.lm2#L98164)

  Unescaping routine, but does not check that the string is an URI. The output is a direct unsigned char translation of %XX values (no encoding) Note that the length of the result can only be smaller or same size as the input string.

  **Результат:** a copy of the string, but unescaped, will return NULL only in case
  of error

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlURIUnescapeString(str := input_str; len := input_len; target := input_target)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [uri.c:1567](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/uri.c#L1567) · [uri.h:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/uri.h#L88)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_c5137affe8ae9254).

[Все группы операторов](../operators.ru.md) · [Документы XML](document-xml.ru.md)
