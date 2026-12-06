# Каталоги и внешние ресурсы

Каталоги и внешние ресурсы — библиотека libxml2.

[Все группы операторов](../operators.ru.md) · [Документы XML](document-xml.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\xml`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| libxml2 | [Справка](../../docs/core_catalog/bindings/scientific_formats_libxml2.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L96313) | Разбор, создание и изменение XML, поиск XPath и проверка документов. |

<a id="purpose-catalogs"></a>
## Каталоги и внешние ресурсы

XML Catalog сопоставляет публичные или системные идентификаторы с ресурсами. Сущности и XInclude используют внешние документы через выбранные загрузчики и правила разрешения имён.

### Записи и поиск в XML Catalog

| Аргументы | Назначение и использование |
| --- | --- |
| `ctxt` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `catal`, `pubID`, `sysID`, `catalogs`, `filename`, `URI`, `type`, `orig` | Каталог и запись сопоставления: исходный идентификатор и заменяющий URI. Prefer/allow управляют выбором и разрешёнными источниками каталогов. |

- [`document\xml\xmlACatalogAdd`](../../docs/core_catalog/bindings/document.lm2#L100782)

  Add an entry in the catalog, it may overwrite existing but different entries.

  **Результат:** 0 if successful, -1 otherwise

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlACatalogAdd(catal := input_catal; type := input_type; orig := input_orig; replace := input_replace)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [catalog.c:3058](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/catalog.c#L3058) · [catalog.h:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/catalog.h#L89)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_89339c5fffdbdea8).

- [`document\xml\xmlACatalogDump`](../../docs/core_catalog/bindings/document.lm2#L100795)

  Dump the given catalog to the given file.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlACatalogDump(catal := input_catal; out := input_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [catalog.c:3034](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/catalog.c#L3034) · [catalog.h:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/catalog.h#L117)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_a291925821a19bd7).

- [`document\xml\xmlACatalogRemove`](../../docs/core_catalog/bindings/document.lm2#L100748)

  Remove an entry from the catalog

  **Результат:** the number of entries removed if successful, -1 otherwise

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlACatalogRemove(catal := input_catal; value := input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [catalog.c:3103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/catalog.c#L3103) · [catalog.h:95](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/catalog.h#L95)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_d2186d97afb4a6ad).

- [`document\xml\xmlACatalogResolve`](../../docs/core_catalog/bindings/document.lm2#L100764)

  Do a complete resolution lookup of an External Identifier

  **Результат:** the URI of the resource or NULL if not found, it must be freed
  by the caller.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlACatalogResolve(catal := input_catal; pubID := input_pubID; sysID := input_sysID)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [catalog.c:2945](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/catalog.c#L2945) · [catalog.h:99](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/catalog.h#L99)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_6093bc361447d843).

- [`document\xml\xmlACatalogResolvePublic`](../../docs/core_catalog/bindings/document.lm2#L100722)

  Try to lookup the catalog local reference associated to a public ID in that catalog

  **Результат:** the local resource if found or NULL otherwise, the value returned
  must be freed by the caller.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlACatalogResolvePublic(catal := input_catal; pubID := input_pubID)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [catalog.c:2907](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/catalog.c#L2907) · [catalog.h:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/catalog.h#L108)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_9ce7ddaa55eb2fcf).

- [`document\xml\xmlACatalogResolveSystem`](../../docs/core_catalog/bindings/document.lm2#L100735)

  Try to lookup the catalog resource for a system ID

  **Результат:** the resource if found or NULL otherwise, the value returned
  must be freed by the caller.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlACatalogResolveSystem(catal := input_catal; sysID := input_sysID)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [catalog.c:2869](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/catalog.c#L2869) · [catalog.h:104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/catalog.h#L104)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_b22186e1071b20e7).

- [`document\xml\xmlACatalogResolveURI`](../../docs/core_catalog/bindings/document.lm2#L100709)

  Do a complete resolution lookup of an URI

  **Результат:** the URI of the resource or NULL if not found, it must be freed
  by the caller.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlACatalogResolveURI(catal := input_catal; URI := input_URI)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [catalog.c:2995](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/catalog.c#L2995) · [catalog.h:112](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/catalog.h#L112)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_ffaa5a3de6188426).

- [`document\xml\xmlCatalogAdd`](../../docs/core_catalog/bindings/document.lm2#L97030)

  Add an entry in the catalog, it may overwrite existing but different entries. If called before any other catalog routine, allows to override the default shared catalog put in place by #xmlInitializeCatalog;

  **Результат:** 0 if successful, -1 otherwise

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlCatalogAdd(type := input_type; orig := input_orig; replace := input_replace)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [catalog.c:3491](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/catalog.c#L3491) · [catalog.h:154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/catalog.h#L154)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_3ee7074fe1f03c41).

- [`document\xml\xmlCatalogAddLocal`](../../docs/core_catalog/bindings/document.lm2#L99572)

  Add the new entry to the catalog list

  **Результат:** the updated list

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlCatalogAddLocal(catalogs := input_catalogs; URL := input_URL)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [catalog.c:3698](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/catalog.c#L3698) · [catalog.h:175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/catalog.h#L175)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_0751473ea7883196).

- [`document\xml\xmlCatalogCleanup`](../../docs/core_catalog/bindings/document.lm2#L106579)

  Free up all the memory associated with catalogs

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlCatalogCleanup()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [catalog.c:3357](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/catalog.c#L3357) · [catalog.h:137](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/catalog.h#L137)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_ff09a2c23b6b00d8).

- [`document\xml\xmlCatalogConvert`](../../docs/core_catalog/bindings/document.lm2#L106259)

  Convert all the SGML catalog entries as XML ones

  **Результат:** the number of entries converted if successful, -1 otherwise

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlCatalogConvert()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [catalog.c:3551](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/catalog.c#L3551) · [catalog.h:165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/catalog.h#L165)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_e6ec5a301f6defcf).

- [`document\xml\xmlCatalogDump`](../../docs/core_catalog/bindings/document.lm2#L106837)

  Dump all the global catalog content to the given file.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlCatalogDump(out := input_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [catalog.c:3460](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/catalog.c#L3460) · [catalog.h:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/catalog.h#L140)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_2fb9dcf17c60ded8).

- [`document\xml\xmlCatalogDumpDoc`](../../docs/core_catalog/bindings/document.lm2#L106441)

  Dump all the global catalog content as a xmlDoc This function is just for testing/debugging purposes

  **Результат:** The catalog as xmlDoc or NULL if failed, it must be freed by the caller.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlCatalogDumpDoc()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [catalog.c:3476](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/catalog.c#L3476) · [catalog.h:142](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/catalog.h#L142)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_446a23928b7a74e5).

- [`document\xml\xmlCatalogFreeLocal`](../../docs/core_catalog/bindings/document.lm2#L106649)

  Strictly minimal interfaces for per-document catalogs used by the parser.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlCatalogFreeLocal(catalogs := input_catalogs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [catalog.c:3683](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/catalog.c#L3683) · [catalog.h:168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/catalog.h#L168)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_6d27a69df2917383).

- [`document\xml\xmlCatalogGetDefaults`](../../docs/core_catalog/bindings/document.lm2#L106431)

  Used to get the user preference w.r.t. to what catalogs should be accepted

  **Результат:** the current xmlCatalogAllow value

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlCatalogGetDefaults()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [catalog.c:3576](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/catalog.c#L3576) · [catalog.h:195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/catalog.h#L195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_b2e2321241bf0809).

- [`document\xml\xmlCatalogGetPublic`](../../docs/core_catalog/bindings/document.lm2#L96857)

  Try to lookup the catalog reference associated to a public ID

  **Результат:** the resource if found or NULL otherwise.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlCatalogGetPublic(pubID := input_pubID)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [catalog.c:3854](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/catalog.c#L3854) · [catalog.h:204](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/catalog.h#L204)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_5984e74a3143a625).

- [`document\xml\xmlCatalogGetSystem`](../../docs/core_catalog/bindings/document.lm2#L96990)

  DEPRECATED interfaces

  **Результат:** the resource if found or NULL otherwise.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlCatalogGetSystem(sysID := input_sysID)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [catalog.c:3809](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/catalog.c#L3809) · [catalog.h:198](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/catalog.h#L198)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_9b5903ca30ba19ea).

- [`document\xml\xmlCatalogIsEmpty`](../../docs/core_catalog/bindings/document.lm2#L107010)

  Check is a catalog is empty

  **Результат:** 1 if the catalog is empty, 0 if not, amd -1 in case of error.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlCatalogIsEmpty(catal := input_catal)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [catalog.c:3161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/catalog.c#L3161) · [catalog.h:125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/catalog.h#L125)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_7ae570e58ffe3839).

- [`document\xml\xmlCatalogLocalResolve`](../../docs/core_catalog/bindings/document.lm2#L99369)

  Do a complete resolution lookup of an External Identifier using a document's private catalog list

  **Результат:** the URI of the resource or NULL if not found, it must be freed
  by the caller.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlCatalogLocalResolve(catalogs := input_catalogs; pubID := input_pubID; sysID := input_sysID)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [catalog.c:3733](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/catalog.c#L3733) · [catalog.h:178](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/catalog.h#L178)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_e91805d5395923f4).

- [`document\xml\xmlCatalogLocalResolveURI`](../../docs/core_catalog/bindings/document.lm2#L99559)

  Do a complete resolution lookup of an URI using a document's private catalog list

  **Результат:** the URI of the resource or NULL if not found, it must be freed
  by the caller.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlCatalogLocalResolveURI(catalogs := input_catalogs; URI := input_URI)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [catalog.c:3774](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/catalog.c#L3774) · [catalog.h:182](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/catalog.h#L182)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_165c3fdaf22992d1).

- [`document\xml\xmlCatalogRemove`](../../docs/core_catalog/bindings/document.lm2#L97085)

  Remove an entry from the catalog

  **Результат:** the number of entries removed if successful, -1 otherwise

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlCatalogRemove(value := input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [catalog.c:3531](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/catalog.c#L3531) · [catalog.h:158](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/catalog.h#L158)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_1d399b087a8b1892).

- [`document\xml\xmlCatalogResolve`](../../docs/core_catalog/bindings/document.lm2#L96846)

  Do a complete resolution lookup of an External Identifier

  **Результат:** the URI of the resource or NULL if not found, it must be freed
  by the caller.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlCatalogResolve(pubID := input_pubID; sysID := input_sysID)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [catalog.c:3422](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/catalog.c#L3422) · [catalog.h:145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/catalog.h#L145)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_8dd20d3e65733f2d).

- [`document\xml\xmlCatalogResolvePublic`](../../docs/core_catalog/bindings/document.lm2#L96868)

  Try to lookup the catalog reference associated to a public ID

  **Результат:** the resource if found or NULL otherwise, the value returned
  must be freed by the caller.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlCatalogResolvePublic(pubID := input_pubID)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [catalog.c:3404](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/catalog.c#L3404) · [catalog.h:150](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/catalog.h#L150)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_04695c0c4711e518).

- [`document\xml\xmlCatalogResolveSystem`](../../docs/core_catalog/bindings/document.lm2#L97001)

  Try to lookup the catalog resource for a system ID

  **Результат:** the resource if found or NULL otherwise, the value returned
  must be freed by the caller.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlCatalogResolveSystem(sysID := input_sysID)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [catalog.c:3386](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/catalog.c#L3386) · [catalog.h:148](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/catalog.h#L148)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_938a52faaa1a5527).

- [`document\xml\xmlCatalogResolveURI`](../../docs/core_catalog/bindings/document.lm2#L96664)

  Do a complete resolution lookup of an URI

  **Результат:** the URI of the resource or NULL if not found, it must be freed
  by the caller.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlCatalogResolveURI(URI := input_URI)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [catalog.c:3441](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/catalog.c#L3441) · [catalog.h:152](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/catalog.h#L152)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_e61c7ccbb16b9419).

- [`document\xml\xmlCatalogSetDebug`](../../docs/core_catalog/bindings/document.lm2#L97488)

  Preference settings.

  **Результат:** the previous value of the catalog debugging level

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlCatalogSetDebug(level := input_level)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [catalog.c:3659](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/catalog.c#L3659) · [catalog.h:184](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/catalog.h#L184)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_fafced785fc0b10a).

- [`document\xml\xmlCatalogSetDefaultPrefer`](../../docs/core_catalog/bindings/document.lm2#L97302)

  Allows to set the preference between public and system for deletion in XML Catalog resolution. C.f. section 4.1.1 of the spec Values accepted are XML_CATA_PREFER_PUBLIC or XML_CATA_PREFER_SYSTEM

  **Результат:** the previous value of the default preference for delegation

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlCatalogSetDefaultPrefer(prefer := input_prefer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [catalog.c:3624](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/catalog.c#L3624) · [catalog.h:191](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/catalog.h#L191)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_8f1fe395804babca).

- [`document\xml\xmlCatalogSetDefaults`](../../docs/core_catalog/bindings/document.lm2#L97289)

  Used to set the user preference w.r.t. to what catalogs should be accepted

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlCatalogSetDefaults(allow := input_allow)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [catalog.c:3590](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/catalog.c#L3590) · [catalog.h:193](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/catalog.h#L193)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_9f245c9379398ff8).

- [`document\xml\xmlConvertSGMLCatalog`](../../docs/core_catalog/bindings/document.lm2#L107017)

  Convert all the SGML catalog entries as XML ones

  **Результат:** the number of entries converted if successful, -1 otherwise

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlConvertSGMLCatalog(catal := input_catal)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [catalog.c:840](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/catalog.c#L840) · [catalog.h:85](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/catalog.h#L85)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_fbd45aa7d8e4695e).

- [`document\xml\xmlCtxtGetCatalogs`](../../docs/core_catalog/bindings/document.lm2#L108151)

  **Результат:** the local catalogs.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlCtxtGetCatalogs(ctxt := input_ctxt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [parserInternals.c:3100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parserInternals.c#L3100) · [parser.h:1912](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1912)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_5920d2834aa6f6f4).

- [`document\xml\xmlCtxtSetCatalogs`](../../docs/core_catalog/bindings/document.lm2#L103659)

  Set the local catalogs.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlCtxtSetCatalogs(ctxt := input_ctxt; catalogs := input_catalogs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [parserInternals.c:3114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parserInternals.c#L3114) · [parser.h:1914](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1914)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_1affcae3b4b1add4).

- [`document\xml\xmlFreeCatalog`](../../docs/core_catalog/bindings/document.lm2#L107027)

  Free the memory allocated to a Catalog

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlFreeCatalog(catal := input_catal)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [catalog.c:478](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/catalog.c#L478) · [catalog.h:122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/catalog.h#L122)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_5fde0302a428e77f).

- [`document\xml\xmlInitializeCatalog`](../../docs/core_catalog/bindings/document.lm2#L106609)

  Global operations.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlInitializeCatalog()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [catalog.c:3217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/catalog.c#L3217) · [catalog.h:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/catalog.h#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_004e3a0f8c120c85).

- [`document\xml\xmlLoadACatalog`](../../docs/core_catalog/bindings/document.lm2#L96407)

  Load the catalog and build the associated data structures. This can be either an XML Catalog or an SGML Catalog It will recurse in SGML CATALOG entries. On the other hand XML Catalogs are not handled recursively.

  **Результат:** the catalog parsed or NULL in case of error

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlLoadACatalog(filename := input_filename)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [catalog.c:2756](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/catalog.c#L2756) · [catalog.h:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/catalog.h#L78)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_ad1d31b887bd4559).

- [`document\xml\xmlLoadCatalog`](../../docs/core_catalog/bindings/document.lm2#L96455)

  Load the catalog and makes its definitions effective for the default external entity loader. It will recurse in SGML CATALOG entries. this function is not thread safe, catalog initialization should preferably be done once at startup

  **Результат:** 0 in case of success -1 in case of error

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlLoadCatalog(filename := input_filename)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [catalog.c:3274](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/catalog.c#L3274) · [catalog.h:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/catalog.h#L133)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_79949bad6fcf4061).

- [`document\xml\xmlLoadCatalogs`](../../docs/core_catalog/bindings/document.lm2#L96546)

  Load the catalogs and makes their definitions effective for the default external entity loader. this function is not thread safe, catalog initialization should preferably be done once at startup

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlLoadCatalogs(paths := input_paths)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [catalog.c:3311](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/catalog.c#L3311) · [catalog.h:135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/catalog.h#L135)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_70a71a2cd5a64975).

- [`document\xml\xmlLoadSGMLSuperCatalog`](../../docs/core_catalog/bindings/document.lm2#L96415)

  Load an SGML super catalog. It won't expand CATALOG or DELEGATE references. This is only needed for manipulating SGML Super Catalogs like adding and removing CATALOG or DELEGATE entries.

  **Результат:** the catalog parsed or NULL in case of error

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlLoadSGMLSuperCatalog(filename := input_filename)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [catalog.c:2719](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/catalog.c#L2719) · [catalog.h:82](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/catalog.h#L82)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_a1d8f948e88831d2).

- [`document\xml\xmlNewCatalog`](../../docs/core_catalog/bindings/document.lm2#L97509)

  Operations on a given catalog.

  **Результат:** the xmlCatalog or NULL in case of error

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlNewCatalog(sgml := input_sgml)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [catalog.c:3132](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/catalog.c#L3132) · [catalog.h:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/catalog.h#L70)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_097fa967d21168a9).

- [`document\xml\xmlParseCatalogFile`](../../docs/core_catalog/bindings/document.lm2#L96426)

  parse an XML file and build a tree. It's like #xmlParseFile except it bypass all catalog lookups.

  **Результат:** the resulting document tree or NULL in case of error

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlParseCatalogFile(filename := input_filename)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [catalog.c:933](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/catalog.c#L933) · [catalog.h:161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/catalog.h#L161)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_843544dfd8c6ed4f).

### Сущности и внешние объявления

| Аргументы | Назначение и использование |
| --- | --- |
| `ctxt`, `doc`, `ctx` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `name`, `publicId`, `systemId`, `URL`, `ID`, `content`, `type`, `entity` | Имя сущности, публичный/системный идентификатор и содержимое либо базовый URI для загрузки внешней сущности. |

- [`document\xml\xmlAddDocEntity`](../../docs/core_catalog/bindings/document.lm2#L101194)

  Add a new entity to the document's internal subset.

  **Результат:** a pointer to the entity or NULL in case of error

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlAddDocEntity(doc := input_doc; name := input_name; type := input_type; publicId := input_publicId; systemId := input_systemId; content := input_content)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [entities.c:356](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/entities.c#L356) · [entities.h:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/entities.h#L113)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_fbde31efbc5d0b9a).

- [`document\xml\xmlAddEntity`](../../docs/core_catalog/bindings/document.lm2#L101401)

  Register a new entity for this document.

  **Результат:** an xmlParserErrors error code.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlAddEntity(doc := input_doc; extSubset := input_extSubset; name := input_name; type := input_type; publicId := input_publicId; systemId := input_systemId; content := input_content; out := input_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [entities.c:170](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/entities.c#L170) · [entities.h:104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/entities.h#L104)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_c57a4a4765df68f0).

- [`document\xml\xmlCopyEntitiesTable`](../../docs/core_catalog/bindings/document.lm2#L107263)

  Build a copy of an entity table.

  **Результат:** the new xmlEntitiesTable or NULL in case of error.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlCopyEntitiesTable(table := input_table)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [entities.c:656](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/entities.c#L656) · [entities.h:148](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/entities.h#L148)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_5e8043a2db11b06c).

- [`document\xml\xmlCreateEntitiesTable`](../../docs/core_catalog/bindings/document.lm2#L106411)

  Create and initialize an empty entities hash table.

  **Результат:** the xmlEntitiesTable just created or NULL in case of error.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlCreateEntitiesTable()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [entities.c:556](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/entities.c#L556) · [entities.h:145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/entities.h#L145)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_6c0e51e5b3092e85).

- [`document\xml\xmlCreateEntityParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L96680)

  Create a parser context for an external entity Automatic support for ZLIB/Compress compressed document is provided by default if found at compile-time.

  **Результат:** the new parser context or NULL

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlCreateEntityParserCtxt(URL := input_URL; ID := input_ID; base := input_base)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [parser.c:12395](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L12395) · [parserInternals.h:274](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L274)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_d44b45075a1ef2ea).

