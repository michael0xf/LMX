# Data schemas

Data schemas — the libxml2 library.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\schema`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| libxml2 | [Help](../../docs/core_catalog/bindings/scientific_formats_libxml2.help.lm2) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L103196) | XML parsing, creation and editing, XPath queries and document validation. |

## Contents

- [Schema parsing and preparation](#purpose-parsing)
- [Document and value validation](#purpose-validation)
- [Types and constraints](#purpose-types)
- [Contexts and diagnostics](#purpose-resources)

<a id="purpose-parsing"></a>
## Schema parsing and preparation

First parse an XSD, Relax NG or Schematron schema. Use the compiled description to validate documents; release parsing context and schema separately.

| Arguments | Meaning and use |
| --- | --- |
| `ctxt`, `ctx`, `doc` | A processing context, reader/writer or the document/node acted on. The context retains settings and state between calls. |
| `URL`, `buffer`, `size` | A file/URI, descriptor or source-byte chunk with its length. Encoding sets the encoding, options the parse mode, and terminate completes a push stream. |
| `err`, `warn`, `serror` | SAX and I/O callbacks with user state. Err/warn/serror receives diagnostics; ioread/ioclose services the opened source. |

- [`document\schema\xmlRelaxNGFreeParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L104205)

  Free the resources associated to the schema parser context

  **Call shape [`xmlRelaxNGFreeParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L104205):**

  ```lm2
  document\schema\libxml2\xmlRelaxNGFreeParserCtxt(input_ctxt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [relaxng.c:6640](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Frelaxng.c&lang=en#line-6640)

  Source: [relaxng.c:6634](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/relaxng.c#L6634) · [relaxng.h:144](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/relaxng.h#L144)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_edd43ea7ef1285a4).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: RELAX NG](https://en.wikipedia.org/wiki/RELAX_NG) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlRelaxNGGetParserErrors`](../../docs/core_catalog/bindings/document.lm2#L103347)

  Get the callback information used to handle errors for a validation context

  **Result:** -1 in case of failure, 0 otherwise.

  **Call shape [`xmlRelaxNGGetParserErrors`](../../docs/core_catalog/bindings/document.lm2#L103347):**

  ```lm2
  document\schema\libxml2\xmlRelaxNGGetParserErrors(input_ctxt input_err input_warn input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [relaxng.c:7463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Frelaxng.c&lang=en#line-7463)

  Source: [relaxng.c:7453](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/relaxng.c#L7453) · [relaxng.h:151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/relaxng.h#L151)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_8db008324cb2a3c0).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: RELAX NG](https://en.wikipedia.org/wiki/RELAX_NG) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlRelaxNGNewDocParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L104138)

  Create an XML RelaxNGs parser context for that document. Note: since the process of compiling a RelaxNG schemas modifies the document, the `doc` parameter is duplicated internally.

  **Result:** the parser context or NULL in case of error

  **Call shape [`xmlRelaxNGNewDocParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L104138):**

  ```lm2
  document\schema\libxml2\xmlRelaxNGNewDocParserCtxt(input_doc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [relaxng.c:6609](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Frelaxng.c&lang=en#line-6609)

  Source: [relaxng.c:6600](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/relaxng.c#L6600) · [relaxng.h:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/relaxng.h#L133)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_0551e56f3ba54824).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: RELAX NG](https://en.wikipedia.org/wiki/RELAX_NG) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlRelaxNGNewMemParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L103272)

  Create an XML RelaxNGs parse context for that memory buffer expected to contain an XML RelaxNGs file.

  **Result:** the parser context or NULL in case of error

  **Call shape [`xmlRelaxNGNewMemParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L103272):**

  ```lm2
  document\schema\libxml2\xmlRelaxNGNewMemParserCtxt(input_buffer input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [relaxng.c:6581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Frelaxng.c&lang=en#line-6581)

  Source: [relaxng.c:6572](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/relaxng.c#L6572) · [relaxng.h:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/relaxng.h#L130)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_f6645ef65b26f497).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: RELAX NG](https://en.wikipedia.org/wiki/RELAX_NG) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlRelaxNGNewParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L103216)

  Interfaces for parsing.

  **Result:** the parser context or NULL in case of error

  **Call shape [`xmlRelaxNGNewParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L103216):**

  ```lm2
  document\schema\libxml2\xmlRelaxNGNewParserCtxt(input_URL)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [relaxng.c:6554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Frelaxng.c&lang=en#line-6554)

  Source: [relaxng.c:6546](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/relaxng.c#L6546) · [relaxng.h:124](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/relaxng.h#L124)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_21c9de437ebed88d).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: RELAX NG](https://en.wikipedia.org/wiki/RELAX_NG) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlRelaxNGParse`](../../docs/core_catalog/bindings/document.lm2#L104196)

  parse a schema definition resource and build an internal XML Schema structure which can be used to validate instances.

  **Result:** the internal XML RelaxNG structure built from the resource or
  NULL in case of error

  **Call shape [`xmlRelaxNGParse`](../../docs/core_catalog/bindings/document.lm2#L104196):**

  ```lm2
  document\schema\libxml2\xmlRelaxNGParse(input_ctxt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [relaxng.c:7282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Frelaxng.c&lang=en#line-7282)

  Source: [relaxng.c:7273](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/relaxng.c#L7273) · [relaxng.h:165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/relaxng.h#L165)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_47138d3e34286d41).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: RELAX NG](https://en.wikipedia.org/wiki/RELAX_NG) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlRelaxNGSetParserErrors`](../../docs/core_catalog/bindings/document.lm2#L103363)

  Set the callback functions used to handle errors for a validation context

  **Call shape [`xmlRelaxNGSetParserErrors`](../../docs/core_catalog/bindings/document.lm2#L103363):**

  ```lm2
  document\schema\libxml2\xmlRelaxNGSetParserErrors(input_ctxt input_err input_warn input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [relaxng.c:7441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Frelaxng.c&lang=en#line-7441)

  Source: [relaxng.c:7430](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/relaxng.c#L7430) · [relaxng.h:146](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/relaxng.h#L146)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_4299551a5cb74018).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: RELAX NG](https://en.wikipedia.org/wiki/RELAX_NG) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlRelaxNGSetParserStructuredErrors`](../../docs/core_catalog/bindings/document.lm2#L103391)

  Set the callback functions used to handle errors for a parsing context

  **Call shape [`xmlRelaxNGSetParserStructuredErrors`](../../docs/core_catalog/bindings/document.lm2#L103391):**

  ```lm2
  document\schema\libxml2\xmlRelaxNGSetParserStructuredErrors(input_ctxt input_serror input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [relaxng.c:7486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Frelaxng.c&lang=en#line-7486)

  Source: [relaxng.c:7478](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/relaxng.c#L7478) · [relaxng.h:156](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/relaxng.h#L156)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_0593ebda47c1f648).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: RELAX NG](https://en.wikipedia.org/wiki/RELAX_NG) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaFreeParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L104285)

  Free the resources associated to the schema parser context

  **Call shape [`xmlSchemaFreeParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L104285):**

  ```lm2
  document\schema\libxml2\xmlSchemaFreeParserCtxt(input_ctxt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlschemas.c:12242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=en#line-12242)

  Source: [xmlschemas.c:12236](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemas.c#L12236) · [xmlschemas.h:143](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemas.h#L143)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_52b9a0ead090de78).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: XML Schema (W3C)](https://en.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaGetParserErrors`](../../docs/core_catalog/bindings/document.lm2#L103596)

  Get the callback information used to handle errors for a parser context

  **Result:** -1 in case of failure, 0 otherwise

  **Call shape [`xmlSchemaGetParserErrors`](../../docs/core_catalog/bindings/document.lm2#L103596):**

  ```lm2
  document\schema\libxml2\xmlSchemaGetParserErrors(input_ctxt input_err input_warn input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlschemas.c:21033](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=en#line-21033)

  Source: [xmlschemas.c:21023](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemas.c#L21023) · [xmlschemas.h:154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemas.h#L154)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_ea587561a2aedd12).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML Schema (W3C)](https://en.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaNewDocParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L104150)

  Create an XML Schemas parse context for that document. NB. The document may be modified during the parsing process.

  **Result:** the parser context or NULL in case of error

  **Call shape [`xmlSchemaNewDocParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L104150):**

  ```lm2
  document\schema\libxml2\xmlSchemaNewDocParserCtxt(input_doc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlschemas.c:12219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=en#line-12219)

  Source: [xmlschemas.c:12211](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemas.c#L12211) · [xmlschemas.h:141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemas.h#L141)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_582cd48b867da6e4).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: XML Schema (W3C)](https://en.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaNewMemParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L103285)

  Create an XML Schemas parse context for that memory buffer expected to contain an XML Schemas file.

  **Result:** the parser context or NULL in case of error

  **Call shape [`xmlSchemaNewMemParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L103285):**

  ```lm2
  document\schema\libxml2\xmlSchemaNewMemParserCtxt(input_buffer input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlschemas.c:12196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=en#line-12196)

  Source: [xmlschemas.c:12187](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemas.c#L12187) · [xmlschemas.h:138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemas.h#L138)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_ac08c67f344d354b).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: XML Schema (W3C)](https://en.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaNewParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L103227)

  Interfaces for parsing.

  **Result:** the parser context or NULL in case of error

  **Call shape [`xmlSchemaNewParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L103227):**

  ```lm2
  document\schema\libxml2\xmlSchemaNewParserCtxt(input_URL)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlschemas.c:12172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=en#line-12172)

  Source: [xmlschemas.c:12164](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemas.c#L12164) · [xmlschemas.h:132](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemas.h#L132)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_842bab1cdfd8ee65).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: XML Schema (W3C)](https://en.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaParse`](../../docs/core_catalog/bindings/document.lm2#L104276)

  parse a schema definition resource and build an internal XML Schema structure which can be used to validate instances.

  **Result:** the internal XML Schema structure built from the resource or
  NULL in case of error

  **Call shape [`xmlSchemaParse`](../../docs/core_catalog/bindings/document.lm2#L104276):**

  ```lm2
  document\schema\libxml2\xmlSchemaParse(input_ctxt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlschemas.c:20865](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=en#line-20865)

  Source: [xmlschemas.c:20856](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemas.c#L20856) · [xmlschemas.h:166](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemas.h#L166)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_d5b2f33b6dda9c70).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML Schema (W3C)](https://en.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaSetParserErrors`](../../docs/core_catalog/bindings/document.lm2#L103626)

  Set the callback functions used to handle errors for a validation context

  **Call shape [`xmlSchemaSetParserErrors`](../../docs/core_catalog/bindings/document.lm2#L103626):**

  ```lm2
  document\schema\libxml2\xmlSchemaSetParserErrors(input_ctxt input_err input_warn input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlschemas.c:20990](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=en#line-20990)

  Source: [xmlschemas.c:20979](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemas.c#L20979) · [xmlschemas.h:145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemas.h#L145)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_57ff95941479e884).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML Schema (W3C)](https://en.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaSetParserStructuredErrors`](../../docs/core_catalog/bindings/document.lm2#L103640)

  Set the structured error callback

  **Call shape [`xmlSchemaSetParserStructuredErrors`](../../docs/core_catalog/bindings/document.lm2#L103640):**

  ```lm2
  document\schema\libxml2\xmlSchemaSetParserStructuredErrors(input_ctxt input_serror input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlschemas.c:21011](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=en#line-21011)

  Source: [xmlschemas.c:21003](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemas.c#L21003) · [xmlschemas.h:150](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemas.h#L150)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_36350cdd71c80319).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML Schema (W3C)](https://en.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaValidCtxtGetParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L104441)

  allow access to the parser context of the schema validation context

  **Result:** the parser context of the schema validation context or NULL
  in case of error.

  **Call shape [`xmlSchemaValidCtxtGetParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L104441):**

  ```lm2
  document\schema\libxml2\xmlSchemaValidCtxtGetParserCtxt(input_ctxt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlschemas.c:28485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=en#line-28485)

  Source: [xmlschemas.c:28477](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemas.c#L28477) · [xmlschemas.h:222](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemas.h#L222)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_f5e012e8fa0c6a46).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML Schema (W3C)](https://en.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchematronFreeParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L104494)

  Free the resources associated to the schema parser context

  **Call shape [`xmlSchematronFreeParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L104494):**

  ```lm2
  document\schema\libxml2\xmlSchematronFreeParserCtxt(input_ctxt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [schematron.c:742](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fschematron.c&lang=en#line-742)

  Source: [schematron.c:736](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/schematron.c#L736) · [schematron.h:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/schematron.h#L89)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_45b81e7f32ba115a).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Schematron](https://en.wikipedia.org/wiki/Schematron) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchematronNewDocParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L104162)

  Create an XML Schematrons parse context for that document. NB. The document may be modified during the parsing process.

  **Result:** the parser context or NULL in case of error

  **Call shape [`xmlSchematronNewDocParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L104162):**

  ```lm2
  document\schema\libxml2\xmlSchematronNewDocParserCtxt(input_doc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [schematron.c:707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fschematron.c&lang=en#line-707)

  Source: [schematron.c:699](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/schematron.c#L699) · [schematron.h:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/schematron.h#L87)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_a529afd5db21dcb3).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Schematron](https://en.wikipedia.org/wiki/Schematron) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchematronNewMemParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L103298)

  Create an XML Schematrons parse context for that memory buffer expected to contain an XML Schematrons file.

  **Result:** the parser context or NULL in case of error

  **Call shape [`xmlSchematronNewMemParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L103298):**

  ```lm2
  document\schema\libxml2\xmlSchematronNewMemParserCtxt(input_buffer input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [schematron.c:672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fschematron.c&lang=en#line-672)

  Source: [schematron.c:663](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/schematron.c#L663) · [schematron.h:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/schematron.h#L84)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_caba5ddd743b6554).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Schematron](https://en.wikipedia.org/wiki/Schematron) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchematronNewParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L103238)

  Interfaces for parsing.

  **Result:** the parser context or NULL in case of error

  **Call shape [`xmlSchematronNewParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L103238):**

  ```lm2
  document\schema\libxml2\xmlSchematronNewParserCtxt(input_URL)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [schematron.c:634](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fschematron.c&lang=en#line-634)

  Source: [schematron.c:626](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/schematron.c#L626) · [schematron.h:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/schematron.h#L78)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_bdcd0b0e36cea262).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Schematron](https://en.wikipedia.org/wiki/Schematron) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchematronParse`](../../docs/core_catalog/bindings/document.lm2#L104485)

  ** XMLPUBFUN void xmlSchematronSetParserErrors(xmlSchematronParserCtxt *ctxt, xmlSchematronValidityErrorFunc err, xmlSchematronValidityWarningFunc warn, void *ctx); XMLPUBFUN int xmlSchematronGetParserErrors(xmlSchematronParserCtxt *ctxt, xmlSchematronValidityErrorFunc * err, xmlSchematronValidityWarningFunc * warn, void **ctx); XMLPUBFUN int xmlSchematronIsValid (xmlSchematronValidCtxt *ctxt); ***

  **Result:** the internal XML Schematron structure built from the resource or
  NULL in case of error

  **Call shape [`xmlSchematronParse`](../../docs/core_catalog/bindings/document.lm2#L104485):**

  ```lm2
  document\schema\libxml2\xmlSchematronParse(input_ctxt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [schematron.c:1217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fschematron.c&lang=en#line-1217)

  Source: [schematron.c:1208](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/schematron.c#L1208) · [schematron.h:90](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/schematron.h#L90)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_18f608fa89433c3e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Schematron](https://en.wikipedia.org/wiki/Schematron) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

<a id="purpose-validation"></a>
## Document and value validation

A validation context connects the schema, document and error handlers. Validate an existing tree or an event stream; the result reports whether schema constraints hold.

| Arguments | Meaning and use |
| --- | --- |
| `ctxt`, `ctx`, `doc`, `elem`, `schema`, `vctxt` | A processing context, reader/writer or the document/node acted on. The context retains settings and state between calls. |
| `err`, `warn`, `serror`, `sax`, `user_data` | SAX and I/O callbacks with user state. Err/warn/serror receives diagnostics; ioread/ioclose services the opened source. |
| `facet`, `value`, `val`, `type`, `options`, `valType`, `ws`, `typeDecl` | A value and its schema datatype/facet. WS controls whitespace handling; actualLen/expectedLen participates in length checks. |
| `elem`, `instance`, `filename`, `length`, `input`, `data`, `len`, `enc` | An XML instance or stream to validate against the schema. Length bounds supplied text; SAX/user_data services streaming validation. |

- [`document\schema\xmlRelaxNGFreeValidCtxt`](../../docs/core_catalog/bindings/document.lm2#L104215)

  Free the resources associated to the schema validation context

  **Call shape [`xmlRelaxNGFreeValidCtxt`](../../docs/core_catalog/bindings/document.lm2#L104215):**

  ```lm2
  document\schema\libxml2\xmlRelaxNGFreeValidCtxt(input_ctxt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [relaxng.c:10617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Frelaxng.c&lang=en#line-10617)

  Source: [relaxng.c:10611](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/relaxng.c#L10611) · [relaxng.h:197](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/relaxng.h#L197)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_99a2cb5b5c539810).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: RELAX NG](https://en.wikipedia.org/wiki/RELAX_NG) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlRelaxNGGetValidErrors`](../../docs/core_catalog/bindings/document.lm2#L103467)

  Get the error and warning callback information

  **Result:** -1 in case of error and 0 otherwise

  **Call shape [`xmlRelaxNGGetValidErrors`](../../docs/core_catalog/bindings/document.lm2#L103467):**

  ```lm2
  document\schema\libxml2\xmlRelaxNGGetValidErrors(input_ctxt input_err input_warn input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [relaxng.c:10704](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Frelaxng.c&lang=en#line-10704)

  Source: [relaxng.c:10694](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/relaxng.c#L10694) · [relaxng.h:187](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/relaxng.h#L187)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_7207404a2bf91253).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: RELAX NG](https://en.wikipedia.org/wiki/RELAX_NG) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlRelaxNGNewValidCtxt`](../../docs/core_catalog/bindings/document.lm2#L104174)

  Create an XML RelaxNGs validation context based on the given schema

  **Result:** the validation context or NULL in case of error

  **Call shape [`xmlRelaxNGNewValidCtxt`](../../docs/core_catalog/bindings/document.lm2#L104174):**

  ```lm2
  document\schema\libxml2\xmlRelaxNGNewValidCtxt(input_schema)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [relaxng.c:10587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Frelaxng.c&lang=en#line-10587)

  Source: [relaxng.c:10580](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/relaxng.c#L10580) · [relaxng.h:195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/relaxng.h#L195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_6b96e8ca3e8a6b4c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: RELAX NG](https://en.wikipedia.org/wiki/RELAX_NG) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlRelaxNGSetValidErrors`](../../docs/core_catalog/bindings/document.lm2#L103483)

  Interfaces for validating

  **Call shape [`xmlRelaxNGSetValidErrors`](../../docs/core_catalog/bindings/document.lm2#L103483):**

  ```lm2
  document\schema\libxml2\xmlRelaxNGSetValidErrors(input_ctxt input_err input_warn input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [relaxng.c:10663](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Frelaxng.c&lang=en#line-10663)

  Source: [relaxng.c:10652](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/relaxng.c#L10652) · [relaxng.h:178](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/relaxng.h#L178)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_95dcad58cd11cdff).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: RELAX NG](https://en.wikipedia.org/wiki/RELAX_NG) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlRelaxNGSetValidStructuredErrors`](../../docs/core_catalog/bindings/document.lm2#L103497)

  Set the structured error callback

  **Call shape [`xmlRelaxNGSetValidStructuredErrors`](../../docs/core_catalog/bindings/document.lm2#L103497):**

  ```lm2
  document\schema\libxml2\xmlRelaxNGSetValidStructuredErrors(input_ctxt input_serror input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [relaxng.c:10683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Frelaxng.c&lang=en#line-10683)

  Source: [relaxng.c:10675](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/relaxng.c#L10675) · [relaxng.h:192](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/relaxng.h#L192)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_12b35e516be1e3bc).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: RELAX NG](https://en.wikipedia.org/wiki/RELAX_NG) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlRelaxNGValidCtxtClearErrors`](../../docs/core_catalog/bindings/document.lm2#L104221)

  Clear errors in the context, allowing to recover from errors during streaming validation and continue it

  **Call shape [`xmlRelaxNGValidCtxtClearErrors`](../../docs/core_catalog/bindings/document.lm2#L104221):**

  ```lm2
  document\schema\libxml2\xmlRelaxNGValidCtxtClearErrors(input_ctxt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [relaxng.c:8289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Frelaxng.c&lang=en#line-8289)

  Source: [relaxng.c:8281](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/relaxng.c#L8281) · [relaxng.h:221](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/relaxng.h#L221)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_e3edaf5347e60a1c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: RELAX NG](https://en.wikipedia.org/wiki/RELAX_NG) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlRelaxNGValidateDoc`](../../docs/core_catalog/bindings/document.lm2#L103420)

  Validate a document tree in memory.

  **Result:** 0 if the document is valid, a positive error code
  number otherwise and -1 in case of internal or API error.

  **Call shape [`xmlRelaxNGValidateDoc`](../../docs/core_catalog/bindings/document.lm2#L103420):**

  ```lm2
  document\schema\libxml2\xmlRelaxNGValidateDoc(input_ctxt input_doc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [relaxng.c:10728](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Frelaxng.c&lang=en#line-10728)

  Source: [relaxng.c:10719](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/relaxng.c#L10719) · [relaxng.h:199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/relaxng.h#L199)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_5c1598d3ec537bb3).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: RELAX NG](https://en.wikipedia.org/wiki/RELAX_NG) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlRelaxNGValidateFullElement`](../../docs/core_catalog/bindings/document.lm2#L103434)

  **Call shape [`xmlRelaxNGValidateFullElement`](../../docs/core_catalog/bindings/document.lm2#L103434):**

  ```lm2
  document\schema\libxml2\xmlRelaxNGValidateFullElement(input_ctxt input_doc input_elem)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [relaxng.c:8255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Frelaxng.c&lang=en#line-8255)

  Source: [relaxng.h:217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/relaxng.h#L217)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_77f8c2fa70793cc7).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: RELAX NG](https://en.wikipedia.org/wiki/RELAX_NG) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlRelaxNGValidatePopElement`](../../docs/core_catalog/bindings/document.lm2#L103441)

  **Call shape [`xmlRelaxNGValidatePopElement`](../../docs/core_catalog/bindings/document.lm2#L103441):**

  ```lm2
  document\schema\libxml2\xmlRelaxNGValidatePopElement(input_ctxt input_doc input_elem)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [relaxng.c:8216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Frelaxng.c&lang=en#line-8216)

  Source: [relaxng.h:213](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/relaxng.h#L213)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_76a54eab0badb0a7).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: RELAX NG](https://en.wikipedia.org/wiki/RELAX_NG) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlRelaxNGValidatePushCData`](../../docs/core_catalog/bindings/document.lm2#L103405)

  **Call shape [`xmlRelaxNGValidatePushCData`](../../docs/core_catalog/bindings/document.lm2#L103405):**

  ```lm2
  document\schema\libxml2\xmlRelaxNGValidatePushCData(input_ctxt input_data input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [relaxng.c:8182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Frelaxng.c&lang=en#line-8182)

  Source: [relaxng.h:209](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/relaxng.h#L209)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_d525d6f1aa3a0b53).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: RELAX NG](https://en.wikipedia.org/wiki/RELAX_NG) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlRelaxNGValidatePushElement`](../../docs/core_catalog/bindings/document.lm2#L103449)

  Interfaces for progressive validation when possible

  **Call shape [`xmlRelaxNGValidatePushElement`](../../docs/core_catalog/bindings/document.lm2#L103449):**

  ```lm2
  document\schema\libxml2\xmlRelaxNGValidatePushElement(input_ctxt input_doc input_elem)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [relaxng.c:8100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Frelaxng.c&lang=en#line-8100)

  Source: [relaxng.h:201](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/relaxng.h#L201) · [relaxng.h:205](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/relaxng.h#L205)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_b528cd322c4a4e45).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: RELAX NG](https://en.wikipedia.org/wiki/RELAX_NG) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaCheckFacet`](../../docs/core_catalog/bindings/document.lm2#L103531)

  **Call shape [`xmlSchemaCheckFacet`](../../docs/core_catalog/bindings/document.lm2#L103531):**

  ```lm2
  document\schema\libxml2\xmlSchemaCheckFacet(input_facet input_typeDecl input_ctxt input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlschemas.c:18233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=en#line-18233)

  Source: [xmlschemastypes.h:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemastypes.h#L73)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_1bded102475c3ca5).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML Schema (W3C)](https://en.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaFreeFacet`](../../docs/core_catalog/bindings/document.lm2#L104263)

  Deallocate a Schema Facet structure.

  **Call shape [`xmlSchemaFreeFacet`](../../docs/core_catalog/bindings/document.lm2#L104263):**

  ```lm2
  document\schema\libxml2\xmlSchemaFreeFacet(input_facet)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlschemas.c:3883](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=en#line-3883)

  Source: [xmlschemas.c:3877](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemas.c#L3877) · [xmlschemastypes.h:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemastypes.h#L78)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_9349ed60fa48d5d3).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: XML Schema (W3C)](https://en.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaFreeValidCtxt`](../../docs/core_catalog/bindings/document.lm2#L104450)

  Free the resources associated to the schema validation context

  **Call shape [`xmlSchemaFreeValidCtxt`](../../docs/core_catalog/bindings/document.lm2#L104450):**

  ```lm2
  document\schema\libxml2\xmlSchemaFreeValidCtxt(input_ctxt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlschemas.c:27214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=en#line-27214)

  Source: [xmlschemas.c:27208](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemas.c#L27208) · [xmlschemas.h:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemas.h#L203)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_7a144a26eb6b3e99).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: XML Schema (W3C)](https://en.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaGetFacetValueAsULong`](../../docs/core_catalog/bindings/document.lm2#L104254)

  Extract the value of a facet

  **Result:** the value as a long

  **Call shape [`xmlSchemaGetFacetValueAsULong`](../../docs/core_catalog/bindings/document.lm2#L104254):**

  ```lm2
  document\schema\libxml2\xmlSchemaGetFacetValueAsULong(input_facet)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlschemastypes.c:5226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=en#line-5226)

  Source: [xmlschemastypes.c:5219](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemastypes.c#L5219) · [xmlschemastypes.h:99](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemastypes.h#L99)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_0f6175201f62d378).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML Schema (W3C)](https://en.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaGetValidErrors`](../../docs/core_catalog/bindings/document.lm2#L103917)

  Get the error and warning callback information

  **Result:** -1 in case of error and 0 otherwise

  **Call shape [`xmlSchemaGetValidErrors`](../../docs/core_catalog/bindings/document.lm2#L103917):**

  ```lm2
  document\schema\libxml2\xmlSchemaGetValidErrors(input_ctxt input_err input_warn input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlschemas.c:27365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=en#line-27365)

  Source: [xmlschemas.c:27355](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemas.c#L27355) · [xmlschemas.h:187](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemas.h#L187)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_dc4f26d91f52dad5).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML Schema (W3C)](https://en.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaIsBuiltInTypeFacet`](../../docs/core_catalog/bindings/document.lm2#L103655)

  Evaluates if a specific facet can be used in conjunction with a type.

  **Result:** 1 if the facet can be used with the given built-in type,
  0 otherwise and -1 in case the type is not a built-in type.

  **Call shape [`xmlSchemaIsBuiltInTypeFacet`](../../docs/core_catalog/bindings/document.lm2#L103655):**

  ```lm2
  document\schema\libxml2\xmlSchemaIsBuiltInTypeFacet(input_type input_facetType)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlschemastypes.c:914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=en#line-914)

  Source: [xmlschemastypes.c:904](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemastypes.c#L904) · [xmlschemastypes.h:92](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemastypes.h#L92)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_c06183342f2ea1ea).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML Schema (W3C)](https://en.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaIsValid`](../../docs/core_catalog/bindings/document.lm2#L104423)

  Check if any error was detected during validation.

  **Result:** 1 if valid so far, 0 if errors were detected, and -1 in case
  of internal error.

  **Call shape [`xmlSchemaIsValid`](../../docs/core_catalog/bindings/document.lm2#L104423):**

  ```lm2
  document\schema\libxml2\xmlSchemaIsValid(input_ctxt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlschemas.c:27303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=en#line-27303)

  Source: [xmlschemas.c:27295](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemas.c#L27295) · [xmlschemas.h:163](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemas.h#L163)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_9df9a38cb4896068).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML Schema (W3C)](https://en.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaNewFacet`](../../docs/core_catalog/bindings/document.lm2#L104067)

  Allocate a new Facet structure.

  **Result:** the newly allocated structure or NULL in case or error

  **Call shape [`xmlSchemaNewFacet`](../../docs/core_catalog/bindings/document.lm2#L104067):**

  ```lm2
  document\schema\libxml2\xmlSchemaNewFacet()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [xmlschemas.c:3292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=en#line-3292)

  Source: [xmlschemas.c:3286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemas.c#L3286) · [xmlschemastypes.h:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemastypes.h#L71)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_1ba562805f775f93).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: XML Schema (W3C)](https://en.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaNewValidCtxt`](../../docs/core_catalog/bindings/document.lm2#L104233)

  Create an XML Schemas validation context based on the given schema.

  **Result:** the validation context or NULL in case of error

  **Call shape [`xmlSchemaNewValidCtxt`](../../docs/core_catalog/bindings/document.lm2#L104233):**

  ```lm2
  document\schema\libxml2\xmlSchemaNewValidCtxt(input_schema)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlschemas.c:27040](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=en#line-27040)

  Source: [xmlschemas.c:27033](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemas.c#L27033) · [xmlschemas.h:201](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemas.h#L201)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_d995251ffeb6ac2a).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: XML Schema (W3C)](https://en.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaSetValidErrors`](../../docs/core_catalog/bindings/document.lm2#L103933)

  Interfaces for validating

  **Call shape [`xmlSchemaSetValidErrors`](../../docs/core_catalog/bindings/document.lm2#L103933):**

  ```lm2
  document\schema\libxml2\xmlSchemaSetValidErrors(input_ctxt input_err input_warn input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlschemas.c:27321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=en#line-27321)

  Source: [xmlschemas.c:27310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemas.c#L27310) · [xmlschemas.h:174](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemas.h#L174)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_6b3ec15c0619af36).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML Schema (W3C)](https://en.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaSetValidOptions`](../../docs/core_catalog/bindings/document.lm2#L103830)

  Sets the options to be used during the validation.

  **Result:** 0 in case of success, -1 in case of an
  API error.

  **Call shape [`xmlSchemaSetValidOptions`](../../docs/core_catalog/bindings/document.lm2#L103830):**

  ```lm2
  document\schema\libxml2\xmlSchemaSetValidOptions(input_ctxt input_options)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlschemas.c:27390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=en#line-27390)

  Source: [xmlschemas.c:27381](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemas.c#L27381) · [xmlschemas.h:192](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemas.h#L192)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_de835c04075256ec).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML Schema (W3C)](https://en.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaSetValidStructuredErrors`](../../docs/core_catalog/bindings/document.lm2#L103963)

  Set the structured error callback

  **Call shape [`xmlSchemaSetValidStructuredErrors`](../../docs/core_catalog/bindings/document.lm2#L103963):**

  ```lm2
  document\schema\libxml2\xmlSchemaSetValidStructuredErrors(input_ctxt input_serror input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlschemas.c:27342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=en#line-27342)

  Source: [xmlschemas.c:27334](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemas.c#L27334) · [xmlschemas.h:183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemas.h#L183)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_af2705333e6995f5).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML Schema (W3C)](https://en.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaValidCtxtGetOptions`](../../docs/core_catalog/bindings/document.lm2#L104430)

  Get the validation context options.

  **Result:** the option combination or -1 on error.

  **Call shape [`xmlSchemaValidCtxtGetOptions`](../../docs/core_catalog/bindings/document.lm2#L104430):**

  ```lm2
  document\schema\libxml2\xmlSchemaValidCtxtGetOptions(input_ctxt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlschemas.c:27419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=en#line-27419)

  Source: [xmlschemas.c:27412](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemas.c#L27412) · [xmlschemas.h:198](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemas.h#L198)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_0c52ac8aae74b80c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML Schema (W3C)](https://en.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaValidateDoc`](../../docs/core_catalog/bindings/document.lm2#L103862)

  Validate a document tree in memory.

  **Result:** 0 if the document is schemas valid, a positive error code
  number otherwise and -1 in case of internal or API error.

  **Call shape [`xmlSchemaValidateDoc`](../../docs/core_catalog/bindings/document.lm2#L103862):**

  ```lm2
  document\schema\libxml2\xmlSchemaValidateDoc(input_ctxt input_instance)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlschemas.c:27743](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=en#line-27743)

  Source: [xmlschemas.c:27734](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemas.c#L27734) · [xmlschemas.h:205](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemas.h#L205)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_28b159207855ac3e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML Schema (W3C)](https://en.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaValidateFacet`](../../docs/core_catalog/bindings/document.lm2#L103721)

  Check a value against a facet condition

  **Result:** 0 if the element is schemas valid, a positive error code
  number otherwise and -1 in case of internal or API error.

  **Call shape [`xmlSchemaValidateFacet`](../../docs/core_catalog/bindings/document.lm2#L103721):**

  ```lm2
  document\schema\libxml2\xmlSchemaValidateFacet(input_base input_facet input_value input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlschemastypes.c:5698](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=en#line-5698)

  Source: [xmlschemastypes.c:5687](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemastypes.c#L5687) · [xmlschemastypes.h:57](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemastypes.h#L57)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_3860ec41826034c9).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML Schema (W3C)](https://en.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaValidateFacetWhtsp`](../../docs/core_catalog/bindings/document.lm2#L103578)

  Check a value against a facet condition. This takes value normalization according to the specified whitespace types into account. Note that `value` needs to be the *normalized* value if the facet is of type "pattern".

  **Result:** 0 if the element is schemas valid, a positive error code
  number otherwise and -1 in case of internal or API error.

  **Call shape [`xmlSchemaValidateFacetWhtsp`](../../docs/core_catalog/bindings/document.lm2#L103578):**

  ```lm2
  document\schema\libxml2\xmlSchemaValidateFacetWhtsp(input_facet input_fws input_valType input_value input_val input_ws)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlschemastypes.c:5735](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=en#line-5735)

  Source: [xmlschemastypes.c:5719](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemastypes.c#L5719) · [xmlschemastypes.h:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemastypes.h#L62)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_3d717e92a1f8cc85).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML Schema (W3C)](https://en.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaValidateFile`](../../docs/core_catalog/bindings/document.lm2#L103816)

  **Call shape [`xmlSchemaValidateFile`](../../docs/core_catalog/bindings/document.lm2#L103816):**

  ```lm2
  document\schema\libxml2\xmlSchemaValidateFile(input_ctxt input_filename input_options)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlschemas.c:28456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=en#line-28456)

  Source: [xmlschemas.h:217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemas.h#L217)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_f4355913e7b61446).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML Schema (W3C)](https://en.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaValidateLengthFacet`](../../docs/core_catalog/bindings/document.lm2#L103742)

  Checka a value against a "length", "minLength" and "maxLength" facet; sets `length` to the computed length of `value`.

  **Result:** 0 if the value is valid, a positive error code
  otherwise and -1 in case of an internal or API error.

  **Call shape [`xmlSchemaValidateLengthFacet`](../../docs/core_catalog/bindings/document.lm2#L103742):**

  ```lm2
  document\schema\libxml2\xmlSchemaValidateLengthFacet(input_type input_facet input_value input_val input_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlschemastypes.c:5415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=en#line-5415)

  Source: [xmlschemastypes.c:5402](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemastypes.c#L5402) · [xmlschemastypes.h:101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemastypes.h#L101)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_ced6a2a9ab31e0d2).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML Schema (W3C)](https://en.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaValidateLengthFacetWhtsp`](../../docs/core_catalog/bindings/document.lm2#L103554)

  Checka a value against a "length", "minLength" and "maxLength" facet; sets `length` to the computed length of `value`.

  **Result:** 0 if the value is valid, a positive error code
  otherwise and -1 in case of an internal or API error.

  **Call shape [`xmlSchemaValidateLengthFacetWhtsp`](../../docs/core_catalog/bindings/document.lm2#L103554):**

  ```lm2
  document\schema\libxml2\xmlSchemaValidateLengthFacetWhtsp(input_facet input_valType input_value input_val input_length input_ws)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlschemastypes.c:5442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=en#line-5442)

  Source: [xmlschemastypes.c:5428](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemastypes.c#L5428) · [xmlschemastypes.h:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemastypes.h#L107)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_12c65157a23a485c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML Schema (W3C)](https://en.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaValidateListSimpleTypeFacet`](../../docs/core_catalog/bindings/document.lm2#L103515)

  Checks the value of a list simple type against a facet.

  **Result:** 0 if the value is valid, a positive error code
  number otherwise and -1 in case of an internal error.

  **Call shape [`xmlSchemaValidateListSimpleTypeFacet`](../../docs/core_catalog/bindings/document.lm2#L103515):**

  ```lm2
  document\schema\libxml2\xmlSchemaValidateListSimpleTypeFacet(input_facet input_value input_actualLen input_expectedLen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlschemastypes.c:5248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=en#line-5248)

  Source: [xmlschemastypes.c:5237](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemastypes.c#L5237) · [xmlschemastypes.h:85](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemastypes.h#L85)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_bf7d71cc925f12ab).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML Schema (W3C)](https://en.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaValidateOneElement`](../../docs/core_catalog/bindings/document.lm2#L103877)

  Validate a branch of a tree, starting with the given `elem`.

  **Result:** 0 if the element and its subtree is valid, a positive error
  code number otherwise and -1 in case of an internal or API error.

  **Call shape [`xmlSchemaValidateOneElement`](../../docs/core_catalog/bindings/document.lm2#L103877):**

  ```lm2
  document\schema\libxml2\xmlSchemaValidateOneElement(input_ctxt input_elem)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlschemas.c:27720](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=en#line-27720)

  Source: [xmlschemas.c:27711](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemas.c#L27711) · [xmlschemas.h:208](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemas.h#L208)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_1e6f559d01b14ac5).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML Schema (W3C)](https://en.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaValidatePredefinedType`](../../docs/core_catalog/bindings/document.lm2#L103672)

  Check that a value conforms to the lexical space of the predefined type. if true a value is computed and returned in `val`.

  **Result:** 0 if this validates, a positive error code number otherwise
  and -1 in case of internal or API error.

  **Call shape [`xmlSchemaValidatePredefinedType`](../../docs/core_catalog/bindings/document.lm2#L103672):**

  ```lm2
  document\schema\libxml2\xmlSchemaValidatePredefinedType(input_type input_value input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlschemastypes.c:3667](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=en#line-3667)

  Source: [xmlschemastypes.c:3656](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemastypes.c#L3656) · [xmlschemastypes.h:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemastypes.h#L48)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_7311ec70747b5ae2).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML Schema (W3C)](https://en.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaValidateSetFilename`](../../docs/core_catalog/bindings/document.lm2#L103802)

  Workaround to provide file error reporting information when this is not provided by current APIs

  **Call shape [`xmlSchemaValidateSetFilename`](../../docs/core_catalog/bindings/document.lm2#L103802):**

  ```lm2
  document\schema\libxml2\xmlSchemaValidateSetFilename(input_vctxt input_filename)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlschemas.c:27073](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=en#line-27073)

  Source: [xmlschemas.c:27065](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemas.c#L27065) · [xmlschemas.h:195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemas.h#L195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_dc53c147eaa46319).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML Schema (W3C)](https://en.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaValidateSetLocator`](../../docs/core_catalog/bindings/document.lm2#L103949)

  Allows to set a locator function to the validation context, which will be used to provide file and line information since those are not provided as part of the SAX validation flow Setting `f` to NULL disable the locator.

  **Call shape [`xmlSchemaValidateSetLocator`](../../docs/core_catalog/bindings/document.lm2#L103949):**

  ```lm2
  document\schema\libxml2\xmlSchemaValidateSetLocator(input_vctxt input_f input_ctxt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlschemas.c:28289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=en#line-28289)

  Source: [xmlschemas.c:28277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemas.c#L28277) · [xmlschemas.h:239](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemas.h#L239)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_9bba5825f91c8ade).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML Schema (W3C)](https://en.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaValidateStream`](../../docs/core_catalog/bindings/document.lm2#L103899)

  Validate an input based on a flow of SAX event from the parser and forward the events to the `sax` handler with the provided `user_data` the user provided `sax` handler must be a SAX2 one.

  **Result:** 0 if the document is schemas valid, a positive error code
  number otherwise and -1 in case of internal or API error.

  **Call shape [`xmlSchemaValidateStream`](../../docs/core_catalog/bindings/document.lm2#L103899):**

  ```lm2
  document\schema\libxml2\xmlSchemaValidateStream(input_ctxt input_input input_enc input_sax input_user_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlschemas.c:28391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=en#line-28391)

  Source: [xmlschemas.c:28377](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemas.c#L28377) · [xmlschemas.h:211](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemas.h#L211)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_db71200f2c0e200e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML Schema (W3C)](https://en.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchematronFreeValidCtxt`](../../docs/core_catalog/bindings/document.lm2#L104504)

  Free the resources associated to the schema validation context

  **Call shape [`xmlSchematronFreeValidCtxt`](../../docs/core_catalog/bindings/document.lm2#L104504):**

  ```lm2
  document\schema\libxml2\xmlSchematronFreeValidCtxt(input_ctxt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [schematron.c:1743](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fschematron.c&lang=en#line-1743)

  Source: [schematron.c:1737](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/schematron.c#L1737) · [schematron.h:141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/schematron.h#L141)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_de287772d7e0b4df).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Schematron](https://en.wikipedia.org/wiki/Schematron) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchematronNewValidCtxt`](../../docs/core_catalog/bindings/document.lm2#L104008)

  *** XMLPUBFUN void xmlSchematronSetValidErrors (xmlSchematronValidCtxt *ctxt, xmlSchematronValidityErrorFunc err, xmlSchematronValidityWarningFunc warn, void *ctx); XMLPUBFUN int xmlSchematronGetValidErrors (xmlSchematronValidCtxt *ctxt, xmlSchematronValidityErrorFunc *err, xmlSchematronValidityWarningFunc *warn, void **ctx); XMLPUBFUN int xmlSchematronSetValidOptions(xmlSchematronValidCtxt *ctxt, int options); XMLPUBFUN int xmlSchematronValidCtxtGetOptions(xmlSchematronValidCtxt *ctxt); XMLPUBFUN int xmlSchematronValidateOneElement (xmlSchematronValidCtxt *ctxt, xmlNode *elem); *****

  **Result:** the validation context or NULL in case of error

  **Call shape [`xmlSchematronNewValidCtxt`](../../docs/core_catalog/bindings/document.lm2#L104008):**

  ```lm2
  document\schema\libxml2\xmlSchematronNewValidCtxt(input_schema input_options)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [schematron.c:1704](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fschematron.c&lang=en#line-1704)

  Source: [schematron.c:1696](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/schematron.c#L1696) · [schematron.h:116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/schematron.h#L116)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_5fc4cc2800fbb63c).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Schematron](https://en.wikipedia.org/wiki/Schematron) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchematronSetValidStructuredErrors`](../../docs/core_catalog/bindings/document.lm2#L103991)

  Interfaces for validating

  **Call shape [`xmlSchematronSetValidStructuredErrors`](../../docs/core_catalog/bindings/document.lm2#L103991):**

  ```lm2
  document\schema\libxml2\xmlSchematronSetValidStructuredErrors(input_ctxt input_serror input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [schematron.c:1685](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fschematron.c&lang=en#line-1685)

  Source: [schematron.c:1677](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/schematron.c#L1677) · [schematron.h:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/schematron.h#L108)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_01ec6a7ac55c6010).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Schematron](https://en.wikipedia.org/wiki/Schematron) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchematronValidateDoc`](../../docs/core_catalog/bindings/document.lm2#L103977)

  Validate a tree instance against the schematron

  **Result:** 0 in case of success, -1 in case of internal error
  and an error count otherwise.

  **Call shape [`xmlSchematronValidateDoc`](../../docs/core_catalog/bindings/document.lm2#L103977):**

  ```lm2
  document\schema\libxml2\xmlSchematronValidateDoc(input_ctxt input_instance)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [schematron.c:1921](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fschematron.c&lang=en#line-1921)

  Source: [schematron.c:1912](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/schematron.c#L1912) · [schematron.h:143](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/schematron.h#L143)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_783dcad9f34b268b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Schematron](https://en.wikipedia.org/wiki/Schematron) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

<a id="purpose-types"></a>
## Types and constraints

XML Schema types define valid lexical forms, ranges and value constraints. Conversion, comparison and whitespace handling follow the selected type's rules.

| Arguments | Meaning and use |
| --- | --- |
| `node`, `cur` | A processing context, reader/writer or the document/node acted on. The context retains settings and state between calls. |
| `val`, `type`, `value`, `x`, `y`, `name`, `ns`, `retValue` | Schema values and whitespace rules, or a type name/namespace. RetValue receives comparison/conversion results. |

- [`document\schema\xmlRelaxNGCleanupTypes`](../../docs/core_catalog/bindings/document.lm2#L104034)

  Cleanup the default Schemas type library associated to RelaxNG

  **Call shape [`xmlRelaxNGCleanupTypes`](../../docs/core_catalog/bindings/document.lm2#L104034):**

  ```lm2
  document\schema\libxml2\xmlRelaxNGCleanupTypes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [relaxng.c:2768](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Frelaxng.c&lang=en#line-2768)

  Source: [relaxng.c:2758](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/relaxng.c#L2758) · [relaxng.h:122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/relaxng.h#L122)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_e750a8b94b8658b0).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: RELAX NG](https://en.wikipedia.org/wiki/RELAX_NG) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlRelaxNGInitTypes`](../../docs/core_catalog/bindings/document.lm2#L104050)

  Initialize the default type libraries.

  **Result:** 0 in case of success and -1 in case of error.

  **Call shape [`xmlRelaxNGInitTypes`](../../docs/core_catalog/bindings/document.lm2#L104050):**

  ```lm2
  document\schema\libxml2\xmlRelaxNGInitTypes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [relaxng.c:2726](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Frelaxng.c&lang=en#line-2726)

  Source: [relaxng.c:2720](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/relaxng.c#L2720) · [relaxng.h:119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/relaxng.h#L119)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_c266593ee88a69c7).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: RELAX NG](https://en.wikipedia.org/wiki/RELAX_NG) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaCleanupTypes`](../../docs/core_catalog/bindings/document.lm2#L104040)

  Cleanup the default XML Schemas type library

  **Call shape [`xmlSchemaCleanupTypes`](../../docs/core_catalog/bindings/document.lm2#L104040):**

  ```lm2
  document\schema\libxml2\xmlSchemaCleanupTypes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [xmlschemastypes.c:895](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=en#line-895)

  Source: [xmlschemastypes.c:885](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemastypes.c#L885) · [xmlschemastypes.h:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemastypes.h#L43)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_0a203e8a1fb13b25).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML Schema (W3C)](https://en.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaCollapseString`](../../docs/core_catalog/bindings/document.lm2#L104118)

  Removes and normalize white spaces in the string

  **Result:** the new string or NULL if no change was required.

  **Call shape [`xmlSchemaCollapseString`](../../docs/core_catalog/bindings/document.lm2#L104118):**

  ```lm2
  document\schema\libxml2\xmlSchemaCollapseString(input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlschemastypes.c:2242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=en#line-2242)

  Source: [xmlschemastypes.c:2235](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemastypes.c#L2235) · [xmlschemastypes.h:95](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemastypes.h#L95)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_94172934eebdea9a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML Schema (W3C)](https://en.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaCompareValues`](../../docs/core_catalog/bindings/document.lm2#L104411)

  Compare 2 values

  **Result:** -1 if x < y, 0 if x == y, 1 if x > y, 2 if x <> y, and -2 in
  case of error

  **Call shape [`xmlSchemaCompareValues`](../../docs/core_catalog/bindings/document.lm2#L104411):**

  ```lm2
  document\schema\libxml2\xmlSchemaCompareValues(input_x input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlschemastypes.c:5102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=en#line-5102)

  Source: [xmlschemastypes.c:5093](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemastypes.c#L5093) · [xmlschemastypes.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemastypes.h#L80)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_5e219db7e407ef5e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML Schema (W3C)](https://en.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaCompareValuesWhtsp`](../../docs/core_catalog/bindings/document.lm2#L103790)

  Compare 2 values

  **Result:** -1 if x < y, 0 if x == y, 1 if x > y, 2 if x <> y, and -2 in
  case of error

  **Call shape [`xmlSchemaCompareValuesWhtsp`](../../docs/core_catalog/bindings/document.lm2#L103790):**

  ```lm2
  document\schema\libxml2\xmlSchemaCompareValuesWhtsp(input_x input_xws input_y input_yws)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlschemastypes.c:5136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=en#line-5136)

  Source: [xmlschemastypes.c:5125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemastypes.c#L5125) · [xmlschemastypes.h:144](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemastypes.h#L144)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_d673e545b104bd0e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML Schema (W3C)](https://en.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaCopyValue`](../../docs/core_catalog/bindings/document.lm2#L104356)

  Copies the precomputed value. This duplicates any string within.

  **Result:** the copy or NULL if a copy for a data-type is not implemented.

  **Call shape [`xmlSchemaCopyValue`](../../docs/core_catalog/bindings/document.lm2#L104356):**

  ```lm2
  document\schema\libxml2\xmlSchemaCopyValue(input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlschemastypes.c:3820](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=en#line-3820)

  Source: [xmlschemastypes.c:3813](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemastypes.c#L3813) · [xmlschemastypes.h:149](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemastypes.h#L149)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_e1c53c7b44a373b1).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML Schema (W3C)](https://en.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaFreeType`](../../docs/core_catalog/bindings/document.lm2#L104320)

  Deallocate a Schema Type structure.

  **Call shape [`xmlSchemaFreeType`](../../docs/core_catalog/bindings/document.lm2#L104320):**

  ```lm2
  document\schema\libxml2\xmlSchemaFreeType(input_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlschemas.c:3902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=en#line-3902)

  Source: [xmlschemas.c:3896](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemas.c#L3896) · [schemasInternals.h:797](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/schemasInternals.h#L797)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_43b21c758f6fd9c6).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: XML Schema (W3C)](https://en.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaFreeValue`](../../docs/core_catalog/bindings/document.lm2#L104387)

  Cleanup the default XML Schemas type library

  **Call shape [`xmlSchemaFreeValue`](../../docs/core_catalog/bindings/document.lm2#L104387):**

  ```lm2
  document\schema\libxml2\xmlSchemaFreeValue(input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlschemastypes.c:1252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=en#line-1252)

  Source: [xmlschemastypes.c:1246](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemastypes.c#L1246) · [xmlschemastypes.h:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemastypes.h#L69)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_aa0dca43c14f4556).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: XML Schema (W3C)](https://en.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaGetBuiltInListSimpleTypeItemType`](../../docs/core_catalog/bindings/document.lm2#L104311)

  Lookup function

  **Result:** the item type of `type` as defined by the built-in datatype
  hierarchy of XML Schema Part 2: Datatypes, or NULL in case of an error.

  **Call shape [`xmlSchemaGetBuiltInListSimpleTypeItemType`](../../docs/core_catalog/bindings/document.lm2#L104311):**

  ```lm2
  document\schema\libxml2\xmlSchemaGetBuiltInListSimpleTypeItemType(input_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlschemastypes.c:1340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=en#line-1340)

  Source: [xmlschemastypes.c:1332](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemastypes.c#L1332) · [xmlschemastypes.h:83](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemastypes.h#L83)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_27bb69b2e78c545f).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML Schema (W3C)](https://en.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaGetBuiltInType`](../../docs/core_catalog/bindings/document.lm2#L104716)

  Gives you the type struct for a built-in type by its type id.

  **Result:** the type if found, NULL otherwise.

  **Call shape [`xmlSchemaGetBuiltInType`](../../docs/core_catalog/bindings/document.lm2#L104716):**

  ```lm2
  document\schema\libxml2\xmlSchemaGetBuiltInType(input_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlschemastypes.c:990](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=en#line-990)

  Source: [xmlschemastypes.c:982](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemastypes.c#L982) · [xmlschemastypes.h:90](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemastypes.h#L90)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_89e01b4a04e47617).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML Schema (W3C)](https://en.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaGetCanonValue`](../../docs/core_catalog/bindings/document.lm2#L103756)

  Get the canonical lexical representation of the value. The caller has to FREE the returned retValue.

  **Result:** 0 if the value could be built, 1 if the value type is
  not supported yet and -1 in case of API errors.

  **Call shape [`xmlSchemaGetCanonValue`](../../docs/core_catalog/bindings/document.lm2#L103756):**

  ```lm2
  document\schema\libxml2\xmlSchemaGetCanonValue(input_val input_retValue)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlschemastypes.c:5764](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=en#line-5764)

  Source: [xmlschemastypes.c:5746](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemastypes.c#L5746) · [xmlschemastypes.h:119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemastypes.h#L119)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_802cdda1c3bd3edf).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML Schema (W3C)](https://en.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaGetCanonValueWhtsp`](../../docs/core_catalog/bindings/document.lm2#L103772)

  Get the canonical representation of the value. The caller has to free the returned `retValue`.

  **Result:** 0 if the value could be built, 1 if the value type is
  not supported yet and -1 in case of API errors.

  **Call shape [`xmlSchemaGetCanonValueWhtsp`](../../docs/core_catalog/bindings/document.lm2#L103772):**

  ```lm2
  document\schema\libxml2\xmlSchemaGetCanonValueWhtsp(input_val input_retValue input_ws)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlschemastypes.c:6094](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=en#line-6094)

  Source: [xmlschemastypes.c:6083](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemastypes.c#L6083) · [xmlschemastypes.h:122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemastypes.h#L122)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_ff272741ab669c63).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML Schema (W3C)](https://en.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaGetPredefinedType`](../../docs/core_catalog/bindings/document.lm2#L104081)

  Lookup a type in the default XML Schemas type library

  **Result:** the type if found, NULL otherwise

  **Call shape [`xmlSchemaGetPredefinedType`](../../docs/core_catalog/bindings/document.lm2#L104081):**

  ```lm2
  document\schema\libxml2\xmlSchemaGetPredefinedType(input_name input_ns)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlschemastypes.c:1324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=en#line-1324)

  Source: [xmlschemastypes.c:1316](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemastypes.c#L1316) · [xmlschemastypes.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemastypes.h#L45)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_1cde81a926e1f17c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML Schema (W3C)](https://en.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaGetValType`](../../docs/core_catalog/bindings/document.lm2#L104398)

  Accessor for the type of a value

  **Result:** the xmlSchemaValType of the value

  **Call shape [`xmlSchemaGetValType`](../../docs/core_catalog/bindings/document.lm2#L104398):**

  ```lm2
  document\schema\libxml2\xmlSchemaGetValType(input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlschemastypes.c:6141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=en#line-6141)

  Source: [xmlschemastypes.c:6134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemastypes.c#L6134) · [xmlschemastypes.h:151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemastypes.h#L151)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_0dc64a40ccf0a28b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML Schema (W3C)](https://en.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaInitTypes`](../../docs/core_catalog/bindings/document.lm2#L104057)

  Initialize the default XML Schemas type library

  **Result:** 0 on success, -1 on error.

  **Call shape [`xmlSchemaInitTypes`](../../docs/core_catalog/bindings/document.lm2#L104057):**

  ```lm2
  document\schema\libxml2\xmlSchemaInitTypes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [xmlschemastypes.c:538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=en#line-538)

  Source: [xmlschemastypes.c:532](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemastypes.c#L532) · [xmlschemastypes.h:40](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemastypes.h#L40)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_437635a7a039b9d4).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML Schema (W3C)](https://en.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaNewNOTATIONValue`](../../docs/core_catalog/bindings/document.lm2#L104094)

  Allocate a new NOTATION value. The given values are consumed and freed with the struct.

  **Result:** a pointer to the new value or NULL in case of error

  **Call shape [`xmlSchemaNewNOTATIONValue`](../../docs/core_catalog/bindings/document.lm2#L104094):**

  ```lm2
  document\schema\libxml2\xmlSchemaNewNOTATIONValue(input_name input_ns)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlschemastypes.c:1208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=en#line-1208)

  Source: [xmlschemastypes.c:1199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemastypes.c#L1199) · [xmlschemastypes.h:138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemastypes.h#L138)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_309a8e8807960219).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: XML Schema (W3C)](https://en.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaNewQNameValue`](../../docs/core_catalog/bindings/document.lm2#L104107)

  Allocate a new QName value. The given values are consumed and freed with the struct.

  **Result:** a pointer to the new value or NULL in case of an error.

  **Call shape [`xmlSchemaNewQNameValue`](../../docs/core_catalog/bindings/document.lm2#L104107):**

  ```lm2
  document\schema\libxml2\xmlSchemaNewQNameValue(input_namespaceName input_localName)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlschemastypes.c:1232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=en#line-1232)

  Source: [xmlschemastypes.c:1223](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemastypes.c#L1223) · [xmlschemastypes.h:141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemastypes.h#L141)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_4da6715fa6b2620e).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: XML Schema (W3C)](https://en.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaNewStringValue`](../../docs/core_catalog/bindings/document.lm2#L104024)

  Allocate a new simple type value. The type can be of XML_SCHEMAS_STRING. WARNING: This one is intended to be expanded for other string based types. We need this for anySimpleType as well. The given value is consumed and freed with the struct.

  **Result:** a pointer to the new value or NULL in case of error

  **Call shape [`xmlSchemaNewStringValue`](../../docs/core_catalog/bindings/document.lm2#L104024):**

  ```lm2
  document\schema\libxml2\xmlSchemaNewStringValue(input_type input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlschemastypes.c:1182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=en#line-1182)

  Source: [xmlschemastypes.c:1170](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemastypes.c#L1170) · [xmlschemastypes.h:135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemastypes.h#L135)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_3b46f3027f6f5d6b).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: XML Schema (W3C)](https://en.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaValPredefTypeNode`](../../docs/core_catalog/bindings/document.lm2#L103691)

  Check that a value conforms to the lexical space of the predefined type. if true a value is computed and returned in `val`.

  **Result:** 0 if this validates, a positive error code number otherwise
  and -1 in case of internal or API error.

  **Call shape [`xmlSchemaValPredefTypeNode`](../../docs/core_catalog/bindings/document.lm2#L103691):**

  ```lm2
  document\schema\libxml2\xmlSchemaValPredefTypeNode(input_type input_value input_val input_node)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlschemastypes.c:3631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=en#line-3631)

  Source: [xmlschemastypes.c:3619](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemastypes.c#L3619) · [xmlschemastypes.h:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemastypes.h#L52)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_d96f6490962e840d).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML Schema (W3C)](https://en.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaValPredefTypeNodeNoNorm`](../../docs/core_catalog/bindings/document.lm2#L103702)

  Check that a value conforms to the lexical space of the predefined type. if true a value is computed and returned in `val`. This one does apply any normalization to the value.

  **Result:** 0 if this validates, a positive error code number otherwise
  and -1 in case of internal or API error.

  **Call shape [`xmlSchemaValPredefTypeNodeNoNorm`](../../docs/core_catalog/bindings/document.lm2#L103702):**

  ```lm2
  document\schema\libxml2\xmlSchemaValPredefTypeNodeNoNorm(input_type input_value input_val input_node)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlschemastypes.c:3650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=en#line-3650)

  Source: [xmlschemastypes.c:3637](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemastypes.c#L3637) · [xmlschemastypes.h:114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemastypes.h#L114)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_a36051951b074956).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML Schema (W3C)](https://en.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaValueAppend`](../../docs/core_catalog/bindings/document.lm2#L104345)

  Appends a next sibling to a list of computed values.

  **Result:** 0 if succeeded and -1 on API errors.

  **Call shape [`xmlSchemaValueAppend`](../../docs/core_catalog/bindings/document.lm2#L104345):**

  ```lm2
  document\schema\libxml2\xmlSchemaValueAppend(input_prev input_cur)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlschemastypes.c:1101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=en#line-1101)

  Source: [xmlschemastypes.c:1093](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemastypes.c#L1093) · [xmlschemastypes.h:126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemastypes.h#L126)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_6ec01718d2d8d342).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML Schema (W3C)](https://en.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaValueGetAsBoolean`](../../docs/core_catalog/bindings/document.lm2#L104367)

  Accessor for the boolean value of a computed value.

  **Result:** 1 if true and 0 if false, or in case of an error. Hmm.

  **Call shape [`xmlSchemaValueGetAsBoolean`](../../docs/core_catalog/bindings/document.lm2#L104367):**

  ```lm2
  document\schema\libxml2\xmlSchemaValueGetAsBoolean(input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlschemastypes.c:1163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=en#line-1163)

  Source: [xmlschemastypes.c:1156](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemastypes.c#L1156) · [xmlschemastypes.h:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemastypes.h#L133)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_7db9c68f3ed1dd20).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML Schema (W3C)](https://en.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaValueGetAsString`](../../docs/core_catalog/bindings/document.lm2#L104378)

  Accessor for the string value of a computed value.

  **Result:** the string value or NULL if there was none, or on
  API errors.

  **Call shape [`xmlSchemaValueGetAsString`](../../docs/core_catalog/bindings/document.lm2#L104378):**

  ```lm2
  document\schema\libxml2\xmlSchemaValueGetAsString(input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlschemastypes.c:1132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=en#line-1132)

  Source: [xmlschemastypes.c:1124](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemastypes.c#L1124) · [xmlschemastypes.h:131](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemastypes.h#L131)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_000b46813ed28197).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML Schema (W3C)](https://en.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaValueGetNext`](../../docs/core_catalog/bindings/document.lm2#L104332)

  Accessor for the next sibling of a list of computed values.

  **Result:** the next value or NULL if there was none, or on
  API errors.

  **Call shape [`xmlSchemaValueGetNext`](../../docs/core_catalog/bindings/document.lm2#L104332):**

  ```lm2
  document\schema\libxml2\xmlSchemaValueGetNext(input_cur)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlschemastypes.c:1117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=en#line-1117)

  Source: [xmlschemastypes.c:1109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemastypes.c#L1109) · [xmlschemastypes.h:129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemastypes.h#L129)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_b9c7d1e63cbd146f).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML Schema (W3C)](https://en.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaWhiteSpaceReplace`](../../docs/core_catalog/bindings/document.lm2#L104125)

  Replaces 0xd, 0x9 and 0xa with a space.

  **Result:** the new string or NULL if no change was required.

  **Call shape [`xmlSchemaWhiteSpaceReplace`](../../docs/core_catalog/bindings/document.lm2#L104125):**

  ```lm2
  document\schema\libxml2\xmlSchemaWhiteSpaceReplace(input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlschemastypes.c:2209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=en#line-2209)

  Source: [xmlschemastypes.c:2202](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemastypes.c#L2202) · [xmlschemastypes.h:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemastypes.h#L97)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_e7ce3a895c457988).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML Schema (W3C)](https://en.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

<a id="purpose-resources"></a>
## Contexts and diagnostics

Schemas and validation contexts have their own cleanup operations. A resource loader locates external schema parts; SAX integration connects validation to parser events.

| Arguments | Meaning and use |
| --- | --- |
| `schema`, `ctxt`, `vctxt` | A processing context, reader/writer or the document/node acted on. The context retains settings and state between calls. |
| `sax`, `user_data` | SAX and I/O callbacks with user state. Err/warn/serror receives diagnostics; ioread/ioclose services the opened source. |
| `output`, `loader`, `sax`, `user_data`, `plug`, `data`, `wildcard` | Diagnostic output, an external-resource loader or SAX plug with user state; wildcard is a schema name-constraint object. |

- [`document\schema\xmlRelaxNGDump`](../../docs/core_catalog/bindings/document.lm2#L103310)

  Dump a RelaxNG structure back

  **Call shape [`xmlRelaxNGDump`](../../docs/core_catalog/bindings/document.lm2#L103310):**

  ```lm2
  document\schema\libxml2\xmlRelaxNGDump(input_output input_schema)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [relaxng.c:7703](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Frelaxng.c&lang=en#line-7703)

  Source: [relaxng.c:7696](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/relaxng.c#L7696) · [relaxng.h:170](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/relaxng.h#L170)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_985e1eebc65abd8e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: RELAX NG](https://en.wikipedia.org/wiki/RELAX_NG) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlRelaxNGDumpTree`](../../docs/core_catalog/bindings/document.lm2#L103317)

  Dump the transformed RelaxNG tree.

  **Call shape [`xmlRelaxNGDumpTree`](../../docs/core_catalog/bindings/document.lm2#L103317):**

  ```lm2
  document\schema\libxml2\xmlRelaxNGDumpTree(input_output input_schema)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [relaxng.c:7735](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Frelaxng.c&lang=en#line-7735)

  Source: [relaxng.c:7728](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/relaxng.c#L7728) · [relaxng.h:175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/relaxng.h#L175)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_0103a760fd24d36a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: RELAX NG](https://en.wikipedia.org/wiki/RELAX_NG) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlRelaxNGFree`](../../docs/core_catalog/bindings/document.lm2#L104183)

  Deallocate a RelaxNG structure.

  **Call shape [`xmlRelaxNGFree`](../../docs/core_catalog/bindings/document.lm2#L104183):**

  ```lm2
  document\schema\libxml2\xmlRelaxNGFree(input_schema)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [relaxng.c:751](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Frelaxng.c&lang=en#line-751)

  Source: [relaxng.c:745](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/relaxng.c#L745) · [relaxng.h:167](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/relaxng.h#L167)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_c54e1fb7dade3ff3).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: RELAX NG](https://en.wikipedia.org/wiki/RELAX_NG) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlRelaxNGSetResourceLoader`](../../docs/core_catalog/bindings/document.lm2#L103377)

  Set the callback function used to load external resources.

  **Call shape [`xmlRelaxNGSetResourceLoader`](../../docs/core_catalog/bindings/document.lm2#L103377):**

  ```lm2
  document\schema\libxml2\xmlRelaxNGSetResourceLoader(input_ctxt input_loader input_vctxt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [relaxng.c:7506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Frelaxng.c&lang=en#line-7506)

  Source: [relaxng.c:7498](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/relaxng.c#L7498) · [relaxng.h:161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/relaxng.h#L161)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_141937968467cf93).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: RELAX NG](https://en.wikipedia.org/wiki/RELAX_NG) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaDump`](../../docs/core_catalog/bindings/document.lm2#L103329)

  Dump a Schema structure.

  **Call shape [`xmlSchemaDump`](../../docs/core_catalog/bindings/document.lm2#L103329):**

  ```lm2
  document\schema\libxml2\xmlSchemaDump(input_output input_schema)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlschemas.c:4437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=en#line-4437)

  Source: [xmlschemas.c:4430](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemas.c#L4430) · [xmlschemas.h:171](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemas.h#L171)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_12d9b63627f4c62a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML Schema (W3C)](https://en.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaFree`](../../docs/core_catalog/bindings/document.lm2#L104242)

  Deallocate a Schema structure.

  **Call shape [`xmlSchemaFree`](../../docs/core_catalog/bindings/document.lm2#L104242):**

  ```lm2
  document\schema\libxml2\xmlSchemaFree(input_schema)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlschemas.c:4043](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=en#line-4043)

  Source: [xmlschemas.c:4037](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemas.c#L4037) · [xmlschemas.h:168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemas.h#L168)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_3d03f0a384df2353).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: XML Schema (W3C)](https://en.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaFreeWildcard`](../../docs/core_catalog/bindings/document.lm2#L104460)

  Deallocates a wildcard structure.

  **Call shape [`xmlSchemaFreeWildcard`](../../docs/core_catalog/bindings/document.lm2#L104460):**

  ```lm2
  document\schema\libxml2\xmlSchemaFreeWildcard(input_wildcard)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlschemas.c:3751](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=en#line-3751)

  Source: [xmlschemas.c:3745](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemas.c#L3745) · [schemasInternals.h:798](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/schemasInternals.h#L798)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_fa1d585976e79765).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: XML Schema (W3C)](https://en.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaSAXPlug`](../../docs/core_catalog/bindings/document.lm2#L103847)

  Plug a SAX based validation layer in a SAX parsing event flow. The original `saxptr` and `dataptr` data are replaced by new pointers but the calls to the original will be maintained.

  **Result:** a pointer to a data structure needed to unplug the validation layer
  or NULL in case of errors.

  **Call shape [`xmlSchemaSAXPlug`](../../docs/core_catalog/bindings/document.lm2#L103847):**

  ```lm2
  document\schema\libxml2\xmlSchemaSAXPlug(input_ctxt input_sax input_user_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlschemas.c:28114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=en#line-28114)

  Source: [xmlschemas.c:28102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemas.c#L28102) · [xmlschemas.h:231](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemas.h#L231)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_faf3c475d9daec57).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML Schema (W3C)](https://en.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaSAXUnplug`](../../docs/core_catalog/bindings/document.lm2#L104298)

  Unplug a SAX based validation layer in a SAX parsing event flow. The original pointers used in the call are restored.

  **Result:** 0 in case of success and -1 in case of failure.

  **Call shape [`xmlSchemaSAXUnplug`](../../docs/core_catalog/bindings/document.lm2#L104298):**

  ```lm2
  document\schema\libxml2\xmlSchemaSAXUnplug(input_plug)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlschemas.c:28254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=en#line-28254)

  Source: [xmlschemas.c:28246](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemas.c#L28246) · [xmlschemas.h:235](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemas.h#L235)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_2f8220b82ed3aae4).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML Schema (W3C)](https://en.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaSetResourceLoader`](../../docs/core_catalog/bindings/document.lm2#L103610)

  Register a callback function that will be called to load documents or external entities.

  **Call shape [`xmlSchemaSetResourceLoader`](../../docs/core_catalog/bindings/document.lm2#L103610):**

  ```lm2
  document\schema\libxml2\xmlSchemaSetResourceLoader(input_ctxt input_loader input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlschemas.c:21058](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=en#line-21058)

  Source: [xmlschemas.c:21048](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemas.c#L21048) · [xmlschemas.h:159](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemas.h#L159)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_52d231474efe2021).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML Schema (W3C)](https://en.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchematronFree`](../../docs/core_catalog/bindings/document.lm2#L104470)

  Deallocate a Schematron structure.

  **Call shape [`xmlSchematronFree`](../../docs/core_catalog/bindings/document.lm2#L104470):**

  ```lm2
  document\schema\libxml2\xmlSchematronFree(input_schema)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [schematron.c:609](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fschematron.c&lang=en#line-609)

  Source: [schematron.c:603](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/schematron.c#L603) · [schematron.h:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/schematron.h#L107)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_9f58a1ff38960f93).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Schematron](https://en.wikipedia.org/wiki/Schematron) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

[All operator groups](../operators.en.md)
