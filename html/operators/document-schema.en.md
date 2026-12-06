# Data schemas

Data schemas — the libxml2 library.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\schema`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| libxml2 | [Help](../../docs/core_catalog/bindings/scientific_formats_libxml2.help.lm2) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L92986) | XML parsing, creation and editing, XPath queries and document validation. |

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

- [`document\schema\xmlRelaxNGFreeParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L93977)

  Free the resources associated to the schema parser context

  **Call shape:**

  ```lm2
  document\schema\libxml2\xmlRelaxNGFreeParserCtxt(ctxt := input_ctxt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [relaxng.c:6634](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/relaxng.c#L6634) · [relaxng.h:144](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/relaxng.h#L144)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_edd43ea7ef1285a4).

- [`document\schema\xmlRelaxNGGetParserErrors`](../../docs/core_catalog/bindings/document.lm2#L93237)

  Get the callback information used to handle errors for a validation context

  **Result:** -1 in case of failure, 0 otherwise.

  **Call shape:**

  ```lm2
  document\schema\libxml2\xmlRelaxNGGetParserErrors(ctxt := input_ctxt; err := input_err; warn := input_warn; ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [relaxng.c:7453](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/relaxng.c#L7453) · [relaxng.h:151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/relaxng.h#L151)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_8db008324cb2a3c0).

- [`document\schema\xmlRelaxNGNewDocParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L93910)

  Create an XML RelaxNGs parser context for that document. Note: since the process of compiling a RelaxNG schemas modifies the document, the `doc` parameter is duplicated internally.

  **Result:** the parser context or NULL in case of error

  **Call shape:**

  ```lm2
  document\schema\libxml2\xmlRelaxNGNewDocParserCtxt(doc := input_doc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [relaxng.c:6600](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/relaxng.c#L6600) · [relaxng.h:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/relaxng.h#L133)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_0551e56f3ba54824).

- [`document\schema\xmlRelaxNGNewMemParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L93102)

  Create an XML RelaxNGs parse context for that memory buffer expected to contain an XML RelaxNGs file.

  **Result:** the parser context or NULL in case of error

  **Call shape:**

  ```lm2
  document\schema\libxml2\xmlRelaxNGNewMemParserCtxt(buffer := input_buffer; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [relaxng.c:6572](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/relaxng.c#L6572) · [relaxng.h:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/relaxng.h#L130)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_f6645ef65b26f497).

- [`document\schema\xmlRelaxNGNewParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L92996)

  Interfaces for parsing.

  **Result:** the parser context or NULL in case of error

  **Call shape:**

  ```lm2
  document\schema\libxml2\xmlRelaxNGNewParserCtxt(URL := input_URL)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [relaxng.c:6546](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/relaxng.c#L6546) · [relaxng.h:124](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/relaxng.h#L124)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_21c9de437ebed88d).

- [`document\schema\xmlRelaxNGParse`](../../docs/core_catalog/bindings/document.lm2#L93968)

  parse a schema definition resource and build an internal XML Schema structure which can be used to validate instances.

  **Result:** the internal XML RelaxNG structure built from the resource or
  NULL in case of error

  **Call shape:**

  ```lm2
  document\schema\libxml2\xmlRelaxNGParse(ctxt := input_ctxt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [relaxng.c:7273](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/relaxng.c#L7273) · [relaxng.h:165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/relaxng.h#L165)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_47138d3e34286d41).

- [`document\schema\xmlRelaxNGSetParserErrors`](../../docs/core_catalog/bindings/document.lm2#L93191)

  Set the callback functions used to handle errors for a validation context

  **Call shape:**

  ```lm2
  document\schema\libxml2\xmlRelaxNGSetParserErrors(ctxt := input_ctxt; err := input_err; warn := input_warn; ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [relaxng.c:7430](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/relaxng.c#L7430) · [relaxng.h:146](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/relaxng.h#L146)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_4299551a5cb74018).

- [`document\schema\xmlRelaxNGSetParserStructuredErrors`](../../docs/core_catalog/bindings/document.lm2#L93219)

  Set the callback functions used to handle errors for a parsing context

  **Call shape:**

  ```lm2
  document\schema\libxml2\xmlRelaxNGSetParserStructuredErrors(ctxt := input_ctxt; serror := input_serror; ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [relaxng.c:7478](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/relaxng.c#L7478) · [relaxng.h:156](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/relaxng.h#L156)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_0593ebda47c1f648).

- [`document\schema\xmlSchemaFreeParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L94057)

  Free the resources associated to the schema parser context

  **Call shape:**

  ```lm2
  document\schema\libxml2\xmlSchemaFreeParserCtxt(ctxt := input_ctxt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [xmlschemas.c:12236](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemas.c#L12236) · [xmlschemas.h:143](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemas.h#L143)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_52b9a0ead090de78).

- [`document\schema\xmlSchemaGetParserErrors`](../../docs/core_catalog/bindings/document.lm2#L93486)

  Get the callback information used to handle errors for a parser context

  **Result:** -1 in case of failure, 0 otherwise

  **Call shape:**

  ```lm2
  document\schema\libxml2\xmlSchemaGetParserErrors(ctxt := input_ctxt; err := input_err; warn := input_warn; ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [xmlschemas.c:21023](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemas.c#L21023) · [xmlschemas.h:154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemas.h#L154)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_ea587561a2aedd12).

- [`document\schema\xmlSchemaNewDocParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L93922)

  Create an XML Schemas parse context for that document. NB. The document may be modified during the parsing process.

  **Result:** the parser context or NULL in case of error

  **Call shape:**

  ```lm2
  document\schema\libxml2\xmlSchemaNewDocParserCtxt(doc := input_doc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [xmlschemas.c:12211](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemas.c#L12211) · [xmlschemas.h:141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemas.h#L141)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_582cd48b867da6e4).

- [`document\schema\xmlSchemaNewMemParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L93115)

  Create an XML Schemas parse context for that memory buffer expected to contain an XML Schemas file.

  **Result:** the parser context or NULL in case of error

  **Call shape:**

  ```lm2
  document\schema\libxml2\xmlSchemaNewMemParserCtxt(buffer := input_buffer; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [xmlschemas.c:12187](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemas.c#L12187) · [xmlschemas.h:138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemas.h#L138)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_ac08c67f344d354b).

- [`document\schema\xmlSchemaNewParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L93007)

  Interfaces for parsing.

  **Result:** the parser context or NULL in case of error

  **Call shape:**

  ```lm2
  document\schema\libxml2\xmlSchemaNewParserCtxt(URL := input_URL)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [xmlschemas.c:12164](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemas.c#L12164) · [xmlschemas.h:132](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemas.h#L132)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_842bab1cdfd8ee65).

- [`document\schema\xmlSchemaParse`](../../docs/core_catalog/bindings/document.lm2#L94048)

  parse a schema definition resource and build an internal XML Schema structure which can be used to validate instances.

  **Result:** the internal XML Schema structure built from the resource or
  NULL in case of error

  **Call shape:**

  ```lm2
  document\schema\libxml2\xmlSchemaParse(ctxt := input_ctxt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [xmlschemas.c:20856](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemas.c#L20856) · [xmlschemas.h:166](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemas.h#L166)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_d5b2f33b6dda9c70).

- [`document\schema\xmlSchemaSetParserErrors`](../../docs/core_catalog/bindings/document.lm2#L93454)

  Set the callback functions used to handle errors for a validation context

  **Call shape:**

  ```lm2
  document\schema\libxml2\xmlSchemaSetParserErrors(ctxt := input_ctxt; err := input_err; warn := input_warn; ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [xmlschemas.c:20979](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemas.c#L20979) · [xmlschemas.h:145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemas.h#L145)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_57ff95941479e884).

- [`document\schema\xmlSchemaSetParserStructuredErrors`](../../docs/core_catalog/bindings/document.lm2#L93468)

  Set the structured error callback

  **Call shape:**

  ```lm2
  document\schema\libxml2\xmlSchemaSetParserStructuredErrors(ctxt := input_ctxt; serror := input_serror; ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [xmlschemas.c:21003](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemas.c#L21003) · [xmlschemas.h:150](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemas.h#L150)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_36350cdd71c80319).

- [`document\schema\xmlSchemaValidCtxtGetParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L94213)

  allow access to the parser context of the schema validation context

  **Result:** the parser context of the schema validation context or NULL
  in case of error.

  **Call shape:**

  ```lm2
  document\schema\libxml2\xmlSchemaValidCtxtGetParserCtxt(ctxt := input_ctxt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [xmlschemas.c:28477](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemas.c#L28477) · [xmlschemas.h:222](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemas.h#L222)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_f5e012e8fa0c6a46).

- [`document\schema\xmlSchematronFreeParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L94266)

  Free the resources associated to the schema parser context

  **Call shape:**

  ```lm2
  document\schema\libxml2\xmlSchematronFreeParserCtxt(ctxt := input_ctxt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [schematron.c:736](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/schematron.c#L736) · [schematron.h:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/schematron.h#L89)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_45b81e7f32ba115a).

- [`document\schema\xmlSchematronNewDocParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L93934)

  Create an XML Schematrons parse context for that document. NB. The document may be modified during the parsing process.

  **Result:** the parser context or NULL in case of error

  **Call shape:**

  ```lm2
  document\schema\libxml2\xmlSchematronNewDocParserCtxt(doc := input_doc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [schematron.c:699](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/schematron.c#L699) · [schematron.h:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/schematron.h#L87)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_a529afd5db21dcb3).

- [`document\schema\xmlSchematronNewMemParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L93128)

  Create an XML Schematrons parse context for that memory buffer expected to contain an XML Schematrons file.

  **Result:** the parser context or NULL in case of error

  **Call shape:**

  ```lm2
  document\schema\libxml2\xmlSchematronNewMemParserCtxt(buffer := input_buffer; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [schematron.c:663](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/schematron.c#L663) · [schematron.h:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/schematron.h#L84)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_caba5ddd743b6554).

- [`document\schema\xmlSchematronNewParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L93018)

  Interfaces for parsing.

  **Result:** the parser context or NULL in case of error

  **Call shape:**

  ```lm2
  document\schema\libxml2\xmlSchematronNewParserCtxt(URL := input_URL)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [schematron.c:626](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/schematron.c#L626) · [schematron.h:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/schematron.h#L78)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_bdcd0b0e36cea262).

- [`document\schema\xmlSchematronParse`](../../docs/core_catalog/bindings/document.lm2#L94257)

  ** XMLPUBFUN void xmlSchematronSetParserErrors(xmlSchematronParserCtxt *ctxt, xmlSchematronValidityErrorFunc err, xmlSchematronValidityWarningFunc warn, void *ctx); XMLPUBFUN int xmlSchematronGetParserErrors(xmlSchematronParserCtxt *ctxt, xmlSchematronValidityErrorFunc * err, xmlSchematronValidityWarningFunc * warn, void **ctx); XMLPUBFUN int xmlSchematronIsValid (xmlSchematronValidCtxt *ctxt); ***

  **Result:** the internal XML Schematron structure built from the resource or
  NULL in case of error

  **Call shape:**

  ```lm2
  document\schema\libxml2\xmlSchematronParse(ctxt := input_ctxt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [schematron.c:1208](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/schematron.c#L1208) · [schematron.h:90](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/schematron.h#L90)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_18f608fa89433c3e).

<a id="purpose-validation"></a>
## Document and value validation

A validation context connects the schema, document and error handlers. Validate an existing tree or an event stream; the result reports whether schema constraints hold.

| Arguments | Meaning and use |
| --- | --- |
| `ctxt`, `ctx`, `doc`, `elem`, `schema`, `vctxt` | A processing context, reader/writer or the document/node acted on. The context retains settings and state between calls. |
| `err`, `warn`, `serror`, `sax`, `user_data` | SAX and I/O callbacks with user state. Err/warn/serror receives diagnostics; ioread/ioclose services the opened source. |
| `facet`, `value`, `val`, `type`, `options`, `valType`, `ws`, `typeDecl` | A value and its schema datatype/facet. WS controls whitespace handling; actualLen/expectedLen participates in length checks. |
| `elem`, `instance`, `filename`, `length`, `input`, `data`, `len`, `enc` | An XML instance or stream to validate against the schema. Length bounds supplied text; SAX/user_data services streaming validation. |

- [`document\schema\xmlRelaxNGFreeValidCtxt`](../../docs/core_catalog/bindings/document.lm2#L93987)

  Free the resources associated to the schema validation context

  **Call shape:**

  ```lm2
  document\schema\libxml2\xmlRelaxNGFreeValidCtxt(ctxt := input_ctxt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [relaxng.c:10611](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/relaxng.c#L10611) · [relaxng.h:197](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/relaxng.h#L197)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_99a2cb5b5c539810).

- [`document\schema\xmlRelaxNGGetValidErrors`](../../docs/core_catalog/bindings/document.lm2#L93343)

  Get the error and warning callback information

  **Result:** -1 in case of error and 0 otherwise

  **Call shape:**

  ```lm2
  document\schema\libxml2\xmlRelaxNGGetValidErrors(ctxt := input_ctxt; err := input_err; warn := input_warn; ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [relaxng.c:10694](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/relaxng.c#L10694) · [relaxng.h:187](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/relaxng.h#L187)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_7207404a2bf91253).

- [`document\schema\xmlRelaxNGNewValidCtxt`](../../docs/core_catalog/bindings/document.lm2#L93946)

  Create an XML RelaxNGs validation context based on the given schema

  **Result:** the validation context or NULL in case of error

  **Call shape:**

  ```lm2
  document\schema\libxml2\xmlRelaxNGNewValidCtxt(schema := input_schema)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [relaxng.c:10580](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/relaxng.c#L10580) · [relaxng.h:195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/relaxng.h#L195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_6b96e8ca3e8a6b4c).

- [`document\schema\xmlRelaxNGSetValidErrors`](../../docs/core_catalog/bindings/document.lm2#L93267)

  Interfaces for validating

  **Call shape:**

  ```lm2
  document\schema\libxml2\xmlRelaxNGSetValidErrors(ctxt := input_ctxt; err := input_err; warn := input_warn; ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [relaxng.c:10652](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/relaxng.c#L10652) · [relaxng.h:178](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/relaxng.h#L178)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_95dcad58cd11cdff).

- [`document\schema\xmlRelaxNGSetValidStructuredErrors`](../../docs/core_catalog/bindings/document.lm2#L93281)

  Set the structured error callback

  **Call shape:**

  ```lm2
  document\schema\libxml2\xmlRelaxNGSetValidStructuredErrors(ctxt := input_ctxt; serror := input_serror; ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [relaxng.c:10675](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/relaxng.c#L10675) · [relaxng.h:192](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/relaxng.h#L192)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_12b35e516be1e3bc).

- [`document\schema\xmlRelaxNGValidCtxtClearErrors`](../../docs/core_catalog/bindings/document.lm2#L93993)

  Clear errors in the context, allowing to recover from errors during streaming validation and continue it

  **Call shape:**

  ```lm2
  document\schema\libxml2\xmlRelaxNGValidCtxtClearErrors(ctxt := input_ctxt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [relaxng.c:8281](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/relaxng.c#L8281) · [relaxng.h:221](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/relaxng.h#L221)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_e3edaf5347e60a1c).

- [`document\schema\xmlRelaxNGValidateDoc`](../../docs/core_catalog/bindings/document.lm2#L93296)

  Validate a document tree in memory.

  **Result:** 0 if the document is valid, a positive error code
  number otherwise and -1 in case of internal or API error.

  **Call shape:**

  ```lm2
  document\schema\libxml2\xmlRelaxNGValidateDoc(ctxt := input_ctxt; doc := input_doc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [relaxng.c:10719](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/relaxng.c#L10719) · [relaxng.h:199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/relaxng.h#L199)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_5c1598d3ec537bb3).

- [`document\schema\xmlRelaxNGValidateFullElement`](../../docs/core_catalog/bindings/document.lm2#L93310)

  **Call shape:**

  ```lm2
  document\schema\libxml2\xmlRelaxNGValidateFullElement(ctxt := input_ctxt; doc := input_doc; elem := input_elem)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [relaxng.h:217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/relaxng.h#L217)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_77f8c2fa70793cc7).

- [`document\schema\xmlRelaxNGValidatePopElement`](../../docs/core_catalog/bindings/document.lm2#L93317)

  **Call shape:**

  ```lm2
  document\schema\libxml2\xmlRelaxNGValidatePopElement(ctxt := input_ctxt; doc := input_doc; elem := input_elem)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [relaxng.h:213](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/relaxng.h#L213)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_76a54eab0badb0a7).

- [`document\schema\xmlRelaxNGValidatePushCData`](../../docs/core_catalog/bindings/document.lm2#L93251)

  **Call shape:**

  ```lm2
  document\schema\libxml2\xmlRelaxNGValidatePushCData(ctxt := input_ctxt; data := input_data; len := input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [relaxng.h:209](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/relaxng.h#L209)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_d525d6f1aa3a0b53).

- [`document\schema\xmlRelaxNGValidatePushElement`](../../docs/core_catalog/bindings/document.lm2#L93325)

  Interfaces for progressive validation when possible

  **Call shape:**

  ```lm2
  document\schema\libxml2\xmlRelaxNGValidatePushElement(ctxt := input_ctxt; doc := input_doc; elem := input_elem)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [relaxng.h:201](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/relaxng.h#L201) · [relaxng.h:205](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/relaxng.h#L205)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_b528cd322c4a4e45).

- [`document\schema\xmlSchemaCheckFacet`](../../docs/core_catalog/bindings/document.lm2#L93424)

  **Call shape:**

  ```lm2
  document\schema\libxml2\xmlSchemaCheckFacet(facet := input_facet; typeDecl := input_typeDecl; ctxt := input_ctxt; name := input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [xmlschemastypes.h:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemastypes.h#L73)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_1bded102475c3ca5).

- [`document\schema\xmlSchemaFreeFacet`](../../docs/core_catalog/bindings/document.lm2#L94035)

  Deallocate a Schema Facet structure.

  **Call shape:**

  ```lm2
  document\schema\libxml2\xmlSchemaFreeFacet(facet := input_facet)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [xmlschemas.c:3877](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemas.c#L3877) · [xmlschemastypes.h:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemastypes.h#L78)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_9349ed60fa48d5d3).

- [`document\schema\xmlSchemaFreeValidCtxt`](../../docs/core_catalog/bindings/document.lm2#L94222)

  Free the resources associated to the schema validation context

  **Call shape:**

  ```lm2
  document\schema\libxml2\xmlSchemaFreeValidCtxt(ctxt := input_ctxt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [xmlschemas.c:27208](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemas.c#L27208) · [xmlschemas.h:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemas.h#L203)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_7a144a26eb6b3e99).

- [`document\schema\xmlSchemaGetFacetValueAsULong`](../../docs/core_catalog/bindings/document.lm2#L94026)

  Extract the value of a facet

  **Result:** the value as a long

  **Call shape:**

  ```lm2
  document\schema\libxml2\xmlSchemaGetFacetValueAsULong(facet := input_facet)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [xmlschemastypes.c:5219](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemastypes.c#L5219) · [xmlschemastypes.h:99](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemastypes.h#L99)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_0f6175201f62d378).

- [`document\schema\xmlSchemaGetValidErrors`](../../docs/core_catalog/bindings/document.lm2#L93792)

  Get the error and warning callback information

  **Result:** -1 in case of error and 0 otherwise

  **Call shape:**

  ```lm2
  document\schema\libxml2\xmlSchemaGetValidErrors(ctxt := input_ctxt; err := input_err; warn := input_warn; ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [xmlschemas.c:27355](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemas.c#L27355) · [xmlschemas.h:187](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemas.h#L187)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_dc4f26d91f52dad5).

- [`document\schema\xmlSchemaIsBuiltInTypeFacet`](../../docs/core_catalog/bindings/document.lm2#L93548)

  Evaluates if a specific facet can be used in conjunction with a type.

  **Result:** 1 if the facet can be used with the given built-in type,
  0 otherwise and -1 in case the type is not a built-in type.

  **Call shape:**

  ```lm2
  document\schema\libxml2\xmlSchemaIsBuiltInTypeFacet(type := input_type; facetType := input_facetType)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [xmlschemastypes.c:904](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemastypes.c#L904) · [xmlschemastypes.h:92](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemastypes.h#L92)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_c06183342f2ea1ea).

- [`document\schema\xmlSchemaIsValid`](../../docs/core_catalog/bindings/document.lm2#L94195)

  Check if any error was detected during validation.

  **Result:** 1 if valid so far, 0 if errors were detected, and -1 in case
  of internal error.

  **Call shape:**

  ```lm2
  document\schema\libxml2\xmlSchemaIsValid(ctxt := input_ctxt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [xmlschemas.c:27295](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemas.c#L27295) · [xmlschemas.h:163](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemas.h#L163)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_9df9a38cb4896068).

- [`document\schema\xmlSchemaNewFacet`](../../docs/core_catalog/bindings/document.lm2#L93897)

  Allocate a new Facet structure.

  **Result:** the newly allocated structure or NULL in case or error

  **Call shape:**

  ```lm2
  document\schema\libxml2\xmlSchemaNewFacet()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [xmlschemas.c:3286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemas.c#L3286) · [xmlschemastypes.h:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemastypes.h#L71)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_1ba562805f775f93).

- [`document\schema\xmlSchemaNewValidCtxt`](../../docs/core_catalog/bindings/document.lm2#L94005)

  Create an XML Schemas validation context based on the given schema.

  **Result:** the validation context or NULL in case of error

  **Call shape:**

  ```lm2
  document\schema\libxml2\xmlSchemaNewValidCtxt(schema := input_schema)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [xmlschemas.c:27033](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemas.c#L27033) · [xmlschemas.h:201](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemas.h#L201)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_d995251ffeb6ac2a).

- [`document\schema\xmlSchemaSetValidErrors`](../../docs/core_catalog/bindings/document.lm2#L93678)

  Interfaces for validating

  **Call shape:**

  ```lm2
  document\schema\libxml2\xmlSchemaSetValidErrors(ctxt := input_ctxt; err := input_err; warn := input_warn; ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [xmlschemas.c:27310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemas.c#L27310) · [xmlschemas.h:174](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemas.h#L174)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_6b3ec15c0619af36).

- [`document\schema\xmlSchemaSetValidOptions`](../../docs/core_catalog/bindings/document.lm2#L93722)

  Sets the options to be used during the validation.

  **Result:** 0 in case of success, -1 in case of an
  API error.

  **Call shape:**

  ```lm2
  document\schema\libxml2\xmlSchemaSetValidOptions(ctxt := input_ctxt; options := input_options)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [xmlschemas.c:27381](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemas.c#L27381) · [xmlschemas.h:192](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemas.h#L192)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_de835c04075256ec).

- [`document\schema\xmlSchemaSetValidStructuredErrors`](../../docs/core_catalog/bindings/document.lm2#L93708)

  Set the structured error callback

  **Call shape:**

  ```lm2
  document\schema\libxml2\xmlSchemaSetValidStructuredErrors(ctxt := input_ctxt; serror := input_serror; ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [xmlschemas.c:27334](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemas.c#L27334) · [xmlschemas.h:183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemas.h#L183)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_af2705333e6995f5).

- [`document\schema\xmlSchemaValidCtxtGetOptions`](../../docs/core_catalog/bindings/document.lm2#L94202)

  Get the validation context options.

  **Result:** the option combination or -1 on error.

  **Call shape:**

  ```lm2
  document\schema\libxml2\xmlSchemaValidCtxtGetOptions(ctxt := input_ctxt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [xmlschemas.c:27412](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemas.c#L27412) · [xmlschemas.h:198](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemas.h#L198)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_0c52ac8aae74b80c).

- [`document\schema\xmlSchemaValidateDoc`](../../docs/core_catalog/bindings/document.lm2#L93737)

  Validate a document tree in memory.

  **Result:** 0 if the document is schemas valid, a positive error code
  number otherwise and -1 in case of internal or API error.

  **Call shape:**

  ```lm2
  document\schema\libxml2\xmlSchemaValidateDoc(ctxt := input_ctxt; instance := input_instance)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [xmlschemas.c:27734](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemas.c#L27734) · [xmlschemas.h:205](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemas.h#L205)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_28b159207855ac3e).

- [`document\schema\xmlSchemaValidateFacet`](../../docs/core_catalog/bindings/document.lm2#L93588)

  Check a value against a facet condition

  **Result:** 0 if the element is schemas valid, a positive error code
  number otherwise and -1 in case of internal or API error.

  **Call shape:**

  ```lm2
  document\schema\libxml2\xmlSchemaValidateFacet(base := input_base; facet := input_facet; value := input_value; val := input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [xmlschemastypes.c:5687](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemastypes.c#L5687) · [xmlschemastypes.h:57](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemastypes.h#L57)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_3860ec41826034c9).

- [`document\schema\xmlSchemaValidateFacetWhtsp`](../../docs/core_catalog/bindings/document.lm2#L93408)

  Check a value against a facet condition. This takes value normalization according to the specified whitespace types into account. Note that `value` needs to be the *normalized* value if the facet is of type "pattern".

  **Result:** 0 if the element is schemas valid, a positive error code
  number otherwise and -1 in case of internal or API error.

  **Call shape:**

  ```lm2
  document\schema\libxml2\xmlSchemaValidateFacetWhtsp(facet := input_facet; fws := input_fws; valType := input_valType; value := input_value; val := input_val; ws := input_ws)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [xmlschemastypes.c:5719](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemastypes.c#L5719) · [xmlschemastypes.h:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemastypes.h#L62)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_3d717e92a1f8cc85).

- [`document\schema\xmlSchemaValidateFile`](../../docs/core_catalog/bindings/document.lm2#L93650)

  **Call shape:**

  ```lm2
  document\schema\libxml2\xmlSchemaValidateFile(ctxt := input_ctxt; filename := input_filename; options := input_options)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [xmlschemas.h:217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemas.h#L217)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_f4355913e7b61446).

- [`document\schema\xmlSchemaValidateLengthFacet`](../../docs/core_catalog/bindings/document.lm2#L93569)

  Checka a value against a "length", "minLength" and "maxLength" facet; sets `length` to the computed length of `value`.

  **Result:** 0 if the value is valid, a positive error code
  otherwise and -1 in case of an internal or API error.

  **Call shape:**

  ```lm2
  document\schema\libxml2\xmlSchemaValidateLengthFacet(type := input_type; facet := input_facet; value := input_value; val := input_val; length := input_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [xmlschemastypes.c:5402](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemastypes.c#L5402) · [xmlschemastypes.h:101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemastypes.h#L101)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_ced6a2a9ab31e0d2).

- [`document\schema\xmlSchemaValidateLengthFacetWhtsp`](../../docs/core_catalog/bindings/document.lm2#L93384)

  Checka a value against a "length", "minLength" and "maxLength" facet; sets `length` to the computed length of `value`.

  **Result:** 0 if the value is valid, a positive error code
  otherwise and -1 in case of an internal or API error.

  **Call shape:**

  ```lm2
  document\schema\libxml2\xmlSchemaValidateLengthFacetWhtsp(facet := input_facet; valType := input_valType; value := input_value; val := input_val; length := input_length; ws := input_ws)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [xmlschemastypes.c:5428](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemastypes.c#L5428) · [xmlschemastypes.h:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemastypes.h#L107)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_12c65157a23a485c).

- [`document\schema\xmlSchemaValidateListSimpleTypeFacet`](../../docs/core_catalog/bindings/document.lm2#L93361)

  Checks the value of a list simple type against a facet.

  **Result:** 0 if the value is valid, a positive error code
  number otherwise and -1 in case of an internal error.

  **Call shape:**

  ```lm2
  document\schema\libxml2\xmlSchemaValidateListSimpleTypeFacet(facet := input_facet; value := input_value; actualLen := input_actualLen; expectedLen := input_expectedLen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [xmlschemastypes.c:5237](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemastypes.c#L5237) · [xmlschemastypes.h:85](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemastypes.h#L85)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_bf7d71cc925f12ab).

- [`document\schema\xmlSchemaValidateOneElement`](../../docs/core_catalog/bindings/document.lm2#L93752)

  Validate a branch of a tree, starting with the given `elem`.

  **Result:** 0 if the element and its subtree is valid, a positive error
  code number otherwise and -1 in case of an internal or API error.

  **Call shape:**

  ```lm2
  document\schema\libxml2\xmlSchemaValidateOneElement(ctxt := input_ctxt; elem := input_elem)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [xmlschemas.c:27711](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemas.c#L27711) · [xmlschemas.h:208](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemas.h#L208)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_1e6f559d01b14ac5).

- [`document\schema\xmlSchemaValidatePredefinedType`](../../docs/core_catalog/bindings/document.lm2#L93533)

  Check that a value conforms to the lexical space of the predefined type. if true a value is computed and returned in `val`.

  **Result:** 0 if this validates, a positive error code number otherwise
  and -1 in case of internal or API error.

  **Call shape:**

  ```lm2
  document\schema\libxml2\xmlSchemaValidatePredefinedType(type := input_type; value := input_value; val := input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [xmlschemastypes.c:3656](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemastypes.c#L3656) · [xmlschemastypes.h:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemastypes.h#L48)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_7311ec70747b5ae2).

- [`document\schema\xmlSchemaValidateSetFilename`](../../docs/core_catalog/bindings/document.lm2#L93662)

  Workaround to provide file error reporting information when this is not provided by current APIs

  **Call shape:**

  ```lm2
  document\schema\libxml2\xmlSchemaValidateSetFilename(vctxt := input_vctxt; filename := input_filename)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [xmlschemas.c:27065](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemas.c#L27065) · [xmlschemas.h:195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemas.h#L195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_dc53c147eaa46319).

- [`document\schema\xmlSchemaValidateSetLocator`](../../docs/core_catalog/bindings/document.lm2#L93694)

  Allows to set a locator function to the validation context, which will be used to provide file and line information since those are not provided as part of the SAX validation flow Setting `f` to NULL disable the locator.

  **Call shape:**

  ```lm2
  document\schema\libxml2\xmlSchemaValidateSetLocator(vctxt := input_vctxt; f := input_f; ctxt := input_ctxt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [xmlschemas.c:28277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemas.c#L28277) · [xmlschemas.h:239](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemas.h#L239)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_9bba5825f91c8ade).

- [`document\schema\xmlSchemaValidateStream`](../../docs/core_catalog/bindings/document.lm2#L93774)

  Validate an input based on a flow of SAX event from the parser and forward the events to the `sax` handler with the provided `user_data` the user provided `sax` handler must be a SAX2 one.

  **Result:** 0 if the document is schemas valid, a positive error code
  number otherwise and -1 in case of internal or API error.

  **Call shape:**

  ```lm2
  document\schema\libxml2\xmlSchemaValidateStream(ctxt := input_ctxt; input := input_input; enc := input_enc; sax := input_sax; user_data := input_user_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [xmlschemas.c:28377](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemas.c#L28377) · [xmlschemas.h:211](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemas.h#L211)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_db71200f2c0e200e).

- [`document\schema\xmlSchematronFreeValidCtxt`](../../docs/core_catalog/bindings/document.lm2#L94276)

  Free the resources associated to the schema validation context

  **Call shape:**

  ```lm2
  document\schema\libxml2\xmlSchematronFreeValidCtxt(ctxt := input_ctxt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [schematron.c:1737](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/schematron.c#L1737) · [schematron.h:141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/schematron.h#L141)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_de287772d7e0b4df).

- [`document\schema\xmlSchematronNewValidCtxt`](../../docs/core_catalog/bindings/document.lm2#L93854)

  *** XMLPUBFUN void xmlSchematronSetValidErrors (xmlSchematronValidCtxt *ctxt, xmlSchematronValidityErrorFunc err, xmlSchematronValidityWarningFunc warn, void *ctx); XMLPUBFUN int xmlSchematronGetValidErrors (xmlSchematronValidCtxt *ctxt, xmlSchematronValidityErrorFunc *err, xmlSchematronValidityWarningFunc *warn, void **ctx); XMLPUBFUN int xmlSchematronSetValidOptions(xmlSchematronValidCtxt *ctxt, int options); XMLPUBFUN int xmlSchematronValidCtxtGetOptions(xmlSchematronValidCtxt *ctxt); XMLPUBFUN int xmlSchematronValidateOneElement (xmlSchematronValidCtxt *ctxt, xmlNode *elem); *****

  **Result:** the validation context or NULL in case of error

  **Call shape:**

  ```lm2
  document\schema\libxml2\xmlSchematronNewValidCtxt(schema := input_schema; options := input_options)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [schematron.c:1696](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/schematron.c#L1696) · [schematron.h:116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/schematron.h#L116)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_5fc4cc2800fbb63c).

- [`document\schema\xmlSchematronSetValidStructuredErrors`](../../docs/core_catalog/bindings/document.lm2#L93823)

  Interfaces for validating

  **Call shape:**

  ```lm2
  document\schema\libxml2\xmlSchematronSetValidStructuredErrors(ctxt := input_ctxt; serror := input_serror; ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [schematron.c:1677](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/schematron.c#L1677) · [schematron.h:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/schematron.h#L108)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_01ec6a7ac55c6010).

- [`document\schema\xmlSchematronValidateDoc`](../../docs/core_catalog/bindings/document.lm2#L93837)

  Validate a tree instance against the schematron

  **Result:** 0 in case of success, -1 in case of internal error
  and an error count otherwise.

  **Call shape:**

  ```lm2
  document\schema\libxml2\xmlSchematronValidateDoc(ctxt := input_ctxt; instance := input_instance)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [schematron.c:1912](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/schematron.c#L1912) · [schematron.h:143](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/schematron.h#L143)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_783dcad9f34b268b).

<a id="purpose-types"></a>
## Types and constraints

XML Schema types define valid lexical forms, ranges and value constraints. Conversion, comparison and whitespace handling follow the selected type's rules.

| Arguments | Meaning and use |
| --- | --- |
| `node`, `cur` | A processing context, reader/writer or the document/node acted on. The context retains settings and state between calls. |
| `val`, `type`, `value`, `x`, `y`, `name`, `ns`, `retValue` | Schema values and whitespace rules, or a type name/namespace. RetValue receives comparison/conversion results. |

- [`document\schema\xmlRelaxNGCleanupTypes`](../../docs/core_catalog/bindings/document.lm2#L93864)

  Cleanup the default Schemas type library associated to RelaxNG

  **Call shape:**

  ```lm2
  document\schema\libxml2\xmlRelaxNGCleanupTypes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [relaxng.c:2758](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/relaxng.c#L2758) · [relaxng.h:122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/relaxng.h#L122)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_e750a8b94b8658b0).

- [`document\schema\xmlRelaxNGInitTypes`](../../docs/core_catalog/bindings/document.lm2#L93880)

  Initialize the default type libraries.

  **Result:** 0 in case of success and -1 in case of error.

  **Call shape:**

  ```lm2
  document\schema\libxml2\xmlRelaxNGInitTypes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [relaxng.c:2720](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/relaxng.c#L2720) · [relaxng.h:119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/relaxng.h#L119)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_c266593ee88a69c7).

- [`document\schema\xmlSchemaCleanupTypes`](../../docs/core_catalog/bindings/document.lm2#L93870)

  Cleanup the default XML Schemas type library

  **Call shape:**

  ```lm2
  document\schema\libxml2\xmlSchemaCleanupTypes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [xmlschemastypes.c:885](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemastypes.c#L885) · [xmlschemastypes.h:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemastypes.h#L43)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_0a203e8a1fb13b25).

- [`document\schema\xmlSchemaCollapseString`](../../docs/core_catalog/bindings/document.lm2#L93069)

  Removes and normalize white spaces in the string

  **Result:** the new string or NULL if no change was required.

  **Call shape:**

  ```lm2
  document\schema\libxml2\xmlSchemaCollapseString(value := input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [xmlschemastypes.c:2235](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemastypes.c#L2235) · [xmlschemastypes.h:95](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemastypes.h#L95)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_94172934eebdea9a).

- [`document\schema\xmlSchemaCompareValues`](../../docs/core_catalog/bindings/document.lm2#L94183)

  Compare 2 values

  **Result:** -1 if x < y, 0 if x == y, 1 if x > y, 2 if x <> y, and -2 in
  case of error

  **Call shape:**

  ```lm2
  document\schema\libxml2\xmlSchemaCompareValues(x := input_x; y := input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [xmlschemastypes.c:5093](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemastypes.c#L5093) · [xmlschemastypes.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemastypes.h#L80)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_5e219db7e407ef5e).

- [`document\schema\xmlSchemaCompareValuesWhtsp`](../../docs/core_catalog/bindings/document.lm2#L93636)

  Compare 2 values

  **Result:** -1 if x < y, 0 if x == y, 1 if x > y, 2 if x <> y, and -2 in
  case of error

  **Call shape:**

  ```lm2
  document\schema\libxml2\xmlSchemaCompareValuesWhtsp(x := input_x; xws := input_xws; y := input_y; yws := input_yws)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [xmlschemastypes.c:5125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemastypes.c#L5125) · [xmlschemastypes.h:144](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemastypes.h#L144)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_d673e545b104bd0e).

- [`document\schema\xmlSchemaCopyValue`](../../docs/core_catalog/bindings/document.lm2#L94128)

  Copies the precomputed value. This duplicates any string within.

  **Result:** the copy or NULL if a copy for a data-type is not implemented.

  **Call shape:**

  ```lm2
  document\schema\libxml2\xmlSchemaCopyValue(val := input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [xmlschemastypes.c:3813](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemastypes.c#L3813) · [xmlschemastypes.h:149](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemastypes.h#L149)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_e1c53c7b44a373b1).

- [`document\schema\xmlSchemaFreeType`](../../docs/core_catalog/bindings/document.lm2#L94092)

  Deallocate a Schema Type structure.

  **Call shape:**

  ```lm2
  document\schema\libxml2\xmlSchemaFreeType(type := input_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [xmlschemas.c:3896](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemas.c#L3896) · [schemasInternals.h:797](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/schemasInternals.h#L797)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_43b21c758f6fd9c6).

- [`document\schema\xmlSchemaFreeValue`](../../docs/core_catalog/bindings/document.lm2#L94170)

  Cleanup the default XML Schemas type library

  **Call shape:**

  ```lm2
  document\schema\libxml2\xmlSchemaFreeValue(val := input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [xmlschemastypes.c:1246](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemastypes.c#L1246) · [xmlschemastypes.h:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemastypes.h#L69)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_aa0dca43c14f4556).

- [`document\schema\xmlSchemaGetBuiltInListSimpleTypeItemType`](../../docs/core_catalog/bindings/document.lm2#L94083)

  Lookup function

  **Result:** the item type of `type` as defined by the built-in datatype
  hierarchy of XML Schema Part 2: Datatypes, or NULL in case of an error.

  **Call shape:**

  ```lm2
  document\schema\libxml2\xmlSchemaGetBuiltInListSimpleTypeItemType(type := input_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [xmlschemastypes.c:1332](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemastypes.c#L1332) · [xmlschemastypes.h:83](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemastypes.h#L83)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_27bb69b2e78c545f).

- [`document\schema\xmlSchemaGetBuiltInType`](../../docs/core_catalog/bindings/document.lm2#L93088)

  Gives you the type struct for a built-in type by its type id.

  **Result:** the type if found, NULL otherwise.

  **Call shape:**

  ```lm2
  document\schema\libxml2\xmlSchemaGetBuiltInType(type := input_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [xmlschemastypes.c:982](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemastypes.c#L982) · [xmlschemastypes.h:90](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemastypes.h#L90)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_89e01b4a04e47617).

- [`document\schema\xmlSchemaGetCanonValue`](../../docs/core_catalog/bindings/document.lm2#L93618)

  Get the canonical lexical representation of the value. The caller has to FREE the returned retValue.

  **Result:** 0 if the value could be built, 1 if the value type is
  not supported yet and -1 in case of API errors.

  **Call shape:**

  ```lm2
  document\schema\libxml2\xmlSchemaGetCanonValue(val := input_val; retValue := input_retValue)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [xmlschemastypes.c:5746](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemastypes.c#L5746) · [xmlschemastypes.h:119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemastypes.h#L119)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_802cdda1c3bd3edf).

- [`document\schema\xmlSchemaGetCanonValueWhtsp`](../../docs/core_catalog/bindings/document.lm2#L93604)

  Get the canonical representation of the value. The caller has to free the returned `retValue`.

  **Result:** 0 if the value could be built, 1 if the value type is
  not supported yet and -1 in case of API errors.

  **Call shape:**

  ```lm2
  document\schema\libxml2\xmlSchemaGetCanonValueWhtsp(val := input_val; retValue := input_retValue; ws := input_ws)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [xmlschemastypes.c:6083](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemastypes.c#L6083) · [xmlschemastypes.h:122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemastypes.h#L122)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_ff272741ab669c63).

- [`document\schema\xmlSchemaGetPredefinedType`](../../docs/core_catalog/bindings/document.lm2#L93032)

  Lookup a type in the default XML Schemas type library

  **Result:** the type if found, NULL otherwise

  **Call shape:**

  ```lm2
  document\schema\libxml2\xmlSchemaGetPredefinedType(name := input_name; ns := input_ns)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [xmlschemastypes.c:1316](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemastypes.c#L1316) · [xmlschemastypes.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemastypes.h#L45)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_1cde81a926e1f17c).

- [`document\schema\xmlSchemaGetValType`](../../docs/core_catalog/bindings/document.lm2#L94150)

  Accessor for the type of a value

  **Result:** the xmlSchemaValType of the value

  **Call shape:**

  ```lm2
  document\schema\libxml2\xmlSchemaGetValType(val := input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [xmlschemastypes.c:6134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemastypes.c#L6134) · [xmlschemastypes.h:151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemastypes.h#L151)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_0dc64a40ccf0a28b).

- [`document\schema\xmlSchemaInitTypes`](../../docs/core_catalog/bindings/document.lm2#L93887)

  Initialize the default XML Schemas type library

  **Result:** 0 on success, -1 on error.

  **Call shape:**

  ```lm2
  document\schema\libxml2\xmlSchemaInitTypes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [xmlschemastypes.c:532](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemastypes.c#L532) · [xmlschemastypes.h:40](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemastypes.h#L40)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_437635a7a039b9d4).

- [`document\schema\xmlSchemaNewNOTATIONValue`](../../docs/core_catalog/bindings/document.lm2#L93045)

  Allocate a new NOTATION value. The given values are consumed and freed with the struct.

  **Result:** a pointer to the new value or NULL in case of error

  **Call shape:**

  ```lm2
  document\schema\libxml2\xmlSchemaNewNOTATIONValue(name := input_name; ns := input_ns)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [xmlschemastypes.c:1199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemastypes.c#L1199) · [xmlschemastypes.h:138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemastypes.h#L138)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_309a8e8807960219).

- [`document\schema\xmlSchemaNewQNameValue`](../../docs/core_catalog/bindings/document.lm2#L93058)

  Allocate a new QName value. The given values are consumed and freed with the struct.

  **Result:** a pointer to the new value or NULL in case of an error.

  **Call shape:**

  ```lm2
  document\schema\libxml2\xmlSchemaNewQNameValue(namespaceName := input_namespaceName; localName := input_localName)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [xmlschemastypes.c:1223](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemastypes.c#L1223) · [xmlschemastypes.h:141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemastypes.h#L141)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_4da6715fa6b2620e).

- [`document\schema\xmlSchemaNewStringValue`](../../docs/core_catalog/bindings/document.lm2#L93144)

  Allocate a new simple type value. The type can be of XML_SCHEMAS_STRING. WARNING: This one is intended to be expanded for other string based types. We need this for anySimpleType as well. The given value is consumed and freed with the struct.

  **Result:** a pointer to the new value or NULL in case of error

  **Call shape:**

  ```lm2
  document\schema\libxml2\xmlSchemaNewStringValue(type := input_type; value := input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [xmlschemastypes.c:1170](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemastypes.c#L1170) · [xmlschemastypes.h:135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemastypes.h#L135)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_3b46f3027f6f5d6b).

- [`document\schema\xmlSchemaValPredefTypeNode`](../../docs/core_catalog/bindings/document.lm2#L93505)

  Check that a value conforms to the lexical space of the predefined type. if true a value is computed and returned in `val`.

  **Result:** 0 if this validates, a positive error code number otherwise
  and -1 in case of internal or API error.

  **Call shape:**

  ```lm2
  document\schema\libxml2\xmlSchemaValPredefTypeNode(type := input_type; value := input_value; val := input_val; node := input_node)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [xmlschemastypes.c:3619](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemastypes.c#L3619) · [xmlschemastypes.h:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemastypes.h#L52)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_d96f6490962e840d).

- [`document\schema\xmlSchemaValPredefTypeNodeNoNorm`](../../docs/core_catalog/bindings/document.lm2#L93516)

  Check that a value conforms to the lexical space of the predefined type. if true a value is computed and returned in `val`. This one does apply any normalization to the value.

  **Result:** 0 if this validates, a positive error code number otherwise
  and -1 in case of internal or API error.

  **Call shape:**

  ```lm2
  document\schema\libxml2\xmlSchemaValPredefTypeNodeNoNorm(type := input_type; value := input_value; val := input_val; node := input_node)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [xmlschemastypes.c:3637](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemastypes.c#L3637) · [xmlschemastypes.h:114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemastypes.h#L114)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_a36051951b074956).

- [`document\schema\xmlSchemaValueAppend`](../../docs/core_catalog/bindings/document.lm2#L94117)

  Appends a next sibling to a list of computed values.

  **Result:** 0 if succeeded and -1 on API errors.

  **Call shape:**

  ```lm2
  document\schema\libxml2\xmlSchemaValueAppend(prev := input_prev; cur := input_cur)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [xmlschemastypes.c:1093](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemastypes.c#L1093) · [xmlschemastypes.h:126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemastypes.h#L126)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_6ec01718d2d8d342).

- [`document\schema\xmlSchemaValueGetAsBoolean`](../../docs/core_catalog/bindings/document.lm2#L94161)

  Accessor for the boolean value of a computed value.

  **Result:** 1 if true and 0 if false, or in case of an error. Hmm.

  **Call shape:**

  ```lm2
  document\schema\libxml2\xmlSchemaValueGetAsBoolean(val := input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [xmlschemastypes.c:1156](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemastypes.c#L1156) · [xmlschemastypes.h:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemastypes.h#L133)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_7db9c68f3ed1dd20).

- [`document\schema\xmlSchemaValueGetAsString`](../../docs/core_catalog/bindings/document.lm2#L94139)

  Accessor for the string value of a computed value.

  **Result:** the string value or NULL if there was none, or on
  API errors.

  **Call shape:**

  ```lm2
  document\schema\libxml2\xmlSchemaValueGetAsString(val := input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [xmlschemastypes.c:1124](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemastypes.c#L1124) · [xmlschemastypes.h:131](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemastypes.h#L131)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_000b46813ed28197).

- [`document\schema\xmlSchemaValueGetNext`](../../docs/core_catalog/bindings/document.lm2#L94104)

  Accessor for the next sibling of a list of computed values.

  **Result:** the next value or NULL if there was none, or on
  API errors.

  **Call shape:**

  ```lm2
  document\schema\libxml2\xmlSchemaValueGetNext(cur := input_cur)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [xmlschemastypes.c:1109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemastypes.c#L1109) · [xmlschemastypes.h:129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemastypes.h#L129)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_b9c7d1e63cbd146f).

- [`document\schema\xmlSchemaWhiteSpaceReplace`](../../docs/core_catalog/bindings/document.lm2#L93076)

  Replaces 0xd, 0x9 and 0xa with a space.

  **Result:** the new string or NULL if no change was required.

  **Call shape:**

  ```lm2
  document\schema\libxml2\xmlSchemaWhiteSpaceReplace(value := input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [xmlschemastypes.c:2202](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemastypes.c#L2202) · [xmlschemastypes.h:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemastypes.h#L97)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_e7ce3a895c457988).

<a id="purpose-resources"></a>
## Contexts and diagnostics

Schemas and validation contexts have their own cleanup operations. A resource loader locates external schema parts; SAX integration connects validation to parser events.

| Arguments | Meaning and use |
| --- | --- |
| `schema`, `ctxt`, `vctxt` | A processing context, reader/writer or the document/node acted on. The context retains settings and state between calls. |
| `sax`, `user_data` | SAX and I/O callbacks with user state. Err/warn/serror receives diagnostics; ioread/ioclose services the opened source. |
| `output`, `loader`, `sax`, `user_data`, `plug`, `data`, `wildcard` | Diagnostic output, an external-resource loader or SAX plug with user state; wildcard is a schema name-constraint object. |

- [`document\schema\xmlRelaxNGDump`](../../docs/core_catalog/bindings/document.lm2#L93156)

  Dump a RelaxNG structure back

  **Call shape:**

  ```lm2
  document\schema\libxml2\xmlRelaxNGDump(output := input_output; schema := input_schema)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [relaxng.c:7696](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/relaxng.c#L7696) · [relaxng.h:170](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/relaxng.h#L170)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_985e1eebc65abd8e).

- [`document\schema\xmlRelaxNGDumpTree`](../../docs/core_catalog/bindings/document.lm2#L93163)

  Dump the transformed RelaxNG tree.

  **Call shape:**

  ```lm2
  document\schema\libxml2\xmlRelaxNGDumpTree(output := input_output; schema := input_schema)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [relaxng.c:7728](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/relaxng.c#L7728) · [relaxng.h:175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/relaxng.h#L175)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_0103a760fd24d36a).

- [`document\schema\xmlRelaxNGFree`](../../docs/core_catalog/bindings/document.lm2#L93955)

  Deallocate a RelaxNG structure.

  **Call shape:**

  ```lm2
  document\schema\libxml2\xmlRelaxNGFree(schema := input_schema)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [relaxng.c:745](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/relaxng.c#L745) · [relaxng.h:167](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/relaxng.h#L167)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_c54e1fb7dade3ff3).

- [`document\schema\xmlRelaxNGSetResourceLoader`](../../docs/core_catalog/bindings/document.lm2#L93205)

  Set the callback function used to load external resources.

  **Call shape:**

  ```lm2
  document\schema\libxml2\xmlRelaxNGSetResourceLoader(ctxt := input_ctxt; loader := input_loader; vctxt := input_vctxt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [relaxng.c:7498](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/relaxng.c#L7498) · [relaxng.h:161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/relaxng.h#L161)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_141937968467cf93).

- [`document\schema\xmlSchemaDump`](../../docs/core_catalog/bindings/document.lm2#L93175)

  Dump a Schema structure.

  **Call shape:**

  ```lm2
  document\schema\libxml2\xmlSchemaDump(output := input_output; schema := input_schema)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [xmlschemas.c:4430](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemas.c#L4430) · [xmlschemas.h:171](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemas.h#L171)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_12d9b63627f4c62a).

- [`document\schema\xmlSchemaFree`](../../docs/core_catalog/bindings/document.lm2#L94014)

  Deallocate a Schema structure.

  **Call shape:**

  ```lm2
  document\schema\libxml2\xmlSchemaFree(schema := input_schema)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [xmlschemas.c:4037](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemas.c#L4037) · [xmlschemas.h:168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemas.h#L168)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_3d03f0a384df2353).

- [`document\schema\xmlSchemaFreeWildcard`](../../docs/core_catalog/bindings/document.lm2#L94232)

  Deallocates a wildcard structure.

  **Call shape:**

  ```lm2
  document\schema\libxml2\xmlSchemaFreeWildcard(wildcard := input_wildcard)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [xmlschemas.c:3745](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemas.c#L3745) · [schemasInternals.h:798](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/schemasInternals.h#L798)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_fa1d585976e79765).

- [`document\schema\xmlSchemaSAXPlug`](../../docs/core_catalog/bindings/document.lm2#L93809)

  Plug a SAX based validation layer in a SAX parsing event flow. The original `saxptr` and `dataptr` data are replaced by new pointers but the calls to the original will be maintained.

  **Result:** a pointer to a data structure needed to unplug the validation layer
  or NULL in case of errors.

  **Call shape:**

  ```lm2
  document\schema\libxml2\xmlSchemaSAXPlug(ctxt := input_ctxt; sax := input_sax; user_data := input_user_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [xmlschemas.c:28102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemas.c#L28102) · [xmlschemas.h:231](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemas.h#L231)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_faf3c475d9daec57).

- [`document\schema\xmlSchemaSAXUnplug`](../../docs/core_catalog/bindings/document.lm2#L94070)

  Unplug a SAX based validation layer in a SAX parsing event flow. The original pointers used in the call are restored.

  **Result:** 0 in case of success and -1 in case of failure.

  **Call shape:**

  ```lm2
  document\schema\libxml2\xmlSchemaSAXUnplug(plug := input_plug)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [xmlschemas.c:28246](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemas.c#L28246) · [xmlschemas.h:235](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemas.h#L235)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_2f8220b82ed3aae4).

- [`document\schema\xmlSchemaSetResourceLoader`](../../docs/core_catalog/bindings/document.lm2#L93438)

  Register a callback function that will be called to load documents or external entities.

  **Call shape:**

  ```lm2
  document\schema\libxml2\xmlSchemaSetResourceLoader(ctxt := input_ctxt; loader := input_loader; data := input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [xmlschemas.c:21048](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlschemas.c#L21048) · [xmlschemas.h:159](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemas.h#L159)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_52d231474efe2021).

- [`document\schema\xmlSchematronFree`](../../docs/core_catalog/bindings/document.lm2#L94242)

  Deallocate a Schematron structure.

  **Call shape:**

  ```lm2
  document\schema\libxml2\xmlSchematronFree(schema := input_schema)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [schematron.c:603](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/schematron.c#L603) · [schematron.h:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/schematron.h#L107)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_9f58a1ff38960f93).

[All operator groups](../operators.en.md)
