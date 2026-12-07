# Catalogs and external resources

Catalogs and external resources — the libxml2 library.

[All operator groups](../operators.en.md) · [XML documents](document-xml.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\xml`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| libxml2 | [Help](../../docs/core_catalog/bindings/scientific_formats_libxml2.help.lm2) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L96317) | XML parsing, creation and editing, XPath queries and document validation. |

<a id="purpose-catalogs"></a>
## Catalogs and external resources

XML Catalog maps public or system identifiers to resources. Entities and XInclude obtain external documents through selected loaders and resolution rules.

### XML Catalog entries and resolution

| Arguments | Meaning and use |
| --- | --- |
| `ctxt` | A processing context, reader/writer or the document/node acted on. The context retains settings and state between calls. |
| `catal`, `pubID`, `sysID`, `catalogs`, `filename`, `URI`, `type`, `orig` | A catalog and mapping entry: original identifier and replacement URI. Prefer/allow controls selection and permitted catalog sources. |

- [`document\xml\xmlACatalogAdd`](../../docs/core_catalog/bindings/document.lm2#L100786)

  Add an entry in the catalog, it may overwrite existing but different entries.

  **Result:** 0 if successful, -1 otherwise

  **Call shape [`xmlACatalogAdd`](../../docs/core_catalog/bindings/document.lm2#L100786):**

  ```lm2
  document\xml\libxml2\xmlACatalogAdd(input_catal input_type input_orig input_replace)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [catalog.c:3058](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/catalog.c#L3058) · [catalog.h:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/catalog.h#L89)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_89339c5fffdbdea8).

- [`document\xml\xmlACatalogDump`](../../docs/core_catalog/bindings/document.lm2#L100799)

  Dump the given catalog to the given file.

  **Call shape [`xmlACatalogDump`](../../docs/core_catalog/bindings/document.lm2#L100799):**

  ```lm2
  document\xml\libxml2\xmlACatalogDump(input_catal input_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [catalog.c:3034](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/catalog.c#L3034) · [catalog.h:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/catalog.h#L117)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_a291925821a19bd7).

- [`document\xml\xmlACatalogRemove`](../../docs/core_catalog/bindings/document.lm2#L100752)

  Remove an entry from the catalog

  **Result:** the number of entries removed if successful, -1 otherwise

  **Call shape [`xmlACatalogRemove`](../../docs/core_catalog/bindings/document.lm2#L100752):**

  ```lm2
  document\xml\libxml2\xmlACatalogRemove(input_catal input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [catalog.c:3103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/catalog.c#L3103) · [catalog.h:95](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/catalog.h#L95)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_d2186d97afb4a6ad).

- [`document\xml\xmlACatalogResolve`](../../docs/core_catalog/bindings/document.lm2#L100768)

  Do a complete resolution lookup of an External Identifier

  **Result:** the URI of the resource or NULL if not found, it must be freed
  by the caller.

  **Call shape [`xmlACatalogResolve`](../../docs/core_catalog/bindings/document.lm2#L100768):**

  ```lm2
  document\xml\libxml2\xmlACatalogResolve(input_catal input_pubID input_sysID)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [catalog.c:2945](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/catalog.c#L2945) · [catalog.h:99](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/catalog.h#L99)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_6093bc361447d843).

- [`document\xml\xmlACatalogResolvePublic`](../../docs/core_catalog/bindings/document.lm2#L100726)

  Try to lookup the catalog local reference associated to a public ID in that catalog

  **Result:** the local resource if found or NULL otherwise, the value returned
  must be freed by the caller.

  **Call shape [`xmlACatalogResolvePublic`](../../docs/core_catalog/bindings/document.lm2#L100726):**

  ```lm2
  document\xml\libxml2\xmlACatalogResolvePublic(input_catal input_pubID)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [catalog.c:2907](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/catalog.c#L2907) · [catalog.h:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/catalog.h#L108)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_9ce7ddaa55eb2fcf).

- [`document\xml\xmlACatalogResolveSystem`](../../docs/core_catalog/bindings/document.lm2#L100739)

  Try to lookup the catalog resource for a system ID

  **Result:** the resource if found or NULL otherwise, the value returned
  must be freed by the caller.

  **Call shape [`xmlACatalogResolveSystem`](../../docs/core_catalog/bindings/document.lm2#L100739):**

  ```lm2
  document\xml\libxml2\xmlACatalogResolveSystem(input_catal input_sysID)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [catalog.c:2869](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/catalog.c#L2869) · [catalog.h:104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/catalog.h#L104)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_b22186e1071b20e7).

- [`document\xml\xmlACatalogResolveURI`](../../docs/core_catalog/bindings/document.lm2#L100713)

  Do a complete resolution lookup of an URI

  **Result:** the URI of the resource or NULL if not found, it must be freed
  by the caller.

  **Call shape [`xmlACatalogResolveURI`](../../docs/core_catalog/bindings/document.lm2#L100713):**

  ```lm2
  document\xml\libxml2\xmlACatalogResolveURI(input_catal input_URI)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [catalog.c:2995](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/catalog.c#L2995) · [catalog.h:112](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/catalog.h#L112)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_ffaa5a3de6188426).

- [`document\xml\xmlCatalogAdd`](../../docs/core_catalog/bindings/document.lm2#L97034)

  Add an entry in the catalog, it may overwrite existing but different entries. If called before any other catalog routine, allows to override the default shared catalog put in place by #xmlInitializeCatalog;

  **Result:** 0 if successful, -1 otherwise

  **Call shape [`xmlCatalogAdd`](../../docs/core_catalog/bindings/document.lm2#L97034):**

  ```lm2
  document\xml\libxml2\xmlCatalogAdd(input_type input_orig input_replace)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [catalog.c:3491](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/catalog.c#L3491) · [catalog.h:154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/catalog.h#L154)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_3ee7074fe1f03c41).

- [`document\xml\xmlCatalogAddLocal`](../../docs/core_catalog/bindings/document.lm2#L99576)

  Add the new entry to the catalog list

  **Result:** the updated list

  **Call shape [`xmlCatalogAddLocal`](../../docs/core_catalog/bindings/document.lm2#L99576):**

  ```lm2
  document\xml\libxml2\xmlCatalogAddLocal(input_catalogs input_URL)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [catalog.c:3698](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/catalog.c#L3698) · [catalog.h:175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/catalog.h#L175)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_0751473ea7883196).

- [`document\xml\xmlCatalogCleanup`](../../docs/core_catalog/bindings/document.lm2#L106583)

  Free up all the memory associated with catalogs

  **Call shape [`xmlCatalogCleanup`](../../docs/core_catalog/bindings/document.lm2#L106583):**

  ```lm2
  document\xml\libxml2\xmlCatalogCleanup()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [catalog.c:3357](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/catalog.c#L3357) · [catalog.h:137](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/catalog.h#L137)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_ff09a2c23b6b00d8).

- [`document\xml\xmlCatalogConvert`](../../docs/core_catalog/bindings/document.lm2#L106263)

  Convert all the SGML catalog entries as XML ones

  **Result:** the number of entries converted if successful, -1 otherwise

  **Call shape [`xmlCatalogConvert`](../../docs/core_catalog/bindings/document.lm2#L106263):**

  ```lm2
  document\xml\libxml2\xmlCatalogConvert()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [catalog.c:3551](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/catalog.c#L3551) · [catalog.h:165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/catalog.h#L165)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_e6ec5a301f6defcf).

- [`document\xml\xmlCatalogDump`](../../docs/core_catalog/bindings/document.lm2#L106841)

  Dump all the global catalog content to the given file.

  **Call shape [`xmlCatalogDump`](../../docs/core_catalog/bindings/document.lm2#L106841):**

  ```lm2
  document\xml\libxml2\xmlCatalogDump(input_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [catalog.c:3460](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/catalog.c#L3460) · [catalog.h:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/catalog.h#L140)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_2fb9dcf17c60ded8).

- [`document\xml\xmlCatalogDumpDoc`](../../docs/core_catalog/bindings/document.lm2#L106445)

  Dump all the global catalog content as a xmlDoc This function is just for testing/debugging purposes

  **Result:** The catalog as xmlDoc or NULL if failed, it must be freed by the caller.

  **Call shape [`xmlCatalogDumpDoc`](../../docs/core_catalog/bindings/document.lm2#L106445):**

  ```lm2
  document\xml\libxml2\xmlCatalogDumpDoc()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [catalog.c:3476](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/catalog.c#L3476) · [catalog.h:142](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/catalog.h#L142)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_446a23928b7a74e5).

- [`document\xml\xmlCatalogFreeLocal`](../../docs/core_catalog/bindings/document.lm2#L106653)

  Strictly minimal interfaces for per-document catalogs used by the parser.

  **Call shape [`xmlCatalogFreeLocal`](../../docs/core_catalog/bindings/document.lm2#L106653):**

  ```lm2
  document\xml\libxml2\xmlCatalogFreeLocal(input_catalogs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [catalog.c:3683](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/catalog.c#L3683) · [catalog.h:168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/catalog.h#L168)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_6d27a69df2917383).

- [`document\xml\xmlCatalogGetDefaults`](../../docs/core_catalog/bindings/document.lm2#L106435)

  Used to get the user preference w.r.t. to what catalogs should be accepted

  **Result:** the current xmlCatalogAllow value

  **Call shape [`xmlCatalogGetDefaults`](../../docs/core_catalog/bindings/document.lm2#L106435):**

  ```lm2
  document\xml\libxml2\xmlCatalogGetDefaults()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [catalog.c:3576](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/catalog.c#L3576) · [catalog.h:195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/catalog.h#L195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_b2e2321241bf0809).

- [`document\xml\xmlCatalogGetPublic`](../../docs/core_catalog/bindings/document.lm2#L96861)

  Try to lookup the catalog reference associated to a public ID

  **Result:** the resource if found or NULL otherwise.

  **Call shape [`xmlCatalogGetPublic`](../../docs/core_catalog/bindings/document.lm2#L96861):**

  ```lm2
  document\xml\libxml2\xmlCatalogGetPublic(input_pubID)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [catalog.c:3854](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/catalog.c#L3854) · [catalog.h:204](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/catalog.h#L204)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_5984e74a3143a625).

- [`document\xml\xmlCatalogGetSystem`](../../docs/core_catalog/bindings/document.lm2#L96994)

  DEPRECATED interfaces

  **Result:** the resource if found or NULL otherwise.

  **Call shape [`xmlCatalogGetSystem`](../../docs/core_catalog/bindings/document.lm2#L96994):**

  ```lm2
  document\xml\libxml2\xmlCatalogGetSystem(input_sysID)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [catalog.c:3809](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/catalog.c#L3809) · [catalog.h:198](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/catalog.h#L198)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_9b5903ca30ba19ea).

- [`document\xml\xmlCatalogIsEmpty`](../../docs/core_catalog/bindings/document.lm2#L107014)

  Check is a catalog is empty

  **Result:** 1 if the catalog is empty, 0 if not, amd -1 in case of error.

  **Call shape [`xmlCatalogIsEmpty`](../../docs/core_catalog/bindings/document.lm2#L107014):**

  ```lm2
  document\xml\libxml2\xmlCatalogIsEmpty(input_catal)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [catalog.c:3161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/catalog.c#L3161) · [catalog.h:125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/catalog.h#L125)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_7ae570e58ffe3839).

- [`document\xml\xmlCatalogLocalResolve`](../../docs/core_catalog/bindings/document.lm2#L99373)

  Do a complete resolution lookup of an External Identifier using a document's private catalog list

  **Result:** the URI of the resource or NULL if not found, it must be freed
  by the caller.

  **Call shape [`xmlCatalogLocalResolve`](../../docs/core_catalog/bindings/document.lm2#L99373):**

  ```lm2
  document\xml\libxml2\xmlCatalogLocalResolve(input_catalogs input_pubID input_sysID)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [catalog.c:3733](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/catalog.c#L3733) · [catalog.h:178](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/catalog.h#L178)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_e91805d5395923f4).

- [`document\xml\xmlCatalogLocalResolveURI`](../../docs/core_catalog/bindings/document.lm2#L99563)

  Do a complete resolution lookup of an URI using a document's private catalog list

  **Result:** the URI of the resource or NULL if not found, it must be freed
  by the caller.

  **Call shape [`xmlCatalogLocalResolveURI`](../../docs/core_catalog/bindings/document.lm2#L99563):**

  ```lm2
  document\xml\libxml2\xmlCatalogLocalResolveURI(input_catalogs input_URI)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [catalog.c:3774](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/catalog.c#L3774) · [catalog.h:182](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/catalog.h#L182)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_165c3fdaf22992d1).

- [`document\xml\xmlCatalogRemove`](../../docs/core_catalog/bindings/document.lm2#L97089)

  Remove an entry from the catalog

  **Result:** the number of entries removed if successful, -1 otherwise

  **Call shape [`xmlCatalogRemove`](../../docs/core_catalog/bindings/document.lm2#L97089):**

  ```lm2
  document\xml\libxml2\xmlCatalogRemove(input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [catalog.c:3531](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/catalog.c#L3531) · [catalog.h:158](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/catalog.h#L158)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_1d399b087a8b1892).

- [`document\xml\xmlCatalogResolve`](../../docs/core_catalog/bindings/document.lm2#L96850)

  Do a complete resolution lookup of an External Identifier

  **Result:** the URI of the resource or NULL if not found, it must be freed
  by the caller.

  **Call shape [`xmlCatalogResolve`](../../docs/core_catalog/bindings/document.lm2#L96850):**

  ```lm2
  document\xml\libxml2\xmlCatalogResolve(input_pubID input_sysID)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [catalog.c:3422](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/catalog.c#L3422) · [catalog.h:145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/catalog.h#L145)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_8dd20d3e65733f2d).

- [`document\xml\xmlCatalogResolvePublic`](../../docs/core_catalog/bindings/document.lm2#L96872)

  Try to lookup the catalog reference associated to a public ID

  **Result:** the resource if found or NULL otherwise, the value returned
  must be freed by the caller.

  **Call shape [`xmlCatalogResolvePublic`](../../docs/core_catalog/bindings/document.lm2#L96872):**

  ```lm2
  document\xml\libxml2\xmlCatalogResolvePublic(input_pubID)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [catalog.c:3404](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/catalog.c#L3404) · [catalog.h:150](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/catalog.h#L150)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_04695c0c4711e518).

- [`document\xml\xmlCatalogResolveSystem`](../../docs/core_catalog/bindings/document.lm2#L97005)

  Try to lookup the catalog resource for a system ID

  **Result:** the resource if found or NULL otherwise, the value returned
  must be freed by the caller.

  **Call shape [`xmlCatalogResolveSystem`](../../docs/core_catalog/bindings/document.lm2#L97005):**

  ```lm2
  document\xml\libxml2\xmlCatalogResolveSystem(input_sysID)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [catalog.c:3386](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/catalog.c#L3386) · [catalog.h:148](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/catalog.h#L148)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_938a52faaa1a5527).

- [`document\xml\xmlCatalogResolveURI`](../../docs/core_catalog/bindings/document.lm2#L96668)

  Do a complete resolution lookup of an URI

  **Result:** the URI of the resource or NULL if not found, it must be freed
  by the caller.

  **Call shape [`xmlCatalogResolveURI`](../../docs/core_catalog/bindings/document.lm2#L96668):**

  ```lm2
  document\xml\libxml2\xmlCatalogResolveURI(input_URI)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [catalog.c:3441](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/catalog.c#L3441) · [catalog.h:152](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/catalog.h#L152)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_e61c7ccbb16b9419).

- [`document\xml\xmlCatalogSetDebug`](../../docs/core_catalog/bindings/document.lm2#L97492)

  Preference settings.

  **Result:** the previous value of the catalog debugging level

  **Call shape [`xmlCatalogSetDebug`](../../docs/core_catalog/bindings/document.lm2#L97492):**

  ```lm2
  document\xml\libxml2\xmlCatalogSetDebug(input_level)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [catalog.c:3659](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/catalog.c#L3659) · [catalog.h:184](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/catalog.h#L184)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_fafced785fc0b10a).

- [`document\xml\xmlCatalogSetDefaultPrefer`](../../docs/core_catalog/bindings/document.lm2#L97306)

  Allows to set the preference between public and system for deletion in XML Catalog resolution. C.f. section 4.1.1 of the spec Values accepted are XML_CATA_PREFER_PUBLIC or XML_CATA_PREFER_SYSTEM

  **Result:** the previous value of the default preference for delegation

  **Call shape [`xmlCatalogSetDefaultPrefer`](../../docs/core_catalog/bindings/document.lm2#L97306):**

  ```lm2
  document\xml\libxml2\xmlCatalogSetDefaultPrefer(input_prefer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [catalog.c:3624](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/catalog.c#L3624) · [catalog.h:191](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/catalog.h#L191)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_8f1fe395804babca).

- [`document\xml\xmlCatalogSetDefaults`](../../docs/core_catalog/bindings/document.lm2#L97293)

  Used to set the user preference w.r.t. to what catalogs should be accepted

  **Call shape [`xmlCatalogSetDefaults`](../../docs/core_catalog/bindings/document.lm2#L97293):**

  ```lm2
  document\xml\libxml2\xmlCatalogSetDefaults(input_allow)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [catalog.c:3590](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/catalog.c#L3590) · [catalog.h:193](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/catalog.h#L193)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_9f245c9379398ff8).

- [`document\xml\xmlConvertSGMLCatalog`](../../docs/core_catalog/bindings/document.lm2#L107021)

  Convert all the SGML catalog entries as XML ones

  **Result:** the number of entries converted if successful, -1 otherwise

  **Call shape [`xmlConvertSGMLCatalog`](../../docs/core_catalog/bindings/document.lm2#L107021):**

  ```lm2
  document\xml\libxml2\xmlConvertSGMLCatalog(input_catal)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [catalog.c:840](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/catalog.c#L840) · [catalog.h:85](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/catalog.h#L85)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_fbd45aa7d8e4695e).

- [`document\xml\xmlCtxtGetCatalogs`](../../docs/core_catalog/bindings/document.lm2#L108155)

  **Result:** the local catalogs.

  **Call shape [`xmlCtxtGetCatalogs`](../../docs/core_catalog/bindings/document.lm2#L108155):**

  ```lm2
  document\xml\libxml2\xmlCtxtGetCatalogs(input_ctxt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [parserInternals.c:3100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parserInternals.c#L3100) · [parser.h:1912](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1912)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_5920d2834aa6f6f4).

- [`document\xml\xmlCtxtSetCatalogs`](../../docs/core_catalog/bindings/document.lm2#L103663)

  Set the local catalogs.

  **Call shape [`xmlCtxtSetCatalogs`](../../docs/core_catalog/bindings/document.lm2#L103663):**

  ```lm2
  document\xml\libxml2\xmlCtxtSetCatalogs(input_ctxt input_catalogs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [parserInternals.c:3114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parserInternals.c#L3114) · [parser.h:1914](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1914)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_1affcae3b4b1add4).

- [`document\xml\xmlFreeCatalog`](../../docs/core_catalog/bindings/document.lm2#L107031)

  Free the memory allocated to a Catalog

  **Call shape [`xmlFreeCatalog`](../../docs/core_catalog/bindings/document.lm2#L107031):**

  ```lm2
  document\xml\libxml2\xmlFreeCatalog(input_catal)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [catalog.c:478](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/catalog.c#L478) · [catalog.h:122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/catalog.h#L122)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_5fde0302a428e77f).

- [`document\xml\xmlInitializeCatalog`](../../docs/core_catalog/bindings/document.lm2#L106613)

  Global operations.

  **Call shape [`xmlInitializeCatalog`](../../docs/core_catalog/bindings/document.lm2#L106613):**

  ```lm2
  document\xml\libxml2\xmlInitializeCatalog()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [catalog.c:3217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/catalog.c#L3217) · [catalog.h:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/catalog.h#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_004e3a0f8c120c85).

- [`document\xml\xmlLoadACatalog`](../../docs/core_catalog/bindings/document.lm2#L96411)

  Load the catalog and build the associated data structures. This can be either an XML Catalog or an SGML Catalog It will recurse in SGML CATALOG entries. On the other hand XML Catalogs are not handled recursively.

  **Result:** the catalog parsed or NULL in case of error

  **Call shape [`xmlLoadACatalog`](../../docs/core_catalog/bindings/document.lm2#L96411):**

  ```lm2
  document\xml\libxml2\xmlLoadACatalog(input_filename)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [catalog.c:2756](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/catalog.c#L2756) · [catalog.h:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/catalog.h#L78)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_ad1d31b887bd4559).

- [`document\xml\xmlLoadCatalog`](../../docs/core_catalog/bindings/document.lm2#L96459)

  Load the catalog and makes its definitions effective for the default external entity loader. It will recurse in SGML CATALOG entries. this function is not thread safe, catalog initialization should preferably be done once at startup

  **Result:** 0 in case of success -1 in case of error

  **Call shape [`xmlLoadCatalog`](../../docs/core_catalog/bindings/document.lm2#L96459):**

  ```lm2
  document\xml\libxml2\xmlLoadCatalog(input_filename)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [catalog.c:3274](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/catalog.c#L3274) · [catalog.h:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/catalog.h#L133)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_79949bad6fcf4061).

- [`document\xml\xmlLoadCatalogs`](../../docs/core_catalog/bindings/document.lm2#L96550)

  Load the catalogs and makes their definitions effective for the default external entity loader. this function is not thread safe, catalog initialization should preferably be done once at startup

  **Call shape [`xmlLoadCatalogs`](../../docs/core_catalog/bindings/document.lm2#L96550):**

  ```lm2
  document\xml\libxml2\xmlLoadCatalogs(input_paths)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [catalog.c:3311](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/catalog.c#L3311) · [catalog.h:135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/catalog.h#L135)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_70a71a2cd5a64975).

- [`document\xml\xmlLoadSGMLSuperCatalog`](../../docs/core_catalog/bindings/document.lm2#L96419)

  Load an SGML super catalog. It won't expand CATALOG or DELEGATE references. This is only needed for manipulating SGML Super Catalogs like adding and removing CATALOG or DELEGATE entries.

  **Result:** the catalog parsed or NULL in case of error

  **Call shape [`xmlLoadSGMLSuperCatalog`](../../docs/core_catalog/bindings/document.lm2#L96419):**

  ```lm2
  document\xml\libxml2\xmlLoadSGMLSuperCatalog(input_filename)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [catalog.c:2719](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/catalog.c#L2719) · [catalog.h:82](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/catalog.h#L82)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_a1d8f948e88831d2).

- [`document\xml\xmlNewCatalog`](../../docs/core_catalog/bindings/document.lm2#L97513)

  Operations on a given catalog.

  **Result:** the xmlCatalog or NULL in case of error

  **Call shape [`xmlNewCatalog`](../../docs/core_catalog/bindings/document.lm2#L97513):**

  ```lm2
  document\xml\libxml2\xmlNewCatalog(input_sgml)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [catalog.c:3132](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/catalog.c#L3132) · [catalog.h:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/catalog.h#L70)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_097fa967d21168a9).

- [`document\xml\xmlParseCatalogFile`](../../docs/core_catalog/bindings/document.lm2#L96430)

  parse an XML file and build a tree. It's like #xmlParseFile except it bypass all catalog lookups.

  **Result:** the resulting document tree or NULL in case of error

  **Call shape [`xmlParseCatalogFile`](../../docs/core_catalog/bindings/document.lm2#L96430):**

  ```lm2
  document\xml\libxml2\xmlParseCatalogFile(input_filename)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [catalog.c:933](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/catalog.c#L933) · [catalog.h:161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/catalog.h#L161)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_843544dfd8c6ed4f).

### Entities and external declarations

| Arguments | Meaning and use |
| --- | --- |
| `ctxt`, `doc`, `ctx` | A processing context, reader/writer or the document/node acted on. The context retains settings and state between calls. |
| `name`, `publicId`, `systemId`, `URL`, `ID`, `content`, `type`, `entity` | An entity name, public/system identifier and contents or base URI for external-entity loading. |

- [`document\xml\xmlAddDocEntity`](../../docs/core_catalog/bindings/document.lm2#L101198)

  Add a new entity to the document's internal subset.

  **Result:** a pointer to the entity or NULL in case of error

  **Call shape [`xmlAddDocEntity`](../../docs/core_catalog/bindings/document.lm2#L101198):**

  ```lm2
  document\xml\libxml2\xmlAddDocEntity(input_doc input_name input_type input_publicId input_systemId input_content)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [entities.c:356](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/entities.c#L356) · [entities.h:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/entities.h#L113)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_fbde31efbc5d0b9a).

- [`document\xml\xmlAddEntity`](../../docs/core_catalog/bindings/document.lm2#L101405)

  Register a new entity for this document.

  **Result:** an xmlParserErrors error code.

  **Call shape [`xmlAddEntity`](../../docs/core_catalog/bindings/document.lm2#L101405):**

  ```lm2
  document\xml\libxml2\xmlAddEntity(input_doc input_extSubset input_name input_type input_publicId input_systemId input_content input_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [entities.c:170](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/entities.c#L170) · [entities.h:104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/entities.h#L104)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_c57a4a4765df68f0).

- [`document\xml\xmlCopyEntitiesTable`](../../docs/core_catalog/bindings/document.lm2#L107267)

  Build a copy of an entity table.

  **Result:** the new xmlEntitiesTable or NULL in case of error.

  **Call shape [`xmlCopyEntitiesTable`](../../docs/core_catalog/bindings/document.lm2#L107267):**

  ```lm2
  document\xml\libxml2\xmlCopyEntitiesTable(input_table)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [entities.c:656](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/entities.c#L656) · [entities.h:148](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/entities.h#L148)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_5e8043a2db11b06c).

- [`document\xml\xmlCreateEntitiesTable`](../../docs/core_catalog/bindings/document.lm2#L106415)

  Create and initialize an empty entities hash table.

  **Result:** the xmlEntitiesTable just created or NULL in case of error.

  **Call shape [`xmlCreateEntitiesTable`](../../docs/core_catalog/bindings/document.lm2#L106415):**

  ```lm2
  document\xml\libxml2\xmlCreateEntitiesTable()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [entities.c:556](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/entities.c#L556) · [entities.h:145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/entities.h#L145)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_6c0e51e5b3092e85).

- [`document\xml\xmlCreateEntityParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L96684)

  Create a parser context for an external entity Automatic support for ZLIB/Compress compressed document is provided by default if found at compile-time.

  **Result:** the new parser context or NULL

  **Call shape [`xmlCreateEntityParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L96684):**

  ```lm2
  document\xml\libxml2\xmlCreateEntityParserCtxt(input_URL input_ID input_base)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [parser.c:12395](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L12395) · [parserInternals.h:274](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L274)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_d44b45075a1ef2ea).

- [`document\xml\xmlDebugDumpEntities`](../../docs/core_catalog/bindings/document.lm2#L99979)

  Dumps debug information for all the entities in use by the document

  **Call shape [`xmlDebugDumpEntities`](../../docs/core_catalog/bindings/document.lm2#L99979):**

  ```lm2
  document\xml\libxml2\xmlDebugDumpEntities(input_output input_doc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [debugXML.c:1334](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/debugXML.c#L1334) · [debugXML.h:64](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/debugXML.h#L64)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_eee96d4ac2a97c89).

- [`document\xml\xmlDumpEntitiesTable`](../../docs/core_catalog/bindings/document.lm2#L100626)

  This will dump the content of the entity table as an XML DTD definition.

  **Call shape [`xmlDumpEntitiesTable`](../../docs/core_catalog/bindings/document.lm2#L100626):**

  ```lm2
  document\xml\libxml2\xmlDumpEntitiesTable(input_buf input_table)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [entities.c:707](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/entities.c#L707) · [entities.h:155](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/entities.h#L155)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_e11269afd4d8ddad).

- [`document\xml\xmlDumpEntityDecl`](../../docs/core_catalog/bindings/document.lm2#L100639)

  This will dump the content of the entity table as an XML DTD definition.

  **Call shape [`xmlDumpEntityDecl`](../../docs/core_catalog/bindings/document.lm2#L100639):**

  ```lm2
  document\xml\libxml2\xmlDumpEntityDecl(input_buf input_ent)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [entities.c:671](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/entities.c#L671) · [entities.h:159](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/entities.h#L159)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_eb79e9f89fdcace0).

- [`document\xml\xmlEncodeEntitiesReentrant`](../../docs/core_catalog/bindings/document.lm2#L101103)

  Replace special characters with predefined entities or numeric character references.

  **Result:** a newly allocated string with substitutions.

  **Call shape [`xmlEncodeEntitiesReentrant`](../../docs/core_catalog/bindings/document.lm2#L101103):**

  ```lm2
  document\xml\libxml2\xmlEncodeEntitiesReentrant(input_doc input_input)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [entities.c:500](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/entities.c#L500) · [entities.h:138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/entities.h#L138)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_3af3562d1b1ee7e3).

- [`document\xml\xmlFreeEntitiesTable`](../../docs/core_catalog/bindings/document.lm2#L107256)

  Deallocate the memory used by an entities hash table.

  **Call shape [`xmlFreeEntitiesTable`](../../docs/core_catalog/bindings/document.lm2#L107256):**

  ```lm2
  document\xml\libxml2\xmlFreeEntitiesTable(input_table)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [entities.c:580](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/entities.c#L580) · [entities.h:151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/entities.h#L151)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_c92929dd081cade6).

- [`document\xml\xmlFreeEntity`](../../docs/core_catalog/bindings/document.lm2#L107277)

  Frees the entity.

  **Call shape [`xmlFreeEntity`](../../docs/core_catalog/bindings/document.lm2#L107277):**

  ```lm2
  document\xml\libxml2\xmlFreeEntity(input_entity)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [entities.c:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/entities.c#L78) · [entities.h:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/entities.h#L102)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_d69dfdac84890da4).

- [`document\xml\xmlGetDocEntity`](../../docs/core_catalog/bindings/document.lm2#L98752)

  Look up a general entity in the internal and external subset of `doc`. Also checks for predefined entities.

  **Result:** a pointer to the entity or NULL if not found.

  **Call shape [`xmlGetDocEntity`](../../docs/core_catalog/bindings/document.lm2#L98752):**

  ```lm2
  document\xml\libxml2\xmlGetDocEntity(input_doc input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [entities.c:467](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/entities.c#L467) · [entities.h:129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/entities.h#L129)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_843d83d1883a3f67).

- [`document\xml\xmlGetExternalEntityLoader`](../../docs/core_catalog/bindings/document.lm2#L106455)

  Get the default external entity resolver function for the application

  **Result:** the #xmlExternalEntityLoader function pointer

  **Call shape [`xmlGetExternalEntityLoader`](../../docs/core_catalog/bindings/document.lm2#L106455):**

  ```lm2
  document\xml\libxml2\xmlGetExternalEntityLoader()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [parserInternals.c:2620](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parserInternals.c#L2620) · [parser.h:1677](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1677)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_f9a83d01ca80b58a).

- [`document\xml\xmlGetParameterEntity`](../../docs/core_catalog/bindings/document.lm2#L101138)

  Look up a paramater entity in the internal and external subset of `doc`.

  **Result:** a pointer to the entity or NULL if not found.

  **Call shape [`xmlGetParameterEntity`](../../docs/core_catalog/bindings/document.lm2#L101138):**

  ```lm2
  document\xml\libxml2\xmlGetParameterEntity(input_doc input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [entities.c:419](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/entities.c#L419) · [entities.h:135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/entities.h#L135)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_796c59e50a6db516).

- [`document\xml\xmlGetPredefinedEntity`](../../docs/core_catalog/bindings/document.lm2#L96792)

  Look up a predefined entity.

  **Result:** the entity, or NULL if not found.

  **Call shape [`xmlGetPredefinedEntity`](../../docs/core_catalog/bindings/document.lm2#L96792):**

  ```lm2
  document\xml\libxml2\xmlGetPredefinedEntity(input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [entities.c:299](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/entities.c#L299) · [entities.h:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/entities.h#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_60f6e7f179fb840f).

- [`document\xml\xmlLoadExternalEntity`](../../docs/core_catalog/bindings/document.lm2#L97676)

  `URL` is a filename or URL. If if contains the substring "://", it is assumed to be a Legacy Extended IRI. Otherwise, it is treated as a filesystem path.

  **Result:** the xmlParserInput or NULL

  **Call shape [`xmlLoadExternalEntity`](../../docs/core_catalog/bindings/document.lm2#L97676):**

  ```lm2
  document\xml\libxml2\xmlLoadExternalEntity(input_URL input_ID input_ctxt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [parserInternals.c:2712](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parserInternals.c#L2712) · [parser.h:1679](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1679)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_55a646d247e9f701).

- [`document\xml\xmlNewEntity`](../../docs/core_catalog/bindings/document.lm2#L101222)

  Create a new entity.

  **Result:** a pointer to the entity or NULL in case of error

  **Call shape [`xmlNewEntity`](../../docs/core_catalog/bindings/document.lm2#L101222):**

  ```lm2
  document\xml\libxml2\xmlNewEntity(input_doc input_name input_type input_publicId input_systemId input_content)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [entities.c:379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/entities.c#L379) · [entities.h:95](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/entities.h#L95)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_b8288f2312938b35).

- [`document\xml\xmlNewEntityInputStream`](../../docs/core_catalog/bindings/document.lm2#L103744)

  Create a new input stream based on an xmlEntity

  **Result:** the new input stream or NULL

  **Call shape [`xmlNewEntityInputStream`](../../docs/core_catalog/bindings/document.lm2#L103744):**

  ```lm2
  document\xml\libxml2\xmlNewEntityInputStream(input_ctxt input_entity)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [parserInternals.c:2214](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parserInternals.c#L2214) · [parserInternals.h:302](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L302)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_25c2ec0b3d246763).

- [`document\xml\xmlNoNetExternalEntityLoader`](../../docs/core_catalog/bindings/document.lm2#L97660)

  A specific entity loader disabling network accesses, though still allowing local catalog accesses for resolution.

  **Result:** a new allocated xmlParserInput, or NULL.

  **Call shape [`xmlNoNetExternalEntityLoader`](../../docs/core_catalog/bindings/document.lm2#L97660):**

  ```lm2
  document\xml\libxml2\xmlNoNetExternalEntityLoader(input_URL input_ID input_ctxt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [parserInternals.c:2570](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parserInternals.c#L2570) · [xmlIO.h:327](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlIO.h#L327)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_3d8ca4d26d8c24f2).

- [`document\xml\xmlParseCtxtExternalEntity`](../../docs/core_catalog/bindings/document.lm2#L103183)

  Parse an external general entity within an existing parsing context An external general parsed entity is well-formed if it matches the production labeled extParsedEnt.

  **Result:** 0 if the entity is well formed, -1 in case of args problem and
  the parser error code otherwise

  **Call shape [`xmlParseCtxtExternalEntity`](../../docs/core_catalog/bindings/document.lm2#L103183):**

  ```lm2
  document\xml\libxml2\xmlParseCtxtExternalEntity(input_ctx input_URL input_ID input_lst)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [parser.c:11904](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L11904) · [parser.h:1584](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1584)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_7005b4344002d76f).

- [`document\xml\xmlParseEntity`](../../docs/core_catalog/bindings/document.lm2#L96437)

  Parse an XML external entity out of context and build a tree.

  **Result:** the resulting document tree

  **Call shape [`xmlParseEntity`](../../docs/core_catalog/bindings/document.lm2#L96437):**

  ```lm2
  document\xml\libxml2\xmlParseEntity(input_filename)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [parser.c:12373](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L12373) · [parser.h:1520](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1520)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_2fa7c4468f174e5e).

- [`document\xml\xmlParseEntityDecl`](../../docs/core_catalog/bindings/document.lm2#L107918)

  Parse an entity declaration. Always consumes '<!'.

  **Call shape [`xmlParseEntityDecl`](../../docs/core_catalog/bindings/document.lm2#L107918):**

  ```lm2
  document\xml\libxml2\xmlParseEntityDecl(input_ctxt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [parser.c:5423](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L5423) · [parserInternals.h:377](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L377)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_6c2b4ead08016bf2).

- [`document\xml\xmlParseEntityRef`](../../docs/core_catalog/bindings/document.lm2#L108048)

  **Result:** the xmlEntity if found, or NULL otherwise.

  **Call shape [`xmlParseEntityRef`](../../docs/core_catalog/bindings/document.lm2#L108048):**

  ```lm2
  document\xml\libxml2\xmlParseEntityRef(input_ctxt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [parser.c:7523](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L7523) · [parserInternals.h:425](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L425)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_fd9a566aff0f77f6).

- [`document\xml\xmlParseEntityValue`](../../docs/core_catalog/bindings/document.lm2#L103918)

  Parse a value for ENTITY declarations

  **Result:** the EntityValue parsed with reference substituted or NULL

  **Call shape [`xmlParseEntityValue`](../../docs/core_catalog/bindings/document.lm2#L103918):**

  ```lm2
  document\xml\libxml2\xmlParseEntityValue(input_ctxt input_orig)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [parser.c:3634](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L3634) · [parserInternals.h:343](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L343)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_25173f0af46ddca3).

- [`document\xml\xmlParseExternalEntity`](../../docs/core_catalog/bindings/document.lm2#L101815)

  Parse an external general entity An external general parsed entity is well-formed if it matches the production labeled extParsedEnt.

  **Result:** 0 if the entity is well formed, -1 in case of args problem and
  the parser error code otherwise

  **Call shape [`xmlParseExternalEntity`](../../docs/core_catalog/bindings/document.lm2#L101815):**

  ```lm2
  document\xml\libxml2\xmlParseExternalEntity(input_doc input_sax input_user_data input_depth input_URL input_ID input_lst)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [parser.c:11949](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L11949) · [parser.h:1575](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1575)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_2f385bdecab13f9a).

- [`document\xml\xmlSAX2EntityDecl`](../../docs/core_catalog/bindings/document.lm2#L99448)

  An entity definition has been parsed

  **Call shape [`xmlSAX2EntityDecl`](../../docs/core_catalog/bindings/document.lm2#L99448):**

  ```lm2
  document\xml\libxml2\xmlSAX2EntityDecl(input_ctx input_name input_type input_publicId input_systemId input_content)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SAX2.c:509](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/SAX2.c#L509) · [SAX2.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/SAX2.h#L66)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_8f41acc9cb9c62fc).

- [`document\xml\xmlSAX2GetEntity`](../../docs/core_catalog/bindings/document.lm2#L99600)

  Get an entity by name

  **Result:** the xmlEntity if found.

  **Call shape [`xmlSAX2GetEntity`](../../docs/core_catalog/bindings/document.lm2#L99600):**

  ```lm2
  document\xml\libxml2\xmlSAX2GetEntity(input_ctx input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SAX2.c:445](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/SAX2.c#L445) · [SAX2.h:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/SAX2.h#L55)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_57ec6985ef5a6228).

- [`document\xml\xmlSAX2GetParameterEntity`](../../docs/core_catalog/bindings/document.lm2#L99608)

  Get a parameter entity by name

  **Result:** the xmlEntity if found.

  **Call shape [`xmlSAX2GetParameterEntity`](../../docs/core_catalog/bindings/document.lm2#L99608):**

  ```lm2
  document\xml\libxml2\xmlSAX2GetParameterEntity(input_ctx input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SAX2.c:489](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/SAX2.c#L489) · [SAX2.h:58](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/SAX2.h#L58)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_1c9353fee3578c16).

- [`document\xml\xmlSAX2ResolveEntity`](../../docs/core_catalog/bindings/document.lm2#L99388)

  This is only used to load DTDs. The preferred way to install custom resolvers is #xmlCtxtSetResourceLoader.

  **Result:** a parser input.

  **Call shape [`xmlSAX2ResolveEntity`](../../docs/core_catalog/bindings/document.lm2#L99388):**

  ```lm2
  document\xml\libxml2\xmlSAX2ResolveEntity(input_ctx input_publicId input_systemId)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SAX2.c:384](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/SAX2.c#L384) · [SAX2.h:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/SAX2.h#L61)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_051e20c268cda768).

- [`document\xml\xmlSAX2UnparsedEntityDecl`](../../docs/core_catalog/bindings/document.lm2#L99357)

  What to do when an unparsed entity declaration is parsed

  **Call shape [`xmlSAX2UnparsedEntityDecl`](../../docs/core_catalog/bindings/document.lm2#L99357):**

  ```lm2
  document\xml\libxml2\xmlSAX2UnparsedEntityDecl(input_ctx input_name input_publicId input_systemId input_notationName)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SAX2.c:756](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/SAX2.c#L756) · [SAX2.h:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/SAX2.h#L91)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_a1b34fa161afb3f9).

- [`document\xml\xmlSAXParseEntity`](../../docs/core_catalog/bindings/document.lm2#L104348)

  Parse an XML external entity out of context and build a tree. It use the given SAX function block to handle the parsing callback. If sax is NULL, fallback to the default DOM tree building routines.

  **Result:** the resulting document tree

  **Call shape [`xmlSAXParseEntity`](../../docs/core_catalog/bindings/document.lm2#L104348):**

  ```lm2
  document\xml\libxml2\xmlSAXParseEntity(input_sax input_filename)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [parser.c:12321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L12321) · [parser.h:1516](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1516)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_081fb6d8c61f1944).

- [`document\xml\xmlSetExternalEntityLoader`](../../docs/core_catalog/bindings/document.lm2#L97369)

  External entities handling actually implemented in xmlIO.

  **Call shape [`xmlSetExternalEntityLoader`](../../docs/core_catalog/bindings/document.lm2#L97369):**

  ```lm2
  document\xml\libxml2\xmlSetExternalEntityLoader(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [parserInternals.c:2606](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parserInternals.c#L2606) · [parser.h:1670](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1670)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_2496e55456346fad).

- [`document\xml\xmlStringDecodeEntities`](../../docs/core_catalog/bindings/document.lm2#L103388)

  **Call shape [`xmlStringDecodeEntities`](../../docs/core_catalog/bindings/document.lm2#L103388):**

  ```lm2
  document\xml\libxml2\xmlStringDecodeEntities(input_ctxt input_str input_what input_end input_end2 input_end3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [parserInternals.h:490](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L490) · [parserInternals.h:493](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L493)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_963e1e2115358ba5).

- [`document\xml\xmlStringLenDecodeEntities`](../../docs/core_catalog/bindings/document.lm2#L103426)

  **Call shape [`xmlStringLenDecodeEntities`](../../docs/core_catalog/bindings/document.lm2#L103426):**

  ```lm2
  document\xml\libxml2\xmlStringLenDecodeEntities(input_ctxt input_str input_len input_what input_end input_end2 input_end3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [parserInternals.h:501](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L501)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_a1ff2af3a272d8f4).

- [`document\xml\xmlSubstituteEntitiesDefault`](../../docs/core_catalog/bindings/document.lm2#L97623)

  Set and return the previous value for default entity support.

  **Result:** the last value for 0 for no substitution, 1 for substitution.

  **Call shape [`xmlSubstituteEntitiesDefault`](../../docs/core_catalog/bindings/document.lm2#L97623):**

  ```lm2
  document\xml\libxml2\xmlSubstituteEntitiesDefault(input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [parserInternals.c:3704](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parserInternals.c#L3704) · [parser.h:1415](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1415)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_0000c583b0508da9).

- [`document\xml\xmlThrDefSubstituteEntitiesDefaultValue`](../../docs/core_catalog/bindings/document.lm2#L97589)

  Set per-thread default value.

  **Result:** the old value

  **Call shape [`xmlThrDefSubstituteEntitiesDefaultValue`](../../docs/core_catalog/bindings/document.lm2#L97589):**

  ```lm2
  document\xml\libxml2\xmlThrDefSubstituteEntitiesDefaultValue(input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [globals.c:1044](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/globals.c#L1044) · [parser.h:1429](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1429)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_2f7145269d39e963).

### XInclude and links

| Arguments | Meaning and use |
| --- | --- |
| `ctxt`, `doc`, `node` | A processing context, reader/writer or the document/node acted on. The context retains settings and state between calls. |
| `doc`, `flags`, `tree`, `data`, `handler`, `node`, `func`, `loader` | The document/subtree for XInclude, processing flags and a loader with user data. Loader returns input for an external document. |

- [`document\xml\xlinkGetDefaultDetect`](../../docs/core_catalog/bindings/document.lm2#L106385)

  The default detection routine, can be overridden, they call the default detection callbacks.

  **Result:** the current function or NULL;

  **Call shape [`xlinkGetDefaultDetect`](../../docs/core_catalog/bindings/document.lm2#L106385):**

  ```lm2
  document\xml\libxml2\xlinkGetDefaultDetect()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [xlink.c:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xlink.c#L61) · [xlink.h:161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xlink.h#L161)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_2276a243e749ca88).

- [`document\xml\xlinkGetDefaultHandler`](../../docs/core_catalog/bindings/document.lm2#L106375)

  Routines to set/get the default handlers.

  **Result:** the current xlinkHandler value.

  **Call shape [`xlinkGetDefaultHandler`](../../docs/core_catalog/bindings/document.lm2#L106375):**

  ```lm2
  document\xml\libxml2\xlinkGetDefaultHandler()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [xlink.c:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xlink.c#L36) · [xlink.h:173](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xlink.h#L173)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_f13928b393602cf7).

- [`document\xml\xlinkIsLink`](../../docs/core_catalog/bindings/document.lm2#L101489)

  Link detection module itself.

  **Result:** the xlinkType of the node (XLINK_TYPE_NONE if there is no
  link detected.

  **Call shape [`xlinkIsLink`](../../docs/core_catalog/bindings/document.lm2#L101489):**

  ```lm2
  document\xml\libxml2\xlinkIsLink(input_doc input_node)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [xlink.c:92](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xlink.c#L92) · [xlink.h:183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xlink.h#L183)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_6fb82afcdc6cd20c).

- [`document\xml\xlinkSetDefaultDetect`](../../docs/core_catalog/bindings/document.lm2#L97272)

  Set the default xlink detection routine

  **Call shape [`xlinkSetDefaultDetect`](../../docs/core_catalog/bindings/document.lm2#L97272):**

  ```lm2
  document\xml\libxml2\xlinkSetDefaultDetect(input_func)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [xlink.c:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xlink.c#L73) · [xlink.h:171](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xlink.h#L171)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_474f7490d29d38f2).

- [`document\xml\xlinkSetDefaultHandler`](../../docs/core_catalog/bindings/document.lm2#L106852)

  Set the default xlink handlers

  **Call shape [`xlinkSetDefaultHandler`](../../docs/core_catalog/bindings/document.lm2#L106852):**

  ```lm2
  document\xml\libxml2\xlinkSetDefaultHandler(input_handler)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [xlink.c:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xlink.c#L49) · [xlink.h:181](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xlink.h#L181)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_36d9fc72e660c58d).

- [`document\xml\xmlEncodeSpecialChars`](../../docs/core_catalog/bindings/document.lm2#L98739)

  **Call shape [`xmlEncodeSpecialChars`](../../docs/core_catalog/bindings/document.lm2#L98739):**

  ```lm2
  document\xml\libxml2\xmlEncodeSpecialChars(input_doc input_input)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [entities.h:141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/entities.h#L141)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_33d3379b2bfc2fb2).

- [`document\xml\xmlXIncludeFreeContext`](../../docs/core_catalog/bindings/document.lm2#L109085)

  Free an XInclude context

  **Call shape [`xmlXIncludeFreeContext`](../../docs/core_catalog/bindings/document.lm2#L109085):**

  ```lm2
  document\xml\libxml2\xmlXIncludeFreeContext(input_ctxt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [xinclude.c:275](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xinclude.c#L275) · [xinclude.h:112](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xinclude.h#L112)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_7afb7be9afdb3b06).

- [`document\xml\xmlXIncludeGetLastError`](../../docs/core_catalog/bindings/document.lm2#L109076)

  **Result:** the last error code.

  **Call shape [`xmlXIncludeGetLastError`](../../docs/core_catalog/bindings/document.lm2#L109076):**

  ```lm2
  document\xml\libxml2\xmlXIncludeGetLastError(input_ctxt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [xinclude.c:1971](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xinclude.c#L1971) · [xinclude.h:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xinclude.h#L110)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_64ba0307348ee735).

- [`document\xml\xmlXIncludeNewContext`](../../docs/core_catalog/bindings/document.lm2#L107179)

  contextual processing

  **Result:** the new set

  **Call shape [`xmlXIncludeNewContext`](../../docs/core_catalog/bindings/document.lm2#L107179):**

  ```lm2
  document\xml\libxml2\xmlXIncludeNewContext(input_doc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [xinclude.c:251](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xinclude.c#L251) · [xinclude.h:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xinclude.h#L93)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_b1f76d10f91fca44).

- [`document\xml\xmlXIncludeProcess`](../../docs/core_catalog/bindings/document.lm2#L107146)

  standalone processing

  **Result:** 0 if no substitution were done, -1 if some processing failed
  or the number of substitutions done.

  **Call shape [`xmlXIncludeProcess`](../../docs/core_catalog/bindings/document.lm2#L107146):**

  ```lm2
  document\xml\libxml2\xmlXIncludeProcess(input_doc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [xinclude.c:2118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xinclude.c#L2118) · [xinclude.h:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xinclude.h#L72)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_fe3a5f8bf493eb1d).

- [`document\xml\xmlXIncludeProcessFlags`](../../docs/core_catalog/bindings/document.lm2#L101355)

  Implement the XInclude substitution on the XML document `doc`

  **Result:** 0 if no substitution were done, -1 if some processing failed
  or the number of substitutions done.

  **Call shape [`xmlXIncludeProcessFlags`](../../docs/core_catalog/bindings/document.lm2#L101355):**

  ```lm2
  document\xml\libxml2\xmlXIncludeProcessFlags(input_doc input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [xinclude.c:2105](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xinclude.c#L2105) · [xinclude.h:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xinclude.h#L78)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_54f835528add937a).

- [`document\xml\xmlXIncludeProcessFlagsData`](../../docs/core_catalog/bindings/document.lm2#L101422)

  Implement the XInclude substitution on the XML document `doc`

  **Result:** 0 if no substitution were done, -1 if some processing failed
  or the number of substitutions done.

  **Call shape [`xmlXIncludeProcessFlagsData`](../../docs/core_catalog/bindings/document.lm2#L101422):**

  ```lm2
  document\xml\libxml2\xmlXIncludeProcessFlagsData(input_doc input_flags input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [xinclude.c:2083](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xinclude.c#L2083) · [xinclude.h:81](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xinclude.h#L81)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_804314a11c15a16a).

- [`document\xml\xmlXIncludeProcessNode`](../../docs/core_catalog/bindings/document.lm2#L106172)

  Implement the XInclude substitution for the given subtree reusing the information and data coming from the given context.

  **Result:** 0 if no substitution were done, -1 if some processing failed
  or the number of substitutions done.

  **Call shape [`xmlXIncludeProcessNode`](../../docs/core_catalog/bindings/document.lm2#L106172):**

  ```lm2
  document\xml\libxml2\xmlXIncludeProcessNode(input_ctxt input_tree)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [xinclude.c:2170](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xinclude.c#L2170) · [xinclude.h:114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xinclude.h#L114)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_0ca24df80b2efd99).

- [`document\xml\xmlXIncludeProcessTree`](../../docs/core_catalog/bindings/document.lm2#L107663)

  Implement the XInclude substitution for the given subtree

  **Result:** 0 if no substitution were done, -1 if some processing failed
  or the number of substitutions done.

  **Call shape [`xmlXIncludeProcessTree`](../../docs/core_catalog/bindings/document.lm2#L107663):**

  ```lm2
  document\xml\libxml2\xmlXIncludeProcessTree(input_tree)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [xinclude.c:2158](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xinclude.c#L2158) · [xinclude.h:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xinclude.h#L89)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_09be2b1e7c486444).

- [`document\xml\xmlXIncludeProcessTreeFlags`](../../docs/core_catalog/bindings/document.lm2#L102791)

  Implement the XInclude substitution for the given subtree

  **Result:** 0 if no substitution were done, -1 if some processing failed
  or the number of substitutions done.

  **Call shape [`xmlXIncludeProcessTreeFlags`](../../docs/core_catalog/bindings/document.lm2#L102791):**

  ```lm2
  document\xml\libxml2\xmlXIncludeProcessTreeFlags(input_tree input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [xinclude.c:2130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xinclude.c#L2130) · [xinclude.h:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xinclude.h#L91)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_bb00ba9e08a6f1dd).

- [`document\xml\xmlXIncludeProcessTreeFlagsData`](../../docs/core_catalog/bindings/document.lm2#L102808)

  Implement the XInclude substitution on the XML node `tree`

  **Result:** 0 if no substitution were done, -1 if some processing failed
  or the number of substitutions done.

  **Call shape [`xmlXIncludeProcessTreeFlagsData`](../../docs/core_catalog/bindings/document.lm2#L102808):**

  ```lm2
  document\xml\libxml2\xmlXIncludeProcessTreeFlagsData(input_tree input_flags input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [xinclude.c:2050](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xinclude.c#L2050) · [xinclude.h:85](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xinclude.h#L85)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_3cde7367f71fb5ab).

- [`document\xml\xmlXIncludeSetErrorHandler`](../../docs/core_catalog/bindings/document.lm2#L106143)

  Register a callback function that will be called on errors and warnings. If handler is NULL, the error handler will be deactivated.

  **Call shape [`xmlXIncludeSetErrorHandler`](../../docs/core_catalog/bindings/document.lm2#L106143):**

  ```lm2
  document\xml\libxml2\xmlXIncludeSetErrorHandler(input_ctxt input_handler input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [xinclude.c:1984](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xinclude.c#L1984) · [xinclude.h:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xinclude.h#L102)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_25211cfa64b2d51d).

- [`document\xml\xmlXIncludeSetFlags`](../../docs/core_catalog/bindings/document.lm2#L106157)

  Set the flags used for further processing of XML resources.

  **Result:** 0 in case of success and -1 in case of error.

  **Call shape [`xmlXIncludeSetFlags`](../../docs/core_catalog/bindings/document.lm2#L106157):**

  ```lm2
  document\xml\libxml2\xmlXIncludeSetFlags(input_ctxt input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [xinclude.c:2020](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xinclude.c#L2020) · [xinclude.h:99](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xinclude.h#L99)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_ad6a8e4b00b6af49).

- [`document\xml\xmlXIncludeSetResourceLoader`](../../docs/core_catalog/bindings/document.lm2#L106128)

  Register a callback function that will be called to load included documents.

  **Call shape [`xmlXIncludeSetResourceLoader`](../../docs/core_catalog/bindings/document.lm2#L106128):**

  ```lm2
  document\xml\libxml2\xmlXIncludeSetResourceLoader(input_ctxt input_loader input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [xinclude.c:2002](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xinclude.c#L2002) · [xinclude.h:106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xinclude.h#L106)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_90b0d45d45b785d7).

[All operator groups](../operators.en.md) · [XML documents](document-xml.en.md)
