# Catalogs and external resources

Catalogs and external resources — the libxml2 library.

[All operator groups](../operators.en.md) · [XML documents](document-xml.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\xml`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| libxml2 | [Help](../../docs/core_catalog/bindings/scientific_formats_libxml2.help.lm2) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L107393) | XML parsing, creation and editing, XPath queries and document validation. |

<a id="purpose-catalogs"></a>
## Catalogs and external resources

XML Catalog maps public or system identifiers to resources. Entities and XInclude obtain external documents through selected loaders and resolution rules.

### XML Catalog entries and resolution

| Arguments | Meaning and use |
| --- | --- |
| `ctxt` | A processing context, reader/writer or the document/node acted on. The context retains settings and state between calls. |
| `catal`, `pubID`, `sysID`, `catalogs`, `filename`, `URI`, `type`, `orig` | A catalog and mapping entry: original identifier and replacement URI. Prefer/allow controls selection and permitted catalog sources. |

- [`document\xml\xmlACatalogAdd`](../../docs/core_catalog/bindings/document.lm2#L111310)

  Add an entry in the catalog, it may overwrite existing but different entries.

  **Result:** 0 if successful, -1 otherwise

  **Call shape [`xmlACatalogAdd`](../../docs/core_catalog/bindings/document.lm2#L111310):**

  ```lm2
  document\xml\libxml2\xmlACatalogAdd(input_catal input_type input_orig input_replace)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [catalog.c:3071](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=en#line-3071)

  Source: [catalog.c:3058](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/catalog.c#L3058) · [catalog.h:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/catalog.h#L89)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_89339c5fffdbdea8).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlACatalogDump`](../../docs/core_catalog/bindings/document.lm2#L111223)

  Dump the given catalog to the given file.

  **Call shape [`xmlACatalogDump`](../../docs/core_catalog/bindings/document.lm2#L111223):**

  ```lm2
  document\xml\libxml2\xmlACatalogDump(input_catal input_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [catalog.c:3043](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=en#line-3043)

  Source: [catalog.c:3034](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/catalog.c#L3034) · [catalog.h:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/catalog.h#L117)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_a291925821a19bd7).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlACatalogRemove`](../../docs/core_catalog/bindings/document.lm2#L111276)

  Remove an entry from the catalog

  **Result:** the number of entries removed if successful, -1 otherwise

  **Call shape [`xmlACatalogRemove`](../../docs/core_catalog/bindings/document.lm2#L111276):**

  ```lm2
  document\xml\libxml2\xmlACatalogRemove(input_catal input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [catalog.c:3113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=en#line-3113)

  Source: [catalog.c:3103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/catalog.c#L3103) · [catalog.h:95](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/catalog.h#L95)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_d2186d97afb4a6ad).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlACatalogResolve`](../../docs/core_catalog/bindings/document.lm2#L111292)

  Do a complete resolution lookup of an External Identifier

  **Result:** the URI of the resource or NULL if not found, it must be freed
  by the caller.

  **Call shape [`xmlACatalogResolve`](../../docs/core_catalog/bindings/document.lm2#L111292):**

  ```lm2
  document\xml\libxml2\xmlACatalogResolve(input_catal input_pubID input_sysID)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [catalog.c:2957](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=en#line-2957)

  Source: [catalog.c:2945](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/catalog.c#L2945) · [catalog.h:99](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/catalog.h#L99)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_6093bc361447d843).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlACatalogResolvePublic`](../../docs/core_catalog/bindings/document.lm2#L111250)

  Try to lookup the catalog local reference associated to a public ID in that catalog

  **Result:** the local resource if found or NULL otherwise, the value returned
  must be freed by the caller.

  **Call shape [`xmlACatalogResolvePublic`](../../docs/core_catalog/bindings/document.lm2#L111250):**

  ```lm2
  document\xml\libxml2\xmlACatalogResolvePublic(input_catal input_pubID)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [catalog.c:2918](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=en#line-2918)

  Source: [catalog.c:2907](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/catalog.c#L2907) · [catalog.h:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/catalog.h#L108)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_9ce7ddaa55eb2fcf).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlACatalogResolveSystem`](../../docs/core_catalog/bindings/document.lm2#L111263)

  Try to lookup the catalog resource for a system ID

  **Result:** the resource if found or NULL otherwise, the value returned
  must be freed by the caller.

  **Call shape [`xmlACatalogResolveSystem`](../../docs/core_catalog/bindings/document.lm2#L111263):**

  ```lm2
  document\xml\libxml2\xmlACatalogResolveSystem(input_catal input_sysID)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [catalog.c:2880](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=en#line-2880)

  Source: [catalog.c:2869](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/catalog.c#L2869) · [catalog.h:104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/catalog.h#L104)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_b22186e1071b20e7).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlACatalogResolveURI`](../../docs/core_catalog/bindings/document.lm2#L111237)

  Do a complete resolution lookup of an URI

  **Result:** the URI of the resource or NULL if not found, it must be freed
  by the caller.

  **Call shape [`xmlACatalogResolveURI`](../../docs/core_catalog/bindings/document.lm2#L111237):**

  ```lm2
  document\xml\libxml2\xmlACatalogResolveURI(input_catal input_URI)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [catalog.c:3006](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=en#line-3006)

  Source: [catalog.c:2995](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/catalog.c#L2995) · [catalog.h:112](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/catalog.h#L112)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_ffaa5a3de6188426).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Uniform Resource Identifier](https://en.wikipedia.org/wiki/Uniform_Resource_Identifier) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCatalogAdd`](../../docs/core_catalog/bindings/document.lm2#L117974)

  Add an entry in the catalog, it may overwrite existing but different entries. If called before any other catalog routine, allows to override the default shared catalog put in place by #xmlInitializeCatalog;

  **Result:** 0 if successful, -1 otherwise

  **Call shape [`xmlCatalogAdd`](../../docs/core_catalog/bindings/document.lm2#L117974):**

  ```lm2
  document\xml\libxml2\xmlCatalogAdd(input_type input_orig input_replace)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [catalog.c:3503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=en#line-3503)

  Source: [catalog.c:3491](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/catalog.c#L3491) · [catalog.h:154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/catalog.h#L154)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_3ee7074fe1f03c41).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCatalogAddLocal`](../../docs/core_catalog/bindings/document.lm2#L109436)

  Add the new entry to the catalog list

  **Result:** the updated list

  **Call shape [`xmlCatalogAddLocal`](../../docs/core_catalog/bindings/document.lm2#L109436):**

  ```lm2
  document\xml\libxml2\xmlCatalogAddLocal(input_catalogs input_URL)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [catalog.c:3706](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=en#line-3706)

  Source: [catalog.c:3698](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/catalog.c#L3698) · [catalog.h:175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/catalog.h#L175)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_0751473ea7883196).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCatalogCleanup`](../../docs/core_catalog/bindings/document.lm2#L117238)

  Free up all the memory associated with catalogs

  **Call shape [`xmlCatalogCleanup`](../../docs/core_catalog/bindings/document.lm2#L117238):**

  ```lm2
  document\xml\libxml2\xmlCatalogCleanup()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [catalog.c:3361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=en#line-3361)

  Source: [catalog.c:3357](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/catalog.c#L3357) · [catalog.h:137](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/catalog.h#L137)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_ff09a2c23b6b00d8).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCatalogConvert`](../../docs/core_catalog/bindings/document.lm2#L116948)

  Convert all the SGML catalog entries as XML ones

  **Result:** the number of entries converted if successful, -1 otherwise

  **Call shape [`xmlCatalogConvert`](../../docs/core_catalog/bindings/document.lm2#L116948):**

  ```lm2
  document\xml\libxml2\xmlCatalogConvert()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [catalog.c:3557](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=en#line-3557)

  Source: [catalog.c:3551](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/catalog.c#L3551) · [catalog.h:165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/catalog.h#L165)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_e6ec5a301f6defcf).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCatalogDump`](../../docs/core_catalog/bindings/document.lm2#L117526)

  Dump all the global catalog content to the given file.

  **Call shape [`xmlCatalogDump`](../../docs/core_catalog/bindings/document.lm2#L117526):**

  ```lm2
  document\xml\libxml2\xmlCatalogDump(input_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [catalog.c:3466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=en#line-3466)

  Source: [catalog.c:3460](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/catalog.c#L3460) · [catalog.h:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/catalog.h#L140)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_2fb9dcf17c60ded8).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCatalogDumpDoc`](../../docs/core_catalog/bindings/document.lm2#L117318)

  Dump all the global catalog content as a xmlDoc This function is just for testing/debugging purposes

  **Result:** The catalog as xmlDoc or NULL if failed, it must be freed by the caller.

  **Call shape [`xmlCatalogDumpDoc`](../../docs/core_catalog/bindings/document.lm2#L117318):**

  ```lm2
  document\xml\libxml2\xmlCatalogDumpDoc()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [catalog.c:3483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=en#line-3483)

  Source: [catalog.c:3476](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/catalog.c#L3476) · [catalog.h:142](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/catalog.h#L142)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_446a23928b7a74e5).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCatalogFreeLocal`](../../docs/core_catalog/bindings/document.lm2#L117338)

  Strictly minimal interfaces for per-document catalogs used by the parser.

  **Call shape [`xmlCatalogFreeLocal`](../../docs/core_catalog/bindings/document.lm2#L117338):**

  ```lm2
  document\xml\libxml2\xmlCatalogFreeLocal(input_catalogs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [catalog.c:3689](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=en#line-3689)

  Source: [catalog.c:3683](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/catalog.c#L3683) · [catalog.h:168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/catalog.h#L168)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_6d27a69df2917383).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCatalogGetDefaults`](../../docs/core_catalog/bindings/document.lm2#L117308)

  Used to get the user preference w.r.t. to what catalogs should be accepted

  **Result:** the current xmlCatalogAllow value

  **Call shape [`xmlCatalogGetDefaults`](../../docs/core_catalog/bindings/document.lm2#L117308):**

  ```lm2
  document\xml\libxml2\xmlCatalogGetDefaults()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [catalog.c:3586](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=en#line-3586)

  Source: [catalog.c:3576](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/catalog.c#L3576) · [catalog.h:195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/catalog.h#L195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_b2e2321241bf0809).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCatalogGetPublic`](../../docs/core_catalog/bindings/document.lm2#L117801)

  Try to lookup the catalog reference associated to a public ID

  **Result:** the resource if found or NULL otherwise.

  **Call shape [`xmlCatalogGetPublic`](../../docs/core_catalog/bindings/document.lm2#L117801):**

  ```lm2
  document\xml\libxml2\xmlCatalogGetPublic(input_pubID)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [catalog.c:3863](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=en#line-3863)

  Source: [catalog.c:3854](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/catalog.c#L3854) · [catalog.h:204](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/catalog.h#L204)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_5984e74a3143a625).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCatalogGetSystem`](../../docs/core_catalog/bindings/document.lm2#L117934)

  DEPRECATED interfaces

  **Result:** the resource if found or NULL otherwise.

  **Call shape [`xmlCatalogGetSystem`](../../docs/core_catalog/bindings/document.lm2#L117934):**

  ```lm2
  document\xml\libxml2\xmlCatalogGetSystem(input_sysID)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [catalog.c:3818](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=en#line-3818)

  Source: [catalog.c:3809](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/catalog.c#L3809) · [catalog.h:198](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/catalog.h#L198)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_9b5903ca30ba19ea).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCatalogIsEmpty`](../../docs/core_catalog/bindings/document.lm2#L118374)

  Check is a catalog is empty

  **Result:** 1 if the catalog is empty, 0 if not, amd -1 in case of error.

  **Call shape [`xmlCatalogIsEmpty`](../../docs/core_catalog/bindings/document.lm2#L118374):**

  ```lm2
  document\xml\libxml2\xmlCatalogIsEmpty(input_catal)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [catalog.c:3170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=en#line-3170)

  Source: [catalog.c:3161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/catalog.c#L3161) · [catalog.h:125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/catalog.h#L125)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_7ae570e58ffe3839).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCatalogLocalResolve`](../../docs/core_catalog/bindings/document.lm2#L109586)

  Do a complete resolution lookup of an External Identifier using a document's private catalog list

  **Result:** the URI of the resource or NULL if not found, it must be freed
  by the caller.

  **Call shape [`xmlCatalogLocalResolve`](../../docs/core_catalog/bindings/document.lm2#L109586):**

  ```lm2
  document\xml\libxml2\xmlCatalogLocalResolve(input_catalogs input_pubID input_sysID)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [catalog.c:3744](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=en#line-3744)

  Source: [catalog.c:3733](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/catalog.c#L3733) · [catalog.h:178](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/catalog.h#L178)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_e91805d5395923f4).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCatalogLocalResolveURI`](../../docs/core_catalog/bindings/document.lm2#L109423)

  Do a complete resolution lookup of an URI using a document's private catalog list

  **Result:** the URI of the resource or NULL if not found, it must be freed
  by the caller.

  **Call shape [`xmlCatalogLocalResolveURI`](../../docs/core_catalog/bindings/document.lm2#L109423):**

  ```lm2
  document\xml\libxml2\xmlCatalogLocalResolveURI(input_catalogs input_URI)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [catalog.c:3784](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=en#line-3784)

  Source: [catalog.c:3774](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/catalog.c#L3774) · [catalog.h:182](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/catalog.h#L182)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_165c3fdaf22992d1).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Uniform Resource Identifier](https://en.wikipedia.org/wiki/Uniform_Resource_Identifier) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCatalogRemove`](../../docs/core_catalog/bindings/document.lm2#L118029)

  Remove an entry from the catalog

  **Result:** the number of entries removed if successful, -1 otherwise

  **Call shape [`xmlCatalogRemove`](../../docs/core_catalog/bindings/document.lm2#L118029):**

  ```lm2
  document\xml\libxml2\xmlCatalogRemove(input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [catalog.c:3538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=en#line-3538)

  Source: [catalog.c:3531](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/catalog.c#L3531) · [catalog.h:158](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/catalog.h#L158)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_1d399b087a8b1892).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCatalogResolve`](../../docs/core_catalog/bindings/document.lm2#L117790)

  Do a complete resolution lookup of an External Identifier

  **Result:** the URI of the resource or NULL if not found, it must be freed
  by the caller.

  **Call shape [`xmlCatalogResolve`](../../docs/core_catalog/bindings/document.lm2#L117790):**

  ```lm2
  document\xml\libxml2\xmlCatalogResolve(input_pubID input_sysID)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [catalog.c:3431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=en#line-3431)

  Source: [catalog.c:3422](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/catalog.c#L3422) · [catalog.h:145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/catalog.h#L145)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_8dd20d3e65733f2d).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCatalogResolvePublic`](../../docs/core_catalog/bindings/document.lm2#L117812)

  Try to lookup the catalog reference associated to a public ID

  **Result:** the resource if found or NULL otherwise, the value returned
  must be freed by the caller.

  **Call shape [`xmlCatalogResolvePublic`](../../docs/core_catalog/bindings/document.lm2#L117812):**

  ```lm2
  document\xml\libxml2\xmlCatalogResolvePublic(input_pubID)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [catalog.c:3412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=en#line-3412)

  Source: [catalog.c:3404](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/catalog.c#L3404) · [catalog.h:150](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/catalog.h#L150)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_04695c0c4711e518).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCatalogResolveSystem`](../../docs/core_catalog/bindings/document.lm2#L117945)

  Try to lookup the catalog resource for a system ID

  **Result:** the resource if found or NULL otherwise, the value returned
  must be freed by the caller.

  **Call shape [`xmlCatalogResolveSystem`](../../docs/core_catalog/bindings/document.lm2#L117945):**

  ```lm2
  document\xml\libxml2\xmlCatalogResolveSystem(input_sysID)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [catalog.c:3394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=en#line-3394)

  Source: [catalog.c:3386](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/catalog.c#L3386) · [catalog.h:148](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/catalog.h#L148)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_938a52faaa1a5527).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCatalogResolveURI`](../../docs/core_catalog/bindings/document.lm2#L117608)

  Do a complete resolution lookup of an URI

  **Result:** the URI of the resource or NULL if not found, it must be freed
  by the caller.

  **Call shape [`xmlCatalogResolveURI`](../../docs/core_catalog/bindings/document.lm2#L117608):**

  ```lm2
  document\xml\libxml2\xmlCatalogResolveURI(input_URI)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [catalog.c:3449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=en#line-3449)

  Source: [catalog.c:3441](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/catalog.c#L3441) · [catalog.h:152](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/catalog.h#L152)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_e61c7ccbb16b9419).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Uniform Resource Identifier](https://en.wikipedia.org/wiki/Uniform_Resource_Identifier) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCatalogSetDebug`](../../docs/core_catalog/bindings/document.lm2#L108177)

  Preference settings.

  **Result:** the previous value of the catalog debugging level

  **Call shape [`xmlCatalogSetDebug`](../../docs/core_catalog/bindings/document.lm2#L108177):**

  ```lm2
  document\xml\libxml2\xmlCatalogSetDebug(input_level)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [catalog.c:3667](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=en#line-3667)

  Source: [catalog.c:3659](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/catalog.c#L3659) · [catalog.h:184](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/catalog.h#L184)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_fafced785fc0b10a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCatalogSetDefaultPrefer`](../../docs/core_catalog/bindings/document.lm2#L120746)

  Allows to set the preference between public and system for deletion in XML Catalog resolution. C.f. section 4.1.1 of the spec Values accepted are XML_CATA_PREFER_PUBLIC or XML_CATA_PREFER_SYSTEM

  **Result:** the previous value of the default preference for delegation

  **Call shape [`xmlCatalogSetDefaultPrefer`](../../docs/core_catalog/bindings/document.lm2#L120746):**

  ```lm2
  document\xml\libxml2\xmlCatalogSetDefaultPrefer(input_prefer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [catalog.c:3635](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=en#line-3635)

  Source: [catalog.c:3624](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/catalog.c#L3624) · [catalog.h:191](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/catalog.h#L191)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_8f1fe395804babca).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCatalogSetDefaults`](../../docs/core_catalog/bindings/document.lm2#L120723)

  Used to set the user preference w.r.t. to what catalogs should be accepted

  **Call shape [`xmlCatalogSetDefaults`](../../docs/core_catalog/bindings/document.lm2#L120723):**

  ```lm2
  document\xml\libxml2\xmlCatalogSetDefaults(input_allow)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [catalog.c:3600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=en#line-3600)

  Source: [catalog.c:3590](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/catalog.c#L3590) · [catalog.h:193](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/catalog.h#L193)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_9f245c9379398ff8).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlConvertSGMLCatalog`](../../docs/core_catalog/bindings/document.lm2#L118381)

  Convert all the SGML catalog entries as XML ones

  **Result:** the number of entries converted if successful, -1 otherwise

  **Call shape [`xmlConvertSGMLCatalog`](../../docs/core_catalog/bindings/document.lm2#L118381):**

  ```lm2
  document\xml\libxml2\xmlConvertSGMLCatalog(input_catal)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [catalog.c:849](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=en#line-849)

  Source: [catalog.c:840](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/catalog.c#L840) · [catalog.h:85](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/catalog.h#L85)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_fbd45aa7d8e4695e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCtxtGetCatalogs`](../../docs/core_catalog/bindings/document.lm2#L119373)

  **Result:** the local catalogs.

  **Call shape [`xmlCtxtGetCatalogs`](../../docs/core_catalog/bindings/document.lm2#L119373):**

  ```lm2
  document\xml\libxml2\xmlCtxtGetCatalogs(input_ctxt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [parserInternals.c:3107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=en#line-3107)

  Source: [parserInternals.c:3100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parserInternals.c#L3100) · [parser.h:1912](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1912)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_5920d2834aa6f6f4).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCtxtSetCatalogs`](../../docs/core_catalog/bindings/document.lm2#L113887)

  Set the local catalogs.

  **Call shape [`xmlCtxtSetCatalogs`](../../docs/core_catalog/bindings/document.lm2#L113887):**

  ```lm2
  document\xml\libxml2\xmlCtxtSetCatalogs(input_ctxt input_catalogs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [parserInternals.c:3123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=en#line-3123)

  Source: [parserInternals.c:3114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parserInternals.c#L3114) · [parser.h:1914](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1914)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_1affcae3b4b1add4).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlFreeCatalog`](../../docs/core_catalog/bindings/document.lm2#L118391)

  Free the memory allocated to a Catalog

  **Call shape [`xmlFreeCatalog`](../../docs/core_catalog/bindings/document.lm2#L118391):**

  ```lm2
  document\xml\libxml2\xmlFreeCatalog(input_catal)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [catalog.c:486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=en#line-486)

  Source: [catalog.c:478](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/catalog.c#L478) · [catalog.h:122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/catalog.h#L122)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_5fde0302a428e77f).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlInitializeCatalog`](../../docs/core_catalog/bindings/document.lm2#L117268)

  Global operations.

  **Call shape [`xmlInitializeCatalog`](../../docs/core_catalog/bindings/document.lm2#L117268):**

  ```lm2
  document\xml\libxml2\xmlInitializeCatalog()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [catalog.c:3221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=en#line-3221)

  Source: [catalog.c:3217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/catalog.c#L3217) · [catalog.h:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/catalog.h#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_004e3a0f8c120c85).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlLoadACatalog`](../../docs/core_catalog/bindings/document.lm2#L107900)

  Load the catalog and build the associated data structures. This can be either an XML Catalog or an SGML Catalog It will recurse in SGML CATALOG entries. On the other hand XML Catalogs are not handled recursively.

  **Result:** the catalog parsed or NULL in case of error

  **Call shape [`xmlLoadACatalog`](../../docs/core_catalog/bindings/document.lm2#L107900):**

  ```lm2
  document\xml\libxml2\xmlLoadACatalog(input_filename)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [catalog.c:2768](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=en#line-2768)

  Source: [catalog.c:2756](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/catalog.c#L2756) · [catalog.h:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/catalog.h#L78)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_ad1d31b887bd4559).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlLoadCatalog`](../../docs/core_catalog/bindings/document.lm2#L107873)

  Load the catalog and makes its definitions effective for the default external entity loader. It will recurse in SGML CATALOG entries. this function is not thread safe, catalog initialization should preferably be done once at startup

  **Result:** 0 in case of success -1 in case of error

  **Call shape [`xmlLoadCatalog`](../../docs/core_catalog/bindings/document.lm2#L107873):**

  ```lm2
  document\xml\libxml2\xmlLoadCatalog(input_filename)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [catalog.c:3284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=en#line-3284)

  Source: [catalog.c:3274](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/catalog.c#L3274) · [catalog.h:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/catalog.h#L133)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_79949bad6fcf4061).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlLoadCatalogs`](../../docs/core_catalog/bindings/document.lm2#L108026)

  Load the catalogs and makes their definitions effective for the default external entity loader. this function is not thread safe, catalog initialization should preferably be done once at startup

  **Call shape [`xmlLoadCatalogs`](../../docs/core_catalog/bindings/document.lm2#L108026):**

  ```lm2
  document\xml\libxml2\xmlLoadCatalogs(input_paths)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [catalog.c:3320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=en#line-3320)

  Source: [catalog.c:3311](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/catalog.c#L3311) · [catalog.h:135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/catalog.h#L135)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_70a71a2cd5a64975).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlLoadSGMLSuperCatalog`](../../docs/core_catalog/bindings/document.lm2#L107908)

  Load an SGML super catalog. It won't expand CATALOG or DELEGATE references. This is only needed for manipulating SGML Super Catalogs like adding and removing CATALOG or DELEGATE entries.

  **Result:** the catalog parsed or NULL in case of error

  **Call shape [`xmlLoadSGMLSuperCatalog`](../../docs/core_catalog/bindings/document.lm2#L107908):**

  ```lm2
  document\xml\libxml2\xmlLoadSGMLSuperCatalog(input_filename)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [catalog.c:2730](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=en#line-2730)

  Source: [catalog.c:2719](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/catalog.c#L2719) · [catalog.h:82](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/catalog.h#L82)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_a1d8f948e88831d2).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNewCatalog`](../../docs/core_catalog/bindings/document.lm2#L108198)

  Operations on a given catalog.

  **Result:** the xmlCatalog or NULL in case of error

  **Call shape [`xmlNewCatalog`](../../docs/core_catalog/bindings/document.lm2#L108198):**

  ```lm2
  document\xml\libxml2\xmlNewCatalog(input_sgml)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [catalog.c:3141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=en#line-3141)

  Source: [catalog.c:3132](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/catalog.c#L3132) · [catalog.h:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/catalog.h#L70)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_097fa967d21168a9).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParseCatalogFile`](../../docs/core_catalog/bindings/document.lm2#L107919)

  parse an XML file and build a tree. It's like #xmlParseFile except it bypass all catalog lookups.

  **Result:** the resulting document tree or NULL in case of error

  **Call shape [`xmlParseCatalogFile`](../../docs/core_catalog/bindings/document.lm2#L107919):**

  ```lm2
  document\xml\libxml2\xmlParseCatalogFile(input_filename)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [catalog.c:944](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=en#line-944)

  Source: [catalog.c:933](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/catalog.c#L933) · [catalog.h:161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/catalog.h#L161)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_843544dfd8c6ed4f).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

### Entities and external declarations

| Arguments | Meaning and use |
| --- | --- |
| `ctxt`, `doc`, `ctx` | A processing context, reader/writer or the document/node acted on. The context retains settings and state between calls. |
| `name`, `publicId`, `systemId`, `URL`, `ID`, `content`, `type`, `entity` | An entity name, public/system identifier and contents or base URI for external-entity loading. |

- [`document\xml\xmlAddDocEntity`](../../docs/core_catalog/bindings/document.lm2#L111790)

  Add a new entity to the document's internal subset.

  **Result:** a pointer to the entity or NULL in case of error

  **Call shape [`xmlAddDocEntity`](../../docs/core_catalog/bindings/document.lm2#L111790):**

  ```lm2
  document\xml\libxml2\xmlAddDocEntity(input_doc input_name input_type input_publicId input_systemId input_content)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [entities.c:370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fentities.c&lang=en#line-370)

  Source: [entities.c:356](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/entities.c#L356) · [entities.h:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/entities.h#L113)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_fbde31efbc5d0b9a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlAddEntity`](../../docs/core_catalog/bindings/document.lm2#L111642)

  Register a new entity for this document.

  **Result:** an xmlParserErrors error code.

  **Call shape [`xmlAddEntity`](../../docs/core_catalog/bindings/document.lm2#L111642):**

  ```lm2
  document\xml\libxml2\xmlAddEntity(input_doc input_extSubset input_name input_type input_publicId input_systemId input_content input_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [entities.c:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fentities.c&lang=en#line-186)

  Source: [entities.c:170](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/entities.c#L170) · [entities.h:104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/entities.h#L104)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_c57a4a4765df68f0).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCopyEntitiesTable`](../../docs/core_catalog/bindings/document.lm2#L118627)

  Build a copy of an entity table.

  **Result:** the new xmlEntitiesTable or NULL in case of error.

  **Call shape [`xmlCopyEntitiesTable`](../../docs/core_catalog/bindings/document.lm2#L118627):**

  ```lm2
  document\xml\libxml2\xmlCopyEntitiesTable(input_table)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [entities.c:665](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fentities.c&lang=en#line-665)

  Source: [entities.c:656](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/entities.c#L656) · [entities.h:148](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/entities.h#L148)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_5e8043a2db11b06c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCreateEntitiesTable`](../../docs/core_catalog/bindings/document.lm2#L117139)

  Create and initialize an empty entities hash table.

  **Result:** the xmlEntitiesTable just created or NULL in case of error.

  **Call shape [`xmlCreateEntitiesTable`](../../docs/core_catalog/bindings/document.lm2#L117139):**

  ```lm2
  document\xml\libxml2\xmlCreateEntitiesTable()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [entities.c:564](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fentities.c&lang=en#line-564)

  Source: [entities.c:556](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/entities.c#L556) · [entities.h:145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/entities.h#L145)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_6c0e51e5b3092e85).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCreateEntityParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L117624)

  Create a parser context for an external entity Automatic support for ZLIB/Compress compressed document is provided by default if found at compile-time.

  **Result:** the new parser context or NULL

  **Call shape [`xmlCreateEntityParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L117624):**

  ```lm2
  document\xml\libxml2\xmlCreateEntityParserCtxt(input_URL input_ID input_base)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [parser.c:12408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-12408)

  Source: [parser.c:12395](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L12395) · [parserInternals.h:274](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L274)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_d44b45075a1ef2ea).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlDebugDumpEntities`](../../docs/core_catalog/bindings/document.lm2#L109251)

  Dumps debug information for all the entities in use by the document

  **Call shape [`xmlDebugDumpEntities`](../../docs/core_catalog/bindings/document.lm2#L109251):**

  ```lm2
  document\xml\libxml2\xmlDebugDumpEntities(input_output input_doc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [debugXML.c:1341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FdebugXML.c&lang=en#line-1341)

  Source: [debugXML.c:1334](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/debugXML.c#L1334) · [debugXML.h:64](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/debugXML.h#L64)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_eee96d4ac2a97c89).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlDumpEntitiesTable`](../../docs/core_catalog/bindings/document.lm2#L111126)

  This will dump the content of the entity table as an XML DTD definition.

  **Call shape [`xmlDumpEntitiesTable`](../../docs/core_catalog/bindings/document.lm2#L111126):**

  ```lm2
  document\xml\libxml2\xmlDumpEntitiesTable(input_buf input_table)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [entities.c:717](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fentities.c&lang=en#line-717)

  Source: [entities.c:707](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/entities.c#L707) · [entities.h:155](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/entities.h#L155)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_e11269afd4d8ddad).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlDumpEntityDecl`](../../docs/core_catalog/bindings/document.lm2#L111139)

  This will dump the content of the entity table as an XML DTD definition.

  **Call shape [`xmlDumpEntityDecl`](../../docs/core_catalog/bindings/document.lm2#L111139):**

  ```lm2
  document\xml\libxml2\xmlDumpEntityDecl(input_buf input_ent)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [entities.c:681](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fentities.c&lang=en#line-681)

  Source: [entities.c:671](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/entities.c#L671) · [entities.h:159](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/entities.h#L159)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_eb79e9f89fdcace0).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlEncodeEntitiesReentrant`](../../docs/core_catalog/bindings/document.lm2#L111695)

  Replace special characters with predefined entities or numeric character references.

  **Result:** a newly allocated string with substitutions.

  **Call shape [`xmlEncodeEntitiesReentrant`](../../docs/core_catalog/bindings/document.lm2#L111695):**

  ```lm2
  document\xml\libxml2\xmlEncodeEntitiesReentrant(input_doc input_input)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [entities.c:522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fentities.c&lang=en#line-522)

  Source: [entities.c:500](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/entities.c#L500) · [entities.h:138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/entities.h#L138)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_3af3562d1b1ee7e3).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlFreeEntitiesTable`](../../docs/core_catalog/bindings/document.lm2#L118616)

  Deallocate the memory used by an entities hash table.

  **Call shape [`xmlFreeEntitiesTable`](../../docs/core_catalog/bindings/document.lm2#L118616):**

  ```lm2
  document\xml\libxml2\xmlFreeEntitiesTable(input_table)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [entities.c:588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fentities.c&lang=en#line-588)

  Source: [entities.c:580](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/entities.c#L580) · [entities.h:151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/entities.h#L151)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_c92929dd081cade6).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlFreeEntity`](../../docs/core_catalog/bindings/document.lm2#L118637)

  Frees the entity.

  **Call shape [`xmlFreeEntity`](../../docs/core_catalog/bindings/document.lm2#L118637):**

  ```lm2
  document\xml\libxml2\xmlFreeEntity(input_entity)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [entities.c:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fentities.c&lang=en#line-84)

  Source: [entities.c:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/entities.c#L78) · [entities.h:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/entities.h#L102)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_d69dfdac84890da4).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlGetDocEntity`](../../docs/core_catalog/bindings/document.lm2#L110296)

  Look up a general entity in the internal and external subset of `doc`. Also checks for predefined entities.

  **Result:** a pointer to the entity or NULL if not found.

  **Call shape [`xmlGetDocEntity`](../../docs/core_catalog/bindings/document.lm2#L110296):**

  ```lm2
  document\xml\libxml2\xmlGetDocEntity(input_doc input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [entities.c:476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fentities.c&lang=en#line-476)

  Source: [entities.c:467](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/entities.c#L467) · [entities.h:129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/entities.h#L129)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_843d83d1883a3f67).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlGetExternalEntityLoader`](../../docs/core_catalog/bindings/document.lm2#L117328)

  Get the default external entity resolver function for the application

  **Result:** the #xmlExternalEntityLoader function pointer

  **Call shape [`xmlGetExternalEntityLoader`](../../docs/core_catalog/bindings/document.lm2#L117328):**

  ```lm2
  document\xml\libxml2\xmlGetExternalEntityLoader()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [parserInternals.c:2628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=en#line-2628)

  Source: [parserInternals.c:2620](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parserInternals.c#L2620) · [parser.h:1677](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1677)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_f9a83d01ca80b58a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlGetParameterEntity`](../../docs/core_catalog/bindings/document.lm2#L111730)

  Look up a paramater entity in the internal and external subset of `doc`.

  **Result:** a pointer to the entity or NULL if not found.

  **Call shape [`xmlGetParameterEntity`](../../docs/core_catalog/bindings/document.lm2#L111730):**

  ```lm2
  document\xml\libxml2\xmlGetParameterEntity(input_doc input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [entities.c:428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fentities.c&lang=en#line-428)

  Source: [entities.c:419](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/entities.c#L419) · [entities.h:135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/entities.h#L135)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_796c59e50a6db516).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlGetPredefinedEntity`](../../docs/core_catalog/bindings/document.lm2#L117732)

  Look up a predefined entity.

  **Result:** the entity, or NULL if not found.

  **Call shape [`xmlGetPredefinedEntity`](../../docs/core_catalog/bindings/document.lm2#L117732):**

  ```lm2
  document\xml\libxml2\xmlGetPredefinedEntity(input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [entities.c:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fentities.c&lang=en#line-306)

  Source: [entities.c:299](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/entities.c#L299) · [entities.h:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/entities.h#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_60f6e7f179fb840f).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlLoadExternalEntity`](../../docs/core_catalog/bindings/document.lm2#L108477)

  `URL` is a filename or URL. If if contains the substring "://", it is assumed to be a Legacy Extended IRI. Otherwise, it is treated as a filesystem path.

  **Result:** the xmlParserInput or NULL

  **Call shape [`xmlLoadExternalEntity`](../../docs/core_catalog/bindings/document.lm2#L108477):**

  ```lm2
  document\xml\libxml2\xmlLoadExternalEntity(input_URL input_ID input_ctxt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [parserInternals.c:2743](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=en#line-2743)

  Source: [parserInternals.c:2712](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parserInternals.c#L2712) · [parser.h:1679](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1679)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_55a646d247e9f701).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNewEntity`](../../docs/core_catalog/bindings/document.lm2#L111814)

  Create a new entity.

  **Result:** a pointer to the entity or NULL in case of error

  **Call shape [`xmlNewEntity`](../../docs/core_catalog/bindings/document.lm2#L111814):**

  ```lm2
  document\xml\libxml2\xmlNewEntity(input_doc input_name input_type input_publicId input_systemId input_content)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [entities.c:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fentities.c&lang=en#line-396)

  Source: [entities.c:379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/entities.c#L379) · [entities.h:95](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/entities.h#L95)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_b8288f2312938b35).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNewEntityInputStream`](../../docs/core_catalog/bindings/document.lm2#L114266)

  Create a new input stream based on an xmlEntity

  **Result:** the new input stream or NULL

  **Call shape [`xmlNewEntityInputStream`](../../docs/core_catalog/bindings/document.lm2#L114266):**

  ```lm2
  document\xml\libxml2\xmlNewEntityInputStream(input_ctxt input_entity)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [parserInternals.c:2224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=en#line-2224)

  Source: [parserInternals.c:2214](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parserInternals.c#L2214) · [parserInternals.h:302](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L302)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_25c2ec0b3d246763).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNoNetExternalEntityLoader`](../../docs/core_catalog/bindings/document.lm2#L108461)

  A specific entity loader disabling network accesses, though still allowing local catalog accesses for resolution.

  **Result:** a new allocated xmlParserInput, or NULL.

  **Call shape [`xmlNoNetExternalEntityLoader`](../../docs/core_catalog/bindings/document.lm2#L108461):**

  ```lm2
  document\xml\libxml2\xmlNoNetExternalEntityLoader(input_URL input_ID input_ctxt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [parserInternals.c:2582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=en#line-2582)

  Source: [parserInternals.c:2570](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parserInternals.c#L2570) · [xmlIO.h:327](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlIO.h#L327)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_3d8ca4d26d8c24f2).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParseCtxtExternalEntity`](../../docs/core_catalog/bindings/document.lm2#L114024)

  Parse an external general entity within an existing parsing context An external general parsed entity is well-formed if it matches the production labeled extParsedEnt.

  **Result:** 0 if the entity is well formed, -1 in case of args problem and
  the parser error code otherwise

  **Call shape [`xmlParseCtxtExternalEntity`](../../docs/core_catalog/bindings/document.lm2#L114024):**

  ```lm2
  document\xml\libxml2\xmlParseCtxtExternalEntity(input_ctx input_URL input_ID input_lst)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [parser.c:11920](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-11920)

  Source: [parser.c:11904](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L11904) · [parser.h:1584](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1584)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_7005b4344002d76f).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParseEntity`](../../docs/core_catalog/bindings/document.lm2#L107926)

  Parse an XML external entity out of context and build a tree.

  **Result:** the resulting document tree

  **Call shape [`xmlParseEntity`](../../docs/core_catalog/bindings/document.lm2#L107926):**

  ```lm2
  document\xml\libxml2\xmlParseEntity(input_filename)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [parser.c:12390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-12390)

  Source: [parser.c:12373](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L12373) · [parser.h:1520](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1520)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_2fa7c4468f174e5e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParseEntityDecl`](../../docs/core_catalog/bindings/document.lm2#L119246)

  Parse an entity declaration. Always consumes '<!'.

  **Call shape [`xmlParseEntityDecl`](../../docs/core_catalog/bindings/document.lm2#L119246):**

  ```lm2
  document\xml\libxml2\xmlParseEntityDecl(input_ctxt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [parser.c:5447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-5447)

  Source: [parser.c:5423](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L5423) · [parserInternals.h:377](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L377)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_6c2b4ead08016bf2).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParseEntityRef`](../../docs/core_catalog/bindings/document.lm2#L119482)

  **Result:** the xmlEntity if found, or NULL otherwise.

  **Call shape [`xmlParseEntityRef`](../../docs/core_catalog/bindings/document.lm2#L119482):**

  ```lm2
  document\xml\libxml2\xmlParseEntityRef(input_ctxt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [parser.c:7530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-7530)

  Source: [parser.c:7523](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L7523) · [parserInternals.h:425](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L425)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_fd9a566aff0f77f6).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParseEntityValue`](../../docs/core_catalog/bindings/document.lm2#L114131)

  Parse a value for ENTITY declarations

  **Result:** the EntityValue parsed with reference substituted or NULL

  **Call shape [`xmlParseEntityValue`](../../docs/core_catalog/bindings/document.lm2#L114131):**

  ```lm2
  document\xml\libxml2\xmlParseEntityValue(input_ctxt input_orig)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [parser.c:3647](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-3647)

  Source: [parser.c:3634](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L3634) · [parserInternals.h:343](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L343)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_25173f0af46ddca3).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParseExternalEntity`](../../docs/core_catalog/bindings/document.lm2#L112340)

  Parse an external general entity An external general parsed entity is well-formed if it matches the production labeled extParsedEnt.

  **Result:** 0 if the entity is well formed, -1 in case of args problem and
  the parser error code otherwise

  **Call shape [`xmlParseExternalEntity`](../../docs/core_catalog/bindings/document.lm2#L112340):**

  ```lm2
  document\xml\libxml2\xmlParseExternalEntity(input_doc input_sax input_user_data input_depth input_URL input_ID input_lst)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [parser.c:11973](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-11973)

  Source: [parser.c:11949](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L11949) · [parser.h:1575](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1575)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_2f385bdecab13f9a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSAX2EntityDecl`](../../docs/core_catalog/bindings/document.lm2#L109554)

  An entity definition has been parsed

  **Call shape [`xmlSAX2EntityDecl`](../../docs/core_catalog/bindings/document.lm2#L109554):**

  ```lm2
  document\xml\libxml2\xmlSAX2EntityDecl(input_ctx input_name input_type input_publicId input_systemId input_content)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SAX2.c:520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=en#line-520)

  Source: [SAX2.c:509](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/SAX2.c#L509) · [SAX2.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/SAX2.h#L66)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_8f41acc9cb9c62fc).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Simple API for XML](https://en.wikipedia.org/wiki/Simple_API_for_XML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSAX2GetEntity`](../../docs/core_catalog/bindings/document.lm2#L109460)

  Get an entity by name

  **Result:** the xmlEntity if found.

  **Call shape [`xmlSAX2GetEntity`](../../docs/core_catalog/bindings/document.lm2#L109460):**

  ```lm2
  document\xml\libxml2\xmlSAX2GetEntity(input_ctx input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SAX2.c:453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=en#line-453)

  Source: [SAX2.c:445](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/SAX2.c#L445) · [SAX2.h:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/SAX2.h#L55)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_57ec6985ef5a6228).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Simple API for XML](https://en.wikipedia.org/wiki/Simple_API_for_XML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSAX2GetParameterEntity`](../../docs/core_catalog/bindings/document.lm2#L109468)

  Get a parameter entity by name

  **Result:** the xmlEntity if found.

  **Call shape [`xmlSAX2GetParameterEntity`](../../docs/core_catalog/bindings/document.lm2#L109468):**

  ```lm2
  document\xml\libxml2\xmlSAX2GetParameterEntity(input_ctx input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SAX2.c:497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=en#line-497)

  Source: [SAX2.c:489](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/SAX2.c#L489) · [SAX2.h:58](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/SAX2.h#L58)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_1c9353fee3578c16).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Simple API for XML](https://en.wikipedia.org/wiki/Simple_API_for_XML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSAX2ResolveEntity`](../../docs/core_catalog/bindings/document.lm2#L109601)

  This is only used to load DTDs. The preferred way to install custom resolvers is #xmlCtxtSetResourceLoader.

  **Result:** a parser input.

  **Call shape [`xmlSAX2ResolveEntity`](../../docs/core_catalog/bindings/document.lm2#L109601):**

  ```lm2
  document\xml\libxml2\xmlSAX2ResolveEntity(input_ctx input_publicId input_systemId)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SAX2.c:394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=en#line-394)

  Source: [SAX2.c:384](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/SAX2.c#L384) · [SAX2.h:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/SAX2.h#L61)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_051e20c268cda768).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Simple API for XML](https://en.wikipedia.org/wiki/Simple_API_for_XML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSAX2UnparsedEntityDecl`](../../docs/core_catalog/bindings/document.lm2#L109729)

  What to do when an unparsed entity declaration is parsed

  **Call shape [`xmlSAX2UnparsedEntityDecl`](../../docs/core_catalog/bindings/document.lm2#L109729):**

  ```lm2
  document\xml\libxml2\xmlSAX2UnparsedEntityDecl(input_ctx input_name input_publicId input_systemId input_notationName)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SAX2.c:766](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=en#line-766)

  Source: [SAX2.c:756](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/SAX2.c#L756) · [SAX2.h:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/SAX2.h#L91)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_a1b34fa161afb3f9).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Simple API for XML](https://en.wikipedia.org/wiki/Simple_API_for_XML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSAXParseEntity`](../../docs/core_catalog/bindings/document.lm2#L114786)

  Parse an XML external entity out of context and build a tree. It use the given SAX function block to handle the parsing callback. If sax is NULL, fallback to the default DOM tree building routines.

  **Result:** the resulting document tree

  **Call shape [`xmlSAXParseEntity`](../../docs/core_catalog/bindings/document.lm2#L114786):**

  ```lm2
  document\xml\libxml2\xmlSAXParseEntity(input_sax input_filename)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [parser.c:12341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-12341)

  Source: [parser.c:12321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L12321) · [parser.h:1516](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1516)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_081fb6d8c61f1944).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Simple API for XML](https://en.wikipedia.org/wiki/Simple_API_for_XML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSetExternalEntityLoader`](../../docs/core_catalog/bindings/document.lm2#L121059)

  External entities handling actually implemented in xmlIO.

  **Call shape [`xmlSetExternalEntityLoader`](../../docs/core_catalog/bindings/document.lm2#L121059):**

  ```lm2
  document\xml\libxml2\xmlSetExternalEntityLoader(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [parserInternals.c:2616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=en#line-2616)

  Source: [parserInternals.c:2606](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parserInternals.c#L2606) · [parser.h:1670](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1670)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_2496e55456346fad).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlStringDecodeEntities`](../../docs/core_catalog/bindings/document.lm2#L113990)

  **Call shape [`xmlStringDecodeEntities`](../../docs/core_catalog/bindings/document.lm2#L113990):**

  ```lm2
  document\xml\libxml2\xmlStringDecodeEntities(input_ctxt input_str input_what input_end input_end2 input_end3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [parser.c:2823](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-2823)

  Source: [parserInternals.h:490](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L490) · [parserInternals.h:493](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L493)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_963e1e2115358ba5).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlStringLenDecodeEntities`](../../docs/core_catalog/bindings/document.lm2#L113970)

  **Call shape [`xmlStringLenDecodeEntities`](../../docs/core_catalog/bindings/document.lm2#L113970):**

  ```lm2
  document\xml\libxml2\xmlStringLenDecodeEntities(input_ctxt input_str input_len input_what input_end input_end2 input_end3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [parser.c:2797](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-2797)

  Source: [parserInternals.h:501](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L501)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_a1ff2af3a272d8f4).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSubstituteEntitiesDefault`](../../docs/core_catalog/bindings/document.lm2#L108308)

  Set and return the previous value for default entity support.

  **Result:** the last value for 0 for no substitution, 1 for substitution.

  **Call shape [`xmlSubstituteEntitiesDefault`](../../docs/core_catalog/bindings/document.lm2#L108308):**

  ```lm2
  document\xml\libxml2\xmlSubstituteEntitiesDefault(input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [parserInternals.c:3714](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=en#line-3714)

  Source: [parserInternals.c:3704](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parserInternals.c#L3704) · [parser.h:1415](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1415)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_0000c583b0508da9).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlThrDefSubstituteEntitiesDefaultValue`](../../docs/core_catalog/bindings/document.lm2#L108274)

  Set per-thread default value.

  **Result:** the old value

  **Call shape [`xmlThrDefSubstituteEntitiesDefaultValue`](../../docs/core_catalog/bindings/document.lm2#L108274):**

  ```lm2
  document\xml\libxml2\xmlThrDefSubstituteEntitiesDefaultValue(input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [globals.c:1052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fglobals.c&lang=en#line-1052)

  Source: [globals.c:1044](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/globals.c#L1044) · [parser.h:1429](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1429)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_2f7145269d39e963).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

### XInclude and links

| Arguments | Meaning and use |
| --- | --- |
| `ctxt`, `doc`, `node` | A processing context, reader/writer or the document/node acted on. The context retains settings and state between calls. |
| `doc`, `flags`, `tree`, `data`, `handler`, `node`, `func`, `loader` | The document/subtree for XInclude, processing flags and a loader with user data. Loader returns input for an external document. |

- [`document\xml\xlinkGetDefaultDetect`](../../docs/core_catalog/bindings/document.lm2#L117060)

  The default detection routine, can be overridden, they call the default detection callbacks.

  **Result:** the current function or NULL;

  **Call shape [`xlinkGetDefaultDetect`](../../docs/core_catalog/bindings/document.lm2#L117060):**

  ```lm2
  document\xml\libxml2\xlinkGetDefaultDetect()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [xlink.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxlink.c&lang=en#line-69)

  Source: [xlink.c:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xlink.c#L61) · [xlink.h:161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xlink.h#L161)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_2276a243e749ca88).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xlinkGetDefaultHandler`](../../docs/core_catalog/bindings/document.lm2#L117119)

  Routines to set/get the default handlers.

  **Result:** the current xlinkHandler value.

  **Call shape [`xlinkGetDefaultHandler`](../../docs/core_catalog/bindings/document.lm2#L117119):**

  ```lm2
  document\xml\libxml2\xlinkGetDefaultHandler()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [xlink.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxlink.c&lang=en#line-44)

  Source: [xlink.c:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xlink.c#L36) · [xlink.h:173](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xlink.h#L173)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_f13928b393602cf7).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xlinkIsLink`](../../docs/core_catalog/bindings/document.lm2#L112037)

  Link detection module itself.

  **Result:** the xlinkType of the node (XLINK_TYPE_NONE if there is no
  link detected.

  **Call shape [`xlinkIsLink`](../../docs/core_catalog/bindings/document.lm2#L112037):**

  ```lm2
  document\xml\libxml2\xlinkIsLink(input_doc input_node)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xlink.c:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxlink.c&lang=en#line-107)

  Source: [xlink.c:92](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xlink.c#L92) · [xlink.h:183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xlink.h#L183)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_6fb82afcdc6cd20c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xlinkSetDefaultDetect`](../../docs/core_catalog/bindings/document.lm2#L120572)

  Set the default xlink detection routine

  **Call shape [`xlinkSetDefaultDetect`](../../docs/core_catalog/bindings/document.lm2#L120572):**

  ```lm2
  document\xml\libxml2\xlinkSetDefaultDetect(input_func)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xlink.c:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxlink.c&lang=en#line-81)

  Source: [xlink.c:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xlink.c#L73) · [xlink.h:171](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xlink.h#L171)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_474f7490d29d38f2).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xlinkSetDefaultHandler`](../../docs/core_catalog/bindings/document.lm2#L118212)

  Set the default xlink handlers

  **Call shape [`xlinkSetDefaultHandler`](../../docs/core_catalog/bindings/document.lm2#L118212):**

  ```lm2
  document\xml\libxml2\xlinkSetDefaultHandler(input_handler)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xlink.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxlink.c&lang=en#line-57)

  Source: [xlink.c:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xlink.c#L49) · [xlink.h:181](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xlink.h#L181)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_36d9fc72e660c58d).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlEncodeSpecialChars`](../../docs/core_catalog/bindings/document.lm2#L110283)

  **Call shape [`xmlEncodeSpecialChars`](../../docs/core_catalog/bindings/document.lm2#L110283):**

  ```lm2
  document\xml\libxml2\xmlEncodeSpecialChars(input_doc input_input)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [entities.c:548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fentities.c&lang=en#line-548)

  Source: [entities.h:141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/entities.h#L141)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_33d3379b2bfc2fb2).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlXIncludeFreeContext`](../../docs/core_catalog/bindings/document.lm2#L120445)

  Free an XInclude context

  **Call shape [`xmlXIncludeFreeContext`](../../docs/core_catalog/bindings/document.lm2#L120445):**

  ```lm2
  document\xml\libxml2\xmlXIncludeFreeContext(input_ctxt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xinclude.c:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxinclude.c&lang=en#line-281)

  Source: [xinclude.c:275](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xinclude.c#L275) · [xinclude.h:112](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xinclude.h#L112)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_7afb7be9afdb3b06).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlXIncludeGetLastError`](../../docs/core_catalog/bindings/document.lm2#L120436)

  **Result:** the last error code.

  **Call shape [`xmlXIncludeGetLastError`](../../docs/core_catalog/bindings/document.lm2#L120436):**

  ```lm2
  document\xml\libxml2\xmlXIncludeGetLastError(input_ctxt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xinclude.c:1978](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxinclude.c&lang=en#line-1978)

  Source: [xinclude.c:1971](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xinclude.c#L1971) · [xinclude.h:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xinclude.h#L110)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_64ba0307348ee735).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlXIncludeNewContext`](../../docs/core_catalog/bindings/document.lm2#L118539)

  contextual processing

  **Result:** the new set

  **Call shape [`xmlXIncludeNewContext`](../../docs/core_catalog/bindings/document.lm2#L118539):**

  ```lm2
  document\xml\libxml2\xmlXIncludeNewContext(input_doc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xinclude.c:258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxinclude.c&lang=en#line-258)

  Source: [xinclude.c:251](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xinclude.c#L251) · [xinclude.h:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xinclude.h#L93)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_b1f76d10f91fca44).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlXIncludeProcess`](../../docs/core_catalog/bindings/document.lm2#L118506)

  standalone processing

  **Result:** 0 if no substitution were done, -1 if some processing failed
  or the number of substitutions done.

  **Call shape [`xmlXIncludeProcess`](../../docs/core_catalog/bindings/document.lm2#L118506):**

  ```lm2
  document\xml\libxml2\xmlXIncludeProcess(input_doc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xinclude.c:2126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxinclude.c&lang=en#line-2126)

  Source: [xinclude.c:2118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xinclude.c#L2118) · [xinclude.h:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xinclude.h#L72)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_fe3a5f8bf493eb1d).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlXIncludeProcessFlags`](../../docs/core_catalog/bindings/document.lm2#L111575)

  Implement the XInclude substitution on the XML document `doc`

  **Result:** 0 if no substitution were done, -1 if some processing failed
  or the number of substitutions done.

  **Call shape [`xmlXIncludeProcessFlags`](../../docs/core_catalog/bindings/document.lm2#L111575):**

  ```lm2
  document\xml\libxml2\xmlXIncludeProcessFlags(input_doc input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xinclude.c:2114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxinclude.c&lang=en#line-2114)

  Source: [xinclude.c:2105](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xinclude.c#L2105) · [xinclude.h:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xinclude.h#L78)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_54f835528add937a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlXIncludeProcessFlagsData`](../../docs/core_catalog/bindings/document.lm2#L111616)

  Implement the XInclude substitution on the XML document `doc`

  **Result:** 0 if no substitution were done, -1 if some processing failed
  or the number of substitutions done.

  **Call shape [`xmlXIncludeProcessFlagsData`](../../docs/core_catalog/bindings/document.lm2#L111616):**

  ```lm2
  document\xml\libxml2\xmlXIncludeProcessFlagsData(input_doc input_flags input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xinclude.c:2094](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxinclude.c&lang=en#line-2094)

  Source: [xinclude.c:2083](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xinclude.c#L2083) · [xinclude.h:81](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xinclude.h#L81)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_804314a11c15a16a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlXIncludeProcessNode`](../../docs/core_catalog/bindings/document.lm2#L116654)

  Implement the XInclude substitution for the given subtree reusing the information and data coming from the given context.

  **Result:** 0 if no substitution were done, -1 if some processing failed
  or the number of substitutions done.

  **Call shape [`xmlXIncludeProcessNode`](../../docs/core_catalog/bindings/document.lm2#L116654):**

  ```lm2
  document\xml\libxml2\xmlXIncludeProcessNode(input_ctxt input_tree)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xinclude.c:2180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxinclude.c&lang=en#line-2180)

  Source: [xinclude.c:2170](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xinclude.c#L2170) · [xinclude.h:114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xinclude.h#L114)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_0ca24df80b2efd99).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlXIncludeProcessTree`](../../docs/core_catalog/bindings/document.lm2#L119023)

  Implement the XInclude substitution for the given subtree

  **Result:** 0 if no substitution were done, -1 if some processing failed
  or the number of substitutions done.

  **Call shape [`xmlXIncludeProcessTree`](../../docs/core_catalog/bindings/document.lm2#L119023):**

  ```lm2
  document\xml\libxml2\xmlXIncludeProcessTree(input_tree)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xinclude.c:2166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxinclude.c&lang=en#line-2166)

  Source: [xinclude.c:2158](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xinclude.c#L2158) · [xinclude.h:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xinclude.h#L89)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_09be2b1e7c486444).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlXIncludeProcessTreeFlags`](../../docs/core_catalog/bindings/document.lm2#L113148)

  Implement the XInclude substitution for the given subtree

  **Result:** 0 if no substitution were done, -1 if some processing failed
  or the number of substitutions done.

  **Call shape [`xmlXIncludeProcessTreeFlags`](../../docs/core_catalog/bindings/document.lm2#L113148):**

  ```lm2
  document\xml\libxml2\xmlXIncludeProcessTreeFlags(input_tree input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xinclude.c:2139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxinclude.c&lang=en#line-2139)

  Source: [xinclude.c:2130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xinclude.c#L2130) · [xinclude.h:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xinclude.h#L91)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_bb00ba9e08a6f1dd).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlXIncludeProcessTreeFlagsData`](../../docs/core_catalog/bindings/document.lm2#L113165)

  Implement the XInclude substitution on the XML node `tree`

  **Result:** 0 if no substitution were done, -1 if some processing failed
  or the number of substitutions done.

  **Call shape [`xmlXIncludeProcessTreeFlagsData`](../../docs/core_catalog/bindings/document.lm2#L113165):**

  ```lm2
  document\xml\libxml2\xmlXIncludeProcessTreeFlagsData(input_tree input_flags input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xinclude.c:2062](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxinclude.c&lang=en#line-2062)

  Source: [xinclude.c:2050](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xinclude.c#L2050) · [xinclude.h:85](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xinclude.h#L85)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_3cde7367f71fb5ab).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlXIncludeSetErrorHandler`](../../docs/core_catalog/bindings/document.lm2#L116683)

  Register a callback function that will be called on errors and warnings. If handler is NULL, the error handler will be deactivated.

  **Call shape [`xmlXIncludeSetErrorHandler`](../../docs/core_catalog/bindings/document.lm2#L116683):**

  ```lm2
  document\xml\libxml2\xmlXIncludeSetErrorHandler(input_ctxt input_handler input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xinclude.c:1994](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxinclude.c&lang=en#line-1994)

  Source: [xinclude.c:1984](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xinclude.c#L1984) · [xinclude.h:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xinclude.h#L102)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_25211cfa64b2d51d).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlXIncludeSetFlags`](../../docs/core_catalog/bindings/document.lm2#L116639)

  Set the flags used for further processing of XML resources.

  **Result:** 0 in case of success and -1 in case of error.

  **Call shape [`xmlXIncludeSetFlags`](../../docs/core_catalog/bindings/document.lm2#L116639):**

  ```lm2
  document\xml\libxml2\xmlXIncludeSetFlags(input_ctxt input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xinclude.c:2028](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxinclude.c&lang=en#line-2028)

  Source: [xinclude.c:2020](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xinclude.c#L2020) · [xinclude.h:99](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xinclude.h#L99)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_ad6a8e4b00b6af49).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlXIncludeSetResourceLoader`](../../docs/core_catalog/bindings/document.lm2#L116668)

  Register a callback function that will be called to load included documents.

  **Call shape [`xmlXIncludeSetResourceLoader`](../../docs/core_catalog/bindings/document.lm2#L116668):**

  ```lm2
  document\xml\libxml2\xmlXIncludeSetResourceLoader(input_ctxt input_loader input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xinclude.c:2012](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxinclude.c&lang=en#line-2012)

  Source: [xinclude.c:2002](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xinclude.c#L2002) · [xinclude.h:106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xinclude.h#L106)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_90b0d45d45b785d7).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

[All operator groups](../operators.en.md) · [XML documents](document-xml.en.md)
