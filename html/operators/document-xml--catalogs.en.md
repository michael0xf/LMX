# Catalogs and external resources

Catalogs and external resources — the libxml2 library.

[All operator groups](../operators.en.md) · [XML documents](document-xml.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\xml`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| libxml2 | [Help](../../docs/core_catalog/bindings/scientific_formats_libxml2.help.lm2) · [Example](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L107329) | XML parsing, creation and editing, XPath queries and document validation. |

<a id="purpose-catalogs"></a>
## Catalogs and external resources

XML Catalog maps public or system identifiers to resources. Entities and XInclude obtain external documents through selected loaders and resolution rules.

### XML Catalog entries and resolution

| Arguments | Meaning and use |
| --- | --- |
| `ctxt` | A processing context, reader/writer or the document/node acted on. The context retains settings and state between calls. |
| `catal`, `pubID`, `sysID`, `catalogs`, `filename`, `URI`, `type`, `orig` | A catalog and mapping entry: original identifier and replacement URI. Prefer/allow controls selection and permitted catalog sources. |

- [`document\xml\xmlACatalogAdd`](../../docs/core_catalog/bindings/document.lm2#L111200)

  Add an entry in the catalog, it may overwrite existing but different entries.

  **Result:** 0 if successful, -1 otherwise

  **Call shape [`xmlACatalogAdd`](../../docs/core_catalog/bindings/document.lm2#L111200):**

  ```lm2
  document\xml\libxml2\xmlACatalogAdd(input_catal input_type input_orig input_replace)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use

  </details>

  **C implementation:** [catalog.c:3071](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=en#line-3071)

  Source: [catalog.c:3058](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=en#line-3058) · [catalog.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fcatalog.h&lang=en#line-89) · [LMX adapter: document.lm2:111187](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-111187)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_89339c5fffdbdea8).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlACatalogDump`](../../docs/core_catalog/bindings/document.lm2#L111113)

  Dump the given catalog to the given file.

  **Call shape [`xmlACatalogDump`](../../docs/core_catalog/bindings/document.lm2#L111113):**

  ```lm2
  document\xml\libxml2\xmlACatalogDump(input_catal input_out)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use

  </details>

  **C implementation:** [catalog.c:3043](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=en#line-3043)

  Source: [catalog.c:3034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=en#line-3034) · [catalog.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fcatalog.h&lang=en#line-117) · [LMX adapter: document.lm2:111105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-111105)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_a291925821a19bd7).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlACatalogRemove`](../../docs/core_catalog/bindings/document.lm2#L111166)

  Remove an entry from the catalog

  **Result:** the number of entries removed if successful, -1 otherwise

  **Call shape [`xmlACatalogRemove`](../../docs/core_catalog/bindings/document.lm2#L111166):**

  ```lm2
  document\xml\libxml2\xmlACatalogRemove(input_catal input_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use

  </details>

  **C implementation:** [catalog.c:3113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=en#line-3113)

  Source: [catalog.c:3103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=en#line-3103) · [catalog.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fcatalog.h&lang=en#line-95) · [LMX adapter: document.lm2:111157](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-111157)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_d2186d97afb4a6ad).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlACatalogResolve`](../../docs/core_catalog/bindings/document.lm2#L111182)

  Do a complete resolution lookup of an External Identifier

  **Result:** the URI of the resource or NULL if not found, it must be freed
  by the caller.

  **Call shape [`xmlACatalogResolve`](../../docs/core_catalog/bindings/document.lm2#L111182):**

  ```lm2
  document\xml\libxml2\xmlACatalogResolve(input_catal input_pubID input_sysID)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use

  </details>

  **C implementation:** [catalog.c:2957](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=en#line-2957)

  Source: [catalog.c:2945](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=en#line-2945) · [catalog.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fcatalog.h&lang=en#line-99) · [LMX adapter: document.lm2:111171](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-111171)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_6093bc361447d843).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlACatalogResolvePublic`](../../docs/core_catalog/bindings/document.lm2#L111140)

  Try to lookup the catalog local reference associated to a public ID in that catalog

  **Result:** the local resource if found or NULL otherwise, the value returned
  must be freed by the caller.

  **Call shape [`xmlACatalogResolvePublic`](../../docs/core_catalog/bindings/document.lm2#L111140):**

  ```lm2
  document\xml\libxml2\xmlACatalogResolvePublic(input_catal input_pubID)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use

  </details>

  **C implementation:** [catalog.c:2918](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=en#line-2918)

  Source: [catalog.c:2907](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=en#line-2907) · [catalog.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fcatalog.h&lang=en#line-108) · [LMX adapter: document.lm2:111131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-111131)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_9ce7ddaa55eb2fcf).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlACatalogResolveSystem`](../../docs/core_catalog/bindings/document.lm2#L111153)

  Try to lookup the catalog resource for a system ID

  **Result:** the resource if found or NULL otherwise, the value returned
  must be freed by the caller.

  **Call shape [`xmlACatalogResolveSystem`](../../docs/core_catalog/bindings/document.lm2#L111153):**

  ```lm2
  document\xml\libxml2\xmlACatalogResolveSystem(input_catal input_sysID)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use

  </details>

  **C implementation:** [catalog.c:2880](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=en#line-2880)

  Source: [catalog.c:2869](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=en#line-2869) · [catalog.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fcatalog.h&lang=en#line-104) · [LMX adapter: document.lm2:111144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-111144)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_b22186e1071b20e7).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlACatalogResolveURI`](../../docs/core_catalog/bindings/document.lm2#L111127)

  Do a complete resolution lookup of an URI

  **Result:** the URI of the resource or NULL if not found, it must be freed
  by the caller.

  **Call shape [`xmlACatalogResolveURI`](../../docs/core_catalog/bindings/document.lm2#L111127):**

  ```lm2
  document\xml\libxml2\xmlACatalogResolveURI(input_catal input_URI)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use

  </details>

  **C implementation:** [catalog.c:3006](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=en#line-3006)

  Source: [catalog.c:2995](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=en#line-2995) · [catalog.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fcatalog.h&lang=en#line-112) · [LMX adapter: document.lm2:111118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-111118)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_ffaa5a3de6188426).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Uniform Resource Identifier](https://en.wikipedia.org/wiki/Uniform_Resource_Identifier) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCatalogAdd`](../../docs/core_catalog/bindings/document.lm2#L117884)

  Add an entry in the catalog, it may overwrite existing but different entries. If called before any other catalog routine, allows to override the default shared catalog put in place by #xmlInitializeCatalog;

  **Result:** 0 if successful, -1 otherwise

  **Call shape [`xmlCatalogAdd`](../../docs/core_catalog/bindings/document.lm2#L117884):**

  ```lm2
  document\xml\libxml2\xmlCatalogAdd(input_type input_orig input_replace)
  ```

  **C implementation:** [catalog.c:3503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=en#line-3503)

  Source: [catalog.c:3491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=en#line-3491) · [catalog.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fcatalog.h&lang=en#line-154) · [LMX adapter: document.lm2:117872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-117872)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_3ee7074fe1f03c41).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCatalogAddLocal`](../../docs/core_catalog/bindings/document.lm2#L109321)

  Add the new entry to the catalog list

  **Result:** the updated list

  **Call shape [`xmlCatalogAddLocal`](../../docs/core_catalog/bindings/document.lm2#L109321):**

  ```lm2
  document\xml\libxml2\xmlCatalogAddLocal(input_catalogs input_URL)
  ```

  **C implementation:** [catalog.c:3706](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=en#line-3706)

  Source: [catalog.c:3698](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=en#line-3698) · [catalog.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fcatalog.h&lang=en#line-175) · [LMX adapter: document.lm2:109312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-109312)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_0751473ea7883196).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCatalogCleanup`](../../docs/core_catalog/bindings/document.lm2#L117140)

  Free up all the memory associated with catalogs

  **Call shape [`xmlCatalogCleanup`](../../docs/core_catalog/bindings/document.lm2#L117140):**

  ```lm2
  document\xml\libxml2\xmlCatalogCleanup()
  ```

  **C implementation:** [catalog.c:3361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=en#line-3361)

  Source: [catalog.c:3357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=en#line-3357) · [catalog.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fcatalog.h&lang=en#line-137) · [LMX adapter: document.lm2:117135](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-117135)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_ff09a2c23b6b00d8).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCatalogConvert`](../../docs/core_catalog/bindings/document.lm2#L116850)

  Convert all the SGML catalog entries as XML ones

  **Result:** the number of entries converted if successful, -1 otherwise

  **Call shape [`xmlCatalogConvert`](../../docs/core_catalog/bindings/document.lm2#L116850):**

  ```lm2
  document\xml\libxml2\xmlCatalogConvert()
  ```

  **C implementation:** [catalog.c:3557](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=en#line-3557)

  Source: [catalog.c:3551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=en#line-3551) · [catalog.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fcatalog.h&lang=en#line-165) · [LMX adapter: document.lm2:116843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-116843)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_e6ec5a301f6defcf).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCatalogDump`](../../docs/core_catalog/bindings/document.lm2#L117436)

  Dump all the global catalog content to the given file.

  **Call shape [`xmlCatalogDump`](../../docs/core_catalog/bindings/document.lm2#L117436):**

  ```lm2
  document\xml\libxml2\xmlCatalogDump(input_out)
  ```

  **C implementation:** [catalog.c:3466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=en#line-3466)

  Source: [catalog.c:3460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=en#line-3460) · [catalog.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fcatalog.h&lang=en#line-140) · [LMX adapter: document.lm2:117431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-117431)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_2fb9dcf17c60ded8).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCatalogDumpDoc`](../../docs/core_catalog/bindings/document.lm2#L117220)

  Dump all the global catalog content as a xmlDoc This function is just for testing/debugging purposes

  **Result:** The catalog as xmlDoc or NULL if failed, it must be freed by the caller.

  **Call shape [`xmlCatalogDumpDoc`](../../docs/core_catalog/bindings/document.lm2#L117220):**

  ```lm2
  document\xml\libxml2\xmlCatalogDumpDoc()
  ```

  **C implementation:** [catalog.c:3483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=en#line-3483)

  Source: [catalog.c:3476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=en#line-3476) · [catalog.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fcatalog.h&lang=en#line-142) · [LMX adapter: document.lm2:117213](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-117213)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_446a23928b7a74e5).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCatalogFreeLocal`](../../docs/core_catalog/bindings/document.lm2#L117240)

  Strictly minimal interfaces for per-document catalogs used by the parser.

  **Call shape [`xmlCatalogFreeLocal`](../../docs/core_catalog/bindings/document.lm2#L117240):**

  ```lm2
  document\xml\libxml2\xmlCatalogFreeLocal(input_catalogs)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Free up the memory associated to the catalog list

  </details>

  **C implementation:** [catalog.c:3689](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=en#line-3689)

  Source: [catalog.c:3683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=en#line-3683) · [catalog.h:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fcatalog.h&lang=en#line-168) · [LMX adapter: document.lm2:117235](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-117235)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_6d27a69df2917383).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCatalogGetDefaults`](../../docs/core_catalog/bindings/document.lm2#L117210)

  Used to get the user preference w.r.t. to what catalogs should be accepted

  **Result:** the current xmlCatalogAllow value

  **Call shape [`xmlCatalogGetDefaults`](../../docs/core_catalog/bindings/document.lm2#L117210):**

  ```lm2
  document\xml\libxml2\xmlCatalogGetDefaults()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Use XML_PARSE_NO_SYS_CATALOG and
  XML_PARSE_CATALOG_PI.

  </details>

  **C implementation:** [catalog.c:3586](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=en#line-3586)

  Source: [catalog.c:3576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=en#line-3576) · [catalog.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fcatalog.h&lang=en#line-195) · [LMX adapter: document.lm2:117203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-117203)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_b2e2321241bf0809).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCatalogGetPublic`](../../docs/core_catalog/bindings/document.lm2#L117711)

  Try to lookup the catalog reference associated to a public ID

  **Result:** the resource if found or NULL otherwise.

  **Call shape [`xmlCatalogGetPublic`](../../docs/core_catalog/bindings/document.lm2#L117711):**

  ```lm2
  document\xml\libxml2\xmlCatalogGetPublic(input_pubID)
  ```

  <a id="worked-capi_5984e74a3143a625"></a>
  **LMX example · `xmlCatalogGetPublic`**

  Save the address returned by `xmlCatalogGetPublic` and check it before accessing the data.

  ```lm2
  @document\xml\libxml2\XML_DEPRECATED_const_xmlChar: address := document\xml\libxml2\xmlCatalogGetPublic(pubID)
  int: hasAddress := address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: use #xmlCatalogResolvePublic

  </details>

  **C implementation:** [catalog.c:3863](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=en#line-3863)

  Source: [catalog.c:3854](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=en#line-3854) · [catalog.h:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fcatalog.h&lang=en#line-204) · [LMX adapter: document.lm2:117704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-117704)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_5984e74a3143a625).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCatalogGetSystem`](../../docs/core_catalog/bindings/document.lm2#L117844)

  DEPRECATED interfaces

  **Result:** the resource if found or NULL otherwise.

  **Call shape [`xmlCatalogGetSystem`](../../docs/core_catalog/bindings/document.lm2#L117844):**

  ```lm2
  document\xml\libxml2\xmlCatalogGetSystem(input_sysID)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Try to lookup the catalog reference associated to a system ID

  deprecated: use #xmlCatalogResolveSystem

  </details>

  **C implementation:** [catalog.c:3818](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=en#line-3818)

  Source: [catalog.c:3809](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=en#line-3809) · [catalog.h:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fcatalog.h&lang=en#line-198) · [LMX adapter: document.lm2:117837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-117837)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_9b5903ca30ba19ea).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCatalogIsEmpty`](../../docs/core_catalog/bindings/document.lm2#L118284)

  Check is a catalog is empty

  **Result:** 1 if the catalog is empty, 0 if not, amd -1 in case of error.

  **Call shape [`xmlCatalogIsEmpty`](../../docs/core_catalog/bindings/document.lm2#L118284):**

  ```lm2
  document\xml\libxml2\xmlCatalogIsEmpty(input_catal)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use

  </details>

  **C implementation:** [catalog.c:3170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=en#line-3170)

  Source: [catalog.c:3161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=en#line-3161) · [catalog.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fcatalog.h&lang=en#line-125) · [LMX adapter: document.lm2:118277](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-118277)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_7ae570e58ffe3839).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCatalogLocalResolve`](../../docs/core_catalog/bindings/document.lm2#L109471)

  Do a complete resolution lookup of an External Identifier using a document's private catalog list

  **Result:** the URI of the resource or NULL if not found, it must be freed
  by the caller.

  **Call shape [`xmlCatalogLocalResolve`](../../docs/core_catalog/bindings/document.lm2#L109471):**

  ```lm2
  document\xml\libxml2\xmlCatalogLocalResolve(input_catalogs input_pubID input_sysID)
  ```

  **C implementation:** [catalog.c:3744](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=en#line-3744)

  Source: [catalog.c:3733](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=en#line-3733) · [catalog.h:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fcatalog.h&lang=en#line-178) · [LMX adapter: document.lm2:109460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-109460)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_e91805d5395923f4).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCatalogLocalResolveURI`](../../docs/core_catalog/bindings/document.lm2#L109308)

  Do a complete resolution lookup of an URI using a document's private catalog list

  **Result:** the URI of the resource or NULL if not found, it must be freed
  by the caller.

  **Call shape [`xmlCatalogLocalResolveURI`](../../docs/core_catalog/bindings/document.lm2#L109308):**

  ```lm2
  document\xml\libxml2\xmlCatalogLocalResolveURI(input_catalogs input_URI)
  ```

  **C implementation:** [catalog.c:3784](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=en#line-3784)

  Source: [catalog.c:3774](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=en#line-3774) · [catalog.h:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fcatalog.h&lang=en#line-182) · [LMX adapter: document.lm2:109299](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-109299)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_165c3fdaf22992d1).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Uniform Resource Identifier](https://en.wikipedia.org/wiki/Uniform_Resource_Identifier) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCatalogRemove`](../../docs/core_catalog/bindings/document.lm2#L117939)

  Remove an entry from the catalog

  **Result:** the number of entries removed if successful, -1 otherwise

  **Call shape [`xmlCatalogRemove`](../../docs/core_catalog/bindings/document.lm2#L117939):**

  ```lm2
  document\xml\libxml2\xmlCatalogRemove(input_value)
  ```

  **C implementation:** [catalog.c:3538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=en#line-3538)

  Source: [catalog.c:3531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=en#line-3531) · [catalog.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fcatalog.h&lang=en#line-158) · [LMX adapter: document.lm2:117932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-117932)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_1d399b087a8b1892).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCatalogResolve`](../../docs/core_catalog/bindings/document.lm2#L117700)

  Do a complete resolution lookup of an External Identifier

  **Result:** the URI of the resource or NULL if not found, it must be freed
  by the caller.

  **Call shape [`xmlCatalogResolve`](../../docs/core_catalog/bindings/document.lm2#L117700):**

  ```lm2
  document\xml\libxml2\xmlCatalogResolve(input_pubID input_sysID)
  ```

  **C implementation:** [catalog.c:3431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=en#line-3431)

  Source: [catalog.c:3422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=en#line-3422) · [catalog.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fcatalog.h&lang=en#line-145) · [LMX adapter: document.lm2:117691](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-117691)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_8dd20d3e65733f2d).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCatalogResolvePublic`](../../docs/core_catalog/bindings/document.lm2#L117722)

  Try to lookup the catalog reference associated to a public ID

  **Result:** the resource if found or NULL otherwise, the value returned
  must be freed by the caller.

  **Call shape [`xmlCatalogResolvePublic`](../../docs/core_catalog/bindings/document.lm2#L117722):**

  ```lm2
  document\xml\libxml2\xmlCatalogResolvePublic(input_pubID)
  ```

  **C implementation:** [catalog.c:3412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=en#line-3412)

  Source: [catalog.c:3404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=en#line-3404) · [catalog.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fcatalog.h&lang=en#line-150) · [LMX adapter: document.lm2:117715](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-117715)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_04695c0c4711e518).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCatalogResolveSystem`](../../docs/core_catalog/bindings/document.lm2#L117855)

  Try to lookup the catalog resource for a system ID

  **Result:** the resource if found or NULL otherwise, the value returned
  must be freed by the caller.

  **Call shape [`xmlCatalogResolveSystem`](../../docs/core_catalog/bindings/document.lm2#L117855):**

  ```lm2
  document\xml\libxml2\xmlCatalogResolveSystem(input_sysID)
  ```

  **C implementation:** [catalog.c:3394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=en#line-3394)

  Source: [catalog.c:3386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=en#line-3386) · [catalog.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fcatalog.h&lang=en#line-148) · [LMX adapter: document.lm2:117848](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-117848)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_938a52faaa1a5527).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCatalogResolveURI`](../../docs/core_catalog/bindings/document.lm2#L117518)

  Do a complete resolution lookup of an URI

  **Result:** the URI of the resource or NULL if not found, it must be freed
  by the caller.

  **Call shape [`xmlCatalogResolveURI`](../../docs/core_catalog/bindings/document.lm2#L117518):**

  ```lm2
  document\xml\libxml2\xmlCatalogResolveURI(input_URI)
  ```

  **C implementation:** [catalog.c:3449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=en#line-3449)

  Source: [catalog.c:3441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=en#line-3441) · [catalog.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fcatalog.h&lang=en#line-152) · [LMX adapter: document.lm2:117511](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-117511)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_e61c7ccbb16b9419).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Uniform Resource Identifier](https://en.wikipedia.org/wiki/Uniform_Resource_Identifier) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCatalogSetDebug`](../../docs/core_catalog/bindings/document.lm2#L108034)

  Preference settings.

  **Result:** the previous value of the catalog debugging level

  **Call shape [`xmlCatalogSetDebug`](../../docs/core_catalog/bindings/document.lm2#L108034):**

  ```lm2
  document\xml\libxml2\xmlCatalogSetDebug(input_level)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Used to set the debug level for catalog operation, 0 disable
  debugging, 1 enable it

  </details>

  **C implementation:** [catalog.c:3667](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=en#line-3667)

  Source: [catalog.c:3659](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=en#line-3659) · [catalog.h:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fcatalog.h&lang=en#line-184) · [LMX adapter: document.lm2:108027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-108027)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_fafced785fc0b10a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCatalogSetDefaultPrefer`](../../docs/core_catalog/bindings/document.lm2#L120656)

  Allows to set the preference between public and system for deletion in XML Catalog resolution. C.f. section 4.1.1 of the spec Values accepted are XML_CATA_PREFER_PUBLIC or XML_CATA_PREFER_SYSTEM

  **Result:** the previous value of the default preference for delegation

  **Call shape [`xmlCatalogSetDefaultPrefer`](../../docs/core_catalog/bindings/document.lm2#L120656):**

  ```lm2
  document\xml\libxml2\xmlCatalogSetDefaultPrefer(input_prefer)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: This setting is global and not thread-safe.

  </details>

  **C implementation:** [catalog.c:3635](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=en#line-3635)

  Source: [catalog.c:3624](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=en#line-3624) · [catalog.h:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fcatalog.h&lang=en#line-191) · [LMX adapter: document.lm2:120648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-120648)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_8f1fe395804babca).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCatalogSetDefaults`](../../docs/core_catalog/bindings/document.lm2#L120633)

  Used to set the user preference w.r.t. to what catalogs should be accepted

  **Call shape [`xmlCatalogSetDefaults`](../../docs/core_catalog/bindings/document.lm2#L120633):**

  ```lm2
  document\xml\libxml2\xmlCatalogSetDefaults(input_allow)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Use XML_PARSE_NO_SYS_CATALOG and
  XML_PARSE_CATALOG_PI.

  </details>

  **C implementation:** [catalog.c:3600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=en#line-3600)

  Source: [catalog.c:3590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=en#line-3590) · [catalog.h:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fcatalog.h&lang=en#line-193) · [LMX adapter: document.lm2:120628](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-120628)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_9f245c9379398ff8).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlConvertSGMLCatalog`](../../docs/core_catalog/bindings/document.lm2#L118291)

  Convert all the SGML catalog entries as XML ones

  **Result:** the number of entries converted if successful, -1 otherwise

  **Call shape [`xmlConvertSGMLCatalog`](../../docs/core_catalog/bindings/document.lm2#L118291):**

  ```lm2
  document\xml\libxml2\xmlConvertSGMLCatalog(input_catal)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use

  </details>

  **C implementation:** [catalog.c:849](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=en#line-849)

  Source: [catalog.c:840](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=en#line-840) · [catalog.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fcatalog.h&lang=en#line-85) · [LMX adapter: document.lm2:118277](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-118277)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_fbd45aa7d8e4695e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCtxtGetCatalogs`](../../docs/core_catalog/bindings/document.lm2#L119283)

  **Result:** the local catalogs.

  **Call shape [`xmlCtxtGetCatalogs`](../../docs/core_catalog/bindings/document.lm2#L119283):**

  ```lm2
  document\xml\libxml2\xmlCtxtGetCatalogs(input_ctxt)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: 2.14.0

  </details>

  **C implementation:** [parserInternals.c:3107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=en#line-3107)

  Source: [parserInternals.c:3100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=en#line-3100) · [parser.h:1912](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=en#line-1912) · [LMX adapter: document.lm2:119277](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-119277)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_5920d2834aa6f6f4).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCtxtSetCatalogs`](../../docs/core_catalog/bindings/document.lm2#L113783)

  Set the local catalogs.

  **Call shape [`xmlCtxtSetCatalogs`](../../docs/core_catalog/bindings/document.lm2#L113783):**

  ```lm2
  document\xml\libxml2\xmlCtxtSetCatalogs(input_ctxt input_catalogs)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: 2.14.0

  </details>

  **C implementation:** [parserInternals.c:3123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=en#line-3123)

  Source: [parserInternals.c:3114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=en#line-3114) · [parser.h:1914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=en#line-1914) · [LMX adapter: document.lm2:113776](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-113776)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_1affcae3b4b1add4).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlFreeCatalog`](../../docs/core_catalog/bindings/document.lm2#L118301)

  Free the memory allocated to a Catalog

  **Call shape [`xmlFreeCatalog`](../../docs/core_catalog/bindings/document.lm2#L118301):**

  ```lm2
  document\xml\libxml2\xmlFreeCatalog(input_catal)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use

  </details>

  **C implementation:** [catalog.c:486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=en#line-486)

  Source: [catalog.c:478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=en#line-478) · [catalog.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fcatalog.h&lang=en#line-122) · [LMX adapter: document.lm2:118295](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-118295)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_5fde0302a428e77f).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlInitializeCatalog`](../../docs/core_catalog/bindings/document.lm2#L117170)

  Global operations.

  **Call shape [`xmlInitializeCatalog`](../../docs/core_catalog/bindings/document.lm2#L117170):**

  ```lm2
  document\xml\libxml2\xmlInitializeCatalog()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Load the default system catalog.

  </details>

  **C implementation:** [catalog.c:3221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=en#line-3221)

  Source: [catalog.c:3217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=en#line-3217) · [catalog.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fcatalog.h&lang=en#line-127) · [LMX adapter: document.lm2:117135](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-117135)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_004e3a0f8c120c85).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlLoadACatalog`](../../docs/core_catalog/bindings/document.lm2#L107837)

  Load the catalog and build the associated data structures. This can be either an XML Catalog or an SGML Catalog It will recurse in SGML CATALOG entries. On the other hand XML Catalogs are not handled recursively.

  **Result:** the catalog parsed or NULL in case of error

  **Call shape [`xmlLoadACatalog`](../../docs/core_catalog/bindings/document.lm2#L107837):**

  ```lm2
  document\xml\libxml2\xmlLoadACatalog(input_filename)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use

  </details>

  **C implementation:** [catalog.c:2768](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=en#line-2768)

  Source: [catalog.c:2756](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=en#line-2756) · [catalog.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fcatalog.h&lang=en#line-78) · [LMX adapter: document.lm2:107829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-107829)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_ad1d31b887bd4559).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlLoadCatalog`](../../docs/core_catalog/bindings/document.lm2#L107810)

  Load the catalog and makes its definitions effective for the default external entity loader. It will recurse in SGML CATALOG entries. this function is not thread safe, catalog initialization should preferably be done once at startup

  **Result:** 0 in case of success -1 in case of error

  **Call shape [`xmlLoadCatalog`](../../docs/core_catalog/bindings/document.lm2#L107810):**

  ```lm2
  document\xml\libxml2\xmlLoadCatalog(input_filename)
  ```

  **C implementation:** [catalog.c:3284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=en#line-3284)

  Source: [catalog.c:3274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=en#line-3274) · [catalog.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fcatalog.h&lang=en#line-133) · [LMX adapter: document.lm2:107801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-107801)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_79949bad6fcf4061).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlLoadCatalogs`](../../docs/core_catalog/bindings/document.lm2#L107963)

  Load the catalogs and makes their definitions effective for the default external entity loader. this function is not thread safe, catalog initialization should preferably be done once at startup

  **Call shape [`xmlLoadCatalogs`](../../docs/core_catalog/bindings/document.lm2#L107963):**

  ```lm2
  document\xml\libxml2\xmlLoadCatalogs(input_paths)
  ```

  **C implementation:** [catalog.c:3320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=en#line-3320)

  Source: [catalog.c:3311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=en#line-3311) · [catalog.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fcatalog.h&lang=en#line-135) · [LMX adapter: document.lm2:107957](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-107957)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_70a71a2cd5a64975).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlLoadSGMLSuperCatalog`](../../docs/core_catalog/bindings/document.lm2#L107845)

  Load an SGML super catalog. It won't expand CATALOG or DELEGATE references. This is only needed for manipulating SGML Super Catalogs like adding and removing CATALOG or DELEGATE entries.

  **Result:** the catalog parsed or NULL in case of error

  **Call shape [`xmlLoadSGMLSuperCatalog`](../../docs/core_catalog/bindings/document.lm2#L107845):**

  ```lm2
  document\xml\libxml2\xmlLoadSGMLSuperCatalog(input_filename)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use

  </details>

  **C implementation:** [catalog.c:2730](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=en#line-2730)

  Source: [catalog.c:2719](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=en#line-2719) · [catalog.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fcatalog.h&lang=en#line-82) · [LMX adapter: document.lm2:107829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-107829)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_a1d8f948e88831d2).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNewCatalog`](../../docs/core_catalog/bindings/document.lm2#L108055)

  Operations on a given catalog.

  **Result:** the xmlCatalog or NULL in case of error

  **Call shape [`xmlNewCatalog`](../../docs/core_catalog/bindings/document.lm2#L108055):**

  ```lm2
  document\xml\libxml2\xmlNewCatalog(input_sgml)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  create a new Catalog.

  deprecated: Internal function, don't use

  </details>

  **C implementation:** [catalog.c:3141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=en#line-3141)

  Source: [catalog.c:3132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=en#line-3132) · [catalog.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fcatalog.h&lang=en#line-70) · [LMX adapter: document.lm2:108048](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-108048)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_097fa967d21168a9).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParseCatalogFile`](../../docs/core_catalog/bindings/document.lm2#L107856)

  parse an XML file and build a tree. It's like #xmlParseFile except it bypass all catalog lookups.

  **Result:** the resulting document tree or NULL in case of error

  **Call shape [`xmlParseCatalogFile`](../../docs/core_catalog/bindings/document.lm2#L107856):**

  ```lm2
  document\xml\libxml2\xmlParseCatalogFile(input_filename)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use

  </details>

  **C implementation:** [catalog.c:944](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=en#line-944)

  Source: [catalog.c:933](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fcatalog.c&lang=en#line-933) · [catalog.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fcatalog.h&lang=en#line-161) · [LMX adapter: document.lm2:107849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-107849)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_843544dfd8c6ed4f).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

### Entities and external declarations

| Arguments | Meaning and use |
| --- | --- |
| `ctxt`, `doc`, `ctx` | A processing context, reader/writer or the document/node acted on. The context retains settings and state between calls. |
| `name`, `publicId`, `systemId`, `URL`, `ID`, `content`, `type`, `entity` | An entity name, public/system identifier and contents or base URI for external-entity loading. |

- [`document\xml\xmlAddDocEntity`](../../docs/core_catalog/bindings/document.lm2#L111684)

  Add a new entity to the document's internal subset.

  **Result:** a pointer to the entity or NULL in case of error

  **Call shape [`xmlAddDocEntity`](../../docs/core_catalog/bindings/document.lm2#L111684):**

  ```lm2
  document\xml\libxml2\xmlAddDocEntity(input_doc input_name input_type input_publicId input_systemId input_content)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  #xmlAddEntity offers better error handling.

  </details>

  **C implementation:** [entities.c:370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fentities.c&lang=en#line-370)

  Source: [entities.c:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fentities.c&lang=en#line-356) · [entities.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fentities.h&lang=en#line-113) · [LMX adapter: document.lm2:111667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-111667)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_fbde31efbc5d0b9a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlAddEntity`](../../docs/core_catalog/bindings/document.lm2#L111536)

  Register a new entity for this document.

  **Result:** an xmlParserErrors error code.

  **Call shape [`xmlAddEntity`](../../docs/core_catalog/bindings/document.lm2#L111536):**

  ```lm2
  document\xml\libxml2\xmlAddEntity(input_doc input_extSubset input_name input_type input_publicId input_systemId input_content input_out)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: 2.13.0

  </details>

  **C implementation:** [entities.c:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fentities.c&lang=en#line-186)

  Source: [entities.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fentities.c&lang=en#line-170) · [entities.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fentities.h&lang=en#line-104) · [LMX adapter: document.lm2:111515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-111515)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_c57a4a4765df68f0).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCopyEntitiesTable`](../../docs/core_catalog/bindings/document.lm2#L118537)

  Build a copy of an entity table.

  **Result:** the new xmlEntitiesTable or NULL in case of error.

  **Call shape [`xmlCopyEntitiesTable`](../../docs/core_catalog/bindings/document.lm2#L118537):**

  ```lm2
  document\xml\libxml2\xmlCopyEntitiesTable(input_table)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use.

  </details>

  **C implementation:** [entities.c:665](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fentities.c&lang=en#line-665)

  Source: [entities.c:656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fentities.c&lang=en#line-656) · [entities.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fentities.h&lang=en#line-148) · [LMX adapter: document.lm2:118530](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-118530)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_5e8043a2db11b06c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCreateEntitiesTable`](../../docs/core_catalog/bindings/document.lm2#L117041)

  Create and initialize an empty entities hash table.

  **Result:** the xmlEntitiesTable just created or NULL in case of error.

  **Call shape [`xmlCreateEntitiesTable`](../../docs/core_catalog/bindings/document.lm2#L117041):**

  ```lm2
  document\xml\libxml2\xmlCreateEntitiesTable()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use.

  </details>

  **C implementation:** [entities.c:564](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fentities.c&lang=en#line-564)

  Source: [entities.c:556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fentities.c&lang=en#line-556) · [entities.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fentities.h&lang=en#line-145) · [LMX adapter: document.lm2:117034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-117034)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_6c0e51e5b3092e85).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCreateEntityParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L117534)

  Create a parser context for an external entity Automatic support for ZLIB/Compress compressed document is provided by default if found at compile-time.

  **Result:** the new parser context or NULL

  **Call shape [`xmlCreateEntityParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L117534):**

  ```lm2
  document\xml\libxml2\xmlCreateEntityParserCtxt(input_URL input_ID input_base)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Don't use.

  </details>

  **C implementation:** [parser.c:12408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-12408)

  Source: [parser.c:12395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-12395) · [parserInternals.h:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FparserInternals.h&lang=en#line-274) · [LMX adapter: document.lm2:117522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-117522)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_d44b45075a1ef2ea).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlDebugDumpEntities`](../../docs/core_catalog/bindings/document.lm2#L109130)

  Dumps debug information for all the entities in use by the document

  **Call shape [`xmlDebugDumpEntities`](../../docs/core_catalog/bindings/document.lm2#L109130):**

  ```lm2
  document\xml\libxml2\xmlDebugDumpEntities(input_output input_doc)
  ```

  **C implementation:** [debugXML.c:1341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FdebugXML.c&lang=en#line-1341)

  Source: [debugXML.c:1334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FdebugXML.c&lang=en#line-1334) · [debugXML.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FdebugXML.h&lang=en#line-64) · [LMX adapter: document.lm2:109109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-109109)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_eee96d4ac2a97c89).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlDumpEntitiesTable`](../../docs/core_catalog/bindings/document.lm2#L111016)

  This will dump the content of the entity table as an XML DTD definition.

  **Call shape [`xmlDumpEntitiesTable`](../../docs/core_catalog/bindings/document.lm2#L111016):**

  ```lm2
  document\xml\libxml2\xmlDumpEntitiesTable(input_buf input_table)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use.

  </details>

  **C implementation:** [entities.c:717](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fentities.c&lang=en#line-717)

  Source: [entities.c:707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fentities.c&lang=en#line-707) · [entities.h:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fentities.h&lang=en#line-155) · [LMX adapter: document.lm2:111008](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-111008)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_e11269afd4d8ddad).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlDumpEntityDecl`](../../docs/core_catalog/bindings/document.lm2#L111029)

  This will dump the content of the entity table as an XML DTD definition.

  **Call shape [`xmlDumpEntityDecl`](../../docs/core_catalog/bindings/document.lm2#L111029):**

  ```lm2
  document\xml\libxml2\xmlDumpEntityDecl(input_buf input_ent)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use.

  </details>

  **C implementation:** [entities.c:681](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fentities.c&lang=en#line-681)

  Source: [entities.c:671](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fentities.c&lang=en#line-671) · [entities.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fentities.h&lang=en#line-159) · [LMX adapter: document.lm2:111021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-111021)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_eb79e9f89fdcace0).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlEncodeEntitiesReentrant`](../../docs/core_catalog/bindings/document.lm2#L111589)

  Replace special characters with predefined entities or numeric character references.

  **Result:** a newly allocated string with substitutions.

  **Call shape [`xmlEncodeEntitiesReentrant`](../../docs/core_catalog/bindings/document.lm2#L111589):**

  ```lm2
  document\xml\libxml2\xmlEncodeEntitiesReentrant(input_doc input_input)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If `doc` is NULL or an XML document, replaces `<`, `>` and `&`
  with predefined entities. Carriage return is replaced with
  `
  `. If `doc` or its encoding are NULL, non-ASCII
  characters are replaced with a hexadecimal character reference.

  If `doc` is an HTML document, follows the HTML serialization
  rules.

  Silently removes some invalid characters like ASCII control
  codes.

  See #xmlEncodeSpecialChars for an alternative.

  </details>

  **C implementation:** [entities.c:522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fentities.c&lang=en#line-522)

  Source: [entities.c:500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fentities.c&lang=en#line-500) · [entities.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fentities.h&lang=en#line-138) · [LMX adapter: document.lm2:111580](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-111580)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_3af3562d1b1ee7e3).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlFreeEntitiesTable`](../../docs/core_catalog/bindings/document.lm2#L118526)

  Deallocate the memory used by an entities hash table.

  **Call shape [`xmlFreeEntitiesTable`](../../docs/core_catalog/bindings/document.lm2#L118526):**

  ```lm2
  document\xml\libxml2\xmlFreeEntitiesTable(input_table)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use.

  </details>

  **C implementation:** [entities.c:588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fentities.c&lang=en#line-588)

  Source: [entities.c:580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fentities.c&lang=en#line-580) · [entities.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fentities.h&lang=en#line-151) · [LMX adapter: document.lm2:118520](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-118520)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_c92929dd081cade6).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlFreeEntity`](../../docs/core_catalog/bindings/document.lm2#L118547)

  Frees the entity.

  **Call shape [`xmlFreeEntity`](../../docs/core_catalog/bindings/document.lm2#L118547):**

  ```lm2
  document\xml\libxml2\xmlFreeEntity(input_entity)
  ```

  **C implementation:** [entities.c:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fentities.c&lang=en#line-84)

  Source: [entities.c:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fentities.c&lang=en#line-78) · [entities.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fentities.h&lang=en#line-102) · [LMX adapter: document.lm2:118542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-118542)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_d69dfdac84890da4).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlGetDocEntity`](../../docs/core_catalog/bindings/document.lm2#L110184)

  Look up a general entity in the internal and external subset of `doc`. Also checks for predefined entities.

  **Result:** a pointer to the entity or NULL if not found.

  **Call shape [`xmlGetDocEntity`](../../docs/core_catalog/bindings/document.lm2#L110184):**

  ```lm2
  document\xml\libxml2\xmlGetDocEntity(input_doc input_name)
  ```

  **C implementation:** [entities.c:476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fentities.c&lang=en#line-476)

  Source: [entities.c:467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fentities.c&lang=en#line-467) · [entities.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fentities.h&lang=en#line-129) · [LMX adapter: document.lm2:110175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-110175)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_843d83d1883a3f67).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlGetExternalEntityLoader`](../../docs/core_catalog/bindings/document.lm2#L117230)

  Get the default external entity resolver function for the application

  **Result:** the #xmlExternalEntityLoader function pointer

  **Call shape [`xmlGetExternalEntityLoader`](../../docs/core_catalog/bindings/document.lm2#L117230):**

  ```lm2
  document\xml\libxml2\xmlGetExternalEntityLoader()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: See #xmlSetExternalEntityLoader.

  </details>

  **C implementation:** [parserInternals.c:2628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=en#line-2628)

  Source: [parserInternals.c:2620](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=en#line-2620) · [parser.h:1677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=en#line-1677) · [LMX adapter: document.lm2:117223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-117223)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_f9a83d01ca80b58a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlGetParameterEntity`](../../docs/core_catalog/bindings/document.lm2#L111624)

  Look up a paramater entity in the internal and external subset of `doc`.

  **Result:** a pointer to the entity or NULL if not found.

  **Call shape [`xmlGetParameterEntity`](../../docs/core_catalog/bindings/document.lm2#L111624):**

  ```lm2
  document\xml\libxml2\xmlGetParameterEntity(input_doc input_name)
  ```

  **C implementation:** [entities.c:428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fentities.c&lang=en#line-428)

  Source: [entities.c:419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fentities.c&lang=en#line-419) · [entities.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fentities.h&lang=en#line-135) · [LMX adapter: document.lm2:111607](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-111607)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_796c59e50a6db516).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlGetPredefinedEntity`](../../docs/core_catalog/bindings/document.lm2#L117642)

  Look up a predefined entity.

  **Result:** the entity, or NULL if not found.

  **Call shape [`xmlGetPredefinedEntity`](../../docs/core_catalog/bindings/document.lm2#L117642):**

  ```lm2
  document\xml\libxml2\xmlGetPredefinedEntity(input_name)
  ```

  <a id="worked-capi_60f6e7f179fb840f"></a>
  **LMX example · `xmlGetPredefinedEntity`**

  Save the address returned by `xmlGetPredefinedEntity` and check it before accessing the data.

  ```lm2
  @document\xml\libxml2\xmlEntity: address := document\xml\libxml2\xmlGetPredefinedEntity(name)
  int: hasAddress := address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  **C implementation:** [entities.c:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fentities.c&lang=en#line-306)

  Source: [entities.c:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fentities.c&lang=en#line-299) · [entities.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fentities.h&lang=en#line-127) · [LMX adapter: document.lm2:117635](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-117635)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_60f6e7f179fb840f).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlLoadExternalEntity`](../../docs/core_catalog/bindings/document.lm2#L108349)

  `URL` is a filename or URL. If if contains the substring "://", it is assumed to be a Legacy Extended IRI. Otherwise, it is treated as a filesystem path.

  **Result:** the xmlParserInput or NULL

  **Call shape [`xmlLoadExternalEntity`](../../docs/core_catalog/bindings/document.lm2#L108349):**

  ```lm2
  document\xml\libxml2\xmlLoadExternalEntity(input_URL input_ID input_ctxt)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  `publicId` is an optional XML public ID, typically from a doctype
  declaration. It is used for catalog lookups.

  If catalog lookup is enabled (default is yes) and URL or ID are
  found in system or local XML catalogs, URL is replaced with the
  result. Then the following resource loaders will be called if
  they were registered (in order of precedence):

  - the resource loader set with #xmlCtxtSetResourceLoader
  - the global external entity loader set with
  #xmlSetExternalEntityLoader (without catalog resolution,
  deprecated)
  - the per-thread #xmlParserInputBufferCreateFilenameFunc set with
  #xmlParserInputBufferCreateFilenameDefault (deprecated)
  - the default loader which will return
  - the result from a matching global input callback set with
  #xmlRegisterInputCallbacks (deprecated)
  - a file opened from the filesystem, with automatic detection
  of compressed files if support is compiled in.

  </details>

  **C implementation:** [parserInternals.c:2743](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=en#line-2743)

  Source: [parserInternals.c:2712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=en#line-2712) · [parser.h:1679](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=en#line-1679) · [LMX adapter: document.lm2:108337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-108337)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_55a646d247e9f701).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNewEntity`](../../docs/core_catalog/bindings/document.lm2#L111708)

  Create a new entity.

  **Result:** a pointer to the entity or NULL in case of error

  **Call shape [`xmlNewEntity`](../../docs/core_catalog/bindings/document.lm2#L111708):**

  ```lm2
  document\xml\libxml2\xmlNewEntity(input_doc input_name input_type input_publicId input_systemId input_content)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Like #xmlAddDocEntity, but if `doc` is NULL or has no internal
  subset defined, an unlinked entity will be returned. It is then
  the responsibility of the caller to link it to the document later
  or free it when not needed anymore.

  </details>

  **C implementation:** [entities.c:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fentities.c&lang=en#line-396)

  Source: [entities.c:379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fentities.c&lang=en#line-379) · [entities.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fentities.h&lang=en#line-95) · [LMX adapter: document.lm2:111667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-111667)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_b8288f2312938b35).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNewEntityInputStream`](../../docs/core_catalog/bindings/document.lm2#L114165)

  Create a new input stream based on an xmlEntity

  **Result:** the new input stream or NULL

  **Call shape [`xmlNewEntityInputStream`](../../docs/core_catalog/bindings/document.lm2#L114165):**

  ```lm2
  document\xml\libxml2\xmlNewEntityInputStream(input_ctxt input_entity)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, do not use.

  </details>

  **C implementation:** [parserInternals.c:2224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=en#line-2224)

  Source: [parserInternals.c:2214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=en#line-2214) · [parserInternals.h:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FparserInternals.h&lang=en#line-302) · [LMX adapter: document.lm2:114156](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-114156)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_25c2ec0b3d246763).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNoNetExternalEntityLoader`](../../docs/core_catalog/bindings/document.lm2#L108333)

  A specific entity loader disabling network accesses, though still allowing local catalog accesses for resolution.

  **Result:** a new allocated xmlParserInput, or NULL.

  **Call shape [`xmlNoNetExternalEntityLoader`](../../docs/core_catalog/bindings/document.lm2#L108333):**

  ```lm2
  document\xml\libxml2\xmlNoNetExternalEntityLoader(input_URL input_ID input_ctxt)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Use XML_PARSE_NONET.

  </details>

  **C implementation:** [parserInternals.c:2582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=en#line-2582)

  Source: [parserInternals.c:2570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=en#line-2570) · [xmlIO.h:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxmlIO.h&lang=en#line-327) · [LMX adapter: document.lm2:108321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-108321)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_3d8ca4d26d8c24f2).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParseCtxtExternalEntity`](../../docs/core_catalog/bindings/document.lm2#L113922)

  Parse an external general entity within an existing parsing context An external general parsed entity is well-formed if it matches the production labeled extParsedEnt.

  **Result:** 0 if the entity is well formed, -1 in case of args problem and
  the parser error code otherwise

  **Call shape [`xmlParseCtxtExternalEntity`](../../docs/core_catalog/bindings/document.lm2#L113922):**

  ```lm2
  document\xml\libxml2\xmlParseCtxtExternalEntity(input_ctx input_URL input_ID input_lst)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  [78] extParsedEnt ::= TextDecl? content

  </details>

  **C implementation:** [parser.c:11920](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-11920)

  Source: [parser.c:11904](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-11904) · [parser.h:1584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=en#line-1584) · [LMX adapter: document.lm2:113908](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-113908)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_7005b4344002d76f).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParseEntity`](../../docs/core_catalog/bindings/document.lm2#L107863)

  Parse an XML external entity out of context and build a tree.

  **Result:** the resulting document tree

  **Call shape [`xmlParseEntity`](../../docs/core_catalog/bindings/document.lm2#L107863):**

  ```lm2
  document\xml\libxml2\xmlParseEntity(input_filename)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  [78] extParsedEnt ::= TextDecl? content

  This correspond to a "Well Balanced" chunk

  This function uses deprecated global variables to set parser options
  which default to XML_PARSE_NODICT.

  deprecated: Don't use.

  </details>

  **C implementation:** [parser.c:12390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-12390)

  Source: [parser.c:12373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-12373) · [parser.h:1520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=en#line-1520) · [LMX adapter: document.lm2:107849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-107849)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_2fa7c4468f174e5e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParseEntityDecl`](../../docs/core_catalog/bindings/document.lm2#L119156)

  Parse an entity declaration. Always consumes '<!'.

  **Call shape [`xmlParseEntityDecl`](../../docs/core_catalog/bindings/document.lm2#L119156):**

  ```lm2
  document\xml\libxml2\xmlParseEntityDecl(input_ctxt)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use.

  [70] EntityDecl ::= GEDecl | PEDecl

  [71] GEDecl ::= '<!ENTITY' S Name S EntityDef S? '>'

  [72] PEDecl ::= '<!ENTITY' S '%' S Name S PEDef S? '>'

  [73] EntityDef ::= EntityValue | (ExternalID NDataDecl?)

  [74] PEDef ::= EntityValue | ExternalID

  [76] NDataDecl ::= S 'NDATA' S Name

  [ VC: Notation Declared ]
  The Name must match the declared name of a notation.

  </details>

  **C implementation:** [parser.c:5447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-5447)

  Source: [parser.c:5423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-5423) · [parserInternals.h:377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FparserInternals.h&lang=en#line-377) · [LMX adapter: document.lm2:119102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-119102)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_6c2b4ead08016bf2).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParseEntityRef`](../../docs/core_catalog/bindings/document.lm2#L119392)

  **Result:** the xmlEntity if found, or NULL otherwise.

  **Call shape [`xmlParseEntityRef`](../../docs/core_catalog/bindings/document.lm2#L119392):**

  ```lm2
  document\xml\libxml2\xmlParseEntityRef(input_ctxt)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use.

  </details>

  **C implementation:** [parser.c:7530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-7530)

  Source: [parser.c:7523](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-7523) · [parserInternals.h:425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FparserInternals.h&lang=en#line-425) · [LMX adapter: document.lm2:119386](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-119386)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_fd9a566aff0f77f6).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParseEntityValue`](../../docs/core_catalog/bindings/document.lm2#L114030)

  Parse a value for ENTITY declarations

  **Result:** the EntityValue parsed with reference substituted or NULL

  **Call shape [`xmlParseEntityValue`](../../docs/core_catalog/bindings/document.lm2#L114030):**

  ```lm2
  document\xml\libxml2\xmlParseEntityValue(input_ctxt input_orig)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use.

  [9] EntityValue ::= '"' ([^%&"] | PEReference | Reference)* '"' |
  "'" ([^%&'] | PEReference | Reference)* "'"

  </details>

  **C implementation:** [parser.c:3647](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-3647)

  Source: [parser.c:3634](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-3634) · [parserInternals.h:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FparserInternals.h&lang=en#line-343) · [LMX adapter: document.lm2:114021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-114021)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_25173f0af46ddca3).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParseExternalEntity`](../../docs/core_catalog/bindings/document.lm2#L112234)

  Parse an external general entity An external general parsed entity is well-formed if it matches the production labeled extParsedEnt.

  **Result:** 0 if the entity is well formed, -1 in case of args problem and
  the parser error code otherwise

  **Call shape [`xmlParseExternalEntity`](../../docs/core_catalog/bindings/document.lm2#L112234):**

  ```lm2
  document\xml\libxml2\xmlParseExternalEntity(input_doc input_sax input_user_data input_depth input_URL input_ID input_lst)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function uses deprecated global variables to set parser options
  which default to XML_PARSE_NODICT.

  deprecated: Use #xmlParseCtxtExternalEntity.

  [78] extParsedEnt ::= TextDecl? content

  </details>

  **C implementation:** [parser.c:11973](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-11973)

  Source: [parser.c:11949](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-11949) · [parser.h:1575](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=en#line-1575) · [LMX adapter: document.lm2:112214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-112214)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_2f385bdecab13f9a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSAX2EntityDecl`](../../docs/core_catalog/bindings/document.lm2#L109439)

  An entity definition has been parsed

  **Call shape [`xmlSAX2EntityDecl`](../../docs/core_catalog/bindings/document.lm2#L109439):**

  ```lm2
  document\xml\libxml2\xmlSAX2EntityDecl(input_ctx input_name input_type input_publicId input_systemId input_content)
  ```

  **C implementation:** [SAX2.c:520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=en#line-520)

  Source: [SAX2.c:509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=en#line-509) · [SAX2.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FSAX2.h&lang=en#line-66) · [LMX adapter: document.lm2:109424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-109424)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_8f41acc9cb9c62fc).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Simple API for XML](https://en.wikipedia.org/wiki/Simple_API_for_XML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSAX2GetEntity`](../../docs/core_catalog/bindings/document.lm2#L109345)

  Get an entity by name

  **Result:** the xmlEntity if found.

  **Call shape [`xmlSAX2GetEntity`](../../docs/core_catalog/bindings/document.lm2#L109345):**

  ```lm2
  document\xml\libxml2\xmlSAX2GetEntity(input_ctx input_name)
  ```

  **C implementation:** [SAX2.c:453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=en#line-453)

  Source: [SAX2.c:445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=en#line-445) · [SAX2.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FSAX2.h&lang=en#line-55) · [LMX adapter: document.lm2:109336](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-109336)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_57ec6985ef5a6228).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Simple API for XML](https://en.wikipedia.org/wiki/Simple_API_for_XML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSAX2GetParameterEntity`](../../docs/core_catalog/bindings/document.lm2#L109353)

  Get a parameter entity by name

  **Result:** the xmlEntity if found.

  **Call shape [`xmlSAX2GetParameterEntity`](../../docs/core_catalog/bindings/document.lm2#L109353):**

  ```lm2
  document\xml\libxml2\xmlSAX2GetParameterEntity(input_ctx input_name)
  ```

  **C implementation:** [SAX2.c:497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=en#line-497)

  Source: [SAX2.c:489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=en#line-489) · [SAX2.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FSAX2.h&lang=en#line-58) · [LMX adapter: document.lm2:109336](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-109336)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_1c9353fee3578c16).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Simple API for XML](https://en.wikipedia.org/wiki/Simple_API_for_XML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSAX2ResolveEntity`](../../docs/core_catalog/bindings/document.lm2#L109486)

  This is only used to load DTDs. The preferred way to install custom resolvers is #xmlCtxtSetResourceLoader.

  **Result:** a parser input.

  **Call shape [`xmlSAX2ResolveEntity`](../../docs/core_catalog/bindings/document.lm2#L109486):**

  ```lm2
  document\xml\libxml2\xmlSAX2ResolveEntity(input_ctx input_publicId input_systemId)
  ```

  **C implementation:** [SAX2.c:394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=en#line-394)

  Source: [SAX2.c:384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=en#line-384) · [SAX2.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FSAX2.h&lang=en#line-61) · [LMX adapter: document.lm2:109475](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-109475)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_051e20c268cda768).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Simple API for XML](https://en.wikipedia.org/wiki/Simple_API_for_XML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSAX2UnparsedEntityDecl`](../../docs/core_catalog/bindings/document.lm2#L109614)

  What to do when an unparsed entity declaration is parsed

  **Call shape [`xmlSAX2UnparsedEntityDecl`](../../docs/core_catalog/bindings/document.lm2#L109614):**

  ```lm2
  document\xml\libxml2\xmlSAX2UnparsedEntityDecl(input_ctx input_name input_publicId input_systemId input_notationName)
  ```

  **C implementation:** [SAX2.c:766](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=en#line-766)

  Source: [SAX2.c:756](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=en#line-756) · [SAX2.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FSAX2.h&lang=en#line-91) · [LMX adapter: document.lm2:109601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-109601)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_a1b34fa161afb3f9).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Simple API for XML](https://en.wikipedia.org/wiki/Simple_API_for_XML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSAXParseEntity`](../../docs/core_catalog/bindings/document.lm2#L114688)

  Parse an XML external entity out of context and build a tree. It use the given SAX function block to handle the parsing callback. If sax is NULL, fallback to the default DOM tree building routines.

  **Result:** the resulting document tree

  **Call shape [`xmlSAXParseEntity`](../../docs/core_catalog/bindings/document.lm2#L114688):**

  ```lm2
  document\xml\libxml2\xmlSAXParseEntity(input_sax input_filename)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Don't use.

  [78] extParsedEnt ::= TextDecl? content

  This correspond to a "Well Balanced" chunk

  This function uses deprecated global variables to set parser options
  which default to XML_PARSE_NODICT.

  </details>

  **C implementation:** [parser.c:12341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-12341)

  Source: [parser.c:12321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-12321) · [parser.h:1516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=en#line-1516) · [LMX adapter: document.lm2:114678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-114678)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_081fb6d8c61f1944).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Simple API for XML](https://en.wikipedia.org/wiki/Simple_API_for_XML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSetExternalEntityLoader`](../../docs/core_catalog/bindings/document.lm2#L120979)

  External entities handling actually implemented in xmlIO.

  **Call shape [`xmlSetExternalEntityLoader`](../../docs/core_catalog/bindings/document.lm2#L120979):**

  ```lm2
  document\xml\libxml2\xmlSetExternalEntityLoader(input_f)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Changes the default external entity resolver function for the
  application.

  deprecated: This is a global setting and not thread-safe. Use
  #xmlCtxtSetResourceLoader or similar functions.

  </details>

  **C implementation:** [parserInternals.c:2616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=en#line-2616)

  Source: [parserInternals.c:2606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=en#line-2606) · [parser.h:1670](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=en#line-1670) · [LMX adapter: document.lm2:120974](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-120974)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_2496e55456346fad).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlStringDecodeEntities`](../../docs/core_catalog/bindings/document.lm2#L113888)

  **Call shape [`xmlStringDecodeEntities`](../../docs/core_catalog/bindings/document.lm2#L113888):**

  ```lm2
  document\xml\libxml2\xmlStringDecodeEntities(input_ctxt input_str input_what input_end input_end2 input_end3)
  ```

  **C implementation:** [parser.c:2823](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-2823)

  Source: [parserInternals.h:490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FparserInternals.h&lang=en#line-490) · [LMX adapter: document.lm2:113872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-113872) · [parserInternals.h:493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FparserInternals.h&lang=en#line-493) · [LMX adapter: document.lm2:113872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-113872)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_963e1e2115358ba5).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlStringLenDecodeEntities`](../../docs/core_catalog/bindings/document.lm2#L113867)

  **Call shape [`xmlStringLenDecodeEntities`](../../docs/core_catalog/bindings/document.lm2#L113867):**

  ```lm2
  document\xml\libxml2\xmlStringLenDecodeEntities(input_ctxt input_str input_len input_what input_end input_end2 input_end3)
  ```

  **C implementation:** [parser.c:2797](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-2797)

  Source: [parserInternals.h:501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FparserInternals.h&lang=en#line-501) · [LMX adapter: document.lm2:113849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-113849)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_a1ff2af3a272d8f4).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSubstituteEntitiesDefault`](../../docs/core_catalog/bindings/document.lm2#L108165)

  Set and return the previous value for default entity support.

  **Result:** the last value for 0 for no substitution, 1 for substitution.

  **Call shape [`xmlSubstituteEntitiesDefault`](../../docs/core_catalog/bindings/document.lm2#L108165):**

  ```lm2
  document\xml\libxml2\xmlSubstituteEntitiesDefault(input_val)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Use the modern options API with XML_PARSE_NOENT.

  </details>

  **C implementation:** [parserInternals.c:3714](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=en#line-3714)

  Source: [parserInternals.c:3704](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=en#line-3704) · [parser.h:1415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=en#line-1415) · [LMX adapter: document.lm2:108146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-108146)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_0000c583b0508da9).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlThrDefSubstituteEntitiesDefaultValue`](../../docs/core_catalog/bindings/document.lm2#L108131)

  Set per-thread default value.

  **Result:** the old value

  **Call shape [`xmlThrDefSubstituteEntitiesDefaultValue`](../../docs/core_catalog/bindings/document.lm2#L108131):**

  ```lm2
  document\xml\libxml2\xmlThrDefSubstituteEntitiesDefaultValue(input_v)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Use xmlParserOption XML_PARSE_NOENT.

  </details>

  **C implementation:** [globals.c:1052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fglobals.c&lang=en#line-1052)

  Source: [globals.c:1044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fglobals.c&lang=en#line-1044) · [parser.h:1429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=en#line-1429) · [LMX adapter: document.lm2:108070](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-108070)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_2f7145269d39e963).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

### XInclude and links

| Arguments | Meaning and use |
| --- | --- |
| `ctxt`, `doc`, `node` | A processing context, reader/writer or the document/node acted on. The context retains settings and state between calls. |
| `doc`, `flags`, `tree`, `data`, `handler`, `node`, `func`, `loader` | The document/subtree for XInclude, processing flags and a loader with user data. Loader returns input for an external document. |

- [`document\xml\xlinkGetDefaultDetect`](../../docs/core_catalog/bindings/document.lm2#L116962)

  The default detection routine, can be overridden, they call the default detection callbacks.

  **Result:** the current function or NULL;

  **Call shape [`xlinkGetDefaultDetect`](../../docs/core_catalog/bindings/document.lm2#L116962):**

  ```lm2
  document\xml\libxml2\xlinkGetDefaultDetect()
  ```

  <a id="worked-capi_2276a243e749ca88"></a>
  **LMX example · `xlinkGetDefaultDetect`**

  Collect the inputs of `xlinkGetDefaultDetect` in one method description.

  ```lm2
  ReadXlinkGetDefaultDetect:
      return: document\xml\libxml2\XML_DEPRECATED_xlinkNodeDetectFunc
      run:
          return: document\xml\libxml2\xlinkGetDefaultDetect()
  ```

  Calling `run` yields a `XML_DEPRECATED_xlinkNodeDetectFunc` value that another method of the same input type can receive.

  <details>
  <summary>Details from the library documentation</summary>

  Get the default xlink detection routine

  deprecated: Don't use.

  </details>

  **C implementation:** [xlink.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxlink.c&lang=en#line-69)

  Source: [xlink.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxlink.c&lang=en#line-61) · [xlink.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxlink.h&lang=en#line-161) · [LMX adapter: document.lm2:116955](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-116955)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_2276a243e749ca88).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xlinkGetDefaultHandler`](../../docs/core_catalog/bindings/document.lm2#L117021)

  Routines to set/get the default handlers.

  **Result:** the current xlinkHandler value.

  **Call shape [`xlinkGetDefaultHandler`](../../docs/core_catalog/bindings/document.lm2#L117021):**

  ```lm2
  document\xml\libxml2\xlinkGetDefaultHandler()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Get the default xlink handler.

  deprecated: Don't use.

  </details>

  **C implementation:** [xlink.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxlink.c&lang=en#line-44)

  Source: [xlink.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxlink.c&lang=en#line-36) · [xlink.h:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxlink.h&lang=en#line-173) · [LMX adapter: document.lm2:117014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-117014)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_f13928b393602cf7).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xlinkIsLink`](../../docs/core_catalog/bindings/document.lm2#L111931)

  Link detection module itself.

  **Result:** the xlinkType of the node (XLINK_TYPE_NONE if there is no
  link detected.

  **Call shape [`xlinkIsLink`](../../docs/core_catalog/bindings/document.lm2#L111931):**

  ```lm2
  document\xml\libxml2\xlinkIsLink(input_doc input_node)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Check whether the given node carries the attributes needed
  to be a link element (or is one of the linking elements issued
  from the (X)HTML DtDs).
  This routine don't try to do full checking of the link validity
  but tries to detect and return the appropriate link type.

  deprecated: The XLink code was never finished.

  </details>

  **C implementation:** [xlink.c:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxlink.c&lang=en#line-107)

  Source: [xlink.c:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxlink.c&lang=en#line-92) · [xlink.h:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxlink.h&lang=en#line-183) · [LMX adapter: document.lm2:111922](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-111922)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_6fb82afcdc6cd20c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xlinkSetDefaultDetect`](../../docs/core_catalog/bindings/document.lm2#L120482)

  Set the default xlink detection routine

  **Call shape [`xlinkSetDefaultDetect`](../../docs/core_catalog/bindings/document.lm2#L120482):**

  ```lm2
  document\xml\libxml2\xlinkSetDefaultDetect(input_func)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Don't use.

  </details>

  **C implementation:** [xlink.c:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxlink.c&lang=en#line-81)

  Source: [xlink.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxlink.c&lang=en#line-73) · [xlink.h:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxlink.h&lang=en#line-171) · [LMX adapter: document.lm2:120476](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-120476)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_474f7490d29d38f2).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xlinkSetDefaultHandler`](../../docs/core_catalog/bindings/document.lm2#L118122)

  Set the default xlink handlers

  **Call shape [`xlinkSetDefaultHandler`](../../docs/core_catalog/bindings/document.lm2#L118122):**

  ```lm2
  document\xml\libxml2\xlinkSetDefaultHandler(input_handler)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Don't use.

  </details>

  **C implementation:** [xlink.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxlink.c&lang=en#line-57)

  Source: [xlink.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxlink.c&lang=en#line-49) · [xlink.h:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxlink.h&lang=en#line-181) · [LMX adapter: document.lm2:118116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-118116)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_36d9fc72e660c58d).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlEncodeSpecialChars`](../../docs/core_catalog/bindings/document.lm2#L110171)

  **Call shape [`xmlEncodeSpecialChars`](../../docs/core_catalog/bindings/document.lm2#L110171):**

  ```lm2
  document\xml\libxml2\xmlEncodeSpecialChars(input_doc input_input)
  ```

  **C implementation:** [entities.c:548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fentities.c&lang=en#line-548)

  Source: [entities.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fentities.h&lang=en#line-141) · [LMX adapter: document.lm2:110164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-110164)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_33d3379b2bfc2fb2).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlXIncludeFreeContext`](../../docs/core_catalog/bindings/document.lm2#L120355)

  Free an XInclude context

  **Call shape [`xmlXIncludeFreeContext`](../../docs/core_catalog/bindings/document.lm2#L120355):**

  ```lm2
  document\xml\libxml2\xmlXIncludeFreeContext(input_ctxt)
  ```

  **C implementation:** [xinclude.c:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxinclude.c&lang=en#line-281)

  Source: [xinclude.c:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxinclude.c&lang=en#line-275) · [xinclude.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxinclude.h&lang=en#line-112) · [LMX adapter: document.lm2:120350](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-120350)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_7afb7be9afdb3b06).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlXIncludeGetLastError`](../../docs/core_catalog/bindings/document.lm2#L120346)

  **Result:** the last error code.

  **Call shape [`xmlXIncludeGetLastError`](../../docs/core_catalog/bindings/document.lm2#L120346):**

  ```lm2
  document\xml\libxml2\xmlXIncludeGetLastError(input_ctxt)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: 2.13.0

  </details>

  **C implementation:** [xinclude.c:1978](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxinclude.c&lang=en#line-1978)

  Source: [xinclude.c:1971](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxinclude.c&lang=en#line-1971) · [xinclude.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxinclude.h&lang=en#line-110) · [LMX adapter: document.lm2:120340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-120340)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_64ba0307348ee735).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlXIncludeNewContext`](../../docs/core_catalog/bindings/document.lm2#L118449)

  contextual processing

  **Result:** the new set

  **Call shape [`xmlXIncludeNewContext`](../../docs/core_catalog/bindings/document.lm2#L118449):**

  ```lm2
  document\xml\libxml2\xmlXIncludeNewContext(input_doc)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Creates a new XInclude context

  </details>

  **C implementation:** [xinclude.c:258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxinclude.c&lang=en#line-258)

  Source: [xinclude.c:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxinclude.c&lang=en#line-251) · [xinclude.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxinclude.h&lang=en#line-93) · [LMX adapter: document.lm2:118442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-118442)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_b1f76d10f91fca44).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlXIncludeProcess`](../../docs/core_catalog/bindings/document.lm2#L118416)

  standalone processing

  **Result:** 0 if no substitution were done, -1 if some processing failed
  or the number of substitutions done.

  **Call shape [`xmlXIncludeProcess`](../../docs/core_catalog/bindings/document.lm2#L118416):**

  ```lm2
  document\xml\libxml2\xmlXIncludeProcess(input_doc)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Implement the XInclude substitution on the XML document `doc`

  </details>

  **C implementation:** [xinclude.c:2126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxinclude.c&lang=en#line-2126)

  Source: [xinclude.c:2118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxinclude.c&lang=en#line-2118) · [xinclude.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxinclude.h&lang=en#line-72) · [LMX adapter: document.lm2:118409](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-118409)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_fe3a5f8bf493eb1d).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlXIncludeProcessFlags`](../../docs/core_catalog/bindings/document.lm2#L111469)

  Implement the XInclude substitution on the XML document `doc`

  **Result:** 0 if no substitution were done, -1 if some processing failed
  or the number of substitutions done.

  **Call shape [`xmlXIncludeProcessFlags`](../../docs/core_catalog/bindings/document.lm2#L111469):**

  ```lm2
  document\xml\libxml2\xmlXIncludeProcessFlags(input_doc input_flags)
  ```

  **C implementation:** [xinclude.c:2114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxinclude.c&lang=en#line-2114)

  Source: [xinclude.c:2105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxinclude.c&lang=en#line-2105) · [xinclude.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxinclude.h&lang=en#line-78) · [LMX adapter: document.lm2:111460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-111460)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_54f835528add937a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlXIncludeProcessFlagsData`](../../docs/core_catalog/bindings/document.lm2#L111510)

  Implement the XInclude substitution on the XML document `doc`

  **Result:** 0 if no substitution were done, -1 if some processing failed
  or the number of substitutions done.

  **Call shape [`xmlXIncludeProcessFlagsData`](../../docs/core_catalog/bindings/document.lm2#L111510):**

  ```lm2
  document\xml\libxml2\xmlXIncludeProcessFlagsData(input_doc input_flags input_data)
  ```

  **C implementation:** [xinclude.c:2094](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxinclude.c&lang=en#line-2094)

  Source: [xinclude.c:2083](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxinclude.c&lang=en#line-2083) · [xinclude.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxinclude.h&lang=en#line-81) · [LMX adapter: document.lm2:111498](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-111498)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_804314a11c15a16a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlXIncludeProcessNode`](../../docs/core_catalog/bindings/document.lm2#L116556)

  Implement the XInclude substitution for the given subtree reusing the information and data coming from the given context.

  **Result:** 0 if no substitution were done, -1 if some processing failed
  or the number of substitutions done.

  **Call shape [`xmlXIncludeProcessNode`](../../docs/core_catalog/bindings/document.lm2#L116556):**

  ```lm2
  document\xml\libxml2\xmlXIncludeProcessNode(input_ctxt input_tree)
  ```

  **C implementation:** [xinclude.c:2180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxinclude.c&lang=en#line-2180)

  Source: [xinclude.c:2170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxinclude.c&lang=en#line-2170) · [xinclude.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxinclude.h&lang=en#line-114) · [LMX adapter: document.lm2:116546](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-116546)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_0ca24df80b2efd99).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlXIncludeProcessTree`](../../docs/core_catalog/bindings/document.lm2#L118933)

  Implement the XInclude substitution for the given subtree

  **Result:** 0 if no substitution were done, -1 if some processing failed
  or the number of substitutions done.

  **Call shape [`xmlXIncludeProcessTree`](../../docs/core_catalog/bindings/document.lm2#L118933):**

  ```lm2
  document\xml\libxml2\xmlXIncludeProcessTree(input_tree)
  ```

  **C implementation:** [xinclude.c:2166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxinclude.c&lang=en#line-2166)

  Source: [xinclude.c:2158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxinclude.c&lang=en#line-2158) · [xinclude.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxinclude.h&lang=en#line-89) · [LMX adapter: document.lm2:118926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-118926)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_09be2b1e7c486444).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlXIncludeProcessTreeFlags`](../../docs/core_catalog/bindings/document.lm2#L113042)

  Implement the XInclude substitution for the given subtree

  **Result:** 0 if no substitution were done, -1 if some processing failed
  or the number of substitutions done.

  **Call shape [`xmlXIncludeProcessTreeFlags`](../../docs/core_catalog/bindings/document.lm2#L113042):**

  ```lm2
  document\xml\libxml2\xmlXIncludeProcessTreeFlags(input_tree input_flags)
  ```

  **C implementation:** [xinclude.c:2139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxinclude.c&lang=en#line-2139)

  Source: [xinclude.c:2130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxinclude.c&lang=en#line-2130) · [xinclude.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxinclude.h&lang=en#line-91) · [LMX adapter: document.lm2:113033](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-113033)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_bb00ba9e08a6f1dd).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlXIncludeProcessTreeFlagsData`](../../docs/core_catalog/bindings/document.lm2#L113059)

  Implement the XInclude substitution on the XML node `tree`

  **Result:** 0 if no substitution were done, -1 if some processing failed
  or the number of substitutions done.

  **Call shape [`xmlXIncludeProcessTreeFlagsData`](../../docs/core_catalog/bindings/document.lm2#L113059):**

  ```lm2
  document\xml\libxml2\xmlXIncludeProcessTreeFlagsData(input_tree input_flags input_data)
  ```

  **C implementation:** [xinclude.c:2062](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxinclude.c&lang=en#line-2062)

  Source: [xinclude.c:2050](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxinclude.c&lang=en#line-2050) · [xinclude.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxinclude.h&lang=en#line-85) · [LMX adapter: document.lm2:113047](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-113047)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_3cde7367f71fb5ab).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlXIncludeSetErrorHandler`](../../docs/core_catalog/bindings/document.lm2#L116585)

  Register a callback function that will be called on errors and warnings. If handler is NULL, the error handler will be deactivated.

  **Call shape [`xmlXIncludeSetErrorHandler`](../../docs/core_catalog/bindings/document.lm2#L116585):**

  ```lm2
  document\xml\libxml2\xmlXIncludeSetErrorHandler(input_ctxt input_handler input_data)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: 2.13.0

  </details>

  **C implementation:** [xinclude.c:1994](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxinclude.c&lang=en#line-1994)

  Source: [xinclude.c:1984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxinclude.c&lang=en#line-1984) · [xinclude.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxinclude.h&lang=en#line-102) · [LMX adapter: document.lm2:116575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-116575)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_25211cfa64b2d51d).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlXIncludeSetFlags`](../../docs/core_catalog/bindings/document.lm2#L116541)

  Set the flags used for further processing of XML resources.

  **Result:** 0 in case of success and -1 in case of error.

  **Call shape [`xmlXIncludeSetFlags`](../../docs/core_catalog/bindings/document.lm2#L116541):**

  ```lm2
  document\xml\libxml2\xmlXIncludeSetFlags(input_ctxt input_flags)
  ```

  **C implementation:** [xinclude.c:2028](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxinclude.c&lang=en#line-2028)

  Source: [xinclude.c:2020](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxinclude.c&lang=en#line-2020) · [xinclude.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxinclude.h&lang=en#line-99) · [LMX adapter: document.lm2:116532](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-116532)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_ad6a8e4b00b6af49).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlXIncludeSetResourceLoader`](../../docs/core_catalog/bindings/document.lm2#L116570)

  Register a callback function that will be called to load included documents.

  **Call shape [`xmlXIncludeSetResourceLoader`](../../docs/core_catalog/bindings/document.lm2#L116570):**

  ```lm2
  document\xml\libxml2\xmlXIncludeSetResourceLoader(input_ctxt input_loader input_data)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: 2.14.0

  </details>

  **C implementation:** [xinclude.c:2012](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxinclude.c&lang=en#line-2012)

  Source: [xinclude.c:2002](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxinclude.c&lang=en#line-2002) · [xinclude.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxinclude.h&lang=en#line-106) · [LMX adapter: document.lm2:116561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-116561)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_90b0d45d45b785d7).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

[All operator groups](../operators.en.md) · [XML documents](document-xml.en.md)
