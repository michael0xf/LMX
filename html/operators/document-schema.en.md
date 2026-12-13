# Data schemas

Data schemas — the libxml2 library.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\schema`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| libxml2 | [Help](../../docs/core_catalog/bindings/scientific_formats_libxml2.help.lm2) · [Example](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L103074) | XML parsing, creation and editing, XPath queries and document validation. |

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

- [`document\schema\xmlRelaxNGFreeParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L104067)

  Free the resources associated to the schema parser context

  **Call shape [`xmlRelaxNGFreeParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L104067):**

  ```lm2
  document\schema\libxml2\xmlRelaxNGFreeParserCtxt(input_ctxt)
  ```

  **C implementation:** [relaxng.c:6640](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Frelaxng.c&lang=en#line-6640)

  Source: [relaxng.c:6634](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Frelaxng.c&lang=en#line-6634) · [relaxng.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Frelaxng.h&lang=en#line-144) · [LMX adapter: document.lm2:104062](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-104062)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_edd43ea7ef1285a4).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: RELAX NG](https://en.wikipedia.org/wiki/RELAX_NG) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlRelaxNGGetParserErrors`](../../docs/core_catalog/bindings/document.lm2#L103207)

  Get the callback information used to handle errors for a validation context

  **Result:** -1 in case of failure, 0 otherwise.

  **Call shape [`xmlRelaxNGGetParserErrors`](../../docs/core_catalog/bindings/document.lm2#L103207):**

  ```lm2
  document\schema\libxml2\xmlRelaxNGGetParserErrors(input_ctxt input_err input_warn input_ctx)
  ```

  **C implementation:** [relaxng.c:7463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Frelaxng.c&lang=en#line-7463)

  Source: [relaxng.c:7453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Frelaxng.c&lang=en#line-7453) · [relaxng.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Frelaxng.h&lang=en#line-151) · [LMX adapter: document.lm2:103194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-103194)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_8db008324cb2a3c0).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: RELAX NG](https://en.wikipedia.org/wiki/RELAX_NG) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlRelaxNGNewDocParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L104000)

  Create an XML RelaxNGs parser context for that document.

  **Result:** the parser context or NULL in case of error

  **Call shape [`xmlRelaxNGNewDocParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L104000):**

  ```lm2
  document\schema\libxml2\xmlRelaxNGNewDocParserCtxt(input_doc)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Create an XML RelaxNGs parser context for that document.

  Note: since the process of compiling a RelaxNG schemas modifies the document, the `doc` parameter is duplicated internally.

  </details>

  **C implementation:** [relaxng.c:6609](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Frelaxng.c&lang=en#line-6609)

  Source: [relaxng.c:6600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Frelaxng.c&lang=en#line-6600) · [relaxng.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Frelaxng.h&lang=en#line-133) · [LMX adapter: document.lm2:103992](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-103992)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_0551e56f3ba54824).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: RELAX NG](https://en.wikipedia.org/wiki/RELAX_NG) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlRelaxNGNewMemParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L103132)

  Create an XML RelaxNGs parse context for that memory buffer expected to contain an XML RelaxNGs file.

  **Result:** the parser context or NULL in case of error

  **Call shape [`xmlRelaxNGNewMemParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L103132):**

  ```lm2
  document\schema\libxml2\xmlRelaxNGNewMemParserCtxt(input_buffer input_size)
  ```

  **C implementation:** [relaxng.c:6581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Frelaxng.c&lang=en#line-6581)

  Source: [relaxng.c:6572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Frelaxng.c&lang=en#line-6572) · [relaxng.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Frelaxng.h&lang=en#line-130) · [LMX adapter: document.lm2:103123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-103123)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_f6645ef65b26f497).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: RELAX NG](https://en.wikipedia.org/wiki/RELAX_NG) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlRelaxNGNewParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L103096)

  Interfaces for parsing.

  **Result:** the parser context or NULL in case of error

  **Call shape [`xmlRelaxNGNewParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L103096):**

  ```lm2
  document\schema\libxml2\xmlRelaxNGNewParserCtxt(input_URL)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Create an XML RelaxNGs parse context for that file/resource expected
  to contain an XML RelaxNGs file.

  </details>

  **C implementation:** [relaxng.c:6554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Frelaxng.c&lang=en#line-6554)

  Source: [relaxng.c:6546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Frelaxng.c&lang=en#line-6546) · [relaxng.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Frelaxng.h&lang=en#line-124) · [LMX adapter: document.lm2:103089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-103089)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_21c9de437ebed88d).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: RELAX NG](https://en.wikipedia.org/wiki/RELAX_NG) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlRelaxNGParse`](../../docs/core_catalog/bindings/document.lm2#L104058)

  parse a schema definition resource and build an internal XML Schema structure which can be used to validate instances.

  **Result:** the internal XML RelaxNG structure built from the resource or
  NULL in case of error

  **Call shape [`xmlRelaxNGParse`](../../docs/core_catalog/bindings/document.lm2#L104058):**

  ```lm2
  document\schema\libxml2\xmlRelaxNGParse(input_ctxt)
  ```

  **C implementation:** [relaxng.c:7282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Frelaxng.c&lang=en#line-7282)

  Source: [relaxng.c:7273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Frelaxng.c&lang=en#line-7273) · [relaxng.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Frelaxng.h&lang=en#line-165) · [LMX adapter: document.lm2:104050](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-104050)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_47138d3e34286d41).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: RELAX NG](https://en.wikipedia.org/wiki/RELAX_NG) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlRelaxNGSetParserErrors`](../../docs/core_catalog/bindings/document.lm2#L103223)

  Set the callback functions used to handle errors for a validation context

  **Call shape [`xmlRelaxNGSetParserErrors`](../../docs/core_catalog/bindings/document.lm2#L103223):**

  ```lm2
  document\schema\libxml2\xmlRelaxNGSetParserErrors(input_ctxt input_err input_warn input_ctx)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Use #xmlRelaxNGSetParserStructuredErrors.

  </details>

  **C implementation:** [relaxng.c:7441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Frelaxng.c&lang=en#line-7441)

  Source: [relaxng.c:7430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Frelaxng.c&lang=en#line-7430) · [relaxng.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Frelaxng.h&lang=en#line-146) · [LMX adapter: document.lm2:103212](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-103212)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_4299551a5cb74018).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: RELAX NG](https://en.wikipedia.org/wiki/RELAX_NG) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlRelaxNGSetParserStructuredErrors`](../../docs/core_catalog/bindings/document.lm2#L103251)

  Set the callback functions used to handle errors for a parsing context

  **Call shape [`xmlRelaxNGSetParserStructuredErrors`](../../docs/core_catalog/bindings/document.lm2#L103251):**

  ```lm2
  document\schema\libxml2\xmlRelaxNGSetParserStructuredErrors(input_ctxt input_serror input_ctx)
  ```

  **C implementation:** [relaxng.c:7486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Frelaxng.c&lang=en#line-7486)

  Source: [relaxng.c:7478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Frelaxng.c&lang=en#line-7478) · [relaxng.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Frelaxng.h&lang=en#line-156) · [LMX adapter: document.lm2:103242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-103242)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_0593ebda47c1f648).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: RELAX NG](https://en.wikipedia.org/wiki/RELAX_NG) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaFreeParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L104147)

  Free the resources associated to the schema parser context

  **Call shape [`xmlSchemaFreeParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L104147):**

  ```lm2
  document\schema\libxml2\xmlSchemaFreeParserCtxt(input_ctxt)
  ```

  **C implementation:** [xmlschemas.c:12242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=en#line-12242)

  Source: [xmlschemas.c:12236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=en#line-12236) · [xmlschemas.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlschemas.h&lang=en#line-143) · [LMX adapter: document.lm2:104142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-104142)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_52b9a0ead090de78).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: XML Schema (W3C)](https://en.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaGetParserErrors`](../../docs/core_catalog/bindings/document.lm2#L103460)

  Get the callback information used to handle errors for a parser context

  **Result:** -1 in case of failure, 0 otherwise

  **Call shape [`xmlSchemaGetParserErrors`](../../docs/core_catalog/bindings/document.lm2#L103460):**

  ```lm2
  document\schema\libxml2\xmlSchemaGetParserErrors(input_ctxt input_err input_warn input_ctx)
  ```

  **C implementation:** [xmlschemas.c:21033](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=en#line-21033)

  Source: [xmlschemas.c:21023](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=en#line-21023) · [xmlschemas.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlschemas.h&lang=en#line-154) · [LMX adapter: document.lm2:103447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-103447)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_ea587561a2aedd12).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML Schema (W3C)](https://en.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaNewDocParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L104012)

  Create an XML Schemas parse context for that document. NB. The document may be modified during the parsing process.

  **Result:** the parser context or NULL in case of error

  **Call shape [`xmlSchemaNewDocParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L104012):**

  ```lm2
  document\schema\libxml2\xmlSchemaNewDocParserCtxt(input_doc)
  ```

  **C implementation:** [xmlschemas.c:12219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=en#line-12219)

  Source: [xmlschemas.c:12211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=en#line-12211) · [xmlschemas.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlschemas.h&lang=en#line-141) · [LMX adapter: document.lm2:104004](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-104004)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_582cd48b867da6e4).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: XML Schema (W3C)](https://en.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaNewMemParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L103145)

  Create an XML Schemas parse context for that memory buffer expected to contain an XML Schemas file.

  **Result:** the parser context or NULL in case of error

  **Call shape [`xmlSchemaNewMemParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L103145):**

  ```lm2
  document\schema\libxml2\xmlSchemaNewMemParserCtxt(input_buffer input_size)
  ```

  **C implementation:** [xmlschemas.c:12196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=en#line-12196)

  Source: [xmlschemas.c:12187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=en#line-12187) · [xmlschemas.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlschemas.h&lang=en#line-138) · [LMX adapter: document.lm2:103136](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-103136)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_ac08c67f344d354b).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: XML Schema (W3C)](https://en.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaNewParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L103107)

  Interfaces for parsing.

  **Result:** the parser context or NULL in case of error

  **Call shape [`xmlSchemaNewParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L103107):**

  ```lm2
  document\schema\libxml2\xmlSchemaNewParserCtxt(input_URL)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Create an XML Schemas parse context for that file/resource expected
  to contain an XML Schemas file.

  </details>

  **C implementation:** [xmlschemas.c:12172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=en#line-12172)

  Source: [xmlschemas.c:12164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=en#line-12164) · [xmlschemas.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlschemas.h&lang=en#line-132) · [LMX adapter: document.lm2:103100](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-103100)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_842bab1cdfd8ee65).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: XML Schema (W3C)](https://en.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaParse`](../../docs/core_catalog/bindings/document.lm2#L104138)

  parse a schema definition resource and build an internal XML Schema structure which can be used to validate instances.

  **Result:** the internal XML Schema structure built from the resource or
  NULL in case of error

  **Call shape [`xmlSchemaParse`](../../docs/core_catalog/bindings/document.lm2#L104138):**

  ```lm2
  document\schema\libxml2\xmlSchemaParse(input_ctxt)
  ```

  **C implementation:** [xmlschemas.c:20865](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=en#line-20865)

  Source: [xmlschemas.c:20856](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=en#line-20856) · [xmlschemas.h:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlschemas.h&lang=en#line-166) · [LMX adapter: document.lm2:104130](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-104130)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_d5b2f33b6dda9c70).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML Schema (W3C)](https://en.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaSetParserErrors`](../../docs/core_catalog/bindings/document.lm2#L103490)

  Set the callback functions used to handle errors for a validation context

  **Call shape [`xmlSchemaSetParserErrors`](../../docs/core_catalog/bindings/document.lm2#L103490):**

  ```lm2
  document\schema\libxml2\xmlSchemaSetParserErrors(input_ctxt input_err input_warn input_ctx)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Use xmlSchemaSetParserStructuredErrors.

  </details>

  **C implementation:** [xmlschemas.c:20990](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=en#line-20990)

  Source: [xmlschemas.c:20979](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=en#line-20979) · [xmlschemas.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlschemas.h&lang=en#line-145) · [LMX adapter: document.lm2:103479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-103479)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_57ff95941479e884).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML Schema (W3C)](https://en.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaSetParserStructuredErrors`](../../docs/core_catalog/bindings/document.lm2#L103504)

  Set the structured error callback

  **Call shape [`xmlSchemaSetParserStructuredErrors`](../../docs/core_catalog/bindings/document.lm2#L103504):**

  ```lm2
  document\schema\libxml2\xmlSchemaSetParserStructuredErrors(input_ctxt input_serror input_ctx)
  ```

  **C implementation:** [xmlschemas.c:21011](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=en#line-21011)

  Source: [xmlschemas.c:21003](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=en#line-21003) · [xmlschemas.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlschemas.h&lang=en#line-150) · [LMX adapter: document.lm2:103495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-103495)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_36350cdd71c80319).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML Schema (W3C)](https://en.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaValidCtxtGetParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L104301)

  allow access to the parser context of the schema validation context

  **Result:** the parser context of the schema validation context or NULL
  in case of error.

  **Call shape [`xmlSchemaValidCtxtGetParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L104301):**

  ```lm2
  document\schema\libxml2\xmlSchemaValidCtxtGetParserCtxt(input_ctxt)
  ```

  <a id="worked-capi_f5e012e8fa0c6a46"></a>
  **LMX example · `xmlSchemaValidCtxtGetParserCtxt`**

  Save the address returned by `xmlSchemaValidCtxtGetParserCtxt` and check it before accessing the data.

  ```lm2
  @document\schema\libxml2\xmlParserCtxt: address := document\schema\libxml2\xmlSchemaValidCtxtGetParserCtxt(ctxt)
  int: hasAddress := address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  **C implementation:** [xmlschemas.c:28485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=en#line-28485)

  Source: [xmlschemas.c:28477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=en#line-28477) · [xmlschemas.h:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlschemas.h&lang=en#line-222) · [LMX adapter: document.lm2:104294](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-104294)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_f5e012e8fa0c6a46).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML Schema (W3C)](https://en.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchematronFreeParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L104354)

  Free the resources associated to the schema parser context

  **Call shape [`xmlSchematronFreeParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L104354):**

  ```lm2
  document\schema\libxml2\xmlSchematronFreeParserCtxt(input_ctxt)
  ```

  **C implementation:** [schematron.c:742](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fschematron.c&lang=en#line-742)

  Source: [schematron.c:736](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fschematron.c&lang=en#line-736) · [schematron.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fschematron.h&lang=en#line-89) · [LMX adapter: document.lm2:104349](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-104349)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_45b81e7f32ba115a).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Schematron](https://en.wikipedia.org/wiki/Schematron) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchematronNewDocParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L104024)

  Create an XML Schematrons parse context for that document. NB. The document may be modified during the parsing process.

  **Result:** the parser context or NULL in case of error

  **Call shape [`xmlSchematronNewDocParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L104024):**

  ```lm2
  document\schema\libxml2\xmlSchematronNewDocParserCtxt(input_doc)
  ```

  **C implementation:** [schematron.c:707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fschematron.c&lang=en#line-707)

  Source: [schematron.c:699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fschematron.c&lang=en#line-699) · [schematron.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fschematron.h&lang=en#line-87) · [LMX adapter: document.lm2:104016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-104016)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_a529afd5db21dcb3).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Schematron](https://en.wikipedia.org/wiki/Schematron) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchematronNewMemParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L103158)

  Create an XML Schematrons parse context for that memory buffer expected to contain an XML Schematrons file.

  **Result:** the parser context or NULL in case of error

  **Call shape [`xmlSchematronNewMemParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L103158):**

  ```lm2
  document\schema\libxml2\xmlSchematronNewMemParserCtxt(input_buffer input_size)
  ```

  **C implementation:** [schematron.c:672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fschematron.c&lang=en#line-672)

  Source: [schematron.c:663](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fschematron.c&lang=en#line-663) · [schematron.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fschematron.h&lang=en#line-84) · [LMX adapter: document.lm2:103149](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-103149)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_caba5ddd743b6554).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Schematron](https://en.wikipedia.org/wiki/Schematron) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchematronNewParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L103118)

  Interfaces for parsing.

  **Result:** the parser context or NULL in case of error

  **Call shape [`xmlSchematronNewParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L103118):**

  ```lm2
  document\schema\libxml2\xmlSchematronNewParserCtxt(input_URL)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Create an XML Schematrons parse context for that file/resource expected
  to contain an XML Schematrons file.

  </details>

  **C implementation:** [schematron.c:634](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fschematron.c&lang=en#line-634)

  Source: [schematron.c:626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fschematron.c&lang=en#line-626) · [schematron.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fschematron.h&lang=en#line-78) · [LMX adapter: document.lm2:103111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-103111)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_bdcd0b0e36cea262).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Schematron](https://en.wikipedia.org/wiki/Schematron) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchematronParse`](../../docs/core_catalog/bindings/document.lm2#L104345)

  ** XMLPUBFUN void xmlSchematronSetParserErrors(xmlSchematronParserCtxt *ctxt, xmlSchematronValidityErrorFunc err, xmlSchematronValidityWarningFunc warn, void *ctx); XMLPUBFUN int xmlSchematronGetParserErrors(xmlSchematronParserCtxt *ctxt, xmlSchematronValidityErrorFunc * err, xmlSchematronValidityWarningFunc * warn, void **ctx); XMLPUBFUN int xmlSchematronIsValid (xmlSchematronValidCtxt *ctxt); ***

  **Result:** the internal XML Schematron structure built from the resource or
  NULL in case of error

  **Call shape [`xmlSchematronParse`](../../docs/core_catalog/bindings/document.lm2#L104345):**

  ```lm2
  document\schema\libxml2\xmlSchematronParse(input_ctxt)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  parse a schema definition resource and build an internal
  XML Schema structure which can be used to validate instances.

  </details>

  **C implementation:** [schematron.c:1217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fschematron.c&lang=en#line-1217)

  Source: [schematron.c:1208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fschematron.c&lang=en#line-1208) · [schematron.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fschematron.h&lang=en#line-90) · [LMX adapter: document.lm2:104335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-104335)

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

- [`document\schema\xmlRelaxNGFreeValidCtxt`](../../docs/core_catalog/bindings/document.lm2#L104077)

  Free the resources associated to the schema validation context

  **Call shape [`xmlRelaxNGFreeValidCtxt`](../../docs/core_catalog/bindings/document.lm2#L104077):**

  ```lm2
  document\schema\libxml2\xmlRelaxNGFreeValidCtxt(input_ctxt)
  ```

  **C implementation:** [relaxng.c:10617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Frelaxng.c&lang=en#line-10617)

  Source: [relaxng.c:10611](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Frelaxng.c&lang=en#line-10611) · [relaxng.h:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Frelaxng.h&lang=en#line-197) · [LMX adapter: document.lm2:104072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-104072)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_99a2cb5b5c539810).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: RELAX NG](https://en.wikipedia.org/wiki/RELAX_NG) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlRelaxNGGetValidErrors`](../../docs/core_catalog/bindings/document.lm2#L103331)

  Get the error and warning callback information

  **Result:** -1 in case of error and 0 otherwise

  **Call shape [`xmlRelaxNGGetValidErrors`](../../docs/core_catalog/bindings/document.lm2#L103331):**

  ```lm2
  document\schema\libxml2\xmlRelaxNGGetValidErrors(input_ctxt input_err input_warn input_ctx)
  ```

  **C implementation:** [relaxng.c:10704](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Frelaxng.c&lang=en#line-10704)

  Source: [relaxng.c:10694](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Frelaxng.c&lang=en#line-10694) · [relaxng.h:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Frelaxng.h&lang=en#line-187) · [LMX adapter: document.lm2:103318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-103318)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_7207404a2bf91253).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: RELAX NG](https://en.wikipedia.org/wiki/RELAX_NG) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlRelaxNGNewValidCtxt`](../../docs/core_catalog/bindings/document.lm2#L104036)

  Create an XML RelaxNGs validation context based on the given schema

  **Result:** the validation context or NULL in case of error

  **Call shape [`xmlRelaxNGNewValidCtxt`](../../docs/core_catalog/bindings/document.lm2#L104036):**

  ```lm2
  document\schema\libxml2\xmlRelaxNGNewValidCtxt(input_schema)
  ```

  **C implementation:** [relaxng.c:10587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Frelaxng.c&lang=en#line-10587)

  Source: [relaxng.c:10580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Frelaxng.c&lang=en#line-10580) · [relaxng.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Frelaxng.h&lang=en#line-195) · [LMX adapter: document.lm2:104029](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-104029)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_6b96e8ca3e8a6b4c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: RELAX NG](https://en.wikipedia.org/wiki/RELAX_NG) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlRelaxNGSetValidErrors`](../../docs/core_catalog/bindings/document.lm2#L103347)

  Interfaces for validating

  **Call shape [`xmlRelaxNGSetValidErrors`](../../docs/core_catalog/bindings/document.lm2#L103347):**

  ```lm2
  document\schema\libxml2\xmlRelaxNGSetValidErrors(input_ctxt input_err input_warn input_ctx)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Set the error and warning callback information

  deprecated: Use #xmlRelaxNGSetValidStructuredErrors.

  </details>

  **C implementation:** [relaxng.c:10663](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Frelaxng.c&lang=en#line-10663)

  Source: [relaxng.c:10652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Frelaxng.c&lang=en#line-10652) · [relaxng.h:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Frelaxng.h&lang=en#line-178) · [LMX adapter: document.lm2:103336](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-103336)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_95dcad58cd11cdff).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: RELAX NG](https://en.wikipedia.org/wiki/RELAX_NG) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlRelaxNGSetValidStructuredErrors`](../../docs/core_catalog/bindings/document.lm2#L103361)

  Set the structured error callback

  **Call shape [`xmlRelaxNGSetValidStructuredErrors`](../../docs/core_catalog/bindings/document.lm2#L103361):**

  ```lm2
  document\schema\libxml2\xmlRelaxNGSetValidStructuredErrors(input_ctxt input_serror input_ctx)
  ```

  **C implementation:** [relaxng.c:10683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Frelaxng.c&lang=en#line-10683)

  Source: [relaxng.c:10675](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Frelaxng.c&lang=en#line-10675) · [relaxng.h:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Frelaxng.h&lang=en#line-192) · [LMX adapter: document.lm2:103352](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-103352)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_12b35e516be1e3bc).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: RELAX NG](https://en.wikipedia.org/wiki/RELAX_NG) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlRelaxNGValidCtxtClearErrors`](../../docs/core_catalog/bindings/document.lm2#L104083)

  Clear errors in the context, allowing to recover from errors during streaming validation and continue it

  **Call shape [`xmlRelaxNGValidCtxtClearErrors`](../../docs/core_catalog/bindings/document.lm2#L104083):**

  ```lm2
  document\schema\libxml2\xmlRelaxNGValidCtxtClearErrors(input_ctxt)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  it doesn's reset the last internal libxml2 error

  </details>

  **C implementation:** [relaxng.c:8289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Frelaxng.c&lang=en#line-8289)

  Source: [relaxng.c:8281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Frelaxng.c&lang=en#line-8281) · [relaxng.h:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Frelaxng.h&lang=en#line-221) · [LMX adapter: document.lm2:104072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-104072)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_e3edaf5347e60a1c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: RELAX NG](https://en.wikipedia.org/wiki/RELAX_NG) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlRelaxNGValidateDoc`](../../docs/core_catalog/bindings/document.lm2#L103281)

  Validate a document tree in memory.

  **Result:** 0 if the document is valid, a positive error code
  number otherwise and -1 in case of internal or API error.

  **Call shape [`xmlRelaxNGValidateDoc`](../../docs/core_catalog/bindings/document.lm2#L103281):**

  ```lm2
  document\schema\libxml2\xmlRelaxNGValidateDoc(input_ctxt input_doc)
  ```

  **C implementation:** [relaxng.c:10728](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Frelaxng.c&lang=en#line-10728)

  Source: [relaxng.c:10719](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Frelaxng.c&lang=en#line-10719) · [relaxng.h:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Frelaxng.h&lang=en#line-199) · [LMX adapter: document.lm2:103271](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-103271)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_5c1598d3ec537bb3).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: RELAX NG](https://en.wikipedia.org/wiki/RELAX_NG) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlRelaxNGValidateFullElement`](../../docs/core_catalog/bindings/document.lm2#L103296)

  **Call shape [`xmlRelaxNGValidateFullElement`](../../docs/core_catalog/bindings/document.lm2#L103296):**

  ```lm2
  document\schema\libxml2\xmlRelaxNGValidateFullElement(input_ctxt input_doc input_elem)
  ```

  **C implementation:** [relaxng.c:8255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Frelaxng.c&lang=en#line-8255)

  Source: [relaxng.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Frelaxng.h&lang=en#line-217) · [LMX adapter: document.lm2:103286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-103286)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_77f8c2fa70793cc7).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: RELAX NG](https://en.wikipedia.org/wiki/RELAX_NG) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlRelaxNGValidatePopElement`](../../docs/core_catalog/bindings/document.lm2#L103304)

  **Call shape [`xmlRelaxNGValidatePopElement`](../../docs/core_catalog/bindings/document.lm2#L103304):**

  ```lm2
  document\schema\libxml2\xmlRelaxNGValidatePopElement(input_ctxt input_doc input_elem)
  ```

  **C implementation:** [relaxng.c:8216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Frelaxng.c&lang=en#line-8216)

  Source: [relaxng.h:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Frelaxng.h&lang=en#line-213) · [LMX adapter: document.lm2:103286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-103286)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_76a54eab0badb0a7).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: RELAX NG](https://en.wikipedia.org/wiki/RELAX_NG) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlRelaxNGValidatePushCData`](../../docs/core_catalog/bindings/document.lm2#L103266)

  **Call shape [`xmlRelaxNGValidatePushCData`](../../docs/core_catalog/bindings/document.lm2#L103266):**

  ```lm2
  document\schema\libxml2\xmlRelaxNGValidatePushCData(input_ctxt input_data input_len)
  ```

  **C implementation:** [relaxng.c:8182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Frelaxng.c&lang=en#line-8182)

  Source: [relaxng.h:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Frelaxng.h&lang=en#line-209) · [LMX adapter: document.lm2:103256](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-103256)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_d525d6f1aa3a0b53).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: RELAX NG](https://en.wikipedia.org/wiki/RELAX_NG) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlRelaxNGValidatePushElement`](../../docs/core_catalog/bindings/document.lm2#L103313)

  Interfaces for progressive validation when possible

  **Call shape [`xmlRelaxNGValidatePushElement`](../../docs/core_catalog/bindings/document.lm2#L103313):**

  ```lm2
  document\schema\libxml2\xmlRelaxNGValidatePushElement(input_ctxt input_doc input_elem)
  ```

  **C implementation:** [relaxng.c:8100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Frelaxng.c&lang=en#line-8100)

  Source: [relaxng.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Frelaxng.h&lang=en#line-201) · [LMX adapter: document.lm2:103286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-103286) · [relaxng.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Frelaxng.h&lang=en#line-205) · [LMX adapter: document.lm2:103286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-103286)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_b528cd322c4a4e45).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: RELAX NG](https://en.wikipedia.org/wiki/RELAX_NG) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaCheckFacet`](../../docs/core_catalog/bindings/document.lm2#L103395)

  **Call shape [`xmlSchemaCheckFacet`](../../docs/core_catalog/bindings/document.lm2#L103395):**

  ```lm2
  document\schema\libxml2\xmlSchemaCheckFacet(input_facet input_typeDecl input_ctxt input_name)
  ```

  **C implementation:** [xmlschemas.c:18233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=en#line-18233)

  Source: [xmlschemastypes.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlschemastypes.h&lang=en#line-73) · [LMX adapter: document.lm2:103384](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-103384)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_1bded102475c3ca5).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML Schema (W3C)](https://en.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaFreeFacet`](../../docs/core_catalog/bindings/document.lm2#L104125)

  Deallocate a Schema Facet structure.

  **Call shape [`xmlSchemaFreeFacet`](../../docs/core_catalog/bindings/document.lm2#L104125):**

  ```lm2
  document\schema\libxml2\xmlSchemaFreeFacet(input_facet)
  ```

  **C implementation:** [xmlschemas.c:3883](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=en#line-3883)

  Source: [xmlschemas.c:3877](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=en#line-3877) · [xmlschemastypes.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlschemastypes.h&lang=en#line-78) · [LMX adapter: document.lm2:104120](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-104120)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_9349ed60fa48d5d3).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: XML Schema (W3C)](https://en.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaFreeValidCtxt`](../../docs/core_catalog/bindings/document.lm2#L104310)

  Free the resources associated to the schema validation context

  **Call shape [`xmlSchemaFreeValidCtxt`](../../docs/core_catalog/bindings/document.lm2#L104310):**

  ```lm2
  document\schema\libxml2\xmlSchemaFreeValidCtxt(input_ctxt)
  ```

  **C implementation:** [xmlschemas.c:27214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=en#line-27214)

  Source: [xmlschemas.c:27208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=en#line-27208) · [xmlschemas.h:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlschemas.h&lang=en#line-203) · [LMX adapter: document.lm2:104305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-104305)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_7a144a26eb6b3e99).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: XML Schema (W3C)](https://en.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaGetFacetValueAsULong`](../../docs/core_catalog/bindings/document.lm2#L104116)

  Extract the value of a facet

  **Result:** the value as a long

  **Call shape [`xmlSchemaGetFacetValueAsULong`](../../docs/core_catalog/bindings/document.lm2#L104116):**

  ```lm2
  document\schema\libxml2\xmlSchemaGetFacetValueAsULong(input_facet)
  ```

  **C implementation:** [xmlschemastypes.c:5226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=en#line-5226)

  Source: [xmlschemastypes.c:5219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=en#line-5219) · [xmlschemastypes.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlschemastypes.h&lang=en#line-99) · [LMX adapter: document.lm2:104109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-104109)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_0f6175201f62d378).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML Schema (W3C)](https://en.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaGetValidErrors`](../../docs/core_catalog/bindings/document.lm2#L103782)

  Get the error and warning callback information

  **Result:** -1 in case of error and 0 otherwise

  **Call shape [`xmlSchemaGetValidErrors`](../../docs/core_catalog/bindings/document.lm2#L103782):**

  ```lm2
  document\schema\libxml2\xmlSchemaGetValidErrors(input_ctxt input_err input_warn input_ctx)
  ```

  **C implementation:** [xmlschemas.c:27365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=en#line-27365)

  Source: [xmlschemas.c:27355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=en#line-27355) · [xmlschemas.h:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlschemas.h&lang=en#line-187) · [LMX adapter: document.lm2:103769](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-103769)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_dc4f26d91f52dad5).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML Schema (W3C)](https://en.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaIsBuiltInTypeFacet`](../../docs/core_catalog/bindings/document.lm2#L103519)

  Evaluates if a specific facet can be used in conjunction with a type.

  **Result:** 1 if the facet can be used with the given built-in type,
  0 otherwise and -1 in case the type is not a built-in type.

  **Call shape [`xmlSchemaIsBuiltInTypeFacet`](../../docs/core_catalog/bindings/document.lm2#L103519):**

  ```lm2
  document\schema\libxml2\xmlSchemaIsBuiltInTypeFacet(input_type input_facetType)
  ```

  **C implementation:** [xmlschemastypes.c:914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=en#line-914)

  Source: [xmlschemastypes.c:904](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=en#line-904) · [xmlschemastypes.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlschemastypes.h&lang=en#line-92) · [LMX adapter: document.lm2:103509](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-103509)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_c06183342f2ea1ea).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML Schema (W3C)](https://en.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaIsValid`](../../docs/core_catalog/bindings/document.lm2#L104283)

  Check if any error was detected during validation.

  **Result:** 1 if valid so far, 0 if errors were detected, and -1 in case
  of internal error.

  **Call shape [`xmlSchemaIsValid`](../../docs/core_catalog/bindings/document.lm2#L104283):**

  ```lm2
  document\schema\libxml2\xmlSchemaIsValid(input_ctxt)
  ```

  **C implementation:** [xmlschemas.c:27303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=en#line-27303)

  Source: [xmlschemas.c:27295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=en#line-27295) · [xmlschemas.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlschemas.h&lang=en#line-163) · [LMX adapter: document.lm2:104276](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-104276)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_9df9a38cb4896068).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML Schema (W3C)](https://en.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaNewFacet`](../../docs/core_catalog/bindings/document.lm2#L103932)

  Allocate a new Facet structure.

  **Result:** the newly allocated structure or NULL in case or error

  **Call shape [`xmlSchemaNewFacet`](../../docs/core_catalog/bindings/document.lm2#L103932):**

  ```lm2
  document\schema\libxml2\xmlSchemaNewFacet()
  ```

  **C implementation:** [xmlschemas.c:3292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=en#line-3292)

  Source: [xmlschemas.c:3286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=en#line-3286) · [xmlschemastypes.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlschemastypes.h&lang=en#line-71) · [LMX adapter: document.lm2:103925](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-103925)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_1ba562805f775f93).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: XML Schema (W3C)](https://en.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaNewValidCtxt`](../../docs/core_catalog/bindings/document.lm2#L104095)

  Create an XML Schemas validation context based on the given schema.

  **Result:** the validation context or NULL in case of error

  **Call shape [`xmlSchemaNewValidCtxt`](../../docs/core_catalog/bindings/document.lm2#L104095):**

  ```lm2
  document\schema\libxml2\xmlSchemaNewValidCtxt(input_schema)
  ```

  **C implementation:** [xmlschemas.c:27040](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=en#line-27040)

  Source: [xmlschemas.c:27033](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=en#line-27033) · [xmlschemas.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlschemas.h&lang=en#line-201) · [LMX adapter: document.lm2:104088](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-104088)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_d995251ffeb6ac2a).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: XML Schema (W3C)](https://en.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaSetValidErrors`](../../docs/core_catalog/bindings/document.lm2#L103798)

  Interfaces for validating

  **Call shape [`xmlSchemaSetValidErrors`](../../docs/core_catalog/bindings/document.lm2#L103798):**

  ```lm2
  document\schema\libxml2\xmlSchemaSetValidErrors(input_ctxt input_err input_warn input_ctx)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Set the error and warning callback information

  deprecated: Use xmlSchemaSetValidStructuredErrors.

  </details>

  **C implementation:** [xmlschemas.c:27321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=en#line-27321)

  Source: [xmlschemas.c:27310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=en#line-27310) · [xmlschemas.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlschemas.h&lang=en#line-174) · [LMX adapter: document.lm2:103787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-103787)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_6b3ec15c0619af36).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML Schema (W3C)](https://en.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaSetValidOptions`](../../docs/core_catalog/bindings/document.lm2#L103695)

  Sets the options to be used during the validation.

  **Result:** 0 in case of success, -1 in case of an
  API error.

  **Call shape [`xmlSchemaSetValidOptions`](../../docs/core_catalog/bindings/document.lm2#L103695):**

  ```lm2
  document\schema\libxml2\xmlSchemaSetValidOptions(input_ctxt input_options)
  ```

  **C implementation:** [xmlschemas.c:27390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=en#line-27390)

  Source: [xmlschemas.c:27381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=en#line-27381) · [xmlschemas.h:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlschemas.h&lang=en#line-192) · [LMX adapter: document.lm2:103686](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-103686)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_de835c04075256ec).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML Schema (W3C)](https://en.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaSetValidStructuredErrors`](../../docs/core_catalog/bindings/document.lm2#L103828)

  Set the structured error callback

  **Call shape [`xmlSchemaSetValidStructuredErrors`](../../docs/core_catalog/bindings/document.lm2#L103828):**

  ```lm2
  document\schema\libxml2\xmlSchemaSetValidStructuredErrors(input_ctxt input_serror input_ctx)
  ```

  **C implementation:** [xmlschemas.c:27342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=en#line-27342)

  Source: [xmlschemas.c:27334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=en#line-27334) · [xmlschemas.h:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlschemas.h&lang=en#line-183) · [LMX adapter: document.lm2:103819](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-103819)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_af2705333e6995f5).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML Schema (W3C)](https://en.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaValidCtxtGetOptions`](../../docs/core_catalog/bindings/document.lm2#L104290)

  Get the validation context options.

  **Result:** the option combination or -1 on error.

  **Call shape [`xmlSchemaValidCtxtGetOptions`](../../docs/core_catalog/bindings/document.lm2#L104290):**

  ```lm2
  document\schema\libxml2\xmlSchemaValidCtxtGetOptions(input_ctxt)
  ```

  **C implementation:** [xmlschemas.c:27419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=en#line-27419)

  Source: [xmlschemas.c:27412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=en#line-27412) · [xmlschemas.h:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlschemas.h&lang=en#line-198) · [LMX adapter: document.lm2:104276](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-104276)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_0c52ac8aae74b80c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML Schema (W3C)](https://en.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaValidateDoc`](../../docs/core_catalog/bindings/document.lm2#L103727)

  Validate a document tree in memory.

  **Result:** 0 if the document is schemas valid, a positive error code
  number otherwise and -1 in case of internal or API error.

  **Call shape [`xmlSchemaValidateDoc`](../../docs/core_catalog/bindings/document.lm2#L103727):**

  ```lm2
  document\schema\libxml2\xmlSchemaValidateDoc(input_ctxt input_instance)
  ```

  **C implementation:** [xmlschemas.c:27743](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=en#line-27743)

  Source: [xmlschemas.c:27734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=en#line-27734) · [xmlschemas.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlschemas.h&lang=en#line-205) · [LMX adapter: document.lm2:103717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-103717)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_28b159207855ac3e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML Schema (W3C)](https://en.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaValidateFacet`](../../docs/core_catalog/bindings/document.lm2#L103585)

  Check a value against a facet condition

  **Result:** 0 if the element is schemas valid, a positive error code
  number otherwise and -1 in case of internal or API error.

  **Call shape [`xmlSchemaValidateFacet`](../../docs/core_catalog/bindings/document.lm2#L103585):**

  ```lm2
  document\schema\libxml2\xmlSchemaValidateFacet(input_base input_facet input_value input_val)
  ```

  **C implementation:** [xmlschemastypes.c:5698](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=en#line-5698)

  Source: [xmlschemastypes.c:5687](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=en#line-5687) · [xmlschemastypes.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlschemastypes.h&lang=en#line-57) · [LMX adapter: document.lm2:103571](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-103571)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_3860ec41826034c9).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML Schema (W3C)](https://en.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaValidateFacetWhtsp`](../../docs/core_catalog/bindings/document.lm2#L103442)

  Check a value against a facet condition. This takes value normalization according to the specified whitespace types into account. Note that `value` needs to be the *normalized* value if the facet is of type "pattern".

  **Result:** 0 if the element is schemas valid, a positive error code
  number otherwise and -1 in case of internal or API error.

  **Call shape [`xmlSchemaValidateFacetWhtsp`](../../docs/core_catalog/bindings/document.lm2#L103442):**

  ```lm2
  document\schema\libxml2\xmlSchemaValidateFacetWhtsp(input_facet input_fws input_valType input_value input_val input_ws)
  ```

  **C implementation:** [xmlschemastypes.c:5735](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=en#line-5735)

  Source: [xmlschemastypes.c:5719](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=en#line-5719) · [xmlschemastypes.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlschemastypes.h&lang=en#line-62) · [LMX adapter: document.lm2:103423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-103423)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_3d717e92a1f8cc85).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML Schema (W3C)](https://en.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaValidateFile`](../../docs/core_catalog/bindings/document.lm2#L103681)

  **Call shape [`xmlSchemaValidateFile`](../../docs/core_catalog/bindings/document.lm2#L103681):**

  ```lm2
  document\schema\libxml2\xmlSchemaValidateFile(input_ctxt input_filename input_options)
  ```

  **C implementation:** [xmlschemas.c:28456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=en#line-28456)

  Source: [xmlschemas.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlschemas.h&lang=en#line-217) · [LMX adapter: document.lm2:103671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-103671)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_f4355913e7b61446).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML Schema (W3C)](https://en.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaValidateLengthFacet`](../../docs/core_catalog/bindings/document.lm2#L103606)

  Checka a value against a "length", "minLength" and "maxLength" facet; sets `length` to the computed length of `value`.

  **Result:** 0 if the value is valid, a positive error code
  otherwise and -1 in case of an internal or API error.

  **Call shape [`xmlSchemaValidateLengthFacet`](../../docs/core_catalog/bindings/document.lm2#L103606):**

  ```lm2
  document\schema\libxml2\xmlSchemaValidateLengthFacet(input_type input_facet input_value input_val input_length)
  ```

  **C implementation:** [xmlschemastypes.c:5415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=en#line-5415)

  Source: [xmlschemastypes.c:5402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=en#line-5402) · [xmlschemastypes.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlschemastypes.h&lang=en#line-101) · [LMX adapter: document.lm2:103590](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-103590)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_ced6a2a9ab31e0d2).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML Schema (W3C)](https://en.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaValidateLengthFacetWhtsp`](../../docs/core_catalog/bindings/document.lm2#L103418)

  Checka a value against a "length", "minLength" and "maxLength" facet; sets `length` to the computed length of `value`.

  **Result:** 0 if the value is valid, a positive error code
  otherwise and -1 in case of an internal or API error.

  **Call shape [`xmlSchemaValidateLengthFacetWhtsp`](../../docs/core_catalog/bindings/document.lm2#L103418):**

  ```lm2
  document\schema\libxml2\xmlSchemaValidateLengthFacetWhtsp(input_facet input_valType input_value input_val input_length input_ws)
  ```

  **C implementation:** [xmlschemastypes.c:5442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=en#line-5442)

  Source: [xmlschemastypes.c:5428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=en#line-5428) · [xmlschemastypes.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlschemastypes.h&lang=en#line-107) · [LMX adapter: document.lm2:103400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-103400)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_12c65157a23a485c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML Schema (W3C)](https://en.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaValidateListSimpleTypeFacet`](../../docs/core_catalog/bindings/document.lm2#L103379)

  Checks the value of a list simple type against a facet.

  **Result:** 0 if the value is valid, a positive error code
  number otherwise and -1 in case of an internal error.

  **Call shape [`xmlSchemaValidateListSimpleTypeFacet`](../../docs/core_catalog/bindings/document.lm2#L103379):**

  ```lm2
  document\schema\libxml2\xmlSchemaValidateListSimpleTypeFacet(input_facet input_value input_actualLen input_expectedLen)
  ```

  **C implementation:** [xmlschemastypes.c:5248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=en#line-5248)

  Source: [xmlschemastypes.c:5237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=en#line-5237) · [xmlschemastypes.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlschemastypes.h&lang=en#line-85) · [LMX adapter: document.lm2:103366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-103366)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_bf7d71cc925f12ab).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML Schema (W3C)](https://en.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaValidateOneElement`](../../docs/core_catalog/bindings/document.lm2#L103742)

  Validate a branch of a tree, starting with the given `elem`.

  **Result:** 0 if the element and its subtree is valid, a positive error
  code number otherwise and -1 in case of an internal or API error.

  **Call shape [`xmlSchemaValidateOneElement`](../../docs/core_catalog/bindings/document.lm2#L103742):**

  ```lm2
  document\schema\libxml2\xmlSchemaValidateOneElement(input_ctxt input_elem)
  ```

  **C implementation:** [xmlschemas.c:27720](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=en#line-27720)

  Source: [xmlschemas.c:27711](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=en#line-27711) · [xmlschemas.h:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlschemas.h&lang=en#line-208) · [LMX adapter: document.lm2:103732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-103732)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_1e6f559d01b14ac5).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML Schema (W3C)](https://en.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaValidatePredefinedType`](../../docs/core_catalog/bindings/document.lm2#L103536)

  Check that a value conforms to the lexical space of the predefined type. if true a value is computed and returned in `val`.

  **Result:** 0 if this validates, a positive error code number otherwise
  and -1 in case of internal or API error.

  **Call shape [`xmlSchemaValidatePredefinedType`](../../docs/core_catalog/bindings/document.lm2#L103536):**

  ```lm2
  document\schema\libxml2\xmlSchemaValidatePredefinedType(input_type input_value input_val)
  ```

  **C implementation:** [xmlschemastypes.c:3667](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=en#line-3667)

  Source: [xmlschemastypes.c:3656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=en#line-3656) · [xmlschemastypes.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlschemastypes.h&lang=en#line-48) · [LMX adapter: document.lm2:103524](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-103524)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_7311ec70747b5ae2).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML Schema (W3C)](https://en.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaValidateSetFilename`](../../docs/core_catalog/bindings/document.lm2#L103666)

  Workaround to provide file error reporting information when this is not provided by current APIs

  **Call shape [`xmlSchemaValidateSetFilename`](../../docs/core_catalog/bindings/document.lm2#L103666):**

  ```lm2
  document\schema\libxml2\xmlSchemaValidateSetFilename(input_vctxt input_filename)
  ```

  <a id="worked-capi_dc53c147eaa46319"></a>
  **LMX example · `xmlSchemaValidateSetFilename`**

  Call `xmlSchemaValidateSetFilename` only after a settings change.

  ```lm2
  if: settingsChanged
      document\schema\libxml2\xmlSchemaValidateSetFilename(vctxt filename)
      settingsChanged := 0
  ```

  The next pass skips the call. Set the flag again when the settings change.

  **C implementation:** [xmlschemas.c:27073](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=en#line-27073)

  Source: [xmlschemas.c:27065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=en#line-27065) · [xmlschemas.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlschemas.h&lang=en#line-195) · [LMX adapter: document.lm2:103659](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-103659)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_dc53c147eaa46319).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML Schema (W3C)](https://en.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaValidateSetLocator`](../../docs/core_catalog/bindings/document.lm2#L103814)

  Allows to set a locator function to the validation context, which will be used to provide file and line information since those are not provided as part of the SAX validation flow Setting `f` to NULL disable the locator.

  **Call shape [`xmlSchemaValidateSetLocator`](../../docs/core_catalog/bindings/document.lm2#L103814):**

  ```lm2
  document\schema\libxml2\xmlSchemaValidateSetLocator(input_vctxt input_f input_ctxt)
  ```

  **C implementation:** [xmlschemas.c:28289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=en#line-28289)

  Source: [xmlschemas.c:28277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=en#line-28277) · [xmlschemas.h:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlschemas.h&lang=en#line-239) · [LMX adapter: document.lm2:103803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-103803)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_9bba5825f91c8ade).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML Schema (W3C)](https://en.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaValidateStream`](../../docs/core_catalog/bindings/document.lm2#L103764)

  Validate an input based on a flow of SAX event from the parser and forward the events to the `sax` handler with the provided `user_data` the user provided `sax` handler must be a SAX2 one.

  **Result:** 0 if the document is schemas valid, a positive error code
  number otherwise and -1 in case of internal or API error.

  **Call shape [`xmlSchemaValidateStream`](../../docs/core_catalog/bindings/document.lm2#L103764):**

  ```lm2
  document\schema\libxml2\xmlSchemaValidateStream(input_ctxt input_input input_enc input_sax input_user_data)
  ```

  **C implementation:** [xmlschemas.c:28391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=en#line-28391)

  Source: [xmlschemas.c:28377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=en#line-28377) · [xmlschemas.h:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlschemas.h&lang=en#line-211) · [LMX adapter: document.lm2:103747](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-103747)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_db71200f2c0e200e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML Schema (W3C)](https://en.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchematronFreeValidCtxt`](../../docs/core_catalog/bindings/document.lm2#L104364)

  Free the resources associated to the schema validation context

  **Call shape [`xmlSchematronFreeValidCtxt`](../../docs/core_catalog/bindings/document.lm2#L104364):**

  ```lm2
  document\schema\libxml2\xmlSchematronFreeValidCtxt(input_ctxt)
  ```

  **C implementation:** [schematron.c:1743](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fschematron.c&lang=en#line-1743)

  Source: [schematron.c:1737](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fschematron.c&lang=en#line-1737) · [schematron.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fschematron.h&lang=en#line-141) · [LMX adapter: document.lm2:104359](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-104359)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_de287772d7e0b4df).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Schematron](https://en.wikipedia.org/wiki/Schematron) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchematronNewValidCtxt`](../../docs/core_catalog/bindings/document.lm2#L103873)

  *** XMLPUBFUN void xmlSchematronSetValidErrors (xmlSchematronValidCtxt *ctxt, xmlSchematronValidityErrorFunc err, xmlSchematronValidityWarningFunc warn, void *ctx); XMLPUBFUN int xmlSchematronGetValidErrors (xmlSchematronValidCtxt *ctxt, xmlSchematronValidityErrorFunc *err, xmlSchematronValidityWarningFunc *warn, void **ctx); XMLPUBFUN int xmlSchematronSetValidOptions(xmlSchematronValidCtxt *ctxt, int options); XMLPUBFUN int xmlSchematronValidCtxtGetOptions(xmlSchematronValidCtxt *ctxt); XMLPUBFUN int xmlSchematronValidateOneElement (xmlSchematronValidCtxt *ctxt, xmlNode *elem); *****

  **Result:** the validation context or NULL in case of error

  **Call shape [`xmlSchematronNewValidCtxt`](../../docs/core_catalog/bindings/document.lm2#L103873):**

  ```lm2
  document\schema\libxml2\xmlSchematronNewValidCtxt(input_schema input_options)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Create an XML Schematrons validation context based on the given schema.

  </details>

  **C implementation:** [schematron.c:1704](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fschematron.c&lang=en#line-1704)

  Source: [schematron.c:1696](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fschematron.c&lang=en#line-1696) · [schematron.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fschematron.h&lang=en#line-116) · [LMX adapter: document.lm2:103861](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-103861)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_5fc4cc2800fbb63c).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Schematron](https://en.wikipedia.org/wiki/Schematron) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchematronSetValidStructuredErrors`](../../docs/core_catalog/bindings/document.lm2#L103856)

  Interfaces for validating

  **Call shape [`xmlSchematronSetValidStructuredErrors`](../../docs/core_catalog/bindings/document.lm2#L103856):**

  ```lm2
  document\schema\libxml2\xmlSchematronSetValidStructuredErrors(input_ctxt input_serror input_ctx)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Set the structured error callback

  </details>

  **C implementation:** [schematron.c:1685](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fschematron.c&lang=en#line-1685)

  Source: [schematron.c:1677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fschematron.c&lang=en#line-1677) · [schematron.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fschematron.h&lang=en#line-108) · [LMX adapter: document.lm2:103847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-103847)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_01ec6a7ac55c6010).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Schematron](https://en.wikipedia.org/wiki/Schematron) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchematronValidateDoc`](../../docs/core_catalog/bindings/document.lm2#L103842)

  Validate a tree instance against the schematron

  **Result:** 0 in case of success, -1 in case of internal error
  and an error count otherwise.

  **Call shape [`xmlSchematronValidateDoc`](../../docs/core_catalog/bindings/document.lm2#L103842):**

  ```lm2
  document\schema\libxml2\xmlSchematronValidateDoc(input_ctxt input_instance)
  ```

  **C implementation:** [schematron.c:1921](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fschematron.c&lang=en#line-1921)

  Source: [schematron.c:1912](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fschematron.c&lang=en#line-1912) · [schematron.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fschematron.h&lang=en#line-143) · [LMX adapter: document.lm2:103833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-103833)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_783dcad9f34b268b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Schematron](https://en.wikipedia.org/wiki/Schematron) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

<a id="purpose-types"></a>
## Types and constraints

XML Schema types define valid lexical forms, ranges and value constraints. Conversion, comparison and whitespace handling follow the selected type's rules.

| Arguments | Meaning and use |
| --- | --- |
| `node`, `cur` | A processing context, reader/writer or the document/node acted on. The context retains settings and state between calls. |
| `val`, `type`, `value`, `x`, `y`, `name`, `ns`, `retValue` | Schema values and whitespace rules, or a type name/namespace. RetValue receives comparison/conversion results. |

- [`document\schema\xmlRelaxNGCleanupTypes`](../../docs/core_catalog/bindings/document.lm2#L103899)

  Cleanup the default Schemas type library associated to RelaxNG

  **Call shape [`xmlRelaxNGCleanupTypes`](../../docs/core_catalog/bindings/document.lm2#L103899):**

  ```lm2
  document\schema\libxml2\xmlRelaxNGCleanupTypes()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: This function will be made private. Call #xmlCleanupParser
  to free global state but see the warnings there. #xmlCleanupParser
  should be only called once at program exit. In most cases, you don't
  have call cleanup functions at all.

  </details>

  **C implementation:** [relaxng.c:2768](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Frelaxng.c&lang=en#line-2768)

  Source: [relaxng.c:2758](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Frelaxng.c&lang=en#line-2758) · [relaxng.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Frelaxng.h&lang=en#line-122) · [LMX adapter: document.lm2:103893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-103893)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_e750a8b94b8658b0).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: RELAX NG](https://en.wikipedia.org/wiki/RELAX_NG) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlRelaxNGInitTypes`](../../docs/core_catalog/bindings/document.lm2#L103915)

  Initialize the default type libraries.

  **Result:** 0 in case of success and -1 in case of error.

  **Call shape [`xmlRelaxNGInitTypes`](../../docs/core_catalog/bindings/document.lm2#L103915):**

  ```lm2
  document\schema\libxml2\xmlRelaxNGInitTypes()
  ```

  **C implementation:** [relaxng.c:2726](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Frelaxng.c&lang=en#line-2726)

  Source: [relaxng.c:2720](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Frelaxng.c&lang=en#line-2720) · [relaxng.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Frelaxng.h&lang=en#line-119) · [LMX adapter: document.lm2:103908](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-103908)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_c266593ee88a69c7).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: RELAX NG](https://en.wikipedia.org/wiki/RELAX_NG) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaCleanupTypes`](../../docs/core_catalog/bindings/document.lm2#L103905)

  Cleanup the default XML Schemas type library

  **Call shape [`xmlSchemaCleanupTypes`](../../docs/core_catalog/bindings/document.lm2#L103905):**

  ```lm2
  document\schema\libxml2\xmlSchemaCleanupTypes()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: This function will be made private. Call #xmlCleanupParser
  to free global state but see the warnings there. #xmlCleanupParser
  should be only called once at program exit. In most cases, you don't
  have to call cleanup functions at all.

  </details>

  **C implementation:** [xmlschemastypes.c:895](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=en#line-895)

  Source: [xmlschemastypes.c:885](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=en#line-885) · [xmlschemastypes.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlschemastypes.h&lang=en#line-43) · [LMX adapter: document.lm2:103893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-103893)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_0a203e8a1fb13b25).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML Schema (W3C)](https://en.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaCollapseString`](../../docs/core_catalog/bindings/document.lm2#L103980)

  Removes and normalize white spaces in the string

  **Result:** the new string or NULL if no change was required.

  **Call shape [`xmlSchemaCollapseString`](../../docs/core_catalog/bindings/document.lm2#L103980):**

  ```lm2
  document\schema\libxml2\xmlSchemaCollapseString(input_value)
  ```

  **C implementation:** [xmlschemastypes.c:2242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=en#line-2242)

  Source: [xmlschemastypes.c:2235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=en#line-2235) · [xmlschemastypes.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlschemastypes.h&lang=en#line-95) · [LMX adapter: document.lm2:103973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-103973)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_94172934eebdea9a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML Schema (W3C)](https://en.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaCompareValues`](../../docs/core_catalog/bindings/document.lm2#L104271)

  Compare 2 values

  **Result:** -1 if x < y, 0 if x == y, 1 if x > y, 2 if x <> y, and -2 in
  case of error

  **Call shape [`xmlSchemaCompareValues`](../../docs/core_catalog/bindings/document.lm2#L104271):**

  ```lm2
  document\schema\libxml2\xmlSchemaCompareValues(input_x input_y)
  ```

  **C implementation:** [xmlschemastypes.c:5102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=en#line-5102)

  Source: [xmlschemastypes.c:5093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=en#line-5093) · [xmlschemastypes.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlschemastypes.h&lang=en#line-80) · [LMX adapter: document.lm2:104263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-104263)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_5e219db7e407ef5e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML Schema (W3C)](https://en.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaCompareValuesWhtsp`](../../docs/core_catalog/bindings/document.lm2#L103654)

  Compare 2 values

  **Result:** -1 if x < y, 0 if x == y, 1 if x > y, 2 if x <> y, and -2 in
  case of error

  **Call shape [`xmlSchemaCompareValuesWhtsp`](../../docs/core_catalog/bindings/document.lm2#L103654):**

  ```lm2
  document\schema\libxml2\xmlSchemaCompareValuesWhtsp(input_x input_xws input_y input_yws)
  ```

  **C implementation:** [xmlschemastypes.c:5136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=en#line-5136)

  Source: [xmlschemastypes.c:5125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=en#line-5125) · [xmlschemastypes.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlschemastypes.h&lang=en#line-144) · [LMX adapter: document.lm2:103641](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-103641)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_d673e545b104bd0e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML Schema (W3C)](https://en.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaCopyValue`](../../docs/core_catalog/bindings/document.lm2#L104217)

  Copies the precomputed value. This duplicates any string within.

  **Result:** the copy or NULL if a copy for a data-type is not implemented.

  **Call shape [`xmlSchemaCopyValue`](../../docs/core_catalog/bindings/document.lm2#L104217):**

  ```lm2
  document\schema\libxml2\xmlSchemaCopyValue(input_val)
  ```

  **C implementation:** [xmlschemastypes.c:3820](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=en#line-3820)

  Source: [xmlschemastypes.c:3813](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=en#line-3813) · [xmlschemastypes.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlschemastypes.h&lang=en#line-149) · [LMX adapter: document.lm2:104210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-104210)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_e1c53c7b44a373b1).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML Schema (W3C)](https://en.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaFreeType`](../../docs/core_catalog/bindings/document.lm2#L104182)

  Deallocate a Schema Type structure.

  **Call shape [`xmlSchemaFreeType`](../../docs/core_catalog/bindings/document.lm2#L104182):**

  ```lm2
  document\schema\libxml2\xmlSchemaFreeType(input_type)
  ```

  **C implementation:** [xmlschemas.c:3902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=en#line-3902)

  Source: [xmlschemas.c:3896](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=en#line-3896) · [schemasInternals.h:797](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FschemasInternals.h&lang=en#line-797) · [LMX adapter: document.lm2:104177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-104177)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_43b21c758f6fd9c6).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: XML Schema (W3C)](https://en.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaFreeValue`](../../docs/core_catalog/bindings/document.lm2#L104248)

  Cleanup the default XML Schemas type library

  **Call shape [`xmlSchemaFreeValue`](../../docs/core_catalog/bindings/document.lm2#L104248):**

  ```lm2
  document\schema\libxml2\xmlSchemaFreeValue(input_val)
  ```

  **C implementation:** [xmlschemastypes.c:1252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=en#line-1252)

  Source: [xmlschemastypes.c:1246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=en#line-1246) · [xmlschemastypes.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlschemastypes.h&lang=en#line-69) · [LMX adapter: document.lm2:104243](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-104243)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_aa0dca43c14f4556).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: XML Schema (W3C)](https://en.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaGetBuiltInListSimpleTypeItemType`](../../docs/core_catalog/bindings/document.lm2#L104173)

  Lookup function

  **Result:** the item type of `type` as defined by the built-in datatype
  hierarchy of XML Schema Part 2: Datatypes, or NULL in case of an error.

  **Call shape [`xmlSchemaGetBuiltInListSimpleTypeItemType`](../../docs/core_catalog/bindings/document.lm2#L104173):**

  ```lm2
  document\schema\libxml2\xmlSchemaGetBuiltInListSimpleTypeItemType(input_type)
  ```

  **C implementation:** [xmlschemastypes.c:1340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=en#line-1340)

  Source: [xmlschemastypes.c:1332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=en#line-1332) · [xmlschemastypes.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlschemastypes.h&lang=en#line-83) · [LMX adapter: document.lm2:104165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-104165)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_27bb69b2e78c545f).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML Schema (W3C)](https://en.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaGetBuiltInType`](../../docs/core_catalog/bindings/document.lm2#L104616)

  Gives you the type struct for a built-in type by its type id.

  **Result:** the type if found, NULL otherwise.

  **Call shape [`xmlSchemaGetBuiltInType`](../../docs/core_catalog/bindings/document.lm2#L104616):**

  ```lm2
  document\schema\libxml2\xmlSchemaGetBuiltInType(input_type)
  ```

  <a id="worked-capi_89e01b4a04e47617"></a>
  **LMX example · `xmlSchemaGetBuiltInType`**

  Save the address returned by `xmlSchemaGetBuiltInType` and check it before accessing the data.

  ```lm2
  @document\schema\libxml2\xmlSchemaType: address := document\schema\libxml2\xmlSchemaGetBuiltInType(givenType)
  int: hasAddress := address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  **C implementation:** [xmlschemastypes.c:990](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=en#line-990)

  Source: [xmlschemastypes.c:982](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=en#line-982) · [xmlschemastypes.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlschemastypes.h&lang=en#line-90) · [LMX adapter: document.lm2:104609](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-104609)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_89e01b4a04e47617).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML Schema (W3C)](https://en.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaGetCanonValue`](../../docs/core_catalog/bindings/document.lm2#L103620)

  Get the canonical lexical representation of the value. The caller has to FREE the returned retValue.

  **Result:** 0 if the value could be built, 1 if the value type is
  not supported yet and -1 in case of API errors.

  **Call shape [`xmlSchemaGetCanonValue`](../../docs/core_catalog/bindings/document.lm2#L103620):**

  ```lm2
  document\schema\libxml2\xmlSchemaGetCanonValue(input_val input_retValue)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  WARNING: Some value types are not supported yet, resulting
  in a `retValue` of "???".

  TODO: XML Schema 1.0 does not define canonical representations
  for: duration, gYearMonth, gYear, gMonthDay, gMonth, gDay,
  anyURI, QName, NOTATION. This will be fixed in XML Schema 1.1.

  </details>

  **C implementation:** [xmlschemastypes.c:5764](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=en#line-5764)

  Source: [xmlschemastypes.c:5746](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=en#line-5746) · [xmlschemastypes.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlschemastypes.h&lang=en#line-119) · [LMX adapter: document.lm2:103611](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-103611)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_802cdda1c3bd3edf).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML Schema (W3C)](https://en.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaGetCanonValueWhtsp`](../../docs/core_catalog/bindings/document.lm2#L103636)

  Get the canonical representation of the value. The caller has to free the returned `retValue`.

  **Result:** 0 if the value could be built, 1 if the value type is
  not supported yet and -1 in case of API errors.

  **Call shape [`xmlSchemaGetCanonValueWhtsp`](../../docs/core_catalog/bindings/document.lm2#L103636):**

  ```lm2
  document\schema\libxml2\xmlSchemaGetCanonValueWhtsp(input_val input_retValue input_ws)
  ```

  **C implementation:** [xmlschemastypes.c:6094](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=en#line-6094)

  Source: [xmlschemastypes.c:6083](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=en#line-6083) · [xmlschemastypes.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlschemastypes.h&lang=en#line-122) · [LMX adapter: document.lm2:103625](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-103625)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_ff272741ab669c63).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML Schema (W3C)](https://en.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaGetPredefinedType`](../../docs/core_catalog/bindings/document.lm2#L103945)

  Lookup a type in the default XML Schemas type library

  **Result:** the type if found, NULL otherwise

  **Call shape [`xmlSchemaGetPredefinedType`](../../docs/core_catalog/bindings/document.lm2#L103945):**

  ```lm2
  document\schema\libxml2\xmlSchemaGetPredefinedType(input_name input_ns)
  ```

  **C implementation:** [xmlschemastypes.c:1324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=en#line-1324)

  Source: [xmlschemastypes.c:1316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=en#line-1316) · [xmlschemastypes.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlschemastypes.h&lang=en#line-45) · [LMX adapter: document.lm2:103937](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-103937)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_1cde81a926e1f17c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML Schema (W3C)](https://en.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaGetValType`](../../docs/core_catalog/bindings/document.lm2#L104259)

  Accessor for the type of a value

  **Result:** the xmlSchemaValType of the value

  **Call shape [`xmlSchemaGetValType`](../../docs/core_catalog/bindings/document.lm2#L104259):**

  ```lm2
  document\schema\libxml2\xmlSchemaGetValType(input_val)
  ```

  **C implementation:** [xmlschemastypes.c:6141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=en#line-6141)

  Source: [xmlschemastypes.c:6134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=en#line-6134) · [xmlschemastypes.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlschemastypes.h&lang=en#line-151) · [LMX adapter: document.lm2:104252](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-104252)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_0dc64a40ccf0a28b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML Schema (W3C)](https://en.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaInitTypes`](../../docs/core_catalog/bindings/document.lm2#L103922)

  Initialize the default XML Schemas type library

  **Result:** 0 on success, -1 on error.

  **Call shape [`xmlSchemaInitTypes`](../../docs/core_catalog/bindings/document.lm2#L103922):**

  ```lm2
  document\schema\libxml2\xmlSchemaInitTypes()
  ```

  **C implementation:** [xmlschemastypes.c:538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=en#line-538)

  Source: [xmlschemastypes.c:532](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=en#line-532) · [xmlschemastypes.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlschemastypes.h&lang=en#line-40) · [LMX adapter: document.lm2:103908](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-103908)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_437635a7a039b9d4).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML Schema (W3C)](https://en.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaNewNOTATIONValue`](../../docs/core_catalog/bindings/document.lm2#L103957)

  Allocate a new NOTATION value. The given values are consumed and freed with the struct.

  **Result:** a pointer to the new value or NULL in case of error

  **Call shape [`xmlSchemaNewNOTATIONValue`](../../docs/core_catalog/bindings/document.lm2#L103957):**

  ```lm2
  document\schema\libxml2\xmlSchemaNewNOTATIONValue(input_name input_ns)
  ```

  **C implementation:** [xmlschemastypes.c:1208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=en#line-1208)

  Source: [xmlschemastypes.c:1199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=en#line-1199) · [xmlschemastypes.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlschemastypes.h&lang=en#line-138) · [LMX adapter: document.lm2:103949](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-103949)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_309a8e8807960219).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: XML Schema (W3C)](https://en.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaNewQNameValue`](../../docs/core_catalog/bindings/document.lm2#L103969)

  Allocate a new QName value. The given values are consumed and freed with the struct.

  **Result:** a pointer to the new value or NULL in case of an error.

  **Call shape [`xmlSchemaNewQNameValue`](../../docs/core_catalog/bindings/document.lm2#L103969):**

  ```lm2
  document\schema\libxml2\xmlSchemaNewQNameValue(input_namespaceName input_localName)
  ```

  **C implementation:** [xmlschemastypes.c:1232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=en#line-1232)

  Source: [xmlschemastypes.c:1223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=en#line-1223) · [xmlschemastypes.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlschemastypes.h&lang=en#line-141) · [LMX adapter: document.lm2:103961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-103961)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_4da6715fa6b2620e).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: XML Schema (W3C)](https://en.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaNewStringValue`](../../docs/core_catalog/bindings/document.lm2#L103889)

  Allocate a new simple type value. The type can be of XML_SCHEMAS_STRING. WARNING: This one is intended to be expanded for other string based types. We need this for anySimpleType as well. The given value is consumed and freed with the struct.

  **Result:** a pointer to the new value or NULL in case of error

  **Call shape [`xmlSchemaNewStringValue`](../../docs/core_catalog/bindings/document.lm2#L103889):**

  ```lm2
  document\schema\libxml2\xmlSchemaNewStringValue(input_type input_value)
  ```

  **C implementation:** [xmlschemastypes.c:1182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=en#line-1182)

  Source: [xmlschemastypes.c:1170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=en#line-1170) · [xmlschemastypes.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlschemastypes.h&lang=en#line-135) · [LMX adapter: document.lm2:103878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-103878)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_3b46f3027f6f5d6b).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: XML Schema (W3C)](https://en.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaValPredefTypeNode`](../../docs/core_catalog/bindings/document.lm2#L103555)

  Check that a value conforms to the lexical space of the predefined type. if true a value is computed and returned in `val`.

  **Result:** 0 if this validates, a positive error code number otherwise
  and -1 in case of internal or API error.

  **Call shape [`xmlSchemaValPredefTypeNode`](../../docs/core_catalog/bindings/document.lm2#L103555):**

  ```lm2
  document\schema\libxml2\xmlSchemaValPredefTypeNode(input_type input_value input_val input_node)
  ```

  **C implementation:** [xmlschemastypes.c:3631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=en#line-3631)

  Source: [xmlschemastypes.c:3619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=en#line-3619) · [xmlschemastypes.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlschemastypes.h&lang=en#line-52) · [LMX adapter: document.lm2:103541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-103541)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_d96f6490962e840d).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML Schema (W3C)](https://en.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaValPredefTypeNodeNoNorm`](../../docs/core_catalog/bindings/document.lm2#L103566)

  Check that a value conforms to the lexical space of the predefined type. if true a value is computed and returned in `val`. This one does apply any normalization to the value.

  **Result:** 0 if this validates, a positive error code number otherwise
  and -1 in case of internal or API error.

  **Call shape [`xmlSchemaValPredefTypeNodeNoNorm`](../../docs/core_catalog/bindings/document.lm2#L103566):**

  ```lm2
  document\schema\libxml2\xmlSchemaValPredefTypeNodeNoNorm(input_type input_value input_val input_node)
  ```

  **C implementation:** [xmlschemastypes.c:3650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=en#line-3650)

  Source: [xmlschemastypes.c:3637](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=en#line-3637) · [xmlschemastypes.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlschemastypes.h&lang=en#line-114) · [LMX adapter: document.lm2:103541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-103541)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_a36051951b074956).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML Schema (W3C)](https://en.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaValueAppend`](../../docs/core_catalog/bindings/document.lm2#L104206)

  Appends a next sibling to a list of computed values.

  **Result:** 0 if succeeded and -1 on API errors.

  **Call shape [`xmlSchemaValueAppend`](../../docs/core_catalog/bindings/document.lm2#L104206):**

  ```lm2
  document\schema\libxml2\xmlSchemaValueAppend(input_prev input_cur)
  ```

  **C implementation:** [xmlschemastypes.c:1101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=en#line-1101)

  Source: [xmlschemastypes.c:1093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=en#line-1093) · [xmlschemastypes.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlschemastypes.h&lang=en#line-126) · [LMX adapter: document.lm2:104198](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-104198)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_6ec01718d2d8d342).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML Schema (W3C)](https://en.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaValueGetAsBoolean`](../../docs/core_catalog/bindings/document.lm2#L104228)

  Accessor for the boolean value of a computed value.

  **Result:** 1 if true and 0 if false, or in case of an error. Hmm.

  **Call shape [`xmlSchemaValueGetAsBoolean`](../../docs/core_catalog/bindings/document.lm2#L104228):**

  ```lm2
  document\schema\libxml2\xmlSchemaValueGetAsBoolean(input_val)
  ```

  **C implementation:** [xmlschemastypes.c:1163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=en#line-1163)

  Source: [xmlschemastypes.c:1156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=en#line-1156) · [xmlschemastypes.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlschemastypes.h&lang=en#line-133) · [LMX adapter: document.lm2:104221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-104221)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_7db9c68f3ed1dd20).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML Schema (W3C)](https://en.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaValueGetAsString`](../../docs/core_catalog/bindings/document.lm2#L104239)

  Accessor for the string value of a computed value.

  **Result:** the string value or NULL if there was none, or on
  API errors.

  **Call shape [`xmlSchemaValueGetAsString`](../../docs/core_catalog/bindings/document.lm2#L104239):**

  ```lm2
  document\schema\libxml2\xmlSchemaValueGetAsString(input_val)
  ```

  **C implementation:** [xmlschemastypes.c:1132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=en#line-1132)

  Source: [xmlschemastypes.c:1124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=en#line-1124) · [xmlschemastypes.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlschemastypes.h&lang=en#line-131) · [LMX adapter: document.lm2:104232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-104232)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_000b46813ed28197).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML Schema (W3C)](https://en.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaValueGetNext`](../../docs/core_catalog/bindings/document.lm2#L104194)

  Accessor for the next sibling of a list of computed values.

  **Result:** the next value or NULL if there was none, or on
  API errors.

  **Call shape [`xmlSchemaValueGetNext`](../../docs/core_catalog/bindings/document.lm2#L104194):**

  ```lm2
  document\schema\libxml2\xmlSchemaValueGetNext(input_cur)
  ```

  **C implementation:** [xmlschemastypes.c:1117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=en#line-1117)

  Source: [xmlschemastypes.c:1109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=en#line-1109) · [xmlschemastypes.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlschemastypes.h&lang=en#line-129) · [LMX adapter: document.lm2:104187](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-104187)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_b9c7d1e63cbd146f).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML Schema (W3C)](https://en.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaWhiteSpaceReplace`](../../docs/core_catalog/bindings/document.lm2#L103987)

  Replaces 0xd, 0x9 and 0xa with a space.

  **Result:** the new string or NULL if no change was required.

  **Call shape [`xmlSchemaWhiteSpaceReplace`](../../docs/core_catalog/bindings/document.lm2#L103987):**

  ```lm2
  document\schema\libxml2\xmlSchemaWhiteSpaceReplace(input_value)
  ```

  **C implementation:** [xmlschemastypes.c:2209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=en#line-2209)

  Source: [xmlschemastypes.c:2202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemastypes.c&lang=en#line-2202) · [xmlschemastypes.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlschemastypes.h&lang=en#line-97) · [LMX adapter: document.lm2:103973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-103973)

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

- [`document\schema\xmlRelaxNGDump`](../../docs/core_catalog/bindings/document.lm2#L103170)

  Dump a RelaxNG structure back

  **Call shape [`xmlRelaxNGDump`](../../docs/core_catalog/bindings/document.lm2#L103170):**

  ```lm2
  document\schema\libxml2\xmlRelaxNGDump(input_output input_schema)
  ```

  **C implementation:** [relaxng.c:7703](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Frelaxng.c&lang=en#line-7703)

  Source: [relaxng.c:7696](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Frelaxng.c&lang=en#line-7696) · [relaxng.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Frelaxng.h&lang=en#line-170) · [LMX adapter: document.lm2:103163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-103163)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_985e1eebc65abd8e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: RELAX NG](https://en.wikipedia.org/wiki/RELAX_NG) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlRelaxNGDumpTree`](../../docs/core_catalog/bindings/document.lm2#L103177)

  Dump the transformed RelaxNG tree.

  **Call shape [`xmlRelaxNGDumpTree`](../../docs/core_catalog/bindings/document.lm2#L103177):**

  ```lm2
  document\schema\libxml2\xmlRelaxNGDumpTree(input_output input_schema)
  ```

  **C implementation:** [relaxng.c:7735](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Frelaxng.c&lang=en#line-7735)

  Source: [relaxng.c:7728](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Frelaxng.c&lang=en#line-7728) · [relaxng.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Frelaxng.h&lang=en#line-175) · [LMX adapter: document.lm2:103163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-103163)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_0103a760fd24d36a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: RELAX NG](https://en.wikipedia.org/wiki/RELAX_NG) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlRelaxNGFree`](../../docs/core_catalog/bindings/document.lm2#L104045)

  Deallocate a RelaxNG structure.

  **Call shape [`xmlRelaxNGFree`](../../docs/core_catalog/bindings/document.lm2#L104045):**

  ```lm2
  document\schema\libxml2\xmlRelaxNGFree(input_schema)
  ```

  **C implementation:** [relaxng.c:751](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Frelaxng.c&lang=en#line-751)

  Source: [relaxng.c:745](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Frelaxng.c&lang=en#line-745) · [relaxng.h:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Frelaxng.h&lang=en#line-167) · [LMX adapter: document.lm2:104040](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-104040)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_c54e1fb7dade3ff3).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: RELAX NG](https://en.wikipedia.org/wiki/RELAX_NG) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlRelaxNGSetResourceLoader`](../../docs/core_catalog/bindings/document.lm2#L103237)

  Set the callback function used to load external resources.

  **Call shape [`xmlRelaxNGSetResourceLoader`](../../docs/core_catalog/bindings/document.lm2#L103237):**

  ```lm2
  document\schema\libxml2\xmlRelaxNGSetResourceLoader(input_ctxt input_loader input_vctxt)
  ```

  **C implementation:** [relaxng.c:7506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Frelaxng.c&lang=en#line-7506)

  Source: [relaxng.c:7498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Frelaxng.c&lang=en#line-7498) · [relaxng.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Frelaxng.h&lang=en#line-161) · [LMX adapter: document.lm2:103228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-103228)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_141937968467cf93).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: RELAX NG](https://en.wikipedia.org/wiki/RELAX_NG) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaDump`](../../docs/core_catalog/bindings/document.lm2#L103189)

  Dump a Schema structure.

  **Call shape [`xmlSchemaDump`](../../docs/core_catalog/bindings/document.lm2#L103189):**

  ```lm2
  document\schema\libxml2\xmlSchemaDump(input_output input_schema)
  ```

  **C implementation:** [xmlschemas.c:4437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=en#line-4437)

  Source: [xmlschemas.c:4430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=en#line-4430) · [xmlschemas.h:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlschemas.h&lang=en#line-171) · [LMX adapter: document.lm2:103182](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-103182)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_12d9b63627f4c62a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML Schema (W3C)](https://en.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaFree`](../../docs/core_catalog/bindings/document.lm2#L104104)

  Deallocate a Schema structure.

  **Call shape [`xmlSchemaFree`](../../docs/core_catalog/bindings/document.lm2#L104104):**

  ```lm2
  document\schema\libxml2\xmlSchemaFree(input_schema)
  ```

  **C implementation:** [xmlschemas.c:4043](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=en#line-4043)

  Source: [xmlschemas.c:4037](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=en#line-4037) · [xmlschemas.h:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlschemas.h&lang=en#line-168) · [LMX adapter: document.lm2:104099](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-104099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_3d03f0a384df2353).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: XML Schema (W3C)](https://en.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaFreeWildcard`](../../docs/core_catalog/bindings/document.lm2#L104320)

  Deallocates a wildcard structure.

  **Call shape [`xmlSchemaFreeWildcard`](../../docs/core_catalog/bindings/document.lm2#L104320):**

  ```lm2
  document\schema\libxml2\xmlSchemaFreeWildcard(input_wildcard)
  ```

  **C implementation:** [xmlschemas.c:3751](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=en#line-3751)

  Source: [xmlschemas.c:3745](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=en#line-3745) · [schemasInternals.h:798](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FschemasInternals.h&lang=en#line-798) · [LMX adapter: document.lm2:104315](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-104315)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_fa1d585976e79765).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: XML Schema (W3C)](https://en.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaSAXPlug`](../../docs/core_catalog/bindings/document.lm2#L103712)

  Plug a SAX based validation layer in a SAX parsing event flow. The original `saxptr` and `dataptr` data are replaced by new pointers but the calls to the original will be maintained.

  **Result:** a pointer to a data structure needed to unplug the validation layer
  or NULL in case of errors.

  **Call shape [`xmlSchemaSAXPlug`](../../docs/core_catalog/bindings/document.lm2#L103712):**

  ```lm2
  document\schema\libxml2\xmlSchemaSAXPlug(input_ctxt input_sax input_user_data)
  ```

  **C implementation:** [xmlschemas.c:28114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=en#line-28114)

  Source: [xmlschemas.c:28102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=en#line-28102) · [xmlschemas.h:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlschemas.h&lang=en#line-231) · [LMX adapter: document.lm2:103700](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-103700)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_faf3c475d9daec57).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML Schema (W3C)](https://en.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaSAXUnplug`](../../docs/core_catalog/bindings/document.lm2#L104160)

  Unplug a SAX based validation layer in a SAX parsing event flow. The original pointers used in the call are restored.

  **Result:** 0 in case of success and -1 in case of failure.

  **Call shape [`xmlSchemaSAXUnplug`](../../docs/core_catalog/bindings/document.lm2#L104160):**

  ```lm2
  document\schema\libxml2\xmlSchemaSAXUnplug(input_plug)
  ```

  <a id="worked-capi_2f8220b82ed3aae4"></a>
  **LMX example · `xmlSchemaSAXUnplug`**

  Compare the result of `xmlSchemaSAXUnplug` with a reference value `expected` of the same type.

  ```lm2
  int:
      observed := document\schema\libxml2\xmlSchemaSAXUnplug(plug)
      matches := observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  **C implementation:** [xmlschemas.c:28254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=en#line-28254)

  Source: [xmlschemas.c:28246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=en#line-28246) · [xmlschemas.h:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlschemas.h&lang=en#line-235) · [LMX adapter: document.lm2:104152](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-104152)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_2f8220b82ed3aae4).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML Schema (W3C)](https://en.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchemaSetResourceLoader`](../../docs/core_catalog/bindings/document.lm2#L103474)

  Register a callback function that will be called to load documents or external entities.

  **Call shape [`xmlSchemaSetResourceLoader`](../../docs/core_catalog/bindings/document.lm2#L103474):**

  ```lm2
  document\schema\libxml2\xmlSchemaSetResourceLoader(input_ctxt input_loader input_data)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: 2.14.0

  </details>

  **C implementation:** [xmlschemas.c:21058](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=en#line-21058)

  Source: [xmlschemas.c:21048](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlschemas.c&lang=en#line-21048) · [xmlschemas.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlschemas.h&lang=en#line-159) · [LMX adapter: document.lm2:103465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-103465)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_52d231474efe2021).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML Schema (W3C)](https://en.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\schema\xmlSchematronFree`](../../docs/core_catalog/bindings/document.lm2#L104330)

  Deallocate a Schematron structure.

  **Call shape [`xmlSchematronFree`](../../docs/core_catalog/bindings/document.lm2#L104330):**

  ```lm2
  document\schema\libxml2\xmlSchematronFree(input_schema)
  ```

  **C implementation:** [schematron.c:609](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fschematron.c&lang=en#line-609)

  Source: [schematron.c:603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fschematron.c&lang=en#line-603) · [schematron.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fschematron.h&lang=en#line-107) · [LMX adapter: document.lm2:104325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-104325)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_9f58a1ff38960f93).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Schematron](https://en.wikipedia.org/wiki/Schematron) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

[All operator groups](../operators.en.md)