- [`document\xml\xmlDebugDumpEntities`](../../docs/core_catalog/bindings/document.lm2#L99975)

  Dumps debug information for all the entities in use by the document

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlDebugDumpEntities(output := input_output; doc := input_doc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [debugXML.c:1334](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/debugXML.c#L1334) · [debugXML.h:64](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/debugXML.h#L64)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_eee96d4ac2a97c89).

- [`document\xml\xmlDumpEntitiesTable`](../../docs/core_catalog/bindings/document.lm2#L100622)

  This will dump the content of the entity table as an XML DTD definition.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlDumpEntitiesTable(buf := input_buf; table := input_table)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [entities.c:707](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/entities.c#L707) · [entities.h:155](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/entities.h#L155)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_e11269afd4d8ddad).

- [`document\xml\xmlDumpEntityDecl`](../../docs/core_catalog/bindings/document.lm2#L100635)

  This will dump the content of the entity table as an XML DTD definition.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlDumpEntityDecl(buf := input_buf; ent := input_ent)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [entities.c:671](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/entities.c#L671) · [entities.h:159](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/entities.h#L159)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_eb79e9f89fdcace0).

- [`document\xml\xmlEncodeEntitiesReentrant`](../../docs/core_catalog/bindings/document.lm2#L101099)

  Replace special characters with predefined entities or numeric character references.

  **Результат:** a newly allocated string with substitutions.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlEncodeEntitiesReentrant(doc := input_doc; input := input_input)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [entities.c:500](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/entities.c#L500) · [entities.h:138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/entities.h#L138)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_3af3562d1b1ee7e3).

- [`document\xml\xmlFreeEntitiesTable`](../../docs/core_catalog/bindings/document.lm2#L107252)

  Deallocate the memory used by an entities hash table.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlFreeEntitiesTable(table := input_table)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [entities.c:580](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/entities.c#L580) · [entities.h:151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/entities.h#L151)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_c92929dd081cade6).

- [`document\xml\xmlFreeEntity`](../../docs/core_catalog/bindings/document.lm2#L107273)

  Frees the entity.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlFreeEntity(entity := input_entity)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [entities.c:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/entities.c#L78) · [entities.h:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/entities.h#L102)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_d69dfdac84890da4).

- [`document\xml\xmlGetDocEntity`](../../docs/core_catalog/bindings/document.lm2#L98748)

  Look up a general entity in the internal and external subset of `doc`. Also checks for predefined entities.

  **Результат:** a pointer to the entity or NULL if not found.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlGetDocEntity(doc := input_doc; name := input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [entities.c:467](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/entities.c#L467) · [entities.h:129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/entities.h#L129)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_843d83d1883a3f67).

- [`document\xml\xmlGetExternalEntityLoader`](../../docs/core_catalog/bindings/document.lm2#L106451)

  Get the default external entity resolver function for the application

  **Результат:** the #xmlExternalEntityLoader function pointer

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlGetExternalEntityLoader()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [parserInternals.c:2620](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parserInternals.c#L2620) · [parser.h:1677](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1677)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_f9a83d01ca80b58a).

- [`document\xml\xmlGetParameterEntity`](../../docs/core_catalog/bindings/document.lm2#L101134)

  Look up a paramater entity in the internal and external subset of `doc`.

  **Результат:** a pointer to the entity or NULL if not found.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlGetParameterEntity(doc := input_doc; name := input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [entities.c:419](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/entities.c#L419) · [entities.h:135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/entities.h#L135)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_796c59e50a6db516).

- [`document\xml\xmlGetPredefinedEntity`](../../docs/core_catalog/bindings/document.lm2#L96788)

  Look up a predefined entity.

  **Результат:** the entity, or NULL if not found.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlGetPredefinedEntity(name := input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [entities.c:299](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/entities.c#L299) · [entities.h:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/entities.h#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_60f6e7f179fb840f).

- [`document\xml\xmlLoadExternalEntity`](../../docs/core_catalog/bindings/document.lm2#L97672)

  `URL` is a filename or URL. If if contains the substring "://", it is assumed to be a Legacy Extended IRI. Otherwise, it is treated as a filesystem path.

  **Результат:** the xmlParserInput or NULL

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlLoadExternalEntity(URL := input_URL; ID := input_ID; ctxt := input_ctxt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [parserInternals.c:2712](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parserInternals.c#L2712) · [parser.h:1679](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1679)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_55a646d247e9f701).

- [`document\xml\xmlNewEntity`](../../docs/core_catalog/bindings/document.lm2#L101218)

  Create a new entity.

  **Результат:** a pointer to the entity or NULL in case of error

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlNewEntity(doc := input_doc; name := input_name; type := input_type; publicId := input_publicId; systemId := input_systemId; content := input_content)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [entities.c:379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/entities.c#L379) · [entities.h:95](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/entities.h#L95)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_b8288f2312938b35).

- [`document\xml\xmlNewEntityInputStream`](../../docs/core_catalog/bindings/document.lm2#L103740)

  Create a new input stream based on an xmlEntity

  **Результат:** the new input stream or NULL

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlNewEntityInputStream(ctxt := input_ctxt; entity := input_entity)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [parserInternals.c:2214](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parserInternals.c#L2214) · [parserInternals.h:302](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L302)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_25c2ec0b3d246763).

- [`document\xml\xmlNoNetExternalEntityLoader`](../../docs/core_catalog/bindings/document.lm2#L97656)

  A specific entity loader disabling network accesses, though still allowing local catalog accesses for resolution.

  **Результат:** a new allocated xmlParserInput, or NULL.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlNoNetExternalEntityLoader(URL := input_URL; ID := input_ID; ctxt := input_ctxt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [parserInternals.c:2570](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parserInternals.c#L2570) · [xmlIO.h:327](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlIO.h#L327)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_3d8ca4d26d8c24f2).

- [`document\xml\xmlParseCtxtExternalEntity`](../../docs/core_catalog/bindings/document.lm2#L103179)

  Parse an external general entity within an existing parsing context An external general parsed entity is well-formed if it matches the production labeled extParsedEnt.

  **Результат:** 0 if the entity is well formed, -1 in case of args problem and
  the parser error code otherwise

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlParseCtxtExternalEntity(ctx := input_ctx; URL := input_URL; ID := input_ID; lst := input_lst)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [parser.c:11904](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L11904) · [parser.h:1584](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1584)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_7005b4344002d76f).

- [`document\xml\xmlParseEntity`](../../docs/core_catalog/bindings/document.lm2#L96433)

  Parse an XML external entity out of context and build a tree.

  **Результат:** the resulting document tree

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlParseEntity(filename := input_filename)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [parser.c:12373](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L12373) · [parser.h:1520](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1520)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_2fa7c4468f174e5e).

- [`document\xml\xmlParseEntityDecl`](../../docs/core_catalog/bindings/document.lm2#L107914)

  Parse an entity declaration. Always consumes '<!'.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlParseEntityDecl(ctxt := input_ctxt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [parser.c:5423](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L5423) · [parserInternals.h:377](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L377)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_6c2b4ead08016bf2).

- [`document\xml\xmlParseEntityRef`](../../docs/core_catalog/bindings/document.lm2#L108044)

  **Результат:** the xmlEntity if found, or NULL otherwise.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlParseEntityRef(ctxt := input_ctxt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [parser.c:7523](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L7523) · [parserInternals.h:425](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L425)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_fd9a566aff0f77f6).

- [`document\xml\xmlParseEntityValue`](../../docs/core_catalog/bindings/document.lm2#L103914)

  Parse a value for ENTITY declarations

  **Результат:** the EntityValue parsed with reference substituted or NULL

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlParseEntityValue(ctxt := input_ctxt; orig := input_orig)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [parser.c:3634](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L3634) · [parserInternals.h:343](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L343)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_25173f0af46ddca3).

- [`document\xml\xmlParseExternalEntity`](../../docs/core_catalog/bindings/document.lm2#L101811)

  Parse an external general entity An external general parsed entity is well-formed if it matches the production labeled extParsedEnt.

  **Результат:** 0 if the entity is well formed, -1 in case of args problem and
  the parser error code otherwise

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlParseExternalEntity(doc := input_doc; sax := input_sax; user_data := input_user_data; depth := input_depth; URL := input_URL; ID := input_ID; lst := input_lst)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [parser.c:11949](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L11949) · [parser.h:1575](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1575)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_2f385bdecab13f9a).

- [`document\xml\xmlSAX2EntityDecl`](../../docs/core_catalog/bindings/document.lm2#L99444)

  An entity definition has been parsed

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlSAX2EntityDecl(ctx := input_ctx; name := input_name; type := input_type; publicId := input_publicId; systemId := input_systemId; content := input_content)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SAX2.c:509](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/SAX2.c#L509) · [SAX2.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/SAX2.h#L66)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_8f41acc9cb9c62fc).

- [`document\xml\xmlSAX2GetEntity`](../../docs/core_catalog/bindings/document.lm2#L99596)

  Get an entity by name

  **Результат:** the xmlEntity if found.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlSAX2GetEntity(ctx := input_ctx; name := input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SAX2.c:445](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/SAX2.c#L445) · [SAX2.h:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/SAX2.h#L55)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_57ec6985ef5a6228).

- [`document\xml\xmlSAX2GetParameterEntity`](../../docs/core_catalog/bindings/document.lm2#L99604)

  Get a parameter entity by name

  **Результат:** the xmlEntity if found.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlSAX2GetParameterEntity(ctx := input_ctx; name := input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SAX2.c:489](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/SAX2.c#L489) · [SAX2.h:58](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/SAX2.h#L58)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_1c9353fee3578c16).

- [`document\xml\xmlSAX2ResolveEntity`](../../docs/core_catalog/bindings/document.lm2#L99384)

  This is only used to load DTDs. The preferred way to install custom resolvers is #xmlCtxtSetResourceLoader.

  **Результат:** a parser input.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlSAX2ResolveEntity(ctx := input_ctx; publicId := input_publicId; systemId := input_systemId)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SAX2.c:384](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/SAX2.c#L384) · [SAX2.h:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/SAX2.h#L61)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_051e20c268cda768).

- [`document\xml\xmlSAX2UnparsedEntityDecl`](../../docs/core_catalog/bindings/document.lm2#L99353)

  What to do when an unparsed entity declaration is parsed

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlSAX2UnparsedEntityDecl(ctx := input_ctx; name := input_name; publicId := input_publicId; systemId := input_systemId; notationName := input_notationName)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SAX2.c:756](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/SAX2.c#L756) · [SAX2.h:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/SAX2.h#L91)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_a1b34fa161afb3f9).

- [`document\xml\xmlSAXParseEntity`](../../docs/core_catalog/bindings/document.lm2#L104344)

  Parse an XML external entity out of context and build a tree. It use the given SAX function block to handle the parsing callback. If sax is NULL, fallback to the default DOM tree building routines.

  **Результат:** the resulting document tree

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlSAXParseEntity(sax := input_sax; filename := input_filename)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [parser.c:12321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L12321) · [parser.h:1516](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1516)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_081fb6d8c61f1944).

- [`document\xml\xmlSetExternalEntityLoader`](../../docs/core_catalog/bindings/document.lm2#L97365)

  External entities handling actually implemented in xmlIO.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlSetExternalEntityLoader(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [parserInternals.c:2606](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parserInternals.c#L2606) · [parser.h:1670](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1670)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_2496e55456346fad).

- [`document\xml\xmlStringDecodeEntities`](../../docs/core_catalog/bindings/document.lm2#L103384)

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlStringDecodeEntities(ctxt := input_ctxt; str := input_str; what := input_what; end := input_end; end2 := input_end2; end3 := input_end3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [parserInternals.h:490](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L490) · [parserInternals.h:493](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L493)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_963e1e2115358ba5).

- [`document\xml\xmlStringLenDecodeEntities`](../../docs/core_catalog/bindings/document.lm2#L103422)

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlStringLenDecodeEntities(ctxt := input_ctxt; str := input_str; len := input_len; what := input_what; end := input_end; end2 := input_end2; end3 := input_end3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [parserInternals.h:501](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L501)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_a1ff2af3a272d8f4).

- [`document\xml\xmlSubstituteEntitiesDefault`](../../docs/core_catalog/bindings/document.lm2#L97619)

  Set and return the previous value for default entity support.

  **Результат:** the last value for 0 for no substitution, 1 for substitution.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlSubstituteEntitiesDefault(val := input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [parserInternals.c:3704](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parserInternals.c#L3704) · [parser.h:1415](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1415)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_0000c583b0508da9).

- [`document\xml\xmlThrDefSubstituteEntitiesDefaultValue`](../../docs/core_catalog/bindings/document.lm2#L97585)

  Set per-thread default value.

  **Результат:** the old value

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlThrDefSubstituteEntitiesDefaultValue(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [globals.c:1044](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/globals.c#L1044) · [parser.h:1429](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1429)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_2f7145269d39e963).

### XInclude и ссылки

| Аргументы | Назначение и использование |
| --- | --- |
| `ctxt`, `doc`, `node` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `doc`, `flags`, `tree`, `data`, `handler`, `node`, `func`, `loader` | Документ/поддерево для XInclude, флаги обработки и загрузчик с пользовательскими данными. Loader возвращает вход внешнего документа. |

- [`document\xml\xlinkGetDefaultDetect`](../../docs/core_catalog/bindings/document.lm2#L106381)

  The default detection routine, can be overridden, they call the default detection callbacks.

  **Результат:** the current function or NULL;

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xlinkGetDefaultDetect()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [xlink.c:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xlink.c#L61) · [xlink.h:161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xlink.h#L161)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_2276a243e749ca88).

- [`document\xml\xlinkGetDefaultHandler`](../../docs/core_catalog/bindings/document.lm2#L106371)

  Routines to set/get the default handlers.

  **Результат:** the current xlinkHandler value.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xlinkGetDefaultHandler()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [xlink.c:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xlink.c#L36) · [xlink.h:173](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xlink.h#L173)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_f13928b393602cf7).

- [`document\xml\xlinkIsLink`](../../docs/core_catalog/bindings/document.lm2#L101485)

  Link detection module itself.

  **Результат:** the xlinkType of the node (XLINK_TYPE_NONE if there is no
  link detected.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xlinkIsLink(doc := input_doc; node := input_node)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xlink.c:92](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xlink.c#L92) · [xlink.h:183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xlink.h#L183)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_6fb82afcdc6cd20c).

- [`document\xml\xlinkSetDefaultDetect`](../../docs/core_catalog/bindings/document.lm2#L97268)

  Set the default xlink detection routine

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xlinkSetDefaultDetect(func := input_func)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xlink.c:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xlink.c#L73) · [xlink.h:171](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xlink.h#L171)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_474f7490d29d38f2).

- [`document\xml\xlinkSetDefaultHandler`](../../docs/core_catalog/bindings/document.lm2#L106848)

  Set the default xlink handlers

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xlinkSetDefaultHandler(handler := input_handler)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xlink.c:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xlink.c#L49) · [xlink.h:181](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xlink.h#L181)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_36d9fc72e660c58d).

- [`document\xml\xmlEncodeSpecialChars`](../../docs/core_catalog/bindings/document.lm2#L98735)

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlEncodeSpecialChars(doc := input_doc; input := input_input)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [entities.h:141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/entities.h#L141)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_33d3379b2bfc2fb2).

- [`document\xml\xmlXIncludeFreeContext`](../../docs/core_catalog/bindings/document.lm2#L109081)

  Free an XInclude context

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlXIncludeFreeContext(ctxt := input_ctxt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xinclude.c:275](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xinclude.c#L275) · [xinclude.h:112](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xinclude.h#L112)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_7afb7be9afdb3b06).

- [`document\xml\xmlXIncludeGetLastError`](../../docs/core_catalog/bindings/document.lm2#L109072)

  **Результат:** the last error code.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlXIncludeGetLastError(ctxt := input_ctxt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xinclude.c:1971](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xinclude.c#L1971) · [xinclude.h:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xinclude.h#L110)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_64ba0307348ee735).

- [`document\xml\xmlXIncludeNewContext`](../../docs/core_catalog/bindings/document.lm2#L107175)

  contextual processing

  **Результат:** the new set

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlXIncludeNewContext(doc := input_doc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xinclude.c:251](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xinclude.c#L251) · [xinclude.h:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xinclude.h#L93)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_b1f76d10f91fca44).

- [`document\xml\xmlXIncludeProcess`](../../docs/core_catalog/bindings/document.lm2#L107142)

  standalone processing

  **Результат:** 0 if no substitution were done, -1 if some processing failed
  or the number of substitutions done.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlXIncludeProcess(doc := input_doc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xinclude.c:2118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xinclude.c#L2118) · [xinclude.h:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xinclude.h#L72)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_fe3a5f8bf493eb1d).

- [`document\xml\xmlXIncludeProcessFlags`](../../docs/core_catalog/bindings/document.lm2#L101351)

  Implement the XInclude substitution on the XML document `doc`

  **Результат:** 0 if no substitution were done, -1 if some processing failed
  or the number of substitutions done.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlXIncludeProcessFlags(doc := input_doc; flags := input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xinclude.c:2105](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xinclude.c#L2105) · [xinclude.h:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xinclude.h#L78)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_54f835528add937a).

- [`document\xml\xmlXIncludeProcessFlagsData`](../../docs/core_catalog/bindings/document.lm2#L101418)

  Implement the XInclude substitution on the XML document `doc`

  **Результат:** 0 if no substitution were done, -1 if some processing failed
  or the number of substitutions done.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlXIncludeProcessFlagsData(doc := input_doc; flags := input_flags; data := input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xinclude.c:2083](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xinclude.c#L2083) · [xinclude.h:81](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xinclude.h#L81)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_804314a11c15a16a).

- [`document\xml\xmlXIncludeProcessNode`](../../docs/core_catalog/bindings/document.lm2#L106168)

  Implement the XInclude substitution for the given subtree reusing the information and data coming from the given context.

  **Результат:** 0 if no substitution were done, -1 if some processing failed
  or the number of substitutions done.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlXIncludeProcessNode(ctxt := input_ctxt; tree := input_tree)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xinclude.c:2170](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xinclude.c#L2170) · [xinclude.h:114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xinclude.h#L114)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_0ca24df80b2efd99).

- [`document\xml\xmlXIncludeProcessTree`](../../docs/core_catalog/bindings/document.lm2#L107659)

  Implement the XInclude substitution for the given subtree

  **Результат:** 0 if no substitution were done, -1 if some processing failed
  or the number of substitutions done.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlXIncludeProcessTree(tree := input_tree)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xinclude.c:2158](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xinclude.c#L2158) · [xinclude.h:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xinclude.h#L89)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_09be2b1e7c486444).

- [`document\xml\xmlXIncludeProcessTreeFlags`](../../docs/core_catalog/bindings/document.lm2#L102787)

  Implement the XInclude substitution for the given subtree

  **Результат:** 0 if no substitution were done, -1 if some processing failed
  or the number of substitutions done.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlXIncludeProcessTreeFlags(tree := input_tree; flags := input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xinclude.c:2130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xinclude.c#L2130) · [xinclude.h:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xinclude.h#L91)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_bb00ba9e08a6f1dd).

- [`document\xml\xmlXIncludeProcessTreeFlagsData`](../../docs/core_catalog/bindings/document.lm2#L102804)

  Implement the XInclude substitution on the XML node `tree`

  **Результат:** 0 if no substitution were done, -1 if some processing failed
  or the number of substitutions done.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlXIncludeProcessTreeFlagsData(tree := input_tree; flags := input_flags; data := input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xinclude.c:2050](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xinclude.c#L2050) · [xinclude.h:85](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xinclude.h#L85)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_3cde7367f71fb5ab).

- [`document\xml\xmlXIncludeSetErrorHandler`](../../docs/core_catalog/bindings/document.lm2#L106139)

  Register a callback function that will be called on errors and warnings. If handler is NULL, the error handler will be deactivated.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlXIncludeSetErrorHandler(ctxt := input_ctxt; handler := input_handler; data := input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xinclude.c:1984](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xinclude.c#L1984) · [xinclude.h:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xinclude.h#L102)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_25211cfa64b2d51d).

- [`document\xml\xmlXIncludeSetFlags`](../../docs/core_catalog/bindings/document.lm2#L106153)

  Set the flags used for further processing of XML resources.

  **Результат:** 0 in case of success and -1 in case of error.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlXIncludeSetFlags(ctxt := input_ctxt; flags := input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xinclude.c:2020](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xinclude.c#L2020) · [xinclude.h:99](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xinclude.h#L99)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_ad6a8e4b00b6af49).

- [`document\xml\xmlXIncludeSetResourceLoader`](../../docs/core_catalog/bindings/document.lm2#L106124)

  Register a callback function that will be called to load included documents.

  **Форма вызова:**

  ```lm2
  document\xml\libxml2\xmlXIncludeSetResourceLoader(ctxt := input_ctxt; loader := input_loader; data := input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xinclude.c:2002](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xinclude.c#L2002) · [xinclude.h:106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xinclude.h#L106)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_90b0d45d45b785d7).

[Все группы операторов](../operators.ru.md) · [Документы XML](document-xml.ru.md)
