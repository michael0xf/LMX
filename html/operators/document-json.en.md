# JSON data

JSON data — the cJSON, Jansson, jsmn and netCDF libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\json`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| Jansson | [Help](../../docs/core_catalog/bindings/acoustic_jansson.help.lm2) · [Example](../../docs/core_catalog/bindings/help/acoustic_jansson.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L64796) | Parse, build and serialize JSON with reference-counted values. |
| netCDF | [Help](../../docs/core_catalog/bindings/scientific_formats_netcdf.help.lm2) · [Example](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L66072) | Reading and writing scientific arrays, dimensions, variables and metadata. |
| cJSON | [Help](../../docs/core_catalog/bindings/systems_cjson.help.lm2) · [Example](../../docs/core_catalog/bindings/help/systems_cjson.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L63716) | JSON parsing and construction use an owned tree of cJSON nodes. |
| jsmn | [Help](../../docs/core_catalog/bindings/systems_jsmn.help.lm2) · [Example](../../docs/core_catalog/bindings/help/systems_jsmn.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L66018) | A small allocation-free JSON tokenizer whose tokens are offsets into the caller's original text. |

<a id="adapter-examples"></a>
## Adapter examples in LMX

- [Retrieving allocation and deallocation functions through `json_get_alloc_funcs`](../../docs/core_catalog/signatures/examples/callback_cells.lm2#L6)

## Contents

- [JSON parsing and reading](#purpose-parsing)
- [Objects and fields](#purpose-objects)
- [Arrays and elements](#purpose-arrays)
- [Values and types](#purpose-values)
- [JSON serialization and writing](#purpose-serialization)
- [Contexts, memory and comparison](#purpose-resources)

<a id="purpose-parsing"></a>
## JSON parsing and reading

Jansson and cJSON build value trees. jsmn returns tokens containing offsets into the original text, which must remain available while tokens are read. NCJ supports netCDF's JSON representation.

| Arguments | Meaning and use |
| --- | --- |
| `value`, `input`, `text`, `len`, `buffer_length`, `require_null_terminated`, `return_parse_end`, `js` | JSON text and its length; return_parse_end receives the stopping position, and require_null_terminated requires string termination after JSON. Jsmn uses parser and a supplied tokens array of num_tokens entries. |
| `flags`, `error`, `buffer`, `buflen`, `callback`, `data`, `path` | Parse/output mode, diagnostic error and a text buffer or callback. A Jansson callback receives user data; output/textp receives allocated text where specified. |

- [`document\json\NCJparse`](../../docs/core_catalog/bindings/document.lm2#L66095)

  Parse a string to NCjson

  **Call shape [`NCJparse`](../../docs/core_catalog/bindings/document.lm2#L66095):**

  ```lm2
  document\json\netcdf\NCJparse(input_text input_flags input_jsonp)
  ```

  **C implementation:** [ncjson.c:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncjson.c&lang=en#line-143)

  Source: [ncjson.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fncjson.h&lang=en#line-71) · [LMX adapter: document.lm2:66085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66085) · [ncjson.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fncjson.h&lang=en#line-72) · [LMX adapter: document.lm2:66085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66085)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_c9bf49a1a6b15e60).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\json\NCJparsen`](../../docs/core_catalog/bindings/document.lm2#L66365)

  Parse a counted string to NCjson

  **Call shape [`NCJparsen`](../../docs/core_catalog/bindings/document.lm2#L66365):**

  ```lm2
  document\json\netcdf\NCJparsen(input_len input_text input_flags input_jsonp)
  ```

  **C implementation:** [ncjson.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncjson.c&lang=en#line-150)

  Source: [ncjson.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fncjson.h&lang=en#line-74) · [LMX adapter: document.lm2:66353](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66353) · [ncjson.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fncjson.h&lang=en#line-75) · [LMX adapter: document.lm2:66353](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66353)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_528ac750b599817b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\json\Parse`](../../docs/core_catalog/bindings/document.lm2#L63923)

  Supply a block of JSON, and this returns a cJSON object you can interrogate.

  **Call shape [`cJSON_Parse`](../../docs/core_catalog/bindings/document.lm2#L63923):**

  ```lm2
  document\json\cjson\Parse(input_value)
  ```

  **C implementation:** [cJSON.c:1222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-1222)

  Source: [cJSON.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-153) · [LMX adapter: document.lm2:63917](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63917) · [cJSON.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-154) · [LMX adapter: document.lm2:63917](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63917)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_c222152e596a3f84).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Parsing](https://en.wikipedia.org/wiki/Parsing) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON.h:154 (cjson: cJSON_Parse)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-154) · [LMX adapter: document.lm2:63917](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63917)

- [`document\json\ParseWithLength`](../../docs/core_catalog/bindings/document.lm2#L64171)

  **Call shape [`cJSON_ParseWithLength`](../../docs/core_catalog/bindings/document.lm2#L64171):**

  ```lm2
  document\json\cjson\ParseWithLength(input_value input_buffer_length)
  ```

  <a id="worked-capi_38d234b288ea6b0c"></a>
  **LMX example · `cJSON_ParseWithLength`**

  Save the address returned by `ParseWithLength` and check it before accessing the data.

  ```lm2
  @document\json\cjson\cJSON: address := document\json\cjson\ParseWithLength(givenValue buffer_length)
  int: hasAddress := address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  **C implementation:** [cJSON.c:1227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-1227)

  Source: [cJSON.h:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-155) · [LMX adapter: document.lm2:64164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64164)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_38d234b288ea6b0c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Parsing](https://en.wikipedia.org/wiki/Parsing) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON.h:155 (cjson: cJSON_ParseWithLength)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-155) · [LMX adapter: document.lm2:64164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64164)

- [`document\json\ParseWithLengthOpts`](../../docs/core_catalog/bindings/document.lm2#L64189)

  **Call shape [`cJSON_ParseWithLengthOpts`](../../docs/core_catalog/bindings/document.lm2#L64189):**

  ```lm2
  document\json\cjson\ParseWithLengthOpts(input_value input_buffer_length input_return_parse_end input_require_null_terminated)
  ```

  **C implementation:** [cJSON.c:1142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-1142)

  Source: [cJSON.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-159) · [LMX adapter: document.lm2:64176](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64176)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_2f39b2e2b0a8865a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Parsing](https://en.wikipedia.org/wiki/Parsing) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON.h:159 (cjson: cJSON_ParseWithLengthOpts)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-159) · [LMX adapter: document.lm2:64176](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64176)

- [`document\json\ParseWithOpts`](../../docs/core_catalog/bindings/document.lm2#L64147)

  If you supply a ptr in return_parse_end and parsing fails, then return_parse_end will contain a pointer to the error so will match cJSON_GetErrorPtr().

  **Call shape [`cJSON_ParseWithOpts`](../../docs/core_catalog/bindings/document.lm2#L64147):**

  ```lm2
  document\json\cjson\ParseWithOpts(input_value input_return_parse_end input_require_null_terminated)
  ```

  **C implementation:** [cJSON.c:1126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-1126)

  Source: [cJSON.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-157) · [LMX adapter: document.lm2:64134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64134) · [cJSON.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-158) · [LMX adapter: document.lm2:64134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64134)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_dd90774df991f74c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Parsing](https://en.wikipedia.org/wiki/Parsing) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON.h:158 (cjson: cJSON_ParseWithOpts)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-158) · [LMX adapter: document.lm2:64134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64134)

- [`document\json\jsmn_parse`](../../docs/core_catalog/bindings/document.lm2#L66055)

  Run JSON parser. It parses a JSON data string into and array of tokens, each describing a single JSON object.

  **Call shape [`jsmn_parse`](../../docs/core_catalog/bindings/document.lm2#L66055):**

  ```lm2
  document\json\jsmn\jsmn_parse(input_parser input_js input_len input_tokens input_num_tokens)
  ```

  **Implementation in header:** [jsmn.h:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjsmn%2Fjsmn.h&lang=en#line-265) · [LMX adapter: document.lm2:66041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66041)

  Source: [jsmn.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjsmn%2Fjsmn.h&lang=en#line-94) · [LMX adapter: document.lm2:66041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66041) · [jsmn.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjsmn%2Fjsmn.h&lang=en#line-99) · [LMX adapter: document.lm2:66041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66041)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_jsmn.md#method-capi_b68087f984a35ebb).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Parsing](https://en.wikipedia.org/wiki/Parsing) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jsmn.h:99 (jsmn: jsmn_parse)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjsmn%2Fjsmn.h&lang=en#line-99) · [LMX adapter: document.lm2:66041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66041)

  <a id="scenario-data_jsmn_incremental"></a>
  **Continue parsing an incomplete JSON document**

  Give the parser only the first part of a document. It reports incomplete input; preserve its state and call it again with the full string containing the same prefix.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/document.lm2"
  include: "../bindings/extensions/jsmn.lm2"

  JsmnIncremental:
      return: int
      run:
          []char: inputBytes := "{\"ok\":true,\"n\":7}\0"
          const: @char: input := @inputBytes[0]
          document\json\jsmn\jsmn_parser: parser
          @document\json\jsmn\jsmntok_t: tokens := Standard\malloc(8 * sizeof(document\json\jsmn\jsmntok_t))
          Standard\assert(tokens != 0)
          document\json\jsmn_init(@parser)
          Standard\assert(document\json\jsmn_parse(@parser, input, 10, tokens, 8) = JsmnNative\JSMN_ERROR_PART())
          int: count := document\json\jsmn_parse(@parser, input, Standard\strlen(input), tokens, 8)
          Standard\assert(count = 5)
          Standard\free(tokens)
          Standard\assert(count = 5)
          Standard\puts("incomplete -> complete: 5 tokens")
          return: 0
  ```

  The first call returns JSMN_ERROR_PART and the second returns five tokens for the complete object. Tokens refer to slices of the original string, so retain both the input and token buffer while parsing.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_jsmn_incremental.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_jsmn_incremental.lm3&lang=en&ref=main#line-1)

- [`document\json\load_callback`](../../docs/core_catalog/bindings/document.lm2#L65053)

  **Call shape [`json_load_callback`](../../docs/core_catalog/bindings/document.lm2#L65053):**

  ```lm2
  document\json\jansson\load_callback(input_callback input_data input_flags input_error)
  ```

  **C implementation:** [load.c:1081](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fload.c&lang=en#line-1081)

  Source: [jansson.h:376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-376) · [LMX adapter: document.lm2:65040](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65040)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_acbecc7c12490e3c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Parsing](https://en.wikipedia.org/wiki/Parsing) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:376 (jansson: json_load_callback)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-376) · [LMX adapter: document.lm2:65040](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65040)

- [`document\json\load_file`](../../docs/core_catalog/bindings/document.lm2#L64991)

  **Call shape [`json_load_file`](../../docs/core_catalog/bindings/document.lm2#L64991):**

  ```lm2
  document\json\jansson\load_file(input_path input_flags input_error)
  ```

  **C implementation:** [load.c:1031](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fload.c&lang=en#line-1031)

  Source: [jansson.h:374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-374) · [LMX adapter: document.lm2:64981](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64981)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_36896f715ddbdb93).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Parsing](https://en.wikipedia.org/wiki/Parsing) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:374 (jansson: json_load_file)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-374) · [LMX adapter: document.lm2:64981](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64981)

- [`document\json\loadb`](../../docs/core_catalog/bindings/document.lm2#L65008)

  **Call shape [`json_loadb`](../../docs/core_catalog/bindings/document.lm2#L65008):**

  ```lm2
  document\json\jansson\loadb(input_buffer input_buflen input_flags input_error)
  ```

  **C implementation:** [load.c:943](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fload.c&lang=en#line-943)

  Source: [jansson.h:368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-368) · [LMX adapter: document.lm2:64996](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64996)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_5bf3eaac1de535e5).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Parsing](https://en.wikipedia.org/wiki/Parsing) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:368 (jansson: json_loadb)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-368) · [LMX adapter: document.lm2:64996](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64996)

- [`document\json\loadf`](../../docs/core_catalog/bindings/document.lm2#L65092)

  **Call shape [`json_loadf`](../../docs/core_catalog/bindings/document.lm2#L65092):**

  ```lm2
  document\json\jansson\loadf(input_input input_flags input_error)
  ```

  **C implementation:** [load.c:968](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fload.c&lang=en#line-968)

  Source: [jansson.h:370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-370) · [LMX adapter: document.lm2:65082](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65082)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_e3b35f6ca70aec5d).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Parsing](https://en.wikipedia.org/wiki/Parsing) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:370 (jansson: json_loadf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-370) · [LMX adapter: document.lm2:65082](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65082)

- [`document\json\loadfd`](../../docs/core_catalog/bindings/document.lm2#L65035)

  **Call shape [`json_loadfd`](../../docs/core_catalog/bindings/document.lm2#L65035):**

  ```lm2
  document\json\jansson\loadfd(input_input input_flags input_error)
  ```

  **C implementation:** [load.c:1003](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fload.c&lang=en#line-1003)

  Source: [jansson.h:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-372) · [LMX adapter: document.lm2:65025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65025)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_28c0cf96ce9ee470).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Parsing](https://en.wikipedia.org/wiki/Parsing) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:372 (jansson: json_loadfd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-372) · [LMX adapter: document.lm2:65025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65025)

- [`document\json\loads`](../../docs/core_catalog/bindings/document.lm2#L64977)

  **Call shape [`json_loads`](../../docs/core_catalog/bindings/document.lm2#L64977):**

  ```lm2
  document\json\jansson\loads(input_input input_flags input_error)
  ```

  **C implementation:** [load.c:902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fload.c&lang=en#line-902)

  Source: [jansson.h:366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-366) · [LMX adapter: document.lm2:64967](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64967)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_3e2b03b8970c9712).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Parsing](https://en.wikipedia.org/wiki/Parsing) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:366 (jansson: json_loads)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-366) · [LMX adapter: document.lm2:64967](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64967)

  <a id="scenario-data_jansson_strict_decode"></a>
  **Reject duplicate keys and decode Unicode**

  Reject duplicate keys so that two mode fields produce an error instead of silently choosing the last value. Then parse a valid document containing the Unicode escape \u03b1.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/document.lm2"
  include: "../bindings/extensions/jansson.lm2"

  JanssonStrictDecode:
      return: int
      run:
          []char: duplicateKeysJson := "{\"mode\":\"safe\",\"mode\":\"fast\"}\0"
          []char: validJson := "{\"name\":\"\\u03b1\",\"count\":42}\0"
          []char: nameKey := "name\0"
          []char: countKey := "count\0"
          @document\json\jansson\json_t: invalid := document\json\loads(@duplicateKeysJson[0], JanssonNative\JSON_REJECT_DUPLICATES(), 0)
          Standard\assert(invalid = 0)
          @document\json\jansson\json_t: root := document\json\loads(@validJson[0], JanssonNative\JSON_REJECT_DUPLICATES(), 0)
          Standard\assert(root != 0)
          const: @char: name := document\json\string_value(document\json\object_get(root, @nameKey[0]))
          Standard\assert(name != 0 && Standard\strcmp(name, "α") = 0)
          Standard\assert(document\json\integer_value(document\json\object_get(root, @countKey[0])) = 42)
          Standard\assert(Standard\strcmp(name "α") = 0)
          Standard\puts("decoded name: α")
          document\json\decref(root)
          return: 0
  ```

  The duplicate-key document is rejected. The valid document yields the string α and count 42; the string belongs to the tree and is read before that tree is released.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_jansson_strict_decode.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_jansson_strict_decode.lm3&lang=en&ref=main#line-1)

<a id="example-capi_b68087f984a35ebb"></a>
### LMX example · `jsmn_parse`

Initialize the parser with `jsmn_init`. The object `{"a":1}` occupies seven bytes. Reserve three token records to describe its parts.

```lm2
ReadJsonObject:
    @document\json\jsmn\jsmn_parser: parser
    const: @char: json
    @document\json\jsmn\jsmntok_t: tokens
    return: int
    run:
        const: size_t: length := 7
        const: uint: capacity := 3
        return: document\json\jsmn\jsmn_parse(parser json length tokens capacity)
```

Result 3 means the object, key `a` and number 1 all fit. Token offsets refer to the input text, so keep it while reading the values.

[`jsmn_parse`](../../docs/core_catalog/bindings/help/systems_jsmn.md#method-capi_b68087f984a35ebb) · [Reference inputs](../../docs/core_catalog/bindings/systems_jsmn.help.lm2#L78) · [Call check](../../docs/core_catalog/bindings/systems_jsmn.help.lm2#L149)

**Practical examples**

- [Continue parsing an incomplete JSON document](../../docs/core_catalog/bindings/help/systems_jsmn.md#scenario-data_jsmn_incremental)

<a id="purpose-objects"></a>
## Objects and fields

An object maps string keys to values. In cJSON, AddItem transfers node ownership to the container, while AddItemReference adds a reference. In Jansson, _new variants take reference ownership, and lookup normally returns a borrowed reference.

### Creating and populating objects

| Arguments | Meaning and use |
| --- | --- |
| `object`, `value`, `item`, `child`, `newitem` | The JSON value/container acted on by the method. Add/replace takes a new node, get accesses an existing one and detach removes it from its container. |
| `name`, `key`, `string`, `key_len` | An object key with its length, or an array index/count. Iter retains the current field-iteration position. |
| `number`, `boolean`, `raw` | A scalar, source text or value array used to create JSON. In NCJ, sort denotes the JSON node kind. |

- [`document\json\cJSONUtils_SortObject`](../../docs/core_catalog/bindings/document.lm2#L63795)

  Sorts the members of the object into alphabetical order.

  **Call shape [`cJSONUtils_SortObject`](../../docs/core_catalog/bindings/document.lm2#L63795):**

  ```lm2
  document\json\cjson\cJSONUtils_SortObject(input_object)
  ```

  **C implementation:** [cJSON_Utils.c:1311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.c&lang=en#line-1311)

  Source: [cJSON_Utils.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=en#line-80) · [LMX adapter: document.lm2:63790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63790) · [cJSON_Utils.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=en#line-81) · [LMX adapter: document.lm2:63790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63790)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_fefb9b455083d88c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON_Utils.h:81 (cjson: cJSONUtils_SortObject)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=en#line-81) · [LMX adapter: document.lm2:63790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63790)

- [`document\json\AddArrayToObject`](../../docs/core_catalog/bindings/document.lm2#L63997)

  **Call shape [`cJSON_AddArrayToObject`](../../docs/core_catalog/bindings/document.lm2#L63997):**

  ```lm2
  document\json\cjson\AddArrayToObject(input_object input_name)
  ```

  **C implementation:** [cJSON.c:2231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2231)

  Source: [cJSON.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-278) · [LMX adapter: document.lm2:63990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63990)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_c928ad112b484a48).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON.h:278 (cjson: cJSON_AddArrayToObject)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-278) · [LMX adapter: document.lm2:63990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63990)

- [`document\json\AddBoolToObject`](../../docs/core_catalog/bindings/document.lm2#L64037)

  **Call shape [`cJSON_AddBoolToObject`](../../docs/core_catalog/bindings/document.lm2#L64037):**

  ```lm2
  document\json\cjson\AddBoolToObject(input_object input_name input_boolean)
  ```

  **C implementation:** [cJSON.c:2171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2171)

  Source: [cJSON.h:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-273) · [LMX adapter: document.lm2:64028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64028)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_ae503c3f6aa00f53).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON.h:273 (cjson: cJSON_AddBoolToObject)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-273) · [LMX adapter: document.lm2:64028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64028)

- [`document\json\AddFalseToObject`](../../docs/core_catalog/bindings/document.lm2#L64003)

  **Upstream usage excerpt:**

  ```c
  cJSON_AddItemToObject(root, "name", cJSON_CreateString("Jack (\"Bee\") Nimble"));
  cJSON_AddItemToObject(root, "format", fmt = cJSON_CreateObject());
  cJSON_AddStringToObject(fmt, "type", "rect");
  cJSON_AddNumberToObject(fmt, "width", 1920);
  cJSON_AddNumberToObject(fmt, "height", 1080);
  cJSON_AddFalseToObject (fmt, "interlace");
  cJSON_AddNumberToObject(fmt, "frame rate", 24);

  /* Print to text */
  if (print_preallocated(root) != 0) {
      cJSON_Delete(root);
      exit(EXIT_FAILURE);
  }
  ```

  Example license — MIT.

  **Call shape [`cJSON_AddFalseToObject`](../../docs/core_catalog/bindings/document.lm2#L64003):**

  ```lm2
  document\json\cjson\AddFalseToObject(input_object input_name)
  ```

  **C implementation:** [cJSON.c:2159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2159)

  Source: [cJSON.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-272) · [LMX adapter: document.lm2:63990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63990) · [test.c:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fcjson%2Ftest.c&lang=en#line-174)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_619bfe8fef63a269).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON.h:272 (cjson: cJSON_AddFalseToObject)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-272) · [LMX adapter: document.lm2:63990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63990)

- [`document\json\AddItemReferenceToObject`](../../docs/core_catalog/bindings/document.lm2#L64319)

  **Call shape [`cJSON_AddItemReferenceToObject`](../../docs/core_catalog/bindings/document.lm2#L64319):**

  ```lm2
  document\json\cjson\AddItemReferenceToObject(input_object input_string input_item)
  ```

  **C implementation:** [cJSON.c:2125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2125)

  Source: [cJSON.h:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-236) · [LMX adapter: document.lm2:64310](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64310)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_ccb9c7b509eb5562).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON.h:236 (cjson: cJSON_AddItemReferenceToObject)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-236) · [LMX adapter: document.lm2:64310](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64310)

- [`document\json\AddItemToObject`](../../docs/core_catalog/bindings/document.lm2#L64326)

  **Upstream usage excerpt:**

  ```c

  /* Here we construct some JSON standards, from the JSON site. */

  /* Our "Video" datatype: */
  root = cJSON_CreateObject();
  cJSON_AddItemToObject(root, "name", cJSON_CreateString("Jack (\"Bee\") Nimble"));
  cJSON_AddItemToObject(root, "format", fmt = cJSON_CreateObject());
  cJSON_AddStringToObject(fmt, "type", "rect");
  cJSON_AddNumberToObject(fmt, "width", 1920);
  cJSON_AddNumberToObject(fmt, "height", 1080);
  cJSON_AddFalseToObject (fmt, "interlace");
  cJSON_AddNumberToObject(fmt, "frame rate", 24);

  ```

  Example license — MIT.

  **Call shape [`cJSON_AddItemToObject`](../../docs/core_catalog/bindings/document.lm2#L64326):**

  ```lm2
  document\json\cjson\AddItemToObject(input_object input_string input_item)
  ```

  **C implementation:** [cJSON.c:2104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2104)

  Source: [cJSON.h:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-229) · [LMX adapter: document.lm2:64310](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64310) · [test.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fcjson%2Ftest.c&lang=en#line-169)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_a7bba9352476a968).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON.h:229 (cjson: cJSON_AddItemToObject)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-229) · [LMX adapter: document.lm2:64310](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64310)

- [`document\json\AddItemToObjectCS`](../../docs/core_catalog/bindings/document.lm2#L64336)

  Use this when string is definitely const (i.e. a literal, or as good as), and will definitely survive the cJSON object. WARNING: When this function was used, make sure to always check that (item->type & cJSON_StringIsConst) is zero before writing to `item->string`

  **Call shape [`cJSON_AddItemToObjectCS`](../../docs/core_catalog/bindings/document.lm2#L64336):**

  ```lm2
  document\json\cjson\AddItemToObjectCS(input_object input_string input_item)
  ```

  **C implementation:** [cJSON.c:2110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2110)

  Source: [cJSON.h:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-230) · [LMX adapter: document.lm2:64310](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64310) · [cJSON.h:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-233) · [LMX adapter: document.lm2:64310](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64310)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_8f0b8b8e2e420729).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON.h:233 (cjson: cJSON_AddItemToObjectCS)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-233) · [LMX adapter: document.lm2:64310](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64310)

- [`document\json\AddNullToObject`](../../docs/core_catalog/bindings/document.lm2#L64011)

  Helper functions for creating and adding items to an object at the same time. They return the added item or NULL on failure.

  **Call shape [`cJSON_AddNullToObject`](../../docs/core_catalog/bindings/document.lm2#L64011):**

  ```lm2
  document\json\cjson\AddNullToObject(input_object input_name)
  ```

  **C implementation:** [cJSON.c:2135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2135)

  Source: [cJSON.h:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-268) · [LMX adapter: document.lm2:63990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63990) · [cJSON.h:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-270) · [LMX adapter: document.lm2:63990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63990)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_0b051d5f7a7d4b73).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON.h:270 (cjson: cJSON_AddNullToObject)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-270) · [LMX adapter: document.lm2:63990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63990)

- [`document\json\AddNumberToObject`](../../docs/core_catalog/bindings/document.lm2#L64094)

  **Upstream usage excerpt:**

  ```c
  /* Our "Video" datatype: */
  root = cJSON_CreateObject();
  cJSON_AddItemToObject(root, "name", cJSON_CreateString("Jack (\"Bee\") Nimble"));
  cJSON_AddItemToObject(root, "format", fmt = cJSON_CreateObject());
  cJSON_AddStringToObject(fmt, "type", "rect");
  cJSON_AddNumberToObject(fmt, "width", 1920);
  cJSON_AddNumberToObject(fmt, "height", 1080);
  cJSON_AddFalseToObject (fmt, "interlace");
  cJSON_AddNumberToObject(fmt, "frame rate", 24);

  /* Print to text */
  if (print_preallocated(root) != 0) {
      cJSON_Delete(root);
  ```

  Example license — MIT.

  **Call shape [`cJSON_AddNumberToObject`](../../docs/core_catalog/bindings/document.lm2#L64094):**

  ```lm2
  document\json\cjson\AddNumberToObject(input_object input_name input_number)
  ```

  <a id="worked-capi_baa5a20a052977bd"></a>
  **LMX example · `cJSON_AddNumberToObject`**

  Save the address returned by `AddNumberToObject` and check it before accessing the data.

  ```lm2
  @document\json\cjson\cJSON: address := document\json\cjson\AddNumberToObject(object name number)
  int: hasAddress := address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  **C implementation:** [cJSON.c:2183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2183)

  Source: [cJSON.h:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-274) · [LMX adapter: document.lm2:64085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64085) · [test.c:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fcjson%2Ftest.c&lang=en#line-172)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_baa5a20a052977bd).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON.h:274 (cjson: cJSON_AddNumberToObject)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-274) · [LMX adapter: document.lm2:64085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64085)

- [`document\json\AddObjectToObject`](../../docs/core_catalog/bindings/document.lm2#L64017)

  **Call shape [`cJSON_AddObjectToObject`](../../docs/core_catalog/bindings/document.lm2#L64017):**

  ```lm2
  document\json\cjson\AddObjectToObject(input_object input_name)
  ```

  **C implementation:** [cJSON.c:2219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2219)

  Source: [cJSON.h:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-277) · [LMX adapter: document.lm2:63990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63990)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_ad1fcafe6f903629).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON.h:277 (cjson: cJSON_AddObjectToObject)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-277) · [LMX adapter: document.lm2:63990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63990)

- [`document\json\AddRawToObject`](../../docs/core_catalog/bindings/document.lm2#L64051)

  **Call shape [`cJSON_AddRawToObject`](../../docs/core_catalog/bindings/document.lm2#L64051):**

  ```lm2
  document\json\cjson\AddRawToObject(input_object input_name input_raw)
  ```

  **C implementation:** [cJSON.c:2207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2207)

  Source: [cJSON.h:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-276) · [LMX adapter: document.lm2:64042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64042)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_2b2aade8d745c3fa).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON.h:276 (cjson: cJSON_AddRawToObject)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-276) · [LMX adapter: document.lm2:64042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64042)

- [`document\json\AddStringToObject`](../../docs/core_catalog/bindings/document.lm2#L64064)

  **Upstream usage excerpt:**

  ```c

  /* Our "Video" datatype: */
  root = cJSON_CreateObject();
  cJSON_AddItemToObject(root, "name", cJSON_CreateString("Jack (\"Bee\") Nimble"));
  cJSON_AddItemToObject(root, "format", fmt = cJSON_CreateObject());
  cJSON_AddStringToObject(fmt, "type", "rect");
  cJSON_AddNumberToObject(fmt, "width", 1920);
  cJSON_AddNumberToObject(fmt, "height", 1080);
  cJSON_AddFalseToObject (fmt, "interlace");
  cJSON_AddNumberToObject(fmt, "frame rate", 24);

  /* Print to text */
  if (print_preallocated(root) != 0) {
  ```

  Example license — MIT.

  **Call shape [`cJSON_AddStringToObject`](../../docs/core_catalog/bindings/document.lm2#L64064):**

  ```lm2
  document\json\cjson\AddStringToObject(input_object input_name input_string)
  ```

  **C implementation:** [cJSON.c:2195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2195)

  Source: [cJSON.h:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-275) · [LMX adapter: document.lm2:64055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64055) · [test.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fcjson%2Ftest.c&lang=en#line-171)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_123a39cfe586905a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON.h:275 (cjson: cJSON_AddStringToObject)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-275) · [LMX adapter: document.lm2:64055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64055)

- [`document\json\AddTrueToObject`](../../docs/core_catalog/bindings/document.lm2#L64023)

  **Call shape [`cJSON_AddTrueToObject`](../../docs/core_catalog/bindings/document.lm2#L64023):**

  ```lm2
  document\json\cjson\AddTrueToObject(input_object input_name)
  ```

  **C implementation:** [cJSON.c:2147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2147)

  Source: [cJSON.h:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-271) · [LMX adapter: document.lm2:63990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63990)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_96b4a336b95e6828).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON.h:271 (cjson: cJSON_AddTrueToObject)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-271) · [LMX adapter: document.lm2:63990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63990)

- [`document\json\CreateObject`](../../docs/core_catalog/bindings/document.lm2#L64526)

  **Upstream usage excerpt:**

  ```c
  volatile double zero = 0.0;

  /* Here we construct some JSON standards, from the JSON site. */

  /* Our "Video" datatype: */
  root = cJSON_CreateObject();
  cJSON_AddItemToObject(root, "name", cJSON_CreateString("Jack (\"Bee\") Nimble"));
  cJSON_AddItemToObject(root, "format", fmt = cJSON_CreateObject());
  cJSON_AddStringToObject(fmt, "type", "rect");
  cJSON_AddNumberToObject(fmt, "width", 1920);
  cJSON_AddNumberToObject(fmt, "height", 1080);
  cJSON_AddFalseToObject (fmt, "interlace");
  cJSON_AddNumberToObject(fmt, "frame rate", 24);
  ```

  Example license — MIT.

  **Call shape [`cJSON_CreateObject`](../../docs/core_catalog/bindings/document.lm2#L64526):**

  ```lm2
  document\json\cjson\CreateObject()
  ```

  **C implementation:** [cJSON.c:2594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2594)

  Source: [cJSON.h:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-210) · [LMX adapter: document.lm2:64505](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64505) · [test.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fcjson%2Ftest.c&lang=en#line-168)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_06f026ea9c0a7001).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON.h:210 (cjson: cJSON_CreateObject)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-210) · [LMX adapter: document.lm2:64505](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64505)

- [`document\json\CreateObjectReference`](../../docs/core_catalog/bindings/document.lm2#L64618)

  Create an object/array that only references it's elements so they will not be freed by cJSON_Delete

  **Call shape [`cJSON_CreateObjectReference`](../../docs/core_catalog/bindings/document.lm2#L64618):**

  ```lm2
  document\json\cjson\CreateObjectReference(input_child)
  ```

  **C implementation:** [cJSON.c:2545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2545)

  Source: [cJSON.h:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-215) · [LMX adapter: document.lm2:64607](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64607) · [cJSON.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-217) · [LMX adapter: document.lm2:64607](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64607)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_4572a5afe012f72c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON.h:217 (cjson: cJSON_CreateObjectReference)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-217) · [LMX adapter: document.lm2:64607](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64607)

- [`document\json\DeleteItemFromObject`](../../docs/core_catalog/bindings/document.lm2#L64287)

  **Call shape [`cJSON_DeleteItemFromObject`](../../docs/core_catalog/bindings/document.lm2#L64287):**

  ```lm2
  document\json\cjson\DeleteItemFromObject(input_object input_string)
  ```

  **C implementation:** [cJSON.c:2308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2308)

  Source: [cJSON.h:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-244) · [LMX adapter: document.lm2:64281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64281)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_6a81a6b560582431).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON.h:244 (cjson: cJSON_DeleteItemFromObject)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-244) · [LMX adapter: document.lm2:64281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64281)

- [`document\json\DetachItemFromObject`](../../docs/core_catalog/bindings/document.lm2#L64271)

  **Call shape [`cJSON_DetachItemFromObject`](../../docs/core_catalog/bindings/document.lm2#L64271):**

  ```lm2
  document\json\cjson\DetachItemFromObject(input_object input_string)
  ```

  **C implementation:** [cJSON.c:2294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2294)

  Source: [cJSON.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-242) · [LMX adapter: document.lm2:64264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64264)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_b7e2e074353e57a1).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON.h:242 (cjson: cJSON_DetachItemFromObject)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-242) · [LMX adapter: document.lm2:64264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64264)

- [`document\json\IsObject`](../../docs/core_catalog/bindings/document.lm2#L63841)

  **Call shape [`cJSON_IsObject`](../../docs/core_catalog/bindings/document.lm2#L63841):**

  ```lm2
  document\json\cjson\IsObject(input_item)
  ```

  **C implementation:** [cJSON.c:3037](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-3037)

  Source: [cJSON.h:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-197) · [LMX adapter: document.lm2:63805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63805)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_a563c3dcd6c9d40b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON.h:197 (cjson: cJSON_IsObject)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-197) · [LMX adapter: document.lm2:63805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63805)

- [`document\json\ReplaceItemInObject`](../../docs/core_catalog/bindings/document.lm2#L64349)

  **Call shape [`cJSON_ReplaceItemInObject`](../../docs/core_catalog/bindings/document.lm2#L64349):**

  ```lm2
  document\json\cjson\ReplaceItemInObject(input_object input_string input_newitem)
  ```

  **C implementation:** [cJSON.c:2435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2435)

  Source: [cJSON.h:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-251) · [LMX adapter: document.lm2:64340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64340)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_b287c1ebacdd63b8).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON.h:251 (cjson: cJSON_ReplaceItemInObject)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-251) · [LMX adapter: document.lm2:64340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64340)

- [`document\json\object`](../../docs/core_catalog/bindings/document.lm2#L65569)

  construction, destruction, reference counting

  **Call shape [`json_object`](../../docs/core_catalog/bindings/document.lm2#L65569):**

  ```lm2
  document\json\jansson\object()
  ```

  **C implementation:** [value.c:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-65)

  Source: [jansson.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-93) · [LMX adapter: document.lm2:65547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65547) · [jansson.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-95) · [LMX adapter: document.lm2:65547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65547)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_df3b87cba35b0d34).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:95 (jansson: json_object)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-95) · [LMX adapter: document.lm2:65547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65547)

- [`document\json\object_set`](../../docs/core_catalog/bindings/document.lm2#L65311)

  **Call shape [`json_object_set`](../../docs/core_catalog/bindings/document.lm2#L65311):**

  ```lm2
  document\json\jansson\object_set(input_object input_key input_value)
  ```

  **Implementation in header:** [jansson.h:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-248) · [LMX adapter: document.lm2:65302](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65302)

  Source: [jansson.h:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-248) · [LMX adapter: document.lm2:65302](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65302)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_6926838d71aa1297).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:248 (jansson: json_object_set)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-248) · [LMX adapter: document.lm2:65302](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65302)

- [`document\json\object_set_new`](../../docs/core_catalog/bindings/document.lm2#L65318)

  **Call shape [`json_object_set_new`](../../docs/core_catalog/bindings/document.lm2#L65318):**

  ```lm2
  document\json\jansson\object_set_new(input_object input_key input_value)
  ```

  **C implementation:** [value.c:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-146)

  Source: [jansson.h:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-193) · [LMX adapter: document.lm2:65302](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65302)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_a1600c98a4ec8a45).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:193 (jansson: json_object_set_new)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-193) · [LMX adapter: document.lm2:65302](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65302)

- [`document\json\object_set_new_nocheck`](../../docs/core_catalog/bindings/document.lm2#L65325)

  **Call shape [`json_object_set_new_nocheck`](../../docs/core_catalog/bindings/document.lm2#L65325):**

  ```lm2
  document\json\jansson\object_set_new_nocheck(input_object input_key input_value)
  ```

  **C implementation:** [value.c:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-117)

  Source: [jansson.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-195) · [LMX adapter: document.lm2:65302](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65302)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_9fa00a26348d6396).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:195 (jansson: json_object_set_new_nocheck)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-195) · [LMX adapter: document.lm2:65302](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65302)

- [`document\json\object_set_nocheck`](../../docs/core_catalog/bindings/document.lm2#L65332)

  **Call shape [`json_object_set_nocheck`](../../docs/core_catalog/bindings/document.lm2#L65332):**

  ```lm2
  document\json\jansson\object_set_nocheck(input_object input_key input_value)
  ```

  **Implementation in header:** [jansson.h:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-257) · [LMX adapter: document.lm2:65302](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65302)

  Source: [jansson.h:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-257) · [LMX adapter: document.lm2:65302](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65302)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_db2cdf4417e59ae4).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:257 (jansson: json_object_set_nocheck)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-257) · [LMX adapter: document.lm2:65302](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65302)

- [`document\json\object_setn`](../../docs/core_catalog/bindings/document.lm2#L65382)

  **Call shape [`json_object_setn`](../../docs/core_catalog/bindings/document.lm2#L65382):**

  ```lm2
  document\json\jansson\object_setn(input_object input_key input_key_len input_value)
  ```

  **Implementation in header:** [jansson.h:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-252) · [LMX adapter: document.lm2:65371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65371)

  Source: [jansson.h:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-252) · [LMX adapter: document.lm2:65371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65371)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_604d5b2e90993f06).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:252 (jansson: json_object_setn)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-252) · [LMX adapter: document.lm2:65371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65371)

- [`document\json\object_setn_new`](../../docs/core_catalog/bindings/document.lm2#L65390)

  **Call shape [`json_object_setn_new`](../../docs/core_catalog/bindings/document.lm2#L65390):**

  ```lm2
  document\json\jansson\object_setn_new(input_object input_key input_key_len input_value)
  ```

  **C implementation:** [value.c:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-155)

  Source: [jansson.h:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-194) · [LMX adapter: document.lm2:65371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65371)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_0832371603b01bc9).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:194 (jansson: json_object_setn_new)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-194) · [LMX adapter: document.lm2:65371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65371)

- [`document\json\object_setn_new_nocheck`](../../docs/core_catalog/bindings/document.lm2#L65398)

  **Call shape [`json_object_setn_new_nocheck`](../../docs/core_catalog/bindings/document.lm2#L65398):**

  ```lm2
  document\json\jansson\object_setn_new_nocheck(input_object input_key input_key_len input_value)
  ```

  **C implementation:** [value.c:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-125)

  Source: [jansson.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-196) · [LMX adapter: document.lm2:65371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65371)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_7a445da625e4a061).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:196 (jansson: json_object_setn_new_nocheck)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-196) · [LMX adapter: document.lm2:65371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65371)

- [`document\json\object_setn_nocheck`](../../docs/core_catalog/bindings/document.lm2#L65406)

  **Call shape [`json_object_setn_nocheck`](../../docs/core_catalog/bindings/document.lm2#L65406):**

  ```lm2
  document\json\jansson\object_setn_nocheck(input_object input_key input_key_len input_value)
  ```

  **Implementation in header:** [jansson.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-262) · [LMX adapter: document.lm2:65371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65371)

  Source: [jansson.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-262) · [LMX adapter: document.lm2:65371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65371)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_ed03800cc7758b22).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:262 (jansson: json_object_setn_nocheck)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-262) · [LMX adapter: document.lm2:65371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65371)

- [`document\json\object_update`](../../docs/core_catalog/bindings/document.lm2#L65771)

  **Call shape [`json_object_update`](../../docs/core_catalog/bindings/document.lm2#L65771):**

  ```lm2
  document\json\jansson\object_update(input_object input_other)
  ```

  **C implementation:** [value.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-193)

  Source: [jansson.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-201) · [LMX adapter: document.lm2:65764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65764)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_8cf319e82df3b81f).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:201 (jansson: json_object_update)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-201) · [LMX adapter: document.lm2:65764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65764)

- [`document\json\object_update_existing`](../../docs/core_catalog/bindings/document.lm2#L65777)

  **Call shape [`json_object_update_existing`](../../docs/core_catalog/bindings/document.lm2#L65777):**

  ```lm2
  document\json\jansson\object_update_existing(input_object input_other)
  ```

  **C implementation:** [value.c:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-209)

  Source: [jansson.h:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-202) · [LMX adapter: document.lm2:65764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65764)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_96450ad155847e8d).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:202 (jansson: json_object_update_existing)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-202) · [LMX adapter: document.lm2:65764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65764)

- [`document\json\object_update_existing_new`](../../docs/core_catalog/bindings/document.lm2#L65783)

  **Call shape [`json_object_update_existing_new`](../../docs/core_catalog/bindings/document.lm2#L65783):**

  ```lm2
  document\json\jansson\object_update_existing_new(input_object input_other)
  ```

  **Implementation in header:** [jansson.h:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-277) · [LMX adapter: document.lm2:65764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65764)

  Source: [jansson.h:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-277) · [LMX adapter: document.lm2:65764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65764)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_d53ae2f80899f516).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:277 (jansson: json_object_update_existing_new)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-277) · [LMX adapter: document.lm2:65764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65764)

- [`document\json\object_update_missing`](../../docs/core_catalog/bindings/document.lm2#L65789)

  **Call shape [`json_object_update_missing`](../../docs/core_catalog/bindings/document.lm2#L65789):**

  ```lm2
  document\json\jansson\object_update_missing(input_object input_other)
  ```

  **C implementation:** [value.c:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-225)

  Source: [jansson.h:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-203) · [LMX adapter: document.lm2:65764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65764)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_12b42e93aae5309c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:203 (jansson: json_object_update_missing)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-203) · [LMX adapter: document.lm2:65764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65764)

- [`document\json\object_update_missing_new`](../../docs/core_catalog/bindings/document.lm2#L65795)

  **Call shape [`json_object_update_missing_new`](../../docs/core_catalog/bindings/document.lm2#L65795):**

  ```lm2
  document\json\jansson\object_update_missing_new(input_object input_other)
  ```

  **Implementation in header:** [jansson.h:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-283) · [LMX adapter: document.lm2:65764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65764)

  Source: [jansson.h:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-283) · [LMX adapter: document.lm2:65764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65764)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_f9b786af0ae451a1).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:283 (jansson: json_object_update_missing_new)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-283) · [LMX adapter: document.lm2:65764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65764)

- [`document\json\object_update_new`](../../docs/core_catalog/bindings/document.lm2#L65801)

  **Call shape [`json_object_update_new`](../../docs/core_catalog/bindings/document.lm2#L65801):**

  ```lm2
  document\json\jansson\object_update_new(input_object input_other)
  ```

  **Implementation in header:** [jansson.h:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-271) · [LMX adapter: document.lm2:65764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65764)

  Source: [jansson.h:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-271) · [LMX adapter: document.lm2:65764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65764)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_246acb6a7ed3e814).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:271 (jansson: json_object_update_new)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-271) · [LMX adapter: document.lm2:65764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65764)

- [`document\json\object_update_recursive`](../../docs/core_catalog/bindings/document.lm2#L65807)

  **Call shape [`json_object_update_recursive`](../../docs/core_catalog/bindings/document.lm2#L65807):**

  ```lm2
  document\json\jansson\object_update_recursive(input_object input_other)
  ```

  **C implementation:** [value.c:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-276)

  Source: [jansson.h:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-204) · [LMX adapter: document.lm2:65764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65764)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_8668468f258e04fe).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:204 (jansson: json_object_update_recursive)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-204) · [LMX adapter: document.lm2:65764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65764)

### Finding and iterating fields

| Arguments | Meaning and use |
| --- | --- |
| `object`, `value` | The JSON value/container acted on by the method. Add/replace takes a new node, get accesses an existing one and detach removes it from its container. |
| `iter`, `key`, `string`, `key_len` | An object key with its length, or an array index/count. Iter retains the current field-iteration position. |

- [`document\json\GetObjectItem`](../../docs/core_catalog/bindings/document.lm2#L64123)

  Get item "string" from object. Case insensitive.

  **Call shape [`cJSON_GetObjectItem`](../../docs/core_catalog/bindings/document.lm2#L64123):**

  ```lm2
  document\json\cjson\GetObjectItem(input_object input_string)
  ```

  **C implementation:** [cJSON.c:1968](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-1968)

  Source: [cJSON.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-177) · [LMX adapter: document.lm2:64115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64115) · [cJSON.h:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-178) · [LMX adapter: document.lm2:64115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64115)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_4fc6f4796a64735d).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON.h:178 (cjson: cJSON_GetObjectItem)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-178) · [LMX adapter: document.lm2:64115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64115)

- [`document\json\GetObjectItemCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L64129)

  **Call shape [`cJSON_GetObjectItemCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L64129):**

  ```lm2
  document\json\cjson\GetObjectItemCaseSensitive(input_object input_string)
  ```

  **C implementation:** [cJSON.c:1973](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-1973)

  Source: [cJSON.h:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-179) · [LMX adapter: document.lm2:64115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64115)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_d0b754680b26cd14).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON.h:179 (cjson: cJSON_GetObjectItemCaseSensitive)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-179) · [LMX adapter: document.lm2:64115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64115)

- [`document\json\HasObjectItem`](../../docs/core_catalog/bindings/document.lm2#L64456)

  **Call shape [`cJSON_HasObjectItem`](../../docs/core_catalog/bindings/document.lm2#L64456):**

  ```lm2
  document\json\cjson\HasObjectItem(input_object input_string)
  ```

  **C implementation:** [cJSON.c:1978](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-1978)

  Source: [cJSON.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-180) · [LMX adapter: document.lm2:64449](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64449)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_0c8915191b68c279).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON.h:180 (cjson: cJSON_HasObjectItem)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-180) · [LMX adapter: document.lm2:64449](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64449)

- [`document\json\object_get`](../../docs/core_catalog/bindings/document.lm2#L65104)

  **Call shape [`json_object_get`](../../docs/core_catalog/bindings/document.lm2#L65104):**

  ```lm2
  document\json\jansson\object_get(input_object input_key)
  ```

  **C implementation:** [value.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-100)

  Source: [jansson.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-189) · [LMX adapter: document.lm2:65097](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65097)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_afffdcd3a11c9e43).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:189 (jansson: json_object_get)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-189) · [LMX adapter: document.lm2:65097](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65097)

- [`document\json\object_getn`](../../docs/core_catalog/bindings/document.lm2#L65131)

  **Call shape [`json_object_getn`](../../docs/core_catalog/bindings/document.lm2#L65131):**

  ```lm2
  document\json\jansson\object_getn(input_object input_key input_key_len)
  ```

  **C implementation:** [value.c:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-107)

  Source: [jansson.h:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-191) · [LMX adapter: document.lm2:65122](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65122)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_1642e37251124437).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:191 (jansson: json_object_getn)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-191) · [LMX adapter: document.lm2:65122](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65122)

- [`document\json\object_iter`](../../docs/core_catalog/bindings/document.lm2#L65825)

  **Call shape [`json_object_iter`](../../docs/core_catalog/bindings/document.lm2#L65825):**

  ```lm2
  document\json\jansson\object_iter(input_object)
  ```

  **C implementation:** [value.c:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-288)

  Source: [jansson.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-205) · [LMX adapter: document.lm2:65820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65820)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_e72b38bd02231c31).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:205 (jansson: json_object_iter)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-205) · [LMX adapter: document.lm2:65820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65820)

- [`document\json\object_iter_at`](../../docs/core_catalog/bindings/document.lm2#L65280)

  **Call shape [`json_object_iter_at`](../../docs/core_catalog/bindings/document.lm2#L65280):**

  ```lm2
  document\json\jansson\object_iter_at(input_object input_key)
  ```

  **C implementation:** [value.c:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-298)

  Source: [jansson.h:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-206) · [LMX adapter: document.lm2:65273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65273)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_a9f9ed56186d5497).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:206 (jansson: json_object_iter_at)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-206) · [LMX adapter: document.lm2:65273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65273)

- [`document\json\object_iter_key`](../../docs/core_catalog/bindings/document.lm2#L65585)

  **Call shape [`json_object_iter_key`](../../docs/core_catalog/bindings/document.lm2#L65585):**

  ```lm2
  document\json\jansson\object_iter_key(input_iter)
  ```

  **C implementation:** [value.c:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-318)

  Source: [jansson.h:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-209) · [LMX adapter: document.lm2:65580](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65580)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_16bd40e6dde5530b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:209 (jansson: json_object_iter_key)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-209) · [LMX adapter: document.lm2:65580](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65580)

- [`document\json\object_iter_key_len`](../../docs/core_catalog/bindings/document.lm2#L65603)

  **Call shape [`json_object_iter_key_len`](../../docs/core_catalog/bindings/document.lm2#L65603):**

  ```lm2
  document\json\jansson\object_iter_key_len(input_iter)
  ```

  **C implementation:** [value.c:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-325)

  Source: [jansson.h:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-210) · [LMX adapter: document.lm2:65598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65598)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_194636187f291866).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:210 (jansson: json_object_iter_key_len)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-210) · [LMX adapter: document.lm2:65598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65598)

- [`document\json\object_iter_next`](../../docs/core_catalog/bindings/document.lm2#L65442)

  **Call shape [`json_object_iter_next`](../../docs/core_catalog/bindings/document.lm2#L65442):**

  ```lm2
  document\json\jansson\object_iter_next(input_object input_iter)
  ```

  **C implementation:** [value.c:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-308)

  Source: [jansson.h:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-208) · [LMX adapter: document.lm2:65435](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65435)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_b18e5190b4f150a7).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:208 (jansson: json_object_iter_next)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-208) · [LMX adapter: document.lm2:65435](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65435)

- [`document\json\object_iter_set`](../../docs/core_catalog/bindings/document.lm2#L65456)

  **Call shape [`json_object_iter_set`](../../docs/core_catalog/bindings/document.lm2#L65456):**

  ```lm2
  document\json\jansson\object_iter_set(input_object input_iter input_value)
  ```

  **Implementation in header:** [jansson.h:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-267) · [LMX adapter: document.lm2:65447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65447)

  Source: [jansson.h:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-267) · [LMX adapter: document.lm2:65447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65447)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_bc4ba060d23de549).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:267 (jansson: json_object_iter_set)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-267) · [LMX adapter: document.lm2:65447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65447)

- [`document\json\object_iter_set_new`](../../docs/core_catalog/bindings/document.lm2#L65463)

  **Call shape [`json_object_iter_set_new`](../../docs/core_catalog/bindings/document.lm2#L65463):**

  ```lm2
  document\json\jansson\object_iter_set_new(input_object input_iter input_value)
  ```

  **C implementation:** [value.c:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-339)

  Source: [jansson.h:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-212) · [LMX adapter: document.lm2:65447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65447)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_1ad545e32d6ba13e).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:212 (jansson: json_object_iter_set_new)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-212) · [LMX adapter: document.lm2:65447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65447)

- [`document\json\object_iter_value`](../../docs/core_catalog/bindings/document.lm2#L65594)

  **Call shape [`json_object_iter_value`](../../docs/core_catalog/bindings/document.lm2#L65594):**

  ```lm2
  document\json\jansson\object_iter_value(input_iter)
  ```

  **C implementation:** [value.c:332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-332)

  Source: [jansson.h:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-211) · [LMX adapter: document.lm2:65589](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65589)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_a0e6b0b13694788d).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:211 (jansson: json_object_iter_value)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-211) · [LMX adapter: document.lm2:65589](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65589)

- [`document\json\object_key_to_iter`](../../docs/core_catalog/bindings/document.lm2#L64804)

  **Call shape [`json_object_key_to_iter`](../../docs/core_catalog/bindings/document.lm2#L64804):**

  ```lm2
  document\json\jansson\object_key_to_iter(input_key)
  ```

  **C implementation:** [value.c:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-349)

  Source: [jansson.h:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-207) · [LMX adapter: document.lm2:64799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64799)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_df16e3d0369d958f).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:207 (jansson: json_object_key_to_iter)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-207) · [LMX adapter: document.lm2:64799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64799)

- [`document\json\object_size`](../../docs/core_catalog/bindings/document.lm2#L65651)

  **Call shape [`json_object_size`](../../docs/core_catalog/bindings/document.lm2#L65651):**

  ```lm2
  document\json\jansson\object_size(input_object)
  ```

  <a id="worked-capi_7a1ab211076e92c9"></a>
  **LMX example · `json_object_size`**

  Compare the result of `object_size` with a threshold of 16, including the boundary.

  ```lm2
  size_t: measured := document\json\jansson\object_size(object)
  int: atLeast16 := measured >= 16
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  **C implementation:** [value.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-90)

  Source: [jansson.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-188) · [LMX adapter: document.lm2:65646](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65646)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_7a1ab211076e92c9).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:188 (jansson: json_object_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-188) · [LMX adapter: document.lm2:65646](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65646)

### Updating, detaching and deleting

| Arguments | Meaning and use |
| --- | --- |
| `object`, `newitem`, `target` | The JSON value/container acted on by the method. Add/replace takes a new node, get accesses an existing one and detach removes it from its container. |
| `string`, `key`, `key_len` | An object key with its length, or an array index/count. Iter retains the current field-iteration position. |

- [`document\json\cJSONUtils_FindPointerFromObjectTo`](../../docs/core_catalog/bindings/document.lm2#L63887)

  Given a root object and a target object, construct a pointer from one to the other.

  **Call shape [`cJSONUtils_FindPointerFromObjectTo`](../../docs/core_catalog/bindings/document.lm2#L63887):**

  ```lm2
  document\json\cjson\cJSONUtils_FindPointerFromObjectTo(input_object input_target)
  ```

  **C implementation:** [cJSON_Utils.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.c&lang=en#line-198)

  Source: [cJSON_Utils.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=en#line-77) · [LMX adapter: document.lm2:63879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63879) · [cJSON_Utils.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=en#line-78) · [LMX adapter: document.lm2:63879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63879)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_49935e5612b8f5ae).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON_Utils.h:78 (cjson: cJSONUtils_FindPointerFromObjectTo)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=en#line-78) · [LMX adapter: document.lm2:63879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63879)

- [`document\json\cJSONUtils_SortObjectCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L63800)

  **Call shape [`cJSONUtils_SortObjectCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L63800):**

  ```lm2
  document\json\cjson\cJSONUtils_SortObjectCaseSensitive(input_object)
  ```

  **C implementation:** [cJSON_Utils.c:1316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.c&lang=en#line-1316)

  Source: [cJSON_Utils.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=en#line-82) · [LMX adapter: document.lm2:63790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63790)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_9981830564d954f0).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON_Utils.h:82 (cjson: cJSONUtils_SortObjectCaseSensitive)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=en#line-82) · [LMX adapter: document.lm2:63790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63790)

- [`document\json\DeleteItemFromObjectCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L64293)

  **Call shape [`cJSON_DeleteItemFromObjectCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L64293):**

  ```lm2
  document\json\cjson\DeleteItemFromObjectCaseSensitive(input_object input_string)
  ```

  **C implementation:** [cJSON.c:2313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2313)

  Source: [cJSON.h:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-245) · [LMX adapter: document.lm2:64281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64281)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_0f9e66223f1bfa29).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON.h:245 (cjson: cJSON_DeleteItemFromObjectCaseSensitive)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-245) · [LMX adapter: document.lm2:64281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64281)

- [`document\json\DetachItemFromObjectCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L64277)

  **Call shape [`cJSON_DetachItemFromObjectCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L64277):**

  ```lm2
  document\json\cjson\DetachItemFromObjectCaseSensitive(input_object input_string)
  ```

  **C implementation:** [cJSON.c:2301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2301)

  Source: [cJSON.h:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-243) · [LMX adapter: document.lm2:64264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64264)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_a7e695f9f8d08be0).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON.h:243 (cjson: cJSON_DetachItemFromObjectCaseSensitive)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-243) · [LMX adapter: document.lm2:64264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64264)

- [`document\json\ReplaceItemInObjectCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L64356)

  **Call shape [`cJSON_ReplaceItemInObjectCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L64356):**

  ```lm2
  document\json\cjson\ReplaceItemInObjectCaseSensitive(input_object input_string input_newitem)
  ```

  **C implementation:** [cJSON.c:2440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2440)

  Source: [cJSON.h:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-252) · [LMX adapter: document.lm2:64340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64340)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_91544beecd21763f).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON.h:252 (cjson: cJSON_ReplaceItemInObjectCaseSensitive)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-252) · [LMX adapter: document.lm2:64340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64340)

- [`document\json\object_clear`](../../docs/core_catalog/bindings/document.lm2#L65816)

  **Call shape [`json_object_clear`](../../docs/core_catalog/bindings/document.lm2#L65816):**

  ```lm2
  document\json\jansson\object_clear(input_object)
  ```

  **C implementation:** [value.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-181)

  Source: [jansson.h:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-200) · [LMX adapter: document.lm2:65811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65811)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_200ba5602528a847).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:200 (jansson: json_object_clear)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-200) · [LMX adapter: document.lm2:65811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65811)

- [`document\json\object_del`](../../docs/core_catalog/bindings/document.lm2#L65269)

  **Call shape [`json_object_del`](../../docs/core_catalog/bindings/document.lm2#L65269):**

  ```lm2
  document\json\jansson\object_del(input_object input_key)
  ```

  **C implementation:** [value.c:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-164)

  Source: [jansson.h:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-198) · [LMX adapter: document.lm2:65262](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65262)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_4da1123788a4be94).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:198 (jansson: json_object_del)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-198) · [LMX adapter: document.lm2:65262](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65262)

- [`document\json\object_deln`](../../docs/core_catalog/bindings/document.lm2#L65346)

  **Call shape [`json_object_deln`](../../docs/core_catalog/bindings/document.lm2#L65346):**

  ```lm2
  document\json\jansson\object_deln(input_object input_key input_key_len)
  ```

  **C implementation:** [value.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-171)

  Source: [jansson.h:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-199) · [LMX adapter: document.lm2:65337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65337)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_d9b3ba101d370768).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:199 (jansson: json_object_deln)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-199) · [LMX adapter: document.lm2:65337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65337)

- [`document\json\object_seed`](../../docs/core_catalog/bindings/document.lm2#L65854)

  getters, setters, manipulation

  **Call shape [`json_object_seed`](../../docs/core_catalog/bindings/document.lm2#L65854):**

  ```lm2
  document\json\jansson\object_seed(input_seed)
  ```

  <a id="worked-capi_907532dff4e6022c"></a>
  **LMX example · `json_object_seed`**

  Count calls to `object_seed` while processing the next item.

  ```lm2
  if: hasItem
      document\json\jansson\object_seed(seed)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  <details>
  <summary>Details from the library documentation</summary>

  Fall back to a thread-unsafe version

  </details>

  **C implementation — source variants:** [hashtable_seed.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fhashtable_seed.c&lang=en#line-199) · [hashtable_seed.c:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fhashtable_seed.c&lang=en#line-220) · [hashtable_seed.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fhashtable_seed.c&lang=en#line-247) · [hashtable_seed.c:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fhashtable_seed.c&lang=en#line-267)

  Source: [hashtable_seed.c:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fhashtable_seed.c&lang=en#line-266) · [jansson.h:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-185) · [LMX adapter: document.lm2:65849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65849)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_907532dff4e6022c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:187 (jansson: json_object_seed)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-187) · [LMX adapter: document.lm2:65849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65849)

<a id="purpose-arrays"></a>
## Arrays and elements

An array stores ordered values. An index selects an element and size counts elements; insertion, replacement, detachment and deletion differ in how node ownership is handled.

| Arguments | Meaning and use |
| --- | --- |
| `array`, `value`, `item`, `parent`, `newitem`, `child`, `replacement` | The JSON value/container acted on by the method. Add/replace takes a new node, get accesses an existing one and detach removes it from its container. |
| `index`, `which`, `count`, `ind` | An object key with its length, or an array index/count. Iter retains the current field-iteration position. |
| `numbers`, `strings` | A scalar, source text or value array used to create JSON. In NCJ, sort denotes the JSON node kind. |

- [`document\json\cJSONUtils_AddPatchToArray`](../../docs/core_catalog/bindings/document.lm2#L64080)

  Utility for generating patch array entries.

  **Call shape [`cJSONUtils_AddPatchToArray`](../../docs/core_catalog/bindings/document.lm2#L64080):**

  ```lm2
  document\json\cjson\cJSONUtils_AddPatchToArray(input_array input_operation input_path input_value)
  ```

  **C implementation:** [cJSON_Utils.c:1136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.c&lang=en#line-1136)

  Source: [cJSON_Utils.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=en#line-41) · [LMX adapter: document.lm2:64069](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64069) · [cJSON_Utils.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=en#line-42) · [LMX adapter: document.lm2:64069](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64069)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_a07c7d30624aa936).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON_Utils.h:42 (cjson: cJSONUtils_AddPatchToArray)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=en#line-42) · [LMX adapter: document.lm2:64069](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64069)

- [`document\json\AddItemReferenceToArray`](../../docs/core_catalog/bindings/document.lm2#L64554)

  Append reference to item to the specified array/object. Use this when you want to add an existing cJSON to a new cJSON, but don't want to corrupt your existing cJSON.

  **Call shape [`cJSON_AddItemReferenceToArray`](../../docs/core_catalog/bindings/document.lm2#L64554):**

  ```lm2
  document\json\cjson\AddItemReferenceToArray(input_array input_item)
  ```

  **C implementation:** [cJSON.c:2115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2115)

  Source: [cJSON.h:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-234) · [LMX adapter: document.lm2:64545](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64545) · [cJSON.h:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-235) · [LMX adapter: document.lm2:64545](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64545)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_b4e1b120b313bb47).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON.h:235 (cjson: cJSON_AddItemReferenceToArray)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-235) · [LMX adapter: document.lm2:64545](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64545)

- [`document\json\AddItemToArray`](../../docs/core_catalog/bindings/document.lm2#L64561)

  Append item to the specified array/object.

  **Upstream usage excerpt:**

  ```c

  /* Our matrix: */
  root = cJSON_CreateArray();
  for (i = 0; i < 3; i++)
  {
      cJSON_AddItemToArray(root, cJSON_CreateIntArray(numbers[i], 3));
  }

  /* cJSON_ReplaceItemInArray(root, 1, cJSON_CreateString("Replacement")); */

  if (print_preallocated(root) != 0) {
      cJSON_Delete(root);
      exit(EXIT_FAILURE);
  ```

  Example license — MIT.

  **Call shape [`cJSON_AddItemToArray`](../../docs/core_catalog/bindings/document.lm2#L64561):**

  ```lm2
  document\json\cjson\AddItemToArray(input_array input_item)
  ```

  **C implementation:** [cJSON.c:2046](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2046)

  Source: [cJSON.h:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-227) · [LMX adapter: document.lm2:64545](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64545) · [cJSON.h:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-228) · [LMX adapter: document.lm2:64545](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64545)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_ef79228db58cf768).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON.h:228 (cjson: cJSON_AddItemToArray)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-228) · [LMX adapter: document.lm2:64545](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64545)

- [`document\json\CreateArray`](../../docs/core_catalog/bindings/document.lm2#L64510)

  **Upstream usage excerpt:**

  ```c
      exit(EXIT_FAILURE);
  }
  cJSON_Delete(root);

  /* Our matrix: */
  root = cJSON_CreateArray();
  for (i = 0; i < 3; i++)
  {
      cJSON_AddItemToArray(root, cJSON_CreateIntArray(numbers[i], 3));
  }

  /* cJSON_ReplaceItemInArray(root, 1, cJSON_CreateString("Replacement")); */

  ```

  Example license — MIT.

  **Call shape [`cJSON_CreateArray`](../../docs/core_catalog/bindings/document.lm2#L64510):**

  ```lm2
  document\json\cjson\CreateArray()
  ```

  **C implementation:** [cJSON.c:2583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2583)

  Source: [cJSON.h:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-209) · [LMX adapter: document.lm2:64505](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64505) · [test.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fcjson%2Ftest.c&lang=en#line-194)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_ddc3525e2fb4c934).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON.h:209 (cjson: cJSON_CreateArray)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-209) · [LMX adapter: document.lm2:64505](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64505)

- [`document\json\CreateArrayReference`](../../docs/core_catalog/bindings/document.lm2#L64612)

  **Call shape [`cJSON_CreateArrayReference`](../../docs/core_catalog/bindings/document.lm2#L64612):**

  ```lm2
  document\json\cjson\CreateArrayReference(input_child)
  ```

  **C implementation:** [cJSON.c:2556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2556)

  Source: [cJSON.h:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-218) · [LMX adapter: document.lm2:64607](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64607)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_12d7a6c318ff6b47).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON.h:218 (cjson: cJSON_CreateArrayReference)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-218) · [LMX adapter: document.lm2:64607](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64607)

- [`document\json\CreateDoubleArray`](../../docs/core_catalog/bindings/document.lm2#L64201)

  **Call shape [`cJSON_CreateDoubleArray`](../../docs/core_catalog/bindings/document.lm2#L64201):**

  ```lm2
  document\json\cjson\CreateDoubleArray(input_numbers input_count)
  ```

  **C implementation:** [cJSON.c:2686](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2686)

  Source: [cJSON.h:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-224) · [LMX adapter: document.lm2:64194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64194)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_6de62591e40aaef6).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON.h:224 (cjson: cJSON_CreateDoubleArray)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-224) · [LMX adapter: document.lm2:64194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64194)

- [`document\json\CreateFloatArray`](../../docs/core_catalog/bindings/document.lm2#L64213)

  **Call shape [`cJSON_CreateFloatArray`](../../docs/core_catalog/bindings/document.lm2#L64213):**

  ```lm2
  document\json\cjson\CreateFloatArray(input_numbers input_count)
  ```

  **C implementation:** [cJSON.c:2646](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2646)

  Source: [cJSON.h:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-223) · [LMX adapter: document.lm2:64206](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64206)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_73a73a8a11767810).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON.h:223 (cjson: cJSON_CreateFloatArray)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-223) · [LMX adapter: document.lm2:64206](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64206)

- [`document\json\CreateIntArray`](../../docs/core_catalog/bindings/document.lm2#L64227)

  These utilities create an Array of count items. The parameter count cannot be greater than the number of elements in the number array, otherwise array access will be out of bounds.

  **Upstream usage excerpt:**

  ```c

  /* Our matrix: */
  root = cJSON_CreateArray();
  for (i = 0; i < 3; i++)
  {
      cJSON_AddItemToArray(root, cJSON_CreateIntArray(numbers[i], 3));
  }

  /* cJSON_ReplaceItemInArray(root, 1, cJSON_CreateString("Replacement")); */

  if (print_preallocated(root) != 0) {
      cJSON_Delete(root);
      exit(EXIT_FAILURE);
  ```

  Example license — MIT.

  **Call shape [`cJSON_CreateIntArray`](../../docs/core_catalog/bindings/document.lm2#L64227):**

  ```lm2
  document\json\cjson\CreateIntArray(input_numbers input_count)
  ```

  **C implementation:** [cJSON.c:2606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2606)

  Source: [cJSON.h:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-220) · [LMX adapter: document.lm2:64218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64218) · [cJSON.h:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-222) · [LMX adapter: document.lm2:64218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64218)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_d868d9881e6c8bea).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON.h:222 (cjson: cJSON_CreateIntArray)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-222) · [LMX adapter: document.lm2:64218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64218)

- [`document\json\CreateStringArray`](../../docs/core_catalog/bindings/document.lm2#L64159)

  **Upstream usage excerpt:**

  ```c
      exit(EXIT_FAILURE);
  }
  cJSON_Delete(root);

  /* Our "days of the week" array: */
  root = cJSON_CreateStringArray(strings, 7);

  if (print_preallocated(root) != 0) {
      cJSON_Delete(root);
      exit(EXIT_FAILURE);
  }
  cJSON_Delete(root);

  ```

  Example license — MIT.

  **Call shape [`cJSON_CreateStringArray`](../../docs/core_catalog/bindings/document.lm2#L64159):**

  ```lm2
  document\json\cjson\CreateStringArray(input_strings input_count)
  ```

  **C implementation:** [cJSON.c:2726](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2726)

  Source: [cJSON.h:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-225) · [LMX adapter: document.lm2:64152](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64152) · [test.c:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fcjson%2Ftest.c&lang=en#line-185)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_6a4825ad69241e2d).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON.h:225 (cjson: cJSON_CreateStringArray)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-225) · [LMX adapter: document.lm2:64152](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64152)

- [`document\json\DeleteItemFromArray`](../../docs/core_catalog/bindings/document.lm2#L64391)

  **Call shape [`cJSON_DeleteItemFromArray`](../../docs/core_catalog/bindings/document.lm2#L64391):**

  ```lm2
  document\json\cjson\DeleteItemFromArray(input_array input_which)
  ```

  **C implementation:** [cJSON.c:2289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2289)

  Source: [cJSON.h:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-241) · [LMX adapter: document.lm2:64385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64385)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_5516e9f341108c34).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON.h:241 (cjson: cJSON_DeleteItemFromArray)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-241) · [LMX adapter: document.lm2:64385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64385)

- [`document\json\DetachItemFromArray`](../../docs/core_catalog/bindings/document.lm2#L64381)

  **Call shape [`cJSON_DetachItemFromArray`](../../docs/core_catalog/bindings/document.lm2#L64381):**

  ```lm2
  document\json\cjson\DetachItemFromArray(input_array input_which)
  ```

  **C implementation:** [cJSON.c:2279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2279)

  Source: [cJSON.h:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-240) · [LMX adapter: document.lm2:64374](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64374)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_96fd59068a047c58).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON.h:240 (cjson: cJSON_DetachItemFromArray)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-240) · [LMX adapter: document.lm2:64374](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64374)

- [`document\json\DetachItemViaPointer`](../../docs/core_catalog/bindings/document.lm2#L64240)

  Remove/Detach items from Arrays/Objects.

  **Call shape [`cJSON_DetachItemViaPointer`](../../docs/core_catalog/bindings/document.lm2#L64240):**

  ```lm2
  document\json\cjson\DetachItemViaPointer(input_parent input_item)
  ```

  **C implementation:** [cJSON.c:2243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2243)

  Source: [cJSON.h:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-238) · [LMX adapter: document.lm2:64232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64232) · [cJSON.h:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-239) · [LMX adapter: document.lm2:64232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64232)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_c0efa9342246610d).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON.h:239 (cjson: cJSON_DetachItemViaPointer)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-239) · [LMX adapter: document.lm2:64232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64232)

- [`document\json\GetArrayItem`](../../docs/core_catalog/bindings/document.lm2#L64469)

  Retrieve item number "index" from array "array". Returns NULL if unsuccessful.

  **Call shape [`cJSON_GetArrayItem`](../../docs/core_catalog/bindings/document.lm2#L64469):**

  ```lm2
  document\json\cjson\GetArrayItem(input_array input_index)
  ```

  **C implementation:** [cJSON.c:1926](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-1926)

  Source: [cJSON.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-175) · [LMX adapter: document.lm2:64461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64461) · [cJSON.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-176) · [LMX adapter: document.lm2:64461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64461)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_7ab11c51415909db).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON.h:176 (cjson: cJSON_GetArrayItem)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-176) · [LMX adapter: document.lm2:64461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64461)

  <a id="scenario-data_json_array_total"></a>
  **Read a numeric JSON array**

  Find the price array in a JSON document and visit its elements. Read the array size instead of assuming how many items the document contains.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/document.lm2"

  JsonArrayTotal:
      return: int
      run:
          []char: pricesJson := "{\"prices\":[12,18,7]}\0"
          []char: pricesKey := "prices\0"
          @document\json\cjson\cJSON: root := document\json\Parse(@pricesJson[0])
          Standard\assert(root != 0)
          @document\json\cjson\cJSON: prices := document\json\GetObjectItemCaseSensitive(root, @pricesKey[0])
          Standard\assert(document\json\IsArray(prices))
          int: count := document\json\GetArraySize(prices)
          double: total := 0
          int: i := 0
          while: i < count
              total := total + document\json\GetNumberValue(document\json\GetArrayItem(prices, i))
              i := i + 1
          Standard\assert(count = 3 && total = 37)
          document\json\Delete(root)
          Standard\assert(count = 3 && total = 37)
          Standard\puts("prices: 3, total: 37")
          return: 0
  ```

  The values 12, 18 and 7 sum to 37. Deleting the root also releases its array and elements; the program prints prices: 3, total: 37.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_json_array_total.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_json_array_total.lm3&lang=en&ref=main#line-1)

- [`document\json\GetArraySize`](../../docs/core_catalog/bindings/document.lm2#L64603)

  Returns the number of items in an array (or object).

  **Call shape [`cJSON_GetArraySize`](../../docs/core_catalog/bindings/document.lm2#L64603):**

  ```lm2
  document\json\cjson\GetArraySize(input_array)
  ```

  **C implementation:** [cJSON.c:1884](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-1884)

  Source: [cJSON.h:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-173) · [LMX adapter: document.lm2:64597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64597) · [cJSON.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-174) · [LMX adapter: document.lm2:64597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64597)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_7996a557560719f4).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON.h:174 (cjson: cJSON_GetArraySize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-174) · [LMX adapter: document.lm2:64597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64597)

- [`document\json\InsertItemInArray`](../../docs/core_catalog/bindings/document.lm2#L64406)

  Update array items.

  **Call shape [`cJSON_InsertItemInArray`](../../docs/core_catalog/bindings/document.lm2#L64406):**

  ```lm2
  document\json\cjson\InsertItemInArray(input_array input_which input_newitem)
  ```

  **C implementation:** [cJSON.c:2319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2319)

  Source: [cJSON.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-247) · [LMX adapter: document.lm2:64396](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64396) · [cJSON.h:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-248) · [LMX adapter: document.lm2:64396](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64396)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_0f91941d3da3dfc9).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON.h:248 (cjson: cJSON_InsertItemInArray)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-248) · [LMX adapter: document.lm2:64396](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64396)

- [`document\json\IsArray`](../../docs/core_catalog/bindings/document.lm2#L63810)

  **Call shape [`cJSON_IsArray`](../../docs/core_catalog/bindings/document.lm2#L63810):**

  ```lm2
  document\json\cjson\IsArray(input_item)
  ```

  **C implementation:** [cJSON.c:3027](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-3027)

  Source: [cJSON.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-196) · [LMX adapter: document.lm2:63805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63805)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_40f72071b318024b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON.h:196 (cjson: cJSON_IsArray)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-196) · [LMX adapter: document.lm2:63805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63805)

- [`document\json\ReplaceItemInArray`](../../docs/core_catalog/bindings/document.lm2#L64413)

  **Call shape [`cJSON_ReplaceItemInArray`](../../docs/core_catalog/bindings/document.lm2#L64413):**

  ```lm2
  document\json\cjson\ReplaceItemInArray(input_array input_which input_newitem)
  ```

  **C implementation:** [cJSON.c:2402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2402)

  Source: [cJSON.h:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-250) · [LMX adapter: document.lm2:64396](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64396)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_e8fcbd1498ab55f2).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON.h:250 (cjson: cJSON_ReplaceItemInArray)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-250) · [LMX adapter: document.lm2:64396](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64396)

- [`document\json\ReplaceItemViaPointer`](../../docs/core_catalog/bindings/document.lm2#L63947)

  **Call shape [`cJSON_ReplaceItemViaPointer`](../../docs/core_catalog/bindings/document.lm2#L63947):**

  ```lm2
  document\json\cjson\ReplaceItemViaPointer(input_parent input_item input_replacement)
  ```

  **C implementation:** [cJSON.c:2353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2353)

  Source: [cJSON.h:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-249) · [LMX adapter: document.lm2:63938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63938)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_e6ef052750e8a8e5).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON.h:249 (cjson: cJSON_ReplaceItemViaPointer)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-249) · [LMX adapter: document.lm2:63938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63938)

- [`document\json\array`](../../docs/core_catalog/bindings/document.lm2#L65553)

  array **

  **Call shape [`json_array`](../../docs/core_catalog/bindings/document.lm2#L65553):**

  ```lm2
  document\json\jansson\array()
  ```

  **C implementation:** [value.c:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-433)

  Source: [value.c:431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-431) · [jansson.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-96) · [LMX adapter: document.lm2:65547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65547)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_93fa6a62ecd0e15c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:96 (jansson: json_array)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-96) · [LMX adapter: document.lm2:65547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65547)

- [`document\json\array_append`](../../docs/core_catalog/bindings/document.lm2#L65731)

  **Call shape [`json_array_append`](../../docs/core_catalog/bindings/document.lm2#L65731):**

  ```lm2
  document\json\jansson\array_append(input_array input_value)
  ```

  **Implementation in header:** [jansson.h:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-303) · [LMX adapter: document.lm2:65724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65724)

  Source: [jansson.h:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-303) · [LMX adapter: document.lm2:65724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65724)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_869cd83e6124370b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:303 (jansson: json_array_append)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-303) · [LMX adapter: document.lm2:65724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65724)

- [`document\json\array_append_new`](../../docs/core_catalog/bindings/document.lm2#L65737)

  **Call shape [`json_array_append_new`](../../docs/core_catalog/bindings/document.lm2#L65737):**

  ```lm2
  document\json\jansson\array_append_new(input_array input_value)
  ```

  **C implementation:** [value.c:533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-533)

  Source: [jansson.h:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-293) · [LMX adapter: document.lm2:65724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65724)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_dcde2798940ca59e).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:293 (jansson: json_array_append_new)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-293) · [LMX adapter: document.lm2:65724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65724)

- [`document\json\array_clear`](../../docs/core_catalog/bindings/document.lm2#L65720)

  **Call shape [`json_array_clear`](../../docs/core_catalog/bindings/document.lm2#L65720):**

  ```lm2
  document\json\jansson\array_clear(input_array)
  ```

  **C implementation:** [value.c:607](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-607)

  Source: [jansson.h:296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-296) · [LMX adapter: document.lm2:65715](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65715)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_aaee72289201d4b0).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:296 (jansson: json_array_clear)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-296) · [LMX adapter: document.lm2:65715](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65715)

- [`document\json\array_extend`](../../docs/core_catalog/bindings/document.lm2#L65711)

  **Call shape [`json_array_extend`](../../docs/core_catalog/bindings/document.lm2#L65711):**

  ```lm2
  document\json\jansson\array_extend(input_array input_other)
  ```

  **C implementation:** [value.c:622](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-622)

  Source: [jansson.h:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-297) · [LMX adapter: document.lm2:65704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65704)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_3929a38ea37369b5).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:297 (jansson: json_array_extend)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-297) · [LMX adapter: document.lm2:65704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65704)

- [`document\json\array_get`](../../docs/core_catalog/bindings/document.lm2#L65204)

  **Call shape [`json_array_get`](../../docs/core_catalog/bindings/document.lm2#L65204):**

  ```lm2
  document\json\jansson\array_get(input_array input_index)
  ```

  **C implementation:** [value.c:468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-468)

  Source: [jansson.h:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-290) · [LMX adapter: document.lm2:65197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65197)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_0fdd7fd9f7c002e2).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:290 (jansson: json_array_get)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-290) · [LMX adapter: document.lm2:65197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65197)

- [`document\json\array_insert`](../../docs/core_catalog/bindings/document.lm2#L65507)

  **Call shape [`json_array_insert`](../../docs/core_catalog/bindings/document.lm2#L65507):**

  ```lm2
  document\json\jansson\array_insert(input_array input_ind input_value)
  ```

  **Implementation in header:** [jansson.h:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-307) · [LMX adapter: document.lm2:65498](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65498)

  Source: [jansson.h:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-307) · [LMX adapter: document.lm2:65498](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65498)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_e746b9dd76031947).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:307 (jansson: json_array_insert)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-307) · [LMX adapter: document.lm2:65498](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65498)

- [`document\json\array_insert_new`](../../docs/core_catalog/bindings/document.lm2#L65527)

  **Call shape [`json_array_insert_new`](../../docs/core_catalog/bindings/document.lm2#L65527):**

  ```lm2
  document\json\jansson\array_insert_new(input_array input_index input_value)
  ```

  **C implementation:** [value.c:556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-556)

  Source: [jansson.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-294) · [LMX adapter: document.lm2:65518](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65518)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_91fadc09aa8bb619).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:294 (jansson: json_array_insert_new)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-294) · [LMX adapter: document.lm2:65518](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65518)

- [`document\json\array_remove`](../../docs/core_catalog/bindings/document.lm2#L65493)

  **Call shape [`json_array_remove`](../../docs/core_catalog/bindings/document.lm2#L65493):**

  ```lm2
  document\json\jansson\array_remove(input_array input_index)
  ```

  **C implementation:** [value.c:586](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-586)

  Source: [jansson.h:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-295) · [LMX adapter: document.lm2:65486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65486)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_d40ab37dd578ba11).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:295 (jansson: json_array_remove)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-295) · [LMX adapter: document.lm2:65486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65486)

- [`document\json\array_set`](../../docs/core_catalog/bindings/document.lm2#L65514)

  **Call shape [`json_array_set`](../../docs/core_catalog/bindings/document.lm2#L65514):**

  ```lm2
  document\json\jansson\array_set(input_array input_ind input_value)
  ```

  **Implementation in header:** [jansson.h:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-299) · [LMX adapter: document.lm2:65498](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65498)

  Source: [jansson.h:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-299) · [LMX adapter: document.lm2:65498](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65498)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_eb6cf46792a72f6e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:299 (jansson: json_array_set)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-299) · [LMX adapter: document.lm2:65498](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65498)

- [`document\json\array_set_new`](../../docs/core_catalog/bindings/document.lm2#L65534)

  **Call shape [`json_array_set_new`](../../docs/core_catalog/bindings/document.lm2#L65534):**

  ```lm2
  document\json\jansson\array_set_new(input_array input_index input_value)
  ```

  **C implementation:** [value.c:480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-480)

  Source: [jansson.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-292) · [LMX adapter: document.lm2:65518](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65518)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_013046d98d4bfcf6).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:292 (jansson: json_array_set_new)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-292) · [LMX adapter: document.lm2:65518](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65518)

- [`document\json\array_size`](../../docs/core_catalog/bindings/document.lm2#L65623)

  **Call shape [`json_array_size`](../../docs/core_catalog/bindings/document.lm2#L65623):**

  ```lm2
  document\json\jansson\array_size(input_array)
  ```

  <a id="worked-capi_304891d655ed20f0"></a>
  **LMX example · `json_array_size`**

  Compare the result of `array_size` with a threshold of 16, including the boundary.

  ```lm2
  size_t: measured := document\json\jansson\array_size(array)
  int: atLeast16 := measured >= 16
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  **C implementation:** [value.c:461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-461)

  Source: [jansson.h:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-289) · [LMX adapter: document.lm2:65618](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65618)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_304891d655ed20f0).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:289 (jansson: json_array_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-289) · [LMX adapter: document.lm2:65618](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65618)

<a id="example-capi_7996a557560719f4"></a>
### LMX example · `cJSON_GetArraySize`

Parse JSON `[1,2,3]` and verify that the result is an array. Find the zero-based index of its last item.

```lm2
LastItemIndex:
    const: @document\json\cjson\cJSON: items
    return: int
    run:
        int: length := document\json\cjson\GetArraySize(items)
        return: length - 1
```

The array has three items, giving last index 2. An empty array gives −1.

[`cJSON_GetArraySize`](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_7996a557560719f4) · [Reference inputs](../../docs/core_catalog/bindings/systems_cjson.help.lm2#L52) · [Call check](../../docs/core_catalog/bindings/systems_cjson.help.lm2#L65)

**Practical examples**

- [Read a numeric JSON array](../../docs/core_catalog/bindings/help/systems_cjson.md#scenario-data_json_array_total)
- [Build JSON and read it back](../../docs/core_catalog/bindings/help/systems_cjson.md#scenario-data_json_build_roundtrip)
- [Apply JSON Patch operations](../../docs/core_catalog/bindings/help/systems_cjson.md#scenario-data_json_patch)

<a id="purpose-values"></a>
## Values and types

JSON distinguishes numbers, strings, booleans and null. Check the type before reading; string length describes its data rather than the quoted JSON representation.

| Arguments | Meaning and use |
| --- | --- |
| `value`, `item`, `object`, `json` | The JSON value/container acted on by the method. Add/replace takes a new node, get accesses an existing one and detach removes it from its container. |
| `string`, `key` | An object key with its length, or an array index/count. Iter retains the current field-iteration position. |
| `len`, `sort`, `integer`, `real`, `number`, `boolean`, `valuestring` | A scalar, source text or value array used to create JSON. In NCJ, sort denotes the JSON node kind. |

- [`document\json\NCJaddstring`](../../docs/core_catalog/bindings/document.lm2#L66214)

  Append an atomic value to an array or dict object.

  **Call shape [`NCJaddstring`](../../docs/core_catalog/bindings/document.lm2#L66214):**

  ```lm2
  document\json\netcdf\NCJaddstring(input_json input_sort input_s)
  ```

  **C implementation:** [ncjson.c:957](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncjson.c&lang=en#line-957)

  Source: [ncjson.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fncjson.h&lang=en#line-98) · [LMX adapter: document.lm2:66204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66204) · [ncjson.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fncjson.h&lang=en#line-99) · [LMX adapter: document.lm2:66204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66204)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_e35390824b54e6ef).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\json\NCJappendstring`](../../docs/core_catalog/bindings/document.lm2#L66228)

  Append string value to an array or dict object.

  **Call shape [`NCJappendstring`](../../docs/core_catalog/bindings/document.lm2#L66228):**

  ```lm2
  document\json\netcdf\NCJappendstring(input_object input_sort input_s)
  ```

  **C implementation:** [ncjson.c:1071](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncjson.c&lang=en#line-1071)

  Source: [ncjson.c:1069](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncjson.c&lang=en#line-1069) · [ncjson.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fncjson.h&lang=en#line-104) · [LMX adapter: document.lm2:66218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66218)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_7068552461a41a37).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\json\NCJinsertstring`](../../docs/core_catalog/bindings/document.lm2#L66155)

  Insert key-value pair into a dict object. key and value will be copied

  **Call shape [`NCJinsertstring`](../../docs/core_catalog/bindings/document.lm2#L66155):**

  ```lm2
  document\json\netcdf\NCJinsertstring(input_object input_key input_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Insert key-value pair into a dict object. key will be strdup'd

  </details>

  **C implementation:** [ncjson.c:1016](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncjson.c&lang=en#line-1016)

  Source: [ncjson.c:1014](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncjson.c&lang=en#line-1014) · [ncjson.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fncjson.h&lang=en#line-113) · [LMX adapter: document.lm2:66145](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66145)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_9e6b722a66fac293).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\json\NCJnewstring`](../../docs/core_catalog/bindings/document.lm2#L66110)

  Create new json object with given string content

  **Call shape [`NCJnewstring`](../../docs/core_catalog/bindings/document.lm2#L66110):**

  ```lm2
  document\json\netcdf\NCJnewstring(input_sort input_value input_jsonp)
  ```

  **C implementation:** [ncjson.c:599](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncjson.c&lang=en#line-599)

  Source: [ncjson.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fncjson.h&lang=en#line-83) · [LMX adapter: document.lm2:66100](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66100) · [ncjson.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fncjson.h&lang=en#line-84) · [LMX adapter: document.lm2:66100](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66100)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_4839f8bbb92435c6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\json\NCJnewstringn`](../../docs/core_catalog/bindings/document.lm2#L66140)

  Create new json object with given counted string content

  **Call shape [`NCJnewstringn`](../../docs/core_catalog/bindings/document.lm2#L66140):**

  ```lm2
  document\json\netcdf\NCJnewstringn(input_sort input_len input_value input_jsonp)
  ```

  **C implementation:** [ncjson.c:605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncjson.c&lang=en#line-605)

  Source: [ncjson.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fncjson.h&lang=en#line-86) · [LMX adapter: document.lm2:66128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66128) · [ncjson.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fncjson.h&lang=en#line-87) · [LMX adapter: document.lm2:66128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66128)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_7f3f63a2957bff6d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\json\CreateBool`](../../docs/core_catalog/bindings/document.lm2#L63754)

  **Call shape [`cJSON_CreateBool`](../../docs/core_catalog/bindings/document.lm2#L63754):**

  ```lm2
  document\json\cjson\CreateBool(input_boolean)
  ```

  **C implementation:** [cJSON.c:2479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2479)

  Source: [cJSON.h:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-204) · [LMX adapter: document.lm2:63749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63749)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_0ec1f23e77ce61c8).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON.h:204 (cjson: cJSON_CreateBool)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-204) · [LMX adapter: document.lm2:63749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63749)

- [`document\json\CreateFalse`](../../docs/core_catalog/bindings/document.lm2#L64515)

  **Call shape [`cJSON_CreateFalse`](../../docs/core_catalog/bindings/document.lm2#L64515):**

  ```lm2
  document\json\cjson\CreateFalse()
  ```

  **C implementation:** [cJSON.c:2468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2468)

  Source: [cJSON.h:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-203) · [LMX adapter: document.lm2:64505](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64505)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_8d882cbd2e36b344).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON.h:203 (cjson: cJSON_CreateFalse)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-203) · [LMX adapter: document.lm2:64505](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64505)

- [`document\json\CreateNull`](../../docs/core_catalog/bindings/document.lm2#L64521)

  These calls create a cJSON item of the appropriate type.

  **Call shape [`cJSON_CreateNull`](../../docs/core_catalog/bindings/document.lm2#L64521):**

  ```lm2
  document\json\cjson\CreateNull()
  ```

  **C implementation:** [cJSON.c:2446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2446)

  Source: [cJSON.h:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-200) · [LMX adapter: document.lm2:64505](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64505) · [cJSON.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-201) · [LMX adapter: document.lm2:64505](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64505)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_55eb6cb3082f6b16).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON.h:201 (cjson: cJSON_CreateNull)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-201) · [LMX adapter: document.lm2:64505](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64505)

- [`document\json\CreateNumber`](../../docs/core_catalog/bindings/document.lm2#L63933)

  **Call shape [`cJSON_CreateNumber`](../../docs/core_catalog/bindings/document.lm2#L63933):**

  ```lm2
  document\json\cjson\CreateNumber(input_num)
  ```

  **C implementation:** [cJSON.c:2490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2490)

  Source: [cJSON.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-205) · [LMX adapter: document.lm2:63928](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63928)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_72fec9bea70cfa89).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON.h:205 (cjson: cJSON_CreateNumber)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-205) · [LMX adapter: document.lm2:63928](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63928)

- [`document\json\CreateString`](../../docs/core_catalog/bindings/document.lm2#L63907)

  **Upstream usage excerpt:**

  ```c

  /* Here we construct some JSON standards, from the JSON site. */

  /* Our "Video" datatype: */
  root = cJSON_CreateObject();
  cJSON_AddItemToObject(root, "name", cJSON_CreateString("Jack (\"Bee\") Nimble"));
  cJSON_AddItemToObject(root, "format", fmt = cJSON_CreateObject());
  cJSON_AddStringToObject(fmt, "type", "rect");
  cJSON_AddNumberToObject(fmt, "width", 1920);
  cJSON_AddNumberToObject(fmt, "height", 1080);
  cJSON_AddFalseToObject (fmt, "interlace");
  cJSON_AddNumberToObject(fmt, "frame rate", 24);

  ```

  Example license — MIT.

  **Call shape [`cJSON_CreateString`](../../docs/core_catalog/bindings/document.lm2#L63907):**

  ```lm2
  document\json\cjson\CreateString(input_string)
  ```

  **C implementation:** [cJSON.c:2516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2516)

  Source: [cJSON.h:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-206) · [LMX adapter: document.lm2:63902](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63902) · [test.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fcjson%2Ftest.c&lang=en#line-169)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_0896bc4d15671f96).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON.h:206 (cjson: cJSON_CreateString)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-206) · [LMX adapter: document.lm2:63902](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63902)

- [`document\json\CreateStringReference`](../../docs/core_catalog/bindings/document.lm2#L63913)

  Create a string where valuestring references a string so it will not be freed by cJSON_Delete

  **Call shape [`cJSON_CreateStringReference`](../../docs/core_catalog/bindings/document.lm2#L63913):**

  ```lm2
  document\json\cjson\CreateStringReference(input_string)
  ```

  **C implementation:** [cJSON.c:2533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2533)

  Source: [cJSON.h:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-212) · [LMX adapter: document.lm2:63902](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63902) · [cJSON.h:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-214) · [LMX adapter: document.lm2:63902](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63902)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_572f2d4478e81705).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON.h:214 (cjson: cJSON_CreateStringReference)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-214) · [LMX adapter: document.lm2:63902](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63902)

- [`document\json\CreateTrue`](../../docs/core_catalog/bindings/document.lm2#L64531)

  **Call shape [`cJSON_CreateTrue`](../../docs/core_catalog/bindings/document.lm2#L64531):**

  ```lm2
  document\json\cjson\CreateTrue()
  ```

  **C implementation:** [cJSON.c:2457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2457)

  Source: [cJSON.h:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-202) · [LMX adapter: document.lm2:64505](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64505)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_c22f956b8c477581).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON.h:202 (cjson: cJSON_CreateTrue)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-202) · [LMX adapter: document.lm2:64505](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64505)

- [`document\json\GetNumberValue`](../../docs/core_catalog/bindings/document.lm2#L63865)

  **Call shape [`cJSON_GetNumberValue`](../../docs/core_catalog/bindings/document.lm2#L63865):**

  ```lm2
  document\json\cjson\GetNumberValue(input_item)
  ```

  <a id="worked-capi_298964f847a81abd"></a>
  **LMX example · `cJSON_GetNumberValue`**

  The number node item stores a unit price of 12.5. Find the cost of three items.

  ```lm2
  double: unitPrice := document\json\cjson\GetNumberValue(item)
  double: total := 3.0 * unitPrice
  ```

  The total is 37.5. Check the node type first because other types yield NaN.

  **C implementation:** [cJSON.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-109)

  Source: [cJSON.h:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-186) · [LMX adapter: document.lm2:63860](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63860)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_298964f847a81abd).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON.h:186 (cjson: cJSON_GetNumberValue)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-186) · [LMX adapter: document.lm2:63860](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63860)

- [`document\json\GetStringValue`](../../docs/core_catalog/bindings/document.lm2#L63875)

  Check item type and return its value

  **Call shape [`cJSON_GetStringValue`](../../docs/core_catalog/bindings/document.lm2#L63875):**

  ```lm2
  document\json\cjson\GetStringValue(input_item)
  ```

  **C implementation:** [cJSON.c:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-99)

  Source: [cJSON.h:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-184) · [LMX adapter: document.lm2:63869](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63869) · [cJSON.h:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-185) · [LMX adapter: document.lm2:63869](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63869)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_262fa54ff6113e0d).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON.h:185 (cjson: cJSON_GetStringValue)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-185) · [LMX adapter: document.lm2:63869](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63869)

- [`document\json\IsBool`](../../docs/core_catalog/bindings/document.lm2#L63815)

  **Call shape [`cJSON_IsBool`](../../docs/core_catalog/bindings/document.lm2#L63815):**

  ```lm2
  document\json\cjson\IsBool(input_item)
  ```

  **C implementation:** [cJSON.c:2988](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2988)

  Source: [cJSON.h:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-192) · [LMX adapter: document.lm2:63805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63805)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_6a0ddea37a20d74e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON.h:192 (cjson: cJSON_IsBool)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-192) · [LMX adapter: document.lm2:63805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63805)

- [`document\json\IsFalse`](../../docs/core_catalog/bindings/document.lm2#L63820)

  **Call shape [`cJSON_IsFalse`](../../docs/core_catalog/bindings/document.lm2#L63820):**

  ```lm2
  document\json\cjson\IsFalse(input_item)
  ```

  **C implementation:** [cJSON.c:2967](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2967)

  Source: [cJSON.h:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-190) · [LMX adapter: document.lm2:63805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63805)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_c571cb2e33aa3ded).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON.h:190 (cjson: cJSON_IsFalse)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-190) · [LMX adapter: document.lm2:63805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63805)

- [`document\json\IsInvalid`](../../docs/core_catalog/bindings/document.lm2#L63826)

  These functions check the type of an item

  **Call shape [`cJSON_IsInvalid`](../../docs/core_catalog/bindings/document.lm2#L63826):**

  ```lm2
  document\json\cjson\IsInvalid(input_item)
  ```

  **C implementation:** [cJSON.c:2957](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2957)

  Source: [cJSON.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-188) · [LMX adapter: document.lm2:63805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63805) · [cJSON.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-189) · [LMX adapter: document.lm2:63805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63805)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_f6edb7b8f71c3b58).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON.h:189 (cjson: cJSON_IsInvalid)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-189) · [LMX adapter: document.lm2:63805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63805)

- [`document\json\IsNull`](../../docs/core_catalog/bindings/document.lm2#L63831)

  **Call shape [`cJSON_IsNull`](../../docs/core_catalog/bindings/document.lm2#L63831):**

  ```lm2
  document\json\cjson\IsNull(input_item)
  ```

  **C implementation:** [cJSON.c:2997](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2997)

  Source: [cJSON.h:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-193) · [LMX adapter: document.lm2:63805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63805)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_947bbfc53ed53b1c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON.h:193 (cjson: cJSON_IsNull)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-193) · [LMX adapter: document.lm2:63805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63805)

- [`document\json\IsNumber`](../../docs/core_catalog/bindings/document.lm2#L63836)

  **Call shape [`cJSON_IsNumber`](../../docs/core_catalog/bindings/document.lm2#L63836):**

  ```lm2
  document\json\cjson\IsNumber(input_item)
  ```

  **C implementation:** [cJSON.c:3007](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-3007)

  Source: [cJSON.h:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-194) · [LMX adapter: document.lm2:63805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63805)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_b9de74b4c3d2ce70).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON.h:194 (cjson: cJSON_IsNumber)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-194) · [LMX adapter: document.lm2:63805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63805)

- [`document\json\IsRaw`](../../docs/core_catalog/bindings/document.lm2#L63846)

  **Call shape [`cJSON_IsRaw`](../../docs/core_catalog/bindings/document.lm2#L63846):**

  ```lm2
  document\json\cjson\IsRaw(input_item)
  ```

  **C implementation:** [cJSON.c:3047](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-3047)

  Source: [cJSON.h:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-198) · [LMX adapter: document.lm2:63805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63805)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_3c12740fda6d7661).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON.h:198 (cjson: cJSON_IsRaw)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-198) · [LMX adapter: document.lm2:63805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63805)

- [`document\json\IsString`](../../docs/core_catalog/bindings/document.lm2#L63851)

  **Call shape [`cJSON_IsString`](../../docs/core_catalog/bindings/document.lm2#L63851):**

  ```lm2
  document\json\cjson\IsString(input_item)
  ```

  **C implementation:** [cJSON.c:3017](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-3017)

  Source: [cJSON.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-195) · [LMX adapter: document.lm2:63805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63805)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_cfea6d78c22a84c5).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON.h:195 (cjson: cJSON_IsString)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-195) · [LMX adapter: document.lm2:63805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63805)

- [`document\json\IsTrue`](../../docs/core_catalog/bindings/document.lm2#L63856)

  **Call shape [`cJSON_IsTrue`](../../docs/core_catalog/bindings/document.lm2#L63856):**

  ```lm2
  document\json\cjson\IsTrue(input_item)
  ```

  **C implementation:** [cJSON.c:2977](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2977)

  Source: [cJSON.h:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-191) · [LMX adapter: document.lm2:63805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63805)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_451fad2f91a06a8f).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON.h:191 (cjson: cJSON_IsTrue)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-191) · [LMX adapter: document.lm2:63805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63805)

- [`document\json\SetNumberHelper`](../../docs/core_catalog/bindings/document.lm2#L64369)

  helper for the cJSON_SetNumberValue macro

  **Call shape [`cJSON_SetNumberHelper`](../../docs/core_catalog/bindings/document.lm2#L64369):**

  ```lm2
  document\json\cjson\SetNumberHelper(input_object input_number)
  ```

  **C implementation:** [cJSON.c:411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-411)

  Source: [cJSON.h:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-282) · [LMX adapter: document.lm2:64361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64361) · [cJSON.h:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-283) · [LMX adapter: document.lm2:64361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64361)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_64fd9ff7160b37f2).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON.h:283 (cjson: cJSON_SetNumberHelper)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-283) · [LMX adapter: document.lm2:64361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64361)

- [`document\json\SetValuestring`](../../docs/core_catalog/bindings/document.lm2#L64305)

  Change the valuestring of a cJSON_String object, only takes effect when type of object is cJSON_String

  **Call shape [`cJSON_SetValuestring`](../../docs/core_catalog/bindings/document.lm2#L64305):**

  ```lm2
  document\json\cjson\SetValuestring(input_object input_valuestring)
  ```

  **C implementation:** [cJSON.c:430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-430)

  Source: [cJSON.h:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-285) · [LMX adapter: document.lm2:64297](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64297) · [cJSON.h:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-286) · [LMX adapter: document.lm2:64297](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64297)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_e0fcbbfe16a474bd).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON.h:286 (cjson: cJSON_SetValuestring)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-286) · [LMX adapter: document.lm2:64297](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64297)

- [`document\json\false`](../../docs/core_catalog/bindings/document.lm2#L65558)

  **Call shape [`json_false`](../../docs/core_catalog/bindings/document.lm2#L65558):**

  ```lm2
  document\json\jansson\false()
  ```

  **C implementation:** [value.c:981](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-981)

  Source: [jansson.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-104) · [LMX adapter: document.lm2:65547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65547)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_e8a81c1c0eb2c33b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:104 (jansson: json_false)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-104) · [LMX adapter: document.lm2:65547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65547)

- [`document\json\integer`](../../docs/core_catalog/bindings/document.lm2#L64904)

  integer **

  **Call shape [`json_integer`](../../docs/core_catalog/bindings/document.lm2#L64904):**

  ```lm2
  document\json\jansson\integer(input_value)
  ```

  **C implementation:** [value.c:884](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-884)

  Source: [value.c:882](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-882) · [jansson.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-101) · [LMX adapter: document.lm2:64898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64898)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_a7cffc64e44397ab).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:101 (jansson: json_integer)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-101) · [LMX adapter: document.lm2:64898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64898)

- [`document\json\integer_set`](../../docs/core_catalog/bindings/document.lm2#L65430)

  **Call shape [`json_integer_set`](../../docs/core_catalog/bindings/document.lm2#L65430):**

  ```lm2
  document\json\jansson\integer_set(input_integer input_value)
  ```

  **C implementation:** [value.c:901](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-901)

  Source: [jansson.h:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-321) · [LMX adapter: document.lm2:65423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65423)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_3f0516e89a24bbe6).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:321 (jansson: json_integer_set)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-321) · [LMX adapter: document.lm2:65423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65423)

- [`document\json\integer_value`](../../docs/core_catalog/bindings/document.lm2#L65632)

  **Call shape [`json_integer_value`](../../docs/core_catalog/bindings/document.lm2#L65632):**

  ```lm2
  document\json\jansson\integer_value(input_integer)
  ```

  **C implementation:** [value.c:894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-894)

  Source: [jansson.h:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-313) · [LMX adapter: document.lm2:65627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65627)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_a25c15bc972eb10a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:313 (jansson: json_integer_value)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-313) · [LMX adapter: document.lm2:65627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65627)

- [`document\json\null`](../../docs/core_catalog/bindings/document.lm2#L65563)

  **Call shape [`json_null`](../../docs/core_catalog/bindings/document.lm2#L65563):**

  ```lm2
  document\json\jansson\null()
  ```

  **C implementation:** [value.c:986](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-986)

  Source: [jansson.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-106) · [LMX adapter: document.lm2:65547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65547)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_d45d771b27ee3a11).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:106 (jansson: json_null)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-106) · [LMX adapter: document.lm2:65547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65547)

- [`document\json\number_value`](../../docs/core_catalog/bindings/document.lm2#L65642)

  number **

  **Call shape [`json_number_value`](../../docs/core_catalog/bindings/document.lm2#L65642):**

  ```lm2
  document\json\jansson\number_value(input_json)
  ```

  **C implementation:** [value.c:965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-965)

  Source: [value.c:963](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-963) · [jansson.h:315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-315) · [LMX adapter: document.lm2:65636](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65636)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_d3554a9c0c990f82).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:315 (jansson: json_number_value)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-315) · [LMX adapter: document.lm2:65636](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65636)

- [`document\json\real`](../../docs/core_catalog/bindings/document.lm2#L64829)

  real **

  **Call shape [`json_real`](../../docs/core_catalog/bindings/document.lm2#L64829):**

  ```lm2
  document\json\jansson\real(input_value)
  ```

  **C implementation:** [value.c:922](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-922)

  Source: [value.c:920](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-920) · [jansson.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-102) · [LMX adapter: document.lm2:64823](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64823)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_e4e86c2173006d3f).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:102 (jansson: json_real)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-102) · [LMX adapter: document.lm2:64823](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64823)

- [`document\json\real_set`](../../docs/core_catalog/bindings/document.lm2#L65418)

  **Call shape [`json_real_set`](../../docs/core_catalog/bindings/document.lm2#L65418):**

  ```lm2
  document\json\jansson\real_set(input_real input_value)
  ```

  **C implementation:** [value.c:944](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-944)

  Source: [jansson.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-322) · [LMX adapter: document.lm2:65411](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65411)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_9c55e11a69a4709e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:322 (jansson: json_real_set)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-322) · [LMX adapter: document.lm2:65411](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65411)

- [`document\json\real_value`](../../docs/core_catalog/bindings/document.lm2#L65660)

  **Call shape [`json_real_value`](../../docs/core_catalog/bindings/document.lm2#L65660):**

  ```lm2
  document\json\jansson\real_value(input_real)
  ```

  **C implementation:** [value.c:937](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-937)

  Source: [jansson.h:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-314) · [LMX adapter: document.lm2:65655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65655)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_ddeb70d6e46238df).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:314 (jansson: json_real_value)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-314) · [LMX adapter: document.lm2:65655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65655)

- [`document\json\string`](../../docs/core_catalog/bindings/document.lm2#L64813)

  **Call shape [`json_string`](../../docs/core_catalog/bindings/document.lm2#L64813):**

  ```lm2
  document\json\jansson\string(input_value)
  ```

  **C implementation:** [value.c:751](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-751)

  Source: [jansson.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-97) · [LMX adapter: document.lm2:64808](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64808)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_a7e78d2668b00673).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:97 (jansson: json_string)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-97) · [LMX adapter: document.lm2:64808](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64808)

- [`document\json\string_length`](../../docs/core_catalog/bindings/document.lm2#L65678)

  **Call shape [`json_string_length`](../../docs/core_catalog/bindings/document.lm2#L65678):**

  ```lm2
  document\json\jansson\string_length(input_string)
  ```

  **C implementation:** [value.c:772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-772)

  Source: [jansson.h:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-312) · [LMX adapter: document.lm2:65673](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65673)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_096d9072c0f40e04).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:312 (jansson: json_string_length)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-312) · [LMX adapter: document.lm2:65673](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65673)

- [`document\json\string_nocheck`](../../docs/core_catalog/bindings/document.lm2#L64818)

  **Call shape [`json_string_nocheck`](../../docs/core_catalog/bindings/document.lm2#L64818):**

  ```lm2
  document\json\jansson\string_nocheck(input_value)
  ```

  **C implementation:** [value.c:735](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-735)

  Source: [jansson.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-99) · [LMX adapter: document.lm2:64808](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64808)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_8731e3f85109456f).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:99 (jansson: json_string_nocheck)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-99) · [LMX adapter: document.lm2:64808](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64808)

- [`document\json\string_set`](../../docs/core_catalog/bindings/document.lm2#L65291)

  **Call shape [`json_string_set`](../../docs/core_catalog/bindings/document.lm2#L65291):**

  ```lm2
  document\json\jansson\string_set(input_string input_value)
  ```

  **C implementation:** [value.c:805](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-805)

  Source: [jansson.h:317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-317) · [LMX adapter: document.lm2:65284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65284)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_674aba17385188a5).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:317 (jansson: json_string_set)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-317) · [LMX adapter: document.lm2:65284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65284)

- [`document\json\string_set_nocheck`](../../docs/core_catalog/bindings/document.lm2#L65297)

  **Call shape [`json_string_set_nocheck`](../../docs/core_catalog/bindings/document.lm2#L65297):**

  ```lm2
  document\json\jansson\string_set_nocheck(input_string input_value)
  ```

  **C implementation:** [value.c:779](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-779)

  Source: [jansson.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-319) · [LMX adapter: document.lm2:65284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65284)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_e93ebcd9c60f22c9).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:319 (jansson: json_string_set_nocheck)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-319) · [LMX adapter: document.lm2:65284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65284)

- [`document\json\string_setn`](../../docs/core_catalog/bindings/document.lm2#L65359)

  **Call shape [`json_string_setn`](../../docs/core_catalog/bindings/document.lm2#L65359):**

  ```lm2
  document\json\jansson\string_setn(input_string input_value input_len)
  ```

  **C implementation:** [value.c:812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-812)

  Source: [jansson.h:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-318) · [LMX adapter: document.lm2:65350](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65350)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_dfce0d50b6d9b57d).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:318 (jansson: json_string_setn)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-318) · [LMX adapter: document.lm2:65350](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65350)

- [`document\json\string_setn_nocheck`](../../docs/core_catalog/bindings/document.lm2#L65366)

  **Call shape [`json_string_setn_nocheck`](../../docs/core_catalog/bindings/document.lm2#L65366):**

  ```lm2
  document\json\jansson\string_setn_nocheck(input_string input_value input_len)
  ```

  **C implementation:** [value.c:786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-786)

  Source: [jansson.h:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-320) · [LMX adapter: document.lm2:65350](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65350)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_8d5ae43ddf530b53).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:320 (jansson: json_string_setn_nocheck)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-320) · [LMX adapter: document.lm2:65350](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65350)

- [`document\json\string_value`](../../docs/core_catalog/bindings/document.lm2#L65669)

  **Call shape [`json_string_value`](../../docs/core_catalog/bindings/document.lm2#L65669):**

  ```lm2
  document\json\jansson\string_value(input_string)
  ```

  **C implementation:** [value.c:765](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-765)

  Source: [jansson.h:311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-311) · [LMX adapter: document.lm2:65664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65664)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_109b988686584608).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:311 (jansson: json_string_value)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-311) · [LMX adapter: document.lm2:65664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65664)

- [`document\json\stringn`](../../docs/core_catalog/bindings/document.lm2#L64956)

  **Call shape [`json_stringn`](../../docs/core_catalog/bindings/document.lm2#L64956):**

  ```lm2
  document\json\jansson\stringn(input_value input_len)
  ```

  **C implementation:** [value.c:758](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-758)

  Source: [jansson.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-98) · [LMX adapter: document.lm2:64949](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64949)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_a64763c3bd53caa7).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:98 (jansson: json_stringn)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-98) · [LMX adapter: document.lm2:64949](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64949)

- [`document\json\stringn_nocheck`](../../docs/core_catalog/bindings/document.lm2#L64962)

  **Call shape [`json_stringn_nocheck`](../../docs/core_catalog/bindings/document.lm2#L64962):**

  ```lm2
  document\json\jansson\stringn_nocheck(input_value input_len)
  ```

  **C implementation:** [value.c:742](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-742)

  Source: [jansson.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-100) · [LMX adapter: document.lm2:64949](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64949)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_0a007480efc1010f).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:100 (jansson: json_stringn_nocheck)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-100) · [LMX adapter: document.lm2:64949](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64949)

- [`document\json\true`](../../docs/core_catalog/bindings/document.lm2#L65575)

  simple values **

  **Call shape [`json_true`](../../docs/core_catalog/bindings/document.lm2#L65575):**

  ```lm2
  document\json\jansson\true()
  ```

  **C implementation:** [value.c:976](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-976)

  Source: [value.c:974](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-974) · [jansson.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-103) · [LMX adapter: document.lm2:65547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65547)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_6226aa7f87b4e3c0).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:103 (jansson: json_true)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-103) · [LMX adapter: document.lm2:65547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65547)

<a id="purpose-serialization"></a>
## JSON serialization and writing

Serialization converts a tree to JSON text. The result can be a new buffer, output written into supplied storage or a sequence of output-callback calls.

| Arguments | Meaning and use |
| --- | --- |
| `json`, `item`, `object`, `value` | The JSON value/container acted on by the method. Add/replace takes a new node, get accesses an existing one and detach removes it from its container. |
| `key` | An object key with its length, or an array index/count. Iter retains the current field-iteration position. |
| `flags`, `fmt`, `buffer`, `output`, `length`, `prebuffer`, `format`, `callback` | Parse/output mode, diagnostic error and a text buffer or callback. A Jansson callback receives user data; output/textp receives allocated text where specified. |

- [`document\json\NCJdump`](../../docs/core_catalog/bindings/document.lm2#L66331)

  dump NCjson* object to output file

  **Call shape [`NCJdump`](../../docs/core_catalog/bindings/document.lm2#L66331):**

  ```lm2
  document\json\netcdf\NCJdump(input_json input_flags input_arg3)
  ```

  **C implementation:** [ncjson.c:1301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncjson.c&lang=en#line-1301)

  Source: [ncjson.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fncjson.h&lang=en#line-130) · [LMX adapter: document.lm2:66320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66320) · [ncjson.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fncjson.h&lang=en#line-131) · [LMX adapter: document.lm2:66320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66320)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_73f88ac109857adb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\json\NCJoverwrite`](../../docs/core_catalog/bindings/document.lm2#L66199)

  Overwrite key-value pair in a dict object. Act like NCJinsert if key not found

  **Call shape [`NCJoverwrite`](../../docs/core_catalog/bindings/document.lm2#L66199):**

  ```lm2
  document\json\netcdf\NCJoverwrite(input_object input_key input_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Overwrite key-value pair in a dict object.
  If key does not exist, then act like NCJinsert().

  </details>

  **C implementation:** [ncjson.c:1108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncjson.c&lang=en#line-1108)

  Source: [ncjson.c:1104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncjson.c&lang=en#line-1104) · [ncjson.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fncjson.h&lang=en#line-116) · [LMX adapter: document.lm2:66189](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66189)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_e847800ca78f9c91).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\json\Print`](../../docs/core_catalog/bindings/document.lm2#L64628)

  Render a cJSON entity to text for transfer/storage.

  **Upstream usage excerpt:**

  ```c
  char *buf_fail = NULL;
  size_t len = 0;
  size_t len_fail = 0;

  /* formatted print */
  out = cJSON_Print(root);

  /* create buffer to succeed */
  /* the extra 5 bytes are because of inaccuracies when reserving memory */
  len = strlen(out) + 5;
  buf = (char*)malloc(len);
  if (buf == NULL)
  {
  ```

  Example license — MIT.

  **Call shape [`cJSON_Print`](../../docs/core_catalog/bindings/document.lm2#L64628):**

  ```lm2
  document\json\cjson\Print(input_item)
  ```

  <a id="worked-capi_daa1ad85f1c3d335"></a>
  **LMX example · `cJSON_Print`**

  Save the address returned by `Print` and check it before accessing the data.

  ```lm2
  @char: address := document\json\cjson\Print(item)
  int: hasAddress := address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  **C implementation:** [cJSON.c:1302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-1302)

  Source: [cJSON.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-161) · [LMX adapter: document.lm2:64622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64622) · [cJSON.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-162) · [LMX adapter: document.lm2:64622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64622)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_daa1ad85f1c3d335).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON.h:162 (cjson: cJSON_Print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-162) · [LMX adapter: document.lm2:64622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64622)

- [`document\json\PrintBuffered`](../../docs/core_catalog/bindings/document.lm2#L64485)

  Render a cJSON entity to text using a buffered strategy. prebuffer is a guess at the final size. guessing well reduces reallocation. fmt=0 gives unformatted, =1 gives formatted

  **Call shape [`cJSON_PrintBuffered`](../../docs/core_catalog/bindings/document.lm2#L64485):**

  ```lm2
  document\json\cjson\PrintBuffered(input_item input_prebuffer input_fmt)
  ```

  **C implementation:** [cJSON.c:1312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-1312)

  Source: [cJSON.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-165) · [LMX adapter: document.lm2:64474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64474) · [cJSON.h:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-166) · [LMX adapter: document.lm2:64474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64474)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_637eec934817bced).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON.h:166 (cjson: cJSON_PrintBuffered)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-166) · [LMX adapter: document.lm2:64474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64474)

- [`document\json\PrintPreallocated`](../../docs/core_catalog/bindings/document.lm2#L64431)

  NOTE: cJSON is not always 100% accurate in estimating how much memory it will use, so to be safe allocate 5 bytes more than you actually need

  **Upstream usage excerpt:**

  ```c
      printf("Failed to allocate memory.\n");
      exit(1);
  }

  /* Print to buffer */
  if (!cJSON_PrintPreallocated(root, buf, (int)len, 1)) {
      printf("cJSON_PrintPreallocated failed!\n");
      if (strcmp(out, buf) != 0) {
          printf("cJSON_PrintPreallocated not the same as cJSON_Print!\n");
          printf("cJSON_Print result:\n%s\n", out);
          printf("cJSON_PrintPreallocated result:\n%s\n", buf);
      }
      free(out);
  ```

  Example license — MIT.

  **Call shape [`cJSON_PrintPreallocated`](../../docs/core_catalog/bindings/document.lm2#L64431):**

  ```lm2
  document\json\cjson\PrintPreallocated(input_item input_buffer input_length input_format)
  ```

  **C implementation:** [cJSON.c:1343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-1343)

  Source: [cJSON.h:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-168) · [LMX adapter: document.lm2:64418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64418) · [cJSON.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-169) · [LMX adapter: document.lm2:64418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64418)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_f95daf60173b78e0).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON.h:169 (cjson: cJSON_PrintPreallocated)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-169) · [LMX adapter: document.lm2:64418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64418)

- [`document\json\PrintUnformatted`](../../docs/core_catalog/bindings/document.lm2#L64634)

  Render a cJSON entity to text for transfer/storage without any formatting.

  **Call shape [`cJSON_PrintUnformatted`](../../docs/core_catalog/bindings/document.lm2#L64634):**

  ```lm2
  document\json\cjson\PrintUnformatted(input_item)
  ```

  **C implementation:** [cJSON.c:1307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-1307)

  Source: [cJSON.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-163) · [LMX adapter: document.lm2:64622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64622) · [cJSON.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-164) · [LMX adapter: document.lm2:64622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64622)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_7a063f6659c8e1d6).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON.h:164 (cjson: cJSON_PrintUnformatted)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-164) · [LMX adapter: document.lm2:64622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64622)

  <a id="scenario-data_json_build_roundtrip"></a>
  **Build JSON and read it back**

  Create an object from individual fields and serialize it. The library escapes quotes inside the name; parse the resulting string and compare the new tree with the original.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/document.lm2"

  JsonBuildRoundtrip:
      return: int
      run:
          []char: nameKey := "name\0"
          []char: personName := "Ada \"L.\"\0"
          []char: tasksKey := "tasks\0"
          @document\json\cjson\cJSON: root := document\json\CreateObject()
          Standard\assert(root != 0)
          Standard\assert(document\json\AddStringToObject(root, @nameKey[0], @personName[0]) != 0)
          Standard\assert(document\json\AddNumberToObject(root, @tasksKey[0], 3) != 0)
          @char: encoded := document\json\PrintUnformatted(root)
          Standard\assert(encoded != 0)
          Standard\assert(Standard\strcmp(encoded, "{\"name\":\"Ada \\\"L.\\\"\",\"tasks\":3}") = 0)
          @document\json\cjson\cJSON: restored := document\json\Parse(encoded)
          Standard\assert(restored != 0 && document\json\Compare(root, restored, 1))
          Standard\puts(encoded)
          document\json\Delete(restored)
          document\json\free(encoded)
          document\json\Delete(root)
          return: 0
  ```

  The two trees are equal. The serialized string and the trees are independently owned, so release all three after printing the result.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_json_build_roundtrip.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_json_build_roundtrip.lm3&lang=en&ref=main#line-1)

- [`document\json\dump_callback`](../../docs/core_catalog/bindings/document.lm2#L65162)

  **Call shape [`json_dump_callback`](../../docs/core_catalog/bindings/document.lm2#L65162):**

  ```lm2
  document\json\jansson\dump_callback(input_json input_callback input_data input_flags)
  ```

  **C implementation:** [dump.c:483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fdump.c&lang=en#line-483)

  Source: [jansson.h:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-399) · [LMX adapter: document.lm2:65150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65150)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_af4b923613ae09d9).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:399 (jansson: json_dump_callback)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-399) · [LMX adapter: document.lm2:65150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65150)

- [`document\json\dump_file`](../../docs/core_catalog/bindings/document.lm2#L65118)

  **Call shape [`json_dump_file`](../../docs/core_catalog/bindings/document.lm2#L65118):**

  ```lm2
  document\json\jansson\dump_file(input_json input_path input_flags)
  ```

  **C implementation:** [dump.c:468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fdump.c&lang=en#line-468)

  Source: [jansson.h:398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-398) · [LMX adapter: document.lm2:65109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65109)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_ef98f85adcfbd30b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:398 (jansson: json_dump_file)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-398) · [LMX adapter: document.lm2:65109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65109)

- [`document\json\dumpb`](../../docs/core_catalog/bindings/document.lm2#L65192)

  **Call shape [`json_dumpb`](../../docs/core_catalog/bindings/document.lm2#L65192):**

  ```lm2
  document\json\jansson\dumpb(input_json input_buffer input_size input_flags)
  ```

  **C implementation:** [dump.c:451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fdump.c&lang=en#line-451)

  Source: [jansson.h:395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-395) · [LMX adapter: document.lm2:65181](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65181)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_1a40d491e65c96a6).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:395 (jansson: json_dumpb)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-395) · [LMX adapter: document.lm2:65181](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65181)

- [`document\json\dumpf`](../../docs/core_catalog/bindings/document.lm2#L65176)

  **Call shape [`json_dumpf`](../../docs/core_catalog/bindings/document.lm2#L65176):**

  ```lm2
  document\json\jansson\dumpf(input_json input_output input_flags)
  ```

  **C implementation:** [dump.c:460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fdump.c&lang=en#line-460)

  Source: [jansson.h:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-396) · [LMX adapter: document.lm2:65167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65167)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_1fde950fe44ebfe5).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:396 (jansson: json_dumpf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-396) · [LMX adapter: document.lm2:65167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65167)

- [`document\json\dumpfd`](../../docs/core_catalog/bindings/document.lm2#L65145)

  **Call shape [`json_dumpfd`](../../docs/core_catalog/bindings/document.lm2#L65145):**

  ```lm2
  document\json\jansson\dumpfd(input_json input_output input_flags)
  ```

  **C implementation:** [dump.c:464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fdump.c&lang=en#line-464)

  Source: [jansson.h:397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-397) · [LMX adapter: document.lm2:65136](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65136)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_6edc1ef179b468ac).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:397 (jansson: json_dumpfd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-397) · [LMX adapter: document.lm2:65136](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65136)

- [`document\json\dumps`](../../docs/core_catalog/bindings/document.lm2#L65215)

  **Call shape [`json_dumps`](../../docs/core_catalog/bindings/document.lm2#L65215):**

  ```lm2
  document\json\jansson\dumps(input_json input_flags)
  ```

  **C implementation:** [dump.c:428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fdump.c&lang=en#line-428)

  Source: [jansson.h:394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-394) · [LMX adapter: document.lm2:65208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65208)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_b9156ccd2ddf1730).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:394 (jansson: json_dumps)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-394) · [LMX adapter: document.lm2:65208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65208)

- [`document\json\sprintf`](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_f40f7612785b2f6b)

  sprintf

  **Call form `json_sprintf`:** variadic arguments require a finite typed specialization

  **C implementation:** [value.c:871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-871)

  Source: [jansson.h:340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-340) · [LMX description: acoustic_jansson.lmx:156](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_jansson.lmx&lang=en#line-156) · [jansson.h:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-342) · [LMX description: acoustic_jansson.lmx:156](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_jansson.lmx&lang=en#line-156)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_f40f7612785b2f6b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:342 (jansson: json_sprintf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-342) · [LMX description: acoustic_jansson.lmx:156](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_jansson.lmx&lang=en#line-156)

- [`document\json\vsprintf`](../../docs/core_catalog/bindings/document.lm2#L65020)

  **Call shape [`json_vsprintf`](../../docs/core_catalog/bindings/document.lm2#L65020):**

  ```lm2
  document\json\jansson\vsprintf(input_fmt input_ap)
  ```

  **C implementation:** [value.c:839](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-839)

  Source: [jansson.h:344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-344) · [LMX adapter: document.lm2:65013](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65013)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_7f75ac2d2c3ad6b4).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:344 (jansson: json_vsprintf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-344) · [LMX adapter: document.lm2:65013](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65013)

- [`document\json\NCJunparse`](../../docs/core_catalog/bindings/document.lm2#L66348)

  Unparser to convert NCjson object to text in buffer

  **Call shape [`NCJunparse`](../../docs/core_catalog/bindings/document.lm2#L66348):**

  ```lm2
  document\json\netcdf\NCJunparse(input_json input_flags input_textp)
  ```

  **C implementation:** [ncjson.c:1143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncjson.c&lang=en#line-1143)

  Source: [ncjson.c:1140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncjson.c&lang=en#line-1140) · [ncjson.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fncjson.h&lang=en#line-122) · [LMX adapter: document.lm2:66336](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66336)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_63f397ee83c8f1ab).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

<a id="purpose-resources"></a>
## Contexts, memory and comparison

Copying, comparison and cleanup operate on objects of the selected library. Allocator settings determine memory provenance; NCJ, cJSON and Jansson retain their own ownership rules.

### netCDF JSON helper values

| Arguments | Meaning and use |
| --- | --- |
| `object`, `json`, `value` | The JSON value/container acted on by the method. Add/replace takes a new node, get accesses an existing one and detach removes it from its container. |
| `key`, `n` | An object key with its length, or an array index/count. Iter retains the current field-iteration position. |
| `object`, `key`, `json`, `value`, `dict`, `clonep`, `valuep`, `outsort` | An NCJ value, dictionary key and locations for a node/copy/kind. Copying returns an independent representation through clonep. |

- [`document\json\NCJappend`](../../docs/core_catalog/bindings/document.lm2#L66397)

  Append value to an array or dict object.

  **Call shape [`NCJappend`](../../docs/core_catalog/bindings/document.lm2#L66397):**

  ```lm2
  document\json\netcdf\NCJappend(input_object input_value)
  ```

  **C implementation:** [ncjson.c:1054](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncjson.c&lang=en#line-1054)

  Source: [ncjson.c:1052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncjson.c&lang=en#line-1052) · [ncjson.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fncjson.h&lang=en#line-101) · [LMX adapter: document.lm2:66389](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66389)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_661e470e6a3e732d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\json\NCJappendint`](../../docs/core_catalog/bindings/document.lm2#L66241)

  Append int value to an array or dict object.

  **Call shape [`NCJappendint`](../../docs/core_catalog/bindings/document.lm2#L66241):**

  ```lm2
  document\json\netcdf\NCJappendint(input_object input_n)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Append int value into an array/dict object.

  </details>

  **C implementation:** [ncjson.c:1090](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncjson.c&lang=en#line-1090)

  Source: [ncjson.c:1088](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncjson.c&lang=en#line-1088) · [ncjson.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fncjson.h&lang=en#line-107) · [LMX adapter: document.lm2:66233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66233)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_da1d17e1f998d296).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\json\NCJclone`](../../docs/core_catalog/bindings/document.lm2#L66300)

  Deep clone a json object

  **Call shape [`NCJclone`](../../docs/core_catalog/bindings/document.lm2#L66300):**

  ```lm2
  document\json\netcdf\NCJclone(input_json input_clonep)
  ```

  **C implementation:** [ncjson.c:882](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncjson.c&lang=en#line-882)

  Source: [ncjson.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fncjson.h&lang=en#line-125) · [LMX adapter: document.lm2:66291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66291) · [ncjson.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fncjson.h&lang=en#line-126) · [LMX adapter: document.lm2:66291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66291)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_cbd23dda9812a0d9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\json\NCJcvt`](../../docs/core_catalog/bindings/document.lm2#L66286)

  Convert one json sort to value of another type; don't use union so we can know when to reclaim sval

  **Call shape [`NCJcvt`](../../docs/core_catalog/bindings/document.lm2#L66286):**

  ```lm2
  document\json\netcdf\NCJcvt(input_value input_outsort input_output)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Convert a JSON value to an equivalent value of a specified sort

  </details>

  **C implementation:** [ncjson.c:731](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncjson.c&lang=en#line-731)

  Source: [ncjson.c:729](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncjson.c&lang=en#line-729) · [ncjson.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fncjson.h&lang=en#line-95) · [LMX adapter: document.lm2:66274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66274)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_9c5f6c395dde1360).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\json\NCJdictget`](../../docs/core_catalog/bindings/document.lm2#L66269)

  Get dict key value by name

  **Call shape [`NCJdictget`](../../docs/core_catalog/bindings/document.lm2#L66269):**

  ```lm2
  document\json\netcdf\NCJdictget(input_dict input_key input_valuep)
  ```

  **C implementation:** [ncjson.c:626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncjson.c&lang=en#line-626)

  Source: [ncjson.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fncjson.h&lang=en#line-89) · [LMX adapter: document.lm2:66259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66259) · [ncjson.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fncjson.h&lang=en#line-90) · [LMX adapter: document.lm2:66259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66259)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_4c6c927347fc31d1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\json\NCJdictlookup`](../../docs/core_catalog/bindings/document.lm2#L66254)

  Functional version of NCJdictget

  **Call shape [`NCJdictlookup`](../../docs/core_catalog/bindings/document.lm2#L66254):**

  ```lm2
  document\json\netcdf\NCJdictlookup(input_dict input_key)
  ```

  **C implementation:** [ncjson.c:649](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncjson.c&lang=en#line-649)

  Source: [ncjson.c:647](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncjson.c&lang=en#line-647) · [ncjson.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fncjson.h&lang=en#line-92) · [LMX adapter: document.lm2:66246](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66246)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_fa8736fb2695f30a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\json\NCJdictsort`](../../docs/core_catalog/bindings/document.lm2#L66375)

  Sort a dictionary by key

  **Call shape [`NCJdictsort`](../../docs/core_catalog/bindings/document.lm2#L66375):**

  ```lm2
  document\json\netcdf\NCJdictsort(input_jdict)
  ```

  **C implementation:** [ncjson.c:1318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncjson.c&lang=en#line-1318)

  Source: [ncjson.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fncjson.h&lang=en#line-136) · [LMX adapter: document.lm2:66370](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66370) · [ncjson.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fncjson.h&lang=en#line-137) · [LMX adapter: document.lm2:66370](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66370)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_454e151352c9664b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\json\NCJinsert`](../../docs/core_catalog/bindings/document.lm2#L66185)

  Insert (string)key-(NCjson*)value pair into a dict object. key will be copied; jvalue will not

  **Call shape [`NCJinsert`](../../docs/core_catalog/bindings/document.lm2#L66185):**

  ```lm2
  document\json\netcdf\NCJinsert(input_object input_key input_jvalue)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Insert key-value pair into a dict object. key will be strdup'd, jvalue will be used without copying.
  If key already exists, then it's value is overwritten

  </details>

  **C implementation:** [ncjson.c:977](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncjson.c&lang=en#line-977)

  Source: [ncjson.c:973](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncjson.c&lang=en#line-973) · [ncjson.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fncjson.h&lang=en#line-110) · [LMX adapter: document.lm2:66175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66175)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_c3fae8addd96309b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\json\NCJinsertint`](../../docs/core_catalog/bindings/document.lm2#L66170)

  Insert key-value pair into a dict object. key and value will be copied

  **Call shape [`NCJinsertint`](../../docs/core_catalog/bindings/document.lm2#L66170):**

  ```lm2
  document\json\netcdf\NCJinsertint(input_object input_key input_n)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Insert key-value pair into a dict object. key will be strdup'd

  </details>

  **C implementation:** [ncjson.c:1033](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncjson.c&lang=en#line-1033)

  Source: [ncjson.c:1031](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncjson.c&lang=en#line-1031) · [ncjson.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fncjson.h&lang=en#line-119) · [LMX adapter: document.lm2:66160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66160)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_423059d24ca92e9a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\json\NCJnew`](../../docs/core_catalog/bindings/document.lm2#L66123)

  Create a new JSON node of a given sort

  **Call shape [`NCJnew`](../../docs/core_catalog/bindings/document.lm2#L66123):**

  ```lm2
  document\json\netcdf\NCJnew(input_sort input_objectp)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Build Functions

  </details>

  **C implementation:** [ncjson.c:569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncjson.c&lang=en#line-569)

  Source: [ncjson.c:566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncjson.c&lang=en#line-566) · [ncjson.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fncjson.h&lang=en#line-80) · [LMX adapter: document.lm2:66115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66115)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_226285a09c93e559).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\json\NCJreclaim`](../../docs/core_catalog/bindings/document.lm2#L66385)

  Reclaim a JSON tree

  **Call shape [`NCJreclaim`](../../docs/core_catalog/bindings/document.lm2#L66385):**

  ```lm2
  document\json\netcdf\NCJreclaim(input_json)
  ```

  <a id="worked-capi_09723d711859db97"></a>
  **LMX example · `NCJreclaim`**

  Count calls to `NCJreclaim` while processing the next item.

  ```lm2
  if: hasItem
      document\json\netcdf\NCJreclaim(json)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  **C implementation:** [ncjson.c:526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncjson.c&lang=en#line-526)

  Source: [ncjson.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fncjson.h&lang=en#line-77) · [LMX adapter: document.lm2:66379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66379) · [ncjson.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fncjson.h&lang=en#line-78) · [LMX adapter: document.lm2:66379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66379)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_09723d711859db97).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\json\NCJtotext`](../../docs/core_catalog/bindings/document.lm2#L66315)

  convert NCjson* object to output string

  **Call shape [`NCJtotext`](../../docs/core_catalog/bindings/document.lm2#L66315):**

  ```lm2
  document\json\netcdf\NCJtotext(input_json input_flags)
  ```

  **C implementation:** [ncjson.c:1287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncjson.c&lang=en#line-1287)

  Source: [ncjson.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fncjson.h&lang=en#line-133) · [LMX adapter: document.lm2:66305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66305) · [ncjson.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fncjson.h&lang=en#line-134) · [LMX adapter: document.lm2:66305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66305)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_efe9d103c1218070).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

### Comparison, copying and JSON Patch

| Arguments | Meaning and use |
| --- | --- |
| `object`, `value`, `target`, `item` | The JSON value/container acted on by the method. Add/replace takes a new node, get accesses an existing one and detach removes it from its container. |
| `from`, `to`, `patches`, `patch`, `a`, `b`, `value1`, `value2` | Source/destination documents, a JSON Patch or two values to compare. Recurse selects deep copying; case_sensitive controls cJSON key comparison. |

- [`document\json\cJSONUtils_ApplyPatches`](../../docs/core_catalog/bindings/document.lm2#L63960)

  Returns 0 for success.

  **Call shape [`cJSONUtils_ApplyPatches`](../../docs/core_catalog/bindings/document.lm2#L63960):**

  ```lm2
  document\json\cjson\cJSONUtils_ApplyPatches(input_object input_patches)
  ```

  **C implementation:** [cJSON_Utils.c:1038](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.c&lang=en#line-1038)

  Source: [cJSON_Utils.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=en#line-43) · [LMX adapter: document.lm2:63952](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63952) · [cJSON_Utils.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=en#line-44) · [LMX adapter: document.lm2:63952](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63952)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_6f3e6a0190bcb582).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON_Utils.h:44 (cjson: cJSONUtils_ApplyPatches)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=en#line-44) · [LMX adapter: document.lm2:63952](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63952)

- [`document\json\cJSONUtils_ApplyPatchesCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L63966)

  **Call shape [`cJSONUtils_ApplyPatchesCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L63966):**

  ```lm2
  document\json\cjson\cJSONUtils_ApplyPatchesCaseSensitive(input_object input_patches)
  ```

  **C implementation:** [cJSON_Utils.c:1067](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.c&lang=en#line-1067)

  Source: [cJSON_Utils.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=en#line-45) · [LMX adapter: document.lm2:63952](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63952)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_0d65ca09e311aefb).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON_Utils.h:45 (cjson: cJSONUtils_ApplyPatchesCaseSensitive)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=en#line-45) · [LMX adapter: document.lm2:63952](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63952)

  <a id="scenario-data_json_patch"></a>
  **Apply JSON Patch operations**

  JSON Patch represents edits as an array of operations. Replace a task priority and append another tag without rebuilding the entire document.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/document.lm2"

  JsonPatch:
      return: int
      run:
          []char: taskJson := "{\"priority\":1,\"tags\":[\"todo\"]}\0"
          []char: changesJson := "[{\"op\":\"replace\",\"path\":\"/priority\",\"value\":3},{\"op\":\"add\",\"path\":\"/tags/-\",\"value\":\"review\"}]\0"
          []char: priorityKey := "priority\0"
          []char: tagsKey := "tags\0"
          @document\json\cjson\cJSON: root := document\json\Parse(@taskJson[0])
          @document\json\cjson\cJSON: patch := document\json\Parse(@changesJson[0])
          Standard\assert(root != 0 && patch != 0)
          Standard\assert(document\json\cJSONUtils_ApplyPatchesCaseSensitive(root, patch) = 0)
          Standard\assert(document\json\GetNumberValue(document\json\GetObjectItemCaseSensitive(root, @priorityKey[0])) = 3)
          Standard\assert(document\json\GetArraySize(document\json\GetObjectItemCaseSensitive(root, @tagsKey[0])) = 2)
          @char: encoded := document\json\PrintUnformatted(root)
          Standard\assert(encoded != 0)
          Standard\puts(encoded)
          document\json\free(encoded)
          document\json\Delete(patch)
          document\json\Delete(root)
          return: 0
  ```

  The priority becomes 3 and the tag array contains two elements. Print the updated document and release both it and the patch array.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_json_patch.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_json_patch.lm3&lang=en&ref=main#line-1)

- [`document\json\cJSONUtils_GenerateMergePatch`](../../docs/core_catalog/bindings/document.lm2#L63767)

  NOTE: This modifies objects in 'from' and 'to' by sorting the elements by their key

  **Call shape [`cJSONUtils_GenerateMergePatch`](../../docs/core_catalog/bindings/document.lm2#L63767):**

  ```lm2
  document\json\cjson\cJSONUtils_GenerateMergePatch(input_from input_to)
  ```

  **C implementation:** [cJSON_Utils.c:1473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.c&lang=en#line-1473)

  Source: [cJSON_Utils.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=en#line-73) · [LMX adapter: document.lm2:63759](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63759) · [cJSON_Utils.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=en#line-74) · [LMX adapter: document.lm2:63759](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63759)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_fb19933555533426).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON_Utils.h:74 (cjson: cJSONUtils_GenerateMergePatch)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=en#line-74) · [LMX adapter: document.lm2:63759](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63759)

- [`document\json\cJSONUtils_GenerateMergePatchCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L63773)

  **Call shape [`cJSONUtils_GenerateMergePatchCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L63773):**

  ```lm2
  document\json\cjson\cJSONUtils_GenerateMergePatchCaseSensitive(input_from input_to)
  ```

  **C implementation:** [cJSON_Utils.c:1478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.c&lang=en#line-1478)

  Source: [cJSON_Utils.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=en#line-75) · [LMX adapter: document.lm2:63759](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63759)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_fdea25977f4a30bd).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON_Utils.h:75 (cjson: cJSONUtils_GenerateMergePatchCaseSensitive)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=en#line-75) · [LMX adapter: document.lm2:63759](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63759)

- [`document\json\cJSONUtils_GeneratePatches`](../../docs/core_catalog/bindings/document.lm2#L63780)

  NOTE: This modifies objects in 'from' and 'to' by sorting the elements by their key

  **Call shape [`cJSONUtils_GeneratePatches`](../../docs/core_catalog/bindings/document.lm2#L63780):**

  ```lm2
  document\json\cjson\cJSONUtils_GeneratePatches(input_from input_to)
  ```

  <a id="worked-capi_da0dc2df211ea13d"></a>
  **LMX example · `cJSONUtils_GeneratePatches`**

  Save the address returned by `cJSONUtils_GeneratePatches` and check it before accessing the data.

  ```lm2
  @document\json\cjson\cJSON: address := document\json\cjson\cJSONUtils_GeneratePatches(from to)
  int: hasAddress := address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  **C implementation:** [cJSON_Utils.c:1281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.c&lang=en#line-1281)

  Source: [cJSON_Utils.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=en#line-38) · [LMX adapter: document.lm2:63759](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63759) · [cJSON_Utils.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=en#line-39) · [LMX adapter: document.lm2:63759](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63759)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_da0dc2df211ea13d).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON_Utils.h:39 (cjson: cJSONUtils_GeneratePatches)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=en#line-39) · [LMX adapter: document.lm2:63759](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63759)

- [`document\json\cJSONUtils_GeneratePatchesCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L63786)

  **Call shape [`cJSONUtils_GeneratePatchesCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L63786):**

  ```lm2
  document\json\cjson\cJSONUtils_GeneratePatchesCaseSensitive(input_from input_to)
  ```

  **C implementation:** [cJSON_Utils.c:1296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.c&lang=en#line-1296)

  Source: [cJSON_Utils.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=en#line-40) · [LMX adapter: document.lm2:63759](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63759)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_c1342475a3494547).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON_Utils.h:40 (cjson: cJSONUtils_GeneratePatchesCaseSensitive)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=en#line-40) · [LMX adapter: document.lm2:63759](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63759)

- [`document\json\cJSONUtils_MergePatch`](../../docs/core_catalog/bindings/document.lm2#L64253)

  target will be modified by patch. return value is new ptr for target.

  **Call shape [`cJSONUtils_MergePatch`](../../docs/core_catalog/bindings/document.lm2#L64253):**

  ```lm2
  document\json\cjson\cJSONUtils_MergePatch(input_target input_patch)
  ```

  **C implementation:** [cJSON_Utils.c:1381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.c&lang=en#line-1381)

  Source: [cJSON_Utils.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=en#line-69) · [LMX adapter: document.lm2:64245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64245) · [cJSON_Utils.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=en#line-70) · [LMX adapter: document.lm2:64245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64245)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_3027d21dc7dec654).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON_Utils.h:70 (cjson: cJSONUtils_MergePatch)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=en#line-70) · [LMX adapter: document.lm2:64245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64245)

- [`document\json\cJSONUtils_MergePatchCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L64259)

  **Call shape [`cJSONUtils_MergePatchCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L64259):**

  ```lm2
  document\json\cjson\cJSONUtils_MergePatchCaseSensitive(input_target input_patch)
  ```

  **C implementation:** [cJSON_Utils.c:1386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.c&lang=en#line-1386)

  Source: [cJSON_Utils.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=en#line-71) · [LMX adapter: document.lm2:64245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64245)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_5e58eb7d4eeafcb5).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON_Utils.h:71 (cjson: cJSONUtils_MergePatchCaseSensitive)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=en#line-71) · [LMX adapter: document.lm2:64245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64245)

- [`document\json\Compare`](../../docs/core_catalog/bindings/document.lm2#L64110)

  Recursively compare two cJSON items for equality. If either a or b is NULL or invalid, they will be considered unequal. case_sensitive determines if object keys are treated case sensitive (1) or case insensitive (0)

  **Call shape [`cJSON_Compare`](../../docs/core_catalog/bindings/document.lm2#L64110):**

  ```lm2
  document\json\cjson\Compare(input_a input_b input_case_sensitive)
  ```

  **C implementation:** [cJSON.c:3057](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-3057)

  Source: [cJSON.h:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-259) · [LMX adapter: document.lm2:64099](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64099) · [cJSON.h:261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-261) · [LMX adapter: document.lm2:64099](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64099)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_8f265bd96daedb57).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON.h:261 (cjson: cJSON_Compare)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-261) · [LMX adapter: document.lm2:64099](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64099)

- [`document\json\Duplicate`](../../docs/core_catalog/bindings/document.lm2#L64444)

  Duplicate a cJSON item

  **Call shape [`cJSON_Duplicate`](../../docs/core_catalog/bindings/document.lm2#L64444):**

  ```lm2
  document\json\cjson\Duplicate(input_item input_recurse)
  ```

  **C implementation:** [cJSON.c:2769](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2769)

  Source: [cJSON.h:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-254) · [LMX adapter: document.lm2:64436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64436) · [cJSON.h:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-255) · [LMX adapter: document.lm2:64436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64436)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_bc19b8166d03b36f).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON.h:255 (cjson: cJSON_Duplicate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-255) · [LMX adapter: document.lm2:64436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64436)

- [`document\json\copy`](../../docs/core_catalog/bindings/document.lm2#L65835)

  copying

  **Call shape [`json_copy`](../../docs/core_catalog/bindings/document.lm2#L65835):**

  ```lm2
  document\json\jansson\copy(input_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  copying **

  </details>

  **C implementation:** [value.c:1058](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-1058)

  Source: [value.c:1056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-1056) · [jansson.h:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-351) · [LMX adapter: document.lm2:65829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65829)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_7f90e103d223f411).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:353 (jansson: json_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-353) · [LMX adapter: document.lm2:65829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65829)

- [`document\json\deep_copy`](../../docs/core_catalog/bindings/document.lm2#L65699)

  **Call shape [`json_deep_copy`](../../docs/core_catalog/bindings/document.lm2#L65699):**

  ```lm2
  document\json\jansson\deep_copy(input_value)
  ```

  **C implementation:** [value.c:1082](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-1082)

  Source: [jansson.h:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-354) · [LMX adapter: document.lm2:65694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65694)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_8bffdc5ee66d3cd2).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:354 (jansson: json_deep_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-354) · [LMX adapter: document.lm2:65694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65694)

  <a id="scenario-data_jansson_deep_copy"></a>
  **Modify an independent JSON copy**

  Deep-copy a document with nested settings. Editing the nested object in the copy must leave the original unchanged, unlike reusing the same tree.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/document.lm2"

  JanssonDeepCopy:
      return: int
      run:
          []char: settingsJson := "{\"settings\":{\"retries\":3}}\0"
          []char: settingsKey := "settings\0"
          []char: retriesKey := "retries\0"
          @document\json\jansson\json_t: original := document\json\loads(@settingsJson[0], 0, 0)
          Standard\assert(original != 0)
          @document\json\jansson\json_t: copy := document\json\deep_copy(original)
          Standard\assert(copy != 0)
          @document\json\jansson\json_t: settings := document\json\object_get(copy, @settingsKey[0])
          Standard\assert(settings != 0)
          @document\json\jansson\json_t: replacement := document\json\integer(7)
          Standard\assert(replacement != 0)
          Standard\assert(document\json\object_set_new(settings, @retriesKey[0], replacement) = 0)
          Standard\assert(document\json\integer_value(document\json\object_get(document\json\object_get(original, @settingsKey[0]), @retriesKey[0])) = 3)
          Standard\assert(document\json\integer_value(document\json\object_get(settings, @retriesKey[0])) = 7)
          document\json\decref(copy)
          document\json\decref(original)
          Standard\puts("retries: original 3, copy 7")
          return: 0
  ```

  The original retry count remains 3 and the copy contains 7. Release both documents separately; set_new transfers ownership of the new integer to its object.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_jansson_deep_copy.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_jansson_deep_copy.lm3&lang=en&ref=main#line-1)

- [`document\json\equal`](../../docs/core_catalog/bindings/document.lm2#L65690)

  equality

  **Call shape [`json_equal`](../../docs/core_catalog/bindings/document.lm2#L65690):**

  ```lm2
  document\json\jansson\equal(input_value1 input_value2)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  equality **

  </details>

  **C implementation:** [value.c:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-1022)

  Source: [value.c:1020](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-1020) · [jansson.h:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-347) · [LMX adapter: document.lm2:65682](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65682)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_c0c2021a34cf995c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:349 (jansson: json_equal)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-349) · [LMX adapter: document.lm2:65682](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65682)

### Memory, ownership and version information

| Arguments | Meaning and use |
| --- | --- |
| `json`, `object`, `item` | The JSON value/container acted on by the method. Add/replace takes a new node, get accesses an existing one and detach removes it from its container. |
| `fmt`, `malloc_fn`, `free_fn`, `error`, `flags`, `realloc_fn`, `pointer`, `hooks` | Compatible allocators and allocated memory, a pack/unpack format or a version triple to compare. |

- [`document\json\cJSONUtils_GetPointer`](../../docs/core_catalog/bindings/document.lm2#L63979)

  Implement RFC6901 (https://tools.ietf.org/html/rfc6901) JSON Pointer spec.

  **Call shape [`cJSONUtils_GetPointer`](../../docs/core_catalog/bindings/document.lm2#L63979):**

  ```lm2
  document\json\cjson\cJSONUtils_GetPointer(input_object input_pointer)
  ```

  **C implementation:** [cJSON_Utils.c:348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.c&lang=en#line-348)

  Source: [cJSON_Utils.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=en#line-33) · [LMX adapter: document.lm2:63971](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63971) · [cJSON_Utils.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=en#line-34) · [LMX adapter: document.lm2:63971](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63971)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_1489abc5688aab5d).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON_Utils.h:34 (cjson: cJSONUtils_GetPointer)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=en#line-34) · [LMX adapter: document.lm2:63971](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63971)

- [`document\json\cJSONUtils_GetPointerCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L63985)

  **Call shape [`cJSONUtils_GetPointerCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L63985):**

  ```lm2
  document\json\cjson\cJSONUtils_GetPointerCaseSensitive(input_object input_pointer)
  ```

  **C implementation:** [cJSON_Utils.c:353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.c&lang=en#line-353)

  Source: [cJSON_Utils.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=en#line-35) · [LMX adapter: document.lm2:63971](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63971)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_1081368bfd397ef5).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON_Utils.h:35 (cjson: cJSONUtils_GetPointerCaseSensitive)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=en#line-35) · [LMX adapter: document.lm2:63971](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63971)

- [`document\json\CreateRaw`](../../docs/core_catalog/bindings/document.lm2#L63898)

  raw json

  **Call shape [`cJSON_CreateRaw`](../../docs/core_catalog/bindings/document.lm2#L63898):**

  ```lm2
  document\json\cjson\CreateRaw(input_raw)
  ```

  **C implementation:** [cJSON.c:2566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2566)

  Source: [cJSON.h:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-207) · [LMX adapter: document.lm2:63892](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63892) · [cJSON.h:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-208) · [LMX adapter: document.lm2:63892](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63892)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_15c90a02fae96779).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON.h:208 (cjson: cJSON_CreateRaw)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-208) · [LMX adapter: document.lm2:63892](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63892)

- [`document\json\Delete`](../../docs/core_catalog/bindings/document.lm2#L64570)

  Delete a cJSON entity and all subentities.

  **Upstream usage excerpt:**

  ```c
  cJSON_AddFalseToObject (fmt, "interlace");
  cJSON_AddNumberToObject(fmt, "frame rate", 24);

  /* Print to text */
  if (print_preallocated(root) != 0) {
      cJSON_Delete(root);
      exit(EXIT_FAILURE);
  }
  cJSON_Delete(root);

  /* Our "days of the week" array: */
  root = cJSON_CreateStringArray(strings, 7);

  ```

  Example license — MIT.

  **Call shape [`cJSON_Delete`](../../docs/core_catalog/bindings/document.lm2#L64570):**

  ```lm2
  document\json\cjson\Delete(input_item)
  ```

  **C implementation:** [cJSON.c:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-253)

  Source: [cJSON.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-170) · [LMX adapter: document.lm2:64565](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64565) · [cJSON.h:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-171) · [LMX adapter: document.lm2:64565](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64565)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_c285911607d0ab37).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON.h:171 (cjson: cJSON_Delete)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-171) · [LMX adapter: document.lm2:64565](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64565)

- [`document\json\GetErrorPtr`](../../docs/core_catalog/bindings/document.lm2#L64496)

  For analysing failed parses. This returns a pointer to the parse error. You'll probably need to look a few chars back to make sense of it. Defined when cJSON_Parse() returns 0. 0 when cJSON_Parse() succeeds.

  **Call shape [`cJSON_GetErrorPtr`](../../docs/core_catalog/bindings/document.lm2#L64496):**

  ```lm2
  document\json\cjson\GetErrorPtr()
  ```

  **C implementation:** [cJSON.c:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-94)

  Source: [cJSON.h:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-181) · [LMX adapter: document.lm2:64489](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64489) · [cJSON.h:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-182) · [LMX adapter: document.lm2:64489](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64489)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_34d6625128c4b72a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON.h:182 (cjson: cJSON_GetErrorPtr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-182) · [LMX adapter: document.lm2:64489](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64489)

- [`document\json\InitHooks`](../../docs/core_catalog/bindings/document.lm2#L64580)

  Supply malloc, realloc and free functions to cJSON

  **Call shape [`cJSON_InitHooks`](../../docs/core_catalog/bindings/document.lm2#L64580):**

  ```lm2
  document\json\cjson\InitHooks(input_hooks)
  ```

  **C implementation:** [cJSON.c:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-209)

  Source: [cJSON.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-149) · [LMX adapter: document.lm2:64575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64575) · [cJSON.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-150) · [LMX adapter: document.lm2:64575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64575)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_df737a5add77b3f8).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON.h:150 (cjson: cJSON_InitHooks)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-150) · [LMX adapter: document.lm2:64575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64575)

- [`document\json\Minify`](../../docs/core_catalog/bindings/document.lm2#L64592)

  Minify a strings, remove blank characters(such as ' ', '\t', '\r', '\n') from strings. The input pointer json cannot point to a read-only address area, such as a string constant, but should point to a readable and writable address area.

  **Call shape [`cJSON_Minify`](../../docs/core_catalog/bindings/document.lm2#L64592):**

  ```lm2
  document\json\cjson\Minify(input_json)
  ```

  **C implementation:** [cJSON.c:2909](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2909)

  Source: [cJSON.h:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-263) · [LMX adapter: document.lm2:64585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64585) · [cJSON.h:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-266) · [LMX adapter: document.lm2:64585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64585)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_b9b4174e0abfe58c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON.h:266 (cjson: cJSON_Minify)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-266) · [LMX adapter: document.lm2:64585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64585)

- [`document\json\Version`](../../docs/core_catalog/bindings/document.lm2#L64502)

  returns the version of cJSON as a string

  **Upstream usage excerpt:**

  ```c
  }

  int CJSON_CDECL main(void)
  {
      /* print the version */
      printf("Version: %s\n", cJSON_Version());

      /* Now some samplecode for building objects concisely: */
      create_objects();

      return 0;
  }
  ```

  Example license — MIT.

  **Call shape [`cJSON_Version`](../../docs/core_catalog/bindings/document.lm2#L64502):**

  ```lm2
  document\json\cjson\Version()
  ```

  <a id="worked-capi_f06f233d0a8ebb48"></a>
  **LMX example · `cJSON_Version`**

  Save the address returned by `Version` and check it before accessing the data.

  ```lm2
  const: @char: address := document\json\cjson\Version()
  int: hasAddress := address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  **C implementation:** [cJSON.c:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-124)

  Source: [cJSON.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-146) · [LMX adapter: document.lm2:64489](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64489) · [cJSON.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-147) · [LMX adapter: document.lm2:64489](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64489)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_f06f233d0a8ebb48).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON.h:147 (cjson: cJSON_Version)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-147) · [LMX adapter: document.lm2:64489](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64489)

- [`document\json\free`](../../docs/core_catalog/bindings/document.lm2#L64540)

  **Call shape [`cJSON_free`](../../docs/core_catalog/bindings/document.lm2#L64540):**

  ```lm2
  document\json\cjson\free(input_object)
  ```

  **C implementation:** [cJSON.c:3187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-3187)

  Source: [cJSON.h:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-300) · [LMX adapter: document.lm2:64536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64536)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_82f823ad5301e890).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON.h:300 (cjson: cJSON_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-300) · [LMX adapter: document.lm2:64536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64536)

- [`document\json\malloc`](../../docs/core_catalog/bindings/document.lm2#L64645)

  malloc/free objects using the malloc/free functions that have been set with cJSON_InitHooks

  **Call shape [`cJSON_malloc`](../../docs/core_catalog/bindings/document.lm2#L64645):**

  ```lm2
  document\json\cjson\malloc(input_size)
  ```

  **C implementation:** [cJSON.c:3182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-3182)

  Source: [cJSON.h:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-298) · [LMX adapter: document.lm2:64639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64639) · [cJSON.h:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-299) · [LMX adapter: document.lm2:64639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64639)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_a969b97d074e0f05).

  **Further reading:** [DevDocs: malloc (related C operation)](https://devdocs.io/c/memory/malloc) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON.h:299 (cjson: cJSON_malloc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-299) · [LMX adapter: document.lm2:64639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64639)

- [`document\json\jansson_version_cmp`](../../docs/core_catalog/bindings/document.lm2#L64853)

  **LMX example:**

  ```lm2
  document\json\jansson\jansson_version_cmp(2 15 1)
  ```

  Expected result — `0`.

  **Call shape [`jansson_version_cmp`](../../docs/core_catalog/bindings/document.lm2#L64853):**

  ```lm2
  document\json\jansson\jansson_version_cmp(input_major input_minor input_micro)
  ```

  **C implementation:** [version.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fversion.c&lang=en#line-16)

  Source: [jansson.h:419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-419) · [LMX adapter: document.lm2:64844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64844)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_49f65f3906c14e7d).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:419 (jansson: jansson_version_cmp)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-419) · [LMX adapter: document.lm2:64844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64844)

- [`document\json\jansson_version_str`](../../docs/core_catalog/bindings/document.lm2#L65544)

  runtime version checking

  **Call shape [`jansson_version_str`](../../docs/core_catalog/bindings/document.lm2#L65544):**

  ```lm2
  document\json\jansson\jansson_version_str()
  ```

  **C implementation:** [version.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fversion.c&lang=en#line-14)

  Source: [jansson.h:416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-416) · [LMX adapter: document.lm2:65538](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65538) · [jansson.h:418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-418) · [LMX adapter: document.lm2:65538](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65538)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_6219d15ac036be8f).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:418 (jansson: jansson_version_str)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-418) · [LMX adapter: document.lm2:65538](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65538)

- [`document\json\jsmn_init`](../../docs/core_catalog/bindings/document.lm2#L66065)

  Create JSON parser over an array of tokens

  **Call shape [`jsmn_init`](../../docs/core_catalog/bindings/document.lm2#L66065):**

  ```lm2
  document\json\jsmn\jsmn_init(input_parser)
  ```

  **Implementation in header:** [jsmn.h:456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjsmn%2Fjsmn.h&lang=en#line-456) · [LMX adapter: document.lm2:66060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66060)

  Source: [jsmn.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjsmn%2Fjsmn.h&lang=en#line-89) · [LMX adapter: document.lm2:66060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66060) · [jsmn.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjsmn%2Fjsmn.h&lang=en#line-92) · [LMX adapter: document.lm2:66060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66060)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_jsmn.md#method-capi_9ce7ca0b18ad1db1).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jsmn.h:92 (jsmn: jsmn_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjsmn%2Fjsmn.h&lang=en#line-92) · [LMX adapter: document.lm2:66060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66060)

- [`document\json\decref`](../../docs/core_catalog/bindings/document.lm2#L65754)

  **Call shape [`json_decref`](../../docs/core_catalog/bindings/document.lm2#L65754):**

  ```lm2
  document\json\jansson\decref(input_json)
  ```

  **Implementation in header:** [jansson.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-131) · [LMX adapter: document.lm2:65750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65750)

  Source: [jansson.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-131) · [LMX adapter: document.lm2:65750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65750)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_708542bb97f5a051).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:131 (jansson: json_decref)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-131) · [LMX adapter: document.lm2:65750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65750)

- [`document\json\decrefp`](../../docs/core_catalog/bindings/document.lm2#L65844)

  **Call shape [`json_decrefp`](../../docs/core_catalog/bindings/document.lm2#L65844):**

  ```lm2
  document\json\jansson\decrefp(input_json)
  ```

  **Implementation in header:** [jansson.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-137) · [LMX adapter: document.lm2:65840](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65840)

  Source: [jansson.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-137) · [LMX adapter: document.lm2:65840](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65840)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_3d295399b7bf484e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:137 (jansson: json_decrefp)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-137) · [LMX adapter: document.lm2:65840](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65840)

- [`document\json\delete`](../../docs/core_catalog/bindings/document.lm2#L65760)

  do not call json_delete directly

  **Call shape [`json_delete`](../../docs/core_catalog/bindings/document.lm2#L65760):**

  ```lm2
  document\json\jansson\delete(input_json)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deletion **

  </details>

  **C implementation:** [value.c:993](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-993)

  Source: [value.c:991](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-991) · [jansson.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-128) · [LMX adapter: document.lm2:65750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65750)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_67f111ced3c6be18).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:129 (jansson: json_delete)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-129) · [LMX adapter: document.lm2:65750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65750)

- [`document\json\error_code`](../../docs/core_catalog/bindings/document.lm2#L65613)

  **Call shape [`json_error_code`](../../docs/core_catalog/bindings/document.lm2#L65613):**

  ```lm2
  document\json\jansson\error_code(input_e)
  ```

  **Implementation in header:** [jansson.h:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-181) · [LMX adapter: document.lm2:65608](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65608)

  Source: [jansson.h:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-181) · [LMX adapter: document.lm2:65608](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65608)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_3e7862ae784863ec).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:181 (jansson: json_error_code)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-181) · [LMX adapter: document.lm2:65608](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65608)

- [`document\json\get_alloc_funcs`](../../docs/core_catalog/bindings/document.lm2#L65244)

  **Call shape [`json_get_alloc_funcs`](../../docs/core_catalog/bindings/document.lm2#L65244):**

  ```lm2
  document\json\jansson\get_alloc_funcs(input_malloc_fn input_free_fn)
  ```

  **C implementation:** [memory.c:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fmemory.c&lang=en#line-89)

  Source: [jansson.h:409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-409) · [LMX adapter: document.lm2:65238](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65238)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_50943e125e697b05).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:409 (jansson: json_get_alloc_funcs)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-409) · [LMX adapter: document.lm2:65238](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65238)

- [`document\json\get_alloc_funcs2`](../../docs/core_catalog/bindings/document.lm2#L65257)

  **Call shape [`json_get_alloc_funcs2`](../../docs/core_catalog/bindings/document.lm2#L65257):**

  ```lm2
  document\json\jansson\get_alloc_funcs2(input_malloc_fn input_realloc_fn input_free_fn)
  ```

  **C implementation:** [memory.c:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fmemory.c&lang=en#line-95)

  Source: [jansson.h:413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-413) · [LMX adapter: document.lm2:65249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65249)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_26df8d67bd5428e0).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:413 (jansson: json_get_alloc_funcs2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-413) · [LMX adapter: document.lm2:65249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65249)

- [`document\json\incref`](../../docs/core_catalog/bindings/document.lm2#L65746)

  **Call shape [`json_incref`](../../docs/core_catalog/bindings/document.lm2#L65746):**

  ```lm2
  document\json\jansson\incref(input_json)
  ```

  **Implementation in header:** [jansson.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-122) · [LMX adapter: document.lm2:65741](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65741)

  Source: [jansson.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-122) · [LMX adapter: document.lm2:65741](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65741)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_f7915f7939ceff4e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:122 (jansson: json_incref)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-122) · [LMX adapter: document.lm2:65741](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65741)

- [`document\json\pack`](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_e79c0d07a7e298e0)

  pack, unpack

  **Call form `json_pack`:** variadic arguments require a finite typed specialization

  **C implementation:** [pack_unpack.c:885](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fpack_unpack.c&lang=en#line-885)

  Source: [jansson.h:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-324) · [LMX description: acoustic_jansson.lmx:148](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_jansson.lmx&lang=en#line-148) · [jansson.h:326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-326) · [LMX description: acoustic_jansson.lmx:148](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_jansson.lmx&lang=en#line-148)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_e79c0d07a7e298e0).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:326 (jansson: json_pack)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-326) · [LMX description: acoustic_jansson.lmx:148](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_jansson.lmx&lang=en#line-148)

- [`document\json\pack_ex`](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_71617a4fd8e6cc18)

  **Call form `json_pack_ex`:** variadic arguments require a finite typed specialization

  **C implementation:** [pack_unpack.c:874](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fpack_unpack.c&lang=en#line-874)

  Source: [jansson.h:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-327) · [LMX description: acoustic_jansson.lmx:149](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_jansson.lmx&lang=en#line-149)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_71617a4fd8e6cc18).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:327 (jansson: json_pack_ex)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-327) · [LMX description: acoustic_jansson.lmx:149](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_jansson.lmx&lang=en#line-149)

- [`document\json\set_alloc_funcs`](../../docs/core_catalog/bindings/document.lm2#L65064)

  **Call shape [`json_set_alloc_funcs`](../../docs/core_catalog/bindings/document.lm2#L65064):**

  ```lm2
  document\json\jansson\set_alloc_funcs(input_malloc_fn input_free_fn)
  ```

  **C implementation:** [memory.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fmemory.c&lang=en#line-76)

  Source: [jansson.h:408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-408) · [LMX adapter: document.lm2:65058](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65058)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_e4c39e7be7f1d60f).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:408 (jansson: json_set_alloc_funcs)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-408) · [LMX adapter: document.lm2:65058](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65058)

- [`document\json\set_alloc_funcs2`](../../docs/core_catalog/bindings/document.lm2#L65077)

  **Call shape [`json_set_alloc_funcs2`](../../docs/core_catalog/bindings/document.lm2#L65077):**

  ```lm2
  document\json\jansson\set_alloc_funcs2(input_malloc_fn input_realloc_fn input_free_fn)
  ```

  **C implementation:** [memory.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fmemory.c&lang=en#line-82)

  Source: [jansson.h:411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-411) · [LMX adapter: document.lm2:65069](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65069)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_b8d9340d0ff3b406).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:411 (jansson: json_set_alloc_funcs2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-411) · [LMX adapter: document.lm2:65069](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65069)

- [`document\json\unpack`](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_17c5e2a3a6a0f997)

  **Call form `json_unpack`:** variadic arguments require a finite typed specialization

  **C implementation:** [pack_unpack.c:947](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fpack_unpack.c&lang=en#line-947)

  Source: [jansson.h:335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-335) · [LMX description: acoustic_jansson.lmx:169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_jansson.lmx&lang=en#line-169)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_17c5e2a3a6a0f997).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:335 (jansson: json_unpack)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-335) · [LMX description: acoustic_jansson.lmx:169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_jansson.lmx&lang=en#line-169)

- [`document\json\unpack_ex`](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_9a3840dc1fb199cd)

  **Call form `json_unpack_ex`:** variadic arguments require a finite typed specialization

  **C implementation:** [pack_unpack.c:935](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fpack_unpack.c&lang=en#line-935)

  Source: [jansson.h:336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-336) · [LMX description: acoustic_jansson.lmx:170](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_jansson.lmx&lang=en#line-170)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_9a3840dc1fb199cd).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:336 (jansson: json_unpack_ex)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-336) · [LMX description: acoustic_jansson.lmx:170](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_jansson.lmx&lang=en#line-170)

- [`document\json\vpack_ex`](../../docs/core_catalog/bindings/document.lm2#L65233)

  **Call shape [`json_vpack_ex`](../../docs/core_catalog/bindings/document.lm2#L65233):**

  ```lm2
  document\json\jansson\vpack_ex(input_error input_flags input_fmt input_ap)
  ```

  **C implementation:** [pack_unpack.c:839](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fpack_unpack.c&lang=en#line-839)

  Source: [jansson.h:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-329) · [LMX adapter: document.lm2:65220](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65220)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_f55b97655a34bc95).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:329 (jansson: json_vpack_ex)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-329) · [LMX adapter: document.lm2:65220](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65220)

- [`document\json\vunpack_ex`](../../docs/core_catalog/bindings/document.lm2#L65481)

  **Call shape [`json_vunpack_ex`](../../docs/core_catalog/bindings/document.lm2#L65481):**

  ```lm2
  document\json\jansson\vunpack_ex(input_root input_error input_flags input_fmt input_ap)
  ```

  **C implementation:** [pack_unpack.c:896](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fpack_unpack.c&lang=en#line-896)

  Source: [jansson.h:337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-337) · [LMX adapter: document.lm2:65468](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65468)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_2f16ad575d7351f6).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:337 (jansson: json_vunpack_ex)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-337) · [LMX adapter: document.lm2:65468](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65468)

<a id="example-capi_49f65f3906c14e7d"></a>
#### LMX example · `jansson_version_cmp`

The application needs Jansson 2.15.1 or later. Compare the loaded version with that minimum.

```lm2
HasRequiredJansson:
    return: int
    run:
        int: major := 2
        int: minor := 15
        int: patch := 1
        int: order := document\json\jansson\jansson_version_cmp(major minor patch)
        return: order >= 0
```

Zero means an exact match. A newer version gives a positive result. Either satisfies the requirement.

[`jansson_version_cmp`](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_49f65f3906c14e7d) · [Reference inputs](../../docs/core_catalog/bindings/acoustic_jansson.help.lm2#L48) · [Call check](../../docs/core_catalog/bindings/acoustic_jansson.help.lm2#L60)

**Practical examples**

- [Modify an independent JSON copy](../../docs/core_catalog/bindings/help/acoustic_jansson.md#scenario-data_jansson_deep_copy)
- [Reject duplicate keys and decode Unicode](../../docs/core_catalog/bindings/help/acoustic_jansson.md#scenario-data_jansson_strict_decode)
